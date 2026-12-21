# Phase 11 validation report

2026-12-21 · P11-01 · 0.11.0 draft · BCK-80c15acf. This review checks the library against its recorded evidence. It neither reruns the original investigation nor verifies gameplay.

## Reproduce

Use a clean checkout of the checkpoint. Run `python3 tools/validate.py` or `py -3 tools/validate.py` at its root with Python 3.9 or later. The [script](../tools/validate.py) requires no third-party packages, credentials or game files. Failure exits nonzero. Follow the [six retrieval cases](retrieval.md) to review meaning and context separately.

| Review | Result and boundary |
| --- | --- |
| Inventory | 130 unique reference pages. Headings, master rows, aliases, related IDs, build lists and evidence labels checked. No skipped numbers in the allocated categories. MECH remains reserved. |
| Profiles | 22 profiles. Parent graph resolves without cycles. Common checks, variants, design, lessons, lifecycle, compatibility and acceptance sections reviewed. These are proposed implementation checks. |
| Managed declarations | 886 methods and 820 fields, including 12 DOTween entries across the combined set. Token scope is build plus assembly. All 184 indexed audio call records resolve to a token. No claim of complete assembly coverage. |
| Evidence | All entries have indexed labels. Static findings, mod comparisons, reported experience, inferred design and proposals retain separate scopes. No controlled gameplay status added. |
| Navigation | Relative Markdown file targets and JSON records checked. The master table is the only Markdown page over 10,000 characters. Start with [quick choices](../index/quick.md). Filter large JSON indexes instead of loading them in full. |
| Publication | Reviewed expected text files and checked for common credential patterns, identifying local paths and prohibited binary types. Original examples remain separate from external material. Repeat a complete diff and rights review before merging. |
| Failure detection | On disposable copies, the script rejected a broken link, duplicate reference ID, missing evidence list, cyclic profile inheritance and duplicate module token. |

## Corrections and exceptions

- Clarified the Phase 1 inventory and later evidence, added [compatibility guidance](../compatibility/README.md) and distinguished the bun audio pool from the unverified stock growth effect.
- [Patch selection](../docs/ARCH-0008.md) previously directed readers to filter by its own ID. All eight candidates resolve under their originating IDs. Reused declarations keep those mappings. Global namespaces and field dispatch can be empty. A broad alias does not prove method behaviour.
- Shared profiles inherit obligations, while related links only identify relevant evidence. A cookable food can skip cutting. A docked item should not receive a duplicate landing effect.
- [Six proposed conventions](../design/Design-Decisions.md) still need scoped approval. The [ChatGPT model preference](../project-integration/chatgpt.md) applies only to that project.

## Limits

The script checks local inline Markdown file links, not external URLs, anchors, site builds or rendered layouts. Presence of a field or marker does not establish technical correctness. No complete historical secret scan, legal clearance, game execution, helper compilation, live platform test, assistant performance comparison or second-build validation is claimed. Use [outstanding work](outstanding.md) to select a bounded follow-up.
