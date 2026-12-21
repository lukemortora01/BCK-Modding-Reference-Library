# Investigation state

Read this first at each phase boundary. Use the active investigation branch while review is pending.

| Field | Value |
| --- | --- |
| Library | 0.4.0 draft, index schema 1 |
| Current phase | 4 complete for representative static paths, pending review |
| Completed phases | 1 foundation and inventory · 2 architecture · 3 object interactions and physics · 4 native animations and sounds |
| Last successful checkpoint | 2026-12-21 · P4-01 · commit subject “P4-01 Publish native animation and audio reference checkpoint” |
| Prior checkpoints | P3-02 at 28baa3b419a72aa58a0a9872997af65f0fa49a08 · P3-01 at 240a6668a4ab4cf5741754de1535bcba1eb5dc71 · P2-01 at 0b7161e739a1f7560c204a5e693f4f738ae999d0 · P1-01 at e8a3a2ab496ea21e5985156cb18cc8bb446b6481 |
| Branch | investigation/phase-1-foundation · draft PR #2 for Phases 3–4 · PR #1 merged through Phase 2 |
| Release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [full hashes](../compatibility/ARCH-0001.md) · game ZIP, Assembly-CSharp.dll and DOTween.dll matched |
| Evidence | Static CLI metadata, IL, selected asset records and earlier mod-source checks. No gameplay verification |

## Completed scope

[Master index](../index/README.md) covers ARCH-0001–0008, OBJ-0001–0006, PHYS-0001–0004, DESIGN-0001 and preliminary PROFILE-0001–0007. Phase 4 adds ANIM-0001–0012, SFX-0001–0009 and HELPER-0001–0002. [Symbol index](../index/symbols.json) at f6f168f320d77492622c8d1384e3de89a5142e61 contains 758 members on 135 types. Earlier symbols retain their original reference IDs. See the [finder](../docs/catalogue.md) and [audio index](../index/audio.json).

## Resume

1. Locate P4-01 in history and check for newer work. Read [coverage](coverage.md), [questions](outstanding.md) and [resources](resources.md). Check relevant hashes before reusing tokens or asset IDs.
2. Await the next authorised scope. For feedback validation use the [test queue](feedback.md). Generic pickup growth, bell timing, impact bindings, effective audio mix and helper execution remain open.
3. Effective friction, rolling, native slip behaviour, callback timing, exact release identity and cross-build support remain open. Reserve [design hypotheses](../design/DESIGN-0001.md) for Phase 9. See the [roadmap](roadmap.md) for remaining areas.
4. Finish each phase by updating indexes, coverage, questions, changelog and this state. Use a unique checkpoint commit subject.
