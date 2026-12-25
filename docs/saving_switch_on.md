# Turning real saving on

Today every farm lives in the server's memory and is gone when that server closes. The code that saves for good is finished and switched off. Only you turn it on: it means publishing, and from then on you are responsible for players' data.

Facts below come from Roblox's own documentation, read on 2026-12-25. The menu names on the website may have moved since.

## The switch
One line in `src/server/RealStore.luau`:

```
RealStore.ENABLED = false
```

- `true` saves for good, but only in the published game. **Studio always plays in memory**, whatever the line says, so a test on your PC can never damage a real player's farm.
- For that reason you do **not** need "Enable Studio Access to API Services". Leave it off. Roblox itself warns that it is dangerous for live games.
- `sh tests/store.sh` stops with "RealStore.ENABLED is not false" while the switch is on. That is intended: nobody can leave it on by accident.

## 1. Try it in a private place first
Saves belong to one Roblox experience. A second, private experience has its own empty saves, so nothing there can touch the real game.

1. In `src/server/RealStore.luau`, change `false` to `true` and save the file. Rojo sends it to Studio.
2. In Studio: **File > Publish to Roblox As...**, then **create a new experience**, named for example "Boss Hunt save test". Don't pick the real game. Keep it private.
3. On the Creator Dashboard, set the server size of that place to 8 (there are 8 farms).
4. Change the line back to `false` straight away.
5. Play the test experience from the Roblox website or app, **not** from Studio's Play button.

Tick off:

- [ ] Beat a creature, keep one on the farm, buy a weapon. Wait a minute, leave, wait 10 seconds, join again: everything is there, and the farm has earned a little.
- [ ] Leave right after a catch, without waiting: the catch is there when you return.
- [ ] Leave while a soul is still unopened: it is waiting for you.
- [ ] On the Creator Dashboard, use the option that shuts down all servers while you play. Join again: nothing is missing.
- [ ] Join on a second device with the same account while still playing on the first. You never play in two places with the same farm.
- [ ] Creator Dashboard > the test experience > **Configurations > Data stores manager**: a store `BossHuntFarms_v1` with a key `Player_` followed by your user id.
- [ ] While playing, press F9 and look at the server log: no lines with `[BossHunt] could not save`.
- [ ] Play a few evenings with a friend before going further.

## 2. Turn it on in the real game
1. Set up deletion first (section 4, "Automatic").
2. Change the line to `true` and publish to the real experience.
3. Restart all servers from the Creator Dashboard, so that no old server keeps playing without saving.
4. Join, play two minutes, leave, join again and look at your farm.
5. Commit the change, and adapt the first check in `tests/store.sh` and the test "the switch is off", or they will keep failing.

Never change `RealStore.NAME` or `RealStore.PREFIX` afterwards. Every player would start from nothing (the old saves would still exist under the old name).

Before each later update that changes what is saved, take a snapshot: Roblox's Open Cloud "Snapshot Data Stores", at most once a day. It keeps the newest data from before the update.

## 3. Going back
- **A bad update:** restore the previous version of the place in its version history and restart all servers. The saves stay as they are. If the bad update had raised `Save.VERSION`, the older game refuses those newer saves ("This server is out of date") and leaves them untouched. Then repair the update instead of going back.
- **One damaged farm:** Data stores manager > `BossHuntFarms_v1` > the player's key > choose an earlier version > **Revert**. The player must be offline. Roblox keeps replaced versions for 30 days.
- **Switching saving off again** (line back to `false`, publish, restart): nothing is deleted, but everyone starts with an empty farm that is not kept. Players will think they lost everything. Use this only if saving itself does damage. Switched on again, the old farms come back, without what was played meanwhile.

## 4. When a player asks to delete their data
Roblox sends a message to your inbox, listing the user ids and games, when someone uses their right to be forgotten. You are responsible for deleting that data.

**Automatic (set this up before launch):**
1. Creator Dashboard > the game > **Configurations > Data stores manager > RTBF Deletion > Create Template**.
2. Type **Standard Key**, data store `BossHuntFarms_v1`, scope `global`, key pattern exactly as below (capital U and I):

```
Player_{UserId}
```

3. The example shown must look like `Player_12345`. Click **Create**.
4. When a request comes, check within 30 days that the key is gone.

**By hand** (no template, or a player writes to you directly):
1. Ask them to write from their own Roblox account, so that nobody can delete someone else's farm. Never ask for a password.
2. Look up the user id: the number in the address of their Roblox profile.
3. The player should be offline. If they are playing, their server notices within about a minute, removes them from the game and does not bring the save back.
4. Data stores manager > `BossHuntFarms_v1` > find `Player_` + that number > **Action > Mark for Deletion**. It is deleted for good after a waiting period.
5. Check that the key is gone. If they join again later, they start as a new player.

What is stored about a player: their user id, their farm, their catches, gold, power, weapons, opened regions and the time of the last save. No name, chat or age. Delete messages in which they sent you personal details as well.

## What the code does when something goes wrong
| Problem | What happens |
|---|---|
| Roblox is slow or refuses for a moment | It tries again after 1, 2, 4, then 8 seconds. |
| Saving is down for minutes | The player keeps playing. After 2.5 minutes a message says that saving has trouble, and another when it works again. |
| Loading does not work | After about 3 minutes the player is asked to join again. They never get an empty farm in place of theirs. |
| A server crashes | At most the last minute or so is lost. The farm opens elsewhere after about 2.5 minutes. |
| Same player on two servers | The second waits for the first and gets its last save. |
| A player leaves while saving is down | The server keeps trying for half an hour. If it also shuts down meanwhile, what was played since the last good save is lost, and the server log names the player. |
| A save is damaged or from a newer game version | It is not touched, and the player is asked to join again. |

Roblox gives a closing server 30 seconds; ours uses at most 25. A server of 8 players makes about 8 saves a minute and may make 60 + 40 per player.

## Sources
- [Limits and error codes](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits)
- [UpdateAsync](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore)
- [BindToClose](https://create.roblox.com/docs/reference/engine/classes/DataModel)
- [Data stores and Studio access](https://create.roblox.com/docs/cloud-services/data-stores)
- [Versions and snapshots](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching)
- [Data stores manager](https://create.roblox.com/docs/cloud-services/data-stores/data-stores-manager)
- [Deletion templates](https://create.roblox.com/docs/cloud-services/data-stores/right-to-be-forgotten)
