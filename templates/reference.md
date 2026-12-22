# <ID> — <Name>

<One-sentence answer and scope>

- Aliases and search terms
- [Eligibility](../docs/source-eligibility.md), origin, implementation, permitted scope and approval basis for each claim
- Build or revision and verification labels
- Dependencies and related IDs with relative links

## Behaviour

Describe native examples, trigger, preconditions, event order, result, variants, exceptions and failure paths.

## Technical locators

- Assembly and hash, namespace, class and exact method signature including return type and modifiers
- Original obfuscated identifiers, descriptive aliases, relevant fields and types
- Asset container, object ID, lookup path and hierarchy
- Parameters, constants, units, defaults and conditions

## Implementation

Separate recommendations from findings. Give original C# where useful and label compilation and testing status. Cover ownership, repeated setup, cancellation, delayed callbacks, teardown, scene changes and compatibility with other patches.

## Acceptance tests

For implementation work select [reliability cases](../docs/reliability.md). Record cleanup ownership, counts, version combinations, interruptions and reasons for exclusions. For FIX entries use [the issue template](issue.md).

| Setup and action | Expected | Actual or unrun | Build and evidence |
| --- | --- | --- | --- |

## Evidence

| Claim | Label | Precise source and reproduction steps | Gaps or conflicts |
| --- | --- | --- | --- |

Include [design acceptance](../design/Design-Principles.md) for each applicable profile. Compare the native example, expected user action, near miss and interruption. Record evidence and explain exceptions. Check the [approved scope](../design/Design-Decisions.md) and document exceptions.
