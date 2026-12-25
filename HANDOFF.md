# Boss Hunt: handoff

Updated 2026-12-25, 00:05. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
**All three launch regions are built: Forest, Desert, Lava**, playable from the first Jelly Spirit to the Volcano Dragon. Also built: palace-style interface, dev menu (gear or F4), soul book, smith, richest-farms board, wordless guide for the first minutes, and everyone sees everyone's giants. Nothing is saved between sessions, nothing is published. All work is committed.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, stopped (Edit mode), Rojo connected on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis then types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Screens:** Artemis put Studio on the Remote screen with `remote-hold on` for the night. Don't turn that off. Studio draws only 2560 px there; the black strip on the right is not the game.
- **Git:** local repository on `main`, no remote, no push. Commit each finished, tested piece.
- **Mouse and keyboard:** allowed for tests in the night of 2026-12-24 only. Ask again before using `tools/hand.py`.

## Waiting for Artemis
1. **What should gold buy after the Forest?** The last farm slots are bought early in the Desert; a normal player ends Lava with about 776K unspent.
2. **Boss weapons.** Every boss should give one; now only the Forest King does. Four candidates, pictures only: `assets/preview/weapon_ideas.png` (source `assets/blender/weapon_ideas.py`). Sand Colossus: Scarab Sickle or Storm Ring. Volcano Dragon: Dragonmaw greatsword or Wingreaper scythe. We suggested Storm Ring and Dragonmaw. A chosen one still needs exporting, a held pose and its own finishing scene in `fx/Strikes`.
3. **Length:** Forest 6:40, Desert 6:28, Lava 6:16 (simulated, taps). Longer with the same creatures breaks Artemis' rule of about 12 fights in a row.
4. Verdict on the four weapons, the interface and the new creatures, after playing.

**A simulation of these choices was still running** when this was written: gold options, world-boss rewards, region lengths. Read `.tmp/options/REPORT.md`; its first line says IN PROGRESS or COMPLETE. The helper lives in the old chat and stops if that is closed. If the report is unfinished, don't trust it: start that analysis again.

## Checked in Studio, night of 2026-12-24
- Whole road through real server requests (`tools/check.py road_run`): 128 catches, all seals, region locks, a rare per region, boss rewards once, 0 faults.
- Real mouse and keyboard: strike by tap and by holding, tapping the soul open, Farm and Absorb, shop, Home, dev menu and slider, walking, soul book and its pages, smith, E at the book, retiring a farm creature.
- Phone view (iPhone with a notch): HUD, choice, shop, timing bar, rare, retire and reward cards fit. The soul book and guide were not looked at there.
- New creatures, gates lighting and opening, the veil out of the Forest King's arena, six of the seven new souls opening, fights in Desert and Lava.
- Three pretend farms with 18 giants, signs with gold per second; the board with made-up players; guide arrow and ground arrows.
- 60 fps on this PC in all regions (before the book, board and guide). All models are loaded about 20 s after joining, first region first.

## Not checked yet
- Two real players at once; phones as real devices (memory, frame rate).
- The Wild Boar's new acorn soul opening; the guide's ring on a creature that needs a timed hit.
- Winning a rare spawn by hand; replacing a resident in the new look; walking through the open passage after a boss; a boss coming back after a kill.

## Known problems
- The Hammer alone is as fast as both shop weapons. Absorbing everything is faster than farming in the Desert and Lava.
- Server doesn't check distance to a creature, because herds only exist on each client.
- Server size must be set to 8 in Studio's game settings.
- The bell is scenery only (meant for world bosses). Sounds are Roblox's few built-in ones.
- In tests, never make a choice through `Net.Choose` while the game's own Absorb/Farm menu is open: the menu stays stuck. Use the showcase command `choose farm`.

## Next steps, in order
1. Artemis' answers above, then build the gold sink and the boss weapons.
2. The short list under "Not checked yet".
3. World bosses by the balance rules in the design, with the simulated reward.
4. Launch must-haves: saves (needs Artemis' OK for DataStores; then offline gold), sound, phones, analytics.

## Commands
- Compile check and place file: `tools/build.sh`. Rules tests: `tools/bin/luau tests/run.luau`
- Photograph a scene: `python3 tools/show.py out.png "strike JinguBang ForestKing full" 1.0 2.0 2.7` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`)
- Photograph places: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3"` (also `do|herd`)
- Photos of the night: `.tmp/shots/` (not in git)
- Checks in the running game: `python3 tools/check.py road_run --fresh` (stops after 52 s; run again without `--fresh` until the last boss falls), `forest_run` or `fight_room`
- Studio-only commands (workspace attribute `Show`): listed at the top of `src/client/dev/Showcase.client.luau`, e.g. `hunt 0.6`, `choose farm`, `shop`, `ui reward`
- Creatures, souls and scenery of a region: `assets/blender/{creatures,souls,scenery}_{desert,lava}.py`; add `-- look` to creatures or scenery for pictures only
- Interface art: `python3 assets/ui/build.py`; icons first with `assets/blender/icons.py`
- Rebuild models and restart live sync: wiki `boss-hunt-tech`
