# Link library addendum — Verified 2026-10-29 (unit 20, 5.2)
(Merge into daily-notes/link-library.md; saved separately.)

All fetched via WebFetch this run; no cross-host redirects reported. OpenSSL, Python and FastAPI URLs came verbatim from this run's domain-restricted searches; RFCs constructed.

- https://docs.openssl.org/3.6/man1/openssl-req/ | "openssl-req - OpenSSL Documentation" | 5.2 | OpenSSL 3.6 | ✅ | 2026-10-29 | search. -new, -newkey, -noenc (-nodes deprecated 3.0), -keyout, -subj, -addext, -verify (exit 1 since 3.3), -x509 + -days, -copy_extensions, default RSA 2048.
- https://docs.openssl.org/3.2/man1/openssl-x509/ | "openssl-x509 - OpenSSL Documentation" | 5.2 | OpenSSL 3.2 | ✅ | 2026-10-29 | search. -req, -CA/-CAkey, -CAcreateserial, -days default 30, -copy_extensions, -extfile/-extensions; v3 default.
- https://docs.openssl.org/3.0/man1/openssl-ca/ | "openssl-ca - OpenSSL Documentation" | 5.2 | OpenSSL 3.0 | ✅ | 2026-10-29 | search. database/serial mandatory, policy drops unlisted DN fields, -preserveDN, copy_extensions config option.
- https://docs.openssl.org/1.1.1/man5/x509v3_config/ | "x509v3_config - OpenSSL Documentation" | 5.2 | OpenSSL 1.1.1 | ✅ | 2026-10-29 | search. SAN, basicConstraints, keyUsage, EKU serverAuth syntax; no DNS: example.
- https://docs.openssl.org/master/man1/openssl-verification-options/ | "openssl-verification-options" | 5.2,3.5.e | master (mentions 4.0) | ✅ | 2026-10-29 | search. -CAfile, -untrusted, -verify_hostname/-verify_ip, -purpose, chain building (no backtrack).
- https://docs.openssl.org/3.0/man1/openssl-s_client/ | "openssl-s_client" | 5.2,3.5.e | OpenSSL 3.0 | ✅ | 2026-10-29 | library re-verified. -connect, -servername, -showcerts (not a verified chain), -verify_return_error, -brief. "Verify return code" not documented there.
- https://docs.python.org/3/library/ssl.html | "ssl — TLS/SSL wrapper for socket objects — Python 3.15.2 documentation" | 5.2 | Python 3.15 | ✅ | 2026-10-29 | search. load_cert_chain, SSLError on key mismatch.
- https://docs.python.org/3/library/http.server.html | "http.server — HTTP servers — Python 3.15.2 documentation" | 5.2 | Python 3.15 | ✅ | 2026-10-29 | search. --tls-cert/--tls-key added 3.14; not recommended for production. Not linked.
- https://fastapi.tiangolo.com/deployment/https/ | "About HTTPS - FastAPI" | 5.2 | current | ✅ | 2026-10-29 | search. TLS termination proxy, Let's Encrypt, SNI; no uvicorn flags.
- https://www.rfc-editor.org/rfc/rfc2986 | RFC 2986 PKCS #10 | 5.2 | RFC | ✅ | 2026-10-29 | constructed RFC. s3 note 2, s4.1 CertificationRequestInfo, s4.2.
- https://www.rfc-editor.org/rfc/rfc9525 | "RFC 9525: Service Identity in TLS" | 5.2,3.5.e | RFC | ✅ | 2026-10-29 | constructed RFC. CN not used (s2), DNS-ID/IP-ID, wildcard s6.3, IP s6.4.
- https://www.rfc-editor.org/rfc/rfc6125 | RFC 6125 | 5.2 | RFC (OBSOLETE, replaced by 9525) | ✅ fetched, do not cite as current | 2026-10-29 | constructed.
- https://www.rfc-editor.org/rfc/rfc5280 | RFC 5280 | 5.2 | RFC | ✅ | 2026-10-29 | constructed. TOC only: basicConstraints 4.2.1.9, keyUsage 4.2.1.3, SAN 4.2.1.6, EKU 4.2.1.12, path validation 6.1. Not linked.
- https://flask.palletsprojects.com/en/stable/cli/ | "Command Line Interface — Flask Documentation (3.1.x)" | 5.2,2.1 | 3.1.x | ✅ | 2026-10-29 | search. No HTTPS/--cert content. Not linked.
- https://flask.palletsprojects.com/en/stable/server/ | "Development Server — Flask Documentation (3.1.x)" | 5.2 | 3.1.x | ✅ | 2026-10-29 | search. No HTTPS content. Not linked.
- Search-only, NOT fetched/cited: http://nginx.org/en/docs/http/configuring_https_servers.html (nginx.org not allowlisted); https://docs.openssl.org/3.0/man1/openssl-verify/ not seen (search returned none); https://docs.openssl.org/3.3/man1/CA.pl/ ; https://docs.openssl.org/master/man1/openssl-x509/ ; https://fastapi.tiangolo.com/deployment/manually/ ; https://fastapi.tiangolo.com/deployment/docker/
- Tracker fetched 2026-10-29: no [x] items; Vault 1.20 up; no CA/web-app/OAuth2 lab notes.
