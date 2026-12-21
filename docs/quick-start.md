# Start using BCK-MRL

This unofficial library describes a specific snapshot of Burgie's Cozy Kitchen. You can use it with an assistant or read the same checklists yourself.

## 1. Open the right revision

Open [the repository](https://github.com/lukemortora01/BCK-Modding-Reference-Library). In the branch selector choose `investigation/phase-1-foundation` while [PR #2](https://github.com/lukemortora01/BCK-Modding-Reference-Library/pull/2) is under review. After merge use main once [state](../investigation/state.md) shows P12-01 or later. Compare your [game fingerprint](../compatibility/ARCH-0001.md). If it differs, flag the affected feature for rechecking.

## 2. Connect ChatGPT

1. In ChatGPT open Settings, then Plugins. Select GitHub or the plugin containing it, connect your account and follow the GitHub authorisation prompts. If a repository selector appears, include BCK-Modding-Reference-Library. Reading the library needs no push access.
2. In a chat ask “Read investigation/state.md on the investigation branch and report the checkpoint and game snapshot.” Expect P12-01 or a newer recorded checkpoint and check the branch. A reply based only on memory does not verify access.
3. If the repository is missing, check the account, repository permissions and workspace restrictions. If the connector cannot select the branch, provide the relevant files from a checkout at a known commit. A link alone may not grant access.

See [GitHub connection help](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt) for account-specific availability.

## 3. Update the project

Open the Burgie's Cozy Kitchen project. Choose the three-dot menu, then Project settings. Preserve existing working instructions and add the block from [ChatGPT instructions](../project-integration/chatgpt.md) to the instructions field. Resolve any obsolete branch pointers, save and start a new project chat. Keep the [source index](../project-integration/source-index.md) as a project source or paste its contents into a project note. See [Projects help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

Select Astra Medium or a lower tier manually for this project when available. Text instructions express a ceiling and cannot enforce a host setting. Only provide mod source you have permission to use.

## 4. Request a feature

- “Use BCK-MRL to add a cookable mushroom to my current mod. Show the inherited behaviours and ask only about unresolved choices.”
- “Give this book its own hooks and the tablet docking scale bounce. Keep its existing open action.”
- “Use the bun pickup sound on successful withdrawal. Check whether the native action already plays it.”
- “Compare the shelf at full, half and last stock against native design examples. Check earlier rejected layouts.”

Ordinary names are enough. For a manual review open [profiles](../profiles/README.md), choose the role and follow its parents plus [common checks](../profiles/common.md). Cooking inherits food handling. Add cutting only if needed. Compare [design checks](../design/Design-Principles.md) and [lessons](../design/Lessons-Learned.md) before deciding. Check [motion and sound](catalogue.md) by action and receiver. Ask for a list of untested behaviours.

## 5. Maintain and review

Developers using other tools can follow [environment guidance](../project-integration/environments.md). Use a separate branch for library changes. Search for an existing ID, select a [submission template](../CONTRIBUTING.md), cite the exact version and reproduce the finding. Run `python3 tools/validate.py` from the repository root with Python 3.9+ or `py -3 tools/validate.py` on Windows. Review the diff for privacy, rights, correct labels, compatibility and missing tests. Submit a draft PR for owner review.

After an update follow the [compatibility register](../compatibility/README.md). Retain prior evidence and retest affected behaviour. A passing documentation check cannot confirm gameplay.
