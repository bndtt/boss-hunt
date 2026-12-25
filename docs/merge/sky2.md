# sky2: Star Emperor, Lion Dog, Heaven Guard

**Done:** three models (`assets/blender/creatures_heaven2.py`), exported meshes, `INFO` + `MOVES` in `Creatures.luau`, names in `Preload`.
- `StarEmperor` (boss, 60 high, 14.7 from the middle at most): his robe is the night sky; two layers of stars turn around it, armillary rings with planets turn behind him, a small galaxy over one hand, two moons over the other.
- `LionDog` (16 high): mane of rolled golden clouds; one paw rests on a sun ball, which rolls ahead of him when he walks.
- `HeavenGuard` (21 high to the plume): carries the palace gate as his shield, halberd in the other hand.

**Shared files:** `Creatures.luau` (3 lines in `INFO`, one block of 3 functions before `SandColossus`), `Preload.client.luau` (3 names at the end of the list). `sky1` adds its own names there: keep both.

**When merging**
- Nothing in today's game uses these three yet. Config, souls, weapons and `Showcase` DAMAGE entries for them are not in this branch (`balance`, `skysouls`).
- If `walk` changed how `w` works (a value between 0 and 1 instead of 0 or 1), change `if w > 0` in `LionDog`: blend the raised paw and the ball by `w`.

**Look at in Studio**
- Emperor: do the stars stay just outside the robe, and is the beard too bright in neon? Do the feet step under the hem?
- Lion Dog: paw on the ball at rest; the ball jumps 2.6 studs forward when he starts walking.
- Heaven Guard: halberd and gate stay upright and out of the ground while walking.
- All three against the white clouds of the region.

**Not checked:** anything in Studio, frame rate, phones, the fight scenes with these bodies.
