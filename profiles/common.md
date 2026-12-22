# Common implementation checks

Every profile inherits this review. Apply the [approved defaults](../design/Design-Decisions.md) by role for the originating project. A mandatory row must be implemented or explicitly shown inapplicable for that role. A recommendation is a starting point. It does not grant approval to change a mod. Assign each responsibility to native code, existing mod code or one new owner.

| Applies when | Required check | Failure to test |
| --- | --- | --- |
| New or revised geometry | Apply [PROFILE-0023](PROFILE-0023.md) once and add [PROFILE-0024](PROFILE-0024.md) for customer features. Record protected geometry. | Compare matched renders, motion, support, interaction and teardown. |
| Any change | Match [build](../compatibility/ARCH-0001.md), latest working source, accepted decisions and actual patch owners. Apply [reliability](../docs/reliability.md) and [design](../design/Design-Principles.md). | Repeated setup, disable, theme replacement, restart and menu return. Check duplicates, stale callbacks, logging and frame cost. |
| Selectable | [Aim and input](../docs/OBJ-0001.md), hover outline, priority, controller, obstruction, separate physical and selection colliders. | Edge, neighbouring target, simultaneous buttons and occupied hand. |
| Carried or received | [Held transforms](../docs/OBJ-0002.md), grip scale, layer restoration, valid surfaces, receiver admission, capacity and bounded return detection. | Full, wrong, closed and overlapping destinations, interrupted return and immediate regrab. |
| Action gives feedback | Trace [pickup, placement, rejection and return](../docs/catalogue.md) separately. Assign sound, animation, scale pulse, rest pose and suppression to each. Respect native silence. Generic pickup growth remains unverified. | Miss, spawn, repeat and reverse. No duplicate punch or audio, residual scale or disabled playback. |
| Food | Declare [freshness](../docs/STOCK-0002.md), contamination, count, stock and disposal per state. Specify random and chat eligibility, icon, avoidance, substitutions and score or explicit exclusion. | Two customers, extra and missing units, discarded item and unavailable order. |
| Delayed or shared work | Track owner and generation, cancel only owned tweens, events and coroutines. Restore temporary changes. Compare [Harmony overlaps](../compatibility/patches.md). | Destroy target between request and completion. Run alone and with relevant mods in reversed load order. |

Record each applicable result as pass, fail or untested with build, steps, expected and observed outcome. Record inapplicable cases with reasons. A primary action alone cannot establish completion.
