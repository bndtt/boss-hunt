# Merge notes: store

**Done:** the real DataStore code, switched off (`RealStore.ENABLED = false` in `src/server/RealStore.luau`), its failure tests, and `docs/saving_switch_on.md` for Artemis. With the switch off, or in Studio at any time, `DataStoreService` is never fetched.

**New files:** `src/server/RealStore.luau`, `src/client/SaveNotice.client.luau`, `tests/store.luau`, `tests/main_store.luau`, `tests/store.sh`, `docs/saving_switch_on.md`.

**Shared files touched:**
- `src/server/Main.server.luau`: the `store = Vault.memory()` line became `RealStore.choose({...})`; `onTrouble` in `Vault.new` sets the player attribute `SaveTrouble`.
- `src/server/Vault.luau` (also in use today, with the memory store):
  - a lock that ran out less than an hour ago is only taken after it was seen unchanged for 20 s;
  - rejoining the same server waits for the older session's last save;
  - the last save is tried for 30 minutes instead of 150 s, and a lost one is reported in the log;
  - a load that failed or was left lets go of a lock it may have set.
- `docs/CONTRACT.md`: Saves groundwork.

**When merging:** if another branch changed `Main.server.luau` around the store, keep `RealStore.choose`. `tests/main_store.luau` runs the real Main with stand-ins: a new `require` or service in Main needs one line in its lists.

**Tests:** `sh tests/store.sh` and `tools/bin/luau tests/save.luau`.

**Look at in Studio:** join, play, leave, join again: works as before, no red lines in the log. For the message, on the server's command bar while playing: `game.Players:GetPlayers()[1]:SetAttribute("SaveTrouble", true)`, then the same with `nil`.

**Not checked:** anything in Studio, the look of that message, and the real DataStoreService (never called). First real check: section 1 of `docs/saving_switch_on.md`.
