# Compatibility register

| Target | Evidence | Compatibility status |
| --- | --- | --- |
| BCK-80c15acf | [Exact game and loader fingerprints](ARCH-0001.md) · Unity header 6000.3.26f1 | Static baseline only. Public release and Steam build ID unknown. |
| Native symbols and assets | [Managed declarations](../index/symbols.json) · [selected resources](../investigation/resources.md) | Match the full assembly hash for each module. Match asset containers separately. Tokens and path IDs are local. |
| Loader and hooks | BepInEx Windows x64 package 5.4.23.6 and [patch review](patches.md) | Installed loader and patch order unknown. Compare installed modules with the standalone framework hashes. |
| Project implementations | [Package evidence and limits](../investigation/design-evidence.md) | Source inspection or binary observation as specified. No general interoperability claim. |
| Other builds | No second matched baseline | Unknown. Recheck affected claims before reuse. |

## After a game update

1. Keep the working mod and prior library revision. Record the game release, platform build if known, engine, loader, mod set and full hashes as in ARCH-0001.
2. Compare changed assemblies, assets and configuration separately. Retain old rows. Assign a distinct build key and document the digest even when symbols look unchanged.
3. Recheck changed declarations, overloads, caller conditions and serialized bindings only where affected. Mark unresolved mappings unknown. Keep descriptive IDs stable across obfuscation changes.
4. Run the [test record](../templates/testing.md) on the relevant modes, themes and mod combinations. Submit a [version update](../.github/ISSUE_TEMPLATE/version.md) and update coverage, indexes and changelog. Do not claim a compatible release from a successful launch alone.
