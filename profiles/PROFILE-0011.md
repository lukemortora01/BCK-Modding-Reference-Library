# PROFILE-0011 — Customer interaction and penalty checklist

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Resolve current visit and eligibility before a reaction. |
| Recommended default | Bind once to the relevant visit event. |
| Optional | Complaint or star loss |
| Choose one | cosmetic / scored outcome per trigger |
| Lifecycle | Clear per-visit flags on departure and abort. |
| Compatibility | Preserve unrelated reactions and review modifiers. |
| Clarify only if unresolved | Does it affect rating, when and by how much? |

**Technical acceptance**

- [ ] Repeat across two visits and force a cancellation. Check one intended result per eligible event.

**Dependencies** · [CUST-0002](../docs/CUST-0002.md) · [CUST-0003](../docs/CUST-0003.md) · [CUST-0004](../docs/CUST-0004.md) · [ANIM-0011](../docs/ANIM-0011.md)

## Application notes

Proposed for a customer who reacts once to an action, with an optional rating effect.

1. Resolve the current controller after spawn. Key state to the visit instance. Use IsWaitingOrder for a waiting-only action or IsOnPenalizableTime for a witnessed offence. Check location and outfit exceptions before recording it.
2. Choose cosmetic, warning or scored behaviour. Mark the trigger consumed before dispatch to prevent re-entry. For an existing warning use the manager path so auto-complaint, immunity and viewer response still work. Avoid also playing its reaction manually.
3. For a new reason, decide whether it changes mood, text, coins and timed score. Prefer one evaluation adjustment before consumers read the grade. Keep a separate per-visit ledger if the native failure enum is unsuitable. Recompute from the unmodified result and clamp once. Never subtract again on redraw.
4. For skins, choose replacement versus a new persistent breed first. Follow the selection and model checklists in CUST-0005 and CUST-0006. Keep outfit rules independent.
5. Clear state on departure or replacement. Cancel owned delays, detach callbacks and validate the current instance again after awaits. Reacquire the controller after theme or game changes.

**Acceptance.** Repeat the action twice. Expect one reaction and at most one intended deduction. Replay with penalties disabled, an immune outfit, a viewer awaiting escalation, a simultaneous independent complaint and a new customer. Verify review, mood and reward separately.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include custom complaint, witness, rating penalty, customer skin. See [CUST-0002](../docs/CUST-0002.md), [CUST-0003](../docs/CUST-0003.md), [CUST-0005](../docs/CUST-0005.md), [CUST-0006](../docs/CUST-0006.md), [CUST-0007](../docs/CUST-0007.md), [LIVE-0004](../docs/LIVE-0004.md), [UI-0002](../docs/UI-0002.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include B–F. Record results and justify exclusions.

## Design acceptance

- [ ] Trigger and suppress the same complaint. Check the reaction and penalty against eligibility with no repeated cue or hidden second charge.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [DESIGN-0006](../design/DESIGN-0006.md) · [LESSON-0010](../design/LESSON-0010.md)
