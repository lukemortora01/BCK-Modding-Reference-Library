# LESSON-0002 — Keep stock poses independent of withdrawal order

**Origin** · More Stock · natural variation, shelf pile, pickup grow

**Requirement.** Increase capacity without losing the impression of a supported pile or continuity when a unit leaves.

**Earlier approach and problem.** The 0.1.0 sample scales stock to 0.70 and grows it over 0.15 s. Applying a single ratio to different silhouettes risks gaps and visible size jumps. No controlled comparison establishes that this ratio itself caused a defect.

**Alternative and outcome.** 0.3.5 uses separate shelf and carton pose tables, ingredient-specific StoredScale and pivot compensation. Expand orders references separately from local positions. Shelf refreshes cached transforms. Growth interpolates from the matching ratio over 0.10 s. These are mod choices. Generic native pickup growth remains unverified.

**Why it matters.** Author stable, varied poses where produce is loose. Preserve alignment where stacked packs or the read order require it. Adjust free space and selection together.

**Acceptance check.** Source/MoreStock.cs 0.1.0 expansion and growth versus 0.3.5 StoredScale, Expand, Shelf and Growth. Source evolution confirmed. Exact acceptance of each layout is open.

**Evidence and limits.** Withdraw one at a time, inspect the penultimate and last units, return one and refill from empty. Check both ends of the transfer, accessible outlines and no sudden shift of remaining units. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [OBJ-0004](../docs/OBJ-0004.md) · [STOCK-0001](../docs/STOCK-0001.md) · [ANIM-0003](../docs/ANIM-0003.md) · [ANIM-0006](../docs/ANIM-0006.md) · [PROFILE-0006](../profiles/PROFILE-0006.md)
