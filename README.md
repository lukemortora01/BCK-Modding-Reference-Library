# BCK-Modding-Reference-Library
A reference library for Burgie's Cozy Kitchen to aid and assist in mod development

## Find an answer

1. Search the [master index](index/README.md) by task or alias. Tools can filter [references.json](index/references.json) or look up [exact native symbols](index/symbols.json).
2. Compare your assemblies with the [build fingerprints](compatibility/ARCH-0001.md). Read the matching entry and its evidence labels.
3. If a topic is missing, check [coverage](investigation/coverage.md) before starting a new investigation.

Phase 2 maps the native architecture of one [game snapshot](compatibility/ARCH-0001.md). Start with [startup and services](docs/ARCH-0002.md), [game state](docs/ARCH-0003.md), [theme replacement](docs/ARCH-0004.md), [item ownership](docs/ARCH-0005.md), [restocking](docs/ARCH-0006.md), [resource lookup](docs/ARCH-0007.md) or [patch selection](docs/ARCH-0008.md). Findings come from static inspection. Runtime checks remain open.

## Library map

| Need | Start here |
| --- | --- |
| Resume investigation | [State](investigation/state.md) · [Roadmap](investigation/roadmap.md) · [Open work](investigation/outstanding.md) · [Resources](investigation/resources.md) |
| Interpret a finding | [Standards](docs/standards.md) · [Design](design/README.md) · [Project integration](project-integration/README.md) |
| Plan a mod | [Profiles](profiles/README.md) · [Examples](examples/README.md) · [Helpers](helpers/README.md) |
| Add a finding | [Contributing](CONTRIBUTING.md) · [Template](templates/reference.md) · [Agent instructions](AGENTS.md) |
| Review changes | [Changelog](CHANGELOG.md) · [Licensing proposal](docs/licensing.md) |
