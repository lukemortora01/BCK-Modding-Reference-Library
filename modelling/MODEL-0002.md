# MODEL-0002 — Customer proportions, faces and expression slots

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include create a new customer, dog head, eye placement, wolf muzzle, nose, nostrils, facial markings, expression meshes.

## Choose the silhouette

Read [customer records](../index/customers.json) by name. Ratios divide full head height by full body height, including extensions but excluding arms and eye meshes. Compare the core separately.

| Name | Head / body | Head triangles | Height ratio |
| --- | --- | ---: | ---: |
| Dog | r461 / r847 | 1340 | 1.29 |
| Wolf | r459 / r471 | 1156 | 1.60 |
| Fox | r452 / r549 | 1160 | 1.70 |
| Bear | r443 / r554 | 1014 | 1.32 |
| Boar | r440 / r1002 | 1247 | 1.47 |
| Reindeer | r437 / r522 | 1446 | 1.55 |
| Minotaur | r466 / r900 | 1432 | 1.45 |
| Buffpup | r435 / r594 | 1084 | 1.51 |
| Corgicam | r451 / r422 | 1236 | 1.59 |
| Chefbai | r460 / r470 | 1082 | 1.41 |
| Deme | r431 / r993 | 998 | 0.97 |
| Sayu | r464 / r476 | 764 | 2.00 |

The last five belong to the [streamer group](../docs/CUST-0005.md). Their counts overlap ordinary breeds. Sayu has long ears and Deme has a tall body envelope. Neither identity nor access follows from geometry. Preserve account restrictions and individual motifs. Use these as comparison references only.

Dog, Bear and Buffpup each have a 1.000 × 0.934 × 1.001 core (r461 island 1, r443 island 1, r435 island 0). Dog body spans 0.676 × 0.726 × 0.700. Arms r987 and r513 each span 0.380 × 0.571 × 0.181 with 219 vertices and 326 triangles. Align using model zero. Centring each piece separately collapses the assembly. Check the head against both shoulders before changing ear span.

## Face catalogue

- **Short and long snouts.** Bear r443 island 2 and Dog r461 island 2 have 208 triangles and width 0.431, depths 0.261 and 0.366. Dog muzzle Z runs 0.310–0.676. Its separate closed nose island 3 has 35 welded points and 66 triangles, Z 0.567–0.729. Overlap prevents a visible gap in neutral views. A bounding interval alone cannot prove contact.
- **Integrated tip.** Wolf r459 island 2 spans 0.524 × 0.354 × 0.630 with 254 triangles. Dark tip vertices occur in that same region (sampled RGB maximum below 90, Z 0.596–0.744). Fox r452 island 1 has 254 triangles but only 0.376 width. Recolour or reshape the region locally. Removing a separate nose object will not isolate the Wolf tip.
- **Nostrils.** Boar r440 island 3 has 75 welded positions and 132 triangles. Both dark openings read within this single snout. The same dark sample test finds 44 original vertices at Z 0.518–0.548. Check obliquely for relief. Neither a drilled passage nor separate nostril meshes are established.
- **Eyes.** Dog r732 has two 40-vertex, 66-triangle islands. Positive-X bounds centre (0.278, 1.128, 0.416), span (0.105, 0.137, 0.105). The smallest principal axis of its welded positions points approximately (0.646, 0, 0.764) when oriented forward. Follow the cheek curve instead of facing both discs directly forward. Against the convex hull of rounded skull points, 24 of 80 eye vertices lie inside. Maximum signed distance over outward unit face planes reaches +0.049. This is a projection proxy, not a prescribed offset.
- **Markings.** Compare Chefbai r460 eye surrounds, Sayu r464 with differently coloured r735 eyes and Corgicam r451 cheek pieces. Check [material boundaries](MODEL-0005.md) before adding geometry.

## Movement contract

sharedassets1 MeshFilters s19767 Head and s17854 ArmRight have local Y −0.70000 and −0.63356 under HeadLookAt and Arms at +0.70000 and +0.63356. Neutral rotations are identity and scales one. Model s20762 sits under Customer at root Y 0.5. Preserve opposing offsets when rotating the parents. Do not bake the spawn height into meshes.

[CustomerController.ABDJFAJKNON](../docs/CUST-0006.md) assigns the parts. Dog normal / happy / disappointed male slots r732, r681, r941 have 132 / 92 / 188 triangles. Female r885, r786, r838 have 142 / 102 / 200. Compare all six swaps, including eyebrows and disappointed lids. Do not morph by vertex index. Test departure, re-entry, turning, costume changes and fallback. Reject floating eyes, detached accessories or changed selection permissions.
