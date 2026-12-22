# Outstanding work

| Question | Next check | Impact |
| --- | --- | --- |
| Which release produced this snapshot? | Match the [hashes](../compatibility/ARCH-0001.md) to an installation with known release and Steam build metadata | Restrict all claims to the snapshot until matched |
| Can static findings be reproduced in another workspace? | Resolve the recorded assembly tokens with an available metadata reader. Compare owners, overloads and caller branches. | Inspection scripts were session-local. No external tool is required by the library |
| What is actually instantiated? | Confirm the build-index 1 scene name, remaining bindings, cross-theme object IDs and scene hierarchy with an asset reader or runtime trace | Resource keys and code paths are verified, selected [asset records](../docs/PHYS-0002.md) were inspected. Full scene wiring remains open |
| Which lifecycle operations overlap? | Trace startup ordering, season listener order, interrupted resets, held warehouse items, reloads and teardown | Method-local order cannot prove runtime order or counts |
| Are other builds or mod sets compatible? | Recheck hashes, obfuscated identifiers, concrete overrides and competing patches | Tokens and signatures cover one snapshot |
| Which loader is actually installed? | Compare local loader and Harmony hashes with the standalone framework package | Avoid assuming package compatibility |
| Are exact mod revisions available? | Match source and DLL versions. Seek project-owned Order Queue source | See [version comparisons](design-evidence.md). Source-to-binary equivalence remains open |
| What did prior reports establish? | Reproduce individual observations or locate primary evidence without publishing private material | Keep historical leads unverified |
| Which ordering rules apply? | Check the linked instructions against the target build and mode | [Native viewer parsing](../docs/LIVE-0001.md) is documented for one build. External instructions and live behaviour remain unverified |
| Can runtime checks be reproduced? | Establish a test environment, build, enabled mods and expected outcomes | No tested claims yet |

## Phase 3 checks still needed

- Measure released body friction, bounce and rolling on actual floors. No native player-slip response was established in the inspected paths.
- Verify compound trigger exits, interrupted pours, release into a converting receiver during a throw and the exact-zero splatter boundary. Compare held collision behaviour across themes.
- Check local collider sizes against live transforms. Verify counts, callback ordering and cleanup under repeated pickup, restock and replacement.
- Keep [profiles](../profiles/README.md) as proposed checklists and [design intent](../design/DESIGN-0001.md) inferred pending validation.


## Phase 4 checks still needed

- Record hand and visual child scale during actual withdrawals. Separate prefab or parent changes from a dedicated pickup tween. Measure competing grill punches and verify bell clip curves, speed and duration.
- Interrupt a return, carton transfer, sauce turn and delayed icon hide. Check callback counts and state after theme changes. Compare [test prompts](feedback.md).
- Resolve FreezerCreak use, unmatched resource names, collision source bindings and cleaning spatial settings. Trace runtime-selected IDs and mixer attenuation. Verify startup silence and loop replacement during fade.
- Compile and test both [helper candidates](../helpers/README.md) on the fingerprinted build before treating them as tested patterns.

## Phase 5 checks still needed

- Run the [onion acceptance test](../docs/ingredients.md) on the matching build. Compare raw and cooked returns, fresh food left on a stationary slot during customer change, cheese after fridge closure and two consecutive global resets.
- Measure cooking timing, smoke, extinguishing and smash interruption under turbo and extractor. Verify other kitchens and runtime collider sizes.
- Check alias collisions across languages, unsupported quantities, visible and remembered orders, Twitch queue changes, review text and actual rewards. An ingredient score is not proof of a currency award.
- Compare the four source packages against installed binaries and each other. Check custom loose food ageing in Fridge Expansion and locate any later banana order code.
- Before implementing a new ingredient, settle capacity, allowed returns, state carryover, raw order eligibility, odds, substitutes, count limits and penalties using the [profiles](../profiles/README.md). No new project convention is assumed.

## Phase 6 checks

- On the matching build test [visit transitions](../docs/CUST-0002.md) with and without a grab, closing the fence on approach, while waiting and during pickup. Log only state names and elapsed time.
- Compare explicit versus random skins with different DLC choices, day changes and a cached identity. Verify the lock stub and dedicated breed restrictions end to end. Check special outfit selection after resets.
- Exercise [commands](../docs/LIVE-0002.md) using synthetic inputs by role and language. Check badge precedence, repeat toggles, expiry, tied priority, interrupted service, bot fallback and reconnect history. Do not store messages or account identifiers.
- Test [patch overlaps](../docs/LIVE-0004.md) individually and together. Compare two penalties, native warnings, quantity icons, preview and served dish. Obtain matching Order Queue source if available. Check load order and interrupted bell sequences.
- Compare local and displayed stars, elapsed score, delayed errors and rank boundaries. Server sorting and live availability remain outside the inspected client evidence.

