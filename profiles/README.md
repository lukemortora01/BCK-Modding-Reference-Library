# Implementation profiles

Start with the closest role below. Follow only explicit parents and [common checks](common.md). Union requirements once per role. Related IDs are lookup links, never implicit parents. Apply variants per action or state. Resolve incompatible owners before coding.

| Profile | Inherits beyond common |
| --- | --- |
| [PROFILE-0001 — Holdable object](PROFILE-0001.md) | PROFILE-0002, PROFILE-0018 |
| [PROFILE-0002 — Interactive object](PROFILE-0002.md) | — |
| [PROFILE-0003 — Dockable object](PROFILE-0003.md) | PROFILE-0001 |
| [PROFILE-0004 — Throwable object](PROFILE-0004.md) | PROFILE-0001 |
| [PROFILE-0005 — Stackable object](PROFILE-0005.md) | — |
| [PROFILE-0006 — Ingredient container](PROFILE-0006.md) | PROFILE-0002, PROFILE-0018 |
| [PROFILE-0007 — Floor hazard](PROFILE-0007.md) | PROFILE-0018 |
| [PROFILE-0008 — Stocked and choppable ingredient](PROFILE-0008.md) | PROFILE-0019 |
| [PROFILE-0009 — Cookable and multi-stage ingredient](PROFILE-0009.md) | PROFILE-0019 |
| [PROFILE-0010 — Orderable burger topping or dispenser](PROFILE-0010.md) | PROFILE-0019 |
| [PROFILE-0011 — Customer interaction and penalty checklist](PROFILE-0011.md) | — |
| [PROFILE-0012 — Viewer orders and ingredient extensions](PROFILE-0012.md) | PROFILE-0022 |
| [PROFILE-0013 — Native-style menu](PROFILE-0013.md) | PROFILE-0014 |
| [PROFILE-0014 — Interactive interface](PROFILE-0014.md) | — |
| [PROFILE-0015 — Configuration panel](PROFILE-0015.md) | PROFILE-0014 |
| [PROFILE-0016 — Ingredient icon integration](PROFILE-0016.md) | — |
| [PROFILE-0017 — Physical object opening a UI](PROFILE-0017.md) | PROFILE-0002, PROFILE-0013, PROFILE-0018 |
| [PROFILE-0018 — Native-style physical presentation](PROFILE-0018.md) | PROFILE-0023 |
| [PROFILE-0019 — Standard ingredient](PROFILE-0019.md) | PROFILE-0023 |
| [PROFILE-0020 — Stock container](PROFILE-0020.md) | PROFILE-0006 |
| [PROFILE-0021 — Customer skin](PROFILE-0021.md) | PROFILE-0024 |
| [PROFILE-0022 — Livestream extension](PROFILE-0022.md) | — |
| [PROFILE-0023 — Model creation and comparison](PROFILE-0023.md) | — |
| [PROFILE-0024 — Customer feature and outfit fit](PROFILE-0024.md) | PROFILE-0023 |

## Conditional composition

- For a physical food unit add 0001 if carried, 0004 if thrown, 0005 and 0010 for a burger topping, 0016 if displayed and 0012 for viewer ordering. Add 0008 for cuts and 0009 for heat independently. Apply 0020 to the supplying shelf, not to each portion. Add 0007 only for actual ground effects.
- A movable dispenser combines 0006 with 0001 and optionally 0003. Apply 0010 to the portion. An exclusive book combines 0017 and 0003. For a world-only panel omit hand and dock work.
- Add 0013 to 0015 only when owning a menu. A skin uses 0021, adding 0022 for new commands or 0011 for reactions. Standalone chat extensions need no order changes.
- Explicit instructions and scoped approvals take priority over suggestions. Apply [approved project defaults](../design/Design-Decisions.md) within their scope. Document a justified exception to a rejected approach. Confirm user-visible choices only when still open.

[Reference template](../templates/reference.md) · [Reliability](../docs/reliability.md) · [Design](../design/Design-Principles.md)
