# PROFILE-0020 — Stock container

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0006](PROFILE-0006.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Define slots, take order, depletion, restoration, capacity and replenishment ownership. |
| Recommended default | Follow finite forward withdrawal and reverse refill when applicable. |
| Optional | Thrown return or bulk crate |
| Choose one | finite / unlimited source |
| Lifecycle | Reconcile inactive children and cached poses once per new owner. |
| Compatibility | Check capacity modifiers before adding slots. |
| Clarify only if unresolved | Capacity, restock trigger and returnable states? |

**Technical acceptance**

- [ ] Empty, overfill, replace kitchen and refill twice. Compare slots, callbacks and visible units.

**Dependencies** · [STOCK-0001](../docs/STOCK-0001.md) · [ARCH-0006](../docs/ARCH-0006.md) · [OBJ-0004](../docs/OBJ-0004.md) · [ANIM-0003](../docs/ANIM-0003.md) · [ANIM-0006](../docs/ANIM-0006.md) · [FIX-0006](../docs/FIX-0006.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [LESSON-0002](../design/LESSON-0002.md)

## Design acceptance

- [ ] Remove front and last units. Neighbours stay supported and refill begins at the expected origin.
