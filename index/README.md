# Master index

| ID | Reference | Aliases | Evidence |
| --- | --- | --- | --- |
| ARCH-0001 | [Game data and loader fingerprints](../compatibility/ARCH-0001.md) | build identity, assembly hashes, Assembly-CSharp.dll, Unity version, BepInEx, 0Harmony.dll | native (metadata only) |
| ARCH-0002 | [Startup and persistent services](../docs/ARCH-0002.md) | boot, loading scene, input, Steam, save, scene activation | native, proposed |
| ARCH-0003 | [Mode, pause and service callbacks](../docs/ARCH-0003.md) | gamemode, window, timer, livestream, customer, cursor | native, proposed |
| ARCH-0004 | [Kitchen season replacement](../docs/ARCH-0004.md) | theme, DLC, kitchen change, season detector | native, proposed |
| ARCH-0005 | [Item ownership and interaction contracts](../docs/ARCH-0005.md) | grab, hand, area, destroy, admission, inheritance | native, proposed |
| ARCH-0006 | [Restock and warehouse lifecycle](../docs/ARCH-0006.md) | storeroom, door, reset, respawn, refill, kitchen | native, proposed |
| ARCH-0007 | [Resource caches and utility methods](../docs/ARCH-0007.md) | prefab lookup, Resources.LoadAll, asset path, layer, scriptable | native, proposed |
| ARCH-0008 | [Harmony patch selection](../docs/ARCH-0008.md) | hooks, patch points, postfix, overload, obfuscation | native, mod-source, proposed |

## Lookup contract

Search [references.json](references.json) by exact ID, then case-insensitive name or alias. Paths resolve from this directory. Filter builds before following related IDs. Evidence lists the [labels](../docs/standards.md) present on the page. Read individual claims for scope.

Schema version 1 uses unique string IDs, name and path strings, and string arrays for aliases, builds, evidence and related IDs. Empty builds mean no build assigned. Never interpret an empty list as universal compatibility.

[symbols.json](symbols.json) contains 210 native members across 39 declaring types for BCK-80c15acf. Each row has string fields build, assembly, namespace, type, kind, identifier, signature, alias and referenceId. Use an empty namespace only for verified global scope. Match exact case and signature including obfuscated names. One row per build, overload and linked reference. An empty search result means undocumented.

The alias summarises responsibility. Use referenceId to resolve behaviour and related systems in references.json. The token is the exact assembly metadata locator (06 MethodDef or 04 Field). The build key limits compatibility. Access records visibility. Method dispatch records the declaration flags, not the opcode at every call site. A plus separates nested types. Parameter types are ordered, with C# primitive aliases.

For example, filter by identifier NFNJMPDLJLG and compare SeasonDetector with SeasonModelSpawner. For a task such as door refill, search alias text first. From the repository root in PowerShell run

```powershell
$symbols = (Get-Content -Raw index/symbols.json | ConvertFrom-Json).symbols
$symbols | Where-Object { $_.alias -match 'door refill' } |
    Select-Object type, signature, token, referenceId
```

Keep both JSON files and this table in sync. Check paths, IDs and related links before publishing. See [coverage](../investigation/coverage.md) for planned areas.
