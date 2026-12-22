# STOCK-0001 — Capacity, depletion and refill order

ItemBox.Awake gathers StoragedItem children **including inactive ones**, assigns their container and caches stock. Capacity comes from the array. The table counts matching components by descending the Transform children in level1 and reading the unlimitedItems flag. These are serialized examples before mods or runtime changes.

| Object | Box component | Admitted ID | Slots | Example slot component |
| --- | --- | --- | --- | --- |
| BunArea | 11910 | FullBun 1 | 6 | 11577 |
| TomatoCrate | 11782 | FullTomato 14 | 5 | 11930 |
| OnionCrate | 12048 | FullOnion 12 | 5 | 11864 |
| LettuceArea | 12462 | FullLettuce 16 | 4 | 11565 |
| RawMeatArea | 11842 | RawMeat 4 | 7 | 11595 |
| RawVeganArea | 12232 | RawVegan 9 | 6 | 11600 |
| CheeseArea | 12176 | SlicedCheese 18 | 1 unlimited | 12084 |

## Direction and ownership

- InteractFromStoragedItem searches forward for activeSelf. With none active it ends without spawning. GetFirstFreeSlotTransform and Refill search backwards for inactive entries. Refill activates, calls ReturnToOrigin and checks the requested count **after** incrementing. Guard zero and negative requests in custom code.
- HasRefilleableFreeSlot returns false for unlimited stock. Manual return can still succeed via the separate [admission path](OBJ-0004.md). An onion can be returned whole to 12048. SlicedOnion 13 fails its ID list. A cooked patty likewise fails 11842. Check the fridge collider before an otherwise valid return.
- RestoreArea(false) calls Refill(int.MaxValue, null) except in Tutorial or demo. True skips refill. Refill exits for unlimited. RefillAnimatedUnit only checks availability in this body. It does not add a unit.
- Keep [door respawns](ARCH-0006.md), [carton transfers](ANIM-0006.md) and [manual returns](ANIM-0003.md) separate. A door callback alone does not establish a kitchen box refill.

**Proposed test.** Empty the box, take again, refill one and compare first and last indices. Test a full return, disabled fridge, interrupted transfer and fresh theme instance. For extra slots assign container ownership and update the cached array exactly once per live box. Verify group outline, sound, pose and physical clearance.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Native evidence from Assembly-CSharp.dll (global namespace) or named asset records. [Member tokens](../index/symbols.json) identify the inspected declarations. No gameplay tests run.

Search terms include stock capacity, finite slots, unlimited cheese, reverse refill. See [OBJ-0004](../docs/OBJ-0004.md), [ARCH-0006](../docs/ARCH-0006.md), [ANIM-0003](../docs/ANIM-0003.md), [ANIM-0006](../docs/ANIM-0006.md), [SFX-0002](../docs/SFX-0002.md), [STOCK-0002](../docs/STOCK-0002.md).
