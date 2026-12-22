# BCK-Modding-Reference-Library

**v1.0.0 · 22 December 2026** · [Release notes](CHANGELOG.md) · [CC BY 4.0 documentation and MIT code](LICENSE.md)

An **unofficial community modding reference** for Burgie's Cozy Kitchen. Independent of the game's developer and publisher. Native findings cover one [identified snapshot](compatibility/README.md). Examples and recommendations are labelled separately.

[Source policy](docs/source-eligibility.md) · [Contribution guide](CONTRIBUTING.md) · [Coverage](investigation/coverage.md) · [Retrieval exercises](investigation/retrieval.md) · [Validation report](investigation/validation.md) · [Reuse guidance](docs/licensing.md)

[Native modelling catalogue](modelling/README.md) · [Model workflow and prompts](modelling/workflow.md) · [Beginner quick start](docs/quick-start.md) · [ChatGPT project setup](project-integration/README.md) · [Other tools](project-integration/environments.md)

## Build a feature

Describe the action in ordinary language. Use [quick choices](index/quick.md) or the [glossary](index/glossary.md), combine [profiles](profiles/README.md) and check [worked requests](examples/requests.md). [Agent instructions](AGENTS.md) and [C# templates](helpers/README.md) are independent of any AI provider.

## Find an answer

1. Search the [master index](index/README.md) by task or alias. Tools can filter [references.json](index/references.json) or look up [exact native symbols](index/symbols.json).
2. Compare your assemblies with the [build fingerprints](compatibility/ARCH-0001.md). Read the matching entry and its evidence labels.
3. If a topic is missing, check [coverage](investigation/coverage.md) before starting a new investigation.

Phase 2 maps the native architecture of one [game snapshot](compatibility/ARCH-0001.md). Start with [startup and services](docs/ARCH-0002.md), [game state](docs/ARCH-0003.md), [theme replacement](docs/ARCH-0004.md), [item ownership](docs/ARCH-0005.md), [restocking](docs/ARCH-0006.md), [resource lookup](docs/ARCH-0007.md) or [patch selection](docs/ARCH-0008.md). Findings come from static inspection. Runtime checks remain open.

## Object interactions and physics

Phase 3 covers [aim and input](docs/OBJ-0001.md), [pickup](docs/OBJ-0002.md), [docks](docs/OBJ-0003.md), [stock](docs/OBJ-0004.md), [stacking](docs/OBJ-0005.md) and [object exceptions](docs/OBJ-0006.md). For physical behaviour see [held bodies](docs/PHYS-0001.md), [layers and materials](docs/PHYS-0002.md), [messes](docs/PHYS-0003.md) and [projectiles](docs/PHYS-0004.md). [Implementation profiles](profiles/README.md) and [design observations](design/DESIGN-0001.md) remain open for validation.

## Animations and sounds

Find an effect by [ordinary action name](docs/catalogue.md), [receiver and branch](docs/SFX-0002.md) or [exact clip and caller](index/audio.json). Start with the [scale punch](docs/ANIM-0001.md) and [audio routes](docs/SFX-0001.md) before copying timing or pitch.

## Ingredients, stock and preparation

Start with [seven ingredient routes](docs/ingredients.md) and the [asset index](index/ingredients.json). Check [capacity](docs/STOCK-0001.md), [freshness](docs/STOCK-0002.md), [cooking](docs/ING-0003.md), [viewer requests](docs/LIVE-0001.md) and [evaluation](docs/ING-0005.md). Compare [ingredient mod source](docs/ING-0008.md) and [implementation profiles](profiles/README.md) before implementing a variant.

## Customers, orders and livestream

Start with the [customer guide](docs/customers.md) and [breed and outfit index](index/customers.json). For mod development check [Harmony overlaps](docs/LIVE-0004.md), [customer penalties](profiles/PROFILE-0011.md) and [order extensions](profiles/PROFILE-0012.md).

## UI, configuration and visual presentation

Start with the [UI guide](docs/ui.md). Compare [native settings](docs/UI-0006.md) with [Shared Mod Menu registration](docs/UI-0007.md). Find [layout values](docs/UI-0008.md), [object and lighting samples](design/DESIGN-0002.md) and [visual metadata](index/visuals.json).

## Reliability and compatibility

Start with the [development and acceptance checklist](docs/reliability.md). Find a warning in the [issue register](investigation/issues.md), compare [patch overlaps](compatibility/patches.md) and adapt [independent C# examples](helpers/README.md). Historical symptoms, confirmed native defects and suggested mitigations are labelled separately.

## Design and lessons learned

Start a [design review](design/Design-Principles.md), look up [lessons by mod](design/Lessons-Learned.md) or compare [approved project defaults](design/Design-Decisions.md). The profiles include checks for how an interaction feels as well as what it does.

## Library map

| Need | Start here |
| --- | --- |
| Resume investigation | [State](investigation/state.md) · [Roadmap](investigation/roadmap.md) · [Open work](investigation/outstanding.md) · [Resources](investigation/resources.md) |
| Interpret a finding | [Standards](docs/standards.md) · [Design](design/README.md) · [Project integration](project-integration/README.md) |
| Plan a mod | [Profiles](profiles/README.md) · [Examples](examples/README.md) · [Helpers](helpers/README.md) |
| Add a finding | [Contributing](CONTRIBUTING.md) · [Template](templates/reference.md) · [Agent instructions](AGENTS.md) |
| Review changes | [Changelog](CHANGELOG.md) · [Licensing](docs/licensing.md) |
