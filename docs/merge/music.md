# Branch `music`

**Done**
- `assets/audio/synth.py` (instruments, hall, loudness, limiter) and `assets/audio/music.py` (the compositions). Run `nice -n 19 python3 assets/audio/music.py [track ...]`; `--check` only measures. Finished loops in `assets/audio/music/*.ogg`: `village` (72 bpm), `road` (96), `boss` (140), `world` (128, theme at half speed), `underwater` (66), `heaven` (84). One theme (`THEME`) in all six, each in its own five-note scale.
- `src/client/Game/Music.luau`: picks the track by place, fades, stands in for tracks that are missing, quieter while a soul is open. **Silent and without a button until `Music.ASSETS` has ids.**
- Music switch: a square button on the picture in the stats menu (jade = on, night with a red slash = off).
- `sh tests/music.sh`: 8 tests.

**Not done**
- Nobody has heard the music. Only measured: each about -16 LUFS, peaks below -1 dBTP, no jump at the loop seam, 0 to 3 LU lost below 300 Hz (phone speakers), 69 to 90 s, 1.0 to 1.2 MB. Listen before uploading; balance is one table per track (`return g, {stem: (loudness, echo, low cut)}`).
- The switch is not remembered after leaving: that needs a field in the save.
- Uploading: needs Artemis' OK. Then put the numbers into `Music.ASSETS`.

**Shared files touched** (small, separate blocks)
- `Tune.luau`: group "Music" at the end of the list. `Icons.luau`: icon `music`. `Stats.luau`: `musicSwitch` and its call in `avatar`.
- `Main.client.luau`: require and `Music.start(...)`. `WorldBosses.luau`: `isStanding()`. `Flow.luau`: `Music.hush(true)` before both `Fx.openSoul` calls, `Music.hush(false)` in `cleanup`.
- `tests/roblox.luau`: sounds now know `IsPlaying`; `RunService.Heartbeat`; `Roblox.sound`.

**When merging**
- `regions` may change `Layout.REGIONS`: `Music.at` uses `Layout.REGIONS[i].id/.z`, `Layout.arena` and `Layout.ARENA_RADIUS`. `Underwater` and `Heaven` already have their tracks there.

**Look at in Studio** (after an upload, or put any audio id into all six for a test)
- Village -> road -> boss arena -> back; world boss (`world now`); a soul opening; dying in the middle of one (the music must come back to full).
- The switch on a small phone: it covers the lower left of the avatar picture, not a number.
- `musicVolume` 0.35 is a guess against effects at 0.8.
