# seascene: scenery and gate of the Underwater Palace

**Merge after `regions`.** This branch uses that branch's shape (its commit 6e483c8, `fx/RegionLook.luau`) and hooks nothing up itself, so on its own nothing here is drawn.

## Done
- `assets/blender/scenery_underwater.py` makes `UnderwaterScenery` (31 pieces) and `UnderwaterGate`; pictures in `assets/preview/underwater1..6.png`, `gate_underwater.png`, and the whole road in `underwater_region.jpg` (a Blender mock without haze or water).
- `src/client/fx/regions/Underwater.luau`: look, gate, light, skyline. `src/shared/regions/Underwater.luau`: ground colours and pools.
- Five steps: coral garden (sand), kelp forest (green), pearl shoals (lilac), drowned court (blue stone), glowing deep (dark blue).
- `src/client/fx/Water.client.luau`: light rays, bubbles and fish around the player, only in open regions whose look has a `water` table. It reads `fx/regions/<id>` itself, ends at once if there is none, and hides during fight scenes.
- `sh tests/underwater.sh`.

## Shared files touched
- `src/shared/Tune.luau`: seven settings in a new group "Water" (fewer rays, bubbles and fish on phones).

## When merging
- `water = { ray, bubble, fish }` is an extra field of a look: add `water: { ray: Color3, bubble: Color3, fish: string }?` to `RegionLook.Look`. Another region could use it too.
- The region opens with its entry in `Config.regions`; its creatures and boss come from `sea1`, `sea2`.
- If the old `Scenery`, `Gates`, `Mood` and `World` tables are kept instead of `regions`, copy the values from the two data files into `SET`, `LOOK`, `MOODS` and `LOOK`.
- Tried in a throwaway copy with `regions` (its commit 8928fe8) merged and a stand-in `Underwater` entry in `Config.regions`: merges without conflicts; in the fake Roblox the scenery, gate, veil and water all appear.

## Look at in Studio
- Brightness of the pearl lamps and the big pearl on the gate (neon), and whether the haze (density 0.35) hides creatures.
- The rays from the side and on a phone (dev settings, group Water).
- The Sea Dragon King's hall: it stands left of the arena (x -245), not straight behind it, because the next region begins there.
- Frame rate on step 1 and 2 (corals and kelp are the heaviest plants: about 2,000 triangles each).
