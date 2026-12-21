# Resource inventory

Checked 2026-12-21 by listing archives and reading selected metadata. Inputs remain outside GitHub. Availability in another workspace must be checked again.

## Phase 1 inventory at intake

Later sections supersede these initial access limits. For cross-phase results use the [coverage register](coverage.md).

| Input | Available evidence | Boundary |
| --- | --- | --- |
| Game data | 172 DLLs under Managed, including [the fingerprinted assemblies](../compatibility/ARCH-0001.md) | Methods inspected from Phase 2 onward. No playable executable established by this data archive |
| Unity data | level0, level1, globalgamemanagers, four .assets files including resources and sharedassets0/1, resource sidecars | No loose .prefab files found. Selected [embedded records](../index/visuals.json) later mapped. Full hierarchy unresolved |
| BepInEx Windows x64 | Standalone package labelled 5.4.23.6, 0Harmony.dll, 0Harmony20.dll, BepInEx.Harmony.dll, HarmonyXInterop.dll and Mono.Cecil.dll | Loader variants differ. Exact active Harmony version unknown |
| Example mods | FriedEgg contains BurgiesChickenMod.dll, Pickles contains BurgiesPickleMod.dll, Icecream contains BurgiesIceCreamMod.dll, BurgiesFryerModSrc contains BurgiesFryerMod.dll | No .cs entries in these four ZIPs. Some include assets or configs |
| Ordering instructions | Text file points to [the command page](https://heynaugames.com/burgie-commands) | No local rule text. Page contents and build applicability unchecked |
| Screenshots | Five WebP files labelled livestream settings, livestream panel with and without an order, disabled panel and leaderboard panel | Labels inventoried. No gameplay conclusions from filenames |
| Prior work | Selected conversation summaries, reported observations and saved package metadata | Incomplete history. Use as search leads only. No transcripts or private logs in this repository |

## Additional implementation candidates

Archive entry counts only. All listed versions are package labels. Each archive contains a DLL. Source completeness and correspondence to binaries remain unchecked.

| Package | C# files |
| --- | ---: |
| Bananas4Burgies 0.5.1 | 6 |
| Bell Tweaks 0.1.3 | 2 |
| Bigger Burgies 0.4.5 | 2 |
| Bun Top QOL 0.1.1 | 2 |
| Burgies Mod Menu 0.4.6 | 2 |
| Burgies Order Queue 0.4.2 | 0 |
| Customer Catalogue 0.2.3 | 3 |
| Customer Skin Tweaks 0.1.1 | 1 |
| Fridge Expansion 0.5.7 | 9 |
| More Stock 0.3.5 | 1 |
| Wiffle Bat 0.1.3 | 4 |

## Tools and access

GitHub connector reads repository metadata, branches, commits and files. It supports branch creation, trees, commits, ref updates and draft PRs. Check permissions each session. The connector does not expose a dedicated recursive tree listing here. Use commit history and file reads to verify changes.

Python 3 with zipfile and hashlib, unzip and Git are available. No dotnet, mono, monodis or ilspycmd found on PATH. UnityPy, dnfile, dncil and pefile were unavailable in the checked Python environment. Bundled libraries do not establish a working decompiler. No dependency was installed. No playable runtime was verified.

## Phase 2 update

The inventory above records Phase 1 availability. Phase 2 matched all four [Managed hashes](../compatibility/ARCH-0001.md). A session-local Python standard-library reader inspected CLI metadata and method bodies without executing assemblies. No external dependency was installed. The [patch reference](../docs/ARCH-0008.md) also checks selected source declarations from three packages.

To reproduce, open the matching Assembly-CSharp.dll in a managed IL reader. Resolve the [index](../index/symbols.json) token in that module, check declaring type, signature and flags, then inspect calls, field operands, conditional branches and delegate targets. Follow generated MoveNext and closure bodies when the caller schedules work. For enum values use Constant rows. Do not assume two methods with the same obfuscated name share semantics. No distinct obfuscated type or field names were established in the selected paths. Compiler-generated names are retained where relevant.

## Phase 3 update

Matched the ZIP and Assembly-CSharp.dll to [ARCH-0001](../compatibility/ARCH-0001.md). A session-local Python reader inspected Unity serialized object records without executing the game. Use the exact archive for path IDs. Resolve GameObject component pointers in the named file and check MonoBehaviour script references against globalgamemanagers.assets. The selected records include level1, resources.assets, sharedassets1.assets and globalgamemanagers. See [layer and shape evidence](../docs/PHYS-0002.md). Local shape dimensions and constructor defaults do not predict final world dimensions or runtime behaviour.

## Phase 4 update

Rechecked ZIP, Assembly-CSharp.dll and DOTween.dll against [ARCH-0001](../compatibility/ARCH-0001.md). Inspected managed call operands, callbacks, field defaults, enum metadata, selected serialized objects and the ResourceManager audio registry. The [audio index](../index/audio.json) records strings and locators only. Check the method token and IL offset against the indicated AudioPlayer route. Shared branch instructions can occur under multiple IDs. The scan covers selected literal and manually resolved branches, without claiming all dynamic callers or serialized events. No playback or game execution.

## Phase 5 update

The ZIP and Assembly-CSharp.dll match [ARCH-0001](../compatibility/ARCH-0001.md). Reused the managed and serialized readers. Reconcile [asset keys](../index/ingredients.json) with ResourceManager 13, file 4. For stock descend level1 Transform children including inactive objects. For aliases and review keys see level1 LanguageManager 10097 and sharedassets1.assets TextAssets 755 and 753. The external command page was not used as build evidence.

[Source comparison](../docs/ING-0008.md) package fingerprints use SHA-256 over the ZIP bytes. Versions are package labels. No claim of source-to-binary equivalence.

| Package | SHA-256 |
| --- | --- |
| FridgeExpansion 0.5.7 | a6db55394bc92d92cc65e8319a0e7135e56fbdfe8f656491a3c4da730acad644 |
| Bananas4Burgies 0.5.1 | b9af5900db7f72d7054965d70483b9c6846e59aea2bdd8fbfc7315db6f24395f |
| MoreStock 0.3.5 | f8b6c9dba95c5772838fe521da6e306e2c8c9cb36338dd3f429fd43a977572c2 |
| BiggerBurgies 0.4.5 | b4ca1ad4cb2828385dc2b72dd9aa9a12d831212153b52f9cc1627553f16fa673 |

The [four additional examples](ingredient-examples.md) have separate DLL fingerprints and selected managed IL observations. No assemblies, mod source, proprietary assets or private discussions are included.

## Phase 6 package evidence

Reused the Phase 5 BiggerBurgies, FridgeExpansion and Bananas4Burgies packages above. Additional ZIP SHA-256 values for [customer comparisons](../docs/LIVE-0004.md) follow.

| Package | Evidence | SHA-256 |
| --- | --- | --- |
| CustomerSkinTweaks 0.1.1 | Source | 513b34a361962a5c3fd60c5894d6b2b5b8cdcc4bac98563398d6797760da0912 |
| CustomerCatalogue 0.2.3 | Source | 6044bfa23915a0aec15a944f84a2aee17dc3fa3879ce47d42ed29061e22eaa6d |
| BellTweaks 0.1.3 | Source | 6887537de837edfd1172594adfbdffbefd9dd3a477d34516cc517444e3032c28 |
| BurgiesOrderQueue 0.4.2 | [Managed IL](queue-binary.md) | b94c937810b12a77cf4d464f9c7de1a0f8e7817de81bf0078a15fbcb255f4b97 |

BurgiesOrderQueue.dll SHA-256 dd42c8bd6cc3bbab2afbb40b73fc3e840a482e35205f15cafa3c3c1105163816. No source-to-binary equivalence check.

## Phase 7 evidence

- BurgiesModMenu 0.4.6 ZIP SHA-256 f1fb25380efded5eca39ca8c8c0829811094a8c4de04ac52fae4a63ba7001f1b. Inspected Source/Menu.cs and compared Source/Integration.md (heading 0.4.0). No plugin execution or source-to-binary equivalence test.
- Rechecked Assembly-CSharp.dll against [the snapshot](../compatibility/ARCH-0001.md). Read level1 and resources.assets records, resolving level1 external file 2 to resources.assets. [Visual metadata](../index/visuals.json) includes local transform, material, bounds and UI samples. Only numeric summaries and identifiers are published.
- Livestream Settings.webp and Panel-in-livestream-mode-with-order.webp support [layout](../docs/UI-0008.md) and [display](../docs/UI-0009.md) observations. Their game version is unknown. No screenshot or account content included.

## Phase 8 evidence

[H1](issues.md) is a private diagnostic log. Compared diagnostic frames against module GUIDs and rechecked the game and DOTween hashes in [ARCH-0001](../compatibility/ARCH-0001.md). The following earlier ZIPs contain source corresponding by version to the log. No binary equivalence is claimed.

| Package | ZIP SHA-256 |
| --- | --- |
| MoreStock 0.3.4 | 67e033a9b21d9509271108acca7a75564bb9fa68c69f828b63ec53b32c49e594 |
| FridgeExpansion 0.5.6 | 605394c4c2eb8cb876b331a4ec4153c45caa1f584883f93e1c75e4f4ebcff6e9 |

Reused Phase 5 source snapshots for MoreStock 0.3.5, FridgeExpansion 0.5.7, BiggerBurgies 0.4.5 and Bananas4Burgies 0.5.1. Checked selected declarations in UnityEngine.CoreModule, BepInEx, 0Harmony and DOTween, including scene events, coroutine overloads, logger methods, patch registration and sequence methods. Static metadata checks do not substitute for a compiler or a Unity run. No new dependency, raw diagnostic output or third-party source is included.

## Phase 9 comparisons

See [design evidence](design-evidence.md) for 21 package fingerprints, visual observations, partial development history and missing tests. The [lesson register](../design/Lessons-Learned.md) links individual findings. No source packages or images are redistributed.
