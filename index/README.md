# Master index

[Quick choices](quick.md) · [Glossary](glossary.md) · [Profiles](../profiles/README.md) · [Searchable records](references.json) · [Inheritance](profiles.json)

| ID | Reference | Aliases | Evidence |
| --- | --- | --- | --- |
| ARCH-0001 | [Game data and loader fingerprints](../compatibility/ARCH-0001.md) | build identity, assembly hashes, Assembly-CSharp.dll, Unity version, BepInEx, 0Harmony.dll | native (metadata only) |
| ARCH-0002 | [Startup and persistent services](../docs/ARCH-0002.md) | boot, loading scene, input, Steam, save, scene activation | native, proposed |
| ARCH-0003 | [Mode, pause and service callbacks](../docs/ARCH-0003.md) | gamemode, window, timer, livestream, customer, cursor | native, proposed |
| ARCH-0004 | [Kitchen season replacement](../docs/ARCH-0004.md) | theme, DLC, kitchen change, season detector | native, proposed |
| ARCH-0005 | [Item ownership and interaction contracts](../docs/ARCH-0005.md) | grab, hand, area, destroy, admission, inheritance | native, proposed |
| ARCH-0006 | [Restock and warehouse lifecycle](../docs/ARCH-0006.md) | storeroom, door, reset, respawn, refill, kitchen | native, proposed |
| ARCH-0007 | [Resource caches and utility methods](../docs/ARCH-0007.md) | prefab lookup, Resources.LoadAll, asset path, layer, scriptable | native, proposed |
| ARCH-0008 | [Harmony patch selection](../docs/ARCH-0008.md) | hooks, patch points, postfix, overload, obfuscation | native, mod-source, proposed |
| DESIGN-0001 | [Interaction observations for Phase 9](../design/DESIGN-0001.md) | forgiving input, selection priority, snapping, physical realism | native, inferred, proposed |
| OBJ-0001 | [Aim, hover and input priority](../docs/OBJ-0001.md) | raycast, left click, right click, outline, reticle, aim assist, hover outline, aim at it, click priority | native, proposed |
| OBJ-0002 | [Pickup, hold pose and release](../docs/OBJ-0002.md) | click to grab, hand offset, rotation, held scale, release frame, pick it up, hand pose, put it down | native, proposed |
| OBJ-0003 | [Area priority, counter docking and tablet use](../docs/OBJ-0003.md) | placement, snap, undock, return area, tablet, shop, snap into place, return to holder, dock the tablet | native, proposed |
| OBJ-0004 | [Stock pickup, return and bulk transfer](../docs/OBJ-0004.md) | stock container, cardbox, refill, fridge, ingredient return, put it back, return to stock | native, proposed |
| OBJ-0005 | [Grill conversion and dish stacking](../docs/OBJ-0005.md) | stack height, ingredient pickup, grill, dish collider, topping | native, proposed |
| OBJ-0006 | [Held actions and pickup exceptions](../docs/OBJ-0006.md) | sauce bottle, bell, cutting board, headphones, secondary behaviour | native, proposed |
| PHYS-0001 | [Held physics, collision grace and throwing](../docs/PHYS-0001.md) | spring joint, mass, linear damping, throw impulse, snap before throw, held hitbox, throw it, collision grace | native, proposed |
| PHYS-0002 | [Layer filtering, collider shapes and surface materials](../docs/PHYS-0002.md) | collision matrix, mesh collider, trigger, friction, bounce, rolling | native, proposed |
| PHYS-0003 | [Impact mess, cleaning and disposal](../docs/PHYS-0003.md) | splatter, slipping, paper sheet, floor hazard, trash, tomato, clean mess | native, proposed |
| PHYS-0004 | [Projectile bounce and sticking](../docs/PHYS-0004.md) | crossbow bolt, collision exception, rolling, projectile | native, proposed |
| PROFILE-0001 | [Holdable object](../profiles/PROFILE-0001.md) | pickup, hand pose, grab item | proposed |
| PROFILE-0002 | [Interactive object](../profiles/PROFILE-0002.md) | hover, right click, click object | proposed |
| PROFILE-0003 | [Dockable object](../profiles/PROFILE-0003.md) | dock, snap, undock, snap back to holder, new dockable object | proposed |
| PROFILE-0004 | [Throwable object](../profiles/PROFILE-0004.md) | impulse, bounce, throw to return | proposed |
| PROFILE-0005 | [Stackable object](../profiles/PROFILE-0005.md) | content, height, stack layers | proposed |
| PROFILE-0006 | [Ingredient container](../profiles/PROFILE-0006.md) | stock, refill, sauce, ingredient dispenser | proposed |
| PROFILE-0007 | [Floor hazard](../profiles/PROFILE-0007.md) | spill, slip, cleanup, slip hazard | proposed |
| ANIM-0001 | [Item scale punch and tween conventions](../docs/ANIM-0001.md) | scale bounce, PunchAnim, elasticity, native helper, landing pulse, item punch | native, proposed |
| ANIM-0002 | [Tablet docking and onion sack landing](../docs/ANIM-0002.md) | dock scale bounce, shop tablet return, onion sack bounce, undock, docking scale bounce, native docking scale bounce | native, proposed |
| ANIM-0003 | [Stock withdrawal, restoration and container punch](../docs/ANIM-0003.md) | pickup scale grow, return shrink, stock bounce, onion pickup, bun pickup | native, proposed |
| ANIM-0004 | [Grill landing and cook-state changes](../docs/ANIM-0004.md) | patty placement, grill scale bounce, cooking, burning, grill bounce | native, proposed |
| ANIM-0005 | [Chopping and dish placement](../docs/ANIM-0005.md) | cutting board, back pieces, ingredient placement bounce, stack punch, stack bounce, chopping bounce | native, proposed |
| ANIM-0006 | [Cardbox opening and arcing refill](../docs/ANIM-0006.md) | stock transfer, onion sack interaction, bulk refill, lid rotation | native, proposed |
| ANIM-0007 | [Spawn growth, throw motion and sauce rotation](../docs/ANIM-0007.md) | grow from zero, throw animation, sauce pour, return arc, spawn growth, pop into existence | native, proposed |
| ANIM-0008 | [Shop, options and restock overlays](../docs/ANIM-0008.md) | menu open, menu close, shop tablet UI, restock screen, panel slide | native, proposed |
| ANIM-0009 | [Ingredient icon appearance and delayed hide](../docs/ANIM-0009.md) | ingredient display, quantity icon, popSeq, Hide(false), FEGAGKGPNJL | native, inferred, proposed |
| ANIM-0010 | [Button press, hover and positional rejection](../docs/ANIM-0010.md) | click pulse, tickbox, slider, hover growth, positional bounce, fence, blocked movement | native, proposed |
| ANIM-0011 | [Customer expressions and bell animation](../docs/ANIM-0011.md) | happy, angry, disappointed, BellPlayingAnim | native, proposed |
| ANIM-0012 | [Splatter growth, paper crumple and disposal](../docs/ANIM-0012.md) | mess appearance, cleaning, paper punch, trash shrink | native, proposed |
| SFX-0001 | [Audio lookup and playback](../docs/SFX-0001.md) | SoundId, pitch, volume, spatial audio, loop stop, startup silence, play a sound, local sound, global sound | native, proposed |
| SFX-0002 | [Which interaction plays which sound](../docs/SFX-0002.md) | bun pickup, onion pickup, onion sack, tablet dock, drop, cleaning song, tickbox, sack placement, docking sound, bun pickup sound, native bun pickup sound | native, proposed |
| SFX-0003 | [Bell, cooking, fire and switches](../docs/SFX-0003.md) | Bell, Cleaning, PotBoil, PanFry, PanFryLoud, PanFrySoft, PanFireStart, PanFireLoop, PanFireStop, Fireball, StoveOn, StoveOff, SwitchOn, SwitchOff | native, proposed |
| SFX-0004 | [Storage, surfaces and chopping](../docs/SFX-0004.md) | GetFromWoodCounter, PutOnMetalCounter, GetFromMetalCounter, PutOnStorage, GetFromStorage, PutOnFryingPan, GetFromFryingPan, CookState, TapWater, PutOnDishrack, GetFromDishrack, CuttingBoard | native, proposed |
| SFX-0005 | [Doors, fence, coins, trash and sauce](../docs/SFX-0005.md) | FreezerOpen, FreezerClose, FreezerCreak, FenceOpen, FenceClose, FenceTryOpen, CoinGetSmall, CoinGetMid, CoinGetBig, CoinPutSmall, CoinPutMid, TrashUse, TrashOpen, TrashClose, SplashSauce | native, proposed |
| SFX-0006 | [Customers, interface controls and seasons](../docs/SFX-0006.md) | CustomerHappy, CustomerDisappoint, CustomerAngry, CustomerTalk, CustomerLeave, UIClick, ToggleSnap, UIToggleOff, UIClickSelectable, UISliderTick, UITwitchConnected, UITwitchError, HeadHit, WolfHowl, ChristmasBells, DungeonGrowl | native, proposed |
| SFX-0007 | [Drinks, throws, options and shop](../docs/SFX-0007.md) | DrinkPour, DrinkSuddenlyStopped, DrinkKick, DrinkStretch, DrinkDoorOpen, DrinkDoorClose, SoftWhoosh, UICameraSwitch, UIOptionsOn, UIOptionsOff, TabletOn, TabletOff, TabletForward, TabletBack, TabletError, TabletHover | native, proposed |
| SFX-0008 | [Popups, dialogue, cleaning and warehouse](../docs/SFX-0008.md) | PopOn, PopOff, TypingEnd, TextScroll, PaperAbsorb, SauceSplat, ResetBoxBreak, ResetBoxPunch, OpenDoorWarehouse, WhooshDoorWarehouse, CloseDoorWarehouse, FreezerSlideDoorOpen, FreezerSlideDoorClose, DrawerOpen, DrawerClose | native, proposed |
| SFX-0009 | [Collectibles, dungeon and crossbow](../docs/SFX-0009.md) | CardOnAlbum, AlbumOpen, AlbumClose, AlbumPage, BoosterOpen, PopClick, WiltCheese, SplashDungeonRiver, DarkKnightVoice, DarkKnightMove, SeasonSwitcherNormal, SeasonSwitcherHalloween, SeasonSwitcherDungeonOn, SeasonSwitcherDungeonOff, ArrowBounce, ArrowStick, CrossbowShoot | native, proposed |
| HELPER-0001 | [Cancellable visual punch](../helpers/HELPER-0001.md) | owned tween, scale reset, repeat landing | proposed |
| HELPER-0002 | [Guarded storage sound](../helpers/HELPER-0002.md) | safe audio, pickup sound, active source | proposed |
| ING-0001 | [Ingredient identity and topping registration](../docs/ING-0001.md) | ItemId, prefab registration, height, ItemCategories, register food, add topping | native, proposed |
| ING-0002 | [Cutting board admission and outputs](../docs/ING-0002.md) | chopping, bun top blocker, sliced vegetables, prepared cheese, chop on board, cut into slices | native, proposed |
| ING-0003 | [Grill and pan cooking thresholds](../docs/ING-0003.md) | patty doneness, caramelized onion, smash, smoke, fire, extractor, turbo, grill it, cook levels, burn food | native, proposed |
| ING-0004 | [Burger admission, quantities and dispensed sauces](../docs/ING-0004.md) | burger assembly, duplicate cap, double cheese, sauce blend, ready to serve | native, proposed |
| ING-0005 | [Required, avoided and incorrectly cooked food](../docs/ING-0005.md) | OrderEvaluator, double cheese, missing topping, raw vs burnt, extra ingredient, extra portions, wrong doneness | native, proposed |
| ING-0006 | [Complaints and star deductions](../docs/ING-0006.md) | rating, delivery fail, fire warning, critic, rider, penalty | native, proposed |
| ING-0007 | [Random ingredient requests and filtering](../docs/ING-0007.md) | random burger, probabilities, unlocks, avoid list, salad | native, proposed |
| ING-0008 | [Ingredient mod implementation comparisons](../docs/ING-0008.md) | Fridge Expansion, Bananas4Burgies, More Stock, Bigger Burgies, pickle jar, egg, bacon, Fridge Expansion fried eggs | mod-source, proposed |
| LIVE-0001 | [Viewer text to ingredient lists](../docs/LIVE-0001.md) | livestream, Twitch, ChatCommandKeys, viewer order, negation, raw request | native, proposed |
| PROFILE-0008 | [Stocked and choppable ingredient](../profiles/PROFILE-0008.md) | new ingredient checklist, whole food, cut portions, held transform, choppable ingredient | proposed |
| PROFILE-0009 | [Cookable and multi-stage ingredient](../profiles/PROFILE-0009.md) | custom grill, burn, heat carryover, cooking states, cookable ingredient, new cookable ingredient | proposed |
| PROFILE-0010 | [Orderable burger topping or dispenser](../profiles/PROFILE-0010.md) | order integration, random customer, raw variants, complaint text, review recap, burger topping | proposed |
| STOCK-0001 | [Capacity, depletion and refill order](../docs/STOCK-0001.md) | stock capacity, finite slots, unlimited cheese, reverse refill, more stock, refill shelf, unlimited supply | native, proposed |
| STOCK-0002 | [Customer freshness and fridge staleness](../docs/STOCK-0002.md) | old food, unfresh, dirty, cheese wilt, fridge timer, freshness, stale food | native, proposed |
| UI-0001 | [Order icons, quantities and remembered rows](../docs/UI-0001.md) | ingredient sprite, fire icon, doubleIcon, display slots, lastOrder, show quantity, flame icon, order row | native, proposed |
| CUST-0001 | [Customer generation and mode gates](../docs/CUST-0001.md) | spawn, bots, fence, timer, salad odds, timeout | native, proposed |
| CUST-0002 | [Arrival, waiting, handoff and departure](../docs/CUST-0002.md) | CustomerState, LeaveCounter, counter dish, despawn, customer callback | native, proposed |
| CUST-0003 | [Satisfaction, complaints and review finalisation](../docs/CUST-0003.md) | stars, customer mood, critical fail, complaint timing, tip, customer complaint, lose a star | native, proposed |
| LIVE-0002 | [Stream messages and native command routing](../docs/LIVE-0002.md) | Twitch, ViewerRank, subscriber, cancelburgie, chat callback, chat command, twitch command | native, proposed |
| LIVE-0003 | [Viewer order pool, expiry and repeat policy](../docs/LIVE-0003.md) | queue, bits priority, repeat orders, subscriber only, bot fallback, repeat order, queue order, who is next | native, proposed |
| CUST-0004 | [Bell, songs and customer reactions](../docs/CUST-0004.md) | bell spam, bell2, bellsong, BadKid, head hit | native, proposed |
| CUST-0005 | [Identity, skin commands and special breeds](../docs/CUST-0005.md) | subscriber skin, breed cache, unique streamer skins, gender, skin selection, change skin, choose breed | native, proposed |
| CUST-0006 | [Seasonal eligibility, body meshes and avatars](../docs/CUST-0006.md) | Panda, Reindeer, Skeleton, customer models, daytime, new skins, seasonal skin, random appearance | native, proposed |
| CUST-0007 | [Special outfit selection and gameplay exceptions](../docs/CUST-0007.md) | Critic, Rider, Vampire, Hood, BurgerLover, BadKid, Pirate, Hero, special customer, special outfit | native, proposed |
| UI-0002 | [Review score and leaderboard display](../docs/UI-0002.md) | star rating, monitor, rank, top six, time deduction, score upload | native, proposed |
| LIVE-0004 | [Harmony overlaps across customer and order mods](../docs/LIVE-0004.md) | Order Queue, Bigger Burgies, Customer Catalogue, Customer Skin Tweaks, Bell Tweaks, Fridge Expansion, Bananas4Burgies | mod-source, proposed |
| PROFILE-0011 | [Customer interaction and penalty checklist](../profiles/PROFILE-0011.md) | custom complaint, witness, rating penalty, customer skin, customer interaction | proposed |
| PROFILE-0012 | [Viewer orders and ingredient extensions](../profiles/PROFILE-0012.md) | additional ingredients, custom command, queue preview, quantity, Harmony compatibility, viewer order | proposed |
| UI-0003 | [Panel ownership, Escape and window changes](../docs/UI-0003.md) | menu close, minimize, minimise, pause, focus, slider drawer, close on minimise, escape menu | native, proposed |
| UI-0004 | [Shop navigation, selection and item detail](../docs/UI-0004.md) | shop tablet, gamepad, price tag, tooltip placement, purchase | native, proposed |
| UI-0005 | [Buttons, hover, tooltips and slider feedback](../docs/UI-0005.md) | ScaleOnHover, SliderHandleDot, TooltipHandler, tickbox, selection | native, proposed |
| UI-0006 | [Native options, defaults and persistence](../docs/UI-0006.md) | configuration, PlayerPrefs, reset controls, categories, VSync, toggle, live setting, apply immediately | native, proposed |
| UI-0007 | [Shared Mod Menu registration and draft lifecycle](../docs/UI-0007.md) | BurgiesModMenu, conditional visibility, reset, cancel, Done, restart, BepInEx, shared mod menu, cancel edits, conditional setting | mod-source, proposed |
| UI-0008 | [Layout, typography and mode colours](../docs/UI-0008.md) | palette, TMP, font, spacing, grid, CanvasScaler, panel width | native, observed, proposed |
| UI-0009 | [Customer panels, status banners and chat slots](../docs/UI-0009.md) | order monitor, waiting, customer information, chat display, stars | native, observed, proposed |
| DESIGN-0002 | [Material, geometry and lighting observations for Phase 9](../design/DESIGN-0002.md) | Standard shader, rounded corners, transparency, stock arrangement, packaging, outline, lighting | native, inferred, proposed |
| PROFILE-0013 | [Native-style menu](../profiles/PROFILE-0013.md) | drawer, modal, panel animation, menu and interface | proposed |
| PROFILE-0014 | [Interactive interface](../profiles/PROFILE-0014.md) | keyboard, gamepad, hover, tooltip, interactive controls | proposed |
| PROFILE-0015 | [Configuration panel](../profiles/PROFILE-0015.md) | plugin settings, conditional controls, draft save, mod configuration | proposed |
| PROFILE-0016 | [Ingredient icon integration](../profiles/PROFILE-0016.md) | order tile, badge, quantity, remembered order, ingredient icon | proposed |
| PROFILE-0017 | [Physical object opening a UI](../profiles/PROFILE-0017.md) | shop tablet, book, right-click, dock, open book | proposed |
| PROFILE-0018 | [Native-style physical presentation](../profiles/PROFILE-0018.md) | prop design, scale, packaging, translucency, native-style object presentation | proposed |
| FIX-0001 | [Late ingredient hide callback](../docs/FIX-0001.md) | Hide(false), FEGAGKGPNJL, destroyed order icon, popSeq | observed, native, mod-source, inferred, proposed |
| FIX-0002 | [Star punch indexes beyond the array](../docs/FIX-0002.md) | AALMDJKBLGO, MenuFailureDisplayer, IndexOutOfRangeException, review star | observed, native, proposed |
| FIX-0003 | [Soda stream completion loses its target](../docs/FIX-0003.md) | SodaMachine, MCDACLJIBIF, stream shutdown, DOScaleY | observed, native, proposed |
| FIX-0004 | [Tween targets missing during startup or update](../docs/FIX-0004.md) | DOTween Safe Mode, DOLocalRotate, DOFade, DOScale, missing target | observed, inferred, proposed |
| FIX-0005 | [Disabled source playback](../docs/FIX-0005.md) | AudioSource, disabled audio, PlayOneShot, inactive parent | observed, native, mod-source, proposed |
| FIX-0006 | [Repeated stock expansion messages](../docs/FIX-0006.md) | More Stock, duplicate initialisation, collider count, shelf expansion | observed, mod-source, inferred, proposed |
| FIX-0007 | [Interaction diagnostics flood normal logs](../docs/FIX-0007.md) | Fridge Expansion, LogInfo, release dock, bacon return, logging | observed, mod-source, proposed |
| FIX-0008 | [Replacement kitchen leaves stale attachments or caches](../docs/FIX-0008.md) | theme switching, fridge door, missing egg rack, scene replacement, duplicate models | native, mod-source, inferred, proposed |
| HELPER-0003 | [Rebind one owned object after kitchen replacement](../helpers/HELPER-0003.md) | idempotent setup, sceneLoaded, sceneUnloaded, coroutine cancellation, unsubscribe | proposed |
| HELPER-0004 | [Cancellable delay with a binding check](../helpers/HELPER-0004.md) | DOTween, safe callback, owned sequence, stale target, generation | proposed |
| HELPER-0005 | [Observe an exact Harmony overload and limit diagnostic noise](../helpers/HELPER-0005.md) | BepInEx logging, patch owner, LogDebug, UnpatchSelf, rate limit | proposed |
| ARCH-0009 | [Object lifetime and replacement boundaries](../docs/ARCH-0009.md) | Unity destroyed object, game restart, main menu, scene unload, duplicate setup, cache, theme change, restart game, stale object, lifecycle requirements, object lifecycle | native, proposed |
| ARCH-0010 | [Tween cancellation, completion and ownership](../docs/ARCH-0010.md) | DOTween Kill, SetLink, nested sequence, OnKill, OnComplete, recycling, stop animation, cancel tween | native, mod-source, proposed |
| DESIGN-0003 | [Make actions forgiving and destinations specific](../design/DESIGN-0003.md) | aim tolerance, snap, receiver priority, collision grace, player convenience | native, inferred, proposed, convention |
| DESIGN-0004 | [Use silhouette, support and variation to communicate state](../design/DESIGN-0004.md) | natural stock, controlled randomness, rounded geometry, palette, packaging | native, inferred, proposed, convention |
| DESIGN-0005 | [Match motion and sound to the action](../design/DESIGN-0005.md) | scale bounce, positional punch, animation speed, sound timing, snappy return | native, inferred, proposed, convention |
| DESIGN-0006 | [Keep controls and displays consistent with effective state](../design/DESIGN-0006.md) | readable icons, customer feedback, conditional settings, order preview, UX | native, inferred, proposed, convention |
| LESSON-0001 | [Take the pickle jar through the retaining bar](../design/LESSON-0001.md) | Fridge Expansion, rail, jar pickup, throw return, rejected approach, previously rejected design approach, pickle jar lift | mod-source, observed, proposed |
| LESSON-0002 | [Keep stock poses independent of withdrawal order](../design/LESSON-0002.md) | More Stock, natural variation, shelf pile, pickup grow | mod-source, inferred, proposed |
| LESSON-0003 | [Give the book one valid dock](../design/LESSON-0003.md) | Customer Catalogue, wildcard surface, hook area, book return | mod-source, observed, proposed |
| LESSON-0004 | [Make the spine and reader agree with the book](../design/LESSON-0004.md) | Customer Catalogue, semicircular spine, binding, reader transition | mod-source, observed, proposed |
| LESSON-0005 | [Separate picking a fruit from moving the bunch](../design/LESSON-0005.md) | Bananas4Burgies, stockroom hook, banana basket, supply sound | mod-source, observed, proposed |
| LESSON-0006 | [Keep peels supported while spills shrink](../design/LESSON-0006.md) | Bananas4Burgies, peel clipping, bounded scatter, surface height | mod-source, observed, proposed |
| LESSON-0007 | [Accept aim above the head without losing contact](../design/LESSON-0007.md) | Wiffle Bat, bat hitbox, overhead aim, scale bounce | mod-source, observed, proposed |
| LESSON-0008 | [Keep configuration changes easy to reverse](../design/LESSON-0008.md) | Shared Mod Menu, conditional settings, tooltip, draft confirmation | mod-source, observed, proposed |
| LESSON-0009 | [Keep preparation and quantity legible together](../design/LESSON-0009.md) | Bigger Burgies, badge overlap, double cheese, flame icon | mod-source, observed, proposed |
| LESSON-0010 | [Show consequences only when they can occur](../design/LESSON-0010.md) | Bell Tweaks, jammed bell, complaint penalty, nested conditions | mod-source, observed, proposed |
| LESSON-0011 | [Keep a cosmetic permission narrowly scoped](../design/LESSON-0011.md) | Customer Skin Tweaks, skin grouping, subscriber, rank leakage | mod-source, observed, inferred, proposed |
| LESSON-0012 | [Preserve edits and distinguish priority from arrival order](../design/LESSON-0012.md) | Order Queue, FIFO ties, queue preview, repeat history | observed, proposed |
| LESSON-0013 | [Test pickup after granting placement permission](../design/LESSON-0013.md) | Bun Top QOL, chopping board, rear lettuce, collision grace | mod-source, observed, proposed |
| LESSON-0014 | [Preserve identity across packaging and serving](../design/LESSON-0014.md) | Fridge Expansion, bacon film, pickle seeds, draped rashers | mod-source, observed, inferred, proposed |
| LESSON-0015 | [Follow the object through the next action](../design/LESSON-0015.md) | onion state, preparation mismatch, next action, admission versus fulfilment | native, mod-source, proposed |
| PROFILE-0019 | [Standard ingredient](../profiles/PROFILE-0019.md) | new ingredient, standard ingredient | proposed |
| PROFILE-0020 | [Stock container](../profiles/PROFILE-0020.md) | stock container, shelf capacity | proposed |
| PROFILE-0021 | [Customer skin](../profiles/PROFILE-0021.md) | customer skin, breed, avatar | proposed |
| PROFILE-0022 | [Livestream extension](../profiles/PROFILE-0022.md) | livestream extension, chat command | proposed |
| HELPER-0006 | [Route one accepted interaction to a dock or feedback](../helpers/HELPER-0006.md) | exclusive dock, snap back, interaction gate, native placement bounce, storage cue | proposed |
| HELPER-0007 | [Map food variants to a bounded order count](../helpers/HELPER-0007.md) | ingredient integration, variant mapping, quantity cap, serving count | proposed |
| HELPER-0008 | [Select a finite stock slot without spending twice](../helpers/HELPER-0008.md) | stock management, reverse refill, depletion, empty shelf | proposed |
| MODEL-0001 | [Topology, curvature and shading boundaries](../modelling/MODEL-0001.md) | make the horns rounder, rounded horns, curved tips, tusks, bevels, radial segments, triangle density, smooth normals | native, inferred, proposed |
| MODEL-0002 | [Customer proportions, faces and expression slots](../modelling/MODEL-0002.md) | create a new customer, dog head, eye placement, wolf muzzle, nose, nostrils, facial markings, expression meshes | native, inferred, proposed |
| MODEL-0003 | [Ears, antlers, hair and decorative anatomy](../modelling/MODEL-0003.md) | create a mane, add a mane, hair tuft, rounded ears, reindeer antlers, fangs, belly markings, asymmetry | native, inferred, proposed |
| MODEL-0004 | [Clothing, attachments and wearable layers](../modelling/MODEL-0004.md) | add a hoodie, hoodie, hood, shirt, wearable, accessory, backpack, clothing | native, inferred, proposed |
| MODEL-0005 | [Atlas colours, surface response and light](../modelling/MODEL-0005.md) | match the palette, shader, colours, color, roughness, smoothness, specular, texture atlas, vertex colours, transparency | native, inferred, proposed |
| MODEL-0006 | [Food, packaging, tools and kitchen furniture](../modelling/MODEL-0006.md) | new kitchen prop, new food model, patty bevel, bun geometry, stock packaging, kitchen furniture, bottle, utensil | native, inferred, proposed |
| PROFILE-0023 | [Model creation and comparison](../profiles/PROFILE-0023.md) | make this look more vanilla, native style, visual consistency review, refine an existing model, mesh reuse, 3D modelling | proposed, convention |
| PROFILE-0024 | [Customer feature and outfit fit](../profiles/PROFILE-0024.md) | modify a customer feature, add clothing, fit a customer accessory, character modelling, new character | proposed, convention |

