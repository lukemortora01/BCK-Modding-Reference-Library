# LESSON-0014 — Preserve identity across packaging and serving

**Origin** · Fridge Expansion · bacon film, pickle seeds, draped rashers

**Requirement.** Let the player distinguish unopened stock, loose servings and prepared states at a glance.

**Earlier approach and problem.** A single cooked bacon state was rejected for this ingredient. Detailed packaging alone cannot communicate an orderable doneness. The exact original mesh revision is unknown.

**Alternative and outcome.** Source/bacon.py generates two sealed packs with a pictogram band, a separate film surface and a pair of parallel draped strips on the burger. Bacon.cs uses a distinct return trigger and highlight mask. Source/jar.py uses a curved badge and three radial seed pockets. These are examples of concentrating detail where it identifies the food.

**Why it matters.** Use the stock silhouette and one visible mark to establish identity, then prioritise state changes at cooking and serving distance. A two-strip model does not necessarily mean two ordered units.

**Acceptance check.** Check recognition in the door and while held, warm and burnt variants on the grill, quantity on the ticket and clearance at the burger edge. Confirm a film surface does not steal aim.

**Evidence and limits.** 18–19 Dec feedback and 0.5.7 generator and C# source. Source geometry is verified. Readability is a proposed test, not a measured result. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0006](DESIGN-0006.md) · [ING-0003](../docs/ING-0003.md) · [ING-0008](../docs/ING-0008.md) · [UI-0001](../docs/UI-0001.md) · [PROFILE-0009](../profiles/PROFILE-0009.md) · [PROFILE-0018](../profiles/PROFILE-0018.md)
