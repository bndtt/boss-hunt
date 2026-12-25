# Merge notes: cheats

**Done:** the real server scripts run in `sh tests/attack.sh` (18 tests) against a cheating client; four holes closed. Details, and what stays possible: `docs/security_review.md`.
**Not done:** nothing was tried in Studio or on a live server.

**Shared files touched**
- `src/shared/Config.luau`: `timing.bossCooldown` = 6, `reach` = 125, `limits`.
- `src/shared/Rules.luau`: `strikeWait` has an optional fifth argument; new `inReach` and `allow`.
- `src/server/Main.server.luau`: `getRecord` counts requests; `standing`, `canReach`; `Strike` checks place and boss cooldown; two new `Record` fields.
- `src/server/WorldBoss.luau`: one comparison, so a NaN position is refused.

**When merging**
- Any new remote (attachments, daily tasks) must use `getRecord` or `act`, or it has no request limit.
- `regions`: `canReach` calls `Layout.region`, `herd` and `boss` on the server. The server must know every open region's layout, also when clients load it late; otherwise strikes there answer `far`.
- `docs/CONTRACT.md`, not changed here: `far` is now also a reason for `Strike`.
- Add `sh tests/attack.sh` to the usual test runs. It loads `Net`, `Save`, `Session`, `Vault`, `Analytics`, `WorldBoss`, `Dev` and four shared modules; a new `require` in the server needs a line in `tests/attack.sh`.

**Look at in Studio**
1. Tap creatures from as far as the client allows on several steps, and all three bosses from the gate side: never a refusal.
2. Use the shrine button, then strike straight away.
3. Beat a boss, wait for its return, beat it again.
4. Dev menu: `tapReach` above about 95 can now be refused by the server unless `Config.reach` grows too. `bossRespawn` below 6 makes the next boss strike wait. Showcase `hunt` may pick a creature that is out of reach.

**Could not check:** how late Roblox really sends a position after a jump, and the cost of a request on a real server.
