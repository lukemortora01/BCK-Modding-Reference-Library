# PROFILE-0021 — Customer skin

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Map appearance identity, eligible pools, explicit selection, mesh and avatar fallbacks. |
| Recommended default | Preserve native rank, seasonal and reserved restrictions independently. |
| Optional | Selectable chat alias |
| Choose one | breed identity / special gameplay outfit for a single requested change |
| Lifecycle | Release owned visuals on departure and refresh eligibility on theme change. |
| Compatibility | Avoid global rank mutations, duplicate IDs and replacing another skin list. |
| Clarify only if unresolved | Random, explicit or reserved selection? Persist across visits? |

**Technical acceptance**

- [ ] Compare permitted and denied requests, random spawn, missing asset and next visit after theme switch.

**Dependencies** · [CUST-0005](../docs/CUST-0005.md) · [CUST-0006](../docs/CUST-0006.md) · [CUST-0007](../docs/CUST-0007.md) · [LIVE-0004](../docs/LIVE-0004.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0011](../design/LESSON-0011.md)

## Design acceptance

- [ ] Check the same appearance at the window and in the avatar. Inspect clipping and outfit visibility in two themes.

For visible model work inherit [PROFILE-0024](PROFILE-0024.md). Match the [native slots](../modelling/MODEL-0002.md) before testing expression and outfit changes.
