# Animation and sound review

[DESIGN-0005](DESIGN-0005.md) separates acceptance, travel and feedback. Compare the requested cue, first visible change, arrival, next accepted input and final pose. These are scheduled native examples on BCK-80c15acf.

| Action | Comparison | Check |
| --- | --- | --- |
| [Tablet or sack landing](../docs/ANIM-0002.md) | 0.10 s alignment then a 0.1 scale punch over 0.20 s. Sound requested on acceptance. Just-spawned suppression can skip both accents. | Keep the pivot settled. Test spawn separately. |
| [Dish](../docs/ANIM-0005.md) or [grill](../docs/ANIM-0004.md) | Content parent versus overlapping landing requests | Trace the existing target before adding any new pulse. |
| [Blocked fence](../docs/ANIM-0010.md) or [bulk restock](../docs/ANIM-0006.md) | Position communicates resistance or shows travel | Check direction, endpoint and recovery. A scale pulse cannot show the route. |
| [Shop](../docs/ANIM-0008.md) | Panel and shade open together over 0.20 s and close over 0.10 s | Reverse mid-transition. Check input focus and pause separately from opacity. |

[Receiver sounds](../docs/SFX-0002.md) pair Hanger SwitchOff / SwitchOn and Bag GetFromStorage / PutOnStorage for take / place. [Bananas4Burgies](LESSON-0005.md) requests GetFromStorage on Place too. Compare both directions by ear before deciding whether the difference matters.

Interrupt during travel and again during feedback. Verify [owned cancellation](../docs/ARCH-0010.md), no displaced rest pose, no second success sound and no stale callback. Never time all pickups from a single docking example.
