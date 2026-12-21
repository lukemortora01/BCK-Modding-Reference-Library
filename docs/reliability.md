# Reliability and compatibility checklist

Proposed for every [implementation profile](../profiles/README.md). Apply the relevant rows, explain exclusions and record actual results. Examples are independent and require no shared runtime package.

## Development review

- [ ] **Initialise once per owner.** Identify root and child roles, original and expected counts, repair rules and rollback. Count inactive models and colliders too. See [setup and rebinding](../helpers/HELPER-0003.md).
- [ ] **Bound the lifetime.** List what survives disable, pooling, reset, season change and unload. Cancel jobs on the host that started them. Undo temporary collision and transform changes. See [ownership](ARCH-0009.md).
- [ ] **Track effects.** For each delayed action identify its root handle, targets, generation, commit point and abort path. Cancel before replacement. See [tween rules](ARCH-0010.md) and [safe callbacks](../helpers/HELPER-0004.md).
- [ ] **Detach events.** Record publisher, delegate and matching removal. Verify a second enable produces one response. Clear persistent and static references to prior scenes.
- [ ] **Validate audio.** Resolve the actual channel at playback, recheck clip, active hierarchy, enablement and mixer. Stop owned loops and fades before releasing the source. See [safe audio](../helpers/HELPER-0002.md).
- [ ] **Coordinate patches.** Record exact overload, owner, purpose, read/write set and fallback. See [compatibility checks](../compatibility/patches.md).
- [ ] **Protect performance and logs.** Review steady-state allocations and debug output using the checks below. Include failures and recovery.

## Logging and performance

| Level | Proposed use |
| --- | --- |
| Info | One concise startup or feature status per installation, including version. |
| Debug | Opt-in, bounded transition summaries. Include role, instance, root, generation and frame when diagnosing duplicates. Never use instance IDs as durable save keys. |
| Warning | A recoverable missing signature, slot or dependency. Deduplicate by feature and reason, reset suppression after recovery. |
| Error | Failed setup or unsafe state. Report the operation, exception type and what was rolled back or disabled. Preserve useful technical stack evidence privately. |

Keep private chat, account data, tokens and personal paths out of diagnostics. Gate formatting before allocating strings. Do not log every Update, hover, raycast or repeated unsuccessful scan. See [the observer example](../helpers/HELPER-0005.md).

Prefer events and cached lookups with explicit invalidation. Bound fallback searches and stop once ready. Avoid full scene scans, repeated reflection, asset creation and list rebuilding per frame. Profile a warmed baseline and identical modded workload. Compare frame time distribution, allocations per frame, retained objects, active tweens, jobs and log volume. Record device, duration, sample count and measured deltas. No universal frame or memory budget is assumed.

## Acceptance matrix

| Case | Exercise | Pass condition |
| --- | --- | --- |
| A. Setup | Cold load, invoke setup twice, partially remove one owned child | Second call adds nothing. Repair restores the expected model and collider counts. |
| B. Lifetime | Disable and enable twice, pool and reuse for the same ID, destroy mid-delay | One event response per action. No stale write, wrong hide, orphan or lingering job. |
| C. Replacement | Switch A → B → A during pickup, restock, cooking or UI activity. Repeat the cycle. | One installation per live owner. Previous handles, colliders and listeners return to baseline. |
| D. Session | Reload the same scene, restart gameplay, return to menu if available, re-enter and cold launch | No old session references, stuck pause, duplicate patches or missing setup. Mark inaccessible paths unrun. |
| E. Feedback | Interrupt before first tween update, halfway and at completion. Disable the audio parent. | One valid completion or safe cancellation, no invalid playback or duplicate reward. |
| F. Compatibility | Baseline, loader, mod alone, relevant pairs, supported ordering variants, full set | Native fallback works, contributions survive, shared actions happen once and uninstall leaves other owners intact. |
| G. Load | Repeat representative actions and idle under the same conditions | No unexplained growth in retained objects, subscriptions, jobs or log volume. Compare CPU and allocation deltas with the recorded baseline. |

Record build hashes, versions, settings, mode, theme, input, steps, repetitions, expected and actual result, before/after counts, evidence and remaining risk. Use [the issue register](../investigation/issues.md) for matched symptoms. No matrix row has been run by this investigation.
