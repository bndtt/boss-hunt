# Boss Hunt: handoff

Updated 2026-12-25, 04:24. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Right now
**The road has five regions, playable in Studio: Forest, Desert, Lava, Underwater, Heaven.** 30 creatures, 12 weapons, three world bosses, a rich farm village. Nothing is published, nothing survives the server closing. Everything is on `main`; 29 helper branches were merged on the night of 2026-12-25.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, Rojo on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Merge in a separate folder.** Rojo sends every file in `src` to Studio at once, conflict markers included. Use the worktree `.tmp/wt/integ` (branch `integ`) and fast-forward `main` when the tests pass. The other worktrees in `.tmp/wt` belong to finished helpers and are all merged; they can go (`git worktree remove`), about 2.9 GB.
- **Git:** private GitHub repository `bndtt/boss-hunt` (remote `origin`), first pushed 2026-12-25 at Artemis' request so ChatGPT can read `GAME_STATE.md`. Only `main` is pushed. Artemis says when to push, at the end of each session.
- **Mouse stuck on one side of Studio?** Close and reopen Studio (`tools/reopen.sh`, with Artemis' OK), then Artemis reconnects Rojo. That fixed it on 2026-12-25.
- **Mouse and keyboard:** ask Artemis before using them.

## Switches
| What | Where | Now |
|---|---|---|
| Open regions | `OPEN` in `src/shared/Config.luau` | 5, also for launch |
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

## Waiting for Artemis
1. **The brief from ChatGPT.** Artemis talks with ChatGPT (it reads `GAME_STATE.md` on GitHub) about what "not enough to do" means, monster types, nine boss rarities, trading and how other games keep players. Don't design these alone; build from the brief Artemis brings back.
2. **Playtest.** Artemis has not played the five-region version yet. Expect feedback on pace, scenes and the new creatures.
3. **Listen** to the previews in `assets/audio/preview/` and the tracks in `assets/audio/music/`.
4. **Magma Turtle:** its health jump is bigger than the Volcano Dragon's. A tested fix is ready, not applied: `tools/proposal_magma.luau`. It can go in with the longer regions.
5. **Controller:** Home, shrine and shop need the View button first and nothing says so. The D-pad's left, right and down are free.
6. Selling a world-boss summon for Robux may count as a paid random item, because the soul's rarity is random.

## Checked in Studio, 2026-12-25
- **Whole road through all five regions** by real server requests (`road_run`): 239 catches, all five bosses, no fault in the game. The script's very first check asks before its jump has reached the server and may print one `far`.
- Underwater and Heaven: scenery, gates, their ten creatures and two bosses, full scenes of the four new weapons, the souls of the Sea Dragon King, Star Emperor, Thunder God and Phoenix. Pictures: `assets/preview/studio_*.jpg`.
- Plaza, village, first herd and Lava; the fox, Thunder God and Phoenix arriving in turn; walking in the herds and on a neighbour's farm.

## Not checked yet
- The new world bosses being hit, falling, and living on a farm. The shared souls of the ten new creatures. The four new weapons in the hand while walking. Bubbles and light rays with a player standing in Underwater.
- A full trident scene right after buying it: its water model loads late, and until then the short scene plays.
- Fight cameras against the new gate and trees in the village; a giant landing on a farm.
- The menus of attachments and daily tasks, switched on.
- Phones, controllers and two real players: tested only in imitation (`tests/`). Frame rate on a phone is unmeasured; the counts are in `docs/performance.md`.
- What each helper wanted looked at: `docs/merge/<name>.md`, "Look at in Studio".

## Known problems
- A standing foot still slips 12 to 33% of the ground covered.
- Roblox needs "Allow Mesh / Image APIs" on, and an ID-verified owner, or no model appears in the published game.
- A script that times every hit perfectly wins about 17 times a minute; the fastest honest player about 13. All attacks tried: `docs/security_review.md`.
- Gold: about 694K left after Lava, 3.6M after Underwater, 20M after Heaven, unless attachments are switched on.
- `Save.VERSION` is 2 once a save holds attachments or daily tasks. Older code refuses newer saves.

## Next steps, in order
1. Artemis' playtest feedback, and the brief from ChatGPT.
2. Longer regions, together with the new things to do.
3. The list under "Not checked yet".
4. Launch: `docs/launch/checklist.md`, after its texts are brought up to five regions.

## Commands
- All tests: `tools/bin/luau tests/<run|dev|save|world|attachments|daily|combined|new_regions>.luau` and `sh tests/<attack|client|daily|fx|layout|music|pad|store|together|underwater|walk>.sh`; `sh tests/region.sh Heaven open`. After adding a creature with legs: `python3 tools/soles.py`.
- Compile check and place file: `tools/build.sh`.
- A scene in Studio: `python3 tools/show.py out.png "strike TideTrident SeaDragonKing full boss 0 0 0 1 Underwater" 1.3 1.9 2.9` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`). A scene without Studio: `sh tools/storyboard.sh <weapon> <creature> <full|short|windup>`.
- Places in Studio: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|herd walk Heaven"`. Far regions load only near the player: raise `regionScenery` and `regionNear` first.
- Real play by script: the commands at the top of `src/client/dev/Showcase.client.luau`. World bosses come in list order: `world 3`, again for the next.
- The whole road: `python3 tools/check.py road_run --fresh`, then again without `--fresh` until the last boss falls.
- Economy: `nice -n 19 tools/bin/luau tools/sim_economy.luau`. Results for the new regions: `docs/economy_new_regions.md`.
