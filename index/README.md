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
| DESIGN-0001 | [Interaction observations for Phase 9](../design/DESIGN-0001.md) | forgiving input, selection priority, snapping, physical realism | native, inferred, proposed |
| OBJ-0001 | [Aim, hover and input priority](../docs/OBJ-0001.md) | raycast, left click, right click, outline, reticle, aim assist | native, proposed |
| OBJ-0002 | [Pickup, hold pose and release](../docs/OBJ-0002.md) | click to grab, hand offset, rotation, held scale, release frame | native, proposed |
| OBJ-0003 | [Area priority, counter docking and tablet use](../docs/OBJ-0003.md) | placement, snap, undock, return area, tablet, shop | native, proposed |
| OBJ-0004 | [Stock pickup, return and bulk transfer](../docs/OBJ-0004.md) | stock container, cardbox, refill, fridge, ingredient return | native, proposed |
| OBJ-0005 | [Grill conversion and dish stacking](../docs/OBJ-0005.md) | stack height, ingredient pickup, grill, dish collider, topping | native, proposed |
| OBJ-0006 | [Held actions and pickup exceptions](../docs/OBJ-0006.md) | sauce bottle, bell, cutting board, headphones, secondary behaviour | native, proposed |
| PHYS-0001 | [Held physics, collision grace and throwing](../docs/PHYS-0001.md) | spring joint, mass, linear damping, throw impulse, snap before throw | native, proposed |
| PHYS-0002 | [Layer filtering, collider shapes and surface materials](../docs/PHYS-0002.md) | collision matrix, mesh collider, trigger, friction, bounce, rolling | native, proposed |
| PHYS-0003 | [Impact mess, cleaning and disposal](../docs/PHYS-0003.md) | splatter, slipping, paper sheet, floor hazard, trash, tomato | native, proposed |
| PHYS-0004 | [Projectile bounce and sticking](../docs/PHYS-0004.md) | crossbow bolt, collision exception, rolling, projectile | native, proposed |
| PROFILE-0001 | [Holdable object](../profiles/PROFILE-0001.md) | pickup, hand pose | proposed |
| PROFILE-0002 | [Interactive object](../profiles/PROFILE-0002.md) | hover, right click | proposed |
| PROFILE-0003 | [Dockable object](../profiles/PROFILE-0003.md) | dock, snap, undock | proposed |
| PROFILE-0004 | [Throwable object](../profiles/PROFILE-0004.md) | impulse, bounce | proposed |
| PROFILE-0005 | [Stackable object](../profiles/PROFILE-0005.md) | content, height | proposed |
| PROFILE-0006 | [Ingredient container](../profiles/PROFILE-0006.md) | stock, refill, sauce | proposed |
| PROFILE-0007 | [Floor hazard](../profiles/PROFILE-0007.md) | spill, slip, cleanup | proposed |

## Lookup contract

For Phase 3, see the [Phase 4 feedback handoff](../investigation/feedback.md) for animation and sound call sites. PROFILE entries are preliminary. Search by type and identifier across phases. A reused member keeps its first reference ID.

Search [references.json](references.json) by exact ID, then case-insensitive name or alias. Paths resolve from this directory. Filter builds before following related IDs. Evidence lists the [labels](../docs/standards.md) present on the page. Read individual claims for scope.

Schema version 1 uses unique string IDs, name and path strings, and string arrays for aliases, builds, evidence and related IDs. Empty builds mean no build assigned. Never interpret an empty list as universal compatibility.

[symbols.json](symbols.json) contains 427 native members across 75 declaring types for BCK-80c15acf. Each row has string fields build, assembly, namespace, type, kind, identifier, signature, alias and referenceId. Use an empty namespace only for verified global scope. Match exact case and signature including obfuscated names. One row per build, overload and linked reference. An empty search result means undocumented.

The alias summarises responsibility. Use referenceId to resolve behaviour and related systems in references.json. The token is the exact assembly metadata locator (06 MethodDef or 04 Field). The build key limits compatibility. Access records visibility. Method dispatch records the declaration flags, not the opcode at every call site. A plus separates nested types. Parameter types are ordered, with C# primitive aliases.

For example, filter by identifier NFNJMPDLJLG and compare SeasonDetector with SeasonModelSpawner. For a task such as door refill, search alias text first. From the repository root in PowerShell run

```powershell
$symbols = (Get-Content -Raw index/symbols.json | ConvertFrom-Json).symbols
$symbols | Where-Object { $_.alias -match 'door refill' } |
    Select-Object type, signature, token, referenceId
```

Keep both JSON files and this table in sync. Check paths, IDs and related links before publishing. See [coverage](../investigation/coverage.md) for planned areas.
