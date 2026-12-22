# PROFILE-0015 — Configuration panel

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0014](PROFILE-0014.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Define stable keys, ranges, defaults, visibility, reset and persistence. |
| Recommended default | Preserve the host editing model. |
| Optional | Restart flags |
| Choose one | immediate write / draft commit per setting |
| Lifecycle | Discard abandoned drafts and detach bindings. |
| Compatibility | Migrate old keys and handle absence of optional menu host. |
| Clarify only if unresolved | Which options, defaults and restart rules are intended? |

**Technical acceptance**

- [ ] Change parent, reset, cancel, reopen, save and reload. Compare actual values.

**Dependencies** · [UI-0006](../docs/UI-0006.md) · [UI-0007](../docs/UI-0007.md)

## Application notes

Use the linked references for native values and exceptions.

1. Bind stable sections, keys, defaults and allowed ranges. Choose immediate native-style updates or staged edits explicitly. Label restart-only changes and enforce them in the plugin.
2. Evaluate visibility and availability against the correct values. Initialise silently. Preserve drafts through layout rebuilds. Distinguish page Cancel from dismissing a confirmation.

**Acceptance.** Exercise reset then cancel, invalid hidden settings, external edits, failed save, reload and forced host closure. Verify disabled settings have no unintended gameplay effect.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include plugin settings, conditional controls, draft save. See [UI-0006](../docs/UI-0006.md), [UI-0007](../docs/UI-0007.md), [UI-0003](../docs/UI-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–D, F–G. Record results and justify exclusions.

## Design acceptance

- [ ] Change parents, reset, cancel and reopen. Confirm dependent rows, feedback and effective saved values agree.

[DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0010](../design/LESSON-0010.md)
