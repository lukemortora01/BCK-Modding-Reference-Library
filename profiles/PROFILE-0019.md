# PROFILE-0019 — Standard ingredient

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Map identity per state through supply, transformation, assembly, order policy, freshness, disposal and reset. |
| Recommended default | Use the nearest compatible food route and preserve unrelated categories. |
| Optional | Cooking or chopping |
| Choose one | individual object / dispensed portion per transfer |
| Lifecycle | Release owned registrations and effects on replacement. |
| Compatibility | Detect ID collisions and preserve other ingredient mappings. |
| Clarify only if unresolved | What can be ordered, returned, stacked or discarded? |

**Technical acceptance**

- [ ] Trace one unit from supply to service and a second to disposal. Check count, freshness and next customer. For orderable states compare a matching and nonmatching preparation against the same request. Record which states share capacity and which satisfy the order.

**Dependencies** · [ING-0001](../docs/ING-0001.md) · [STOCK-0002](../docs/STOCK-0002.md) · [ING-0004](../docs/ING-0004.md) · [ING-0005](../docs/ING-0005.md) · [ING-0007](../docs/ING-0007.md) · [PHYS-0003](../docs/PHYS-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0015](../design/LESSON-0015.md)

## Design acceptance

- [ ] Compare recognition and state at shelf, in hand and on the dish wherever visible. Check each transition has legible feedback.

For visible model work inherit [PROFILE-0023](PROFILE-0023.md). Compare [food layers](../modelling/MODEL-0006.md) from stock to preparation, cooking, stacking and disposal.
