# HELPER-0002 — Guarded storage sound

**Proposed, uncompiled.** On an established active native player with a known enabled channel, use player.PlaySoundOneShot(SoundId.GetFromStorage, 1f, false) for a take. For an options click after global startup use AudioPlayer.PlayGlobalSound(SoundId.UIClick, 1f). Omit these calls when the native action already requests the sound.

When a separate source needs explicit lifetime checks, pass an exclusive Unity AudioSource already routed to the game's SFX mixer group, configured for [local playback](../docs/SFX-0001.md). Call after the manager has populated its pools and the initial silence window has elapsed. Requires Unity and Assembly-CSharp.

```csharp
static bool TryStorage(UnityEngine.AudioSource source, bool placing)
{
    var manager = AudioManager.instance;
    if (!manager || !manager.isActiveAndEnabled || !manager.audioMixer ||
        !source || !source.isActiveAndEnabled || !source.outputAudioMixerGroup)
        return false;

    var clip = manager.GetSFXClip(placing
        ? SoundId.PutOnStorage : SoundId.GetFromStorage);
    if (!clip || !source || !source.isActiveAndEnabled) return false;
    source.pitch = 1f;
    source.PlayOneShot(clip);
    return true;
}
```

True means requested. Repeats can overlap. This preserves variant selection but bypasses AudioPlayer startup checks. Gate once per accepted action, stop the owned source on disable, release it on teardown and reacquire on theme change. Check inactive sources, both branches and mixer mute. See [examples](../examples/README.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include safe audio, pickup sound, active source. See [SFX-0001](../docs/SFX-0001.md), [SFX-0002](../docs/SFX-0002.md), [SFX-0004](../docs/SFX-0004.md).
