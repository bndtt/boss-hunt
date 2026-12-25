# Numbers for Underwater and Heaven

Simulated 2026-12-25 with `tools/sim_economy.luau`: whole games from a new player to the last boss, 6 s per fight plus walking. The numbers live in `src/shared/NewRegions.luau`; today's game does not read them.

## Chosen numbers

| Creature | Health | Step | Absorb | Gold/s |
|---|---|---|---|---|
| Pearl Crab | 270M | x1.4 after the Volcano Dragon | 2.6M | 650 |
| Lantern Fish | 730M | x2.7 | 4.4M | 850 |
| Sea Horse | 1.5B | x2.1 | 7M | 1,100 |
| Shark Guard | 2.8B | x1.9 | 11M | 1,400 |
| Tide Kraken | 6.6B | x2.4 | 45M | 1,800 |
| **Sea Dragon King** | 18B | x2.7 | 120M | 2,800 |
| Cloud Ram | 26B | x1.4 | 130M | 3,600 |
| Jade Rabbit | 69B | x2.7 | 210M | 4,700 |
| Storm Crane | 150B | x2.2 | 330M | 6,000 |
| Lion Dog | 270B | x1.8 | 520M | 7,700 |
| Heaven Guard | 630B | x2.3 | 2.2B | 10,000 |
| **Star Emperor** | 1.7T | x2.7 | 5B | 15,000 |

| Weapon | Damage | Price |
|---|---|---|
| Tide Trident | x24 | 2,000,000, sold in Underwater |
| Abyss Anchor | x32 | first win over the Sea Dragon King |
| Cloud Fan | x48 | 10,000,000, sold in Heaven |
| Star Bow | x64 | first win over the Star Emperor |

Power lock: Underwater 15M, Heaven 750M. The weapon damage stayed at its start values.

## Measured (median of 300 games per way of playing)

| From the boss before to this region's boss | Desert (today) | Lava (today) | Underwater | Heaven |
|---|---|---|---|---|
| **Sensible play, taps** | 6:28 | 6:16 | **6:16** | **6:10** |
| fastest / slowest tenth | 5:52 / 7:03 | 5:40 / 6:52 | 5:40 / 6:58 | 5:40 / 6:52 |
| Sensible play, perfect hits | 4:46 | 4:40 | 4:58 | 4:52 |
| Absorbs everything | 7:16 | 7:28 | 7:16 | 7:04 |
| Farms everything | 7:39 | 7:52 | 7:34 | 7:34 |
| Skips the new shop weapon | - | - | 8:27 | 8:10 |
| Takes every world boss (45 s each) | 7:16 | 7:09 | 7:11 | 7:10 |
| Most fights in a row, median / slowest tenth | 12 / 14 | 12 / 13 | 12 / 15 | 12 / 15 |
| Shop weapon bought at | 3:25 | 1:43 | 3:19 | 3:13 |
| Gold left over at the end | 105K | 694K | 3.6M | 20.2M |
| Power at the end | 373K | 16.1M | 766M | 36.1B |

- With taps the region is open as soon as the boss before it falls, also for the slowest tenth. With perfect hits, which need fewer fights, one more fight is missing (0:06), as in Desert and Lava.
- World bosses add time, not power: about one minute per region, while the player needs only 1 or 2 fights fewer.

## Weak spots

- **Leftover gold keeps growing.** The two weapons take the 694K from Lava, but 3.6M and then 20.2M stay unspent. Dearer weapons are not the cure: at 2.5M and 12M they came only 64% and 57% of the way through a region, and 3.4M and 18M were still left. Weapon attachments have to take the rest.
- **12 in a row is exactly the limit.** The slowest tenth reaches 15, mostly on the Shark Guard and the Lion Dog, when the shop weapon comes late.
- **Farming everything buys the shop weapon early** (1:01 and 0:49), and is still slower than sensible play.
- The 45 s per world boss (jump there, fight, soul, jump back) is an assumption. Weapon attachments are not in the simulation. Real players also open menus, so real times will be longer.

## Runs

- Final numbers: 12 ways of playing x 300 games, on two seeds (7,200 games). Seed 20261224 passes every check on the new regions, seed 77001 too (6:22 and 6:16).
- Finding the health took about 45,000 shorter games: each creature's health was moved until it became beatable at its planned minute.
- Still failing, both in today's regions: the Magma Turtle's jump (below), and on seed 77001 the Desert's longest row is 13 instead of 12.

## Proposal: the Magma Turtle (not applied)

Today it has x3.4 the Fire Lizard's health, while the Volcano Dragon has only x2.6 the Bull Demon's. `tools/proposal_magma.luau` holds health that repairs this:

| | Today | Proposal |
|---|---|---|
| Fire Lizard | 2.9M | 3.2M |
| Magma Turtle | 10M | 8.2M |
| Lava Hound | 21M | 19M |
| Obsidian Knight | 45M | 41M |
| Bull Demon | 74M | 74M |
| Volcano Dragon | 190M | 195M |

With it every check passes in all five regions (300 games per way of playing, one seed). Lava takes 6:04 instead of 6:16, Underwater 6:22, Heaven 6:10.

## Run it again

```
nice -n 19 tools/bin/luau tools/sim_economy.luau              # today's regions
nice -n 19 tools/bin/luau tools/sim_economy.luau -a new       # all five
nice -n 19 tools/bin/luau tools/sim_economy.luau -a new magma # all five, with the proposal
```
