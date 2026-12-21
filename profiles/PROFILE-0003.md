# PROFILE-0003 — Dockable object

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0001](PROFILE-0001.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Validate receiver, availability and item before committing once. |
| Recommended default | Reuse counter admission and alignment for equivalent docks. |
| Optional | Flight interception |
| Choose one | exclusive dock / shared counter policy |
| Lifecycle | Forget stale overlaps and clear both owners on removal. |
| Compatibility | Reject foreign receivers before changing occupancy. |
| Clarify only if unresolved | Exclusive hooks or any valid counter? Allow thrown returns? |

**Technical acceptance**

- [ ] Release into two overlaps then remove the dock mid-align. No duplicate or stale attachment.

**Dependencies** · [OBJ-0003](../docs/OBJ-0003.md) · [ANIM-0002](../docs/ANIM-0002.md) · [SFX-0002](../docs/SFX-0002.md)

## Application notes

Select the dock admission list and any separate item-side restrictions. Track occupancy, target offsets and parent. Define scale on withdrawal, clear overlaps after replacement and handle a destroyed dock.

## Acceptance scenario to run

Try a wrong dock, occupied slot, overlapping receivers and a thrown return. Change theme while attached.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include dock, snap, undock. See [OBJ-0003](../docs/OBJ-0003.md), [PHYS-0001](../docs/PHYS-0001.md), [ARCH-0004](../docs/ARCH-0004.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E. Record results and justify exclusions.

## Design acceptance

- [ ] Try the centre, each edge, an occupied receiver and an unrelated surface. Only the intended free dock aligns and acknowledges once.

[DESIGN-0001](../design/DESIGN-0001.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0003](../design/LESSON-0003.md)
