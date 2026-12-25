# phones: less work for weak devices

Counts, changes and what to measure on a real phone: `docs/performance.md`. **Already contains `walk`, `walkreview` and `regions`** (their commits up to 03:06), so merge those first; then only later edits of theirs can still conflict.

**New files**: `fx/Detail.luau` (who is posed how often), `fx/Thin.client.luau` (hides tiny far scenery, off on computers), `tools/count_cost.py` + `.luau`, `tests/power.luau` (`sh tests/fx.sh tests/power.luau`).

**Shared files**
- `Tune.luau`: group "Power saving" and `livePictures`; `walkSmooth` is gone, `powerFar` replaces it.
- `fx/Creatures.luau`: the loop at the end, `reach`/`owed`/`drawn` in `build`, one reused `pose` table. New creatures need nothing, but must not keep `pose` after the call.
- `fx/Mesh.luau`: `Puppet:apply` split; `Puppet:place` is the fast way for an unsquashed model.
- `fx/Vfx.luau`: `share()` thins out shards, bursts and streams. `fx/Picture.luau`: one loop. `fx/Gates.luau`: far statues are taken out of the world. `Game/Fx.luau`: `Fx.creature`. `ui/Tags.luau`: no needless write.
- Tests that load `fx/Creatures` need a stand-in for `client/ui/Modal` with `isOpen` (done in `fx`, `walk`, `strips`; another branch's new test may lack it: "attempt to index nil with WaitForChild" or "call a nil value").

**When merging `village`**: its parts under `workspace.Scenery` are thinned out too. Its moving things (petals, smoke, mill) are not counted here: run the counting script again.

**Look at in Studio**
1. On the computer nothing may look different: farm, herds, a full fight, the book and the shop's pictures.
2. With Studio's phone view (check that the dev menu shows the phone numbers): small creatures walk without stuttering; turn the camera quickly, nobody may stand in a wrong place or pop; scenery must not blink in and out while walking; the dark statues on a gate appear from 180 studs.
3. Open and close the shop next to walking creatures.

**Not checked**: Studio, a phone, frame rate, memory. All numbers are counts.
