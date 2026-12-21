# Ingredient example binaries

The supplied example ZIPs contain compiled plugins without C# source. The following are static assembly observations only. Source correspondence, target game version, active patch binding and gameplay remain unknown. These observations are excluded from native symbol and mod-source counts.

| Example and DLL | Exact member location in that DLL | Observation |
| --- | --- | --- |
| FriedEgg · BurgiesChickenMod.dll | BurgiesChickenMod.EggOrderSystem.BeforeScore and AfterScore, MethodDef rows 72–73 | Checks order and dish marker count, tracks failed instance IDs and calls ReceiveDeliveryFail. The later method reflects customerFinalStars. Check for conflicts with review UI and reward calculation. |
| Pickles · BurgiesPickleMod.dll | BurgiesPickleMod.PickleSauceApplyPatch.Prefix and Postfix, rows 91–92 | Carries a Boolean from the item check into MarkPickleAdded. PickleOrderScorePatch rows 102–103 dispatch separate score hooks. Compare direct topping records in Fridge Expansion. |
| Icecream · BurgiesIceCreamMod.dll | BurgiesIceCreamMod.IceCreamDishCupPatch.Prefix and Postfix, rows 141–142 | Carries flavour through a cup operation, reads the attached cup and calls AttachIceCreamToCup. Test tray detachment separately. |
| BurgiesFryerModSrc · BurgiesFryerMod.dll | BurgiesFryerMod.FryerBasketController rows 231–234 | SetHeldCollisionSuppressed keeps a collider list. PrepareForCleanupReset, OnDisable and OnDestroy call it. FriedCookStage defines Raw, Cooked and Burnt. |

DLL SHA-256 in table order

- 6dc887c816cd78e50d1eb0d0dc131469c964017224f616fcc58a859f848599f7
- 72cbdfb2e1ac59e22479c8b8f6dac9d0d47ad7b7b5ecc1794e9cf1c6652975d3
- f262eba61e53ea79b1c6f4364381d8a2ed6f8d5461e9bc4ef3203e6bdaefddec
- 7ef716a750372281b486b4e21eb1682c5ad42c62c4f160143bd98ad87f1dba3c

See [source comparisons](../docs/ING-0008.md) for reusable implementation decisions.
