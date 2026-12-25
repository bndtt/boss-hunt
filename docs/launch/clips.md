# Ten short clips

Vertical, 10 to 20 seconds each, for TikTok and YouTube Shorts. You record and post them; nothing here is posted by an agent.

## Staying honest
The staged commands below can force any result. That is fine for showing what exists, not for pretending luck.
- Never write "I just got a Celestial!" over a forced one. Write "this is what a Celestial looks like".
- Real chance of a Celestial: 0.05%, about 1 in 2,000 souls. Rare enough to be interesting when you say it out loud.
- No invented player numbers, no "only today", no sped-up damage numbers.

## How to stage a scene
Works in Studio only.

1. Open the game in Studio, press **Play**, and wait until your character stands in the village and everything has loaded.
2. Open the command bar (**Window → Command Bar**; older versions: **View** tab). It must run on the **Client**: if Studio shows a Client/Server switch, choose Client.
3. Paste a line and press Enter:

```
workspace:SetAttribute("Show", "strike DragonScythe VolcanoDragon full boss 0 0 0 1 Lava")
```

4. To play something else, replace only the words inside the second pair of quotes. The lists below give exactly those words.
5. `open` keeps the soul on screen until you close it:

```
workspace:SetAttribute("Close", true)
```

Good to know:
- `strike`, `open`, `absorb`, `farm`, `herd` and `gate` hide all menus: perfect for clips. `hunt`, `world`, `neighbour`, `ui` leave them on, including your gear button at the top. Players don't have that button, so cut it out of the picture.
- Play every strike **twice** and record the second. The first time, a big model may not be loaded yet and you get the short version.
- The first number in `open`, `absorb` and `farm` is the rarity (1 Normal to 7 Celestial), the second is the size (1 Normal to 4 Colossal).

## How to record
- You have **OBS** installed: capture the Studio window, 60 pictures per second. In OBS → Settings → Video, set the canvas to `1080x1920`, then drag and enlarge the game picture until the giant fills the height.
- Even sharper: make Studio's game view tall and narrow by dragging the side panels wider before you press Play. The sides disappear anyway. I haven't tried this one; the scenes were made for wide screens, so check that nothing important is cut off.
- Record a few seconds extra before and after. Cut in **Kdenlive** (also installed).
- Big text, at most 6 words, in the upper third. The bottom and the right edge are covered by TikTok's and YouTube's own buttons.
- Sound: use the game's own hits. Wait for our own music before posting, or pick a track inside the app. A song from the internet can get the clip muted.
- The seconds below are targets. I read the scenes in the code but didn't measure them, so stretch or cut to make the hit land on the right second.

---

## 1. One hit
**Stage:** `strike DragonScythe VolcanoDragon full boss 0 0 0 1 Lava`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the dragon fills the screen, the hero is tiny | ONE HIT. |
| 1-4 | The scythe glows, the leap in front of the burning moon | *(none: let it breathe)* |
| 4-6 | The cut. Silence. The red line opens | *(none)* |
| 6-9 | It bursts, the soul stays behind | The Volcano Dragon |
| 9-12 | The first second again, slower | Boss Hunt on Roblox |

