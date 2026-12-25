# Boss Hunt: handoff

Updated 2026-12-24, about 16:10. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
The game moved from one arena to the **mountain road**: farm village (8 plots), plaza, five Forest steps with roaming herds, a boss gate with five seals, the Forest King's arena, and a palace on the horizon. The Forest is written end to end, but **only partly tested** (below). Desert and Lava are designed, not started.

- Studio is open on `~/Documents/BossHunt/BossHunt.rbxl`, in Edit mode, with **Rojo connected on port 34873**. The `.rbxl` file itself is old: after closing Studio, run `tools/build.sh` before opening it again. When reconnecting, Artemis must type 34873 over the suggested 34872; no popup appears.
- No git repository exists yet. **Artemis allowed one (2026-12-24):** create it locally, ignore `.tmp/` and `__pycache__/`, make a first commit, then commit each finished, tested piece. No remote, no push.
- Artemis said yes on 2026-12-24 to the creature list, the five-seal gate, and building road, village and Forest.

## Checked in Studio 2026-12-24
- World, village, owner signs, gate with 0, 3 and 5 seals, all five Forest creatures standing, a Jade Saber kill on the Bamboo Bear.
- One short run with the new herd code: Jelly Spirits roam step 1, name tags, seals under the goal bar and Home button show, 60 fps on this PC, no script errors.
- Before the road: all older soul openings, absorb, farm landing, glow, and the old loop through real server requests.
- `tests/run.luau`: 40 of 40 pass. All scripts compile.

## Not checked yet, do this first
1. **A whole Forest run:** hit, open, absorb, farm and retire on the road; seals lighting; the gate opening after the fifth; Forest King; Jingu Bang. `.tmp/2026-12-24/server_loop_old_ladder.luau` did this for the old arena; adapt it (seals, rare ids).
2. **Strikes near the end of a step:** the player is placed creature radius + 12 studs away, at the creature's height, and may end up over the edge or in a ramp. Check every weapon, and large rares.
3. Soul openings of the Wild Boar and Bamboo Bear (`SoulBamboo`).
4. Rare spawn: beam, notice, countdown, one win per player. Timing is in `Config.rare`.
5. Creatures returning after a kill, the boss when near, farm size cap (Colossal Forest King), Home and shrine buttons.
6. Real clicks, and the phone layout (667x375): "Current device" menu in Studio. On a wide window, name tags already overlap the power box on the left and touch the seals.

## Known problems
- **Other players can't see your giants.** Artemis wants everyone to see them; residents are only drawn for their owner.
- **Too many repeats:** 13-15 fights in a row per creature (simulated 9:03 with taps, 6:39 with perfect hits). Artemis wants it shorter, see step 3.
- `fx/Picture` redraws every small picture all the time; about a dozen at once is a risk on phones. Add a still option.
- Server doesn't check distance to a creature, because herds only exist on each client.
- Server size must be set to 8 in Studio's game settings.
- Smith, soul book, bell and board are scenery only. The Boar shares the Bull Demon's soul.
- Sounds are Roblox's few built-in ones.

## Next steps, in order
Artemis wants all of 3, 4 and 5 "and more" after the Forest works; the order here is ours.
1. Create the git repository and first commit.
2. The checks above. Fix what's wrong.
3. **Shorten the Forest to about 7 minutes with taps** (Artemis chose this), about 10-12 fights per creature. Retune in `Config.luau` with `tools/sim_economy.luau`.
4. **Dev menu:** sliders for everything in `src/shared/Tune.luau`, usable while playing, for the owner or Studio only. Numbers in `Config.luau` live on the server and need a protected request.
5. **Show other players' giants** on their farms. Then the **Desert** (5 creatures, boss, souls, theme, gate), then Lava. Lists in `boss-hunt-design`.
6. Artemis hasn't judged the weapons yet. Ask again once they have tried all four, then polish the weakest.
7. Retune the economy per region, then world bosses by the balance rules in the design.
8. Launch must-haves: saves (then offline gold), sound, phones, first-minute guidance, analytics.

## Commands
- Compile check and place file: `tools/build.sh`. Rules tests: `tools/bin/luau tests/run.luau`
- Photograph a scene: `python3 tools/show.py out.png "strike JinguBang ForestKing full" 1.0 2.0 2.7` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`)
- Photograph places: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3"` (also `do|herd`)
- Photos from this session: `.tmp/2026-12-24/`
- Rebuild models and restart live sync: wiki `boss-hunt-tech`
