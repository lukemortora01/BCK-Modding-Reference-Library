# LESSON-0008 — Keep configuration changes easy to reverse

**Origin** · Shared Mod Menu · conditional settings, tooltip, draft confirmation

**Requirement.** Let players find a plugin, understand its controls and leave without accidental writes.

**Earlier approach and problem.** The design review rejected expanding several plugins at once, a separate caret and extra search complexity at that stage. These were design options. Their shipment is not established.

**Alternative and outcome.** Menu.cs 0.4.6 Populate and Edit separate list and detail views. LayoutRows uses pending conditions. Hover and UpdateTip show delayed help. BuildActions resets editable drafts or discards them on page Cancel. Ask offers a different Cancel that keeps editing. Boolean controls reuse PunchOnClick and ToggleSnap.

**Why it matters.** Use one obvious primary navigation path and explain consequences near the control. A larger library may warrant search. A staged editor should preserve choices while a dependency temporarily hides them.

**Acceptance check.** Open an unconfigurable mod, change a dependency, show help at an edge, reset then cancel, and attempt Escape with dirty edits. Verify disabled rows cannot intercept input.

**Evidence and limits.** 17 Dec feedback confirms earlier navigation and control trials only. Source/Menu.cs in BurgiesModMenu 0.4.6 supersedes some earlier layout requests. Final build parity is untested. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0005](DESIGN-0005.md) · [DESIGN-0006](DESIGN-0006.md) · [UI-0005](../docs/UI-0005.md) · [UI-0006](../docs/UI-0006.md) · [UI-0007](../docs/UI-0007.md) · [UI-0008](../docs/UI-0008.md) · [PROFILE-0015](../profiles/PROFILE-0015.md)
