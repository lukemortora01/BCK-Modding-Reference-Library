# LESSON-0006 — Keep peels supported while spills shrink

**Origin** · Bananas4Burgies · peel clipping, bounded scatter, surface height

**Requirement.** Distribute debris without piling it into a corner. Let settled peels follow the surface as cleaning removes a spill.

**Earlier approach and problem.** In Spills.cs 0.5.0 the floor path uses the floor bounds for height. Feedback and sample B1 show a peel visually intersecting a splatter. The still cannot establish the complete motion.

**Alternative and outcome.** 0.5.1 Land varies yaw, radial order and radius within a bounded pattern. PeelSurface.Height and BananaPeel.LateUpdate update the resting height for eligible landed peels. Counter placement uses separate state. The peel is independent of the shrinking spill mesh. The height correction awaits retest.

**Why it matters.** Randomise appearance within clearance constraints. Keep support, hazard eligibility and pickup state separate. No native slip mechanic is established by this mod.

**Acceptance check.** Mod-specific decision. 21 Dec feedback accepted earlier drop behaviour and identified clipping. Compare Spills.cs 0.5.0 and 0.5.1. No confirmation of the later correction.

**Evidence and limits.** Drop one fruit and a bunch by a wall. Check separation and count. Clean one overlapping spill at a time, pick up mid-clean and place on a counter. Expect no floating, shrinking with the puddle or correction while held. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [PHYS-0003](../docs/PHYS-0003.md) · [ANIM-0012](../docs/ANIM-0012.md) · [PROFILE-0007](../profiles/PROFILE-0007.md)