## Lookup contract

Check [current counts](counts.json) against the records when adding or retiring entries. Apply [source eligibility](../docs/source-eligibility.md) before using material from older revisions. A historical count in the changelog describes its own checkpoint.

Match a full ID first, then a name or alias ignoring case, then partial words. For ambiguous hits compare the action and receiver in [quick choices](quick.md). For profiles follow only profiles.json inherits edges recursively, deduplicate by ID per role and add common once. Use the conditional composition notes for other roles. Never recursively fetch all related pages.

From the repository root in PowerShell, change the phrase as needed.

```powershell
$term = 'ingredient placement bounce'
$refs = (Get-Content -Raw index/references.json | ConvertFrom-Json).references
$refs | Where-Object { (@($_.id, $_.name) + $_.aliases) -contains $term } |
    Select-Object id, name, path
```


For [design reviews](../design/Design-Principles.md), search LESSON aliases by project, then follow related DESIGN and technical IDs. [Lesson status](../design/Lessons-Learned.md) distinguishes reported outcomes, project decisions and native comparisons. Build keys identify the native comparison target.

For reliability start with [the checklist](../docs/reliability.md) or [known issues](../investigation/issues.md). Filter references.json by FIX- or HELPER- and search aliases using the callback frame. Filter symbols by assembly as well as token. A metadata token is local to a module. For DOTween generic methods T0 denotes the first method type parameter.