## Phase 7 checks

- Compare [panel ownership](../docs/UI-0003.md) with actual Escape priority, gamepad selection, OS focus loss, review interruption, active camera change and minimisation during dirty plugin edits. Check pause and cursor after two open/close cycles.
- On the matching build verify [Shared Mod Menu](../docs/UI-0007.md) source against the installed plugin. Exercise invalid drafts, concurrent edits, reset and cancel, save failures and actual consumer restart handling. Compile the proposed example before adoption.
- Check alternate language fonts, glyph fallback, accessibility, non-16:9 layouts, tooltip clipping and order icon teardown with multiple mods.
- For runtime validation compare [visual samples](../design/DESIGN-0002.md) in held, stocked and placed states across lighting changes. Check actual shader rendering, transparency sorting, outline overlap and silhouette at gameplay distance. Do not infer a universal corner radius, polygon budget or palette from this sample.

## Phase 8 checks

- Reproduce [the star callback](../docs/FIX-0002.md) on a matching baseline. Verify the intended star, count progression and unchanged review score before considering a separate repair.
- Identify which owner or event invalidates the icon and soda targets. Correlate the first failing property setter with an opt-in creation trace. Capture the disabled audio caller separately. Do not assume adjacent lines belong to the same operation.
- Compare More Stock 0.3.4 and 0.3.5 with per-instance and root counts. Check Fridge Expansion 0.5.6 and 0.5.7 interaction log volume and pending work at theme replacement. Test newer versions separately from H1.
- Confirm actual player-facing restart and menu routes, if available. Trace same-scene rebuild, same-name reload, quit and re-entry independently.
- Compile the [five examples](../helpers/README.md) against the matching references. Run [cases A–G](../docs/reliability.md) as applicable. Check retained memory and frame times with diagnostics off and on. Test patch combinations and exception restoration. All controlled runtime outcomes remain open.

## Phase 9 decisions and evidence

- Apply the [six approved project defaults](../design/Design-Decisions.md) within scope. Document any exception.
- Use the [project capture list](design-evidence.md) for missing iterations and outcomes. Prioritise jar and hook boundaries, peel support during absorption, bunch return sound, bat clearance, crowded icons and menu rollback.
- Run [profile checks](../profiles/README.md) with a native comparator. Capture build, mods, device, camera, mode, theme, frame rate, action, expected and actual result, repetitions and exceptions. Mark missing tests explicitly.

## Phase 10 review

- Leave capacity, freshness onset, recipe yield, heat stages, substitutions and penalties with the ingredient. Resolve receiver exclusivity, throw catches, hazard severity, skin access, command privileges and edit persistence per feature only when no counterpart or settled decision applies.
- Compile selected [templates](../helpers/README.md) against the mod's actual target and references. No C# compiler available for this checkpoint. Exercise ownership, collisions, repeated callbacks, partial failure and teardown in game. Confirm the [worked plans](../examples/requests.md) against the latest relevant source before implementation.

## Phase 11 handoff

- Keep [validation limits](validation.md) visible. Website publication remains outside this release.
- Follow [project setup](../docs/quick-start.md) in the intended host. Confirm actual model selection and a fresh read of v1.0.0 or later. Host integration, compilation, in-game tests and usage savings are unverified.
- Prioritise a known game release, a representative helper compile and [test record](../templates/testing.md) for pickup, docking and theme replacement before promoting any runtime claims.

## Phase 12 limits

- Review [source integrity](source-integrity.md) when applying older notes or accepting new material. Identify the eligible origin independently. Withhold uncertain claims. No investigation of permanently excluded material is pending or permitted.
- The [onion comparison](../design/LESSON-0015.md) is a proposed gameplay check based on static evidence. If validated later, record the game build, other mods, actual served ID and separate failure outcomes.

## Phase 13 visual checks

- Capture the service view and actual FOV under two kitchens. Compare [static studies](../modelling/workflow.md) with live light, colour space, outfit tint, alpha, outline and r548 label pass order.
- Verify moving eye and accessory parents, runtime mesh readability, clothing clearance and cleanup through turns, expression swaps, restart and replacement. No candidate mod was changed or tested.
- A full mane and combined hoodie remain proposals. Verify fit on the intended base. Original authoring modifiers, artistic intent and build portability remain unknown.
- Owner decision if desired: adopt matched private comparison views and explicit protection of approved geometry as enduring project defaults. Until then these are Phase 13 workflow recommendations. No universal polygon or colour limits.
