# daily: three small tasks a day, switched off (`Config.daily.on = false`)

**Done:** rules (`src/shared/Daily.luau`), counting and paying on the server, saving, HUD button and panel (`ui/Daily.luau`), tests. Preview: `assets/preview/daily.png` (drawn outside Studio; creature pictures are blank there).
**To try it:** `on = true` in Config. The panel alone, also while off: Showcase `daily 1` to `daily 4`, `daily off`.

**Rules:** a pool of 12, three a day from different groups, never one the player can't do yet. The day turns at 08:00 UTC (`daily.hour`). The choice depends only on user id, day and progress, and is saved. A missed or unfinished day is just replaced; a finished one that was not collected is paid by itself. No streak, no countdown, nothing sold.
**Reward per task:** 60 s of the farm's income when the tasks are given, at least 50 s of the strongest beaten creature's gold: 50 for a new player (150 a day; the Sun Spear is 600). Three tasks = 3 minutes of farm, against up to 240 minutes' worth for a night away: 1.25%.
Simulated (300 runs a line, tasks played and collected): tasks on the first day, and in a second run also a fresh set at every new region, move the medians to a region's boss by at most 6 s of 4:34 to 6:40. The one unkind case is a day that turns with a full farm: up to 3 minutes of it at once, which can buy Dragonmaw early.

**Shared files touched (small blocks):** `Config` (`daily`), `DevSpecs` (4 sliders, only when on), `Save` (optional field `daily`, version stays 1: absent = nothing to migrate), `Session` (type only), `Net` (remote `Daily`), `Main.server` (`ctx.daily`, `newDay`, one line each in pay, Strike, Choose, WorldStrike, the 1 s loop), client `Main`, `Flow`, `StrikeControl` (close it), `Game/Net`, `Hud` (`updateDaily`; `travelButton` became the file-level `newSquare`), `Icons` (`tasks`), `Showcase`.

**When merging**
- `store`: whatever builds `ctx` for Save needs `daily = Daily`, or the tasks are lost on saving.
- `uibugs` adds `openMenu` to the Hud: use it for the daily button too, instead of `if not fighting`.
- `seafinish`/`skyfinish` and new regions need nothing: creatures come from `Config.regions`.
- Two world bosses more: the panel shows the first one's picture for "World boss".

**For CONTRACT.md**
- `Daily` RemoteFunction `(taskId)` -> `(true)` or `(false, reason)`: `bad` (switched off, unknown, unfinished), `gone` (already collected).
- `State.daily: { { id, species?, have, need, reward, claimed } }?`, nil while off; a Tick carries it only while the gold task is running.
- Save: `daily = { day, { { id, have, need, reward, 0 or 1, species? } } }`, kept while switched off so a day can't be paid twice. Souls count when chosen, not when won, so the HUD never gives a reveal away.

**Tests:** `tools/bin/luau tests/daily.luau` (rules, save), `sh tests/daily.sh` (the real server script, off then on).
**Look at in Studio:** creature and world boss pictures in the cards, the ring icon of the two timing tasks (thin line, may look empty), the third square beside the shrine button, collecting with a gamepad.
**Not checked:** anything in Studio, sounds, a real two-server clock difference.
