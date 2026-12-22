# LESSON-0003 — Give the book one valid dock

**Origin** · Customer Catalogue · wildcard surface, hook area, book return

**Requirement.** Make the book easy to restore to its own hooks without letting it attach elsewhere.

**Earlier approach and problem.** World.cs 0.2.2 periodically added BookId to qualifying non-delivery counters admitting CardAlbum. Broad attachment conflicted with the requested dedicated home. A permissive wildcard receiver can also accept an object independently of its own dock.

**Alternative and outcome.** 0.2.3 checks receiver identity in OnlyHooks and CatalogueBook.AttachToArea. The dedicated CounterArea has a trigger sized (0.81, 0.55, 0.91) in local axes and its own book ID. Its size is a sample, not a measured hit rate.

**Why it matters.** Allow a large target region while keeping the list of valid destinations narrow. Reject invalid admission before any freeze, snap or placement sound.

**Acceptance check.** Release on the hooks, at all four edges, over a wildcard counter and near a competing surface. Check another item can still use its original surface.

**Evidence and limits.** Mod-specific rejection in 19 Dec 2026 feedback. Compare World.cs 0.2.2 lines 140–146 with 0.2.3 Accepts, OnlyHooks and Update. Final gameplay acceptance unconfirmed. See [source and feedback scope](../investigation/design-evidence.md). No controlled gameplay test in Phase 9.

**Related** · [DESIGN-0003](DESIGN-0003.md) · [DESIGN-0006](DESIGN-0006.md) · [OBJ-0003](../docs/OBJ-0003.md) · [ANIM-0002](../docs/ANIM-0002.md) · [ARCH-0008](../docs/ARCH-0008.md) · [PROFILE-0003](../profiles/PROFILE-0003.md) · [PROFILE-0017](../profiles/PROFILE-0017.md)
