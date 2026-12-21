# Customers, orders and livestream

Use the [build fingerprints](../compatibility/ARCH-0001.md) before applying a patch. The routes below cover static evidence. Follow each linked entry for exceptions.

| Question | Read in order |
| --- | --- |
| Why is nobody arriving? | [Mode and timer](ARCH-0003.md) → [bot gates and timeouts](CUST-0001.md) → [viewer eligibility](LIVE-0003.md) → [fence and service states](CUST-0002.md) |
| Who can appear in this kitchen? | [Skin access](CUST-0005.md) → [season and time](CUST-0006.md) → [special customers](CUST-0007.md) → [42 breeds and nine outfits](../index/customers.json) |
| What can a viewer do? | [Commands and rank](LIVE-0002.md) → [bell](CUST-0004.md) or [burger parser](LIVE-0001.md) → [edits, repeats and selection](LIVE-0003.md) |
| How many ingredients count? | [Random orders and validation](ING-0007.md) → [order rows](UI-0001.md) → [hide callbacks](ANIM-0009.md) → [dish contents](ING-0004.md) → [requirements and quantities](ING-0005.md) |
| Why did the customer react? | [Expressions](ANIM-0011.md) · [audio](SFX-0006.md) · [complaint and mood](CUST-0003.md) · [deductions](ING-0006.md) · [score and leaderboard](UI-0002.md) |
| Where can I patch? | [Patch conventions](ARCH-0008.md) · [seven mod comparisons](LIVE-0004.md) · [visit checklist](../profiles/PROFILE-0011.md) · [order checklist](../profiles/PROFILE-0012.md) |

For a specific method, search [symbols](../index/symbols.json) by identifier across all phases. For example, FMFJOFHMCOD retains its earlier reference even though viewer dispatch also affects queue handling.
