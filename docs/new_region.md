# Building a new region

How regions 6 to 34 were made on 2026-12-25 and 26, one after the other. **Keep to the shape below: it is all data, so a new region needs no new game code.** Best examples to copy: Saltlick Observatory (`*salt*`), the newest, for a clear night with a thousand small lights and for brass, telescopes and ladders (`salt_kit.py`: `fstar()` a cut star with five points for 40 triangles, `mended()` the same with a new point, brass bands and a lamp inside, `scope()` a telescope from one lathe with a crisp band of colour per draw, `banded()` colour by the way along a line, `ladder()`, `dome()` with a lit slit, `tripod()`, `lamp()`, `salt()` cubes, `world()` a planet; `string()` a line of stars, `mound()` a dune, `flower()`, `dots()` in its scenery); Off the Map (`*chart*`) for late warm light and for land, maps and anything engraved (`chart_kit.py`: `hill()` a hill in contour steps, `slices()` cuts any closed shape into such steps, `wires()` the same hill in lines only, `engraved()` pen lines that swell and run out over any surface S(u, v), `along_lines()` the same along a limb, `coast()` an invented outline, `country()` lays it with its shore on anything, given a mapping such as `on_ball()`, `on_skin()`, `on_flat()`, `on_wall()`; `rose()`, `peak()`, `tree()`, `billow()` and `sea_ring()` for waves, `scalebar()`, `gull()`; `ship()`, `house()`, `tower()` in its scenery); Sudsea (`*suds*`) for a bright glossy day (`suds_kit.py`: `suds()` fuses foam, `fizz()` loose bubbles, `bubble()` a soap bubble with a window in it, `CHROME` a mirror made of colour alone, `tiled()` a wall of tiles for two triangles each, `towel()` a cloth with stripes and fringe over any surface, `shell()`, `comb()`, `brush()`, `soap()`, `roll()` a sausage curl, `duck()`, `knob()`; `bottle()` with pictures for labels in its scenery); Thistledown Moor (`*moor*`) for a warm open morning and anything of wool or cloth (`moor_kit.py`: `on_lathe()`, `on_limb()`, `on_quad()` describe a surface, then `knit()` covers it with stitches, `tartan()` with woven cloth, `ribs()` with a cuff; `cable()`, `lock()` for long hair, `pom()`, `fringe()`, `needle()`, `thistle()`, `clew()` a ball of wool, `hat()` in its scenery); the Night Post (`*post*`) for a night full of warm lights and for paper, cloth-like wings and anything tied up (`letter()`, `stamp_()` with ten invented pictures, `wax()`, `twine()`, `bow()`, `parcel()`, `quill()`, `lantern()`, `pigeon()`, `face()` for a mark on any surface; `sew()` in `creatures_post_boss.py` lays things on a curved wing); the Weather Works (`*weather*`) for open air, pipes and clouds (`puffs()` fuses balls into a cloud, `bolt()` a flash, `curl()` a gust, `bow()` a rainbow, `gauge()`, `cloth()` washing on a line, `pipe()`); the Long Game (`*baize*`), for a rich dark room and for anything flat and printed (`mark()`, `suit()`, `pips()` lie on a surface for a few triangles; `card()`, `die()`, `domino()`, `piece()`, `checks()` for chequered cloth, `shift()` to enlarge a finished part); the Mirror Flats (`*mirror*`), one of the lightest, for one idea carried through everything (`flipy()` and `nightly()` in `mirror_kit.py` turn any shape into its reflection, `pane()` is a sheet of water, `range_()` and `peak()` make mountains); Simmerwater (`*broth*`) for a sunrise, houses and stalls (`shop()`, `awning()`, `noren()`, `hull()`) and skins that know where they look (`grid()` in `broth_kit.py`); the Velvet Circus (`*circus*`) for canvas, curtains, silk and strings of lamps (`gores()`, `valance()`, `drape()`, `lights()` in `circus_kit.py`); Drizzletop (`*canopy*`), with real mist by day and `leaf()`, `orchid()` and `trunk()` for anything that grows; the Last Stop (`*rail*`), a night in which everything stays readable; the Foldaway Isles (`*origami*`), by far the lightest, flat facets with drawn edges under a blue sky; Gleamdeep (`*gleam*`), underground; Kintsugi Valley (`*porcelain*`), with brushwork painted onto curved shapes; Pumpkin Hollow (`*hollow*`) for lit windows at dusk; the Safari Symphony (`*savanna*`) for a clear day. New creature files start with `from sculpt import *`, which brings every shared helper.

