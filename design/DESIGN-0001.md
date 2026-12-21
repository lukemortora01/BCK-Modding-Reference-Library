# DESIGN-0001 — Interaction observations for Phase 9

These are observations from static code and assets. The intended feel and designer motives remain inferred.

| Native evidence | Inferred rationale | Proposed gameplay check |
| --- | --- | --- |
| HandManager uses one masked camera ray. FirstPersonLook reduces pad response on hover. | Slower aim may help keep a small target selected. | Sweep across the same shelf on pad and mouse. |
| Box stock uses group outline and takes the first active slot. | A player can target the group without choosing a specific model. | Aim at each visible unit and compare withdrawal order. |
| A blocker can stop selection. A layer-0 decoration is outside the sampled mask. | The visible mesh and the functional target can be tuned separately. | Check both sides of a crate, including gaps. |
| Overlaps are retried at release and counters begin a 0.1 second snap. Dish detection grows with content. | Placement may tolerate coarse alignment. | Record misses near edges and reverse overlap order. |
| Held bodies retain collisions but use high damping, rotation control and distance recovery. | The game balances physical contact against recoverability. | Trap a held object behind a shelf and observe the correction. |
| Door resets exclude held items. Ordinary global reset and area ownership differ. | Implicit handling can preserve an item being carried. | Compare the same carried item across both reset routes. |

For Phase 9, record device, frame rate, theme, camera, item, exact action and exceptions. Keep proposed usability guidance separate from measured behaviour.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Native evidence from Assembly-CSharp.dll (global namespace) or named asset records. [Member tokens](../index/symbols.json) identify the inspected declarations. No gameplay tests run.

Search terms include forgiving input, selection priority, snapping, physical realism. See [OBJ-0001](../docs/OBJ-0001.md), [OBJ-0003](../docs/OBJ-0003.md), [OBJ-0004](../docs/OBJ-0004.md), [OBJ-0005](../docs/OBJ-0005.md), [PHYS-0001](../docs/PHYS-0001.md), [PHYS-0002](../docs/PHYS-0002.md).

See [DESIGN-0003](DESIGN-0003.md) for Phase 9 applications, mod comparisons, exceptions and acceptance criteria.
