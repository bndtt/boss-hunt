# Boss Hunt: handoff

Updated 2026-12-24, night. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
**All three launch regions are built: Forest, Desert, Lava.** The road can be played from the first Jelly Spirit to the Volcano Dragon. Palace-style interface, dev menu, soul book, smith and richest-farms board in the plaza, wordless guide for the first minutes, and everyone sees everyone's giants. Session-only: nothing is saved yet.

- Studio is open on `~/Documents/BossHunt/BossHunt.rbxl` with Rojo connected on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis then types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- Local git repository on `main`, no remote. Commit each finished, tested piece. No push.
- Artemis allowed mouse and keyboard for tests in the night of 2026-12-24 (`tools/hand.py`). Say when it starts and stops; ask again another day.

## Waiting for Artemis
1. **Gold is useless after the Forest.** The last farm slots are bought within 2 minutes of the Desert; a normal player ends Lava with about 776K unspent. Needs something to buy: new weapons, more slots, or upgrades.
2. **Which weapons do the Sand Colossus and the Volcano Dragon give?** Every boss should give one; now only the Forest King does. Four candidates are sculpted as pictures only (`assets/preview/weapon_ideas.png`, source `assets/blender/weapon_ideas.py`): Scarab Sickle or Storm Ring for the Colossus, Dragonmaw greatsword or Wingreaper scythe for the Dragon.
3. Verdict on the four weapons, the palace interface and the new creatures.
4. **Length:** Forest 6:40, Desert 6:28, Lava 6:16 (simulated, taps). Longer regions break the rule of at most 12 fights in a row; more creatures or upgrades per region would lengthen them without that.

## Checked in Studio, night of 2026-12-24
- Whole road through real server requests (`tools/check.py road_run`): 128 catches, all seals, gates, region locks, rares per region, rewards once.
- Real mouse and keyboard: strike by tap and by holding, tapping the soul open, Farm and Absorb, shop, Home, F4 dev menu, slider, walking, soul book and its pages, smith, E at a spot, retiring a farm creature.
- Phone view (iPhone with a notch): HUD, choice, shop and all cards fit.
- All new creatures standing, gates lighting and opening, the veil out of the Forest King's arena, five of the six new souls opening, a fight in each region.
- Neighbours' giants (three pretend farms, 18 giants), signs with gold per second.
- 60 fps on this PC everywhere. Every model is loaded about 20 s after joining; the first region comes first.

## Not checked yet
- Two real players at once, and phones as devices (memory and frame rate).
- Winning a rare spawn by hand; replacing a resident in the new look; the open passage after a boss, walked through.
- The boss coming back after a kill.

## Known problems
- The Hammer alone is as fast as both shop weapons. Farming is slower than absorbing everything in the Desert and Lava.
- Server doesn't check distance to a creature, because herds only exist on each client.
- Server size must be set to 8 in Studio's game settings.
- The bell is scenery only (meant for world bosses).
- Sounds are Roblox's few built-in ones.
- On the Remote screen Studio draws only 2560 px wide; the black strip on the right is not the game.

## Next steps, in order
1. Artemis' answers above, then a gold sink and boss weapons.
2. World bosses by the balance rules in the design; simulate rule 3 first.
3. Launch must-haves: saves (then offline gold), sound, phones, analytics.

## Commands
- Compile check and place file: `tools/build.sh`. Rules tests: `tools/bin/luau tests/run.luau`
- Photograph a scene: `python3 tools/show.py out.png "strike JinguBang ForestKing full" 1.0 2.0 2.7` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`)
- Photograph places: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3"` (also `do|herd`)
- Photos from this session: `.tmp/2026-12-24/`
- Checks in the running game: `python3 tools/check.py road_run --fresh` (stops after 52 s; run again without `--fresh` until the last boss falls), `forest_run` or `fight_room`
- Studio-only commands (workspace attribute `Show`): listed at the top of `src/client/dev/Showcase.client.luau`, e.g. `hunt 0.6`, `choose farm`, `shop`, `ui reward`
- Creatures, souls and scenery of a region: `assets/blender/{creatures,souls,scenery}_{desert,lava}.py`; add `-- look` to creatures or scenery for pictures only
- Interface art: `python3 assets/ui/build.py`; icons first with `assets/blender/icons.py`
- Rebuild models and restart live sync: wiki `boss-hunt-tech`
