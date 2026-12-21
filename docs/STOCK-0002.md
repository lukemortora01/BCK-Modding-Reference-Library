# STOCK-0002 — Customer freshness and fridge staleness

There are two independent paths to DeliveryFail.Unfresh. One tracks food across customer arrivals. The other produces a distinct cheese ID.

## Customer boundary

CustomerManager.LIJHFGACMDI invokes callbackCustomerSpawnDespawn(true) after Spawn. OnCustomerDespawn clears the customer and signals false. GrabableItem.Start subscribes PNOCPLOFMFK and OnDestroy removes it. Only true calls SetUnfresh.

- In SetUnfresh the flag branch includes 2, 3, 5–7, 10, 13, 15, 17, 18, 27, 34, 39, 46, 91, 92 and 102–104. Whole vegetables, raw patties and full buns are outside this branch. A new enum value has no automatic coverage.
- Dish 19, Tray 25 and Bowl 45 delegate to ServingContainer.SetContentUnfresh. DishContent.HENJELJILCJ needs content other than toothpick, fork, cookie, cups or cards.
- CuttingArea.ReceiveItem and GrillArea.ReceiveItem capture incoming flags. StoragedItem.BIGPECFHFFJ checks board, pan or grill flags after creating a hand item. DishContent.EHKCHFFLGDI accumulates unfresh and dirty separately. Do not assume a stationary display gets the same subscription as a GrabableItem. Test a customer arriving while food stays on each appliance.

## Open fridge

FridgeDoor.Update accumulates deltaTime while open and below 30 seconds, invoking callbackStaleFood on reaching 30. ResetTimeToStale zeros the timer. MAPMFNFADFF and the close callback PDGAJEFGAOM include reset paths. StoragedCheese.Start subscribes BJADLKCLIDN and OnDestroy removes it. The callback latches nextCheeseWillBeStale, swaps mesh, punches and plays WiltCheese once while latched.

StoragedCheese.Interact chooses StaleCheese 27 or SlicedCheese 18 before NBPPLNPODGL restores the fresh display if latched and resets the timer, then delegates to stock interaction. CustomerController.MDNKEKLOKFI tests the unfresh flag **or** ID 27. Changing the mesh alone will miss the penalty.

**Proposed checks.** Compare a whole and sliced onion across arrival, then a ready dish. Open for just under and over 30 seconds, withdraw twice and inspect both IDs. Check dirty and unfresh together, removal on restock and replacement during a timer.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Native evidence from Assembly-CSharp.dll (global namespace) or named asset records. [Member tokens](../index/symbols.json) identify the inspected declarations. No gameplay tests run.

Search terms include old food, unfresh, dirty, cheese wilt, fridge timer. See [STOCK-0001](../docs/STOCK-0001.md), [OBJ-0004](../docs/OBJ-0004.md), [ING-0002](../docs/ING-0002.md), [ING-0005](../docs/ING-0005.md).
