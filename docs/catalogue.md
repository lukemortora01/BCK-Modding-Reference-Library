# Animation and sound finder

Search by everyday action, native cue or reference ID. Each link opens a recipe or cue group for [BCK-80c15acf](../compatibility/ARCH-0001.md). These are static findings. Durations are seconds. A [scale punch](ANIM-0001.md) adds a temporary scale offset. A positional punch moves the target. A grow or shrink finishes at a new scale.

| I want to reproduce | What to choose | SoundId in action order or alternatives |
| --- | --- | --- |
| Bun pickup or onion pickup [ANIM-0003](ANIM-0003.md) | No generic growth found. The same eight-clip pool serves both. | [SFX-0004/GetFromStorage](SFX-0004.md) |
| Put stock back [ANIM-0003](ANIM-0003.md) | Finite stock restores its saved pose in 0.1 s then punches the slot. Unlimited stock punches the box twice as strongly. | [SFX-0004/PutOnStorage](SFX-0004.md) |
| Onion sack pickup and shelf return [ANIM-0002](ANIM-0002.md) | Bag counter, take then place. Landing moves for 0.1 s then punches scale by 0.1 over 0.2 s. | [SFX-0004/GetFromStorage](SFX-0004.md) · [SFX-0004/PutOnStorage](SFX-0004.md) |
| Tomato or lettuce carton on metal [ANIM-0002](ANIM-0002.md) | Same landing, different surface sound pair. | [SFX-0004/GetFromMetalCounter](SFX-0004.md) · [SFX-0004/PutOnMetalCounter](SFX-0004.md) |
| Docking scale bounce [ANIM-0002](ANIM-0002.md) | Tablet on hanger uses the sack landing. Dock then undock sounds shown in that order. | [SFX-0003/SwitchOn](SFX-0003.md) · [SFX-0003/SwitchOff](SFX-0003.md) |
| Ingredient placement bounce [ANIM-0005](ANIM-0005.md) | Dish stack parent punches 0.1 over 0.2 s. Sound depends on contents. | [SFX-0004/PutOnFryingPan](SFX-0004.md) · [SFX-0004/PutOnStorage](SFX-0004.md) · [SFX-0004/GetFromWoodCounter](SFX-0004.md) |
| Patty on the grill [ANIM-0004](ANIM-0004.md) | Slot return then overlapping 0.1 and 0.2 scale punches. Take uses a different cue. | [SFX-0004/PutOnFryingPan](SFX-0004.md) · [SFX-0004/GetFromFryingPan](SFX-0004.md) |
| Cook and burn [ANIM-0004](ANIM-0004.md) | Model change skips landing. Fry loop, state change, fire start, loop and stop. | [SFX-0003/PanFry](SFX-0003.md) · [SFX-0004/CookState](SFX-0004.md) · [SFX-0003/PanFireStart](SFX-0003.md) · [SFX-0003/PanFireLoop](SFX-0003.md) · [SFX-0003/PanFireStop](SFX-0003.md) |
| Chop or rearrange [ANIM-0005](ANIM-0005.md) | New cut restores extra pieces after movement. Already sliced vegetables use placement. | [SFX-0004/CuttingBoard](SFX-0004.md) · [SFX-0004/PutOnFryingPan](SFX-0004.md) |
| Restock arc [ANIM-0006](ANIM-0006.md) | Carton transfer defaults to 0.45 s and rises 0.5 above the higher endpoint. Sound follows contents. | [SFX-0004/GetFromStorage](SFX-0004.md) |
| Pickup scale grow alternative [ANIM-0007](ANIM-0007.md) | Spawn grows from zero in 0.4 s OutBack. Copy only the visual for a cosmetic grow. | [SFX-0008/PopOn](SFX-0008.md) |
| Throw and return [ANIM-0007](ANIM-0007.md) | Free flight uses impulse and torque. A successful snap follows its receiver. Impact audio varies. | [SFX-0007/SoftWhoosh](SFX-0007.md) |
| Pour and splatter [ANIM-0007](ANIM-0007.md) | 0.2 s aimed rotation before application. Droplet feedback is separate. | [SFX-0005/SplashSauce](SFX-0005.md) · [SFX-0008/SauceSplat](SFX-0008.md) |
| Clean a spill [ANIM-0012](ANIM-0012.md) | Absorption changes scale. Wipe uses a loop, crumple uses a one-shot. | [SFX-0008/PaperAbsorb](SFX-0008.md) · [SFX-0004/GetFromStorage](SFX-0004.md) |
| Bin an item [ANIM-0012](ANIM-0012.md) | 0.15 s pull then an X/Z scale punch on the bin visual. | [SFX-0005/TrashUse](SFX-0005.md) |
| Shop menu open and close [ANIM-0008](ANIM-0008.md) | Scale punch and fade, then InBack shrink. These sounds belong to the screen. | [SFX-0007/TabletOn](SFX-0007.md) · [SFX-0007/TabletOff](SFX-0007.md) |
| Options open and close [ANIM-0008](ANIM-0008.md) | Horizontal slide with fade, 0.2 s each way. | [SFX-0007/UIOptionsOn](SFX-0007.md) · [SFX-0007/UIOptionsOff](SFX-0007.md) |
| Ingredient display [ANIM-0009](ANIM-0009.md) | 0.1 s punch after reset. Animated hide schedules another call after 0.05 s. | No dedicated cue confirmed |
| Button press and hover [ANIM-0010](ANIM-0010.md) | Inward punch versus sustained growth. Compare click, select and hover. | [SFX-0006/UIClick](SFX-0006.md) · [SFX-0006/UIClickSelectable](SFX-0006.md) · [SFX-0007/TabletHover](SFX-0007.md) |
| Slider and tickbox [ANIM-0010](ANIM-0010.md) | Slider ticks. Fullscreen toggle uses one snap at two pitches. | [SFX-0006/UISliderTick](SFX-0006.md) · [SFX-0006/ToggleSnap](SFX-0006.md) |
| Blocked fence [ANIM-0010](ANIM-0010.md) | Positional punch upwards. Actual closure uses an OutBounce move. | [SFX-0005/FenceTryOpen](SFX-0005.md) |
| Customer reactions [ANIM-0011](ANIM-0011.md) | Happy, disappointed or angry. Silent disappointment keeps the expression. | [SFX-0006/CustomerHappy](SFX-0006.md) · [SFX-0006/CustomerDisappoint](SFX-0006.md) · [SFX-0006/CustomerAngry](SFX-0006.md) |
| Ring the bell [ANIM-0011](ANIM-0011.md) | Animator state reset. For audio alone avoid the interaction handler. | [SFX-0003/Bell](SFX-0003.md) |

## Before copying a behaviour

1. Check [receiver exceptions](SFX-0002.md). An accepted native action may already schedule both effects. An undock can be instantaneous.
2. For an independent visual use the [item punch](ANIM-0001.md) or [owned child example](../helpers/HELPER-0001.md). Never invoke a sale, refill, conversion or menu transition just for feedback.
3. Check [route, pitch and startup suppression](SFX-0001.md). Use the [audio example](../helpers/HELPER-0002.md) and [machine index](../index/audio.json) for exact clip variants and caller locations. Other groups include [doors and coins](SFX-0005.md), [dialogue and cleaning](SFX-0008.md) and [album and dungeon](SFX-0009.md).
