# DESIGN-0003 — Make actions forgiving and destinations specific

**Project convention** · [Approved scope 1 and 2](Design-Decisions.md). Community recommendation. Make the intended target easy to acquire and give an invalid receiver no opportunity to attach. Tune selection, held contact and release independently.

## Native evidence and limits

- [HandManager](../docs/OBJ-0001.md) uses one masked ray. A blocker can win. Controller look slows on hover. A stock group can answer for a single visible model. These findings do not establish universal aim assistance or a widened ray.
- [GrabableItem](../docs/OBJ-0003.md) retries overlaps on release, trying recent eligible entries first. CounterArea checks admission and occupancy before aligning the item in 0.1 s. [ItemBox](../docs/OBJ-0004.md) can reject a full container or an unavailable fridge receiver.
- [Held physics](../docs/PHYS-0001.md) retains body contact with damping and rotation control. [Grill placement](../docs/OBJ-0005.md) can replace the object. A visually similar countertop retains it.

**Inference.** Forgiveness often comes from the selected group, release retry and final alignment. Increasing every collider can instead take the neighbouring target away from the player.

## Implementation

For holdable, interactive, dockable, throwable and stocked objects, define the input winner with empty and occupied hands. Record which pieces are scenery, aim targets, physical obstacles and receivers. Restrict the receiver before beginning movement. Where fast travel crosses a small target, test the travelled segment against that receiver and stop tracking after a miss, deliberate throw away or state change.

[Jar](LESSON-0001.md) and [book](LESSON-0003.md) returns solve different problems. The first ignores a decorative rail for acquisition. The second rejects competing docks. [Bat](LESSON-0007.md) clearance and [bun](LESSON-0013.md) separation preserve meaningful contact elsewhere. Avoid making every rail transparent or every prop non-colliding.

**Exceptions and acceptance.** Physical obstacles, occupied stations and hazards may intentionally resist the action. Sweep centre, edge and neighbouring items. Release, throw, miss and immediately reacquire. Expect the indicated target to act once, no unrelated snap and normal contact after separation. See [interaction trials](Interaction-Standards.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Static native observations, inferred rationale and proposed checks. Mod examples retain the evidence limits of their individual lessons. No gameplay validation in this phase.

Search terms include aim tolerance, snap, receiver priority, collision grace, player convenience.

[DESIGN-0001](DESIGN-0001.md) · [OBJ-0001](../docs/OBJ-0001.md) · [OBJ-0003](../docs/OBJ-0003.md) · [OBJ-0004](../docs/OBJ-0004.md) · [OBJ-0005](../docs/OBJ-0005.md) · [PHYS-0001](../docs/PHYS-0001.md) · [PHYS-0002](../docs/PHYS-0002.md) · [LESSON-0001](LESSON-0001.md) · [LESSON-0003](LESSON-0003.md) · [LESSON-0007](LESSON-0007.md) · [LESSON-0013](LESSON-0013.md)
