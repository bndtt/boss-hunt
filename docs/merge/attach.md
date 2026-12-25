# attach: weapon attachments, switched off

**To switch on:** `Config.attachments.on = true`, restart Play. Nobody but a developer should see it before Artemis has.

**Done:** 8 attachments (`Config.attachments.list`), 2 sockets per weapon, gold only, sold from the Desert on. Rules, requests, saves, page behind the shop, picture burst, dev menu numbers. `tools/bin/luau tests/attachments.luau`; `tools/sim_economy.luau -a attachments`.

**New files:** `src/shared/Attachments.luau`, `src/client/ui/{Attach,Sparks}.luau`, `src/client/ui/attachart/*`, `assets/{blender,ui}/attachments.py`, `assets/ui/attachments/*.png`, `tests/attachments.luau`.

**Shared files touched, small blocks**
- `Config` (one block before `timing`), `DevSpecs` (one block, lists nothing while off), `Rules`: `boost` is new, `damage(…, kit?, speciesId?)` and `hint(…, kit?)` have optional last arguments. New callers of either must pass `state.attachments`.
- `Session` (`strike`, `buy`, `fit`, `snapshot`), `Main.server` (`ctx.attachments`, `Fit`), both `Net`, `Data`.
- `Save`: `VERSION = 2`, `migrations[1]` changes nothing. A save is only written as version 2 once it holds an attachment, else as 1. If another branch also makes a version 2: merge both steps into one and check the `version =` line in `pack`. `tests/save.luau`: one test cleared all migrations, now only its own.
- `Shop` (door in the top row, closes and refreshes the page), `Hud`, `Stats`, `Targets`, `Guide` (pass the kit), `Flow` (second hit, bursts), `Art` (looks in `attachart` first), `Showcase` (`attach`, `attach burst OniHorn`), `sim_economy`.

**For `docs/CONTRACT.md`**
- `Buy("attachment", id)`: `owned`, `bad`, `sealed`, `poor`; goes into an empty socket of the weapon in hand. New RemoteFunction `Fit(weaponId, socket, id?)` -> `(ok, reason?)`, no id empties the socket. All `bad` while off.
- `State.attachments = { owned = {[id]: true}, fitted = {[weaponId]: {id or "", id or ""}}, charge = {[id]: wins} }`, nil while off. `StrikeResult.fired = {ids}?`, `.second = true?` (a hit that was too weak won after all; `damage` is then `hp`).
- One attachment serves all of a player's weapons. Bonuses add up, the drum multiplies. Charges move only on wins.

**Look at in Studio, switched on:** the door in the shop's top row beside a long gold number, the page on a small phone, the second hit after a near miss (two scenes in a row, each must give control back), burst position, gamepad.

**Not checked:** anything in Studio. `assets/preview/attachments_page_sketch.png` is drawn from the same offsets by a script, with letters for the small icons; it is not a screenshot.
