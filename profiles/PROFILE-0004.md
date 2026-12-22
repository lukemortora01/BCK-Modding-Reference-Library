# PROFILE-0004 — Throwable object

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0001](PROFILE-0001.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Resolve release, conversion and disposal before applying force. |
| Recommended default | Use ordinary release and impulse for loose objects. |
| Optional | Catch via dock profile |
| Choose one | free body / specialised projectile per launch |
| Lifecycle | Restore ignored contacts on landing and reset. |
| Compatibility | Never accelerate a consumed or reattached object. |
| Clarify only if unresolved | Return, bounce, break or stick on impact? |

**Technical acceptance**

- [ ] Throw toward a full slot then a valid receiver. Verify one result per throw.

**Dependencies** · [PHYS-0001](../docs/PHYS-0001.md) · [PHYS-0004](../docs/PHYS-0004.md) · [ANIM-0007](../docs/ANIM-0007.md)

## Application notes

Decide whether release placement wins. Check for conversion or pending disposal before impulse. Specify torque, collision exceptions and restoration. Use projectile logic only where required.

## Acceptance scenario to run

Throw vertically, at a receiver and into free space. Regrab after impact and verify collision pairs.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include impulse, bounce. See [PHYS-0001](../docs/PHYS-0001.md), [PHYS-0004](../docs/PHYS-0004.md), [OBJ-0003](../docs/OBJ-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–E. Record results and justify exclusions.

## Design acceptance

- [ ] Throw across, beside and away from the receiver. Only an eligible crossing may trigger return. Recover the miss normally.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0001](../design/LESSON-0001.md)
