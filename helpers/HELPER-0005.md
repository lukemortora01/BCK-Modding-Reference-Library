# HELPER-0005 — Observe an exact Harmony overload and limit diagnostic noise

This optional observer counts shop navigation calls. It does not claim the requested page was actually selected. Requires BepInEx, Harmony, Unity and Assembly-CSharp. Call Install once from the plugin and Dispose on shutdown. Supply a stable Harmony ID unique to this observer, separate from other features. One instance per plugin.

```csharp
using System;
using System.Reflection;
using BepInEx.Logging;
using HarmonyLib;
using UnityEngine;

internal sealed class PageObserver : IDisposable
{
    static PageObserver current;
    readonly Harmony hooks;
    readonly ManualLogSource log;
    readonly bool debug;
    int count;
    float next;

    internal PageObserver(string owner, ManualLogSource logger, bool diagnostics)
    {
        hooks = new Harmony(owner);
        log = logger;
        debug = diagnostics;
    }

    internal void Install()
    {
        if (current != null) return;
        var method = AccessTools.DeclaredMethod(typeof(UIShopCanvas),
            "PressGoShopMenu", new[] { typeof(int) });
        if (method == null || method.IsStatic || method.ReturnType != typeof(void))
        {
            log.LogWarning("Shop observer unavailable on this build.");
            return;
        }
        try
        {
            hooks.Patch(method, postfix: new HarmonyMethod(
                typeof(PageObserver), nameof(After)));
            current = this;
            log.LogInfo("Shop observer ready.");
        }
        catch (Exception e)
        {
            log.LogError("Shop observer failed: " + e.GetType().Name);
            hooks.UnpatchSelf();
        }
    }

    static void After(UIShopCanvas __instance)
    {
        var observer = current;
        if (observer == null || !observer.debug || !__instance) return;
        ++observer.count;
        float now = Time.unscaledTime;
        if (now < observer.next) return;
        observer.next = now + 5f;
        observer.log.LogDebug("Shop calls since last report: " + observer.count);
        observer.count = 0;
    }

    public void Dispose()
    {
        if (!ReferenceEquals(current, this)) return;
        current = null;
        hooks.UnpatchSelf();
    }
}
```

**Contract.** The interval is illustrative. Reports are emitted on calls only, so the last partial interval may be discarded. Do not retry an unavailable hook each frame. Before shipping inspect other owners and validate behavior with a skipping prefix. If actual success matters, compare pre/post state. Test repeated Install, burst traffic, debug off, missing signature and disposal without removing another owner’s patch.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Original proposed C# example, uncompiled. No gameplay tests run.

Search terms include BepInEx logging, patch owner, LogDebug, UnpatchSelf, rate limit. See [ARCH-0008](../docs/ARCH-0008.md), [UI-0004](../docs/UI-0004.md), [LIVE-0004](../docs/LIVE-0004.md), [FIX-0007](../docs/FIX-0007.md).
