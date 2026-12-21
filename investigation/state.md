# Investigation state

Read this first at each phase boundary. Use the active investigation branch while review is pending.

| Field | Value |
| --- | --- |
| Library | 0.7.0 draft, index schema 1 |
| Current phase | 7 complete for representative static paths, pending review |
| Completed phases | 1 foundation and inventory · 2 architecture · 3 object interactions and physics · 4 native animations and sounds · 5 ingredients, stock and preparation · 6 customers, orders and livestream · 7 UI, configuration and visual standards |
| Last successful checkpoint | 2026-12-21 · P7-01 · commit subject “P7-01 Record UI, configuration and visual standards checkpoint” |
| Prior checkpoints | P6-01 at 46c2132f7cc22f7d68374b343e93f67efe79923b · P5-01 at 15394860f6dc4240406c1d94ca1568514dc72932 · P4-01 at f959c04596f2cf9a6d52400224fb66497023a934 · P3-02 at 28baa3b419a72aa58a0a9872997af65f0fa49a08 · P3-01 at 240a6668a4ab4cf5741754de1535bcba1eb5dc71 · P2-01 at 0b7161e739a1f7560c204a5e693f4f738ae999d0 · P1-01 at e8a3a2ab496ea21e5985156cb18cc8bb446b6481 |
| Branch | investigation/phase-1-foundation · draft PR #2 for Phases 3–7 · PR #1 merged through Phase 2 |
| Release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [full hashes](../compatibility/ARCH-0001.md) · game ZIP, Assembly-CSharp.dll and DOTween.dll matched |
| Evidence | Static CLI metadata, IL, selected asset records and mod-source checks plus selected example binary metadata and IL. No gameplay verification |

## Completed scope

[Master index](../index/README.md) covers ARCH-0001–0008, OBJ-0001–0006, PHYS-0001–0004, DESIGN-0001 and preliminary PROFILE-0001–0007. Phase 4 adds ANIM-0001–0012, SFX-0001–0009 and HELPER-0001–0002. [Symbol index](../index/symbols.json) at 6d8d49ca2541a9ad7b09e6d5b4fd73766717b0d4 contains 1,678 members on 203 types. Earlier symbols retain their original reference IDs. See the [finder](../docs/catalogue.md) and [audio index](../index/audio.json).

Phase 5 adds ING-0001–0008, STOCK-0001–0002, LIVE-0001, UI-0001 and preliminary PROFILE-0008–0010. Start with [ingredient routes](../docs/ingredients.md), [asset mappings](../index/ingredients.json) and [mod comparison](../docs/ING-0008.md). Scope is the selected paths on one snapshot. Unmeasured heat timing, cross-customer freshness, custom order coverage and runtime compatibility remain open.

Phase 6 adds CUST-0001–0007, LIVE-0002–0004, UI-0002 and preliminary PROFILE-0011–0012. The [customer guide](../docs/customers.md) connects modes, visits, skins, complaints, viewer orders and score displays. The [asset index](../index/customers.json) covers 42 breeds and nine outfits. [Mod comparisons](../docs/LIVE-0004.md) use six source packages and one binary. No live platform, gameplay or combined mod tests. See the [remaining checks](outstanding.md).

Phase 7 adds UI-0003–0009, DESIGN-0002 and preliminary PROFILE-0013–0018. Start with the [UI guide](../docs/ui.md), [visual metadata](../index/visuals.json) and [BurgiesModMenu 0.4.6 source findings](../docs/UI-0007.md). The master index has 91 entries. Supplied screenshots establish visible examples only. No live UI, configuration file write, render or cross-mod test. Keep visual intent open for Phase 9.

## Resume

1. Locate P7-01 in history and check for newer work. Read [coverage](coverage.md), [questions](outstanding.md) and [resources](resources.md). Check relevant hashes before reusing tokens or asset IDs.
2. Await the next authorised scope. For feedback validation use the [test queue](feedback.md). Generic pickup growth, bell timing, impact bindings, effective audio mix and helper execution remain open.
3. Effective friction, rolling, native slip behaviour, callback timing, exact release identity and cross-build support remain open. Reserve [design hypotheses](../design/DESIGN-0001.md) for Phase 9. See the [roadmap](roadmap.md) for remaining areas.
4. Finish each phase by updating indexes, coverage, questions, changelog and this state. Use a unique checkpoint commit subject.
