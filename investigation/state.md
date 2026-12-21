# Investigation state

Read this first at each phase boundary. Use the active investigation branch while review is pending.

| Field | Value |
| --- | --- |
| Library | 0.3.0 draft, index schema 1 |
| Current phase | 3 complete for representative static paths, pending review |
| Completed phases | 1 foundation and inventory · 2 architecture · 3 object interactions and physics |
| Last successful checkpoint | 2026-12-21 · P3-02 · commit subject “P3-02 Link the Phase 3 draft after the Phase 2 merge” |
| Prior checkpoints | P3-01 at 240a6668a4ab4cf5741754de1535bcba1eb5dc71 · P2-01 at 0b7161e739a1f7560c204a5e693f4f738ae999d0 · P1-01 at e8a3a2ab496ea21e5985156cb18cc8bb446b6481 |
| Branch | investigation/phase-1-foundation · draft PR #2 for Phase 3 · PR #1 merged through Phase 2 |
| Release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [full hashes](../compatibility/ARCH-0001.md) · game ZIP and Assembly-CSharp.dll matched |
| Evidence | Static CLI metadata, IL, selected asset records and earlier mod-source checks. No gameplay verification |

## Completed scope

[Master index](../index/README.md) covers ARCH-0001–0008, OBJ-0001–0006, PHYS-0001–0004, DESIGN-0001 and preliminary PROFILE-0001–0007. [Symbol index](../index/symbols.json) at 1a18ce7ddc55caf349505fd565b658b91f1c49f2 contains 305 methods and 122 fields on 75 declaring types. Earlier symbols retain their original reference IDs.

## Resume

1. Locate P3-02 in history and check for newer work. Read [coverage](coverage.md), [questions](outstanding.md) and [resources](resources.md). Check relevant hashes before reusing tokens or asset IDs.
2. Phase 4 has not started. When authorised, begin with the [animation and sound call sites](feedback.md). Trace a counter landing from acceptance through completion and interruption. Reuse existing placement and lifecycle findings.
3. Effective friction, rolling, native slip behaviour, callback timing, exact release identity and cross-build support remain open. Reserve [design hypotheses](../design/DESIGN-0001.md) for Phase 9. See the [roadmap](roadmap.md) for remaining areas.
4. Finish each phase by updating indexes, coverage, questions, changelog and this state. Use a unique checkpoint commit subject.
