# HELPER-0007 — Map food variants to a bounded order count

[FoodCount.cs](FoodCount.cs) · Original optional source for adaptation. BCK-80c15acf comparison only. Uncompiled and untested. No shared DLL.

System.Collections.Generic only. Supply a finite snapshot of one state ID per actual portion and a validated, collision-free mapping for your ingredient. Map equivalent states to one key only when approved. Keep raw and cooked keys separate when requested distinctly. Build the mapping alongside registration, discard it when the registry changes and retain original IDs for freshness, burning and avoidance.

Call once for each relevant key after parsing and again on the served snapshot. Use the agreed request count for icons. False means invalid input or overflow, never silently accept as zero. True with zero matches is a legitimate absence. The pure helper performs no registration, scoring, chat interception or mutation. Limit input size before expanding chat quantities. Preserve other mods' unknown states. Native presence and cheese-family tests differ, so apply count penalties only under a defined rule.

Test two accepted variants plus a foreign unit with cap two. Expect two. Add a third match and expect false with output zero. Revisit missing, extra, burnt and avoided paths separately.

Search terms include ingredient integration, variant mapping, quantity cap, serving count.

[PROFILE-0019](../profiles/PROFILE-0019.md) · [PROFILE-0010](../profiles/PROFILE-0010.md) · [ING-0001](../docs/ING-0001.md) · [ING-0005](../docs/ING-0005.md) · [LIVE-0001](../docs/LIVE-0001.md) · [UI-0001](../docs/UI-0001.md)
