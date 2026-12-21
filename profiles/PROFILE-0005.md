# PROFILE-0005 — Stackable object

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Validate receiver, layer count, support height and removal order. |
| Recommended default | Use dish content for burger layers. |
| Optional | Extra rotation variation |
| Choose one | retained body / reconstructed layer |
| Lifecycle | Release owned meshes and restore suppressed collisions. |
| Compatibility | Preserve foreign layers and count modifiers. |
| Clarify only if unresolved | Do layers remain individually removable? |

**Technical acceptance**

- [ ] Insert two equal units, remove one and compare count, hitbox and appearance.

**Dependencies** · [OBJ-0005](../docs/OBJ-0005.md) · [ING-0004](../docs/ING-0004.md) · [ANIM-0005](../docs/ANIM-0005.md)

## Application notes

Choose retained bodies or reconstructed contents. Define receiver eligibility, repeated ID rotation, height, contamination propagation, collider growth and visual cleanup.

## Acceptance scenario to run

Stack repeated and mixed IDs, reject an invalid item and clear the stack. Compare inventory with visible counts and trigger bounds.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include content, height. See [OBJ-0005](../docs/OBJ-0005.md), [OBJ-0003](../docs/OBJ-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–D, F. Record results and justify exclusions.

## Design acceptance

- [ ] Add and remove layers at the edge. Support, count and the next target remain clear during and after feedback.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0015](../design/LESSON-0015.md)
