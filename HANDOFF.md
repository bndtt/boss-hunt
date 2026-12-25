# Boss Hunt: handoff

Updated 2026-12-25, 16:58. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Your job now
**Keep building new worlds and creatures.** Artemis, 2026-12-25: "keep building new worlds and mobs, i will play test later". Names and looks are yours ("just build, surprise me"), finish one region before the next, keep them locked, **no new mechanics and no new weapons**.

- **How: `docs/new_region.md`**, the whole recipe with sizes, numbers and traps. Seven regions were made with it in one day.
- **Finish region 13, the Storm Isles, first** (section below): its six creatures are done, the rest is not.
- After that, not discussed with Artemis: a kingdom of sweets (pastel, made for kids); a jungle of ruins.
- After each region: commit, fast-forward `main`, look at it in Studio, update this file and `GAME_STATE.md`, and show Artemis the Studio photos.

## Region 13, Storm Isles (`Storm`): half done
**Done, on `main`:** `assets/blender/storm_kit.py`, `creatures_storm1.py`, `creatures_storm2.py`; models, `INFO`, `GAIT`, `MOVES` and soles of all six; walk test passed three times, walk pictures looked at. Not seen in Studio.

| Creature | Idea |
|---|---|
| `BottleImp` Bottle Imp | keeps a whole storm in his glass belly |
| `CaptainGull` Captain Gull | stole the captain's hat; one wooden leg, a fish in his beak |
| `ThunderRay` Thunder Ray | a rain cloud shaped like a manta, lightning under it |
| `HollowDiver` Hollow Diver | nobody is inside the suit; something is |
| `LighthouseCrab` Lighthouse Crab | carries a lighthouse with turning beams |
| `DrownedJunk` Drowned Junk (boss) | a sunken ship that rows itself over land; the crew doesn't know |

**To do, steps 5 to 11 of the recipe:** `souls_storm.py` (two souls), `scenery_storm.py` with gate, `regions/Storm.luau` twice, `python3 tools/region_add.py Storm <soul> <boss soul> "BottleImp=Bottle Imp" ...`, tests, Studio, notes. Until `region_add.py` has run, `Locked.server.luau` doesn't know these six, so players would download them; harmless while nothing is published.

**Plan (free to change).** Look: grey sea fog in daylight, where only lanterns glow: lime (`GHOST`), lightning yellow, a little red. Mood with `sky = "day"` and thick grey haze (try haze 6 to 9, density 0.4, live with `region_mood.py`).
- Steps: wreck beach (broken mast, bent palms, half a bow, ship's ribs), harbour (crane, lantern masts, dock house, drying nets), strait as pool (waterspout, frozen wave with `crest()`, sea arch, rowing boat), graveyard of anchors (giant anchors, ship's bell, cannons, tentacle), eye of the storm (lightning rods, basalt columns, storm drums).
- Edges: basalt columns with waves at their feet. Far: wrecks with lime lamps, sea stacks. Behind the arena: a fortress of piled-up wrecks with a lighthouse on top.
- Gate: two masts for posts, doors of ribbed sail (`battensail()`), a ship's wheel across both doors that splits when they open.