See [UI and visual routes](../docs/ui.md) and [visuals.json](visuals.json). Match objects[].mesh and material to pathId in meshes and materials. Scene component IDs refer to level1. Mesh, material, shader, texture and font IDs refer to resources.assets. Rotations are local quaternions in XYZW order. Image colours are floats and label color32 is RGBA bytes.

See [customer routes](../docs/customers.md) and [customers.json](customers.json). Search by breed or name, then inspect times by season and compare outfit exclusions and ignored failure IDs with the enum aliases in symbols.json.

For ingredients see the [ingredient routes](../docs/ingredients.md) and [ingredients.json](ingredients.json). Filter entries by itemId or value. Each optional prefab or topping includes the registry key and resources.assets pathId. The optional contents field is the carton’s numeric ingredient ID. Omitted fields indicate no match in this selection. Filter symbols by type ItemId, ChatCommandKeys, CookingFail, DeliveryFail or CriticalFail for numeric values in aliases.

For animation and sound see the [task catalogue](../docs/catalogue.md) and [audio.json](audio.json). Filter cues by cueId, soundId, aliases, clip key or uses[].caller. Stable cue IDs pair a reference ID and name. Numeric values and path IDs are build-specific. Playback routes follow [SFX-0001](../docs/SFX-0001.md). PROFILE entries are proposed checklists with explicit inheritance. Search by type and identifier across phases. A reused member keeps its first reference ID.

