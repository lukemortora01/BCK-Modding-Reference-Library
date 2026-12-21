# PROFILE-0003 — Dockable object

**Preliminary proposal.** Select the dock admission list and any separate item-side restrictions. Track occupancy, target offsets and parent. Define scale on withdrawal, clear overlaps after replacement and handle a destroyed dock.

## Acceptance scenario to run

Try a wrong dock, occupied slot, overlapping receivers and a thrown return. Change theme while attached.

Keep feedback choices open pending the [Phase 4 investigation](../investigation/feedback.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include dock, snap, undock. See [OBJ-0003](../docs/OBJ-0003.md), [PHYS-0001](../docs/PHYS-0001.md), [ARCH-0004](../docs/ARCH-0004.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E. Record results and justify exclusions.

## Design acceptance

- [ ] Try the centre, each edge, an occupied receiver and an unrelated surface. Only the intended free dock aligns and acknowledges once.

[DESIGN-0001](../design/DESIGN-0001.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0003](../design/LESSON-0003.md)
