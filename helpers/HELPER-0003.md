# HELPER-0003 — Rebind one owned object after kitchen replacement

Attach one observer to the plugin host. Repeated requests replace one pending job. The sample creates an empty owned marker so setup can be counted without cloning an interactive prefab. Requires Unity and Assembly-CSharp. The native property OHNNFGKFGMC maps to get_currentSceneInstance (0x0600394A) in this snapshot. Recheck the property name on updates.

[C# source template](KitchenBinding.cs) · Adapt in your own namespace.

**Contract.** Add through GetComponent then AddComponent only when absent. Keep this observer off any subtree it replaces. For a real installation validate the mount, model and collider inventory as well as the marker. Stage inactive, roll back partial allocation on exceptions and activate only when consistent. OnDisable is the teardown boundary for this enabled subscription. If a persistent host outlives the plugin, explicitly disable and remove its observer.

One frame coalesces notifications without guaranteeing readiness. If the root is missing request again from a verified readiness signal or bounded retry. When a child can change without its root changing, also request on that child’s replacement. Test two notifications in one frame, unrelated additive unload, an initially absent root, disabled observer and a same-scene replacement.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Original proposed C# example, uncompiled. No gameplay tests run.

Search terms include idempotent setup, sceneLoaded, sceneUnloaded, coroutine cancellation, unsubscribe. See [ARCH-0004](../docs/ARCH-0004.md), [ARCH-0006](../docs/ARCH-0006.md), [FIX-0006](../docs/FIX-0006.md), [FIX-0008](../docs/FIX-0008.md), [PROFILE-0017](../profiles/PROFILE-0017.md).
