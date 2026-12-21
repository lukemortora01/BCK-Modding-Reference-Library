# Master index

| ID | Reference | Aliases | Evidence |
| --- | --- | --- | --- |
| ARCH-0001 | [Game data and loader fingerprints](../compatibility/ARCH-0001.md) | build identity, assembly hashes, Assembly-CSharp.dll, Unity version, BepInEx, 0Harmony.dll | native (metadata only) |

## Lookup contract

Search [references.json](references.json) by exact ID, then case-insensitive name or alias. Paths resolve from this directory. Filter builds before following related IDs. Evidence lists the [labels](../docs/standards.md) present on the page. Read individual claims for scope.

Schema version 1 uses unique string IDs, name and path strings, and string arrays for aliases, builds, evidence and related IDs. Empty builds mean no build assigned. Never interpret an empty list as universal compatibility.

[symbols.json](symbols.json) is empty pending member verification. Each future row requires string fields build, assembly, namespace, type, kind, identifier, signature, alias and referenceId. Use an empty namespace only for verified global scope. Match exact case and signature including obfuscated names. One row per build, overload and linked reference. An empty search result means undocumented.

Keep both JSON files and this table in sync. Check paths, IDs and related links before publishing. See [coverage](../investigation/coverage.md) for planned areas.
