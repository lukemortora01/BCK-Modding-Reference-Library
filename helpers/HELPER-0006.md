# HELPER-0006 — Route one accepted interaction to a dock or feedback

[InteractionRoute.cs](InteractionRoute.cs) · Original optional source for adaptation. BCK-80c15acf comparison only. Uncompiled and untested. No shared DLL.

Requires UnityEngine, its audio module and Assembly-CSharp. Run on the Unity thread. Prefer normal release for ordinary items. For an exclusive custom receiver, resolve the current item and dock and call TryDock once instead of another attach attempt. Supply a pure eligibility check covering live binding, enabled components, free released item, valid reach, visibility, eligibility and current occupancy. Never use a post-release second attempt after native success.

The guard rejects nested calls. It cannot deduplicate two sequential input notifications. The caller owns edge detection and must stop processing on true. False leaves a miss for normal handling. ReceiveItem can reparent, set kinematic state, notify listeners and start both feedback channels. Exclude delivery areas and unreviewed overrides. Exceptions propagate and can leave partial state. Reconcile ownership before retrying.

Use Acknowledge only for missing channels after a separate accepted action. Pass an enabled visual with an available punch channel and an already resolved clip on an owned, correctly routed and configured source after startup. PunchAnim completes a prior punch. Playback uses current pitch and volume. For actual storage selection prefer HELPER-0002. Discard the route on item replacement and stop owned audio on teardown.

Test wrong receiver, busy receiver, nested callback and one accepted release. Count one attachment and no doubled cue. Test disabled sound and visual replacement.

Search terms include exclusive dock, snap back, interaction gate, native placement bounce, storage cue.

[PROFILE-0003](../profiles/PROFILE-0003.md) · [OBJ-0003](../docs/OBJ-0003.md) · [ANIM-0001](../docs/ANIM-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [SFX-0002](../docs/SFX-0002.md) · [HELPER-0002](../helpers/HELPER-0002.md)
