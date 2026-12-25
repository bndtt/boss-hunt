# Branch `regions`: a region is data, its models load by distance

**Done.** `src/client/fx/regions/<Region>.luau` = look (type in `fx/RegionLook`), `src/shared/regions/<Region>.luau` = ground colours. `Scenery`, `Gates`, `Mood`, `World` and `Layout.REGIONS` read those and `Config.regions`. The hand-written preload list is gone: `fx/Regions` works out what a region needs from its look, `Config` and `Palette.soul`.
**Loading.** Start: shared models and the nearest region; then the region behind the shrine button. Others within `regionScenery` (640 studs, phone 480) get scenery, within `regionNear` (360/300) everything, nearest first. Whatever somebody waits for (`Mesh.get`) goes ahead of the queue, so farm residents, pictures, held weapons and rare spawns of far regions always work. World bosses load when the bell rings. A shrine jump into a missing region fades to dark for at most `regionTravelWait` (6 s). Phones clear placed scenery beyond `regionLeave` (760; 0 = never, on computers); models are never unloaded.

**Opening regions 4 and 5**
1. Copy the lists of `src/shared/NewRegions.luau` (branch `balance`) into `species`, `weapons` and `regions` of `Config.luau`. That is the only switch.
2. Needed first: both look and ground files, all meshes, `Creatures` INFO + MOVES, `Palette.soul`, `Weapons`, `Picture`, a scene per weapon in `Strikes`. `sh tests/fx.sh` fails on a missing look, piece or scene.
3. Tests that expect three regions (`tests/run.luau`: `#Config.regions`) need the new number.

**Merging: merge this before `skyscene`, `seascene`, `village`, `phones`, `uibugs`, then:**
- `Preload.client.luau`: always keep this branch's version. New creatures and souls need no list. New shared models go into `CORE` in `fx/Regions` (`VillageScenery`); models only a full weapon scene uses go into `NEEDS` in `Strikes`.
- `skyscene`: keep this branch's `Scenery`, `Gates`, `Mood`, `World`; its stairs, palace behind the arena and hidden summit are built in. `fx/RegionExtras` is identical in both.
- `village`: in `Scenery`, `put` only plans. Anything built at once goes in as `table.insert(plan, function() ... end)`; its job becomes `draw({ "VillageScenery" }, function() table.insert(plan, function() Village.build(root) end) end)` after the plaza.
- `phones`: in its statue loop in `Gates`, skip gates with `gate.puppet == nil` (not loaded yet).
- `uibugs`: its fix in `Gates` (late State) is already covered here; keep this version.
- `tools/views.py`/`show.py`: far places are not dressed at once. Set attribute `regionScenery` to 4000 on `ReplicatedStorage.BossHuntTune`, then wait for `SceneryReady`.

**Look at in Studio.** Walk Forest to Lava: does scenery ever pop in, does a herd or gate come late? Shrine jump right after joining. The same with phone settings. Rejoin with an unopened soul of a far region.
**Not checked.** Nothing ran in Studio; real loading times are unknown, so the distances are estimates.
