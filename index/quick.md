# Quick choices

| Request | Start here | Important distinction |
| --- | --- | --- |
| Make it bounce | [Settled tablet or sack](../docs/ANIM-0002.md) · [burger layers](../docs/ANIM-0005.md) · [grill](../docs/ANIM-0004.md) | Item, stack and converted slot are different targets. [Fence rejection](../docs/ANIM-0010.md) moves position. |
| Grow on pickup | [Stock restoration](../docs/ANIM-0003.md) · [spawner](../docs/ANIM-0007.md) | Spawner growth is verified. Stock pickup growth needs an explicit mod choice. |
| Bun pickup sound | [Sound pairs](../docs/SFX-0002.md) | Bun and onion use GetFromStorage. Tablet uses SwitchOff. Check existing playback first. |
| Put it back | [Dock](../profiles/PROFILE-0003.md) · [stock](../profiles/PROFILE-0020.md) | An attached object remains at its receiver. A returned unit may become a stored display. |
| Add food | [Ingredient](../profiles/PROFILE-0019.md) · [cut](../profiles/PROFILE-0008.md) · [heat](../profiles/PROFILE-0009.md) | Combine only actual stages. Decide ordering separately. |
| Add a skin or reaction | [Appearance](../profiles/PROFILE-0021.md) · [visit action](../profiles/PROFILE-0011.md) | Cosmetic selection does not grant special behaviour. |
| React to chat | [Commands](../profiles/PROFILE-0022.md) · [viewer orders](../profiles/PROFILE-0012.md) | Orders also carry eligibility, expiry and service history. |
| Add settings | [Configuration](../profiles/PROFILE-0015.md) · [panel](../profiles/PROFILE-0013.md) | Hosting a panel adds focus, pause and close responsibilities. |
| Prevent stale work | [Rebinding](../helpers/HELPER-0003.md) · [owned delay](../helpers/HELPER-0004.md) | Rebuild once per replacement and cancel effects against the previous owner. |
| Lifecycle requirements | [Lifetime boundaries](../docs/ARCH-0009.md) · [reliability checklist](../docs/reliability.md) | Kitchen replacement can happen within one scene. Recheck delayed callbacks as well as scene handlers. |
| Rest on a shrinking splatter | [Spill support](../design/LESSON-0006.md) | Follow the visible mesh and release support on pickup or removal. |
| Previously rejected design approach | [Pickle jar detour](../design/LESSON-0001.md) · [lesson register](../design/Lessons-Learned.md) | Rejection applies to that interaction. Look up the originating mod before generalising. |

[Glossary](glossary.md) · [Motion and sound catalogue](../docs/catalogue.md) · [Profiles](../profiles/README.md) · [All IDs](README.md)