## 2. Don't stop tapping
**Stage:** `open VolcanoDragon 7 3`, and tap yourself, slowly

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the first crack, already moving | How far does it go? |
| 1-9 | One tap about every 1.2 seconds, the color climbs each time | *(small: the rarity's name)* |
| 9-12 | Last tap, black silhouette, the giant | CELESTIAL: 1 in 2,000 |
| 12-14 | Hold on the giant | What was your best? |

Pin this comment: "Staged to show it. The real chance is 0.05%."

## 3. Power or gold?
**Stage:** real play. Stand near a creature you can beat, then `hunt 0.6`. Tap the soul open and stop on the ABSORB / FARM page. Record both endings: `choose absorb`, and in a second round `choose farm`.

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the two big buttons | You can only pick ONE |
| 1-5 | Absorb: the soul flows in, the power number climbs | Stronger now |
| 5-10 | Farm: the creature walks on your farm, gold comes in | Gold every second |
| 10-13 | Back to the two buttons, frozen | ABSORB or FARM? |

A question people can answer with one word gets comments.

## 4. The neighbour
**Stage:** `home`, then `neighbour 3` (puts six giants on farm 3). Walk past small farms first and turn the camera slowly.

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** giant legs behind a small fence | My neighbour is showing off |
| 1-5 | Camera tilts up to the Colossal Forest King | *(none)* |
| 5-9 | Your own farm with one little Jelly Spirit (catch one for real: `hunt`, then `choose farm`) | Mine: |
| 9-12 | Back up to the giant | I need a bigger boss |

Record it after the walking animations are merged: creatures that glide look unfinished. It is a staged neighbour, so write it as a joke, not as "a real player's farm".

## 5. Too weak
**Stage:** first `strike JadeSaber VolcanoDragon weak boss 0 0 0 1 Lava`, then `strike DragonScythe VolcanoDragon full boss 0 0 0 1 Lava`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the hero runs at the dragon with the first saber | First weapon vs last boss |
| 1-4 | The blow bounces off | Nope. |
| 4-5 | Black, one drum hit | *(LATER)* |
| 5-10 | The scythe, the full scene | Try me now |
| 10-12 | The soul glows alone | Boss Hunt on Roblox |

## 6. Eight weapons, one dragon
**Stage:** run `strike <weapon> VolcanoDragon full boss 0 0 0 1 Lava` eight times, with `JadeSaber`, `SunSpear`, `ThunderHammer`, `JinguBang`, `ScarabSickle`, `StormRing`, `Dragonmaw`, `DragonScythe`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the hit of the Thunder Hammer | Which one is yours? |
| 1-15 | About 1.8 seconds each: only the best moment of every scene | 1 to 8, one number at a time |
| 15-18 | All eight in a grid (`assets/preview/weapons.png` shows the first ones) or the scythe again | Comment a number |

This clip takes the most cutting. Do it once you have footage from 1 and 5.

## 7. The bell
**Stage:** `world 6` (bell for 6 seconds), then `world go`, then `world hit 0.6` several times with 2 seconds between

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the sky goes dark over the village | When the bell rings, run |
| 1-5 | Running to the place behind the village | *(none)* |
| 5-9 | The Nine-Tailed Fox steps out, camera from low down | Nine tails. One of you isn't enough. |
| 9-14 | Hits; a tail flame goes out | Everyone fights together |
| 14-16 | Cut on a hit | Every 8 minutes |

If you have testers, record this one with them: real people jumping at the fox beats any staged scene.

## 8. Let go now
**Stage:** real play, `hunt 0.6` or your own finger. For the bar alone: `ui bar`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the timing bar, large | Say NOW at the perfect moment |
| 1-4 | The bar runs; at the marked zone a short freeze | 3... 2... 1... |
| 4-5 | Release | Too late? |
| 5-9 | The perfect hit, full scene | PERFECT = 1.5x damage |
| 9-11 | The bar again, so the clip loops | Again |

A clip whose end flows into its start gets watched twice.

## 9. How big?
**Stage:** `farm JellySpirit 1 1`, then `farm JellySpirit 1 2`, `farm JellySpirit 1 3`, `farm JellySpirit 1 4`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the smallest creature in the game | The weakest creature in my game |
| 1-3 | Big | BIG |
| 3-5 | Giant | GIANT |
| 5-10 | Colossal, camera low, slow tilt up | COLOSSAL: 1 in 100 |
| 10-13 | Hero beside it | Still a Jelly Spirit |

## 10. The umbrella
A true story from this project: the first scythe was thrown out because it looked like an umbrella.
**Stage:** pictures `assets/preview/idea_Wingreaper.png` (the old one) and `assets/preview/DragonScythe.png`, then `strike DragonScythe VolcanoDragon full boss 0 0 0 1 Lava`

| Second | Picture | Words on screen |
|---|---|---|
| 0-1 | **Hook:** the old design | I made a scythe. It's an umbrella. |
| 1-4 | Slow zoom on it | *(none)* |
| 4-7 | The new one: a dragon biting a crescent of black glass | So I did it again |
| 7-12 | The full scene in the game | Better? |
| 12-14 | Old and new side by side | Which one do you want? |

People like seeing how something is made, and this clip makes the game yours. If you prefer your voice over text, use it here (not in a video on the Roblox store page: voice-over isn't allowed there).

---

## Posting
- **Order:** 1, 2, 5 in the first three days, then 3, 7, 8, 4, 9, 6, 10. If one clearly does better than the others, make two more of the same kind before going on.
- **One clip a day** for ten days beats ten on one day.
- **Text under the clip:** one short sentence, then "Boss Hunt on Roblox" and the full title. While the game is 16+ only, add "16+ for now", or younger viewers can't open it and are disappointed.
- **Look at one number:** how many people are still watching after 3 seconds. If it is low, the first second is the problem, not the game.
- Hits flash brightly. Don't make the flashes faster or brighter in the edit: quick flashing can be dangerous for some viewers.
- **YouTube asks "Is this video made for kids?"** You must answer truthfully for each video. "Yes" switches off comments and personalized ads. YouTube says a video that suits everyone but isn't aimed at children counts as "not made for kids", while a video that targets children as *one* of its audiences does count as made for kids. These clips are written for teenagers (16+ launch), which points to "No". If you aim a clip at younger children, it's "Yes". This is a legal question and I'm not a lawyer: read their page first.

Sources, read 2026-12-25: [YouTube: made for kids?](https://support.google.com/youtube/answer/9528076), [YouTube: setting it](https://support.google.com/youtube/answer/9527654), [Roblox store video rules](https://create.roblox.com/docs/production/publishing/thumbnails). Commands: `src/client/dev/Showcase.client.luau`. I didn't run any of them, because agents don't use Studio during this job.
