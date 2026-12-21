# Outstanding work

| Question | Next check | Impact |
| --- | --- | --- |
| Which release produced this snapshot? | Match the [hashes](../compatibility/ARCH-0001.md) to an installation with known release and Steam build metadata | Restrict all claims to the snapshot until matched |
| Can static findings be reproduced in another workspace? | Resolve the recorded assembly tokens with an available metadata reader. Compare owners, overloads and caller branches. | Inspection scripts were session-local. No external tool is required by the library |
| What is actually instantiated? | Confirm the build-index 1 scene name, remaining bindings, cross-theme object IDs and scene hierarchy with an asset reader or runtime trace | Resource keys and code paths are verified, selected [asset records](../docs/PHYS-0002.md) were inspected. Full scene wiring remains open |
| Which lifecycle operations overlap? | Trace startup ordering, season listener order, interrupted resets, held warehouse items, reloads and teardown | Method-local order cannot prove runtime order or counts |
| Are other builds or mod sets compatible? | Recheck hashes, obfuscated identifiers, concrete overrides and competing patches | Tokens and signatures cover one snapshot |
| Which loader is actually installed? | Compare local loader and Harmony hashes with the standalone and example packages | Avoid assuming package compatibility |
| Are exact mod revisions available? | Match source and DLL versions. Seek Order Queue source and any available original example sources | Three packages checked for selected declarations only |
| What did prior reports establish? | Reproduce individual observations or locate primary evidence without publishing private material | Keep historical leads unverified |
| Which ordering rules apply? | Check the linked instructions against the target build and mode | No command semantics documented yet |
| Can runtime checks be reproduced? | Establish a test environment, build, enabled mods and expected outcomes | No tested claims yet |

## Phase 3 checks still needed

- Measure released body friction, bounce and rolling on actual floors. No native player-slip response was established in the inspected paths.
- Verify compound trigger exits, interrupted pours, release into a converting receiver during a throw and the exact-zero splatter boundary. Compare held collision behaviour across themes.
- Check local collider sizes against live transforms. Verify counts, callback ordering and cleanup under repeated pickup, restock and replacement.
- Keep [profiles](../profiles/README.md) preliminary and [design intent](../design/DESIGN-0001.md) inferred pending validation.

Owner decisions pending are review of the draft before any merge and [licensing scope](../docs/licensing.md). No dependency change is proposed in Phase 1.

## Phase 4 checks still needed

- Record hand and visual child scale during actual withdrawals. Separate prefab or parent changes from a dedicated pickup tween. Measure competing grill punches and verify bell clip curves, speed and duration.
- Interrupt a return, carton transfer, sauce turn and delayed icon hide. Check callback counts and state after theme changes. Compare [test prompts](feedback.md).
- Resolve FreezerCreak use, unmatched resource names, collision source bindings and cleaning spatial settings. Trace runtime-selected IDs and mixer attenuation. Verify startup silence and loop replacement during fade.
- Compile and test both [helper candidates](../helpers/README.md) on the fingerprinted build before treating them as tested patterns.
