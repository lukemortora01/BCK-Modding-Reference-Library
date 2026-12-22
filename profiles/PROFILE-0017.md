# PROFILE-0017 — Physical object opening a UI

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0002](PROFILE-0002.md) and [PROFILE-0013](PROFILE-0013.md) and [PROFILE-0018](PROFILE-0018.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Gate interface opening separately from pickup. |
| Recommended default | Match tablet input for a handheld reader. |
| Optional | Dedicated dock |
| Choose one | held-only / world access |
| Lifecycle | Close and release focus on owner loss. |
| Compatibility | Respect existing window and input gates. |
| Clarify only if unresolved | Must it be held to open? |

**Technical acceptance**

- [ ] Open, minimise, replace object and reopen. No orphan panel.

**Dependencies** · [OBJ-0003](../docs/OBJ-0003.md) · [UI-0003](../docs/UI-0003.md) · [ANIM-0008](../docs/ANIM-0008.md)

## Application notes

Use the linked references for native values and exceptions.

1. Keep pickup, dock and interface eligibility separate. Check the held route and window status before consuming secondary interaction. Open an independent panel for custom content.
2. Record the source instance. Close safely on source destruction, review interruption, mode or camera change. Release only owned listeners, pause and selection. Preserve native dock feedback.

**Acceptance.** Try aimed and held use, a competing modal, a rejected dock, minimisation, theme replacement and reuse after close. Check that a stale callback cannot reopen a destroyed panel.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include shop tablet, book, right-click, dock. See [OBJ-0001](../docs/OBJ-0001.md), [OBJ-0003](../docs/OBJ-0003.md), [ANIM-0002](../docs/ANIM-0002.md), [UI-0003](../docs/UI-0003.md), [UI-0004](../docs/UI-0004.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–F. Record results and justify exclusions.

## Design acceptance

- [ ] Pick up, open, minimise and redock. Verify the panel relinquishes control and the correct receiver alone acknowledges the return.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0003](../design/LESSON-0003.md)
