# DESIGN-0004 — Use silhouette, support and variation to communicate state

**Project convention** · [Approved scope 4](Design-Decisions.md). Community recommendation. Use shape and arrangement to explain what an object is, what supports it and how much remains. Choose stable poses or bounded variation according to the job.

## Native evidence and limits

[Tomato stock](DESIGN-0002.md) reuses one mesh and five distinct rotations. A higher central unit sits above lower neighbours. A dark onion filler differs from interactive stock. The tablet includes a chamfer. None establishes procedural randomisation or a mandatory radius. [Splat creation](../docs/ANIM-0012.md) instead randomises local yaw and changes scale during absorption. [Mode headers](../docs/UI-0008.md) use distinct, sometimes bright accents.

**Inference.** Stable stock makes depletion easier to follow. Variation can break up repeated shapes without obscuring the count. A clear silhouette can carry identity while a small contrasting feature communicates state. This is a hypothesis to check at gameplay distance.

## Implementation

For stacks, stocked food, hazards, icons and models, start with the nearest native mesh bounds, pivot and support. Compare at the same distance and lighting. Use local pose tables for [shelves](LESSON-0002.md), bounded scatter for [debris](LESSON-0006.md) and matching curves at a [book seam](LESSON-0004.md). Read [material and light measurements](DESIGN-0002.md) before choosing tint or alpha. Add detail only when it helps identify the object, its operation or preparation state, as in [packaged food](LESSON-0014.md).

Avoid independently jittering ordered slots, scaling a collider from decorative tips or treating a material tint as the final rendered colour. Mechanical racks, repeated controls and aligned packets may need symmetry. Transparent film and warning indicators may require their own contrast.

**Acceptance.** Compare full, partial and empty stock. Check for unsupported items, false targets and hard-to-read doneness. Clean overlapping debris, inspect silhouettes at two distances and compare lit and shaded views. See [visual trials](Visual-Standards.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Static native observations, inferred rationale and proposed checks. Mod examples retain the evidence limits of their individual lessons. No gameplay validation in this phase.

Search terms include natural stock, controlled randomness, rounded geometry, palette, packaging.

[DESIGN-0002](DESIGN-0002.md) · [STOCK-0001](../docs/STOCK-0001.md) · [PHYS-0002](../docs/PHYS-0002.md) · [PHYS-0003](../docs/PHYS-0003.md) · [ANIM-0012](../docs/ANIM-0012.md) · [UI-0008](../docs/UI-0008.md) · [LESSON-0002](LESSON-0002.md) · [LESSON-0004](LESSON-0004.md) · [LESSON-0006](LESSON-0006.md) · [LESSON-0014](LESSON-0014.md)
