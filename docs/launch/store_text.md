# Store text

Ready to copy. Everything here is true of the game on 2026-12-25: Forest, Desert, Lava, 18 creatures (3 of them region bosses), 8 weapons, 1 world boss. Paste it in Creator Hub → your game → **Publish settings → Game details**.

Before you paste: search roblox.com for the title. I haven't checked which names are taken.

## 1. Title

| | Title | For | Against |
|---|---|---|---|
| **1 (my pick)** | **Boss Hunt: Giant Farm** | Says both halves of the game: hunt bosses, keep giants. "Boss" and "farm" are words people search | A bit plain |
| 2 | **One Hit Giants** | Short, fits every tile, promises the best moment | Says nothing about the farm |
| 3 | **Soul Hunters: Giant Bosses** | Sounds cooler to teenagers | Many games use "soul" and "hunters", so it is harder to find |

- Keep the title once it is chosen: people look for the name they remember.
- No row of emojis, no "[NEW!!!]", no word twice. Roblox can push such games down.

```
Boss Hunt: Giant Farm
```

**Promotional text** (a separate small field, in beta; use it for news instead of changing the title):

```
World boss every 8 minutes
```

## 2. Description

Phones and Google show only about the first 160 characters, so the first two sentences carry everything. The limit is 1,000 characters.

**Version A: use this one while saving isn't switched on yet (private test)**

```
Take down giant mythical bosses in one epic hit, then crack open their souls. Absorb a soul for power, or keep the giant walking around your own farm!

HOW IT WORKS
Pick a creature, hold, and let go at the right moment. A perfect hit does 1.5x damage.
Tap the soul open. Its color climbs from Normal up to Celestial.
Choose: absorb it to get stronger, or farm it to earn gold every second.

WHAT'S INSIDE
- 3 regions on one mountain road: Forest, Desert and Lava
- 18 creatures, from tiny Jelly Spirits to the Volcano Dragon
- 8 weapons, each with its own finishing scene
- Rare golden and giant creatures that appear along the road
- A world boss every 8 minutes: team up against the Nine-Tailed Fox
- Up to 8 players per server, and everyone sees your giants

Play on phone, tablet or computer.
```

**Version B: for the public release, only after saving passed its tests**

```
Take down giant mythical bosses in one epic hit, then crack open their souls. Absorb a soul for power, or keep the giant walking around your own farm!

HOW IT WORKS
Pick a creature, hold, and let go at the right moment. A perfect hit does 1.5x damage.
Tap the soul open. Its color climbs from Normal up to Celestial.
Choose: absorb it to get stronger, or farm it to earn gold every second, even while you're away.

WHAT'S INSIDE
- 3 regions on one mountain road: Forest, Desert and Lava
- 18 creatures, from tiny Jelly Spirits to the Volcano Dragon
- 8 weapons, each with its own finishing scene
- Rare golden and giant creatures that appear along the road
- A world boss every 8 minutes: team up against the Nine-Tailed Fox
- Up to 8 players per server, and everyone sees your giants

Play on phone, tablet or computer. We're a small team: tell us what you want next!
```

"Even while you're away" means half speed for up to 8 hours. If you are really alone, write "I'm a solo developer" instead of "We're a small team".

**Never write:** player numbers or likes we don't have, "the #1 game", invented quotes, "only today" when it isn't, free Robux, codes that don't exist, or the Underwater and Heavenly Palace before they are open.

## 3. Genre

**Simulation → Incremental Simulator.** Roblox describes it as repeating simple actions to raise a counter and unlock new abilities, levels and characters. That is our loop.

The other honest choice is **RPG → Action RPG** ("real-time combat"). I'd avoid it: our fight is one hit, and people who want a long battle would leave quickly, which costs us recommendations. The genre can only be changed once every 30 days.

## 4. Search words

Roblox has no box for search words and ignores hashtags. It reads the title and the description, so the words must be in normal sentences. Already in the text above:

boss, giant, mythical, soul, power, farm, gold, weapons, creatures, dragon, world boss, team up, rare, golden, Forest, Desert, Lava, Nine-Tailed Fox

Good for clip titles and later updates, when they fit: *boss simulator, anime weapons, hammer, scythe, spear, one hit, idle farm, Jingu Bang, Wukong staff*.

Don't add names of other games or anime. It breaks the rules on other people's property, and those visitors leave again.

## 5. Update notes

Three lines are enough: what is new, what is fixed, one thing to try. Fill the square brackets and delete what you don't need.

**New region**
```
NEW: [Underwater Palace]
- [5] new creatures and a boss: [Sea Dragon King]
- [2] new weapons
To get in: beat [Volcano Dragon] and reach [power number] power.
```

**New world boss**
```
NEW WORLD BOSS: [name]
Listen for the bell, then meet behind the village. 3 hits earn its soul.
```

**Small update**
```
UPDATE
- New: [one thing]
- Better: [one thing players asked for]
- Fixed: [one bug, in plain words]
Thanks to everyone who reported it!
```

**Balance change** (say it before players find out themselves)
```
BALANCE
- [Magma Turtle] has less health: [old] to [new]
- Why: too many of you got stuck there.
Your power, gold and farm stay as they are.
```

**Something broke**
```
Sorry! Today's update caused [problem]. We went back to the version before it.
Your power, gold and farm are [safe / being checked]. We'll write here again [when].
```
Only write "safe" after you checked it.

**Servers restart soon**
```
Update in 10 minutes. Your game will move to a new server by itself.
```

## Sources, read 2026-12-25
- [Create and publish games](https://create.roblox.com/docs/production/publishing/publish-games-and-places): names, keywords, spam
- [Game descriptions](https://create.roblox.com/docs/production/publishing/descriptions): first 160 characters, 1,000 limit, no hashtags. Roblox calls this page experimental and meant for selected creators
- [Genres](https://create.roblox.com/docs/production/publishing/experience-genres), [Promotional text, staff post of 2026-11-03](https://devforum.roblox.com/t/beta-promotional-text/4973915)
- Numbers of the game: `src/shared/Config.luau`
