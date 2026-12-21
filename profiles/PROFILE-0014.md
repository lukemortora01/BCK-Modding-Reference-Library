# PROFILE-0014 — Interactive interface

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Give pointer and controller a single activation path. |
| Recommended default | Match native hover, press and disabled state. |
| Optional | Tooltip |
| Choose one | momentary / maintained state per control |
| Lifecycle | Remove listeners and delayed help on rebuild. |
| Compatibility | Avoid stealing navigation or overlay hits. |
| Clarify only if unresolved | What requires explanation when unavailable? |

**Technical acceptance**

- [ ] Activate from each device, then disable. Count actions and cues.

**Dependencies** · [UI-0005](../docs/UI-0005.md) · [ANIM-0010](../docs/ANIM-0010.md) · [SFX-0006](../docs/SFX-0006.md)

## Application notes

Use the linked references for native values and exceptions.

1. Connect pointer and submit to one action. Give focus to a valid control and maintain a distinct selected, owned and disabled state.
2. Measure translated help before positioning it. Clear tips on exit, deselect, page replacement and disable. Preserve the base scale when replacing hover tweens.

**Acceptance.** Navigate without a mouse, switch devices on a disabled tile, rapidly re-enter and test long labels at all edges. Expect one activation per input.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include keyboard, gamepad, hover, tooltip. See [UI-0004](../docs/UI-0004.md), [UI-0005](../docs/UI-0005.md), [ANIM-0010](../docs/ANIM-0010.md), [SFX-0006](../docs/SFX-0006.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–F. Record results and justify exclusions.

## Design acceptance

- [ ] Move from hover to controller focus and activate once. Check disabled controls and screen-edge help without blocking the neighbouring target.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0008](../design/LESSON-0008.md)
