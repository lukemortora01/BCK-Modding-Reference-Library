# PROFILE-0006 — Ingredient container

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0002](PROFILE-0002.md) and [PROFILE-0018](PROFILE-0018.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Identify portion owner and recheck target and remaining supply at use. |
| Recommended default | Keep applicator when only a portion is dispensed. |
| Optional | Spill on side |
| Choose one | take unit / apply portion / bulk transfer per action |
| Lifecycle | Abort pending dispensing on replacement. |
| Compatibility | Do not spend from both container and receiver. |
| Clarify only if unresolved | Finite contents, refill route and accepted returns? |

**Technical acceptance**

- [ ] Empty and wrong targets consume nothing. Valid use spends once.

**Dependencies** · [OBJ-0004](../docs/OBJ-0004.md) · [OBJ-0006](../docs/OBJ-0006.md) · [SFX-0002](../docs/SFX-0002.md)

## Application notes

Choose a slot dispenser, bulk transfer or reusable applicator. Define quantity ownership, pickup source, capacity, valid returns, group hover, application rechecks and both reset routes.

## Acceptance scenario to run

Test empty, full, disabled and interrupted states. Confirm exactly one item or application per valid action.

Match [stock ownership](../docs/STOCK-0001.md), [slot feedback](../docs/ANIM-0003.md) and [receiver sounds](../docs/SFX-0002.md). For reusable applicators see [PROFILE-0010](PROFILE-0010.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include stock, refill, sauce. See [OBJ-0004](../docs/OBJ-0004.md), [OBJ-0006](../docs/OBJ-0006.md), [ARCH-0006](../docs/ARCH-0006.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–G. Record results and justify exclusions.

## Design acceptance

- [ ] Take the front, last and first refilled units. Check group targeting, stable neighbours and distinct take and return cues where appropriate.

[DESIGN-0002](../design/DESIGN-0002.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0002](../design/LESSON-0002.md)
