# LESSON-0005 — Separate picking a fruit from moving the bunch

**Origin** · Bananas4Burgies · stockroom hook, banana basket, supply sound

**Requirement.** Distinguish a single kitchen take from a warehouse replenishment and avoid blocking adjacent produce.

**Earlier approach and problem.** Banana.cs 0.1.0 created a Banana basket. Feedback rejected the storage arrangement and reported clearance problems during the crate iterations.

**Alternative and outcome.** 0.5.1 uses a second hook. Supply.Refresh sizes the aim box around the flesh, narrows warehouse bounds and changes the mesh as count falls. Supply.Interact ignores the source collider for the taken object. Supply.Place refreshes, plays Sound and calls PunchAnim. The shared Sound method requests GetFromStorage, including on Place. LateUpdate still has a damped swing on depletion.

**Why it matters.** Select the sound by event and verify the actual call. The requested onion-sack comparison does not establish identical placement audio. An intentional single-fruit return restriction must stay independent of bunch return.

**Acceptance check.** Take all five, aim through the edges at neighbouring stock, return a bunch by release and throw, and compare the take and place cues separately with the sack. Check the final hanging pose.

**Evidence and limits.** Mod-specific rejection and source comparison. 20 Dec feedback and 0.5.1 Banana.cs Supply, WarehouseReturn and Restock. Exact cue parity and final feel need a side-by-side check. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [OBJ-0004](../docs/OBJ-0004.md) · [STOCK-0001](../docs/STOCK-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [SFX-0002](../docs/SFX-0002.md) · [PROFILE-0006](../profiles/PROFILE-0006.md)
