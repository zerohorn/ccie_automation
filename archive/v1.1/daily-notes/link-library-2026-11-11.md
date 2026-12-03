# Link library addendum — 2026-11-11 (unit 27, 2.8.d-f Terraform)
(Merge into daily-notes/link-library.md; saved separately.)

## Verified 2026-11-11

All fetched via WebFetch this run; final URL = URL listed (no redirects reported). Provenance: search = verbatim in this run's search results; harvested = href on a fetched page.

- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/state | "terraform state commands reference | Terraform | HashiCorp Developer" | 2.8.f | v1.13.x | ✅ | 2026-11-11 | search. Subcommands identities/list/mv/pull/replace-provider/rm/show; forced backups on modifying cmds.
- https://developer.hashicorp.com/terraform/language/v1.12.x/data-sources | "Query data from external sources | Terraform | HashiCorp Developer" | 2.8.d | v1.12.x | ✅ | 2026-11-11 | search. Read at plan/refresh; deferred if unknown args or depends_on; meta-args; local-only data sources.
- https://developer.hashicorp.com/terraform/language/state/refactor | "Refactor Terraform state | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | search. removed/import blocks (>=1.7), state mv called legacy.
- https://developer.hashicorp.com/terraform/language/import | "Import resources overview | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | harvested-from refactor page. Import block workflow, -generate-config-out.
- https://developer.hashicorp.com/terraform/language/block/moved | "moved block reference for the Terraform configuration language" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | harvested-from refactor page. from/to; renames before plan, no destroy.
- https://developer.hashicorp.com/terraform/language/block/removed | "removed block reference | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | harvested-from refactor page. from, lifecycle destroy=false, provisioners need when.
- https://developer.hashicorp.com/terraform/language/block/import | "import block reference | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | harvested-from import overview. to/id/identity/for_each/provider; ID known at plan.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/state/rm | "terraform state rm command reference | Terraform | HashiCorp Developer" | 2.8.f | v1.13.x | ✅ | 2026-11-11 | harvested-from state cmds page. Forget not destroy; -dry-run; removed block alternative.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/state/mv | "terraform state mv command reference | Terraform | HashiCorp Developer" | 2.8.f | v1.13.x | ✅ | 2026-11-11 | harvested-from state cmds page. Rename/module/count/for_each examples and shell quoting.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/plan | "terraform plan command reference | Terraform | HashiCorp Developer" | 2.8.e-f | v1.13.x | ✅ | 2026-11-11 | search. Modes normal/destroy/refresh-only; -replace, -target exceptional, -out, -detailed-exitcode 0/1/2, -lock.
- https://developer.hashicorp.com/terraform/language/v1.14.x/state/purpose | "State | Terraform | HashiCorp Developer" (heading "Purpose of Terraform State") | 2.8.f | v1.14.x | ✅ | 2026-11-11 | search. Mapping, metadata, performance, syncing; sync on every plan/apply.
- https://developer.hashicorp.com/terraform/language/state/backends | "Backends: State Storage and Locking | Terraform | HashiCorp Developer" | 2.8.f | v1.17.x | ✅ | 2026-11-11 | search. Local backend default (JSON file, system API locks); push risks.
- https://developer.hashicorp.com/terraform/cli/v1.13.x/commands/import | "terraform import command reference | Terraform | HashiCorp Developer" | 2.8.f | v1.13.x | ✅ | 2026-11-11 | search. ADDRESS ID syntax; recommends import block; -parallelism default 10.
- https://www.ciscolive.com/c/dam/r/ciscolive/emea/docs/2025/pdf/BRKDCN-2607.pdf | "Introduction to Infrastructure as Code for ACI using Terraform" (BRKDCN-2607) | 2.8 | CL EMEA 2025; aci 2.11.1-2.13.0, TF 1.9.3 | ✅ | 2026-11-11 | search. Import ID = full DN, import block for aci_vrf, -generate-config-out, aci_rest_managed dn/class_name/content, S3 backend, never edit state.
- https://github.com/CiscoDevNet/terraform-provider-aci/releases | "Releases · CiscoDevNet/terraform-provider-aci · GitHub" | 2.8,3.1 | latest v2.20.0 (lab 2.17.0) | ✅ (re-verified) | 2026-11-11 | search (earlier 2026-11-02). aci_rest_managed import fixes 2.13/2.14/2.15/2.18.

## Seen in search results, not fetched/cited
- https://developer.hashicorp.com/terraform/cli/commands/refresh ; https://developer.hashicorp.com/terraform/language/import/generating-configuration ; https://developer.hashicorp.com/terraform/cli/v1.13.x/import ; https://developer.hashicorp.com/terraform/cli/v1.13.x/import/usage ; https://developer.hashicorp.com/terraform/language/v1.13.x/modules/develop/refactoring ; https://developer.hashicorp.com/terraform/language/v1.11.x/block/import ; https://pkg.go.dev/github.com/CiscoDevNet/terraform-provider-aci/v2 ; https://netascode.cisco.com/docs/start/aci/introduction/
- No registry.terraform.io or GitHub docs URL for the aci_tenant data source surfaced in search (only blogs/third-party).
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-11-11: no [x] items.
