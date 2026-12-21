# LESSON-0004 — Make the spine and reader agree with the book

**Origin** · Customer Catalogue · semicircular spine, binding, reader transition

**Requirement.** Present a physical binder whose cover, bands and opening behaviour communicate its use.

**Earlier approach and problem.** The previous spine profile and straight-looking bindings were rejected. The supplied end views show the outline under discussion. A front view alone misses the seam.

**Alternative and outcome.** World.cs 0.2.3 uses Arc and Binding to wrap the bands around a curved spine. Reader.cs joins a 0.2 s scale punch with shade to 0.75, then closes in 0.1 s or hides on window change. This follows the shop sequence without purchasing anything.

**Why it matters.** Model joined pieces against the same curve. Use the closest native transition for the task. Teal, gold bands, page count and hook position remain specific to this design.

**Acceptance check.** Mod-specific decision and rejected geometry. 19 Dec feedback, visual samples C1–C2 and 0.2.3 World.cs and Reader.cs. C2 is a preview, not runtime proof.

**Evidence and limits.** Inspect the seam end-on and while held. Open and close rapidly, minimise mid-transition and verify pause, shade and cursor are restored. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [DESIGN-0006](DESIGN-0006.md) · [OBJ-0003](../docs/OBJ-0003.md) · [ANIM-0008](../docs/ANIM-0008.md) · [UI-0003](../docs/UI-0003.md) · [UI-0004](../docs/UI-0004.md) · [PROFILE-0017](../profiles/PROFILE-0017.md) · [PROFILE-0018](../profiles/PROFILE-0018.md)
