# LESSON-0013 — Test pickup after granting placement permission

**Origin** · Bun Top QOL · chopping board, rear lettuce, collision grace

**Requirement.** Continue preparation with a bun top left on the board, preserving its familiar position and food condition.

**Earlier approach and problem.** 0.1.0 CanPrep allowed preparation. Feedback isolated catching and jumping mostly to taking the ingredient. Rear lettuce models were a different obstruction. Moving the bun would change the familiar layout.

**Alternative and outcome.** 0.1.1 Held and Separate temporarily ignore selected solid collider pairs and restore them in finally. FilterRear guards a specific sliced-lettuce callback while the bun remains, preserving unrelated callbacks. Earlier feedback reported the changes worked.

**Why it matters.** An allowed destination still needs a clean exit path. Separate physical interference from decorative display overlap before moving a model or disabling collision globally.

**Acceptance check.** 17 Dec feedback and Source/BunTopQOL.cs 0.1.0 versus 0.1.1. Pickup hooks are outside the ISOLATED build. No independent regression run.

**Evidence and limits.** Take each ingredient and the bun in both orders. Check sliced lettuce, dirty and stale state, repeated takes and reset while separating. Ensure all collision ignores owned by the action are released. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0004](DESIGN-0004.md) · [OBJ-0004](../docs/OBJ-0004.md) · [PHYS-0001](../docs/PHYS-0001.md) · [ING-0002](../docs/ING-0002.md) · [ANIM-0005](../docs/ANIM-0005.md) · [PROFILE-0008](../profiles/PROFILE-0008.md)
