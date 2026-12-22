# Harmony compatibility review

Proposed companion to [ARCH-0008](../docs/ARCH-0008.md). Use [observed overlaps](../docs/LIVE-0004.md) to choose tests. Sharing a method establishes a test case, not a defect.

1. Resolve the declaring type, exact signature, return type and binding for the matched build. Check overloads and comparable names. Skip only the affected feature on mismatch. Inspect existing Harmony owners, priorities and before/after constraints at installation and again after optional integrations load.
2. Prefer a native event or observation to replacing code. A postfix can see no change after an early return or skipped original. Compare the actual result. Use per-invocation state for temporary mutations, including nested calls. Restore it on exceptions with a finalizer that preserves the exception. Avoid broad prefixes that skip unrelated work.
3. Declare explicit patch order only for a demonstrated dependency. Match transpilers by a unique semantic pattern. Validate the full match before editing a copy. On mismatch return the unchanged instruction stream, log once and disable that extension.
4. Dispose by owner. Remove only your patches, registrations and delegates. Restore a previous dictionary value or material only while your installation is still current. Never globally unpatch or kill shared effects.

| Shared boundary | Pair or scenario | Verify |
| --- | --- | --- |
| ReceiveChat, FMFJOFHMCOD | Order Queue, Customer Skin Tweaks, Bigger Burgies, Fridge Expansion | A skipped message cannot leave viewer context. A skin-only promotion cannot affect the next order. |
| DisplayAs, Hide, MKPOOLLBINI | Bigger Burgies plus Fridge Expansion with and without queue preview | One badge per role, correct units and available slots. Replace a row during 0.05 s hide. See [FIX-0001](../docs/FIX-0001.md). |
| DCOFEPDOJIP, DisplayReview | Bell Tweaks plus Customer Catalogue | Both intended complaints appear once. Compare grade, payout and reaction. Separate [star display errors](../docs/FIX-0002.md) from scoring. |
| Cardbox transfer and shelf replacement | More Stock and another storage patch | Exactly one valid commit or abandoned flight cleanup. Check time restoration on exceptional exit. |
| Season change, scene load and restock | Fridge Expansion and Bananas4Burgies | Each owns only its mounts, registry IDs and colliders. No duplicate return targets on re-entry. |

Run [matrix F](../docs/reliability.md) with exact versions recorded. Do not treat plugin load order as proof of Harmony execution order.
