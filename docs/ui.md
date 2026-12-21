# UI, configuration and visual reference

Find the implementation first, then choose the matching draft profile. Values apply to [one game snapshot](../compatibility/ARCH-0001.md). The plugin evidence applies to BurgiesModMenu 0.4.6 source.

| Task | Reference path | Proposed checklist |
| --- | --- | --- |
| Open a settings drawer | [Window and Escape ownership](UI-0003.md) · [slide timing](ANIM-0008.md) · [menu audio](SFX-0007.md) | [Native-style menu](../profiles/PROFILE-0013.md) |
| Build a shop or interactive panel | [Pages and detail tips](UI-0004.md) · [hover and tickboxes](UI-0005.md) · [press motion](ANIM-0010.md) · [control sounds](SFX-0006.md) | [Interactive UI](../profiles/PROFILE-0014.md) |
| Register a plugin setting | [Native options and immediate changes](UI-0006.md) · [mod menu tags, drafts and example](UI-0007.md) | [Configuration](../profiles/PROFILE-0015.md) |
| Show customer information | [Panel and banner](UI-0009.md) · [icons and quantities](UI-0001.md) · [hide lifecycle](ANIM-0009.md) · [review and leaderboard](UI-0002.md) | [Ingredient icon](../profiles/PROFILE-0016.md) |
| Open from a physical object | [Aim priority](OBJ-0001.md) · [tablet](OBJ-0003.md) · [dock animation](ANIM-0002.md) · [shop](UI-0004.md) | [Physical opener](../profiles/PROFILE-0017.md) |
| Match visual presentation | [Fonts, colour and spacing](UI-0008.md) · [materials, light and shape](../design/DESIGN-0002.md) · [asset data](../index/visuals.json) | [Physical presentation](../profiles/PROFILE-0018.md) |

## Which settings model applies?

| Decision | Native examples | Shared Mod Menu source |
| --- | --- | --- |
| Persistence | Per-handler PlayerPrefs or service updates | BepInEx ConfigFile after Done or confirmed Save |
| Reset | Input bindings reset immediately | Editable draft values reset first |
| Hidden controls | Refresh layout and synchronise borders separately | Conditional rows keep draft values |
| Closing | Releases panel ownership and animates out | Can intercept closure to ask about pending edits |

For a port, search the [symbol index](../index/symbols.json) by exact type and identifier. PCACPGGPNAB exists on both UIOptionsInGame and UIShopCanvas. Check the declaring type before patching.
