# Investigation state

Read this first at each phase boundary. Use the active investigation branch while review is pending.

| Field | Value |
| --- | --- |
| Library | 0.1.0 draft, index schema 1 |
| Current phase | 1 complete on investigation branch, pending review |
| Completed phases | 1 only — repository setup, resource inventory, standards, indexes and roadmap |
| Last successful checkpoint | 2026-12-21 · P1-01 · commit subject “P1-01 Record Phase 1 coverage and handoff” |
| Branch | investigation/phase-1-foundation |
| Starting revision | 3274a4e515e2965979c2b495fd006b8806e215ff on main |
| Game release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [full assembly hashes and loader variants](../compatibility/ARCH-0001.md) |
| Evidence | Inventory and header metadata only. No native method analysis, prefab mapping, mod source review or runtime tests |

## Resume

1. Locate checkpoint P1-01 in Git history and check for newer state or concurrent work. Review [coverage](coverage.md), [open questions](outstanding.md) and [available resources](resources.md).
2. For an authorised Phase 2, first compare the supplied Managed hashes and confirm available inspection tools. Record mismatches before investigating architecture. Use the [index](../index/README.md) to avoid duplicating findings.
3. Remaining areas are architecture, interaction, food and mechanics, customer and order systems, design lessons, fixes and reusable patterns. Follow the [roadmap](roadmap.md).
4. Finish each phase by recording the build, evidence, completed scope, limitations, open work and next action here. Use a unique checkpoint subject so the commit can be located without embedding its own SHA.
