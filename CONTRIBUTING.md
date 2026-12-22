# Contributing a finding

Before research, apply [source eligibility](docs/source-eligibility.md) and the [permanent exclusions](investigation/source-exclusions.md). Third-party mods are out of scope without prior explicit owner approval of the implementation and purpose. For each finding give the source class, implementation, revision, locator, eligibility basis and scope. Do not submit excluded material or derived comparisons. Preserve independent project evidence.

1. Check [coverage](investigation/coverage.md) and search [the index](index/README.md). Add evidence to an existing ID where possible.
2. Branch from the relevant base. Copy the [reference template](templates/reference.md) into the appropriate section. Keep one independently useful subject per page.
3. Give each claim an evidence label and a reproducible locator. Document a counterexample or an untested edge case. Distinguish expected outcomes from actual results.
4. Update the master and JSON indexes together. Add exact native mappings only when supported. Check links, unique IDs, valid JSON, build identifiers and evidence scope.
5. Review the entire diff and commit history for publication safety before pushing. Open a draft PR with scope, evidence, checks run, gaps and any conflicts. Keep unrelated changes separate.

## Public content check

Write original explanations and examples. Cite precise identifiers and measured values where relevant. Keep game assemblies, extracted assets (including audio, textures and models), complete decompiled classes, third-party source without permission and private transcripts out of Git history. Exclude credentials, personal data, raw logs and identifying paths. Inspect screenshots for rights and privacy before proposing publication. Prefer a written observation.

Document provenance and permission for contributions. Never assume a mod archive grants redistribution rights. Confirm that your original contributions may be distributed under the [applicable licence](LICENSE.md), CC BY 4.0 for documentation and MIT for code. Flag any exceptions before submission.

For reliability findings use the [issue template](templates/issue.md) and [acceptance matrix](docs/reliability.md). Publish only sanitised observations and technical locators. Keep attribution separate from installed plugin lists.

## Choose a submission

[Technical discovery](.github/ISSUE_TEMPLATE/discovery.md) · [Correction](.github/ISSUE_TEMPLATE/correction.md) · [Design lesson](.github/ISSUE_TEMPLATE/design.md) · [Compatibility issue](.github/ISSUE_TEMPLATE/compatibility.md) · [Game update](.github/ISSUE_TEMPLATE/version.md) · [Profile](.github/ISSUE_TEMPLATE/profile.md)

Include the game version or explicit unknown, affected IDs, evidence location, [verification labels](docs/standards.md), compatibility, reproduction or test instructions and design rationale. Mark inapplicable fields with a reason. Proposals need a validation plan. Assumptions remain inferred or unknown. Provide a [feature brief](templates/feature.md) and [test record](templates/testing.md) where applicable.

## Maintainer review

1. Verify provenance and scoped approval before reviewing an implementation. Trace aliases, inherited checks and related recommendations. Match the build and reproduce the cited lookup independently. Separate the reported symptom from its attribution. Ask for stronger evidence or narrow the claim where necessary.
2. Check affected profiles, alternative implementations, rejected approaches and users of the same hook. Keep approvals within their stated scope.
3. Run the repository checks and inspect rendered Markdown, file provenance and the complete diff. Treat examples as untested until supported. Use the [pull request checklist](.github/pull_request_template.md).
4. Request revisions for ambiguous claims or missing rights. Leave the draft open for owner review. Issue templates are also usable as ordinary Markdown.

Run `python3 tools/validate.py` from the repository root with Python 3.9 or later. The [validator](tools/validate.py) uses the standard library and reads repository files only. Inspect any failure before submitting.
