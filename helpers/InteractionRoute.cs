// HELPER-0006 | Illustrative, uncompiled. See HELPER-0006.md before adapting.
using System;
using UnityEngine;

internal sealed class InteractionRoute
{
    bool busy;

    // One instance per item. Invoke from a custom receiver selection path only.
    internal bool TryDock(GrabableItem item, CounterArea candidate,
                          CounterArea allowed, Func<bool> eligibleNow)
    {
        if (busy || !item || !candidate || !allowed || candidate != allowed ||
            eligibleNow == null) return false;
        busy = true;
        try
        {
            if (!eligibleNow() || !item || !candidate || !allowed ||
                candidate != allowed || !candidate.gameObject.activeInHierarchy ||
                !item.gameObject.activeInHierarchy) return false;
            return candidate.ReceiveItem(item);
        }
        finally { busy = false; }
    }

    // For a separate custom action with no native feedback.
    internal static void Acknowledge(InteractableItem visual, AudioSource channel,
                                     AudioClip clip, bool punch, bool sound)
    {
        if (punch && visual && visual.gameObject.activeInHierarchy)
            visual.PunchAnim(0.1f);
        if (sound && channel && channel.isActiveAndEnabled &&
            channel.outputAudioMixerGroup && clip)
            channel.PlayOneShot(clip);
    }
}
