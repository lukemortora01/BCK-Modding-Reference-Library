# Design reviews

Start with the closest native action. Record what the player can see, which action wins and when control returns. Compare a normal attempt, a near miss and an interruption under the same camera, input, mode and kitchen. Record the first difference and whether it helps the player.

| Question | Evidence and interpretation | Acceptance checks |
| --- | --- | --- |
| Can I reach the right object without fighting nearby props? | [DESIGN-0001 observations](DESIGN-0001.md) → [DESIGN-0003 targeting](DESIGN-0003.md) | [Interaction](Interaction-Standards.md) |
| Can I recognise the item, its support and remaining stock? | [DESIGN-0002 measurements](DESIGN-0002.md) → [DESIGN-0004 presentation](DESIGN-0004.md) | [Visual](Visual-Standards.md) |
| Did that action succeed, and can I act again? | [DESIGN-0005 feedback](DESIGN-0005.md) | [Animation and sound](Animation-Standards.md) |
| Can I predict what a setting or order will do? | [DESIGN-0006 effective state](DESIGN-0006.md) | [UX](UX-Standards.md) |

## How to classify a finding

- **Verified native behaviour** requires a matching build and code or asset locator. Static timings describe scheduled motion. Perceived speed requires observation.
- **Inferred native principle** connects examples and exceptions. A proposed explanation without supporting comparison remains an **unverified hypothesis**. Neither establishes developer intent.
- **Mod-specific decision** includes preferences and accepted revisions scoped to a named project. **Rejected approach** identifies the particular alternative and cost. A source comparison alone cannot prove a rejection.
- **General recommendation** offers a testable default. **Approved project convention** needs explicit scope and owner approval in the [decision record](Design-Decisions.md). Six defaults are approved for the originating project. They remain community recommendations.

Apply the checks in each matching [profile](../profiles/README.md). Log pass, fail, untested or inapplicable with evidence and a reason for exceptions. Keep the review even where another design works better. Consult the [lessons](Lessons-Learned.md) before repeating an earlier experiment. [Evidence boundaries](../investigation/design-evidence.md) apply throughout.

For a silhouette or material change compare [native geometry](../modelling/README.md) using the [matched-view review](../modelling/workflow.md). This extends the review procedure. Apply [defaults 7 and 8](Design-Decisions.md) within scope. Visual changes must preserve selection, readable state, feedback and physical support.
