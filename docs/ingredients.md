# Ingredient routes and implementation guide

[Build BCK-80c15acf](../compatibility/ARCH-0001.md) · Static native traces. Choose the closest row, then check the receiver, order and teardown paths below. These are alternative outcomes. Consumption, disposal and impact do not all occur on the same item.

| Start in level1 | Preparation and placement | Order and evaluation |
| --- | --- | --- |
| BunArea 11910, FullBun 1 | Cut to bottom 3 and top 2. Remove both to clear the board. Start the dish with 3, add a filling and finish with 2. | Required structure differs from the served check. Top presence marks readiness. Missing requested fillings can still fail. |
| TomatoCrate 11782, FullTomato 14 | Return whole, or cut to 15. The sampled grill excludes tomato. A whole tomato impact can instead produce 41 and a ketchup-coloured mess. | Request 15, check presence or ExtraTomato. A damaged 41 cannot replace 15 and the board refuses it. |
| OnionCrate 12048, FullOnion 12 | Cut to 13. Serve sliced or grill to 34, then 35 on burn. Replacing the playable item on the board or grill requires state transfer. | 13 and 34 are separately requestable. A negative 13 covers the family. Burnt 35 avoids the missing-onion branch but still fails as burnt. |
| RawMeatArea 11842, RawMeat 4 | Return raw or heat through 5, 6, 7 to 8. Fully smash before the first transition to branch to 39 then 40. | Raw is physically admissible on a burger but absent from the native random patty pool. Compare requested level, raw, missing, wrong style and burnt separately. |
| RawVeganArea 12232, RawVegan 9 | Heat to 10 then 8. It shares a burnt ID with regular meat. | A request for 10 with 9 served uses the RawMeat failure. Do not infer original protein from ID 8 alone. |
| CheeseArea 12176, SlicedCheese 18 | Direct burger layer, or chop to salad cheese 46 after unlock. An open fridge can supply 27. | Cheese counts span the family. A stale piece can satisfy the count and still fail freshness. |
| SauceBottle, e.g. KetchupSauce 50 | Keep the bottle. Revalidate the open dish and resolve replacement or combination before application. | Evaluate the combined ID. Avoided 50 covers the sauce family. |

## Follow one route

1. Match [ID, category and layer](ING-0001.md) to [container and capacity](STOCK-0001.md). Review [held transforms](OBJ-0002.md), [physical contact](PHYS-0001.md), [returns](OBJ-0004.md) and [feedback](catalogue.md).
2. Follow [board](ING-0002.md), [grill or pan](ING-0003.md) and [freshness](STOCK-0002.md). Then check [admission and sauce rules](ING-0004.md) and [stack geometry](OBJ-0005.md). Account for each change of object identity.
3. Compare [random](ING-0007.md) and [viewer](LIVE-0001.md) requests. Check the [icon](UI-0001.md), [evaluator](ING-0005.md) and [rating](ING-0006.md) separately. A displayed ingredient is not evidence of a working score rule.
4. For discarded items trace [trash, explosion, paper and reset](PHYS-0003.md), [shrink and disposal](ANIM-0012.md) and [room replacement](ARCH-0006.md). Test closed cover and deadzone separately. Do not register every impact as a splatter.
5. Start with [standard ingredient](../profiles/PROFILE-0019.md). Add [stock container](../profiles/PROFILE-0020.md), [choppable](../profiles/PROFILE-0008.md), [cookable](../profiles/PROFILE-0009.md) and [orderable](../profiles/PROFILE-0010.md) profiles. Compare [project-owned implementations](ING-0008.md) only for the relevant variant.

## Proposed end-to-end acceptance test

Use [LESSON-0015](../design/LESSON-0015.md) to distinguish preparation requirements from the onion-family capacity rule.

In a clean test kitchen log IDs and active counts at each transition. Take one onion, return it, take again, cut, grill to 34, assemble and serve against a matching request with all other requirements satisfied. Check exactly one stock decrement, one playable portion, no stale slot, one topping and no missing-onion failure. Repeat with 13, then 35, then an avoided onion. Separately discard the loose portion, clean a tomato spill and switch themes mid-transfer. Confirm inventory recovery, no duplicate callbacks and no retained audio. Record build, mode, unlocks and mod set. No test here has been executed.
