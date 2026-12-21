# Investigation state

Read this first at each phase boundary. Use the active investigation branch while review is pending.

| Field | Value |
| --- | --- |
| Library | 0.2.0 draft, index schema 1 |
| Current phase | 2 complete for selected static architecture paths, pending review |
| Completed phases | 1 foundation and inventory · 2 native architecture |
| Last successful checkpoint | 2026-12-21 · P2-01 · commit subject “P2-01 Record architecture coverage and remaining evidence gaps” |
| Prior checkpoint | P1-01 at e8a3a2ab496ea21e5985156cb18cc8bb446b6481 |
| Branch | investigation/phase-1-foundation · draft PR #1 |
| Game release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [assembly hashes and loader variants](../compatibility/ARCH-0001.md) · four Managed hashes matched |
| Evidence | Static CLI metadata and IL, plus selected mod-source declarations. No gameplay, patch execution or runtime verification |

## Completed scope

[ARCH-0002 through ARCH-0008](../index/README.md) cover startup, persistence, state, service callbacks, theme replacement, shared interaction bases, both reset routes, resource caches and patch selection. [Native symbol index](../index/symbols.json) revision 606282a721eb8d1467d03d6f7de5fb7881b2e005 contains 138 methods and 72 fields on 39 declaring types. All 210 tokens, owners and signatures were checked against the matching module. Coverage is selective.

## Resume

1. Locate P2-01 and check for newer state or concurrent work. Read [coverage](coverage.md), [open questions](outstanding.md) and [tools and resources](resources.md). Scene wiring, runtime order, full release identity and cross-build support remain open.
2. Compare relevant hashes before reusing evidence. Filter by type and signature as well as alias. Reuse [item ownership](../docs/ARCH-0005.md) and [reset paths](../docs/ARCH-0006.md) instead of repeating their discovery.
3. Phase 3 has not started. When authorised, trace one concrete pickup, release and interruption against the shared contracts. Later areas include physics and feedback, food and mechanics, customers and UI, design lessons and reusable patterns. See the [roadmap](roadmap.md).
4. Finish each phase by updating the indexes, coverage, questions, changelog and this state. Use a unique checkpoint commit subject.
