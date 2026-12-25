# Merge notes: servermerge

Holds `cheats`, `store`, `daily` and `attach`, merged and tested together. Merge this branch instead of those four. All three switches stay off: `RealStore.ENABLED`, `Config.attachments.on`, `Config.daily.on`.

**Changed on top of the four branches**
- `Main.server`: the farm stops when its owner leaves. `store` tries the last save for up to 30 minutes, and every try paid the farm again at the full online rate. `Record.paidOn` is the moment the save is stamped with.
- `Main.server`: the `Daily` remote goes through `act` also while off, so it is counted like the others.
- `Save`: one version 2 for attachments and daily tasks together. A save with neither is still written as version 1. `daily` had stayed at version 1, where an older server would have dropped the day's tasks and let them be paid twice.
- `Daily`: which tasks a player can do counts their attachments.
- `docs/CONTRACT.md`: everything the four notes asked for.

**Tests:** `run`, `dev`, `save`, `world`, `attachments`, `daily`, `combined` (new: every older save shape under every pair of switches) with `tools/bin/luau tests/<name>.luau`; `attack`, `daily`, `fx`, `store` with `sh tests/<name>.sh`.
A new shared module that `Main` requires needs a line in `tests/attack.sh`, `tests/daily.sh` and `tests/main_store.luau`.

**When merging the rest**
- `uibugs` adds `openMenu` to the Hud: use it for the daily button too.
- `regions`: `canReach` in `Main` needs `Layout.region`, `herd` and `boss` of every open region on the server, or strikes there answer `far`.
- New callers of `Rules.damage` or `Rules.hint` pass `state.attachments`.

**Look at in Studio:** the lists in `cheats.md`, `store.md`, `attach.md` and `daily.md`. First with everything off: strike, choose, buy, leave and join again.

**Not checked:** anything in Studio, the menus of both prototypes, the real DataStoreService.
