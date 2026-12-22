# PROFILE-0012 — Viewer orders and ingredient extensions

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0022](PROFILE-0022.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Keep parsing, edits, preview and dispatch consistent. |
| Recommended default | Preserve native priority and repeat checks. |
| Optional | Queue overlay |
| Choose one | native final tie / FIFO final tie |
| Lifecycle | Expire pending edits and clear session data. |
| Compatibility | Preserve unknown commands and other order extensions. |
| Clarify only if unresolved | Do limits, tie rules or eligibility change? |

**Technical acceptance**

- [ ] Edit, cancel and resubmit at equal rank. Compare preview and next served order.

**Dependencies** · [LIVE-0001](../docs/LIVE-0001.md) · [LIVE-0003](../docs/LIVE-0003.md) · [LIVE-0004](../docs/LIVE-0004.md)

## Application notes

Proposed for extending requests while retaining the native order flow.

1. Decide supported modes, localized aliases, raw and prepared variants, count limits, availability, conflicts and bot odds. Use separate opt-ins for chat and random generation. Reject invalid amounts before allocating repeated layers.
2. Observe ReceiveChat at argument 3. Preserve native parsing for unrelated input. Match exact command boundaries. Native alias presence loses repetitions. Parse bounded counts once while original text exists, then carry a structured request. Avoid global rank edits.
3. For queued edits, replace the pending quantities atomically. Apply the same eligibility, expiry and priority logic to preview and dispatch. Commit history on actual service selection through the waiting callback path. Handle cancellation, failed spawn and changing options.
4. Scope any FMFJOFHMCOD context to the call. Save the previous context in Harmony __state and restore it in a finalizer that preserves exceptions. Cooperate with other list patches by copying only when needed and merging owned entries. Compare final Spawn requirements against the preview after filtering.
5. Use one agreed count for order rows, icons and evaluation. Distinguish substitutes from extras, require explicit handling of avoided ingredients and report each agreed failure category once. Check order size for timeout changes. Cancel owned icon tweens before reuse.
6. Inspect patches by owner and exact overload. Use explicit ordering only for a demonstrated dependency. If a transpiler pattern is ambiguous, return original instructions and disable the dependent feature. Unsubscribe on unload and clear transient requests on session reset.

**Acceptance.** Compare bot, explicit viewer and fallback orders. Include an unknown word, duplicate token, mod-only order, unavailable topping, missed quantity, no-repeat edit, cancel, disconnect, theme switch and two ingredient mods in both load orders. Compare final list, dish, icons, failures and stars.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include additional ingredients, custom command, queue preview, quantity, Harmony compatibility. See [LIVE-0001](../docs/LIVE-0001.md), [LIVE-0002](../docs/LIVE-0002.md), [LIVE-0003](../docs/LIVE-0003.md), [LIVE-0004](../docs/LIVE-0004.md), [ING-0007](../docs/ING-0007.md), [ING-0005](../docs/ING-0005.md), [UI-0001](../docs/UI-0001.md), [PROFILE-0010](../profiles/PROFILE-0010.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–G. Record results and justify exclusions.

## Design acceptance

- [ ] Edit an order across a rank tie. Compare preview, eligibility and next customer after service and mode change.

[DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0012](../design/LESSON-0012.md)
