# LESSON-0015 — Follow the object through the next action

**Origin** · Example mod comparison · fryer basket, cup attachment, ingredient marker

**Requirement.** Keep a custom ingredient recognisable to later actions even after a container or presentation changes.

**Earlier approach and problem.** The inspected implementations separate cup attachment, dish markers and scoring. No failed release is documented. Checking only the initial placement would miss a later mismatch.

**Alternative and outcome.** Icecream passes flavour through cup attachment. Pickles carries the ingredient check into a marker and has separate score hooks. FriedEgg evaluates dish marker counts. The fryer basket tracks suppressed colliders for teardown. These are different techniques, not successive versions of a fix.

**Why it matters.** Separate what the player sees from the data later handlers consume. Trace detachment, serving, error feedback and cleanup before calling a new interaction complete.

**Acceptance check.** [Four binary inspections](../investigation/ingredient-examples.md) identify exact plugin methods. Comparison only. No original design history, C# source, compatible build or successful combined run established.

**Evidence and limits.** Attach then detach a cup, break up a burger and interrupt a basket transfer. Check visible state, quantities, score and restored collision independently. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0006](DESIGN-0006.md) · [OBJ-0005](../docs/OBJ-0005.md) · [ING-0005](../docs/ING-0005.md) · [ARCH-0009](../docs/ARCH-0009.md) · [PROFILE-0005](../profiles/PROFILE-0005.md) · [PROFILE-0010](../profiles/PROFILE-0010.md)
