# LESSON-0009 — Keep preparation and quantity legible together

**Origin** · Bigger Burgies · badge overlap, double cheese, flame icon

**Requirement.** Show repeated ingredients without hiding the ingredient or its cooking state.

**Earlier approach and problem.** An earlier quantity treatment was rejected because it obstructed the image and its type did not fit. An exact earlier source revision was not established.

**Alternative and outcome.** BiggerBurgies.cs 0.4.5 Badge uses a left style corner where applicable and a separate right quantity corner, widening for longer captions. It reuses doubleIcon for x2 when available. Corner creates a non-raycast graphic outside normal layout participation. ReviewCounts handles remembered orders.

**Why it matters.** Use different regions for independent meanings. A native double icon is useful only when it communicates the intended quantity. Avoid inferring evaluation rules from a badge.

**Acceptance check.** 17 Dec rejection and source inspection. Prior version feedback does not verify the 0.4.5 combination. Badge ownership does not establish cause of the Hide warnings.

**Evidence and limits.** Compare one, two and multi-digit units, avoided ingredients, flames and remembered orders at panel size. Replace mid-hide and verify no stale text or occluded symbol. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0006](DESIGN-0006.md) · [UI-0001](../docs/UI-0001.md) · [ANIM-0009](../docs/ANIM-0009.md) · [ING-0005](../docs/ING-0005.md) · [FIX-0001](../docs/FIX-0001.md) · [PROFILE-0016](../profiles/PROFILE-0016.md)
