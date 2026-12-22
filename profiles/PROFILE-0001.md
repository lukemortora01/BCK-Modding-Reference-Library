# PROFILE-0001 — Holdable object

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0002](PROFILE-0002.md) and [PROFILE-0018](PROFILE-0018.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Keep one hand owner, hand offset, rotation, scale and release pose. |
| Recommended default | Follow counterpart hand and collision grace rules. |
| Optional | Two-handed visual |
| Choose one | fixed yaw / pickup-derived yaw |
| Lifecycle | Drop the joint and restore layers before rebinding. |
| Compatibility | Respect the current holder and other grab guards. |
| Clarify only if unresolved | Should it retain orientation when grabbed? |

**Technical acceptance**

- [ ] Release against a wall, then regrab once.

**Dependencies** · [OBJ-0002](../docs/OBJ-0002.md) · [PHYS-0001](../docs/PHYS-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [SFX-0002](../docs/SFX-0002.md)

## Application notes

Choose fixed or derived yaw and a local hand offset. Preserve base pickup guards, withdraw from the prior owner and account for main collider delay. Pair release and destruction with joint, layer, hand and subscription cleanup.

## Acceptance scenario to run

Pick up twice in both control modes, obstruct movement and reset mid-hold. Check one held object and no stale hand state.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include pickup, hand pose. See [OBJ-0002](../docs/OBJ-0002.md), [PHYS-0001](../docs/PHYS-0001.md), [OBJ-0003](../docs/OBJ-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E. Record results and justify exclusions.

## Design acceptance

- [ ] Take directly, turn past the counter lip and release immediately. Confirm the grip stays readable and no decorative step delays control.

[DESIGN-0001](../design/DESIGN-0001.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0007](../design/LESSON-0007.md)
