# Thunder God (branch `thunder`)

**Done:** model (`assets/blender/creatures_thunder.py`), arrival, idle with drum beats, hit reaction, fall, leaving and farm walk; its own soul (`souls_thunder.py`) with an opening of its own.

## New files
- `src/client/fx/worldbosses/ThunderGod.luau`: the scene. `worldbosses/SoulThunder.luau`: the soul's trick. Meshes `ThunderGod*`, `SoulThunder*`.

## Shared files
- `fx/WorldBoss.luau`: `own(id)` looks for `worldbosses/<id>` with `warn(base, seconds)` and `show(base)`; `base` lends the sky (`mood`, `token`) and the player's leap (`strike`). Without a module the fox's scene runs, unchanged. `phoenix` has taken over this same hook, so merge `thunder` first and `phoenix` after it. Tried with git: only `Palette` and `Preload` clash; keep both bosses and both souls in each.
- `fx/WorldBoss.luau` + `Game/Fx.luau`: `WorldBoss.abort()`. A leap cut off halfway (respawn) left the pose of the hunter running for ever; the new test found it, for the fox too.
- `fx/SoulOpening.luau`: `worldbosses/<soul asset>` may give a soul a trick (`new(crystal)` -> `wind`, `beat`, `step`). Lights `f1..fn` now count themselves; the fox still has nine.
- `fx/Creatures.luau` (info, moves, `Creatures.beat`), `Palette`, `Preload`, `Tune` (4 `thunder...` settings), `Config.world.bosses`.
- `tests/fx.sh` also reads `fx/worldbosses/`; `tests/fx.luau` plays every world boss and opens every world boss's soul.

## Which boss comes
`src/server/WorldBoss.luau` used to roll at random. Now they come in the order of `Config.world.bosses`, starting with the fox on each new server, so nobody meets the same one twice in a row. Test: "the bosses take turns". The Phoenix goes on the third line of the list.

## Look at in Studio
1. `world`, twice (the first is the fox, the second the Thunder God), then `world hit 0.6`: do the dark drums read as health from the player's distance?
2. Do the sticks land on the drums (every 4 s), and is the lightning too much? `thunderBolts`, `thunderBeat`.
3. The soul at Normal and Celestial: does the mallet land when the colour changes?
4. On a farm: size 3 with `limit`, walking.

## Not checked
Nothing ran in Studio: not the scene's look, light, sound or frame rate. Checked in Blender pictures (model, dark drums, drum beat, walk, mallet path) and with the tests (run 73, dev 15, save 38, world 28, fx 35). The giant has 29,000 triangles in 57 pieces.
`docs/CONTRACT.md` is not changed; "World bosses" there should name the list order and `fx/worldbosses/`.
