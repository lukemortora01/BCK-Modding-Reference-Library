# Source eligibility

Owner policy effective at P12-01. Apply before accessing material for research, before recommending a technique and again before publishing. Eligibility and [verification](standards.md) are separate decisions.

| Source | Eligible use |
| --- | --- |
| Primary technical evidence | Inspect matching game assemblies, assets and configuration. Use directly observed native gameplay for the conditions observed. Verify dependency behaviour against the appropriate framework version and authoritative documentation. |
| Project evidence | Use project-owned mod source, development history, documented decisions, user tests, verified fixes and approved screenshots, logs and investigations. Record the revision and distinguish a report from a controlled test. Project code establishes its own behaviour only. |
| Third-party mod implementation | Excluded by default. Obtain explicit project owner approval for the specific implementation and intended scope before investigation. Record the approval date, version or applicable range, scope and restrictions. Approval to inspect does not authorise redistribution. |
| [Permanent exclusions](../investigation/source-exclusions.md) | Never use, retrieve, recover, request or investigate these implementations. This takes precedence over ordinary approvals. It covers renamed or repackaged copies, assemblies, notes, past comparisons, derived ideas, examples, tests and recommendations, including negative examples. |

BepInEx, Harmony, Unity, DOTween and other necessary frameworks, their standalone dependencies and authoritative documentation remain eligible. Use independent framework evidence. A bundled dependency comparison from an ineligible mod cannot establish compatibility.

## Review a claim

1. Identify the originating implementation and revision. Check the exclusion register by provenance. Uploads, installation, public access, inclusion in a log and prior investigation confer no permission.
2. For each claim, record source class, origin, version, precise locator, allowed scope and approval basis, verification label, affected IDs and downstream uses. Use the [reference template](../templates/reference.md). Do not publish private approvals or source material.
3. Quarantine uncertain provenance outside working guidance. Ask for origin or scope only for potentially eligible sources. When the only support is ineligible, remove the claim and its derived instructions. Never work backwards from an excluded technique as a specification.
4. For mixed evidence, rebuild the claim from independently eligible material and narrow the scope. Follow inbound and outbound references through aliases, profiles, examples, tests and templates. Preserve legitimate independent evidence. Record a genuine unresolved need as an open question without carrying forward unsupported advice.
5. Run [validation](../investigation/validation.md) and review the diff manually. An identifier match needs origin review. A clean scan cannot prove authorship or exclude paraphrased influence. Prior Git revisions are historical records, never a way around this policy.

## Protected project work

The owner expressly approves Fridge Expansion as project evidence, including its independently developed pickles, bacon, eggs and fried eggs, and their design, integration, testing and defect history. See [ING-0008](ING-0008.md). Apply the same evidence rules to other project-owned work and independent native behaviour. No ingredient or feature name alone is grounds for exclusion or approval.
