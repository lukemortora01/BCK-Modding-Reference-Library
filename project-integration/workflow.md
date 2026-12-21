# From a request to an implementation brief

Follow [AGENTS](../AGENTS.md). For a small change, inspect only the requested action, its owner, nearby hooks and affected acceptance checks. Existing compatible code can satisfy inherited requirements. Record that fact instead of rebuilding a working feature. Keep build checks and source locators in the brief so a later agent can reuse them.

## When to ask

| Situation | Action |
| --- | --- |
| Same build, action and receiver with one verified native path | Adopt it including guards, normal suppression and cleanup. Check whether the host already provides it. |
| Approved decision within this mod and scope | Apply it. Ask again only for a conflict or a changed requirement. |
| Several equivalent internal techniques | Choose the least invasive compatible one and document meaningful limitations. |
| Different results for the player without an established choice | Present options together, describe native examples, explain consequences and recommend one with a reason. Hold only dependent work. |
| Missing technical fact | Check the relevant page, source and targeted evidence before asking. Never ask the player to guess a signature or supply routine tuning values. |
| Current proposal or a preference from another mod | Use it as supporting rationale. Do not treat it as approval. |

## Example clarification for an unspecified returnable container

**Where should the container settle?** The tablet has a dedicated hanger. A dedicated dock prevents accidental attachment but limits storage. The onion sack illustrates ordinary counter landing on an eligible surface. Shared surfaces provide flexibility but compete with nearby targets. I recommend a dedicated dock for a wall-mounted tool.

**Should a thrown container return too?** Ordinary release retries eligible overlaps. A bounded flight catch like the modded pickle jar can catch fast crossings but needs visibility and wrong-target tests. I recommend ordinary release unless throwing is an intended shortcut.

Omit either question if the request or current implementation settles it. See [counter matching](../docs/OBJ-0003.md) and [jar comparison](../design/LESSON-0001.md). Do not ask for collider dimensions, easing or a sound ID when the comparator determines them.

## Handoff

Use the [brief](../templates/feature.md). Keep one entry per affected action. If a new discovery changes a recommendation, identify which version and case it affects. Preserve earlier evidence with its scope. Keep private histories outside public submissions.