A region = 5 creatures and a boss with walks, one shared soul and one boss soul, scenery for five steps, a gate, light, ground colours, first numbers. Weapons come later (Artemis).

## Order of work
1. **Worktree:** reuse `.tmp/wt/worlds` while it is clean and equal to `main` (otherwise `git worktree add .tmp/wt/<name> -b <name> main`), and work only there. Rojo sends every file of the main folder to Studio at once.
2. **Theme:** another palette, time of day and skyline than its neighbours. Six creatures with six different silhouettes and ways of moving (walks, crawls, hops, floats, rolls, flies). One idea per creature that fits in a sentence.
3. **Creatures:** `assets/blender/creatures_<theme>1.py` (the first three) and `2.py` (the two strongest and the boss). `sh tools/blender.sh creatures_<theme>1.py -- look back Name` only draws, without `look` it exports. Look at every picture; `sh tools/closeup.sh out.png <file> <Name> "x y z  x y z" ...` shows a face large.
4. **Walks:** `src/client/fx/CreatureData.luau`: one line each at the end of `info` and of `gait` (what the fields mean stands in `Creatures.luau`, above `INFO` and `GAIT`); one function each in `src/client/fx/MovesFarther.luau` (`MovesFar.luau` is full). Then `python3 tools/soles.py`, `sh tests/walk.sh` three times (it starts at random moments), and pictures of the walk: `sh tests/strips.sh all > .tmp/poses.txt; python3 tools/walkstrips.py .tmp/poses.txt Name ...` → `assets/preview/walk/`.
5. **Souls:** `assets/blender/souls_<theme>.py`, two of them, "shards fly", `f1`..`f9` light up. `region_add.py` registers them.
6. **Scenery and gate:** `assets/blender/scenery_<theme>.py`, with `region_kit` for stairs, sockets and pictures. Pieces: 2 tall, 3 to 4 low and 2 big per step, two cliffs, ledge, lamp, 2 to 3 far pieces, one great building for `behind`, and the gate.
7. **Data:** `src/client/fx/regions/<Id>.luau` (look, light), `src/shared/regions/<Id>.luau` (ground), and once `python3 tools/region_add.py <Id> <SharedSoul> <BossSoul> "Id=Name" x6`: that writes the numbers below into `Config.luau` and the souls into `Palette.luau`. **Don't touch `OPEN`.**
8. **Check:** `sh tools/region_build.sh <Id> <theme> [night]`, `python3 tools/region_cost.py`, `sh tests/all.sh`.
9. **Commit, then** `git -C ../../.. merge --ff-only worlds` from the worktree. Rojo passes it on.
10. **Studio:** also from the worktree, with Studio in Edit mode: `sh tools/region_studio.sh <n> .tmp/x.png` (all steps, gate, boss from two sides; about two minutes). Studio decides about light: try moods live with `sh tools/region_moods.sh <n> boss .tmp/m.png "mood" "mood"`, and look at both souls with `sh tools/region_souls.sh <n> <Creature> <Boss> .tmp/s.jpg`. For the overview take the photos again with `arena,gate,step1,herd` and run `sh tools/region_sheet.sh <theme> x.png y.png 52`. The first photo of a run often still has the light of the region before, and `step1` looks past the houses of the region before.
    Also `sh tools/lineup.sh <theme> [r g b]`: every creature once, large, in `assets/preview/<theme>_creatures.jpg` (Blender). Look at it for outlines: head, limbs and the one idea must be clear without the details.
11. **Notes:** `GAME_STATE.md`, `docs/CONTRACT.md` (ids), `HANDOFF.md`, wiki `boss-hunt-design` and `boss-hunt-ideas`.

