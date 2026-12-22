# PROFILE-0018 — Native-style physical presentation

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Compare dimensions, pivot, silhouette, support, material and functional geometry. |
| Recommended default | Use a nearby native prop in identical light. |
| Optional | Transparency |
| Choose one | opaque / blended pass per surface |
| Lifecycle | Release owned meshes and material instances. |
| Compatibility | Leave shared assets and selection layers intact. |
| Clarify only if unresolved | Any identifying motif or transparency essential? |

**Technical acceptance**

- [ ] Compare bounds and outline under two themes after replacement.

**Dependencies** · [DESIGN-0002](../design/DESIGN-0002.md) · [PHYS-0002](../docs/PHYS-0002.md) · [UI-0008](../docs/UI-0008.md)

## Application notes

Use the linked references for native values and exceptions.

1. Choose a comparable physical object. Measure mesh bounds separately from local scale, then compare the composed size in hand and on its surface.
2. Separate decorative filler from stock and functional colliders. Compare edge treatment and tint under actual lighting. Validate transparency, depth and outline behavior before adding fine details.

**Acceptance.** Inspect an empty and full container, a partially depleted shelf, held outline and oblique view in two themes. Require readable interaction targets and no clipping or material changes on neighbouring objects.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include prop design, scale, packaging, translucency. See [DESIGN-0002](../design/DESIGN-0002.md), [OBJ-0001](../docs/OBJ-0001.md), [STOCK-0001](../docs/STOCK-0001.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E, G. Record results and justify exclusions.

## Design acceptance

- [ ] Compare silhouette, edges, material, readable detail and support against a native neighbour under two themes. Check each outline and interaction boundary.

[DESIGN-0002](../design/DESIGN-0002.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [LESSON-0014](../design/LESSON-0014.md)

For visible model work inherit [PROFILE-0023](PROFILE-0023.md). Compare [prop pivots and supports](../modelling/MODEL-0006.md) during grip, placement and return.
