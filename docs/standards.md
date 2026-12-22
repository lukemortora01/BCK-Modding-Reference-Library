# Reference and evidence standards

## Identity

Use CATEGORY-NNNN, starting at 0001 within each category. Check the latest index and open PRs before allocation. Resolve collisions before merging. Keep published IDs stable across renames and builds. Retire obsolete IDs with a pointer to their successor. Never recycle them.

| Prefix | Subject | Prefix | Subject |
| --- | --- | --- | --- |
| MODEL | Native modelling studies in modelling/ | | |
| ARCH | Architecture | OBJ | Object behaviour |
| ANIM | Animation | SFX | Sound effects |
| ING | Ingredients | STOCK | Stock management |
| PHYS | Physics | UI | User interface |
| CUST | Customers | LIVE | Livestream |
| MECH | Game mechanics | DESIGN | Design principles |
| LESSON | Lessons learned | FIX | Known issues and workarounds |
| PROFILE | Implementation profiles | HELPER | Reusable code patterns |

Use a short descriptive filename prefixed by ID. Put technical entries in docs, principles in design, recipes in profiles and patterns in helpers. Use relative links and plain Markdown headings. Give each page a one-sentence answer, aliases and build scope before detail. Link dependencies by ID. Keep personal preferences in project-integration.

## Evidence per claim

First establish [source eligibility](source-eligibility.md). Record origin and authority alongside each locator. No verification label overrides an exclusion. Unknown provenance cannot support published implementation advice.

| Label | Required evidence and limits |
| --- | --- |
| native | Direct code or asset inspection. Give build hash and exact member or container and object locator. State which source was inspected. |
| mod-source | Inspected mod source with version or revision, file and member. Establishes that implementation only. |
| tested | Actual runtime test with build, environment, mode, mod set, steps, expected and actual outcome, date and repeat count. |
| observed | Identify the screenshot, gameplay observation or historical diagnostic log, context and visible result. For logs give an anonymised evidence ID, version, lines and counts. A prior log alone is not a controlled test. Leave hidden causes open. |
| inferred | Link supporting facts and specify a check that could disprove the interpretation. |
| convention | Cite explicit project approval and scope. |
| proposed | Give rationale, trade-offs and a validation plan for community advice. |
| unknown | Identify missing evidence or access and the next check. |

Use multiple labels on a page only with a clear claim-to-source mapping. Label suggestions separately from verified facts. A binary filename, conversation summary or successful compile cannot establish runtime behaviour. A mod binary alone cannot establish source verification.

## Precision and changes

Preserve case, namespace (including confirmed global scope), obfuscated spelling, overload, types and parameter order alongside friendly aliases. Record units and distinguish literals, defaults and measured ranges. Mark missing details unknown. Omit inapplicable sections or explain why.

On a changed build retain the earlier evidence, flag affected claims for recheck and record divergent results by build. Do not promote a finding beyond its tested modes or resolve conflicting evidence by guesswork.

## Historical design evidence

For [lessons](../design/Lessons-Learned.md), identify the mod, version or decision date, rejected approach if documented, outcome and remaining test. An observed report records feedback about an iteration. A requested change alone is a preference. Keep binary inspection separate from mod-source evidence. Cite [scope and gaps](../investigation/design-evidence.md) without publishing correspondence. Require explicit approval before marking a proposal as a convention.

## Index evidence checks

Update [counts](../index/counts.json) when inventory changes. Use only documented evidence labels. To introduce a tested or convention label, include a testRecord or approvalRecord file path respectively in the reference JSON row, relative to index/. Record only public, sanitised evidence. Register a new build in the compatibility register and validation allowlist before indexing it. The validator checks for locators and structure. A reviewer must verify the cited evidence and approval scope.
