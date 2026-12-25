# seasouls: Underwater weapons and souls

Done
- `TideTrident` and `AbyssAnchor`: models, motion, carrying, shop picture. Script `assets/blender/weapons_underwater.py`.
- `SoulClam` (Pearl Crab, Sea Horse), `SoulLantern` (Lantern Fish, Shark Guard, Tide Kraken), `SoulClaw` (Sea Dragon King only). Script `assets/blender/souls_underwater.py`.
- Boss opening: six talons hold the pearl, one lets go at each rarity above Normal, the last tap opens the rest and the pearl rises out.

Shared files
- `fx/Weapons.luau`: colours, motion, `carry()` in place of the `CARRY` lookup. `fx/Picture.luau`: `SPAN` and `FLAT`.
- `fx/SoulOpening.luau`: segments `c1`..`c6` and `orb`. Other shells have no such segments.
- `fx/Palette.luau`: six creature ids. `fx/Preload.client.luau`: a second list after `FxReady`, so nobody waits for it.
- `shared/Tune.luau`: `talonOpen`, `tridentWater`, `anchorChain`, `anchorLean`. `tests/fx.luau`: one test for the fist, one for carrying.

Add when the region opens (left out: the shop's columns are counted from `Config.weapons`, so today's shop would change)
```
{ id = "TideTrident", name = "Tide Trident", damage = 24, price = 2500000, region = "Underwater" },
{ id = "AbyssAnchor", name = "Abyss Anchor", damage = 32 },
```
The price is the one in `NewRegions.luau` on branch `balance`. Take these lines from there if it is merged. The region's boss gets `reward = "AbyssAnchor"`. Finishing scenes are on branch `seafinish`.

Look at in Studio
- Both weapons in the hand while standing and running: the end of the shaft and the chain must stay above the ground (`anchorLean`).
- The fist at 0.78 scale with all talons open on a narrow phone; the pearl's glow between its bands; both creature souls sway instead of turning.
- Anchor stock against the hero's arm. The beam passes through a hanging arm, as the scythe's shaft does.

Not checked
- Nothing was seen in Studio. Speed on phones was not measured: the trident has 14,800 triangles, the anchor 12,700.
