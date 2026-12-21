# PROFILE-0013 — Native-style menu

Preliminary proposal for BCK-80c15acf. Use the linked references for native values and exceptions.

1. Choose a side drawer for settings or a centred shop-like panel. Measure the host width, set the pivot and compute the hidden offset from that width.
2. Acquire pause and Escape once. Cancel previous transitions, animate the panel and shade together, and gate input during the swap. Use the corresponding open or close sound once.

**Acceptance.** Open, close mid-entry, reopen, change device, then minimise. Expect one visible layer, no late deactivation and correct cursor ownership.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include drawer, modal, panel animation. See [UI-0003](../docs/UI-0003.md), [UI-0008](../docs/UI-0008.md), [ANIM-0008](../docs/ANIM-0008.md), [SFX-0007](../docs/SFX-0007.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–F. Record results and justify exclusions.

## Design acceptance

- [ ] Reverse open and close mid-animation. Verify shade, sound, focus and selection recover together.

[DESIGN-0002](../design/DESIGN-0002.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0004](../design/LESSON-0004.md)