## Right now
**The road has five regions, playable in Studio: Forest, Desert, Lava, Underwater, Heaven.** 30 creatures, 12 weapons, three world bosses, a rich farm village. **Seven more regions are built and locked: Underworld, Celestial, Frozen Peaks, Spirit Festival, Clockwork City, Ink Scroll, Giant's Garden** (42 creatures, see below). Nothing is published, nothing survives the server closing. Everything is on `main`, which is ahead of GitHub. **Artemis said on 2026-12-25 that the next agent can push `main` once, at the start** (`git push origin main` in the main folder), so ChatGPT sees the new worlds. Remove this sentence afterwards; later pushes need a new OK.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, Rojo on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Until the playtest and the ChatGPT talk: only regions and creatures, no new mechanics** (Artemis, 2026-12-25). Names and looks are the agent's choice; weapons for the new regions come later, after Artemis' feedback on the current ones.
- **Merge in a separate folder.** Rojo sends every file in `src` to Studio at once, conflict markers included. Use a worktree under `.tmp/wt` (the last one is `worlds`, equal to `main`) and fast-forward `main` when the tests pass. The other worktrees in `.tmp/wt` belong to finished helpers and are all merged; they can go (`git worktree remove`), about 2.9 GB.
- **Git:** private GitHub repository `bndtt/boss-hunt` (remote `origin`), first pushed 2026-12-25 at Artemis' request so ChatGPT can read `GAME_STATE.md`. Only `main` is pushed. Artemis says when to push, at the end of each session.
- **Mouse stuck on one side of Studio?** Close and reopen Studio (`tools/reopen.sh`, with Artemis' OK), then Artemis reconnects Rojo. That fixed it on 2026-12-25.
- **Mouse and keyboard:** ask Artemis before using them.

## Switches
| What | Where | Now |
|---|---|---|
| Open regions | `OPEN` in `src/shared/Config.luau` | 5, also for launch. More only once those regions have weapons |
| Real saving (DataStore) | `RealStore.ENABLED` | off; how to turn it on: `docs/saving_switch_on.md`. Artemis decides |
| Weapon attachments | `Config.attachments.on` | off, prototype |
| Daily tasks | `Config.daily.on` | off, prototype |
| Own sounds, own music | `src/shared/SoundBank.luau`, `Music.ASSETS` | no ids yet, so the built-in sounds play. Nobody has listened to them. Uploading is Artemis' decision |

## Decided at the end of the session, 2026-12-25 (not built yet)
1. **Longer regions.** The road takes about half an hour because every region is tuned to 6-7 minutes. Artemis wants the Forest to stay at about 7 minutes and each later region to be clearly longer; "7, 15, 30, 60 and 120 minutes, about 4 hours in total" was the example Artemis said yes to. Simulate with `tools/sim_economy.luau`. Longer must not mean more repeats of the same fight, so do it together with whatever gives players more to do.
2. **Launch with all five regions** (replaces "Forest, Desert and Lava first"). `OPEN` stays 5. The launch texts still describe three regions, eight weapons and one world boss: `docs/launch/`.
3. **Icon C:** `assets/store/icon_c.png`, the dark fox on teal. Uploading still needs Artemis.
4. **Trading: yes.** The rules are still open. It needs real saving first.
5. **Pushing:** Artemis says when, at the end of a session.

## The seven locked regions
| | Creatures | Boss | Look |
|---|---|---|---|
| 6 Underworld | Candle Imp, Grave Toad, Ferryman, Skull Spider, Soul Warden | Soul Judge | night, teal fire, red lilies |
| 7 Celestial | Planet Snail, Moon Moth, Star Stag, Eclipse Keeper, Nova Samurai | Star Whale | space, planets, a black hole |
| 8 Frozen Peaks | Snow Monkey, Tusk Seal, Frost Owl, Lantern Yeti, Snow Maiden | Glacier Mammoth | sunny winter afternoon |
| 9 Spirit Festival | Umbrella Imp, Drum Tanuki, Koi Kite, Mask Dancer, Firework Oni | Fortune Cat | evening, lanterns, fireworks |
| 10 Clockwork City (`Clockwork`) | Tea Page, Wooden Ox, Cog Peacock, String Ronin, Hour Golem | Clockwork Empress | bright toy town, brass and turquoise |
| 11 Ink Scroll (`Ink`) | Blot, Paper Tiger, Stamp Lion, Scroll Serpent, Mountain Elder | Ink Qilin | black ink on paper, one red, white sky |
| 12 Giant's Garden (`Garden`) | Dew Ladybug, Toadstool Caterpillar, Thorn Bee, Peony Snapper, Orchid Mantis | Scarecrow King | a garden seen by an ant |

- **Done for each:** scenery, gate, light, creatures with walks, a shared soul and a boss soul (both open with the usual "shards fly"; no trick of their own, because nine boss rarities may change the opening).
- **Missing before one can open:** a shop weapon and a boss weapon (twice as strong each time) with finishing scenes, a power check of its first numbers with `tools/sim_economy.luau`, music, and the tests that count on five regions.
- **Look at them in Studio:** `sh tools/region_studio.sh 12 .tmp/x.png` from the main folder opens it, photographs it and locks it again. Photos: `assets/preview/studio_{underworld,celestial,frozen,festival,clockwork,ink,garden}*.jpg`.
- **Players don't download them:** `src/server/Locked.server.luau` removes the models of locked regions when the server starts. Checked in Studio.
- **Designs left out on purpose:** figures close to a living religion (a four-armed monk), a totem pole, a fan that looked like the Rising Sun flag.

## Waiting for Artemis
1. **The brief from ChatGPT.** Artemis talks with ChatGPT (it reads `GAME_STATE.md` on GitHub) about what "not enough to do" means, monster types, nine boss rarities, trading and how other games keep players. Don't design these alone; build from the brief Artemis brings back.
2. **Playtest.** Artemis has not played the five-region version yet. Expect feedback on pace, scenes and the new creatures, and on the photos of the seven locked regions.
3. **Listen** to the previews in `assets/audio/preview/` and the tracks in `assets/audio/music/`.
4. **Magma Turtle:** its health jump is bigger than the Volcano Dragon's. A tested fix is ready, not applied: `tools/proposal_magma.luau`. It can go in with the longer regions.
5. **Controller:** Home, shrine and shop need the View button first and nothing says so. The D-pad's left, right and down are free.
6. Selling a world-boss summon for Robux may count as a paid random item, because the soul's rarity is random.

## Checked in Studio, 2026-12-25
- **The seven locked regions:** most steps, the gates and all bosses in their arenas; the Star Bow's scene against the Glacier Mammoth; the Fortune Cat's soul up to Rare; a Skull Spider landing on a farm. Heaven unchanged with five regions open.
- **Whole road through all five regions** by real server requests (`road_run`): 239 catches, all five bosses, no fault in the game. The script's very first check asks before its jump has reached the server and may print one `far`.
- Underwater and Heaven: scenery, gates, their ten creatures and two bosses, full scenes of the four new weapons, the souls of the Sea Dragon King, Star Emperor, Thunder God and Phoenix. Pictures: `assets/preview/studio_*.jpg`.
- Plaza, village, first herd and Lava; the fox, Thunder God and Phoenix arriving in turn; walking in the herds and on a neighbour's farm.

## Not checked yet
- In the locked regions: walking through by hand, the other souls and bosses in a fight, a farm full of the new giants, frame rate. Counted: 160,000 to 255,000 triangles for a whole region, Heaven has 209,000. The shared and boss souls of regions 10 to 12 were only seen in Blender; so were the darker stairs of regions 11 and 12, changed after their photos.
- The new world bosses being hit, falling, and living on a farm. The shared souls of the ten new creatures. The four new weapons in the hand while walking. Bubbles and light rays with a player standing in Underwater.
- A full trident scene right after buying it: its water model loads late, and until then the short scene plays.
- Fight cameras against the new gate and trees in the village; a giant landing on a farm.
- The menus of attachments and daily tasks, switched on.
- Phones, controllers and two real players: tested only in imitation (`tests/`). Frame rate on a phone is unmeasured; the counts are in `docs/performance.md`.
- What each helper wanted looked at: `docs/merge/<name>.md`, "Look at in Studio".

## Known problems
- Saved power and gold stop at 9e15 (`LARGEST` in `src/server/Save.luau`), and one Fortune Cat is worth 1.8e16. Harmless while saving is off and region 9 is locked; raise it before that region opens.
- A standing foot still slips 12 to 33% of the ground covered.
- Roblox needs "Allow Mesh / Image APIs" on, and an ID-verified owner, or no model appears in the published game.
- A script that times every hit perfectly wins about 17 times a minute; the fastest honest player about 13. All attacks tried: `docs/security_review.md`.
- Gold: about 694K left after Lava, 3.6M after Underwater, 20M after Heaven, unless attachments are switched on.
- `Save.VERSION` is 2 once a save holds attachments or daily tasks. Older code refuses newer saves.

## Next steps, in order
1. **Finish region 13, then go on, for as long as Artemis hasn't playtested** (see "Your job now").
2. Artemis' playtest feedback, and the brief from ChatGPT. Both go before new regions as soon as they arrive.
3. Longer regions, together with the new things to do.
4. The list under "Not checked yet".
5. Launch: `docs/launch/checklist.md`, after its texts are brought up to five regions.

## Commands
- All tests: `sh tests/all.sh` (three minutes); with a number behind it, on a copy with that many regions open. One region: `sh tests/region.sh Heaven open`. After adding a creature with legs: `python3 tools/soles.py`.
- Compile check and place file: `tools/build.sh`.
- A scene in Studio: `python3 tools/show.py out.png "strike TideTrident SeaDragonKing full boss 0 0 0 1 Underwater" 1.3 1.9 2.9` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`). A scene without Studio: `sh tools/storyboard.sh <weapon> <creature> <full|short|windup>`.
- One Blender file: `sh tools/blender.sh creatures_storm1.py -- look back BottleImp`; a sheet of pictures: `sh tools/sheet.sh .tmp/x.png BottleImp CaptainGull`.
- A region's scenery: `sh tools/region_build.sh Frozen frozen [night]` exports, checks and draws it; `python3 tools/region_cost.py FrozenScenery .tmp/frozen.txt` says what weighs most. Light tried live: `tools/region_mood.py`.
- Places in Studio: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|herd walk Heaven"`. Far regions load only near the player: raise `regionScenery` and `regionNear` first.
- Real play by script: the commands at the top of `src/client/dev/Showcase.client.luau`. World bosses come in list order: `world 3`, again for the next.
- The whole road: `python3 tools/check.py road_run --fresh`, then again without `--fresh` until the last boss falls.
- Economy: `nice -n 19 tools/bin/luau tools/sim_economy.luau`. Results for the new regions: `docs/economy_new_regions.md`.
