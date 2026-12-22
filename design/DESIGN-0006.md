# DESIGN-0006 — Keep controls and displays consistent with effective state

**Project convention** · [Approved scope 5 and 6](Design-Decisions.md). Community recommendation. A player should be able to predict what an action changes and recognise the result, including after cancellation or a mode change.

## Native evidence and limits

[Order rows](../docs/UI-0001.md) distinguish requested, avoided and preparation states. The double-cheese cue is a special case. [Shop pages](../docs/UI-0004.md) keep owned items inspectable while showing a check and hiding the price. [Settings](../docs/UI-0006.md) collapse sections and update some values immediately. [Customer banners](../docs/UI-0009.md) and timers can change independently.

**Inference.** Distinct marks for independent information help the player understand exceptions. Hiding irrelevant settings can shorten a decision, while disabling a visible choice can explain an unavailable action.

## Implementation

For menus, interactions, customers, configuration and order profiles, reserve separate space for status and count as in [Bigger Burgies](LESSON-0009.md). Derive a [preview](LESSON-0012.md) from actual service policy. For [conditional controls](LESSON-0010.md), evaluate the whole dependency chain and enforce it in gameplay. Preserve stable keys when reorganising [skin groups](LESSON-0011.md). Do not equate labels with permission.

[Staged editing](LESSON-0008.md) is a plugin choice. Immediate controls are appropriate when a user expects live feedback and can reverse it. Avoid a Cancel action that leaves unintended saved changes or a tooltip required to discover an essential action.

**Acceptance.** Verify status, quantity and preparation can be read together. Change a parent setting, cancel, reopen and compare with active behaviour. Switch input devices and minimise from a nested view. Expect one action per input and no invisible blocker. See [UX trials](UX-Standards.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Static native observations, inferred rationale and proposed checks. Mod examples retain the evidence limits of their individual lessons. No gameplay validation in this phase.

Search terms include readable icons, customer feedback, conditional settings, order preview, UX.

[UI-0001](../docs/UI-0001.md) · [UI-0003](../docs/UI-0003.md) · [UI-0005](../docs/UI-0005.md) · [UI-0006](../docs/UI-0006.md) · [UI-0007](../docs/UI-0007.md) · [UI-0008](../docs/UI-0008.md) · [UI-0009](../docs/UI-0009.md) · [LIVE-0003](../docs/LIVE-0003.md) · [LESSON-0008](LESSON-0008.md) · [LESSON-0009](LESSON-0009.md) · [LESSON-0010](LESSON-0010.md) · [LESSON-0011](LESSON-0011.md) · [LESSON-0012](LESSON-0012.md)
