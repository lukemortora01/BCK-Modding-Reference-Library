# PROFILE-0024 — Customer feature and outfit fit

Proposed checklist · BCK-80c15acf · [Common checks](common.md). Runtime acceptance pending. Apply [approved project defaults 7 and 8](../design/Design-Decisions.md) within scope. Other recommendations remain proposed.

Search terms include modify a customer feature, add clothing, fit a customer accessory, character modelling, new character.

Inherit [PROFILE-0023](PROFILE-0023.md). Add [PROFILE-0021](PROFILE-0021.md) for skin registration. Feature edits alone do not change availability.

| Decision | Implementation |
| --- | --- |
| Mandatory | Match core, head, eyes and both arm anchors. Identify the moving parent for each feature. Preserve all unaffected pieces, markings, expression slots and outfit rules. |
| Recommended default | Fit one feature at a time on a copy of the approved base. Compare with [face](../modelling/MODEL-0002.md), [anatomy](../modelling/MODEL-0003.md) or [wearable](../modelling/MODEL-0004.md) evidence. |
| Optional | Alternate outfit or accent conditional on existing eligibility |
| Choose one | Per rigid piece follow head, body or arm. Split a garment across moving parents only with tested overlap. |
| Lifecycle | Rebind after assignment, remove only owned additions on departure. Repeated assignment must produce one feature per intended slot. |
| Compatibility | Preserve rank gates, seasonal fallback, costume exclusions, original rig and other skin owners. |
| Clarify only if unresolved | Raised or lowered hood, unique markings, intended asymmetry or a choice between incompatible silhouettes. |

**Dependencies** · [CUST-0006](../docs/CUST-0006.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [LESSON-0014](../design/LESSON-0014.md) by analogy for visual identity only.

## Technical acceptance

- [ ] Exercise both eye groups in all three states, head turn, arm motion, outfit change, respawn and teardown. Verify no duplicate parts, gaps, stale ownership or eligibility changes.

## Design acceptance

- [ ] Compare at the counter and in close-up. The identity and expression read separately. Check both profiles for floating roots, lost tip shape, brow overlap and garment clipping. Confirm protected shapes against the previous render.
