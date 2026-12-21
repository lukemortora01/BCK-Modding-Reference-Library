# Resource inventory

Checked 2026-12-21 by listing archives and reading selected metadata. Inputs remain outside GitHub. Availability in another workspace must be checked again.

## Supplied project inputs

| Input | Available evidence | Boundary |
| --- | --- | --- |
| Game data | 172 DLLs under Managed, including [the fingerprinted assemblies](../compatibility/ARCH-0001.md) | No method inspection or game executable in this data archive |
| Unity data | level0, level1, globalgamemanagers, four .assets files including resources and sharedassets0/1, resource sidecars | No loose .prefab files found. Embedded objects and paths unresolved |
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
