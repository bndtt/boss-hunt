# sky1: Cloud Ram, Jade Rabbit, Storm Crane

Done: three creatures of the Heavenly Palace, model + idle + walk (or hop). The region itself stays closed.

| Creature | Height | Idea | Idle | Moving |
|---|---|---|---|---|
| `CloudRam` | 9 | its wool is a thundercloud, lightning strikes out of the belly | lowers the horns, scrapes a hoof | trot |
| `JadeRabbit` | 11 | hugs a glowing mortar, pestle as big as itself | three quick pounds, then a look around | hops; ears and scarf come down later |
| `StormCrane` | 14.7 | every other wing feather is a flash of lightning | stands on one leg, sometimes the wings snap open | high steps, wings half folded |

`main` (up to the farm village) is already merged in, with `walk`: all three use `GAIT`, so their feet follow the ground.

## Files
- New: `assets/blender/creatures_heaven1.py`, meshes `CloudRam`, `JadeRabbit`, `StormCrane` in `src/client/fx/meshes/`, previews of the same names (walk strips in `assets/preview/walk/`).
- `Creatures.luau`: three lines each in `INFO` and `GAIT`, three functions in `MOVES`; new optional `bend = -1` in `GAIT` for two-legged creatures whose leg joint points back (birds); `HOP` = share of the rabbit's step spent in the air.
- `Soles.luau`: made again by `tools/soles.py`. `Preload.client.luau` is `main`'s: models load once the region is in `Config.regions`.

## When merging
- `sky2`, `sea1`, `sea2`, `phoenix` and `thunder` add to the same spots: keep all sides, then run `python3 tools/soles.py` instead of merging `Soles.luau` by hand.
- Still needed from others: `Config` numbers and region, souls in `Palette.soul`.
- Rule from `tests/walk.sh`: a limb may turn 9 degrees in a frame at most. A pose that only exists while standing vanishes within about nine frames, so keep it under about 45 degrees.

## Look at in Studio
- Neon: the pink of the rabbit and the yellow bolts may look whiter than in Blender.
- The Cloud Ram's pale back against white clouds.
- The crane's wings reach 9 studs to each side: check that a big one fits its farm plot, and the rabbit's pestle (5 studs to its right).
- Frame cost: 9,000 to 11,000 triangles each, like the Bull Demon.
- `tests/walk.sh` starts creatures at a random moment and fails now and then for the `WildBoar` (2 of 14 runs), which is `main`'s own pose, not one of these three.
