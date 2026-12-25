# Heaven weapons and souls (branch `skysouls`)

**Done**
- `CloudFan` and `StarBow` (`assets/blender/weapons_heaven.py`): models, idle motion, carrying, shop picture. Pictures: `assets/preview/CloudFan.png`, `StarBow.png`.
- Souls (`assets/blender/souls_heaven.py`, picture `assets/preview/souls_heaven.png`):
  - `SoulGourd`, a porcelain gourd on a cloud: Cloud Ram, Jade Rabbit, Storm Crane. Shards fly.
  - `SoulPagoda`, a jade pagoda: Lion Dog, Heaven Guard. Walls and roofs fly.
  - `SoulAstrolabe`, Star Emperor only: six tumbling rings; each new rarity one more falls into line, stars light up on the frame and the star inside grows. The last tap snaps every ring into line, whatever the rarity, and the star is born.

**Shared files touched** (small separate blocks)
- `fx/Weapons.luau`: colours, idle motion, `CARRY`. `Weapons.luau` now requires `Tune`. Scenes and the wind-up own `w1`-`w5`, `limbU/L`, `strU/L` and `arrow` while they run.
- `fx/Picture.luau`: `SPAN`, `FLAT`. `fx/Palette.luau`: six creature ids. `fx/Preload.client.luau`: five models at the end.
- `fx/SoulOpening.luau`: segments `r1`-`r6` (rings) and `y1`-`y8` (rays). `seasouls` also adds pieces there: keep both.
- `Tune.luau`: `heavenWeaponLife`, `soulRingSnap`, `soulStarRays`. `tests/fx.luau`: the three souls at rarity 1 and 7.

**When merging**
- `Config.weapons` is unchanged: every weapon in it gets a shop card, so adding these now would change today's shop. When Heaven opens, add (also in `balance`, `NewRegions.luau`):
```
{ id = "CloudFan", name = "Cloud Fan", damage = 48, price = 12000000, region = "Heaven" },
{ id = "StarBow", name = "Star Bow", damage = 64 },
```
- Preloading five models for a closed region costs loading time now. If `regions` is merged, move them into Heaven's list there.

