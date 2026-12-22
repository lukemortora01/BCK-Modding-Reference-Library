# Six reference retrieval exercises

Input checkpoint P10-01, BCK-80c15acf. Method on 2026-12-21: match the English query against names and aliases without case sensitivity, resolve the indexed page and follow only the relevant links. No assemblies opened. These are documentation checks.

| Query | Retrieved evidence and actionable result |
| --- | --- |
| Bun pickup sound | [SFX-0002](../docs/SFX-0002.md) → [audio pool](../index/audio.json). BunArea 11910 uses ItemBox.PlaySound on take, GetFromStorage 19, pitch 1, no startup bypass. Eight possible clips. Avoid replaying an existing cue. |
| Docking scale bounce | [ANIM-0002](../docs/ANIM-0002.md) → [item punch](../docs/ANIM-0001.md). Tablet aligns for 0.10 s then pulses scale by 0.1 over 0.20 s OutSine. Check just-spawned suppression. Sound is requested on acceptance. |
| New cookable ingredient | [PROFILE-0009](../profiles/PROFILE-0009.md) inherits [standard ingredient](../profiles/PROFILE-0019.md). Choose stages and heat retention, trace withdrawal, burning, freshness, display and scoring. Add chopping only if needed. |
| New dockable object | [PROFILE-0003](../profiles/PROFILE-0003.md) → holdable → interactive and presentation. Decide eligible receiver and throw policy. Test full, wrong and overlapping receivers, interruption and immediate withdrawal. |
| Lifecycle requirements | [ARCH-0009](../docs/ARCH-0009.md) → [reliability](../docs/reliability.md). Invalidate per owner, handle same-scene theme replacement, stop owned work and test a second enable. |
| Previously rejected design approach | [LESSON-0001](../design/LESSON-0001.md). The jar's staged lift over a decorative rail was rejected. A direct 0.10 s move replaced it in 0.2.1.1. Keep functional door checks. |

## Search issues corrected

“Bun pickup” matched both growth and audio. Adding “sound” now selects one route. Lifecycle requirements and rejected approach originally had no exact alias. The short cookable and dockable names worked but their “new” forms needed aliases. All six queries now have unique exact matches. The automated check validates routing and selected evidence markers. It cannot assess gameplay feel.
