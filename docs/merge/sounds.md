# Branch `sounds`

**Done**
- `assets/audio/sfx.py` builds all 107 sounds from sines and noise (no samples): `assets/audio/sfx/<moment>.ogg`, mono 44.1 kHz, 1.7 MB. It measures each finished file and marks what is outside its limits. Notes are in D major pentatonic, the same home note as the `music` branch.
- `assets/audio/preview/<group>.wav`: every sound of a group in a row; `contents.txt` there says what plays when.
- `src/shared/SoundBank.luau`: the switch. One line per moment, all 0 now. 0 = the Roblox sound of today, or silence where there was none.
- `src/client/fx/OwnSound.luau` plays ours; `Snd.at(moment, ...)` and `Sfx.play(name, speed, moment)` try it first. Old `Snd.play` calls keep working.
- Dev settings, group "Sounds": loudness of all, strikes, souls, menu and world, ours against Roblox's, pitch, pitch variation, steps.

**To switch our sounds on** (needs Artemis' OK)
1. Listen to the previews. **Nobody has heard these sounds**; they were only measured.
2. Upload the `.ogg` files as Audio for the account or group that owns the game. Check Roblox's monthly upload limit first; if it is under 107, start with the hits (`*_impact`, `*_swing`, `hit_*`), `tap_1` to `tap_7`, `soul_open*`, then the menu.
3. Put each asset id behind its moment in `SoundBank.luau`. A half-filled table is fine.

**Shared files touched**: `Tune.luau` (one block "Sounds"), `Strikes.luau` (existing `Snd.play` lines became `Snd.at`, plus one line for the wind-up and one for `too_weak`), `tests/fx.sh` (SoundBank in the list), single lines in `SoulOpening`, `WorldBoss`, `Gates`, `RareBeam`, `Flow`, `Gain`, `Hud`, `Reward`, `WelcomeBack`, `RareSpawns`, `WorldBosses`, `Travel`.

**To add when merging**
- `walk`: when a foot lands, call `OwnSound.step(position, creature.height)`. It handles distance and crowding.
- `seafinish`, `skyfinish`: swings as `Snd.at(Snd.name(weapon, "swing"), "whoosh", 0.6, 0.9)`. Wind-up and hit already work for TideTrident, AbyssAnchor, CloudFan and StarBow.
- `thunder`: `thunder`, `thunder_drum`. `phoenix`: `phoenix_cry`. New gates: `gate_water`, `gate_heaven`. Nothing plays these five yet.

**Tests**: `python3 tests/sounds.py` (files, table and code agree), `sh tests/fx.sh`.

**Look at in Studio**: with the empty table the game must sound as before. After a first upload: do the wind-ups end as the swing begins, and is ours as loud as what is left of Roblox's?

**Could not check**: how anything sounds; loading and delay of real uploads; a real phone speaker.
