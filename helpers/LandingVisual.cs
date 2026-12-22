// HELPER-0001 | Illustrative, uncompiled. See HELPER-0001.md before adapting.
using UnityEngine;
using DG.Tweening;

public sealed class LandingVisual : MonoBehaviour
{
    Tween pulse;
    Vector3 rest;

    public void Play()
    {
        if (!isActiveAndEnabled) return;
        Cancel();
        rest = transform.localScale;
        pulse = transform.DOPunchScale(Vector3.one * 0.1f, 0.2f, 10, 1f)
                         .SetEase(Ease.OutSine).SetAutoKill(false);
    }

    public void Cancel()
    {
        if (pulse == null) return;
        pulse.Kill(false);
        pulse = null;
        transform.localScale = rest;
    }

    void OnDisable() => Cancel();
    void OnDestroy() => Cancel();
}
