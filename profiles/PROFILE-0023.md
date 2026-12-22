# PROFILE-0023 — Model creation and comparison

Proposed checklist · BCK-80c15acf · [Common checks](common.md). Runtime acceptance pending. Apply [approved project defaults 7 and 8](../design/Design-Decisions.md) within scope. Other recommendations remain proposed.

Search terms include make this look more vanilla, native style, visual consistency review, refine an existing model, mesh reuse, 3D modelling.

Apply for new or changed visible geometry. For logic-only changes mark modelling inapplicable. Combine with the functional profile. This review never overrides behaviour.

| Decision | Implementation |
| --- | --- |
| Mandatory | Lock approved geometry. Record native comparator keys, bounds, local pivot, shading, ownership and functional constraints. Render the actual result against the comparator using [the workflow](../modelling/workflow.md). |
| Recommended default | Reuse an eligible installed asset unchanged when it matches. Otherwise modify an owned copy locally or author an original shape. |
| Optional | Extra cutaway, edge overlay, material isolation or reduced-size trial |
| Choose one | Per part, reference shared data read-only, adapt an owned instance or build original geometry. Never export a native derivative for distribution. |
| Lifecycle | Cache per live owner, stop owned animation before replacement, release owned meshes and materials once. Never destroy shared references. |
| Compatibility | Preserve pivots, slot order, layer masks, colliders, selection, scale feedback, outline and other mods' changes. Restore only references still owned. |
| Clarify only if unresolved | Which defining silhouette or motif takes priority if the closest references disagree? Present matched views. |

**Dependencies** · [MODEL-0001](../modelling/MODEL-0001.md) · [MODEL-0005](../modelling/MODEL-0005.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [LESSON-0014](../design/LESSON-0014.md) for state continuity.

## Technical acceptance

- [ ] Compare part counts, local and composed bounds, material slots and normals. Record differences from baseline. Run relevant [reliability checks](../docs/reliability.md) through refresh, theme switch, restart and teardown.
- [ ] Verify animation extremes and interaction priorities. Treat unavailable renders or runtime tests as pending.

## Design acceptance

- [ ] Review matched front, side, back, three-quarter, wire and task-distance images. Reject unrelated changes, silhouette loss, shading seams and hidden feedback. Seek approval for subjective departures.
