# Quick choices

| Request | Start here | Important distinction |
| --- | --- | --- |
| Make this look more vanilla | [PROFILE-0023](../profiles/PROFILE-0023.md) · [measurement lookup](../modelling/README.md) | Compare matched views before changing geometry. |
| Create a new customer | [PROFILE-0021](../profiles/PROFILE-0021.md) · [face slots](../modelling/MODEL-0002.md) | Inherit customer fit. Preserve eligibility. |
| Make the horns rounder | [Horn and tusk](../modelling/MODEL-0001.md) | Shorten the terminal projection. Branches use a different mesh. |
| Add a mane or fangs | [Feature catalogue](../modelling/MODEL-0003.md) | Chest tuft and crest are proxies. |
| Add a hoodie | [Garments](../modelling/MODEL-0004.md) | Head and torso move separately. |
| Match a prop or ingredient | [Support and sections](../modelling/MODEL-0006.md) · [surface](../modelling/MODEL-0005.md) | Check state swaps, pivot and texture slot. |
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
| Previously rejected design approach | [Pickle jar detour](../design/LESSON-0001.md) · [lesson register](../design/Lessons-Learned.md) | Rejection applies to that interaction. Look up the originating mod before generalising. |

[Glossary](glossary.md) · [Motion and sound catalogue](../docs/catalogue.md) · [Profiles](../profiles/README.md) · [All IDs](README.md)
