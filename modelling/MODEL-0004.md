# MODEL-0004 — Clothing, attachments and wearable layers

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include add a hoodie, hoodie, hood, shirt, wearable, accessory, backpack, clothing.

## Choose an attachment before sculpting

[Bindings](../index/model-bindings.json) identify the serialized parent, filter, material order and local transforms. These six samples span 202–432 triangles. Their slots are independent examples. No single complete hoodie was established.

| Mesh and filter | Static evidence | Suggested use and check |
| --- | --- | --- |
| r474 HoodHat, r3681 | Outfit_Hood_Head, one 432-triangle island, width 1.277, Y 1.163–1.668, Template 56 | Raised hood reference. Check crown, ear openings and brow clearance against the chosen head. It cannot enclose all ears unchanged. |
| r905 BlackShirt, r3682 | BadKidShirt under Outfit_BadKid_Body, one island, Y 0.154–0.728, width 0.683, depth 0.707. Submeshes 16 and 266 triangles with ClothIcons 48 and Template 56 | Torso shell and emblem boundary. Dog torso width 0.676 leaves little clearance even in neutral. Check curved surfaces directly. |
| r544 Headphones_Color, r3637 | Two islands, 202 triangles. HeadphonesSlot Y 0.65 in the head outfit chain | Preserve intermediate pivots. Confirm runtime slot motion before positioning bands or straps. |
| r539 Backpack, r3625 | Three islands, 321 triangles, minimum Z −0.671 under Outfit_Rider_Body | Check back clearance against tails and arms, including arrival. |
| r627 BurgerHat, r3684 | One island, 412 triangles, materials 56 and 48 | Keep icon edges in the correct slot. Compare the silhouette without the icon. |
| r532 HeroCape_Common, r3626 | Two islands, 284 triangles, width 0.764 | Compare shoulder coverage. The name alone does not establish cloth simulation. |

**Hoodie adaptation.** Start from owned geometry around the torso. For a lowered hood, keep the folded mass with the body. For a raised hood, fit the upper portion to the head and overlap the collar without a rigid bridge across the neck pivot. Test turns from behind and both arm poses. Prefer a material boundary for a printed motif. Add geometry for projecting cuffs only when visible at play distance. Avoid unrequested drawstrings, folds or seams. Check [outfit assignment](../docs/CUST-0006.md) and exclusions before combining pieces. Never assume the serialized outfit pieces are equipped together.
