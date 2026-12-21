# DESIGN-0002 — Material, geometry and lighting observations for Phase 9

The sampled tablet, lettuce and tomato crate share an opaque material. Their mesh proportions, poses and interaction components differ. Consult [visuals.json](../index/visuals.json) for per-object records. All transforms are local. Scene IDs refer to level1, asset IDs to resources.assets on BCK-80c15acf.

## Native materials

Renderer 4126 (tablet), 4239 (lettuce), 4322 (tomato box) and all five indexed tomato renderers point to Template 56. The OnionBg1 decoration under BottomFillDeco uses TemplateDark 61 through renderer 4822. Both point to Standard shader 1014 and RestaurantTemplate texture 264, also shared by the alpha variants. White tint does not determine final surface colour.

| Material ID | _Color RGBA (rounded) | _Mode | _SrcBlend / _DstBlend | _ZWrite |
| --- | --- | --- | --- | --- |
| 56 Template | 1,1,1,1 | 0 | 1 / 0 | 1 |
| 61 TemplateDark | 0.5,0.5,0.5,1 | 0 | 1 / 0 | 1 |
| 57 TemplateAlpha20 | 1,1,1,0.2 | 2 | 5 / 10 | 0 |
| 58 TemplateAlpha50 | 1,1,1,0.50196 | 2 | 5 / 10 | 0 |
| 59 TemplateAlpha75 | 1,1,1,0.74902 | 2 | 5 / 10 | 0 |

Alpha rows establish available materials only. OutlineFill 64 references Custom/Outline Fill 1024 and OutlineMask 65 references Custom/Outline Mask 1022. Follow [hover state and width](../docs/OBJ-0001.md) for the runtime gate. Avoid changing shared materials to highlight a single object.

## Geometry and packaging

| Asset | Mesh-local bounds size, approximately | Triangles | Example |
| --- | --- | ---: | --- |
| Tablet 537 | 0.45 × 0.775 × 0.10246 | 214 | ShoppingTablet 1435, scale 1 |
| 567 | 0.75 × 0.70 × 0.75 | 388 | Five tomatoes under Cardbox_Tomato/Content, scale 0.7 |
| 573 | 1.10452 × 0.82052 × 1.1334 | 462 | Lettuce1 1394, scale 1 |
| 580 | 0.75 × 0.8624 × 0.75 | 304 | OnionBg1 1635, scale 0.6 |
| FruitPlasticCrate 898 | 1.25 × 0.425 × 1 | 508 | Cardbox_Tomato 2402, scale 1 |

Sizes double the single submesh half-extents before transform. Triangle counts divide triangle-list index counts by three. Tablet 537 has an indexed edge across the upper right in local XY, spanning about 0.03 on each axis. This verifies a chamfer there. A continuous corner radius or a requirement for all props to be rounded is unverified.

Tomato1–5 reuse one mesh and scale but have distinct rotations. Tomato1 sits near centre at local Y 0.351. The other four sit between 0.050 and 0.134. These five children have Transform, MeshFilter and MeshRenderer. Compare the shelf Lettuce1 carrying a collider, StoragedItem, Outline and OutlineManager. Do not count decorative meshes as independent inventory or assume the parent has no collider.

## Light samples

Serialized Light 6371 GlobalLightAndAmbience is directional, RGB approximately (1,0.975,0.934), intensity 1. Point lights 6372 and 6373 have intensity 2, ranges 8 and 10, RGB (1,0.945,0.827) and (1,0.97,0.9). These samples establish initial fields only. Effective lighting by time, camera and kitchen remains open.

## Phase 9 hypotheses and proposed checks

- **Inferred.** Varying tilt and height may make repeated stock easier to distinguish. Compare the same five objects in a grid and in the sampled layout, at shelf distance and after partial depletion.
- **Inferred.** Darker filler may separate decorative depth from available stock. Test with the outline on and off. Check whether users select filler by mistake.
- **Proposed.** Compare silhouette, scale, packaging and interaction reach to a similar item under two themes. Test transparent surfaces from both sides, including overlaps and outline transitions. Use owned material instances where necessary and destroy them with their owner. Avoid treating these samples as a polygon budget or universal palette. Rounded edges, minimal labels and muted colours remain design choices pending comparison.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Native evidence from Assembly-CSharp.dll (global namespace) or named asset records. [Member tokens](../index/symbols.json) identify the inspected declarations. No gameplay tests run.

Search terms include Standard shader, rounded corners, transparency, stock arrangement, packaging, outline, lighting. See [OBJ-0001](../docs/OBJ-0001.md), [STOCK-0001](../docs/STOCK-0001.md), [UI-0008](../docs/UI-0008.md).

See [DESIGN-0004](DESIGN-0004.md) for Phase 9 applications, mod comparisons, exceptions and acceptance criteria.
