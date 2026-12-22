# LESSON-0006 — Keep peels supported while spills shrink

**Origin** · Bananas4Burgies · peel clipping, bounded scatter, surface height

**Requirement.** Distribute debris without piling it into a corner. Let settled peels follow the surface as cleaning removes a spill.

## What worked

The project owner confirmed the 0.5.2 peel placement and cleaning fix on 22 December 2026. The peel follows the visible spill down, stays full size and remains on the floor after cleaning. This is a mod-specific observation for Bananas4Burgies. Native Splat provides cleaning and animation. Physical support and slip behaviour require separate decisions.

In 0.5.0 the floor alone determined height. In 0.5.1 Land varied yaw and spacing within a bounded pattern. The support calculation tested only the centre against an ellipse and subtracted 0.002 from the top. It could miss a strip over an edge. Sample B1 and feedback document the symptom without isolating a single cause.

## Reuse for objects resting on a shrinking surface

1. Keep the floor point and upright pose independent of the spill. Parenting would transfer scale and destruction. Keep the cleaning trigger accessible.
2. Track active visual meshes in the same scene near the same floor height. Register once, remove on disable or destruction and restore on enable. Share read-only geometry between matching instances. Never change the source mesh.
3. At landing and in LateUpdate, transform the current spill triangles into the upright object's floor-relative coordinates. Compare their horizontal bounds with the low contact areas of the object. Ignore collapsed or hidden surfaces.
4. Start from bare floor on every pass. Take the highest overlapping triangle bound across all eligible spills. Add a small clearance only while supported. Recompute when cleaning changes the visible scale. Native removal can occur before the scale reaches zero.
5. Only adjust a free-standing, landed kinematic object. Stop on pickup, attachment, counter placement or disposal. Re-establish the floor point on landing. Keep selection, collision and hazard state independent.

## Limits and checks

Spills.cs in 0.5.2 uses BananaImpact.Land, PeelSurface.Bind, Overlaps, Top and Height, and BananaPeel.Stand and LateUpdate. It tracks banana spills only. Three rectangles cover the lower 0.09 units of Fruit.bin mesh 11. Clearance is 0.002 world units. Refit these values for each model and account for any pivot offset. The calculation assumes yaw-only uniform spill scale and a unit-scale upright object. Bounds can lift slightly early at irregular edges. Unreadable meshes use a broader approximation.

Offline checks for BCK-80c15acf covered 1,473 low vertices, 72 angles at 11 scales, edge contact, separation and overlapping heights in both orders. The owner confirmed the overall result. Individual runtime cases were not reported separately.

**Repeat in game.** Drop one fruit and a bunch near a wall. Pause halfway through cleaning. Remove the higher of two overlapping marks and check the remaining support, then clear both. Pick up mid-clean, place on a counter, drop back and bin. Verify paper access, outline, unchanged scale, no residual lift and no stale support after restart or theme change. Profile crowded scenes before broader reuse.

[Project evidence](../investigation/design-evidence.md) · [Cleaning](../docs/PHYS-0003.md) · [Animation](../docs/ANIM-0012.md)

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [DESIGN-0005](DESIGN-0005.md) · [PHYS-0003](../docs/PHYS-0003.md) · [ANIM-0012](../docs/ANIM-0012.md) · [PROFILE-0007](../profiles/PROFILE-0007.md)
