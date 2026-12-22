# MODEL-0001 — Topology, curvature and shading boundaries

BCK-80c15acf · [Native measurements and method](README.md) · [Mesh rows](measurements.tsv). Feature names are visual interpretations of static renders. Checks are proposed. No gameplay tests.

Search terms include make the horns rounder, rounded horns, curved tips, tusks, bevels, radial segments, triangle density, smooth normals.

## Curved projections

Native r466 Minotaur head island 6 and r440 Boar head island 6 are the positive-X horn and tusk. Each has **57 imported vertices, 46 welded positions and 80 triangles**. In each, 115 edges occur twice and ten once. The ten form an open root. Starting there, count unvisited neighbours by shortest edge distance. Both yield **10 → 10 → 10 → 10 → 5 → 1**. This is a graph measurement, not proof of an identical authoring tool or source mesh.

| Part | XYZ extent | Penultimate five positions, XYZ span | Final point XYZ |
| --- | --- | --- | --- |
| Horn | 0.436, 0.522, 0.270 | 0.045, 0.004, 0.053 | 0.658, 1.766, −0.040 |
| Tusk | 0.228, 0.195, 0.269 | 0.026, 0.017, 0.021 | 0.274, 0.986, 0.503 |

For each triangle take all three angles between adjacent normalized vertex normals, including repeated edges. Both projections give a median of 35.2° and a 90th percentile of 49.7° to one decimal. Their apparent curvature can differ despite this match. Check the outline and normal interpolation separately. These values cannot establish a smoothing threshold.

**Interpretation.** Much of the apparent rounding comes from the change in section near the end. Both still terminate at a point. No universal fillet radius follows. For a rounder horn, retain the buried root and principal bend, widen the last small section or shorten the final projection, then compare the tip in side and three-quarter views. Avoid a long cone, detached ball or subdividing the whole head. Reject a visible open edge during head turns. Use [branched antlers](MODEL-0003.md) for forks.

## Density follows role

Dog r461 island 1 has 266 welded positions, 528 triangles, two poles of valence 24 and 792 edges used twice. Ten distinct rounded Y levels contain 24 points each. This supports a rounded skull with repeated rings. It does not establish a 24-segment rule for eyes or containers. Compare [12 and 16 position bands](MODEL-0006.md).

All 42 heads span 472–3,517 imported vertices, 684–4,346 triangles, 2–30 islands and 134.60–495.70 triangles per squared mesh unit. Arms are smaller and denser (both sides combined range 676.35–1,597.76). A paired part can be off-axis. Mirror the other arm before comparing it. Never use the full range as an acceptance budget.

## Edge review

Dog head r461 has 68 split-normal positions but only 2.0% constant-normal triangles. Eye pair r732 has zero splits and 0% constant-normal triangles. Crate r898 has 228 and 91.7%. Preserve soft interpolation over convex surfaces, deliberate hard changes on manufactured planes and UV duplicates with matching normals. Avoid welding by position during export. It can erase both seams and hard edges.

Compare an unlit silhouette, shaded turn and visible triangle edges. A broken highlight without a silhouette change calls for a normal or UV check first. A stepped outline calls for redistributing sections along the bend. Reject pinching at the last section, over-rounded flat supports or changed functional bounds. Imported triangles cannot recover original quads, bevel modifiers or smoothing groups.
