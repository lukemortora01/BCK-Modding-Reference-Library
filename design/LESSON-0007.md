# LESSON-0007 — Accept aim above the head without losing contact

**Origin** · Wiffle Bat · bat hitbox, overhead aim, scale bounce

**Requirement.** Make a held prop clear the counter, target customers intentionally and settle on a forgiving rack.

**Earlier approach and problem.** World.cs 0.1.0 used point distances for docking and snapped immediately. In 0.1.2 the 12° centre test still missed high aim. Feedback reported held penetration and low clearance. A positional landing bob was rejected as a design direction. Its presence in a specific earlier build is unconfirmed.

**Alternative and outcome.** 0.1.3 SafePose queries capsule shapes, raises the resting camera offset from −0.18 to −0.055 on Y and constrains reach. Aimed keeps the centre test and adds a horizontal 12° check with vertical allowance up to head half-height + 0.55. Separate position and 0.35 s dwell gates remain. InCatch and LookingAtRack cover return. Settle travels over 0.16 s then oscillates scale for 0.28 s.

**Why it matters.** Generosity belongs on the intended axis. A short strike can coexist with deliberate dwell. LateUpdate has a 0.10 s approach, a wind-up ending at 0.24, contact at 0.29 and return from 0.52 to 0.67 s. These are phase boundaries, not one 0.30 s action.

**Acceptance check.** 20 Dec feedback, B2 and World.cs 0.1.0, 0.1.2 and 0.1.3. Source confirms query-based clearance, not a fully simulated held body. Final contact alignment untested.

**Evidence and limits.** Sweep above short and tall customers, miss laterally, turn away during dwell and cross the counter lip. Watch the grip at impact and verify the dock centre stays fixed during the final pulse. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0005](DESIGN-0005.md) · [OBJ-0001](../docs/OBJ-0001.md) · [PHYS-0001](../docs/PHYS-0001.md) · [ANIM-0002](../docs/ANIM-0002.md) · [CUST-0004](../docs/CUST-0004.md) · [PROFILE-0001](../profiles/PROFILE-0001.md) · [PROFILE-0003](../profiles/PROFILE-0003.md)
