#!/usr/bin/env python3
"""mock_ios.py - a small IOS-like SSH device farm for the 1.5 diagnose lab.

NOT a Cisco product. It copies just enough IOS CLI behaviour for Netmiko's
cisco_ios driver to work, plus four knobs the lab needs:

  * vty      - concurrent sessions per device; extra TCP connections are
               closed before the SSH banner                         [mock]
  * privilege per user (15 = '#' prompt, 1 = '>' prompt)
  * slow 'show tech-support' with pauses between sections           [mock]
  * exec_timeout - idle seconds before the mock drops a session

Run:   python mock_ios.py                 (devices from lab_devices.json)
       python mock_ios.py --only edge-sw1 --vty 5
Stop:  Ctrl+C

Every line the mock writes to stderr starts with [mock].
"""
from __future__ import annotations

import argparse
import json
import socket
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import paramiko

HERE = Path(__file__).resolve().parent
KEY_FILE = HERE / ".mock_hostkey"


def log(msg: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%H:%M:%S")
    print(f"[mock] {ts} {msg}", file=sys.stderr, flush=True)


def host_key() -> paramiko.RSAKey:
    if KEY_FILE.exists():
        return paramiko.RSAKey(filename=str(KEY_FILE))
    key = paramiko.RSAKey.generate(2048)
    key.write_private_key_file(str(KEY_FILE))
    return key


class Device:
    def __init__(self, cfg: dict):
        self.name: str = cfg["hostname"]
        self.port: int = cfg["port"]
        self.vty: int = cfg.get("vty", 5)
        self.exec_timeout: int = cfg.get("exec_timeout", 600)
        self.users: dict = cfg["users"]
        self.enable_secret: str = cfg.get("enable_secret", "")
        self.tech_pauses: list[float] = cfg.get("tech_pauses", [])
        self.lock = threading.Lock()
        self.lines: dict[int, dict] = {}  # vty number -> session info

    # vty bookkeeping -------------------------------------------------
    def take_line(self, peer) -> int | None:
        with self.lock:
            for n in range(self.vty):
                if n not in self.lines:
                    self.lines[n] = {"peer": peer, "user": "", "since": time.time(),
                                     "last": time.time()}
                    return n
            return None

    def free_line(self, n: int) -> None:
        with self.lock:
            self.lines.pop(n, None)

    def in_use(self) -> int:
        with self.lock:
            return len(self.lines)


class Auth(paramiko.ServerInterface):
    def __init__(self, dev: Device, line: int):
        self.dev, self.line = dev, line
        self.user: str | None = None
        self.shell = threading.Event()

    def get_allowed_auths(self, username):
        return "password"

    def check_auth_password(self, username, password):
        u = self.dev.users.get(username)
        if u and u["password"] == password:
            self.user = username
            self.dev.lines[self.line]["user"] = username
            return paramiko.AUTH_SUCCESSFUL
        log(f"{self.dev.name} vty {self.line}: login failed for '{username}'")
        return paramiko.AUTH_FAILED

    def check_channel_request(self, kind, chanid):
        if kind == "session":
            return paramiko.OPEN_SUCCEEDED
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_channel_pty_request(self, *args):
        return True

    def check_channel_shell_request(self, channel):
        self.shell.set()
        return True


INVALID = "% Invalid input detected at '^' marker."


class Cli:
    """One exec session on one vty line."""

    def __init__(self, dev: Device, chan: paramiko.Channel, user: str, line: int):
        self.dev, self.chan, self.user, self.line = dev, chan, user, line
        self.priv = dev.users[user].get("privilege", 1)
        self.mode = "exec"  # or "config"

    # helpers ---------------------------------------------------------
    @property
    def prompt(self) -> str:
        if self.mode == "config":
            return f"{self.dev.name}(config)#"
        return f"{self.dev.name}{'#' if self.priv >= 15 else '>'}"

    def out(self, text: str) -> None:
        self.chan.sendall(text.replace("\n", "\r\n").encode())

    def readline(self, echo: bool = True) -> str | None:
        buf = ""
        while True:
            try:
                data = self.chan.recv(1024)
            except socket.timeout:
                return None
            if not data:
                return None
            self.dev.lines.get(self.line, {})["last"] = time.time()
            for ch in data.decode(errors="replace"):
                if ch in "\r\n":
                    if ch == "\n" and getattr(self, "_cr", False):
                        self._cr = False
                        continue
                    self._cr = ch == "\r"
                    self.chan.sendall(b"\r\n")
                    return buf
                self._cr = False
                if ch in "\x08\x7f":
                    buf = buf[:-1]
                    continue
                buf += ch
                if echo:
                    self.chan.sendall(ch.encode())

    def invalid(self, cmd: str, word: int = 0) -> None:
        parts = cmd.split()
        col = len(self.prompt) + len(" ".join(parts[:word])) + (1 if word else 0)
        self.out(" " * col + "^\n" + INVALID + "\n\n")

    # command handlers --------------------------------------------------
    def run(self) -> None:
        self.chan.settimeout(self.dev.exec_timeout)
        self.out("\n" + self.prompt)
        while True:
            cmd = self.readline()
            if cmd is None:
                return
            cmd = cmd.strip()
            if not self.handle(cmd):
                return
            self.out(self.prompt)

    def handle(self, cmd: str) -> bool:
        low = cmd.lower()
        words = low.split()
        if not cmd:
            return True
        if low in ("exit", "logout", "quit") and self.mode == "exec":
            return False
        if self.mode == "config":
            if low in ("end", "exit"):
                self.mode = "exec"
            return True
        if low.startswith("terminal "):
            return True
        if low in ("enable", "en"):
            return self.enable()
        if low in ("disable",):
            self.priv = 1
            return True
        if low in ("configure terminal", "conf t"):
            if self.priv < 15:
                self.invalid(cmd, 0)
                return True
            self.mode = "config"
            self.out("Enter configuration commands, one per line.  End with CNTL/Z.\n")
            return True
        if words[:1] in (["show"], ["sh"]):
            return self.show(cmd, words[1:])
        self.invalid(cmd, 0)
        return True

    def enable(self) -> bool:
        if self.priv >= 15:
            return True
        self.out("Password: ")
        pw = self.readline(echo=False)
        if pw is None:
            return False
        if self.dev.enable_secret and pw == self.dev.enable_secret:
            self.priv = 15
        else:
            self.out("% Access denied\n\n")
        return True

    def show(self, cmd: str, args: list[str]) -> bool:
        key = " ".join(args)
        if key in ("running-config", "run", "tech-support", "tech"):
            if self.priv < 15:
                self.invalid(cmd, 1)
                return True
            if key.startswith("run"):
                self.out(self.running_config())
            else:
                self.tech_support()
            return True
        if key in ("version", "ver"):
            self.out(self.version())
        elif key == "clock":
            now = datetime.now(timezone.utc)
            self.out(now.strftime("*%H:%M:%S.%f")[:-3] + now.strftime(" UTC %a %b %d %Y\n"))
        elif key in ("users", "user"):
            self.out(self.users())
        elif key in ("ip interface brief", "ip int brief", "ip int br"):
            self.out(self.ip_int_brief())
        elif key in ("interfaces description", "int desc"):
            self.out(self.int_desc())
        else:
            self.invalid(cmd, 1)
        return True

    # canned output -----------------------------------------------------
    def version(self) -> str:
        return (
            f"Cisco IOS XE Software, Version 17.18.1 [mock]\n"
            f"{self.dev.name} uptime is 3 weeks, 2 days, 4 hours, 11 minutes\n"
            f"System image file is \"bootflash:packages.conf\"\n"
            f"cisco C8000V (VXE) processor with 1999999K/3075K bytes of memory.\n"
            f"Processor board ID 9ABCDEF{self.dev.port}\n"
            f"Configuration register is 0x2102\n"
        )

    def running_config(self) -> str:
        n = self.dev.port % 100
        body = [
            "!", "version 17.18", "service timestamps log datetime msec", "!",
            f"hostname {self.dev.name}", "!",
            "aaa new-model", "aaa authentication login default local",
            "aaa authorization exec default local", "!",
        ]
        for u, info in self.dev.users.items():
            body.append(f"username {u} privilege {info.get('privilege', 1)} secret 9 $9$mock$hash")
        body += ["!", "interface Loopback0", f" ip address 10.255.0.{n} 255.255.255.255", "!"]
        for i in range(1, 5):
            body += [f"interface GigabitEthernet{i}", f" description uplink-{i}",
                     f" ip address 10.{n}.{i}.1 255.255.255.0", "!"]
        body += [f"line vty 0 {self.dev.vty - 1}", " transport input ssh",
                 f" exec-timeout {self.dev.exec_timeout // 60} {self.dev.exec_timeout % 60}", "!", "end", ""]
        text = "\n".join(body)
        return f"Building configuration...\n\nCurrent configuration : {len(text)} bytes\n" + text

    def users(self) -> str:
        rows = ["    Line       User       Host(s)              Idle       Location"]
        with self.dev.lock:
            items = sorted(self.dev.lines.items())
        for n, info in items:
            idle = int(time.time() - info["last"])
            mark = "*" if n == self.line else " "
            rows.append(f"{mark}{866 + n:>4} vty {n:<4} {info['user'][:10]:<10} idle"
                        f"                 {idle // 3600:02d}:{idle % 3600 // 60:02d}:{idle % 60:02d} {info['peer'][0]}")
        rows += ["", "  Interface    User               Mode         Idle     Peer Address", ""]
        return "\n".join(rows)

    def ip_int_brief(self) -> str:
        n = self.dev.port % 100
        rows = ["Interface              IP-Address      OK? Method Status                Protocol"]
        for i in range(1, 5):
            rows.append(f"{'GigabitEthernet' + str(i):<23}{f'10.{n}.{i}.1':<16}YES NVRAM  up                    up")
        rows.append(f"{'Loopback0':<23}{f'10.255.0.{n}':<16}YES NVRAM  up                    up")
        return "\n".join(rows) + "\n"

    def int_desc(self) -> str:
        rows = ["Interface                      Status         Protocol Description"]
        for i in range(1, 5):
            rows.append(f"Gi{i:<29}up             up       uplink-{i}")
        return "\n".join(rows) + "\n"

    def tech_support(self) -> None:
        """Sections arrive with pauses between them (dev.tech_pauses)."""
        sections = [
            ("show clock", lambda: datetime.now(timezone.utc).strftime("*%H:%M:%S UTC\n")),
            ("show version", self.version),
            ("show running-config", self.running_config),
            ("show ip interface brief", self.ip_int_brief),
            ("show processes cpu sorted", lambda: "CPU utilization for five seconds: 3%/0% [mock]\n"),
            ("show logging", lambda: "Syslog logging: enabled [mock]\n" * 40),
        ]
        pauses = list(self.dev.tech_pauses)
        for i, (title, fn) in enumerate(sections):
            self.out(f"\n------------------ {title} ------------------\n\n")
            self.out(fn())
            if i < len(pauses):
                time.sleep(pauses[i])
        self.out("\n")


class Listener(threading.Thread):
    def __init__(self, dev: Device, key: paramiko.RSAKey):
        super().__init__(daemon=True)
        self.dev, self.key = dev, key

    def run(self) -> None:
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind(("127.0.0.1", self.dev.port))
        srv.listen(50)
        log(f"{self.dev.name} listening on 127.0.0.1:{self.dev.port} (vty 0-{self.dev.vty - 1})")
        while True:
            sock, peer = srv.accept()
            threading.Thread(target=self.session, args=(sock, peer), daemon=True).start()

    def session(self, sock: socket.socket, peer) -> None:
        line = self.dev.take_line(peer)
        if line is None:
            log(f"{self.dev.name}: all {self.dev.vty} vty lines busy, "
                f"closed TCP from {peer[0]}:{peer[1]} before SSH banner")
            sock.close()
            return
        log(f"{self.dev.name} vty {line} open from {peer[0]}:{peer[1]} "
            f"({self.dev.in_use()}/{self.dev.vty} in use)")
        t = paramiko.Transport(sock)
        try:
            t.add_server_key(self.key)
            auth = Auth(self.dev, line)
            t.start_server(server=auth)
            chan = t.accept(30)
            if chan is None or not auth.shell.wait(10):
                return
            Cli(self.dev, chan, auth.user, line).run()
        except EOFError:
            pass  # client went away
        except Exception as exc:  # noqa: BLE001 - keep the farm running
            log(f"{self.dev.name} vty {line}: {type(exc).__name__}: {exc}")
        finally:
            t.close()
            self.dev.free_line(line)
            log(f"{self.dev.name} vty {line} closed ({self.dev.in_use()}/{self.dev.vty} in use)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--config", default=str(HERE / "lab_devices.json"))
    ap.add_argument("--only", nargs="*", help="start only these hostnames")
    ap.add_argument("--vty", type=int, help="override vty lines on every device")
    ap.add_argument("--exec-timeout", type=int, help="override idle timeout (s)")
    args = ap.parse_args()

    key = host_key()
    devices = json.loads(Path(args.config).read_text())["devices"]
    for cfg in devices:
        if args.only and cfg["hostname"] not in args.only:
            continue
        if args.vty:
            cfg["vty"] = args.vty
        if args.exec_timeout:
            cfg["exec_timeout"] = args.exec_timeout
        Listener(Device(cfg), key).start()
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        log("stopped")


if __name__ == "__main__":
    main()
