# LESSON-0012 — Preserve edits and distinguish priority from arrival order

**Origin** · Order Queue · FIFO ties, queue preview, repeat history

**Requirement.** Extend queuing without taking away normal order changes or misleading the player about service order.

**Earlier approach and problem.** Replacing native edits was rejected in planning. A pure chronological preview would misrepresent the native ranking. No evidence the rejected proposal shipped.

**Alternative and outcome.** The selected design retains native order changes and arrival order for equal priority. Compiled 0.4.2 QueueHooks.Fifo changes the final tie. Rank accounts for eligibility and prior priority. Preview.Items normalises command data. See [binary inspection](../investigation/queue-binary.md).

**Why it matters.** Show the result of the same policy used to choose customers. Explain why an entry moved, distinguish a pending order from a currently served one and represent unknown content honestly.

**Acceptance check.** Submit tied requests, edit one, add a priority request, disable repeats and cancel. Compare preview with service after each step. Verify an active customer does not reappear.

**Evidence and limits.** 17 Dec decisions and binary evidence only. Original C# unavailable. Native comparison is not a live platform test. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0006](DESIGN-0006.md) · [LIVE-0001](../docs/LIVE-0001.md) · [LIVE-0003](../docs/LIVE-0003.md) · [LIVE-0004](../docs/LIVE-0004.md) · [UI-0009](../docs/UI-0009.md) · [PROFILE-0012](../profiles/PROFILE-0012.md)
