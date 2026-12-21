# LESSON-0001 — Take the pickle jar through the retaining bar

**Origin** · Fridge Expansion · rail, jar pickup, throw return

**Requirement.** Make the visible jar easy to take and return, including by throwing, while keeping the door usable.

**Earlier approach and problem.** Handling.cs 0.2.1 staged a lift, squash and crossing over the rail. The extra movement was rejected for this jar. It made a decorative detail dictate the pickup path.

**Alternative and outcome.** 0.2.1.1 replaced the crossing with direct position and rotation interpolation over 0.10 s using CubicOut. Return and throw received positive feedback during the 0.2.1 series. In 0.5.7 StockHit distinguishes the rail from the door. Release combines pending intent, pocket aim or eligible overlap with visibility. CheckFlight tests crossing and starts at the lip within a bounded flight window. Metal in Lid.cs requests separate take and place sounds.

**Why it matters.** A short visible move can show where something belongs without adding a second task. Preserve the door as an occluder. This does not justify phasing every held item through walls.

**Acceptance check.** Mod-specific decision and rejected approach. Compare Source/Handling.cs in 0.2.1, 0.2.1.1, 0.2.1.8 and 0.5.7, especially HandleMotion, Return and CheckFlight. Feedback from 18 Dec 2026 applies to that iteration.

**Evidence and limits.** Take through the bar, close the door beside the jar, release near the pocket, throw across it and throw away. Verify one ownership change and one cue per accepted action. Reject a closed or unrelated target. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [OBJ-0001](../docs/OBJ-0001.md) · [OBJ-0003](../docs/OBJ-0003.md) · [PHYS-0001](../docs/PHYS-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [ING-0008](../docs/ING-0008.md) · [PROFILE-0003](../profiles/PROFILE-0003.md)
