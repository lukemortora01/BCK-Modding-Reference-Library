# Contributing a finding

1. Check [coverage](investigation/coverage.md) and search [the index](index/README.md). Add evidence to an existing ID where possible.
2. Branch from the relevant base. Copy the [reference template](templates/reference.md) into the appropriate section. Keep one independently useful subject per page.
3. Give each claim an evidence label and a reproducible locator. Document a counterexample or an untested edge case. Distinguish expected outcomes from actual results.
4. Update the master and JSON indexes together. Add exact native mappings only when supported. Check links, unique IDs, valid JSON, build identifiers and evidence scope.
5. Review the entire diff and commit history for publication safety before pushing. Open a draft PR with scope, evidence, checks run, gaps and any conflicts. Keep unrelated changes separate.

## Public content check

Write original explanations and examples. Cite precise identifiers and measured values where relevant. Keep game assemblies, extracted assets (including audio, textures and models), complete decompiled classes, third-party source without permission and private transcripts out of Git history. Exclude credentials, personal data, raw logs and identifying paths. Inspect screenshots for rights and privacy before proposing publication. Prefer a written observation.

Document provenance and permission for contributions. Never assume a mod archive grants redistribution rights. See the [licensing proposal](docs/licensing.md).

For reliability findings use the [issue template](templates/issue.md) and [acceptance matrix](docs/reliability.md). Publish only sanitised observations and technical locators. Keep attribution separate from installed plugin lists.
