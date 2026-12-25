# Boss Hunt: handoff

Updated 2026-12-25, 02:25. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
**Forest, Desert and Lava are playable from start to end**, with eight weapons, power locks, a stats menu, a world boss (the Nine-Tailed Fox) and saves that work in memory. Nothing is published, nothing survives the server closing. All work is committed on `main`; no other branches.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, stopped (Edit mode), normal view, Rojo connected on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis then types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Git:** local repository, no remote, no push. Commit each finished, tested piece.
- **Mouse and keyboard:** ask Artemis before using them.

## New on 2026-12-25
- **Weapons:** Scarab Sickle x6 (Desert shop, 20K), Storm Ring x8 (Sand Colossus), Dragonmaw x12 (Lava shop, 200K), Dragonfang Scythe x16 (Volcano Dragon), each with its own scene. Shop weapons are sold once their region is open.
- **Power locks:** the Desert asks for 5,000 power, Lava for 350,000, besides the boss before. The sign on the veil fills up. A region once opened stays open.
- **After absorbing:** soul drops fly into the power panel, the number climbs, the bar fills and shows the damage gained. **Stats menu:** tap the power panel, T, or D-pad up.
- **World boss:** every 8 minutes, behind the village. A hit is a hit, whatever your power; 3 hits earn its soul. Worth: 2x the gold and 1x the power of the strongest creature that player has beaten. Its nine tail flames are its health.
- **Saves groundwork:** `Save`, `Vault`, offline gold with a welcome-back card, analytics (silent in Studio). The store is memory only.
- **Review fixes:** a cut-off scene leaves nothing behind, a pause between wins against cheaters, steadier model loading, lighter settings on phones.
- **Looks:** ground no longer mirrors the sun; boss scenes keep the camera inside the arena and small scenery steps aside.

## Waiting for Artemis
1. **What gold buys later.** Artemis: cool things in the shop, perhaps weapon attachments (more damage or passives), decided after playing. The simulation's best endless sink is training (+10% damage, each costs double): `.tmp/options/REPORT.md`, part 1.
2. Verdict after playing: weapons and scenes, interface, creatures, the fox, power locks.
3. DataStores stay off. Turning them on, API access and publishing are Artemis' own decisions.

## Checked in Studio, 2026-12-25
- Whole road through real server requests (`road_run`): 137 catches, all seals, locks and rewards, 0 faults. Simulated times: Forest 6:40, Desert 6:28, Lava 6:16, at most 12 fights in a row.
- All eight weapon scenes against bosses in their arenas; the short versions of the four new ones.
- Real play by script: full farm and replacing a resident, boss win, reward and return, power gain, walking into the Desert, winning a rare spawn, the guide while only power is missing.
- World boss: bell, arrival, fight, dying mid-hit, fall, soul, living on the farm, walking off unbeaten.
- Dying during a strike and a soul opening: everything comes back.
- iPhone view with a notch: HUD, shop, stats, soul book, world-boss bar and card, welcome-back card.
- 60 fps on this PC in the plaza, a village with 18 giants, at the fox and in Lava.

## Not checked yet
- Two real players at once; real phones; controller; offline gold after a real rejoin.
- The new farm-full page (Artemis: first only ABSORB or FARM; with a full farm a second page, absorb one resident for 50% and the new one moves in) on a phone and with six residents. Waiting for Artemis' verdict.

## Known problems
- Roblox needs "Allow Mesh / Image APIs" on, and an ID-verified owner, or no model appears in the published game.
- Set in Studio's game settings before launch: server size 8, Avatar type R15.
- In Lava the Magma Turtle is a bigger health jump than the Volcano Dragon (the simulation's only failing check).
- A normal player ends Lava with about 694K gold and nothing to buy.
- Server doesn't check distance to normal creatures, because herds only exist on each client.
- Sounds are Roblox's few built-in ones.

## Next steps, in order
1. **Walking animation (Artemis, 2026-12-25):** creatures must not glide around the farm; their limbs should move a little, nothing fancy. `MOVES` in `src/client/fx/Creatures.luau` already gets `w` (1 while walking): check each species there, and that `Game/Farm.luau`, `Neighbours.luau` and the far mode really play "walk".
1. What Artemis says after playing; then the gold idea.
2. The list under "Not checked yet".
3. Launch must-haves: saving, own sounds, phones, the settings above.
4. After launch: region 4 (Underwater Palace), region 5 (Heavenly Palace), more world bosses.

## Commands
- Compile check and place file: `tools/build.sh`. Tests: `tools/bin/luau tests/run.luau` (also `dev`, `save`, `world`) and `sh tests/fx.sh`
- Photograph a scene: `python3 tools/show.py out.png "strike DragonScythe VolcanoDragon full boss 0 0 0 1 Lava" 1.3 1.9 2.9` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`). Restart Play after changing code; `--keep` leaves it running.
- Photograph places: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|gate 3"`
- Real play by script: `hunt 0.6`, `choose farm [resident to replace]`, `world 6`, `world go`, `world hit 0.6`, `gain 499 1499 ForestKing 5`, `stats full`, `veil 0.6`, `ui welcome 12400 5`: all commands at the top of `src/client/dev/Showcase.client.luau`
- Checks in the running game: `python3 tools/check.py road_run --fresh` (again without `--fresh` until the last boss falls)
- Models: `assets/blender/*.py`; weapons of Desert and Lava in `weapons_boss.py`, the fox in `creatures_world.py` and `souls_world.py`
