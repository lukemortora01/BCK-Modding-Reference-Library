# PROFILE-0004 — Throwable object

**Preliminary proposal.** Decide whether release placement wins. Check for conversion or pending disposal before impulse. Specify torque, collision exceptions and restoration. Use projectile logic only where required.

## Acceptance scenario to run

Throw vertically, at a receiver and into free space. Regrab after impact and verify collision pairs.

Keep feedback choices open pending the [Phase 4 investigation](../investigation/feedback.md).

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include impulse, bounce. See [PHYS-0001](../docs/PHYS-0001.md), [PHYS-0004](../docs/PHYS-0004.md), [OBJ-0003](../docs/OBJ-0003.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–E. Record results and justify exclusions.

## Design acceptance

- [ ] Throw across, beside and away from the receiver. Only an eligible crossing may trigger return. Recover the miss normally.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0001](../design/LESSON-0001.md)
