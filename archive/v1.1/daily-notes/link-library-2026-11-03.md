# Link library addendum — 2026-11-03 (unit 22, 3.3.a pyATS testbed)
(Merge into daily-notes/link-library.md; saved separately.)

## Verified 2026-11-03

All fetched via WebFetch this run. Provenance: harvested hrefs from fetched pyATS docs pages unless noted; no constructed URLs linked.

- https://pubhub.devnetcloud.com/media/pyats/docs/getting_started/index.html | "Getting Started — pyATS Documentation" | 3.3.a | undated; lists Python 3.7-3.10 | ✅ | 2026-11-03 | search. ios_testbed.yaml example (credentials default/enable, os/type, connections a/vty), loader.load, connect(alias,via), start_pool. Install matrix labels misaligned.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/index.html | "Testbed & Topology Information — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. Hub; not linked.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/schema.html | "Topology Schema — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. testbed/devices/connections/topology keys, credential fallback, passwords block, extends. No fixed os list. enable appears in passwords block; credential blocks describe username/password.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/example.html | "Example Testbed File — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. Two-N7K telnet example, keys only explained.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/creation.html | "Creating Topology — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. YAML recommended, loader.load, name default, --testbed-file path or URL. No schema or markups content.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/concept.html | "Everything is an Object — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. Testbed/Device/Interface/Link; credential inheritance; no Unicon/os-plugin statement.
- https://pubhub.devnetcloud.com/media/pyats/docs/topology/usage.html | "Using Topology Objects — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested. connect() default alias, alias/via, Testbed.connect(vias, log_stdout). No learn_hostname or init_exec_commands.
- https://pubhub.devnetcloud.com/media/pyats/docs/utilities/yaml_markup.html | "YAML File Markups (pyATS Documentation)" | 3.3.a | undated | ✅ | 2026-11-03 | harvested from creation.html. %ENV %CLI %INTF %CALLABLE %ASK %ENC %{self.x} extends; quote %.
- https://pubhub.devnetcloud.com/media/pyats/docs/cli/pyats_validate.html | "pyats validate — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | harvested from cli/index.html (first fetched before harvest: PROVENANCE DEVIATION, then confirmed in harvest). validate testbed [file] --connect --no-lint.
- https://pubhub.devnetcloud.com/media/pyats/docs/cli/pyats_secret.html | "pyats secret — pyATS Documentation" | 3.3.a,5.4 | undated | ✅ | 2026-11-03 | harvested. keygen/encode/decode, [secrets] string.key/representer, --prefix; no %ENC in testbed shown.
- https://pubhub.devnetcloud.com/media/pyats/docs/cli/pyats_create.html | "pyats create — pyATS Documentation" | 3.3.a | undated | ✅ (fetched, not linked) | 2026-11-03 | harvested. Only `create project`.
- https://pubhub.devnetcloud.com/media/pyats/docs/cli/index.html | "Command Line Tools — pyATS Documentation" | 3.3 | undated | ✅ | 2026-11-03 | hub. pyats parse/learn pages not listed.
- https://pubhub.devnetcloud.com/media/pyats/docs/connections/index.html | "Connection Meta — pyATS Documentation" | 3.3.a | undated | ✅ | 2026-11-03 | hub; subpages introduction/integration/manager/class/wrapper/sharing .html (unfetched candidates). No via/alias/unicon text on index.
- https://developer.cisco.com/docs/pyats/connection-to-devices/ | "Connection To Devices - pyATS & Genie - Cisco DevNet" | 3.3.a | undated | ✅ | 2026-11-03 | search. Readable body; testbed YAML, loader.load, connect, execute. Left-nav hrefs not in fetched text.
- https://pypi.org/project/unicon/3.4.4 | "unicon · PyPI" | 3.3.a | 3.4.4 | ✅ (not linked; not allowlisted) | 2026-11-03 | search. No platform docs.
- https://pypi.org/project/unicon.plugins/ | "unicon.plugins · PyPI" | 3.3.a | n/a | ✅ (not linked) | 2026-11-03 | search. No platform list.
- Unfetched candidates: https://pubhub.devnetcloud.com/media/pyats/docs/easypy/jobfile.html ; .../aetest/index.html ; .../connections/manager.html ; .../connections/sharing.html ; .../topology/introduction.html ; https://developer.cisco.com/docs/genie-docs/ ; https://github.com/CiscoTestAutomation/examples ; https://github.com/CiscoTestAutomation/solutions_examples (all unverified).
- Search-only, NOT cited (not allowlisted): packetcoders.io "Customizing SSH Options in pyATS Testbeds" ; community.cisco.com pyATS hostkey/connection threads ; xrdocs pyATS tips ; ciscolive BRKCRT-2013 PDF ; netboxlabs pyATS docs.
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-11-03: no [x] items; 3.3 no notes; see history addendum.