Search [references.json](references.json) by exact ID, then case-insensitive name or alias. Paths resolve from this directory. Filter builds before following related IDs. Evidence lists the [labels](../docs/standards.md) present on the page. Read individual claims for scope.

Schema version 1 uses unique string IDs, name and path strings, and string arrays for aliases, builds, evidence and related IDs. Empty builds mean no build assigned. Never interpret an empty list as universal compatibility.

[symbols.json](symbols.json) contains 1706 indexed members across 210 declaring types for BCK-80c15acf. Each row has string fields build, assembly, namespace, type, kind, identifier, signature, alias and referenceId. Use an empty namespace only for verified global scope. Match exact case and signature including obfuscated names. One row per build, overload and linked reference. An empty search result means undocumented.

The alias may name a broader system or the first page that indexed the member. Search the declaring type and identifier to find shared members even when the current page ID has no symbol rows. Use referenceId to resolve behaviour and related systems in references.json. The token is the exact assembly metadata locator (06 MethodDef or 04 Field). The build key limits compatibility. Access records visibility. Method dispatch records the declaration flags, not the opcode at every call site. A plus separates nested types. Parameter types are ordered, with C# primitive aliases.

For example, filter by identifier NFNJMPDLJLG and compare SeasonDetector with SeasonModelSpawner. For a task such as door refill, search alias text first. From the repository root in PowerShell run

```powershell
$symbols = (Get-Content -Raw index/symbols.json | ConvertFrom-Json).symbols
$symbols | Where-Object { $_.alias -match 'door refill' } |
    Select-Object type, signature, token, referenceId
```

Keep all JSON files and this table in sync. Check paths, IDs and related links before publishing. See [coverage](../investigation/coverage.md) for planned areas.
