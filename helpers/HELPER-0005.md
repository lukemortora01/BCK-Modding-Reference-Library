# HELPER-0005 — Observe an exact Harmony overload and limit diagnostic noise

This optional observer counts shop navigation calls. It does not claim the requested page was actually selected. Requires BepInEx, Harmony, Unity and Assembly-CSharp. Call Install once from the plugin and Dispose on shutdown. Supply a stable Harmony ID unique to this observer, separate from other features. One instance per plugin.

[C# source template](PageObserver.cs) · Adapt in your own namespace.

**Contract.** The interval is illustrative. Reports are emitted on calls only, so the last partial interval may be discarded. Do not retry an unavailable hook each frame. Before shipping inspect other owners and validate behavior with a skipping prefix. If actual success matters, compare pre/post state. Test repeated Install, burst traffic, debug off, missing signature and disposal without removing another owner’s patch.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Original proposed C# example, uncompiled. No gameplay tests run.

Search terms include BepInEx logging, patch owner, LogDebug, UnpatchSelf, rate limit. See [ARCH-0008](../docs/ARCH-0008.md), [UI-0004](../docs/UI-0004.md), [LIVE-0004](../docs/LIVE-0004.md), [FIX-0007](../docs/FIX-0007.md).
