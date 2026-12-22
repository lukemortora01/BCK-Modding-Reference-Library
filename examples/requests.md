# Seven short requests

Illustrative plans for BCK-80c15acf. No mod edits or tests are implied. Follow [common checks](../profiles/common.md) once per feature. The numbers below link directly to the pages an agent would retrieve.

## Add an orderable salad leaf from a finite shelf

Use [topping](../profiles/PROFILE-0010.md) → standard ingredient. Add [shelf](../profiles/PROFILE-0020.md), [holdable](../profiles/PROFILE-0001.md), [stack](../profiles/PROFILE-0005.md) and [icon](../profiles/PROFILE-0016.md). Map [identity](../docs/ING-0001.md) to supply, held and dish states. Preserve outline, freshness, feedback and disposal. No chopping or cooking implied. Settle capacity, returns and random versus viewer availability if unknown. Take the last leaf, attempt a full return, serve missing and correct orders and compare the next customer.

## Let that leaf grill before serving

Add [cookable](../profiles/PROFILE-0009.md) to the existing food role. Use [grill conversion](../docs/ANIM-0004.md) once. Assign thresholds, feedback and withdrawal state to one heat owner. Clarify acceptable doneness and raw orders. Trace early removal, reheat, burnt disposal and reset with smoke active. Verify the dish and icon use the intended state.

## Give the book its own hooks

[Dockable](../profiles/PROFILE-0003.md) inherits grip, interaction and presentation. Add [physical UI](../profiles/PROFILE-0017.md) only if the book opens. Apply [exclusive attachment](../design/LESSON-0003.md) before alignment. Preserve normal withdrawal. Test an edge release, unrelated counter, occupied dock and immediate pickup. Do not ask whether shared counters are allowed when the request already specifies exclusive hooks.

## Make a successful onion take sound like a bun pickup

Locate [receiver pairs](../docs/SFX-0002.md) first. Both native stock paths already request GetFromStorage. If forwarded normally, add no playback. For a silent custom take, request the cue once after success using [guarded playback](../helpers/HELPER-0002.md). Empty, rejected and disabled-source cases stay silent. Verify placement still uses its own cue.

## Give a new topping the native placement bounce

Use [dish placement](../docs/ANIM-0005.md) and [feedback checks](../design/Animation-Standards.md). Inspect the content parent first. Native insertion already pulses the stack. For a custom stack with no equivalent effect, adapt [owned punch](../helpers/HELPER-0001.md) on its visual root only. Avoid moving the grip or re-inserting food. Reject placement, insert twice quickly and reset mid-pulse. Verify counts and final scale.

## Have a customer react once to a bell press

Use [visit interaction](../profiles/PROFILE-0011.md) with [bell reactions](../docs/CUST-0004.md). Observe the accepted action and bind to the active visit. Keep scoring unchanged unless requested. Suppress repeats for that visit, release on departure and check a second customer. Compare manual and chat triggers if both are in scope. Verify cancellation cannot penalise the next customer.

## Add a settings page for the bell

[Configuration](../profiles/PROFILE-0015.md) inherits controls. Reuse the existing [host draft model](../docs/UI-0007.md) where installed. Add [menu ownership](../profiles/PROFILE-0013.md) only for a standalone panel. Bind existing keys, group controls, derive child visibility from pending values and preserve disabled explanations. Keep known defaults. Verify toggle sound, controller navigation, reset then cancel, save then reopen and one response after rebuild.

## Short modelling requests

- “Make the horns rounder.” [PROFILE-0024](../profiles/PROFILE-0024.md) inherits [PROFILE-0023](../profiles/PROFILE-0023.md). Compare r466 and r440 in [MODEL-0001](../modelling/MODEL-0001.md). Keep the root and existing bend. Render a shorter terminal point against the baseline. Check hat clearance before touching other features.
- “Add a hoodie.” Compare [r474 and r905](../modelling/MODEL-0004.md). Use the accepted hood position if known. Otherwise offer a lowered hood for ear clearance or a fitted raised hood with a separate head parent. Check the collar during a turn.
- “Create a new customer.” Start with [PROFILE-0021](../profiles/PROFILE-0021.md), then fit [head and eyes](../modelling/MODEL-0002.md). Use all six expression slots. Test registration separately from appearance.

[Seven prompt starters](../modelling/workflow.md) cover food, props, refinement and review too.
