# HELPER-0001 — Cancellable visual punch

**Proposed, uncompiled.** Prefer InteractableItem.PunchAnim for a native item with an unused punch channel. For one exclusively owned visual child use the following Unity and DOTween example. It returns no value and does nothing on an inactive object. Capture the local rest pose after layout, before the first punch.

```csharp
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
```

Cancel before reparenting, reassigning layout or removing the component. Retaining one completed tween until cancellation simplifies baseline restoration. Never assign this to a shared layout root. Verify rapid repeats, cancellation midway and pool reuse at a different scale. See [examples](../examples/README.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include owned tween, scale reset, repeat landing. See [ANIM-0001](../docs/ANIM-0001.md), [ANIM-0002](../docs/ANIM-0002.md), [ANIM-0004](../docs/ANIM-0004.md).
