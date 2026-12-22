# Coverage register

Status applies to the named scope only. Planned means no technical finding yet. Partial means gaps remain. Complete requires linked evidence for the stated scope. Flag affected rows for recheck after a build change.

| Area | Status | Evidence or next question | Phase |
| --- | --- | --- | --- |
| Repository and research process | Complete | [Standards](../docs/standards.md), [inventory](resources.md), [index](../index/README.md) | 1 |
| ARCH build identity | Partial | [ARCH-0001](../compatibility/ARCH-0001.md), release ID unknown | 1–2 |
| ARCH startup | Complete | [ARCH-0002](../docs/ARCH-0002.md) selected bootstrap and persistence paths | 2 |
| ARCH state | Complete | [ARCH-0003](../docs/ARCH-0003.md) mode, pause, window and timer routing | 2 |
| ARCH themes | Complete | [ARCH-0004](../docs/ARCH-0004.md) selection and model replacement | 2 |
| ARCH ownership | Complete | [ARCH-0005](../docs/ARCH-0005.md) shared bases and lifecycle contracts | 2 |
| ARCH rooms | Complete | [ARCH-0006](../docs/ARCH-0006.md) restock, spawn and door paths | 2 |
| ARCH resources | Complete | [ARCH-0007](../docs/ARCH-0007.md) cache keys, consumers and helpers | 2 |
| ARCH patch selection | Complete | [ARCH-0008](../docs/ARCH-0008.md) candidate targets and three source examples | 2 |
| ARCH runtime validation | Planned | Scene ordering, hierarchy, interruption and compatibility checks remain unrun | Follow-up |
| OBJ selection and holding | Complete | [Aim](../docs/OBJ-0001.md), [pickup](../docs/OBJ-0002.md), [docking](../docs/OBJ-0003.md) | 3 |
| OBJ variants | Complete | [Stock](../docs/OBJ-0004.md), [grill and dish](../docs/OBJ-0005.md), [overrides](../docs/OBJ-0006.md) | 3 |
| PHYS static contracts | Complete | [Held bodies](../docs/PHYS-0001.md), [collisions](../docs/PHYS-0002.md), [impact mess](../docs/PHYS-0003.md), [bolt](../docs/PHYS-0004.md) | 3 |
| PHYS floor response | Partial | Material and cleaning evidence only. Slip behaviour and rolling outcomes unverified | Follow-up |
| ANIM | Complete | [Twelve selected static recipes](../docs/catalogue.md) including dock, stock, grill, overlays and cleanup | 4 |
| SFX | Complete | [Routes](../docs/SFX-0001.md), [selection](../docs/SFX-0002.md), [105 non-sentinel IDs](../index/audio.json), 104 matched pools and 103 IDs with mapped calls | 4 |
| Animation and audio validation | Partial | [Open checks](outstanding.md) include pickup growth, bell timing, drop binding and live interruption | 4 and follow-up |
| ING physical lifecycle | Complete | [Seven representative routes](../docs/ingredients.md), [44 asset mappings](../index/ingredients.json), [board](../docs/ING-0002.md), [heat](../docs/ING-0003.md), [assembly](../docs/ING-0004.md) and prior disposal paths | 5 |
| STOCK | Complete | [Seven sampled boxes](../docs/STOCK-0001.md), refill direction, customer and [fridge freshness](../docs/STOCK-0002.md) | 5 |
| ING scoring | Complete | [Required and avoided checks](../docs/ING-0005.md), [complaints and star deductions](../docs/ING-0006.md), [random requests](../docs/ING-0007.md) | 5 |
| Mod comparisons | Partial | [Four approved project sources](../docs/ING-0008.md). Runtime interactions unknown | 5, 12 |
| CUST visit and feedback | Complete | [Mode gates, service, reactions and bell](../docs/customers.md) on selected paths | 6 |
| CUST appearance and exceptions | Complete | [Breed and outfit records](../index/customers.json), [skin commands](../docs/CUST-0005.md), [special behaviour](../docs/CUST-0007.md) | 6 |
| LIVE | Partial | [Commands](../docs/LIVE-0002.md), [parser](../docs/LIVE-0001.md), [eligibility, priority and history](../docs/LIVE-0003.md). Live delivery and reconnect untested | 5–6 |
| UI | Partial | [Ingredient rows](../docs/UI-0001.md), [score and leaderboard](../docs/UI-0002.md). [Customer panels](../docs/UI-0009.md). Remote ranking unknown | 5–7 |
| UI panels and controls | Complete | Selected [panel and window paths](../docs/UI-0003.md), [shop](../docs/UI-0004.md), [input feedback](../docs/UI-0005.md) and [layout](../docs/UI-0008.md) | 7 |
| Configuration | Complete | Selected [native settings](../docs/UI-0006.md) and [Shared Mod Menu source](../docs/UI-0007.md). Save failure and restart tests pending | 7 |
| Visual presentation | Partial | [Sampled assets](../index/visuals.json) and [geometry, materials and lighting](../design/DESIGN-0002.md). Effective rendering and wider themes untested | 7 |
| Customer mod compatibility | Partial | [Six source comparisons](../docs/LIVE-0004.md) and [Order Queue binary](queue-binary.md). No combined tests | 6 |
| MECH | Planned | Systems outside the representative routes | TBD |
| DESIGN | Complete | [Six static references and four review guides](../design/Design-Principles.md). Intent inferred. [Eight approved project defaults](../design/Design-Decisions.md) | 3, 7, 9, 13 |
| ARCH lifetime | Complete | [Replacement boundaries](../docs/ARCH-0009.md) and [tween ownership](../docs/ARCH-0010.md) for inspected paths | 8 |
| FIX | Partial | [Eight records](issues.md). H1 correlated to module IDs. Suspected causes and mitigations await controlled trials | 8 |
| Development standards | Complete | [Proposed review and acceptance matrix](../docs/reliability.md), [compatibility review](../compatibility/patches.md) and [issue template](../templates/issue.md) | 8 |
| LESSON | Partial | [15 lessons](../design/Lessons-Learned.md) cover 11 project mods and a native onion comparison. [Missing history and runtime checks](design-evidence.md) | 9, 12 |
| PROFILE | Complete | [22 profiles](../profiles/README.md), [common checks](../profiles/common.md) and [inheritance](../index/profiles.json) cover all requested roles. Runtime acceptance pending | 3, 5–10 |
| Vocabulary and workflow | Complete | [Glossary](../index/glossary.md), [quick choices](../index/quick.md), [instructions](../AGENTS.md) and [seven worked requests](../examples/requests.md) | 10 |
| HELPER | Partial | [Eight source templates](../helpers/README.md) documented. Build and lifecycle tests pending | 4, 8, 10 |
| Documentation validation | Complete | [Report](validation.md), [six retrieval routes](retrieval.md) and [repeatable checks](../tools/validate.py). Static scope only | 11 |
| Integration and contributions | Complete | [Project guidance](../project-integration/README.md), [quick start](../docs/quick-start.md), [compatibility register](../compatibility/README.md) and [templates](../CONTRIBUTING.md). Host setup remains user-specific | 11 |
| Source integrity | Complete | [Current tree and dependency review](source-integrity.md), [eligibility rules](../docs/source-eligibility.md), [validation and limits](validation.md). Historical causal influence cannot be exhaustively established | 12 |
| Native model measurement | Complete for sample | [443 mesh rows](../modelling/measurements.tsv), [bindings](../index/model-bindings.json), six [modelling studies](../modelling/README.md), two inherited review profiles | 13 |
| Render comparison | Partial | Twelve customer studies and 23 distinct food, wearable and prop meshes across comparison sheets. [Method](../modelling/workflow.md). In-game shading, motion, camera and actual candidate fit pending | 13 |

Split rows as findings accumulate. Link each result by ID and keep unresolved checks in [outstanding work](outstanding.md).
