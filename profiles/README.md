# Implementation profiles

A PROFILE combines verified references into a task checklist. Begin with the intended result, supported builds and closest native counterpart. Link each required behaviour by ID and mark optional variants.

Check creation, interaction, feedback, state transitions, cancellation, disposal, reload and conflicts. Include negative tests and explicitly identify unverified steps. Use [the template](../templates/reference.md) for evidence and acceptance criteria.

## Preliminary Phase 3 requirements

- [PROFILE-0001 — Holdable object](PROFILE-0001.md)
- [PROFILE-0002 — Interactive object](PROFILE-0002.md)
- [PROFILE-0003 — Dockable object](PROFILE-0003.md)
- [PROFILE-0004 — Throwable object](PROFILE-0004.md)
- [PROFILE-0005 — Stackable object](PROFILE-0005.md)
- [PROFILE-0006 — Ingredient container](PROFILE-0006.md)
- [PROFILE-0007 — Floor hazard](PROFILE-0007.md)

## Preliminary Phase 5 requirements

- [PROFILE-0008 — Stocked or choppable](PROFILE-0008.md)
- [PROFILE-0009 — Cookable](PROFILE-0009.md)
- [PROFILE-0010 — Orderable or dispensed](PROFILE-0010.md)

## Preliminary Phase 6 requirements

- [PROFILE-0011 — Customer interaction and penalties](PROFILE-0011.md)
- [PROFILE-0012 — Viewer orders and ingredient extensions](PROFILE-0012.md)

## Preliminary Phase 7 requirements

- [PROFILE-0013 — Native-style menu](PROFILE-0013.md)
- [PROFILE-0014 — Interactive interface](PROFILE-0014.md)
- [PROFILE-0015 — Configuration panel](PROFILE-0015.md)
- [PROFILE-0016 — Ingredient icon integration](PROFILE-0016.md)
- [PROFILE-0017 — Physical object opening a UI](PROFILE-0017.md)
- [PROFILE-0018 — Native-style physical presentation](PROFILE-0018.md)

## Common acceptance checks

Use the [reliability checklist](../docs/reliability.md) with every draft. Record the applicable matrix cases, supporting evidence and any untested transitions. The same owner can need multiple cases. Consult the [issue register](../investigation/issues.md) for known regression scenarios.

Include [design acceptance](../design/Design-Principles.md) for each applicable profile. Compare the native example, expected user action, near miss and interruption. Record evidence and explain exceptions. [Pending conventions](../design/Design-Decisions.md) remain proposals.
