# LESSON-0010 — Show consequences only when they can occur

**Origin** · Bell Tweaks · jammed bell, complaint penalty, nested conditions

**Requirement.** Keep optional jam penalties understandable and retain ordinary arrival feedback.

**Earlier approach and problem.** Feedback reported missing arrival rings and complaints. A child toggle shown when its parent behaviour cannot run is misleading. Earlier build attribution and root cause remain open.

**Alternative and outcome.** BellTweaks.cs 0.1.3 combines VisibleWhen metadata with Visibility checks against pending parent values. The penalty depends on jamming, no automatic unjam and complaints enabled. ArrivalSite observes the native arrival bell site. Runtime guards still decide whether the complaint applies.

**Why it matters.** Mirror the effective condition in the editor and the action. Retain disabled values for future use, while preventing inactive penalties. An optional menu hook needs a fallback if the consumer is absent.

**Acceptance check.** Toggle parents without saving and verify the visible chain. Compare automatic arrival, chat rings and manual repair. With penalties off expect feedback without a deduction.

**Evidence and limits.** 18 Dec requests and 0.1.3 source. Exact defaults and jam rules are local decisions. A successful combined test with other rating mods remains open. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0005](DESIGN-0005.md) · [DESIGN-0006](DESIGN-0006.md) · [CUST-0003](../docs/CUST-0003.md) · [CUST-0004](../docs/CUST-0004.md) · [LIVE-0004](../docs/LIVE-0004.md) · [UI-0007](../docs/UI-0007.md) · [PROFILE-0011](../profiles/PROFILE-0011.md) · [PROFILE-0015](../profiles/PROFILE-0015.md)
