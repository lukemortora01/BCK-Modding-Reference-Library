# Order Queue 0.4.2

Static binary evidence only. The [package](resources.md) contained no C# source. Decimal MethodDef rows below refer to BurgiesOrderQueue.dll. Compare [native selection](../docs/LIVE-0003.md) and [source overlaps](../docs/LIVE-0004.md). No runtime test or build equivalence assumed.

- BurgiesOrderQueue.Plugin.InstallExpiry (7) targets CustomerManager+<>c__DisplayClass67_0.ECFELFNGKAM. Extend (9) checks the timeToExpireViewerOrder load and Clt_Un comparison. Lifetime (8) supplies infinity when enabled.
- BurgiesOrderQueue.QueueHooks.Install (17) targets ReceiveChat, OKMLFKJIEFC and JKKLDEBJJEG. Fifo (18) uses First (20) for the final tie when extended. Earlier native rank filters still matter. This does not implement global arrival order.
- BeforeChat (21) checks the current served sender and eligibility using rank ≥1. It can clear message text and skip the original. AfterChat (22), BeforeService (23) and AfterService (24) observe edits and service removal.
- Rank (25) and predicates 77–78 and 30–31 account for subscriber and repeat settings, optional bits descending, previous order time ascending and subscriber first. Preview.Items (37) normalises commands.

**Proposed checks.** Verify unique IL matches on every build. If either changes, disable the affected extension and leave native processing intact. Compare preview with actual service for edits, a paying request behind a free one, exact ties and a viewer already being served. Check prefixes that skip the original with rank and ingredient postfixes still installed.
