# Speed on cheap phones

**These are counts and estimates, not measurements.** Nothing here ran on a phone or in Studio. `tools/count_cost.py` plays the real client code in the fake Roblox of `tests/`, stands at 17 places and counts what is drawn and moved there. The last section says what to measure on a real phone.

Rebuild the tables (about half a minute, no window opens):

```
nice -n 19 python3 tools/count_cost.py
```

`--pc` uses a computer's settings, `--models` lists only the models, `--root DIR` counts another copy of the project.

## What Roblox says (looked up 2026-12-25)
| | Source |
|---|---|
| Below 1,000 draw calls and 1,000,000 triangles, as an example for one baseline device | [Design for performance](https://create.roblox.com/docs/performance-optimization/design) |
| 500 draw calls, 500,000 triangles, under 1.3 GB of client memory for 2 GB phones. A guest article of August 2024, not official limits | [Developer forum](https://devforum.roblox.com/t/real-world-building-and-scripting-optimization-for-roblox/3127146) |
| 16.67 ms per frame for 60 fps | Design for performance |
| At the lowest quality at least 500 studs are drawn; shadows are off below quality level 4 | Design for performance, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) |
| About 65% of a typical game's players use Android, about 60% of those have 2 to 4 GB | [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) |

We aim for the stricter pair: 500 draw calls and 500,000 triangles.

## What things cost
| Model | Parts | Triangles |
|---|---:|---:|
| Nine-Tailed Fox | 73 | 25,675 |
| Forest King | 15 | 20,010 |
| Volcano Dragon | 22 | 15,436 |
| Bull Demon | 13 | 10,536 |
| Sand Colossus | 15 | 8,682 |
| The other 14 creatures | 5 to 20 | 1,302 to 8,588 |
| Souls | 4 to 27 | 1,036 to 6,752 |
| Weapons | 4 to 6 | 3,298 to 8,924 |
| Gates, without their five statues | 6 to 8 | 3,996 to 5,592 |
| Scenery sets (every piece once) | 10 to 24 | 8,040 to 12,276 |

All 51 models of the three regions hold 320,000 triangles, about 14 MB of mesh (estimate: 40 bytes a vertex). Models have no textures, so there is no texture memory to save. **Meshes are not the memory problem.** What the engine, the avatars and the interface take can only be read on a device.

## Before and after
Every farm full (48 residents on the server), `main` at d7e6793 → this branch. Creatures stand and walk at random, so numbers move by about 15% between runs.

**Phone settings**

| Place | Triangles in view | Draw calls | Parts moved a frame | Matrix products a frame | Parts resized a frame |
|---|---:|---:|---:|---:|---:|
| Village, middle | 112,999 → 116,037 | 100 → 120 | 174 → 126 | 950 → 507 | 6 → 0 |
| Village, looking home | 829,958 → 312,170 | 309 → 156 | 265 → 243 | 1,407 → 997 | 6 → 2 |
| Own farm | 86,956 → 77,998 | 132 → 117 | 160 → 148 | 834 → 570 | 0 → 0 |
| Forest herd 1 | 701,292 → 188,608 | 293 → 51 | 80 → 38 | 400 → 180 | 24 → 7 |
| Forest herd 3 | 664,238 → 303,268 | 289 → 75 | 130 → 70 | 625 → 243 | 4 → 0 |
| Forest boss | 530,384 → 137,962 | 235 → 56 | 46 → 15 | 236 → 47 | 0 → 0 |
| Desert herd 3 | 479,032 → 252,182 | 208 → 62 | 120 → 50 | 666 → 210 | 0 → 0 |
| Lava herd 3 | 245,546 → 121,262 | 117 → 61 | 196 → 141 | 962 → 442 | 0 → 0 |
| Lava boss | 58,374 → 47,850 | 41 → 39 | 60 → 22 | 302 → 74 | 0 → 0 |
| World boss | 42,815 → 42,873 | 77 → 77 | 155 → 73 | 840 → 292 | 1 → 0 |

Over all 17 places on a phone: 34% fewer parts moved, 51% fewer matrix products. The most in one picture falls from 830,000 to 312,000 triangles and from 309 to 156 draw calls, both within the goal. That drop comes from `regions` (far regions are not placed) together with hiding thin scenery; I did not separate the two.

**Computer settings**

| Place | Triangles in view | Draw calls | Parts moved a frame | Matrix products a frame | Parts resized a frame |
|---|---:|---:|---:|---:|---:|
| Village, middle | 143,619 → 125,323 | 176 → 146 | 319 → 289 | 1,676 → 1,126 | 6 → 4 |
| Village, looking home | 892,031 → 436,710 | 411 → 315 | 466 → 441 | 2,471 → 1,755 | 6 → 6 |
| Own farm | 129,252 → 119,988 | 186 → 172 | 263 → 280 | 1,346 → 1,065 | 6 → 2 |
| Forest herd 1 | 691,436 → 369,200 | 292 → 111 | 134 → 172 | 668 → 754 | 36 → 36 |
| Forest herd 3 | 659,150 → 345,620 | 288 → 107 | 188 → 219 | 900 → 866 | 6 → 12 |
| Lava boss | 54,192 → 60,152 | 41 → 41 | 71 → 119 | 363 → 434 | 0 → 0 |
| World boss | 44,051 → 40,991 | 79 → 77 | 191 → 247 | 1,026 → 992 | 1 → 2 |

On a computer a creature out of view is now posed 10 times a second instead of every sixth frame. That is the same at 60 fps, but twice as often in this 30 fps count, which is why some places show more parts moved.

"Draw calls" = different kinds of mesh in the picture, the best Roblox can do by batching. Nothing hidden behind something else is left out, and simpler far-away versions of a mesh are not counted, so the real triangles may be lower. The fake game runs at 30 frames a second.

## What changed
Settings are in the dev menu under **Power saving**; phones get their own defaults. "Phone" = touch without a mouse, as before.

| What | Computer | Phone |
|---|---|---|
| Creature below 26% / 9% of the picture's height | every frame | 30 / 15 poses a second |
| Creature out of view | 10 a second, as before | none, and right again as soon as it comes near the picture |
| Creatures behind an open menu | every frame | 12 a second |
| Creatures a scene has taken off the stage | no longer posed at all | the same |
| Glowing outlines (Legendary and up) | all | the 3 nearest; colour, sparkles and stars stay |
| Jelly Spirit's squash | every frame | only changes of 1.5% or more |
| Shadow of creature parts under 4 studs | yes | no |
| Sparks, dust and shards | all | 60% |
| Gate statues (five whole creatures, 4 studs tall) | always | within 180 studs |
| Scenery thinner than about 4 pixels | shown | hidden (`fx/Thin`) |
| Pictures that turn in menus | as before | the biggest one; the others are drawn once |

Left-out frames are added up, so a creature drawn less often still covers the ground and steps at the right speed. It never glides.

For both, with the same picture:
- `Puppet:apply` works out a pose with about half the matrix products, and reuses its tables. A test compares every part of every creature with the plain formula.
- `Fx.creature` no longer builds a text and a function on each of its calls per frame.
- One loop turns all menu pictures, instead of one connection per picture. Those in closed menus stand still.
- A name tag that did not move is not written again.

Already right before: `BulkMoveTo` everywhere it matters, no collision or touch queries on models, no light with shadows, 8 instead of 18 neighbours' giants on phones, herds of 4 instead of 6. So the village shows at most 14 giants on a phone, never 48. Loading regions by distance is the work of `regions`; its share is in the table.

## Not done
- One merged mesh per far giant would save most of its draw calls, but needs new models.
- The Fox, Forest King and Volcano Dragon could each lose half their triangles in Blender.
- The text of the mesh files stays in the client's scripts after loading (about 6 MB).

## What to measure on a real phone
Use a phone with 2 to 4 GB. Roblox names the Infinix Smart 9, Moto G05 and Oppo A18. Needs a published private place, so Artemis' OK.

1. In the Roblox menu, Settings > Performance Stats: note the frame rate and memory in the plaza, in the full village looking home, at Forest step 3, in each boss arena, at the world boss, and during a Perfect hit with each weapon.
2. Developer Console > Memory: the total after joining, and again after 15 minutes. It must not keep growing. Goal: under 1.3 GB.
3. Play 15 minutes without a break: a rate that sinks slowly means the phone gets hot.
4. MicroProfiler: is the time in scripts (`BossHuntClock`) or in drawing? Scripts: lower `powerSmall`'s rates or `neighbourMax`. Drawing: raise `powerScenery`, lower `herdSize`.
5. Time from tapping Play to standing in the plaza, and until the first herd stands.
6. Look: do small creatures stutter? Raise the share in `powerSmall` only if they don't. Does scenery blink in and out? Lower `powerScenery`.
