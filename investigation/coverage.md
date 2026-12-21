# Coverage register

Status applies to the named scope only. Planned means no technical finding yet. Partial means gaps remain. Complete requires linked evidence for the stated scope. Flag affected rows for recheck after a build change.

| Area | Status | Evidence or next question | Phase |
| --- | --- | --- | --- |
| Repository and research process | Complete | [Standards](../docs/standards.md), [inventory](resources.md), [index](../index/README.md) | 1 |
| ARCH build identity | Partial | [ARCH-0001](../compatibility/ARCH-0001.md), release ID unknown | 1–2 |
| ARCH runtime | Planned | Establish scene and lifetime boundaries | 2 |
| OBJ | Planned | Trace creation, interaction and disposal | 3 |
| PHYS | Planned | Compare held, released and resting objects | 3 |
| ANIM | Planned | Identify ownership, cancellation and completion | 3 |
| SFX | Planned | Locate cues, playback conditions and teardown | 3 |
| ING | Planned | Compare preparation and serving transitions | 4 |
| STOCK | Planned | Trace depletion, refill and recreation | 4 |
| MECH | Planned | Identify evaluation and failure conditions | 4 |
| UI | Planned | Map display refresh, feedback and cleanup | 5 |
| CUST | Planned | Trace customer state and exceptions | 5 |
| LIVE | Planned | Compare documented commands and observed outcomes | 5 |
| DESIGN | Planned | Compare visual and interaction examples | 6 |
| LESSON | Planned | Corroborate prior implementation lessons | 6 |
| FIX | Planned | Reproduce reported problems and bound workarounds | 6 |
| PROFILE | Planned | Compose and validate task checklists | 7 |
| HELPER | Planned | Test original patterns and examples | 7 |

Split rows as findings accumulate. Link each result by ID and keep unresolved checks in [outstanding work](outstanding.md).
