# HELPER-0004 — Cancellable delay with a binding check

For an exclusively owned badge use a replaceable timer. This example needs Unity and the supplied DOTween. It does not take control of a native popSeq. The delay is an example value.

[C# source template](BadgeDelay.cs) · Adapt in your own namespace.

**Contract.** Call Cancel before reusing, pooling, detaching or destroying the badge, even if it will show the same ingredient. Attach once to the controlling view. The link covers host destruction. It does not track an independently replaced badge. This timer has no property setter. For actual motion cancel before removing the animated Transform. Keep callbacks that commit game state outside an abandoned visual.

For loops capture the current object inside the iteration before scheduling. Check it again on use. If the layout is rebuilt, also invalidate the generation. Test repeated HideLater, external Cancel, replacement with the same item, owner disable and completion that disables its own host.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Original proposed C# example, uncompiled. No gameplay tests run.

Search terms include DOTween, safe callback, owned sequence, stale target, generation. See [ANIM-0009](../docs/ANIM-0009.md), [FIX-0001](../docs/FIX-0001.md), [FIX-0002](../docs/FIX-0002.md), [FIX-0003](../docs/FIX-0003.md), [HELPER-0001](../helpers/HELPER-0001.md).
