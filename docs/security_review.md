# Security review: a cheater against the server

A cheater controls their own client: every remote, any argument, any rate, any order, and the position of their own character. `sh tests/attack.sh` runs the real server scripts (`Main`, `Dev`, `Net`, `Session`, `Vault`, `WorldBoss`) against such a player in a small stand-in for Roblox. Nothing here was tried in Studio or on a live server.

## Holes found and closed
| Hole | Fix | For a player with 300 ms of delay |
|---|---|---|
| Any creature, boss or rare spawn could be struck from anywhere on the map | `Strike` answers `far` when the player is dead or more than `Config.reach` (125 studs) outside the area that creature lives in | The client allows 70 studs from the creature's side and the widest rare has a radius of 26, so 96 is the honest most. The other 29 studs are 1.8 seconds of walking; 300 ms is 5 studs |
| A character moved to a position that is no number (NaN) counted as in reach of the world boss | The comparison now refuses it, there and for creatures | None |
| No limit on requests. 10,000 `Equip` and `GetState` calls sent 5,000 full States | Each player has 60 requests at once and 20 a second (`Config.limits`). Above that every request reads as `busy` | Fast tapping is about 10 a second, and 60 calls held up by a frozen connection still pass |
| A region boss could be beaten again every 3.5 s; the client brings it back only 8 s after its fall | `Config.timing.bossCooldown` = 6 s between wins over the same boss, answered with `busy` | Counted between two arrivals at the server, so a steady delay cancels out. A client told `busy` asks again and keeps its timing |

## Tried, and already safe
| Attack | Result |
|---|---|
| 27 odd values (NaN, infinities, negative, 1e308, wrong types, tables, 200,000 letters, unknown ids) in every pair on seven remotes, no arguments at all, and each one on `Hold` | Refused with a reason, no script error, State unchanged |
| Every request before the save is read, while leaving and after leaving | `busy`, or nil for `GetState` |
| Leaving with a soul waiting, choosing it during the last save, joining again during it, leaving while loading (store made slow) | One soul, one resident, no power gained |
| The same soul chosen twice, another player's soul, a resident retired twice, another player's resident, replacing with a wrong id | `bad` or `full` |
| Two requests at once around a yield | No request handler yields, so each one finishes before the next starts |
| Claimed press of 0.6 s after a shorter, longer or missing one; one press for two strikes | A tap |
| Buying twice, two slots in one moment, beyond the largest farm, without gold, a boss's weapon; equipping one not owned | Refused |
| A rare spawn under a wrong id, as another creature, twice, after leaving and joining again, after it left | `gone` |
| World boss: before it comes, after it ends, from far, faster than its pace | `gone`, `far`, `busy` |
| `Dev` as a normal player, also after setting the `Dev` attribute on one's own client | `bad`. The menu may open on that client, but changes nothing. Even the owner cannot call a boss outside Studio |
| Attributes changed by a client | The server never reads one. A client's changes do not reach the others |
| 300 visits by one player | About 8 KB left |
| 15,000 requests in one second of game time | 23 to 51 ms in standalone Luau and 29 States sent. Roblox's own cost per request is not in this number |

## Still possible
- **Perfect timing by a robot.** A script that sends `Hold`, waits 0.6 s and strikes looks like a very good player. It gains 1.5 times the damage and never better soul odds. The tolerance also accepts a claim of 0.6 s for a press the server measured at 0.45 to 0.75 s.
- **Playing by robot.** It can win about 17 times a minute (3.5 s each); the shortest honest round, 4.4 s, allows about 13. Raising `winCooldown` nearer to 4.4 would start to hit honest players.
- **Moving the character by script.** The client owns its character and the Home and shrine buttons rely on that, so a cheater can jump next to a creature first. The reach check only stops strikes without going there, and being in two places at once. It also reaches the neighbouring step, because an honest tap can.
- **Regions by foot.** Gates are drawn on the client, so a cheater can walk through a closed one. Nothing there can be struck until the region is open to them.
- **Idling at the world boss.** One strike adds a share of 6 health. One active player lands up to 45 taps in its 90 seconds, enough for 7 shares, so a few idlers cannot save it.
- **Many accounts** each earn their own world boss soul. Souls and gold cannot be traded, so this gains nothing.
- **Seeing hidden things.** The rarity and place of a rare spawn are sent to everyone when it appears, as designed.

## Not a cheat, but unfair
A press is compared with the server's clock within 0.15 s. A steady delay cancels out, but when a connection's delay jumps by more than that between press and release, a perfect hit becomes a tap. Widening `timing.tolerance` helps these players and widens the robot's window by as much. I left it.

## Rules for new server code
- Get the record through `getRecord` or `act` in `Main`: both count the request.
- Compare client numbers and positions so that NaN fails: `not (x <= limit)`, not `x > limit`.
- Don't yield between a check and the change it allows. If a real store ever has to answer first, check again afterwards.
