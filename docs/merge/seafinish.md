# seafinish: finishing scenes for the Tide Trident and the Abyss Anchor

**Done**
- `src/client/fx/strikes/Underwater.luau`: a full scene, a short scene and an own wind-up for each weapon.
  - Tide Trident, "The Sea Stands Up": the road turns into a shore, a wave higher than the giant rises, the hunter surfs on it, the giant hangs in a globe of water, then three pillars (together a trident) pin it. Full 4.9 s, short 1.5 s.
  - Abyss Anchor, "Fishing in the Sky": whirled on its chain, thrown through the sky, which is the bottom of a sea; the chain goes tight, the anchor comes down giant-sized and three pulls drag the giant into a whirlpool. Full 5.3 s, short about 2 s.
- `assets/blender/fx_sea.py` -> `meshes/SeaFx*.luau`: wave, pillar, whirlpool, splash, drop, chain link.
- `tools/storyboard.sh <weapon> <creature> <full|short|windup>` draws any weapon's scene as a sheet of pictures without Studio (real meshes and cameras; no particles, light or glow). Sheets: `assets/preview/strike_*.png`.

**Shared files touched**
- `Strikes.luau`: a loop after `NEEDS` that loads `fx/strikes/<file>`; two lines in `Strikes.charge`. Another region's scenes only need their file name in that list.
- `Vfx.luau`: `Vfx.shards` accepts `asset`. `Preload.client.luau`: `SeaFx`. `Tune.luau`: groups Tide Trident, Abyss Anchor, Wind-up.
- `tests/fx.sh`, `tests/fx.luau`: load `fx/strikes`, cut both scenes and every weapon's wind-up off; a bare handle stands in while a model is missing.

**When merging**
- Merge `seasouls` too: it brings the two models and `Weapons.color`. Without it the scenes fail to find their weapon.
- `Weapons.color` has fallbacks here, so the order does not matter. `skyfinish` adds its own hook at the same spots of `Strikes.luau`, `tests/fx.sh` and `tests/fx.luau`: keep both blocks, they serve different weapons.

**Look at in Studio**
- `strike TideTrident VolcanoDragon full boss 0 0 0 1 Lava`, the same with `AbyssAnchor`, and once with a small creature on the road.
- Brightness of the glowing chain and the see-through globe and rings; foam and mist; the hunter's poses on the wave and at the chain; the wind-ups with the button held.
- On the road the wave may start over a ramp; its foot reaches below the ground for that.
- Frame rate on a phone: chain links (80, phone 44) and drops (40, phone 18) are the costly parts.
