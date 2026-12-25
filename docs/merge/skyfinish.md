# Heaven finishing scenes (branch `skyfinish`)

**Done**
- `src/client/fx/strikes/Heaven.luau`: full scene, short scene and wind-up for `CloudFan` and `StarBow`.
  - Cloud Fan, "Two Sweeps of Heaven": the folded fan snaps open; the first sweep throws the giant up through the clouds, it floats before a moon; the second sweep drops it back with lightning.
  - Star Bow, "The Bow That Heaven Draws": the first arrow lights a constellation shaped like his bow; when he draws, the sky draws too, and its arrow falls as a star.
  - Wind-up: the fan opens and clouds circle the hunter; the string is drawn and seven stars light up overhead. Both are complete at 0.55 of the bar, where every weapon already sparkles.
- `tools/film.py <weapon> <species> <full|short> <seconds> <out.png>`: contact sheet of any strike without Studio (camera, timing, models; no particles, glow or avatar pose). Examples: `assets/preview/scene_*.png`.

**Shared files touched**
- `Strikes.luau`: Heaven's scenes are added to `SCENE`, `NIGHT`, `NEAR`; `ctx.undo` is called in `leave()` (puts the lifted giant and the bent bow back after a cut-off); `Strikes.charge` calls the weapon's own wind-up.
- `Tune.luau`: group "Heaven weapons", 14 settings. `tests/fx.luau`, `tests/fx.sh`: both weapons, their wind-ups, and the `strikes` folder.

**When merging**
- Merge `skysouls` too: it holds the models. The scenes use its segments `w1`-`w5` (fan) and `limbU/L`, `strU/L`, `arrow` (bow), and the bow's pivots are copied at the top of `Heaven.luau` (`LIMB_Y` ...). Change them there if the model changes.
- `Weapons.color` for both weapons is only set in `Heaven.luau` when `Weapons.luau` has none.
- `seafinish` may hook into the same places in `Strikes.luau` and may also use `strikes/`; keep both blocks.
- Without the models the tests use the Jade Saber as a stand-in. Neither weapon is in `Config.weapons`, so today's game doesn't offer them.

**Look at in Studio**
`strike CloudFan <creature> full` and `short`, the same with `StarBow`, on a small creature and on a boss: hunter's poses (never seen on a real avatar), whether the bow aims along his arm, brightness of clouds (`cloudWhite`) and stars, speed on a phone (about 80 cloud balls at most on PC).

**Not checked**
Studio, particles, bloom, sound, frame rate, the real Heaven creatures.
