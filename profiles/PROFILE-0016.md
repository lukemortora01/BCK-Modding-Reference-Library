# PROFILE-0016 — Ingredient icon integration

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Map item, count, avoidance and preparation to display state. |
| Recommended default | Reuse native rows for supported states. |
| Optional | Count badge |
| Choose one | native renderer / owned replacement for same mark |
| Lifecycle | Cancel owned effects before reuse. Respect pending native hides. |
| Compatibility | Leave sibling marks and layout interaction intact. |
| Clarify only if unresolved | How should unusual counts and variants appear? |

**Technical acceptance**

- [ ] Rapidly hide and reuse a row with different counts. No stale badge or exception.

**Dependencies** · [UI-0001](../docs/UI-0001.md) · [ANIM-0009](../docs/ANIM-0009.md) · [FIX-0001](../docs/FIX-0001.md)

## Application notes

Use the linked references for native values and exceptions.

1. Map item and units to an owned sprite, frame and status badge. Preserve required, avoided and preparation distinctions. Allocate count space without covering the ingredient.
2. Check slot capacity and remembered order capture. Cancel owned animations before row replacement. A native immediate hide can leave a delayed callback pending.

**Acceptance.** Compare a single, duplicate, avoided, cooked and unsupported ingredient. Change customer during hide and reopen remembered rows. Verify no stale badge or duplicate tween.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include order tile, badge, quantity, remembered order. See [UI-0001](../docs/UI-0001.md), [UI-0009](../docs/UI-0009.md), [ANIM-0009](../docs/ANIM-0009.md), [PROFILE-0010](../profiles/PROFILE-0010.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–G. Record results and justify exclusions.

## Design acceptance

- [ ] Combine preparation, avoidance and multi-digit counts at gameplay size. Each mark stays legible and leaves input unaffected.

[DESIGN-0002](../design/DESIGN-0002.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0009](../design/LESSON-0009.md)
