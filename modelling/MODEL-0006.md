# MODEL-0006 — Food, packaging, tools and kitchen furniture

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include new kitchen prop, new food model, patty bevel, bun geometry, stock packaging, kitchen furniture, bottle, utensil.

## Support and curvature

Use [bindings](../index/model-bindings.json) to distinguish objects named default. XYZ spans below are in mesh units. Keep layer origins and gripping pivots intact.

| Role | Measured comparison | Proposed test |
| --- | --- | --- |
| Raw, mid and burnt meat r574, r583, r577 | 0.700 × 0.200 × 0.700, minimum Y 0, 208 triangles each. Vertices 192 / 216 / 216 | Swap states on grill and stack. No step in support or duplicate model. Check colour under cooking feedback. |
| FullBun r530 and TopBun r543 | Width 0.700, heights 0.507 and 0.307, seven islands each, 440 and 320 triangles | Check cut face, lid alignment and top detail from above. |
| Cheese r640 and lettuce r628 | 54 and 134 triangles, heights 0.105 and 0.064, minimum Y −0.052 and −0.012 | Thin overhangs extend beyond the 0.700 patty. Check side contact. Do not force every pivot to the bottom. |
| FullTomato r567 | 0.750 × 0.700 × 0.750, three islands, 388 triangles | Inspect each remaining unit after stock depletion. |
| OnionSack r593, crate r898, carton r904 | 224 / 508 / 208 triangles. Constant-normal shares 0 / 91.7 / 75% | Preserve soft fabric versus planar packaging. Keep labels, fill and collision independent. |
| Bottle r548 and decorative jar r467 | Repeated 12-point horizontal bands, widths 0.300 and 0.566. Jar radius changes from 0.164 at Y 0.150 to 0.283 at 0.200 | Compare neck, lip and shoulder in profile. Never infer liquid capacity from visual volume. |
| Tablet r537 and knife s660 | 214 and 104 triangles. Tablet depth 0.102, knife length along Y 1.150 with minimum −0.211 | Check grip, contact face, held outline and docking restrictions. s660 is a Halloween emergency box sample, not proof of chopping logic. |
| Grill s248 and SinkTable s323 | 2 × 1.353 × 2.288 and 3 × 1 × 2. Densities 16.59 and 12.26, ten and nine islands | Test support plane, adjacent counters, occlusion and player access. Do not copy small-object density onto furniture. |

**Meat edge section.** For r574 group welded vertices by Y. Maximum distance to the Y axis rises from 0.2927 at the bottom to 0.3332 at Y 0.01646 and 0.3500 at 0.05619. It stays at 0.3500 through 0.14381 then reverses to the top at 0.20000. The four interior levels each have 16 points. This stepped radius change is a useful rounded-edge reference. Avoid a sharp cylinder or shrinking the entire resting face to round a rim.

**Acceptance.** Compare in stock, held, placed and depleted states as applicable. Test selection behind trim, valid and invalid surfaces, stacking, disposal and reload. Apply [stable variation](../design/DESIGN-0004.md) only where appropriate. Preserve regular manufactured rows. Follow [LESSON-0014](../design/LESSON-0014.md) from packaging through serving. Geometry never grants interaction eligibility.
