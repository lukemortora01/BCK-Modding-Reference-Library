# Known issues and investigation leads

Use the failure frame or symptom to find a record. Confirmed refers to the stated mechanism. No fix has been applied or gameplay-tested by this investigation.

| ID | Signal | Strongest conclusion |
| --- | --- | --- |
| [FIX-0001](../docs/FIX-0001.md) | Nine ingredient Hide errors | Native late access confirmed. Invalidating owner unknown. |
| [FIX-0002](../docs/FIX-0002.md) | Two star callback index errors | Native captured loop index confirmed. |
| [FIX-0003](../docs/FIX-0003.md) | One soda callback error | Native top-child access confirmed. Trigger unknown. |
| [FIX-0004](../docs/FIX-0004.md) | 20 property warnings plus two startup warnings | Access sites known. Creators and number of distinct tweens unknown. |
| [FIX-0005](../docs/FIX-0005.md) | One disabled audio warning | No caller stack. |
| [FIX-0006](../docs/FIX-0006.md) | 25 More Stock expansion messages | No proof of duplicate setup on one instance. |
| [FIX-0007](../docs/FIX-0007.md) | 33 fridge interaction messages | Four source logging sites confirmed in 0.5.6. |
| [FIX-0008](../docs/FIX-0008.md) | Theme replacement risk | Same-scene replacement confirmed. Specific egg failure unresolved. |

## H1 evidence boundary

H1 is a private 411-line BepInEx session log from 2026-12-20. Line references are one-based including blank lines. Only diagnostic counts and public technical identifiers are recorded. The 12 callback warnings break down as 9 + 2 + 1. Property and startup warnings can overlap one operation. Do not total these as independent player incidents.

Stack module IDs match the inspected Assembly-CSharp.dll (7232832f-a3b1-4193-98f9-1175b27492e4) and DOTween.dll (82a2fd07-3ee4-4992-8e16-1903460426d7). This connects the frames to [the inspected build](../compatibility/ARCH-0001.md). It does not verify a release number, every installed byte or source equivalence. H1 loaded multiple plugins including More Stock 0.3.4, Fridge Expansion 0.5.6, Bigger Burgies 0.4.5, Bananas4Burgies 0.2.2 and Order Queue 0.4.2. Later packages are comparisons only. See [inventory](resources.md).

## Reproduce before attribution

Use the [acceptance matrix](../docs/reliability.md). Keep the input sequence and settings constant. Compare the unmodified game when available, loader only, one plugin, relevant pair in both feasible orders, then the full set. Capture the first failing frame and the owner before and after replacement. Distinguish a patch that changes the frequency of a native path from a patch that creates the fault. Record negative results and build changes. Retain the original ID when adding a confirmed cause or a verified repair.
