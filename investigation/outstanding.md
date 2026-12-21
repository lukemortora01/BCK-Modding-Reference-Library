# Outstanding work

| Question | Next check | Impact |
| --- | --- | --- |
| Which release produced this snapshot? | Match the [hashes](../compatibility/ARCH-0001.md) to an installation with known release and Steam build metadata | Restrict all claims to the snapshot until matched |
| What inspection tools are available next session? | Check for existing managed metadata and Unity asset readers. Request approval for any new dependency | Member signatures and prefab paths remain unknown |
| Which loader is actually installed? | Compare local loader and Harmony hashes with the standalone and example packages | Avoid assuming package compatibility |
| Are exact mod revisions available? | Match source and DLL versions. Seek Order Queue source and any available original example sources | No source claims from binaries alone |
| What did prior reports establish? | Reproduce individual observations or locate primary evidence without publishing private material | Keep historical leads unverified |
| Which ordering rules apply? | Check the linked instructions against the target build and mode | No command semantics documented yet |
| Can runtime checks be reproduced? | Establish a test environment, build, enabled mods and expected outcomes | No tested claims yet |

Owner decisions pending are review of the draft before any merge and [licensing scope](../docs/licensing.md). No dependency change is proposed in Phase 1.
