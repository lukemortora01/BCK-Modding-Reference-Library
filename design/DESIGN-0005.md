# DESIGN-0005 — Match motion and sound to the action

**Project convention** · [Approved scope 3](Design-Decisions.md). Community recommendation. Separate the moment an action succeeds from the movement that shows its result. Give each cue a target, trigger and interruption rule.

## Native evidence and limits

- [Docking](../docs/ANIM-0002.md) attaches before alignment and can request audio before the finishing scale punch. Just-spawned objects can suppress both cues. Tablet and onion sack use different sounds despite sharing motion.
- [Dish insertion](../docs/ANIM-0005.md) punches the content parent. [Grill landing](../docs/ANIM-0004.md) can request overlapping punches. A blocked [fence](../docs/ANIM-0010.md) uses position feedback. A native refill follows an [arc](../docs/ANIM-0006.md).
- The base withdrawal path has [no verified generic pickup grow](../docs/ANIM-0003.md). A new item spawn and an ordinary pickup are different events.

**Inference.** A brief scale change can acknowledge contact without moving a settled object away from its destination. Travel is useful when the player needs to see where stock went. Directional rejection can use position instead.

## Implementation

For holdables, stations, customer actions and interfaces, choose the matching [motion and audio pair](Animation-Standards.md). Reuse a native action once where its side effects are wanted. For independent visuals cancel only owned effects. Avoid replaying insertion for a second sound or adding another punch because a slot is already moving.

[Jar travel](LESSON-0001.md), [bat anticipation](LESSON-0007.md) and [banana replenishment](LESSON-0005.md) illustrate different timing needs. Explicitly justify a delay before control is available. Cooking, safety gates and deliberate aim dwell can depend on elapsed time.

**Acceptance.** Compare success, rejection, initial spawn and immediate reversal. Verify the intended cue count, no extra translation during a scale pulse, no double placement and no stale completion after replacement.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Static native observations, inferred rationale and proposed checks. Mod examples retain the evidence limits of their individual lessons. No gameplay validation in this phase.

Search terms include scale bounce, positional punch, animation speed, sound timing, snappy return.

[ANIM-0001](../docs/ANIM-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [ANIM-0003](../docs/ANIM-0003.md) · [ANIM-0004](../docs/ANIM-0004.md) · [ANIM-0005](../docs/ANIM-0005.md) · [ANIM-0006](../docs/ANIM-0006.md) · [ANIM-0010](../docs/ANIM-0010.md) · [SFX-0002](../docs/SFX-0002.md) · [ARCH-0010](../docs/ARCH-0010.md) · [LESSON-0001](LESSON-0001.md) · [LESSON-0005](LESSON-0005.md) · [LESSON-0007](LESSON-0007.md)
