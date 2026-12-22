# LESSON-0015 — Follow the object through the next action

**Origin** · Native onion preparation, burger assembly and evaluation on [BCK-80c15acf](../compatibility/ARCH-0001.md). Related project evidence from [Fridge Expansion and Bananas4Burgies](../docs/ING-0008.md). Search terms include onion state, preparation mismatch and next action.

**Requirement.** A player who selects a cooking stage should see that choice carried through assembly and judged against the corresponding request.

**Problem.** Stopping a check when the burger accepts the ingredient misses a distinction. The native dish groups onions for capacity, while an order distinguishes two edible states. This is a gap in a placement-only test. No mod failure or user rejection is asserted.

**Native evidence.** [ING-0002](../docs/ING-0002.md) maps FullOnion 12 to SlicedOnion 13 on the board. [ING-0003](../docs/ING-0003.md) records 13 → CaramelizedOnion 34 → BurntOnion 35. [ING-0004](../docs/ING-0004.md) documents the onion-family admission limit. [ING-0005](../docs/ING-0005.md) identifies the requested-ID check and the special burnt case. Presence of 13 cannot satisfy a request for 34. Burnt onion can suppress the missing-onion result while still incurring BurntFood.

**Project comparison.** Fridge Expansion 0.5.7 Bacon.cs and Orders.cs distinguish bacon stages and test the egg family separately. Bananas4Burgies 0.5.1 Cutting.cs distinguishes whole fruit from cut, uncooked portions. Cut output alone establishes no viewer ordering route. These examples establish local choices only.

**Proposed alternative and rationale.** Test each intended transition, then change just the served state. That comparison separates physical admission from fulfilment. Do not impose one family's substitution or penalty rules on another.

**Acceptance check.** Start each trial with a separate valid burger and a request for caramelized onion. Hold all other requirements constant. Compare 34, 13, 35 and no onion. Check the displayed layer against the actual served ID, the required-ingredient result and the burnt result separately. In another trial add 13 and attempt 34 on the same dish. Verify the second onion is refused and the first remains. Record other mods and deviations.

**Evidence and limits.** Static native findings and versioned project source observations. The proposed matrix has not been run in game. See [evidence scope](../investigation/design-evidence.md).

**Related** · [DESIGN-0006](DESIGN-0006.md) · [OBJ-0005](../docs/OBJ-0005.md) · [PROFILE-0005](../profiles/PROFILE-0005.md) · [PROFILE-0010](../profiles/PROFILE-0010.md) · [PROFILE-0019](../profiles/PROFILE-0019.md)
