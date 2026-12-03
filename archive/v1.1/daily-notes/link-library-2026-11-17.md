# Link library addendum — 2026-11-17 (unit 30, 2.9.b NSO YANG)
(Merge into daily-notes/link-library.md; saved separately.)

## Verified 2026-11-17
All fetched via WebFetch this run; no cross-host redirects reported. NSO URLs harvested-from https://nso-docs.cisco.com/llms.txt (seed hub, now ✅ fetched 2026-11-17; index covers unversioned + NSO 6.6, 6.5, 6.4; ~150 entries for 6.5). Pages are raw markdown (.md).

- https://nso-docs.cisco.com/llms.txt | NSO docs llms.txt index | 2.9,3.1 | 6.6/6.5/6.4 | ✅ (hub) | 2026-11-17 | seed re-verified.
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/yang.md | "YANG" | 2.9.b | NSO 6.5 | ✅ | 2026-11-17 | harvested-from llms.txt. Sections: Leaf/Leaf-list/Container/List Nodes, typedef, grouping, choice, augment, Integrity Constraints (must + error-message, unique), The when statement (node removed when false; tailf:dependency), More on leafrefs (../host/name, current() predicates, deref() extension, confdc --strict-yang), union widest last, inet-types --addloadpath ${NCS_DIR}/etc/ncs, config false, tailf:default-ref, ncsc -c / --get-info / --yangpath. No require-instance, no presence, no ordered-by.
- https://nso-docs.cisco.com/guides/nso-6.5/development/introduction-to-automation/develop-a-simple-service.md | "Develop a Simple Service" | 2.9.a,2.9.b | NSO 6.5 | ✅ | 2026-11-17 | harvested. ncs-make-package --service-skeleton python dns-config; layout; uses ncs:service-data; ncs:servicepoint; leaf-list device leafref /ncs:devices/ncs:device/ncs:name; make -C dns-config/src; packages reload; commit dry-run.
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/implementing-services.md | "Implementing Services" | 2.9.a,2.9.b | NSO 6.5 | ✅ | 2026-11-17 | harvested. Service model captures inputs + validation; mandatory, pattern; deref() only in XML template; no when/must.
- https://nso-docs.cisco.com/guides/nso-6.5/development/introduction-to-automation/cdb-and-yang.md | "CDB and YANG" | 2.9.b | NSO 6.5 | ✅ | 2026-11-17 | harvested. ncsc -> .fxs via make -C src/ (-o ../load-dir/...); packages reload result true; show ncs-state loaded-data-models data-model X; init XML files. No leafref/must.
- https://nso-docs.cisco.com/guides/nso-6.5/resources/man/ncsc.1.md | "ncsc" | 2.9.b | NSO 6.5 | ✅ | 2026-11-17 | harvested. -c -o, --yangpath, --strict-yang (deref), -W/-E, --list-errors; YANG 1.1 exceptions: empty in leaf-list, anydata, leafref in union unvalidated, old submodule scoping.
- https://nso-docs.cisco.com/guides/nso-6.5/resources/man/ncs-make-package.1.md | "ncs-make-package" | 2.9 | NSO 6.5 | ✅ | 2026-11-17 | harvested. --service-skeleton java|java-and-template|python|python-and-template|template; --no-test; --dest; --build.
- https://nso-docs.cisco.com/guides/nso-6.5/administration/management/package-mgmt.md | "Package Management" | 2.9 | NSO 6.5 | ✅ | 2026-11-17 | harvested. packages reload output; show packages package X oper-status (file-load-error, error-info "Unknown servicepoint"); CDB upgrade; packages reload dry-run / force; load-path in ncs.conf.
- https://www.rfc-editor.org/rfc/rfc7950 | "RFC 7950: The YANG 1.1 Data Modeling Language" | 2.4,2.6,2.9.b | RFC | ✅ (partial read) | 2026-11-17 | library re-verified. FETCH CAP: page text 111,253 chars; only TOC, changelog, s1-s7.1 readable (offset 60000 = s4.2.6-s7.1). s7.5.3/7.21.5/9.9 bodies NOT readable (contradicts 2026-10-15 note). Changelog: when/if-feature illegal on list keys; require-instance allowed in leafref.
- https://www.rfc-editor.org/rfc/inline-errata/rfc7950.html | (search result) | 2.9.b | RFC | fetched: text 113,422 chars, same cap; not linked | 2026-11-17 | search.

## Unfetched NSO 6.5 candidates harvested from llms.txt (unverified)
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/templates.md ("Templates", for 2.9.a)
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/services.md ("Services")
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/packages.md ("Packages")
- https://nso-docs.cisco.com/guides/nso-6.5/development/advanced-development/developing-services/services-deep-dive.md
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/nso-virtual-machines/nso-python-vm.md ("NSO Python VM", for 2.9.d)
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/api-overview/python-api-overview.md
- https://nso-docs.cisco.com/guides/nso-6.5/administration/management/system-management/log-messages-and-formats.md
- https://nso-docs.cisco.com/guides/nso-6.5/resources/man/ncs_cli.1.md ; .../man/ncs_load.1.md ; .../man/ncs.1.md ; .../man/tailf_yang_extensions.5.md ; .../man/tailf_yang_cli_extensions.5.md
- https://nso-docs.cisco.com/guides/nso-6.5/operation-and-usage/cli/introduction-to-nso-cli.md ; .../cli/cli-commands.md
- Note: "Actions" page not in the 6.5 section of llms.txt (only unversioned and 6.6) — relevant for 2.9.c.
- Search-only, NOT cited (not allowlisted): docs.yumaworks.com YANG constraints; mailarchive.ietf.org errata threads; ftp.u-strasbg.fr rfc7950.txt mirror.
- Tracker fetched 2026-11-17: no [x] items; NSO still fully unbuilt.
