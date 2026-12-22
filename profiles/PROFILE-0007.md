# PROFILE-0007 — Floor hazard

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0018](PROFILE-0018.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Separate visual, support and hazard eligibility. |
| Recommended default | End contact effects when the mark is removed. |
| Optional | Slip with explicit rules |
| Choose one | cosmetic only / gameplay trigger per surface |
| Lifecycle | Release contacts and update supported objects on absorption. |
| Compatibility | Avoid duplicate effects from multiple colliders. |
| Clarify only if unresolved | Which surfaces and actors should be affected? |

**Technical acceptance**

- [ ] Enter with two colliders, absorb and re-enter. No lingering effect.

**Dependencies** · [PHYS-0003](../docs/PHYS-0003.md) · [ANIM-0012](../docs/ANIM-0012.md)

## Application notes

Define separate visual, hazard trigger and physical support roles. Specify player eligibility, duplicate-contact handling, removal, cleanup on reset and what happens to objects resting above the mark. Slipping needs independent evidence or a mod-specific rule.

## Acceptance scenario to run

Enter twice, clean partially, remove while occupied and change theme. Verify no lingering movement effect or floating object.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include spill, slip, cleanup. See [PHYS-0003](../docs/PHYS-0003.md), [PHYS-0002](../docs/PHYS-0002.md), [ARCH-0006](../docs/ARCH-0006.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E, G. Record results and justify exclusions.

## Design acceptance

- [ ] Compare floor and counter drops. Watch the surface shrink to zero. Debris stays supported and the hazard ends with its intended state.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [LESSON-0006](../design/LESSON-0006.md)
