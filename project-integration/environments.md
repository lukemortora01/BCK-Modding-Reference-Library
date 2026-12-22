# Using the library in other environments

These are manual workflows. No automatic instruction discovery, connector, write access or persistent memory is assumed. Agree on a revision and the target mod source before implementation.

| Environment | Minimal setup |
| --- | --- |
| ChatGPT | Connect the repository if available or supply the [source index](source-index.md) and requested pages. The [optional project instructions](chatgpt.md) are project-specific. |
| Codex | Make a read-only checkout accessible alongside the working mod. Point the task at the library's [AGENTS.md](../AGENTS.md) and name the editable repository explicitly. |
| Claude Code | Supply a short local project note pointing to the library checkout, current revision and relevant profiles. Request targeted file reads. |
| Cursor | Open the mod and the reference folder in the working context if available. Attach the relevant checklist and source files explicitly. |
| GitHub Copilot | Provide repository-relative paths and the selected pages in chat or the project's instruction mechanism. Confirm cross-repository access before assuming it. |
| Other assistants | Supply the [brief](../templates/feature.md), selected references and source extracts within the approved scope. Request evidence and remaining tests. |
| Traditional IDE or text editor | Search [quick choices](../index/quick.md), follow parent profiles and fill the [test record](../templates/testing.md) manually. |

When repository access fails, copy the smallest relevant set of pages with paths and revision. Do not upload game binaries or private logs to a public issue. Plugin permissions and local file permissions are independent.
