// HELPER-0002 | Illustrative, uncompiled. See HELPER-0002.md before adapting.
internal static class StorageAudio
{
    internal static bool TryStorage(UnityEngine.AudioSource source, bool placing)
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
}
