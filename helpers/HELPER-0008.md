# HELPER-0008 — Select a finite stock slot without spending twice

[FiniteSlots.cs](FiniteSlots.cs) · Original optional source for adaptation. BCK-80c15acf comparison only. Uncompiled and untested. No shared DLL.

System.Collections.Generic only. Prefer native ItemBox for an existing box. For custom finite stock, read occupancy in stable slot order including inactive children. Find picks the first occupied slot for withdrawal or last empty slot for restoration. A negative result means unavailable. It deliberately does not spend or reserve anything.

Check ID, door, available item and positive transfer count first. On the Unity thread serialize actions per owner. Reserve the selected slot before invoking an operation that can re-enter. Commit occupancy once after success, release the reservation on failure and rebuild the snapshot after each change. Reconcile partial native mutations before retry. Never mirror a native decrement or run this for unlimited supply. Invalidate pending selections on owner change.

Test occupied, empty, occupied. Take selects zero and return selects one. All empty cannot supply and all full cannot receive. Verify a cancelled return leaves capacity and visible count unchanged.

Search terms include stock management, reverse refill, depletion, empty shelf.

[PROFILE-0020](../profiles/PROFILE-0020.md) · [STOCK-0001](../docs/STOCK-0001.md) · [OBJ-0004](../docs/OBJ-0004.md) · [ANIM-0003](../docs/ANIM-0003.md) · [FIX-0006](../docs/FIX-0006.md)
