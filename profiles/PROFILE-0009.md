# PROFILE-0009 — Cookable and multi-stage ingredient

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0019](PROFILE-0019.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Define accepted stages, heat owner, thresholds, burnt outcome and feedback. |
| Recommended default | Use matching native stage transitions. |
| Optional | Multiple doneness requests |
| Choose one | per-stage timer / cumulative heat |
| Lifecycle | Stop smoke, fire, timers and loop audio on removal. |
| Compatibility | Coordinate conversion, cook and scoring hooks. |
| Clarify only if unresolved | Which stages qualify and does heat persist? |

**Technical acceptance**

- [ ] Withdraw before and after each threshold and reheat. Check IDs, smoke and order result.

**Dependencies** · [ING-0003](../docs/ING-0003.md) · [ANIM-0004](../docs/ANIM-0004.md) · [SFX-0003](../docs/SFX-0003.md)

## Application notes

Use one authoritative heat owner per occupied slot. Compare [native per-state thresholds](../docs/ING-0003.md) with the cumulative timers in [Fridge Expansion 0.5.7 and Bananas4Burgies 0.5.1](../docs/ING-0008.md).

1. Decide pan, grill or both. List each admissible input and withdrawal ID, stage boundaries, whether partial heat persists, turbo and extractor policy and what extinguishes fire.
2. Reserve an empty powered or unpowered receiver only after validation. Prevent native and custom systems from advancing the same item. Keep a reversible mapping between slot, item and stage.
3. Match the placement pose, landing feedback and sound. Update model, material, collider, dirt, freshness and interaction eligibility at each transition. Fire a change burst once. Separate smoke, fry loop and ignition. Avoid triggering customer warnings for a visual-only effect.
4. On withdrawal, destruction or reload, clear the exact occupied slot, guard delayed callbacks, stop owned loops and return the current state. Define cleanup for transfer into a burger, scattering and bin disposal.

**Acceptance.** Check just before, at and after each boundary, including low frame rate, interrupted cooking, replacement during landing, different heat settings and repeated pickup. Burn once, extinguish, take, replace, then verify no ghost occupancy, sound or duplicate penalty.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include custom grill, burn, heat carryover, cooking states. See [PROFILE-0008](../profiles/PROFILE-0008.md), [ING-0003](../docs/ING-0003.md), [ING-0004](../docs/ING-0004.md), [ING-0008](../docs/ING-0008.md), [OBJ-0005](../docs/OBJ-0005.md), [ANIM-0004](../docs/ANIM-0004.md), [SFX-0003](../docs/SFX-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–G. Record results and justify exclusions.

## Design acceptance

- [ ] Distinguish successive cooking states in the world and order display. Remove during feedback and check the new state remains recognisable.

[DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0014](../design/LESSON-0014.md)
