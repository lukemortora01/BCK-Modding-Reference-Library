// HELPER-0005 | Illustrative, uncompiled. See HELPER-0005.md before adapting.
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
