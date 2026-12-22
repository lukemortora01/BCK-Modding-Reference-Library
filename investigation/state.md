# Investigation state

Read this first at each phase boundary. Use main for current work or pin a release when reproducing a finding.

| Field | Value |
| --- | --- |
| Library | 1.1.0, index schema 1 |
| Current phase | 13 static modelling complete, runtime open. v1.1.0 documentation release |
| Completed phases | 1 foundation and inventory · 2 architecture · 3 object interactions and physics · 4 native animations and sounds · 5 ingredients, stock and preparation · 6 customers, orders and livestream · 7 UI, configuration and visual standards · 8 reliability and compatibility · 9 design and lessons · 10 profiles, vocabulary and agent workflow · 11 validation and integration · 12 source integrity and remediation · 13 static native modelling |
| Last successful checkpoint | 2026-12-22 · P13-04 · v1.1.0 · approved model reviews and release checks |
| Prior checkpoints | P13-03 at 712843140d6b1e8295c58fc8e60c91cf34f19425 · P13-02 at 0495f3e3967bba36743febc94946fd1d2d0f192a · v1.0.0 at b51c39dc117367e3c37c7ccad8d17b20463545a3 · P12-01 at 195fd84751d7a7901e6ce5b20da85912dc2071df · P11-01 at b2050f849a2f45fbb2d13daf0a80b26e443448cd · P10-01 at dd564c22fca44e5701fb16445e72852dcfcce6e5 · P9-01 at 22ac66b674dbdea36d0eda4bb6c82964a50e12ff · P8-01 at ca23a42b4b7c656557b516d1710f155557991977 · P7-01 at 2b7479a3b6cfc0f6d798512fb9ef102cedddbba3 · P6-01 at 46c2132f7cc22f7d68374b343e93f67efe79923b · P5-01 at 15394860f6dc4240406c1d94ca1568514dc72932 · P4-01 at f959c04596f2cf9a6d52400224fb66497023a934 · P3-02 at 28baa3b419a72aa58a0a9872997af65f0fa49a08 · P3-01 at 240a6668a4ab4cf5741754de1535bcba1eb5dc71 · P2-01 at 0b7161e739a1f7560c204a5e693f4f738ae999d0 · P1-01 at e8a3a2ab496ea21e5985156cb18cc8bb446b6481 |
| Branch | main · PR #4 for Phase 13 · PR #2 for Phases 3–12 · PR #1 merged through Phase 2 |
| Release and Steam build | Unknown. Unity header 6000.3.26f1 |
| Snapshot | BCK-80c15acf · [full hashes](../compatibility/ARCH-0001.md) · game ZIP, Assembly-CSharp.dll and DOTween.dll matched |
| Evidence | Static CLI metadata, IL, selected asset records and mod-source checks plus separately scoped project-owned Order Queue binary observations. No gameplay verification |

## Completed scope

[Master index](../index/README.md) covers ARCH-0001–0008, OBJ-0001–0006, PHYS-0001–0004, DESIGN-0001 and preliminary PROFILE-0001–0007. Phase 4 adds ANIM-0001–0012, SFX-0001–0009 and HELPER-0001–0002. [Symbol index](../index/symbols.json) at c1d47444c7306438c59707da30e749e6df2d2092 contains 1,706 members on 210 types. Earlier symbols retain their original reference IDs. See the [finder](../docs/catalogue.md) and [audio index](../index/audio.json).

Phase 5 adds ING-0001–0008, STOCK-0001–0002, LIVE-0001, UI-0001 and preliminary PROFILE-0008–0010. Start with [ingredient routes](../docs/ingredients.md), [asset mappings](../index/ingredients.json) and [mod comparison](../docs/ING-0008.md). Scope is the selected paths on one snapshot. Unmeasured heat timing, cross-customer freshness, custom order coverage and runtime compatibility remain open.

Phase 6 adds CUST-0001–0007, LIVE-0002–0004, UI-0002 and preliminary PROFILE-0011–0012. The [customer guide](../docs/customers.md) connects modes, visits, skins, complaints, viewer orders and score displays. The [asset index](../index/customers.json) covers 42 breeds and nine outfits. [Mod comparisons](../docs/LIVE-0004.md) use six source packages and one binary. No live platform, gameplay or combined mod tests. See the [remaining checks](outstanding.md).

