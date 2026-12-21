// HELPER-0003 | Illustrative, uncompiled. See HELPER-0003.md before adapting.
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
