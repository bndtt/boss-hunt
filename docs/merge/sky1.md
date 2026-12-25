# sky1: Cloud Ram, Jade Rabbit, Storm Crane

Done: three creatures of the Heavenly Palace, model + idle + walk (or hop). The region itself stays closed.

| Creature | Height | Idea | Idle | Moving |
|---|---|---|---|---|
| `CloudRam` | 9 | its wool is a thundercloud, lightning strikes out of the belly | lowers the horns, scrapes a hoof | trot |
| `JadeRabbit` | 11 | hugs a glowing mortar, pestle as big as itself | three quick pounds, then a look around | hops; ears and scarf come down later |
| `StormCrane` | 14.7 | every other wing feather is a flash of lightning | stands on one leg, sometimes the wings snap open | high steps, wings half folded |

## Files
- New: `assets/blender/creatures_heaven1.py`, meshes `CloudRam`, `JadeRabbit`, `StormCrane` in `src/client/fx/meshes/`, previews of the same names, `tools/pose_dump.luau`.
- Shared: `Creatures.luau` (three lines in `INFO`, three functions in `MOVES`, just before `NineTails`), `Preload.client.luau` (three names at the end of the list).

## When merging
- `sky2`, `sea1`, `sea2`, `phoenix` and `thunder` add to the same two spots: keep all sides.
- Still needed from others: `Config` numbers and region, souls in `Palette.soul`.
- `walk` may change how walking speed reaches `MOVES`; these three only use `w` as 0 or 1.

## Checking poses without Studio
`tools/pose_dump.luau` runs the real `MOVES` and writes the poses as JSON; `creatures_heaven1.py -- look CloudRam pose=<file>` photographs them into `.tmp/look`. Works for any creature whose model is in that script.

## Look at in Studio
- Neon: the pink of the rabbit and the yellow bolts may look whiter than in Blender.
- Whether the rabbit's hop (1.7 per second) fits the farm's walking speed.
- The crane's wings are 9 studs to each side: check that a big one fits its farm plot.
