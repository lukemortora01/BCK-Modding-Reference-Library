# PROFILE-0008 — Stocked and choppable ingredient

Proposed checklist for BCK-80c15acf. Inherit the [common checks](common.md) and [PROFILE-0019](PROFILE-0019.md). Apply once per role. Tests pending.

| Decision | Implementation |
| --- | --- |
| Mandatory | Validate board input, outputs and carried state before consumption. |
| Recommended default | Follow closest board yield and separate decorative pieces. |
| Optional | Heat after cutting |
| Choose one | consume whole / retain partial per cut |
| Lifecycle | Cancel cut effects and restore hidden props on abort. |
| Compatibility | Preserve other ingredients and board occupancy rules. |
| Clarify only if unresolved | Yield, freshness start and raw order eligibility? |

**Technical acceptance**

- [ ] Interrupt a cut, then finish one. Count outputs, dirt and freshness.

**Dependencies** · [ING-0002](../docs/ING-0002.md) · [STOCK-0002](../docs/STOCK-0002.md) · [ANIM-0005](../docs/ANIM-0005.md) · [SFX-0002](../docs/SFX-0002.md)

## Application notes

Use this extension for cutting. For direct toppings start with [PROFILE-0019](PROFILE-0019.md). Apply stock steps only to stocked inputs. Use [PROFILE-0006](PROFILE-0006.md) for a dispenser.

1. Define whole, cut, cooked and failed IDs. Resolve collisions, prefab and layer ownership per [ING-0001](../docs/ING-0001.md). Decide which states actually need a held object.
2. Select finite slots or unlimited stock. Assign containers, cache the intended rest pose and choose allowed return states. Check forward withdrawal, reverse refill, depletion, closed fridge, thrown return, door reset and global replacement. Decrement once per accepted take.
3. Match [selection and outline](../docs/OBJ-0001.md), held position, rotation, release scale and [collision layers](../docs/PHYS-0002.md) to the closest native counterpart. Keep visual pieces separate from functional hitboxes. Restore temporary collision pairs even after cancellation.
4. Validate the receiving area and output before consuming input. Register each playable board output once. Transfer dirt and freshness. Decide whether heat persists. Hide decorative back pieces through the move and reveal only on successful new cuts.
5. Use native pickup and return cues and slot punch once. Make any added growth explicit. Test pickup clearance, partial depletion, invalid return, duplicate board use and a grab during restoration.
6. Define [impact, mess and bin paths](../docs/PHYS-0003.md). Check held and attached exclusions, compatible splat ID and colour, absorption, trash, deadzone and reset. Cancel owned sequences, detach subscriptions and release only owned visuals and registrations on theme replacement.

**Decisions before implementation.** Capacity, replenishment, whether individual units return, cut yield, when freshness begins, mess count, and whether debris is decorative, collectible or hazardous. Test across two consecutive customers and two kitchen reloads.

## Scope and retrieval

[BCK-80c15acf](../compatibility/ARCH-0001.md) · Proposed requirements based on the linked findings. No gameplay tests run.

Search terms include new ingredient checklist, whole food, cut portions, held transform. See [ING-0001](../docs/ING-0001.md), [STOCK-0001](../docs/STOCK-0001.md), [STOCK-0002](../docs/STOCK-0002.md), [ING-0002](../docs/ING-0002.md), [OBJ-0002](../docs/OBJ-0002.md), [PHYS-0001](../docs/PHYS-0001.md), [ANIM-0003](../docs/ANIM-0003.md), [SFX-0002](../docs/SFX-0002.md), [PROFILE-0009](../profiles/PROFILE-0009.md), [PROFILE-0010](../profiles/PROFILE-0010.md).

Suggested [reliability cases](../docs/reliability.md) for this profile include A–G. Record results and justify exclusions.

## Design acceptance

- [ ] Withdraw, prepare and retrieve beside another board item. Look for a jumping origin, obstruction or a missing state cue.

[DESIGN-0003](../design/DESIGN-0003.md) · [DESIGN-0004](../design/DESIGN-0004.md) · [DESIGN-0005](../design/DESIGN-0005.md) · [LESSON-0013](../design/LESSON-0013.md)
