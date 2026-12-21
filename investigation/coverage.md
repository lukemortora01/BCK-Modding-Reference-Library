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
| ING, STOCK and MECH | Planned | Preparation, replenishment and evaluation beyond the selected object paths | TBD |
| UI, CUST and LIVE | Planned | Displays, customers and chat-driven orders | TBD |
| DESIGN | Partial | [Observed implementation and hypotheses](../design/DESIGN-0001.md) | 3 and 9 |
| LESSON and FIX | Planned | Corroborate lessons and reproduce issues | TBD |
| PROFILE | Partial | [Seven drafts](../profiles/README.md) await validation | 3 and follow-up |
| HELPER | Partial | [Two proposed patterns](../helpers/README.md) await compilation and lifecycle tests | 4 and follow-up |

Split rows as findings accumulate. Link each result by ID and keep unresolved checks in [outstanding work](outstanding.md).
