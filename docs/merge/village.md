# village: a richer farm village

**Done.** `assets/blender/scenery_village.py` -> `meshes/VillageScenery*.luau` (47 meshes, about 21K triangles in all). `src/client/fx/Village.luau` places them: great gate at the plaza's edge, bell tower at `Layout.BELL` (the bell swings with each stroke), 2 stalls, 4 big cherry trees with falling petals, 4 stone guardians, 11 homes with smoking chimneys, a mill with a turning wheel, a stream under a bridge, lantern ropes, swaying banners, a trough per farm.
**Farm looks:** fence, gate and sign are wood; stone from 50 gold/s; gold from 800 gold/s (`FarmGold`). A farm keeps its best look while its owner is on the server, so absorbing never tears it down. Someone who joins later sees the look of the current gold.
**Solid:** nothing. Homes stand beyond the invisible wall at x = 96.

## Shared files touched
- `Scenery.client.luau`: plaza loses the small bell, the second torii and its trees; `village()` no longer places fences and border lamps; the sign's board comes from Village; one new job; `label()` calls `Village.farm`.
- `Layout.luau`: `BELL_HEIGHT`. `WorldBoss.luau`: requires Village, rings the bell, ring at `BELL_HEIGHT`. `Tune.luau`: group "Village" (10 lines, lower defaults on phones). `Preload.client.luau`: `VillageScenery`.
- `tests/fx.luau`: two tests. `kit.py`: preview camera sees farther.

## New tool
`tools/world_view.sh out.png "eye xyz  look xyz; ..." [lens] [farm gold list]` photographs the world without Studio, with a few giants on the farms (light and materials only resemble Roblox; heavy: run it through `.tmp/heavy.sh`).

## Look at in Studio
- `python3 tools/views.py out.png "spawn|0 9 34 0 12 120"`: gate, farms, fox arena behind them.
- Smoke, petals, wheel, water colour, bell with `world 6`; farm look with `FarmGold` set by hand to 60 and 900.
- A giant's landing scene on a farm: does the farm gate stand in the camera's way?
- Frame rate on the phone view.
- Pictures made without Studio: `assets/preview/village_view*.png` (plaza, road to the first herd, farms, mill, world boss); made before the last lantern rope, at the final gate, was taken out.

## Not checked
Studio, real lighting, phones, smoke texture. The old `bell` mesh in Landmarks is now unused (still loaded).
