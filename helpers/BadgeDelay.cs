// HELPER-0004 | Illustrative, uncompiled. See HELPER-0004.md before adapting.
using UnityEngine;
using DG.Tweening;

public sealed class BadgeDelay : MonoBehaviour
{
    Sequence pending;
    int generation;

    public void HideLater(GameObject badge)
    {
        if (!this) return;
        Cancel();
        if (!isActiveAndEnabled || !badge || !badge.activeInHierarchy) return;
        int ticket = generation;
        var seq = DOTween.Sequence();
        pending = seq;
        seq.SetRecyclable(false).SetAutoKill(true);
        seq.SetLink(gameObject, LinkBehaviour.KillOnDestroy);
        seq.AppendInterval(0.1f);
        seq.OnKill(() => {
            if (ReferenceEquals(pending, seq)) pending = null;
        });
        seq.OnComplete(() => {
            if (!this || !isActiveAndEnabled || generation != ticket ||
                !ReferenceEquals(pending, seq) || !badge ||
                !badge.activeInHierarchy) return;
            pending = null;
            badge.SetActive(false);
        });
    }

    public void Cancel()
    {
        ++generation;
        var old = pending;
        pending = null;
        if (old != null && old.IsActive()) old.Kill(false);
    }

    void OnDisable() => Cancel();
    void OnDestroy() => Cancel();
}
