# Phase 4 handoff — animation and sound

These are call sites identified in Phase 3. No standalone animation or sound findings are claimed. Trace timing, cue identity, interruption, disable, pooling and destruction before assigning ANIM or SFX IDs.

| Entry | Native starting points | Questions |
| --- | --- | --- |
| [Pickup and throw](../docs/PHYS-0001.md) | GrabableItem.Throw, HoldingPoint.LayBackToThrow | Which cues survive a snap, a quick release or a cancelled throw? |
| [Dock and tablet](../docs/OBJ-0003.md) | CounterArea.PlaySound, GrabableItem.LerpToPoint, ShoppingTablet.NNBLOJEIOIB, UIShopCanvas.DisplayShop and PressCloseShopPanel | Verify spawn suppression, hover fade, completion callbacks and panel close paths. |
| [Stock](../docs/OBJ-0004.md) | StoragedItem.ReturnToOrigin, ItemBox.PlaySound, Cardbox.LerpToItemBox | Check rapid withdrawal during return and replacement of animated slots. |
| [Grill and stacks](../docs/OBJ-0005.md) | GrillArea.ChangeGrillContent, DishArea.BGCHLPOFOIJ, ServingContainer.CJKHOGAGBFI | Separate admission failure, successful placement and repeated content feedback. |
| [Bottle and bell](../docs/OBJ-0006.md) | SauceBottle.DCKNMJEJJNH and JBNCAPMDOFC, Bell.NIMOMFDIHLJ | Check invalid targets, cancelled rotation and repeated input. |
| [Cleanup](../docs/PHYS-0003.md) | Splat.FEJHCJJJLNL, PaperSheet.AbsorbSplat, Trash.APDIOJPIKCG | Check loop stopping, shrink during appearance and interrupted disposal. |
| [Impact](../docs/PHYS-0004.md) | CrossbowBolt.JACIIBJCKHD and GKLOIDJEOBB | Compare first contact, bounce, stick and retrieval. |
