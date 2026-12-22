# PROFILE-0010 — Orderable burger topping or dispenser

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0019](PROFILE-0019.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Agree on admissible portions, scoring and display units. |
| Recommended default | Use one count through assembly and evaluation. |
| Optional | Viewer aliases |
| Choose one | consume object / retain dispenser per use |
| Lifecycle | Clear request state after handoff. |
| Compatibility | Merge additions without replacing other toppings. |
| Clarify only if unresolved | Which variants substitute or incur penalties? |

**Technical acceptance**

- [ ] Compare missing, extra and avoided portions against shown order and score.

**Dependencies** · [ING-0004](../docs/ING-0004.md) · [ING-0005](../docs/ING-0005.md) · [UI-0001](../docs/UI-0001.md)

## Application notes

Decide which physical states satisfy each order before adding the icon.

1. For a held dispenser revalidate the dish immediately before application. Keep the source and spend one portion only on success. For a loose item confirm consumption separately from the receiver result. Choose independent layers or a combined ID, duplicate limit, stack height and collider changes.
2. Define availability by mode, unlocks and stock. Separate random chance from explicit viewer requests. Specify raw, prepared, default and negative forms, conflicting styles, capped quantities and fallback behaviour. Recheck after filtering.
3. Keep the same final request in required and avoided logic, previews, active rows, last order, review and evaluation. Reserve space for badges and optional drinks. Avoid hidden requirements when the panel is full. Cancel owned badge tweens before reuse.
4. Define a matrix of absent, correct, wrong state, short, excess, forbidden, dirty, unfresh and burnt. Decide when failures combine, supply complaint text and verify actual star deductions. Test normal, Critic, Rider and Twitch warning behaviour.
5. Test chat cancellation, random bot, no-stock start, repeated viewer, failed insertion, dropped burger, cleanup and theme switch. Run with other quantity, icon and queue consumers enabled. Confirm one item or layer and one intended feedback sequence per action.

**Owner choices.** Raw explicitly requestable or hidden, random eligibility and odds, order quantity and family caps, exact substitutes, unavailable ingredient fallback, complaint wording and penalty weight. Use [native family rules](../docs/ING-0005.md) only for a matching case. Check [LESSON-0015](../design/LESSON-0015.md) before treating admission as fulfilment.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include order integration, random customer, raw variants, complaint text, review recap. See [ING-0004](../docs/ING-0004.md), [ING-0005](../docs/ING-0005.md), [ING-0006](../docs/ING-0006.md), [ING-0007](../docs/ING-0007.md), [LIVE-0001](../docs/LIVE-0001.md), [UI-0001](../docs/UI-0001.md), [ANIM-0009](../docs/ANIM-0009.md), [PROFILE-0006](../profiles/PROFILE-0006.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–G. Record results and justify exclusions.

## Design acceptance

- [ ] Dispense repeatedly and compare visible portions, requested quantity and evaluation. Verify one acknowledgement per accepted action.

[DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0009](../design/LESSON-0009.md)
