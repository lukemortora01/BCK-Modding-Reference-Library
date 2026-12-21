# HELPER-0003 — Rebind one owned object after kitchen replacement

Attach one observer to the plugin host. Repeated requests replace one pending job. The sample creates an empty owned marker so setup can be counted without cloning an interactive prefab. Requires Unity and Assembly-CSharp. The native property OHNNFGKFGMC maps to get_currentSceneInstance (0x0600394A) in this snapshot. Recheck the property name on updates.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.SceneManagement;

[DisallowMultipleComponent]
public sealed class KitchenBinding : MonoBehaviour
{
    GameObject root, marker;
    Coroutine pending;
    int generation;

    void OnEnable()
    {
        SceneManager.sceneLoaded += Loaded;
        SceneManager.sceneUnloaded += Unloaded;
        GameManager.callbackOnGameSeasonChange += Request;
        Request();
    }

    void Loaded(Scene scene, LoadSceneMode mode) => Request();
    void Unloaded(Scene scene)
    {
        if (!root || root.scene == scene) Release();
        Request();
    }

    public void Request()
    {
        if (!this || !isActiveAndEnabled) return;
        Cancel();
        pending = StartCoroutine(Reconcile(generation));
    }

    IEnumerator Reconcile(int ticket)
    {
        yield return null;
        if (!this || !isActiveAndEnabled || ticket != generation) yield break;
        pending = null;
        var next = SeasonModelSpawner.OHNNFGKFGMC;
        if (!next || !next.scene.isLoaded) { Release(); yield break; }
        if (root == next && marker && marker.transform.parent == next.transform)
            yield break;

        Release();
        root = next;
        marker = new GameObject("Owned kitchen marker");
        marker.transform.SetParent(root.transform, false);
    }

    void Cancel()
    {
        ++generation;
        if (pending != null) StopCoroutine(pending);
        pending = null;
    }

    void Release()
    {
        var old = marker;
        marker = root = null;
        if (old) { old.SetActive(false); Destroy(old); }
    }

    void OnDisable()
    {
        SceneManager.sceneLoaded -= Loaded;
        SceneManager.sceneUnloaded -= Unloaded;
        GameManager.callbackOnGameSeasonChange -= Request;
        Cancel();
        Release();
    }
}
```

**Contract.** Add through GetComponent then AddComponent only when absent. Keep this observer off any subtree it replaces. For a real installation validate the mount, model and collider inventory as well as the marker. Stage inactive, roll back partial allocation on exceptions and activate only when consistent. OnDisable is the teardown boundary for this enabled subscription. If a persistent host outlives the plugin, explicitly disable and remove its observer.

One frame coalesces notifications without guaranteeing readiness. If the root is missing request again from a verified readiness signal or bounded retry. When a child can change without its root changing, also request on that child’s replacement. Test two notifications in one frame, unrelated additive unload, an initially absent root, disabled observer and a same-scene replacement.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Original proposed C# example, uncompiled. No gameplay tests run.

Search terms include idempotent setup, sceneLoaded, sceneUnloaded, coroutine cancellation, unsubscribe. See [ARCH-0004](../docs/ARCH-0004.md), [ARCH-0006](../docs/ARCH-0006.md), [FIX-0006](../docs/FIX-0006.md), [FIX-0008](../docs/FIX-0008.md), [PROFILE-0017](../profiles/PROFILE-0017.md).
