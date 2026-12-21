# PROFILE-0001 — Holdable object

**Preliminary proposal.** Choose fixed or derived yaw and a local hand offset. Preserve base pickup guards, withdraw from the prior owner and account for main collider delay. Pair release and destruction with joint, layer, hand and subscription cleanup.

## Acceptance scenario to run

Pick up twice in both control modes, obstruct movement and reset mid-hold. Check one held object and no stale hand state.

Keep feedback choices open pending the [Phase 4 investigation](../investigation/feedback.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include pickup, hand pose. See [OBJ-0002](../docs/OBJ-0002.md), [PHYS-0001](../docs/PHYS-0001.md), [OBJ-0003](../docs/OBJ-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E. Record results and justify exclusions.

## Design acceptance

- [ ] Take directly, turn past the counter lip and release immediately. Confirm the grip stays readable and no decorative step delays control.

[DESIGN-0001](../design/DESIGN-0001.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0007](../design/LESSON-0007.md)