## Two builders at once
Each builder has a worktree and a branch of its own (`.tmp/wt/worlds` and `.tmp/wt/worlds2`) and builds one region from start to finish. Two things must never happen twice at the same moment, because this PC has no swap and Studio is one window. The scripts see to it themselves:
- **Heavy jobs wait for each other** (Blender, `region_build.sh`, `all.sh`, `walk.sh`, `strips.sh`), and so does **everything that uses Studio** (each script that imports `tools/studio.py`). They wait up to nine minutes, so give the command ten. The locks are files in `.tmp/locks` of the main folder, see `tools/lock.sh`; they go when the script ends, also after a crash. A new script of that kind needs the same first line.
- **One builder lands at a time:** `sh tools/turn.sh take <name>`, later `give <name>`; `who` says whose turn it is. This one is yours until you give it back.
- **Studio only while the turn is yours** (Artemis, 2026-12-26: never both in Studio at once). The lock frees Studio between two commands, the turn doesn't. Give it back with Studio in Edit mode and five regions open. `studio.py info` is always allowed.
- `region_add.py` is needed to see the scenery before your turn: run it in a throwaway copy (`cp -r src tests tools docs` and `assets/blender` to `.tmp/copy`), build there and copy the meshes back.

What belongs to your region alone (its Blender files, meshes, two region files) you make at any time. Everything shared (`Config`, `Palette`, `CreatureData`, `MovesFarther`, `Soles`, `soles.py`, the notes) goes in during your turn: commit, `git rebase main`, and where both added lines keep both; run `python3 tools/soles.py` again instead of merging its file. **Only then run `region_add.py`:** it counts on from the last region in `Config.luau`, so the order of landing decides the number. Then tests, `git -C ../../.. merge --ff-only <branch>`, Studio, notes, and give the turn back. Don't keep it while modelling.

## Sizes
- Creatures 8 to 24 studs high, rising with their place; boss 55 to 64, at most about 45 to each side. They face -z, feet at y = 0.
- Triangles: creatures 3,500 to 14,000, boss up to 31,000, gate 8,000 to 13,000. **Whole region 160,000 to 255,000.** Cliffs, ledge, lamp and far pieces stand there 20 to 40 times: 500 to 1,300 each.
- At most nine mesh files per model; the export stops with a message above that.

## First numbers
Steps from one creature to the next, starting at the boss before. Not simulated; they assume weapons twice as strong per region.

| | 1st | 2nd | 3rd | 4th | 5th | boss |
|---|---|---|---|---|---|---|
| health x | 1.4 | 2.7 | 2.2 | 1.85 | 2.3 | 2.7 |
| absorb x | 1.05 | 1.65 | 1.6 | 1.6 | 4.2 | 2.4 |
| gold x | 1.3 | 1.3 | 1.3 | 1.3 | 1.3 | 1.5 |

Power lock: x43 the region before. Number names go up to Dvg (1e69, `ui/Format.luau`). Health grows about 95 times per region: the boss of region 32 has 510 Vg, that of 33 about 48 Uvg, that of 34 has 4.7 Dvg, that of 35 about 440 Dvg: **with region 36 add the next name (`"Tvg"`, 1e72) to `SUFFIXES`**.

