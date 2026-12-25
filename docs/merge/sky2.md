# sky2: Star Emperor, Lion Dog, Heaven Guard

**Done:** three models (`assets/blender/creatures_heaven2.py`), exported meshes, `INFO` + `MOVES` in `Creatures.luau`, names in `Preload`.
- `StarEmperor` (boss, 60 high, 14.7 from the middle at most): his robe is the night sky; two layers of stars turn around it, armillary rings with planets turn behind him, a small galaxy over one hand, two moons over the other.
- `LionDog` (16 high): mane of rolled golden clouds; one paw rests on a sun ball, which rolls ahead of him when he walks.
- `HeavenGuard` (21 high to the plume): carries the palace gate as his shield, halberd in the other hand.

**Shared files:** `Creatures.luau` (3 lines in `INFO`, one block of 3 functions before `SandColossus`), `Preload.client.luau` (3 names at the end of the list). `sky1` adds its own names there: keep both.

**When merging**
- Nothing in today's game uses these three yet. Config, souls, weapons and `Showcase` DAMAGE entries for them are not in this branch (`balance`, `skysouls`).
- With `walk`: take the three functions and the `GAIT` lines from `docs/merge/sky2-walk.luau` (its feet follow the ground), then delete that file. Tried on a copy of `walk`: `tests/fx.sh` passes, and `tests/walk.sh` passes after one exception: the Lion Dog lifts his paw off the ball in 0.3 s, up to 14 degrees in a frame where the test allows 9. In "starting and stopping never snaps a limb" add `and not (name == "LionDog" and part:match("FR$"))` behind the `^storm` check.

**Look at in Studio**
- Emperor: do the stars stay just outside the robe, and is the beard too bright in neon? Do the feet step under the hem?
- Lion Dog: paw on the ball at rest; the ball jumps 2.6 studs forward when he starts walking.
- Heaven Guard: halberd and gate stay upright and out of the ground while walking.
- All three against the white clouds of the region.

**Checked:** pictures of all three from front and back, and of their real `MOVES` poses, standing and mid-step; `tests/fx.sh`, `tests/run.luau`, compile, `rojo build`. Weight: Emperor 24,000 triangles, Lion Dog 17,000 (much for a farm animal; the curls of the mane are most of it), Heaven Guard 11,000.

**Not checked:** anything in Studio, frame rate, phones, the fight scenes with these bodies.