Phase 7 adds UI-0003–0009, DESIGN-0002 and preliminary PROFILE-0013–0018. Start with the [UI guide](../docs/ui.md), [visual metadata](../index/visuals.json) and [BurgiesModMenu 0.4.6 source findings](../docs/UI-0007.md). The Phase 7 index had 91 entries. Supplied screenshots establish visible examples only. No live UI, configuration file write, render or cross-mod test. Visual intent remains inferred.

Phase 8 adds ARCH-0009–0010, FIX-0001–0008 and HELPER-0003–0005. The Phase 8 index had 104 entries. Start with the [reliability matrix](../docs/reliability.md), [issue register](issues.md) and [patch review](../compatibility/patches.md). H1 is a historical log with matching game and tween module IDs. Only the star index failure has a confirmed native index-capture defect. Keep unknown creators and later source mitigations separate. The examples are uncompiled. No live tests or repairs were performed.

Phase 9 adds [DESIGN-0003–0006](../design/Design-Principles.md) and [LESSON-0001–0015](../design/Lessons-Learned.md) for 123 references. All 18 preliminary profiles include design acceptance. Native symbols remain unchanged. [Source, image and history coverage](design-evidence.md) is partial. Reported outcomes are separate from controlled trials.

Phase 10 consolidates [22 profiles](../profiles/README.md), including new PROFILE-0019–0022, with [inheritance](../index/profiles.json), [shared vocabulary](../index/glossary.md), [agent workflow](../AGENTS.md), [seven requests](../examples/requests.md) and [eight C# templates](../helpers/README.md) including HELPER-0006–0008. The index now has 130 references and 1,706 unchanged native members. No native reinvestigation, mod changes, compilation or gameplay checks. The six Phase 9 proposals were approved for v1.0.0.

Phase 11 adds [validation](validation.md), [six retrieval exercises](retrieval.md), [compatibility](../compatibility/README.md), [contribution templates](../CONTRIBUTING.md) and [project integration](../docs/quick-start.md). No new reference IDs or native investigations. 130 references, 22 profiles and 1,706 member records. Project settings, licensing, merge and site publication have not been changed.

Phase 12 [audited the complete baseline](source-integrity.md), removed a dedicated ineligible investigation and replaced LESSON-0015 with independent native and project evidence. [ING-0008](../docs/ING-0008.md) retains all four project-owned comparisons. At release the [counts](../index/counts.json) were 130 references, 22 profiles and 1,706 native members. Earlier snapshots do not override the [eligibility policy](../docs/source-eligibility.md). No gameplay or new native investigation.

Phase 13 adds [native modelling](../modelling/README.md), MODEL-0001–0006 and PROFILE-0023–0024. 443 static mesh records, 138 references, 24 profiles and 1,706 managed members. Private renders used original geometry and approximate lighting. No game execution or mod edits. Next bounded check upon approval is a controlled comparison of the service camera and expression swaps with the static study.

## Release scope

The owner approved [eight project defaults](../design/Design-Decisions.md) and [split licensing](../LICENSE.md) on 22 December 2026. Version 1.1.0 adds matched private renders and protection of approved geometry. The release covers the documentation and tools. C# compilation, runtime checks and compatibility beyond the recorded snapshot remain open.

## Resume

1. Locate v1.1.0 in history and check for newer work. Screen provenance against the [register](source-exclusions.md) before selecting inputs. Read [coverage](coverage.md), [questions](outstanding.md) and [resources](resources.md). Check relevant hashes before reusing tokens or asset IDs.
2. Check the authorised scope and apply the approved project defaults where relevant. For feedback validation use the [test queue](feedback.md). Generic pickup growth, bell timing, impact bindings, effective audio mix and helper execution remain open.
3. Effective friction, rolling, native slip behaviour, callback timing, exact release identity and cross-build support remain open. Record future design checks against [specific gaps](design-evidence.md). See the [roadmap](roadmap.md) for remaining areas.
4. Finish each phase by updating indexes, coverage, questions, changelog and this state. Use a unique checkpoint commit subject.
