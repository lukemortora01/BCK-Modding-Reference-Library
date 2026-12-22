# Working on BCK-MRL

## Screen evidence before use

Read [source eligibility](docs/source-eligibility.md) and the [permanent register](investigation/source-exclusions.md) before selecting inputs. This also applies to historical branches, summaries, source comparisons, examples and inherited guidance. Never request, retrieve or investigate permanently excluded material. Third-party mods require explicit owner approval for the specific implementation and scope. An upload is not approval. Preserve independent native and project evidence, including Fridge Expansion. Stop using uncertain findings until provenance is resolved. Record the basis of each claim and trace affected dependencies.

## Investigation and library changes

1. Begin every phase by reading [state](investigation/state.md) on the active investigation branch. Check the checkpoint, build hashes, scope, [coverage](investigation/coverage.md) and [open questions](investigation/outstanding.md). Stop at the requested phase boundary.
2. Search [the index](index/README.md) by ID or alias, then exact native symbol. Read only the matching pages and necessary dependencies. Reuse compatible evidence. Record conflicts instead of silently generalising across builds.
3. Work on a dedicated investigation branch in small commits. Preserve unrelated work. Keep a draft PR. Obtain owner approval before merging, deleting files, force pushing, changing access or visibility, adding external dependencies or applying a licence.
4. Follow [the standards](docs/standards.md) and [publication checks](CONTRIBUTING.md). Treat prior discussions as leads. Never invent an identifier, value or test result. Keep game and mod inputs read-only.
5. Finish every phase by validating links and indexes and updating coverage, unresolved questions, changelog and state in GitHub. Give the checkpoint a unique commit subject and record the next bounded action. Report the branch, SHA, PR, checks and gaps.

## Implementing a feature in a separate mod

Use the active [checkpoint](investigation/state.md) for build and scope. Respect the task boundary. A library review does not authorise edits to another repository.

1. Translate the requested action into [profiles](profiles/README.md). Start with [quick choices](index/quick.md) or an exact name, alias or ID in [references.json](index/references.json). Users need no IDs.
2. Expand only [parents](index/profiles.json) and [common checks](profiles/common.md). Deduplicate by role. Read the applicable technical entries, design checks, relevant rejected alternatives and reliability cases. Search the symbol index by type and signature only when needed. Avoid loading whole assemblies, indexes or past conversations into context.
3. Inspect the latest working mod source, its version, existing hooks, resources, cleanup and accepted decisions. Verify the target build. Do not assume the newest archive is the working baseline. Resolve missing or conflicting source before editing it.
4. Apply explicit current requirements, applicable scoped approvals and matching verified native defaults. Preserve unaffected existing behaviour. Apply the [eight approved defaults](design/Design-Decisions.md) automatically in the originating project when applicable. For other developers they remain recommendations. Do not ask for routine native details or settled choices.
5. Assign each behaviour to one owner. Record required, optional, excluded and unresolved items in the [brief](templates/feature.md). Select one variant per conflicting action.
6. Check [lessons](design/Lessons-Learned.md). Avoid a rejected approach unless changed requirements justify a documented exception.
7. Bundle only unresolved material choices using [clarification rules](project-integration/workflow.md). Continue independent work while answers are pending.
8. Implement within authorised scope. Prefer an existing native path after reviewing side effects. Reuse only the needed [patterns](helpers/README.md). Inspect native code only for a blocking gap, contradictory evidence or incompatible build. Limit inspection to the affected member, caller or asset. Record the gap if unavailable.
9. Run relevant technical, [design](design/Design-Principles.md), lifecycle and [compatibility](docs/reliability.md) checks including failure, interruption and replacement. A compile alone does not verify gameplay.
10. Report versions, implemented behaviours, exclusions, deviations, test evidence and remaining steps. Flag untested requirements explicitly. Do not declare a feature complete from its main action alone.
11. Capture reusable findings with evidence and scope. Propose an update to an existing ID first. For a distinct finding allocate the next unused ID, add aliases, links, exceptions and a reproducible check. Follow the library change rules above when authorised. Otherwise return a proposed change without publishing.

[Worked requests](examples/requests.md) show how to limit retrieval and avoid repeating questions.

For visible 3D changes follow the [model workflow](modelling/workflow.md) and [feature catalogue](modelling/README.md). Use measured neighbours, preserve approved geometry and compare private renders of the actual result under identical conditions. Keep native assets and renders out of contributions. Mark unavailable comparisons pending.
