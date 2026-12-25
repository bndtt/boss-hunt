# sea1: the Underwater Palace's first three creatures

**Done:** `PearlCrab` (8.9 studs, carries a palace pavilion with a glowing pearl), `LanternFish` (11.7, an angler with a palace lantern and three small glowing fish circling it), `SeaHorse` (14, an upright war steed with its tail wound around a pearl). Each has its model, idle and walk or swim. No region is opened and nothing spawns them yet.

## Files
- New: `assets/blender/creatures_underwater1.py`, `src/client/fx/meshes/{PearlCrab,PearlCrab_2,LanternFish,SeaHorse*}.luau`, `assets/preview/{PearlCrab,LanternFish,SeaHorse}.png`
- `src/client/fx/Creatures.luau`: three lines at the end of `INFO`, three functions at the end of `MOVES`
- `src/client/fx/Preload.client.luau`: three names at the end of the list. All helpers append to that one line, so expect a conflict: keep every name.

## To add when merging
- `Palette.soul` entries for the three (branch `seasouls`); until then their souls have no shell.
- `walk` may change how `MOVES` is called. These use the same call as today: `(t, w, pose)`, w = 0 idle, 1 walking.

## Look at in Studio
- Pearls and the lantern are neon, which pushes colours towards white: does the lantern still look orange?
- The fish and the sea horse hover 1 to 2 studs above the ground on purpose, on the farm too.
- Speeds: crab legs (`t * 8`), fish tail (`t * 6` while swimming), sea horse wings (`t * 5`). They sit in `MOVES`, like every other creature's.
- The fish is 17 studs long and its lantern hangs in front of its face: check the fight camera.

## Not checked
Nothing was opened in Studio. Poses were checked as Blender stills only (4 idle, 4 walking each), so the feel of the motion is unseen. Meshes are 7,300 to 9,900 triangles each; not measured on a phone.
