# Shared vocabulary

Use ordinary words. Search this page for the action, then follow its reference for parameters and exceptions. [All descriptive names and aliases](README.md) include profiles, lessons and helper patterns. [Quick choices](quick.md) cover ambiguous requests.

| Say or search | Reference and descriptive name | Meaning in play |
| --- | --- | --- |
| island, welded position, radial band | [MODEL-0001](../modelling/MODEL-0001.md) | A connected region, a shared coordinate and a cross-section. None implies a separate GameObject. |
| socket, pivot, expression slot | [MODEL-0002](../modelling/MODEL-0002.md) | Attachment location, centre of rotation and mesh selected for a reaction. |
| crest, mane, antler | [MODEL-0003](../modelling/MODEL-0003.md) | Compare the silhouette and moving parent before borrowing a shape. |
| atlas, material slot, tint | [MODEL-0005](../modelling/MODEL-0005.md) | UVs select texture regions. A renderer assigns materials that may multiply the sampled colour. |
| bun pickup, onion pickup, sack placement, docking sound | [SFX-0002 — Which interaction plays which sound](../docs/SFX-0002.md) | Choose by receiver and direction. Hanger, storage and metal pairs differ. |
| change skin, choose breed | [CUST-0005 — Identity, skin commands and special breeds](../docs/CUST-0005.md) | Identity and command eligibility differ from random pool selection. |
| chat command, twitch command | [LIVE-0002 — Stream messages and native command routing](../docs/LIVE-0002.md) | Route a command within mode and rank gates before acting. |
| chop on board, cut into slices | [ING-0002 — Cutting board admission and outputs](../docs/ING-0002.md) | Playable output and decorative pieces have different jobs. |
| clean mess, splatter, slipping | [PHYS-0003 — Impact mess, cleaning and disposal](../docs/PHYS-0003.md) | A visible stain alone does not prove a slip trigger. |
| close on minimise, escape menu | [UI-0003 — Panel ownership, Escape and window changes](../docs/UI-0003.md) | Panel ownership includes selection and pause state. |
| customer complaint, lose a star | [CUST-0003 — Satisfaction, complaints and review finalisation](../docs/CUST-0003.md) | A reaction does not automatically establish a scoring change. |
| docking scale bounce, onion sack bounce | [ANIM-0002 — Tablet docking and onion sack landing](../docs/ANIM-0002.md) | Tablet and sack align before an item pulse. They use different sounds. |
| freshness, stale food | [STOCK-0002 — Customer freshness and fridge staleness](../docs/STOCK-0002.md) | Track customer freshness separately from refrigerated state and preparation. |
| grill it, cook levels, burn food | [ING-0003 — Grill and pan cooking thresholds](../docs/ING-0003.md) | Track the active stage and threshold separately from appearance. |
| held hitbox, throw it, collision grace | [PHYS-0001 — Held physics, collision grace and throwing](../docs/PHYS-0001.md) | Contact while carried differs from release placement and later impulse. |
| hover outline, aim at it, click priority | [OBJ-0001 — Aim, hover and input priority](../docs/OBJ-0001.md) | The selection ray determines what answers. A visible outline alone supplies no action. |
| ingredient placement bounce, stack bounce, chopping bounce | [ANIM-0005 — Chopping and dish placement](../docs/ANIM-0005.md) | Dish insertion pulses the stack parent. Chopping returns individual outputs. |
| live setting, apply immediately | [UI-0006 — Native options, defaults and persistence](../docs/UI-0006.md) | A native option can change immediately. Check when persistence occurs. |
| missing topping, extra portions, wrong doneness | [ING-0005 — Required, avoided and incorrectly cooked food](../docs/ING-0005.md) | Presence checks, family counts and preparation checks differ by food. |
| more stock, refill shelf, unlimited supply | [STOCK-0001 — Capacity, depletion and refill order](../docs/STOCK-0001.md) | Capacity uses slots. Finite withdrawal and refill traverse them in opposite directions. |
| patty placement, grill bounce | [ANIM-0004 — Grill landing and cook-state changes](../docs/ANIM-0004.md) | The grill converts input and animates slot displays. Avoid adding an extra punch. |
| pick it up, hand pose, put it down | [OBJ-0002 — Pickup, hold pose and release](../docs/OBJ-0002.md) | Taking changes ownership. Resting rotation and grip rotation can differ. |
| pickup scale grow, return shrink, stock bounce | [ANIM-0003 — Stock withdrawal, restoration and container punch](../docs/ANIM-0003.md) | Timed slot restoration returns to a cached pose. Generic growth on take is unverified. |
| play a sound, local sound, global sound | [SFX-0001 — Audio lookup and playback](../docs/SFX-0001.md) | Choose the playback route and check channel readiness before requesting a clip. |
| positional bounce, blocked movement | [ANIM-0010 — Button press, hover and positional rejection](../docs/ANIM-0010.md) | The blocked fence moves in position. Use a scale reference for a settled item. |
| put it back, return to stock | [OBJ-0004 — Stock pickup, return and bulk transfer](../docs/OBJ-0004.md) | Check admission and available supply slots. A whole onion can return where a sliced one cannot. |
| register food, add topping | [ING-0001 — Ingredient identity and topping registration](../docs/ING-0001.md) | Physical, stack and order representations need consistent identity. |
| repeat order, queue order, who is next | [LIVE-0003 — Viewer order pool, expiry and repeat policy](../docs/LIVE-0003.md) | Rank and eligibility matter before any final tie rule. |
| scale bounce, landing pulse, item punch | [ANIM-0001 — Item scale punch and tween conventions](../docs/ANIM-0001.md) | Scale changes briefly. A receiver punch can have a different amplitude from the item punch. |
| seasonal skin, random appearance | [CUST-0006 — Seasonal eligibility, body meshes and avatars](../docs/CUST-0006.md) | Kitchen, admitted seasons and time affect the candidate pool. |
| shared mod menu, cancel edits, conditional setting | [UI-0007 — Shared Mod Menu registration and draft lifecycle](../docs/UI-0007.md) | A mod draft can stage changes. Discarding a draft differs from cancelling a prompt. |
| show quantity, flame icon, order row | [UI-0001 — Order icons, quantities and remembered rows](../docs/UI-0001.md) | Count, preparation and avoidance may all need independent space. |
| snap into place, return to holder, dock the tablet | [OBJ-0003 — Area priority, counter docking and tablet use](../docs/OBJ-0003.md) | A valid receiver takes ownership. Recent eligible overlaps can win over a closer receiver. |
| spawn growth, pop into existence | [ANIM-0007 — Spawn growth, throw motion and sauce rotation](../docs/ANIM-0007.md) | A spawner grows a new item from zero. This does not establish stock pickup growth. |
| special customer, special outfit | [CUST-0007 — Special outfit selection and gameplay exceptions](../docs/CUST-0007.md) | A gameplay role can alter rules beyond appearance. |
| stop animation, cancel tween | [ARCH-0010 — Tween cancellation, completion and ownership](../docs/ARCH-0010.md) | Killing with completion can run callbacks. Track the owned root. |
| theme change, restart game, stale object | [ARCH-0009 — Object lifetime and replacement boundaries](../docs/ARCH-0009.md) | A new kitchen can invalidate objects without a new scene. |

**Reading a profile.** A role is the thing being built or acted on. Inheritance adds mandatory checks. A variant chooses one behaviour for the same action. A related reference offers evidence or an extension. An owner is the code responsible for committing a change and cleaning it up. A cue is one visible or audible response. A working example is evidence for its documented scope only.
