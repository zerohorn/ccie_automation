# Link library addendum — 2026-11-13 (weekly review 7, units 25-28)
(Merge into daily-notes/link-library.md; saved separately.)

## Re-verified 2026-11-13

All fetched via WebFetch this run; no cross-host redirects reported. All are library candidates from the 2026-11-09 to 2026-11-12 addenda, re-verified.

- https://pubhub.devnetcloud.com/media/genie-docs/docs/cli/genie_diff.html | "Genie Diff — Genie Documentation" | 3.3.b | unversioned | ✅ | 2026-11-13 | library re-verified. --exclude, --no-default-exclusion; verification_datafile.yaml ($VIRTUAL_ENV/genie_yamls/<os>/) and pts_datafile.yaml (two different paths shown on page); pairing by filename only inferable from examples.
- https://pubhub.devnetcloud.com/media/genie-docs/docs/cli/genie_learn.html | "Genie Learn — Genie Documentation" | 3.3.b | unversioned | ✅ | 2026-11-13 | library re-verified. _ops.txt/_console.txt/_exception.txt, connection_<dev>.txt; "Feature not yet developed for this os".
- https://pubhub.devnetcloud.com/media/genie-docs/docs/cli/genie_parse.html | "Genie Parse — Genie Documentation" | 3.3.b | unversioned | ✅ | 2026-11-13 | library re-verified. --output (else prints JSON), --raw, --fuzzy; <dev>_<cmd>_parsed.txt/_console.txt.
- https://pubhub.devnetcloud.com/media/genie-docs/docs/cookbooks/ops.html | "1. Summary — Genie Documentation" | 3.3.b | unversioned | ✅ | 2026-11-13 | library re-verified. learn('all') dict, interface.learn() + .info, after.diff(before), get_ops_exclude, pickle/Base.unpickle. Does not show device.learn('interface') single-feature form.
- https://pubhub.devnetcloud.com/media/pyats/docs/aetest/structure.html | "Script Structure — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified. Setup failure blocks tests; one setup/cleanup per testcase; one CommonSetup/CommonCleanup per script.
- https://pubhub.devnetcloud.com/media/pyats/docs/aetest/results.html | "Section Results — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified.
- https://pubhub.devnetcloud.com/media/pyats/docs/aetest/steps.html | "Section Steps — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified.
- https://pubhub.devnetcloud.com/media/pyats/docs/aetest/run.html | "Running TestScripts — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified. Page does not state testbed is required standalone; Easypy testbed None without --testbed-file; standalone no archive.
- https://pubhub.devnetcloud.com/media/pyats/docs/results/rollup.html | "Results Rollups — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified.
- https://pubhub.devnetcloud.com/media/pyats/docs/easypy/jobfile.html | "Jobfile & Tasks — pyATS Documentation" | 3.3.c | undated | ✅ | 2026-11-13 | library re-verified.
- https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2025/pdf/BRKDCN-2607.pdf | "Introduction to Infrastructure as Code for ACI using Terraform" (BRKDCN-2607) | 2.8 | CL EMEA 2025 | ✅ | 2026-11-13 | library re-verified. DN import, aci_vrf import block, plan -generate-config-out, "Never modify state file directly".
- https://developer.hashicorp.com/vault/docs/secrets/kv | "KV - Secrets Engines | Vault | HashiCorp Developer" | 5.4 | latest | ✅ | 2026-11-13 | library re-verified. data/ metadata/ undelete/ destroy/; default 10 versions.
- https://developer.hashicorp.com/vault/docs/auth/approle/approle-pattern?in=vault%2Fauth-methods | "Best practices for AppRole authentication | Vault | HashiCorp Developer" | 5.4 | latest | ✅ | 2026-11-13 | library re-verified. secret_id_num_uses default 0, recommend 1; failed unwrap = likely compromise.
- https://developer.hashicorp.com/vault/docs/concepts/response-wrapping | "Response Wrapping | Vault | HashiCorp Developer" | 5.4 | latest | ✅ | 2026-11-13 | library re-verified. Expired TTL can also cause unwrap failure.
- https://developer.hashicorp.com/vault/docs/concepts/policies | "Policies | Vault | HashiCorp Developer" | 5.4 | latest | ✅ | 2026-11-13 | library re-verified. Also lists subscribe and recover capabilities; + since Vault 1.1.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/state/rm | "terraform state rm command reference | Terraform | HashiCorp Developer" | 2.8.f | v1.13.x | ✅ | 2026-11-13 | library re-verified.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/plan | "terraform plan command reference | Terraform | HashiCorp Developer" | 2.8.e-f | v1.13.x | ✅ | 2026-11-13 | library re-verified.
- https://developer.hashicorp.com/terraform/language/block/import | "import block reference | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-13 | library re-verified. id XOR identity; page lists identity type inconsistently.
- https://developer.hashicorp.com/terraform/language/v1.12.x/data-sources | "Query data from external sources | Terraform | HashiCorp Developer" | 2.8.d | v1.12.x | ✅ | 2026-11-13 | library re-verified. depends_on = wait for dependency operations (not unconditional apply-time read).
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-11-13: no [x] items; no weak: lines.
