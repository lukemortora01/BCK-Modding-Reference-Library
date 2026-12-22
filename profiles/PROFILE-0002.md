# PROFILE-0002 — Interactive object

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Map hover, blocker, selection and left/right priority to valid states. |
| Recommended default | Use the native selection route and clear outlines on loss. |
| Optional | Secondary use |
| Choose one | direct target / forwarded target per hit |
| Lifecycle | Unhook input and clear hover on disable. |
| Compatibility | Pass through unrelated input and paused states. |
| Clarify only if unresolved | Which action wins if both are eligible? |

**Technical acceptance**

- [ ] Simultaneous presses produce one winner. Repeat with occupied hands.

**Dependencies** · [OBJ-0001](../docs/OBJ-0001.md) · [OBJ-0006](../docs/OBJ-0006.md) · [PHYS-0002](../docs/PHYS-0002.md)

## Application notes

Place the interaction component on the selectable collider object or provide an explicit forwarder. Define left and right actions, pause gates, hover cancellation, controller support and blocker behaviour.

## Acceptance scenario to run

Move between two targets, press both inputs and close an overlay. Check highlight and reticle recovery.


## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include hover, right click. See [OBJ-0001](../docs/OBJ-0001.md), [OBJ-0006](../docs/OBJ-0006.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–E. Record results and justify exclusions.

## Design acceptance

- [ ] Sweep between touching targets, then use each button with both hand states. The highlight predicts which action wins.

[DESIGN-0001](../design/DESIGN-0001.md) · [DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0005](../design/LESSON-0005.md)