## Traps
- **Haze does nothing without a Sky object** (Roblox ignores the whole Atmosphere). So `air`, `decay`, `haze` and `density` only work in a region whose mood has `sky = "paper"` (plain white) or `"day"` (the usual blue). Every other region was made to look right with perfectly clear air: in the Forest haze would even hide the palace on the summit. **Real fog = `"paper"` with a mid-grey `air` (166, 176, 182), haze 4, density 0.42** (Storm Isles); with `"day"` the same fog turns blue and looks like Underwater.
- **The sky takes the colour of the haze** with `sky = "paper"`: pink (Sugar), gold (Amber), grey fog (Storm). Try it live with `tools/region_mood.py`; brightness 1.1 to 2, or whites burn out.
- **Material `t` is only 22% see-through:** toys behind a pane can't be seen (leave the pane out), and a beam of light becomes a solid cone (leave it out too).
- A colour function made in a loop uses the loop's last value: bind it, `lambda p, n, q=q: ...`.
- **Roblox draws only the front of a face, and since region 26 our Blender pictures do too** (`MATS` in `kit.py`). A hole in a picture = faces turned inwards. Closed shapes from `kit.py` turn themselves the right way; an open skin must be told: `grid(rows, color, to=direction)` or `around=point` in `broth_kit.py`, with a second one for its back.
- Nearly straight limbs snap: give them a real elbow or knee.
- **Repeated pieces decide the weight:** cliffs 1,200 to 1,450 triangles, ledge 550 to 700, far pieces 400 to 1,000. `ball(sub=1)` is 20 to 80 triangles, `sub=2` 80 to 320.
- Ground, path and stairs come out much brighter than written: the path below 190, stairs' light colour below 190.
- Far pieces stand close behind the cliffs and are turned at random: anything reaching more than about 27 to the side sticks into the play area.
- Creatures' `t` runs up to twice as fast as the clock: a half turn needs more than a second.
- **Legs under a body that sways slide.** Give them no parent (`seg2('leg', pivot)`), or the test says "skates".
- **A part may turn 9 degrees a frame at most.** Usual causes: a leg that is nearly straight (put the knee pivot forward), a beat that starts at once, a spin that depends on `w`.
- `legs()` is for legs that hang down, `crawl()` for legs to the side (add those to `SPRAWL` in `tools/soles.py`). An arm can be a leg: the Soul Judge.
- `tube()` pinches where the path runs along `up`: pass `up=(0, 0, 1)` for upright, `(1, 0, 0)` for tusks and tails.
- **Every creature in the walk test fails at once?** One pose function throws an error and stops the loop they all share: look at the first name that fails. At a standstill `legs()` sets no shins, so never write `p.shinR *= ...`.
- `mirror()` mirrors the colours too: a half-black, half-white figure needs its own colour per side.
- A flat outline with a hollow (crescent, ring) fills up when made with `plate()`: use `crescent()`, `ring()` or a tube.
- **In a soul every glowing piece must be white (`W`)**: the opening tints it with the colour of the rarity, and pink times green is black.
- **Nothing that looks like somebody else's:** no four-legged pixel ghosts, no ball with a band round the middle (this game catches souls!), no plus signs that read as crosses.
- Pale neon burns out to white in the dark, orange to yellow. Two steps darker, or matte with a glowing rim.
- Pieces along the road are seen from +z: a face on a lamp or stair post needs a half turn.
- Chinese and Japanese folklore is fine. **No figures of a living religion, no totem poles, no sun with rays, no blood.** All designs original.
- **Room in the source files:** the tests hand every file over as one argument, 128 KB at most. After region 34, in bytes of the 131,000 allowed: `MovesFar.luau` 110,100, **closed, add nothing**; `MovesFarther.luau` 97,600, growing 9,000 to 12,000 a region, enough up to about region 36; `CreatureData.luau` 24,900, growing about 900 a region, enough for a hundred more; `Creatures.luau` 103,600 and closed too: since region 32 it holds only the first five regions, the world bosses, the helpers and the oldest walks, and takes the other sizes and steps from `CreatureData.luau`. The next file of walks goes into the list at the end of `MOVES` in `Creatures.luau`; tests and tools find it by themselves. All files together have room for some twenty more regions.
- **`base` in `INFO` is a scale, not a height above the ground:** 3.4 made a flying cat 3.4 times as large.
- **Never write `t * (something with w)`:** the angle jumps as soon as it starts walking. Keep the speed fixed and change only the size of the movement.
- **The scenery file may take about 1,250 KB** (nine files). A painted ring on a pot costs 8 triangles per side, a bevelled box 44 instead of 12: give small and repeated things neither.
- **Far pieces more than about 16 thick become a wall beside the road.** Slim and tall works.
- Painting on a curved shape: `tree_of(shape)`, `Look(middle, turn)`, then `flower`, `swirl`, `crack` or `paint` from `porcelain_kit` and `world_kit`. Large marks need more `lift`, or they sink into the curve.
- `sky = "paper"` only takes the colour of `air` from about haze 2.2 on; below that it is white.
- **A cave:** `"paper"` with a very dark `air` (44, 26, 84), haze 3.2, density 0.33, but `clock` at midday and brightness 1.2. The haze becomes a dark ceiling and everything near stays readable; with `clock` at night the ground goes black.
- **A readable night:** `"paper"` with `air` (16, 62, 84), haze 3, density 0.31, `clock` 13.4, brightness 1.4. The sky turns petrol blue and the light stays that of midday. Creatures in warm, full colours (red, mustard, cream, green) stand out; one in the colour of the sky disappears.
- **The cliffs can carry the idea of the region.** They stand on both sides 46 times: a viaduct piece with one carriage on it became a train as long as the road, for 1,000 triangles a piece. Both ends must meet at 26.6 to the side.
- `lathe()` closes both ends with a disc: a wheel or a hoop needs `ring()`, and a bowl's outline must go on over the rim and down inside to the middle, or a lid hides the soup.
- **The two ends of a tilted roll:** the second is `m @ rot(180, 0, 0)`. `rot(-90, 0, 6)` is not the opposite of `rot(90, 0, 6)`, and half the disc sinks in.
- **A sunrise with two colours:** `"paper"` with `clock` 6.6, brightness 1.1, `air` (242, 164, 116), haze 2.2, density 0.3: cream overhead, coral along the horizon. From about `clock` 8 on the sky is one flat colour; with brightness 1.5 or more half the sky and everything white burns out.
- **A thing on the skyline is seen from any side,** turned at random: a mark on its front (the seaweed on a rice ball) must run all the way round.
- Far pieces are drawn at random from the list `far`; name a calm one twice, or one striking piece fills the skyline.
- **Large glowing areas burn out.** Of a wing or a window wall let only the small pieces glow and give the rest plain full colours.
- Pastel creatures bleach to white in Studio: write them two steps deeper than they should look.
- Scales, tiles, feathers over a limb: `hide()` in `creatures_gleam2.py`. Which side they land on depends on the limb's `up`; look from the front and the back.
- **Flat, drawn style:** `fold()` in `origami_kit.py` gives every facet its own tone, a pale edge and a printed pattern for 7 to 30 triangles, so a creature needs only 3,000 to 5,000. It works for anything cut, folded, tiled or boarded. Outlines need no order (`outward()` turns them), a loose sheet needs `back`.
- **Many small things on a body make it a blob** (the first Flockephant was covered in 170 cranes). Build the animal from large plain areas first, print the small things flat on it, and let only a few stick out. Things that circle a creature belong above it, or they fly into the camera.
- **A part that turns further than about 75 degrees must not depend on `w`:** at the first step it would swing back within a quarter of a second. Let it finish its movement while walking (Boxadillo's flaps).
- **White and cream in the shade turn grey in Studio.** Write their dark tone light and warm (`#d8c096`, not `#b8a07c`) and give the mood a warm `ambient` around 165.
- **Green mist by day:** `"paper"` with a leaf-green `air` (150, 188, 132), haze 2.4, density 0.28, brightness 1.4. With a lighter `air` everything turns mint and pale.
- **A creature's best feature must stand beside its head, not behind it,** and in another colour than the scenery: the sloth's two trees vanished behind its face and among green trees until they moved outwards and came into bloom.
- **Flowers and thin leaves:** give both halves one light tone (`petal()` in `canopy_kit.py`); two tones per leaf suit big leaves only.
- Small things on the steps: make them 1.5 times as large as looks right in Blender, or the steps look swept.
- Lit windows: `#e88a14` glows warm orange, `#ffc34a` burns out to pale yellow; long rows of them need `#d0700c`.
- **A wine-red velvet sky:** `"paper"` with `air` (76, 14, 42), haze 3, density 0.31, `clock` 13.4, brightness 1.3. A redder `air` (96, 14, 38) looks like blood, a lighter one like Pumpkin Hollow. Midnight blue, cream and gold stand out; red things need cream beside them.
- **Red, white and blue with stars is a flag.** Put teal or gold between them, or diamonds instead of stars.
- **An eyelid is half a shell round the eye:** turned by 75 degrees it still covers most of the pupil, by 120 it looks open.
- **What lies on the shell of a soul must stand 0.25 above it.** The shards push outwards as soon as the soul opens; a stripe that lies flat only shows in the cracks, and red cracks on white make a cross.
- `region_souls.sh` gives every soul two moments, because the first one shows the village while the soul still loads. The same holds for `tools/show.py`: `"open BigTop 7 1" 1.4 2.6`.
- `region_sheet.sh` needs exactly the four views `arena,gate,step1,herd` in its second picture.
- Roblox thins out meshes far away: round things on the skyline turn into gems. Pointed shapes (tents, towers) don't suffer.
- A creature made too small or too large: `resize()` in `circus_kit.py` changes some of its segments with their pivots and colours.
- **Real reflections don't work, built ones do.** The ground is opaque and nothing in the game is a mirror. What reads at once, from every side: a sheet of water (`pane()`) that hangs in the air with the thing on it and its twin upside down below. The twin needs its own colours (night under morning), or it looks like a mistake.
- **A pale region in pale light:** `"paper"` with `air` (160, 168, 216), haze 3, density 0.31, `clock` 8.2, brightness 1.2: lilac on one side, periwinkle on the other. White on large flat faces (step edges, stair sides) burns first: `#c6b8d0` at most there, `#e6dae4` for small things. Half of every creature should be dark or in full colours.
- **Something that lies on the ground under a hopping creature** gets no parent and `-rise` in its pose, because the returned bob lifts everything. To let it stay where it touched down, move it back by the way covered since (`landed * stride`).
- **A flat animal** (a fish, a swan) shows only its edge from the front, and that is how players fight it. Turn its body about 40 degrees in the pose.
- Flipping over: `math.floor(x) * 180` plus a soft step takes at least three seconds, or it breaks the limit of 9 degrees a frame. Built as two halves turned by exactly 180 degrees, both sides look right.
- A town on the skyline needs only two triangles per window (`_shape` with one outline towards -z).
- **A clear blue sky with some depth:** `"paper"` with `air` (84, 156, 226), haze 2.6, density 0.27, `clock` 10.4, brightness 1.25. A lighter `air` turns the sky mint, brightness 1.6 burns the ground white. A cloud floor needs ground colours around (134, 152, 190), and clouds a light tone of at most `#c8d4ec`.
- **Look at the outline of a boss from straight ahead before anything else.** A cone of cloud on a wide head was a witch's hat, a flat top on a column a mushroom cloud; turrets of different heights are a thunderstorm.
- **A body cut into segments shows rings** when each piece is a ball of its own. Take both pieces from one `Limb` (`PR` in `creatures_weather2.py`): where they overlap they have the same width.
- Something that should vanish and come back (a flash, a puff of breath) moves into the body and out again: positions may jump, only turns are limited.
- Studio on the virtual screen leaves a black strip below its window; `studio.shot()` cuts it off, so every photo script crops as before.
- Python tools are started with `python3`, never with `sh`: under `sh` their first line, `import`, is a screenshot program that waits for the mouse.
- **A dark, warm room:** `"paper"` with `air` (20, 58, 42), haze 3, density 0.3, `clock` 13.4, brightness 1.5, `ambient` (150, 142, 122): bottle-green walls that nobody can see the end of. Ivory, red, copper and brass stand out; black needs a violet-grey light tone (`#5e5468`) and something pale beside it. Ivory is `#ccb084` to `#fbeac6`, anything lighter burns to white.
- **`git rebase` weaves two blocks of walks into each other**, because their lines look alike; "keep both" then gives broken code. Take `MovesFarther.luau` from `main` and put your own block back in front of `} :: any`.
- Chess pieces are as wide as two thirds of their height: on the skyline squeeze them sideways (`SLIM`), or they stand in the road.
- **Draughts in stacks of two colours look like betting chips.** One colour per stack, two high at most.
- A soul sways about 30 degrees to either side and never turns round: what matters must be on its front (-z), left and right alike.
- **The quickest turn of your own creatures, many moments at once:** `sh tests/walk.sh snap:HareDryer,TapDancer:40` takes seconds and prints one line a run; `| sort -k5 -n | tail -4` shows the worst. Below 8 is safe, 9 is the limit.
- **`walk.sh` watches each creature for about ten seconds from a random moment.** A strength that switches in one step (`if round > 0.74 then 1 else 0.25`) in a round of 24 seconds slips through most runs: Nobody's fingers failed only in the fourth. Let every switch ramp up (`math.clamp(math.min(round - a, b - round) * 11, 0, 1)`), and look for `if round` in your walks before landing. `all.sh` prints only the last line of each test and always ends with 0: read the numbers, and run `walk.sh` alone for the name.
- `no lit monitor: no screenshot`: the screens have gone to sleep. Don't wake them; go on with something else and try again later.
- **A deep ink night full of warm lights:** `"paper"` with `air` (14, 26, 66), haze 3, density 0.31, `clock` 13.4, brightness 1.35, `ambient` (150, 141, 147). A bluer `air` (22, 28, 92) turns violet. Lanterns `#d8780e`, long rows of windows `#c8680c`, large lit areas `#e08614`; anything paler burns to yellow.
- **Snow, leaves, letters in the air:** `bit()` in `scenery_post.py`, five triangles each, seven on every cliff piece and eight on every far piece. That fills the whole sky for about 3,000 triangles, and needs no particles.
- **A sheet loses its back:** `sheet()` joins points closer than 0.0001, so a front and a back face on the same points become one. Set them a little apart, or make two sheets.
- **What a standing creature does counts twice when it sets off:** `calm` falls from 1 to 0 in nine frames, so everything multiplied by it may add up to about 60 degrees at most (P.S. waved with 88 and failed in one run of three).
- **Wings are a line from the front.** Players fight from there: hold the wing up and let the feathers hang down from the bone (`feather()` in `creatures_post2.py`), or spread it like a butterfly's.
- A red ring with a dark hollow on a face is a pair of lips, a red puddle under a red creature is blood: fill the hollow with the same red, and put the wax on paper.
- Upright narrow things on a shelf are books. Letters show their front.
- **A colour per face, soft shading all the same:** `skin()` in `moor_kit.py` gives every face a number and the shape a list of colours (`pal` in `kit.py`), so stripes and patterns have hard borders without facets. `resize()` in `circus_kit.py` forgets the list: move such shapes by their vertices.
- **Stitches must be large:** about 1.2 studs on a creature of 14, 2.5 on a boss, 5 on a castle; 16 triangles each, 8 with `fine=False` (then they look like zigzags, right for scenery only). A pattern of two colours a row is enough.
- **Golden first light:** `"paper"` with `air` (172, 186, 180), `decay` (255, 210, 144), haze 2.3, density 0.29, `clock` 7, brightness 1.35, `ambient` (166, 154, 150): cream and blush along the horizon, pearl overhead. A bluer `air` (172, 186, 204) at `clock` 7.8 is plain grey, `air` (136, 168, 206) looks like the Mirror Flats.
- **The colour of `stone` is the floor of the arena too,** and `stone2` its lines; `seat` disappears under a boss that stands on something wide.
- Banks of mist built from flat ovals look like flying saucers. Leave mist to the haze.
- **Wings of 20 to each side cross in the herd:** `base` around 0.8 makes room.
- **`calm * t * speed + w * g` inside a sine is the same trap as `t * w`.** Blend the two waves instead: `calm * sin(t * speed - lag) + w * sin(g - lag)`.
- **Before the rebase, make one commit of all your own** (`git reset --soft $(git merge-base HEAD main)`): then the shared files conflict once and not with every commit.
- A command that runs longer than three minutes is moved to the background: `all.sh`, `region_studio.sh` with all views and three runs of `walk.sh` belong in commands of their own.
- **A bright, fresh day:** `"paper"` with `air` (98, 194, 206), `decay` (255, 208, 194), haze 2.4, density 0.27, `clock` 10.6, brightness 1.2, `ambient` (160, 160, 158): an aqua sky. With `air` (96, 196, 196) everything turns mint, with (104, 190, 214) it is the Weather Works. Foam stays white with shape in it at `#72b8c0` to `#dcece8`, its underside `#58a0ac` to `#98ccc8`; enamel at `#a49c8c` to `#e0d4be`; a white creature at `#948c84` to `#e6dcc6`.
- **Chrome is three bands of colour:** light above, dark at eye level, light below (`CHROME`), on a shape with 12 sides or more, material `c`. A chrome creature needs it a fifth darker, or it vanishes on a pale floor.
- **Whole balls piled up look like a heap of pebbles,** above all at the edge of the picture, where the wide lens stretches them. Fuse them (`suds()`, voxel about an eighth of the balls) and leave only four or five loose ones, in tints that are nearly lost.
- **Two round humps side by side, seen from behind, are a bottom.** The Molar Bear got a flat back wall and four low cusps.
- **A ship seen from straight ahead is a cake.** What stands on a boss's head must be turned about 40 degrees.
- **A globe lamp by day is matt cream.** Neon burns to a yellow lollipop.
- **Late light on parchment:** `"paper"` with `air` (206, 192, 158), `decay` (244, 182, 124), haze 2.2, density 0.28, `clock` 16.9, brightness 1.4, `ambient` (172, 156, 134): cream overhead, peach low in the sky. `air` (214, 184, 136) is plain orange, haze 2.5 with density 0.3 plain beige.
- **Waves made of tubes look like the arms of an octopus.** Cut them from a flat outline that curls over (`billow()`), and stand several rows or rings of them behind each other.
- **Broad black strokes on a cone make a tiger or a tent.** Pen strokes on a mountain are thin, brown and only on its shady side.
- **Hills in steps that run thin at the top are wedding cakes or chimneys.** Straight sides, lopsided, and still a fifth as wide at the top.
- **Give every creature the ground it belongs to** by swapping two rows of `steps` (and the ground colours), not by moving creatures: the narwhals stood in a camp until the sea became step 4.
- **In a soul `d2` circles round it and `d1` stands still.** What has to be seen from the front goes into `d1`.
- A threatening animal with antlers or horns lowers its head. Throwing it back hides everything on them, and the face too.
- `resize()` in `chart_kit.py` keeps the colours per face that the one in `circus_kit.py` forgets.
- **`seg2()` wants the parent without its side and without a star** (`'leg'`, not `'leg*'`). One wrong name and 140 walk tests fail: the first name that fails is the one.
- `assets/preview/walk/` holds the walk pictures of all creatures, and all of them are in git. Delete there by full name only, never with `*`.
- **A clear indigo night:** `"paper"` with `air` (44, 34, 104), `decay` (60, 200, 190), haze 2.8, density 0.31, `clock` 17.7, brightness 1.3, `ambient` (168, 159, 173). The same `air` at `clock` 13.4 is a petrol-blue sky like the Last Stop's, at 6.5 pale lilac, at 17.5 half the sky turns grey. Turquoise sand (54, 124, 138) and violet sand (82, 84, 146) in turn keep the steps apart.
- **A band of colour along a tube blurs** when two bands share a ring of corners. Begin every band a hair later than the one before ends (`scope()` in `salt_kit.py`): two rings, two colours.
- **A thing for the sky hangs on a thread** that ends far above the camera (`rod()` up to y = 96 or more, 0.1 thick). Three stars a piece on the far pieces, two on the cliffs fill the whole sky.
- The building behind the arena hides behind a boss that is 80 wide, whatever its size. Let something tall stand out above it (a telescope, ladders), scale 1.5 and more, and look at the view `side`.
- **`near` in `region_shots.py`** photographs the gate from in front of the herd, when large flying creatures stand in the usual view.
- Each region is 654 long: anything that wants to see all of them at once needs more than 20,000 (`regionScenery`, `regionNear` go up to 60,000 since region 32; enough for ninety).
- `walk.sh` alone takes two minutes, and longer while the other builder works: give it ten, or `timeout` cuts it off.

## Before one opens
A shop weapon and a boss weapon with their scenes, `tools/sim_economy.luau`, music, the tests that count on five regions, and for the Festival or later also `LARGEST` in `src/server/Save.luau`: saved power and gold stop at 9e15, and one Fortune Cat is worth 1.8e16.
