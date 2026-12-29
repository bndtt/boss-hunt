# Boss Hunt: handoff

Updated 2026-12-26, end of the session. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Your job now
**Regions are being built again** (Artemis, 2026-12-28): cooler ones, a super epic one now and then, more than eight, two builders at once. Rules and themes: `docs/new_region.md`, "Now". 37 regions (6 to 42) are on `main`, built and locked; the last is Crimson Pass, after Ragnarok and Iron Eden the third of the cooler kind. Studio is free again: every new region is photographed there while its builder holds the landing turn, and lands on `main`.

What comes now stands under "Next steps, in order". First of all it is Artemis' turn: play, and say what is good and what isn't.

## Right now
**The road has five regions, playable in Studio: Forest, Desert, Lava, Underwater, Heaven.** 30 creatures, 12 weapons, three world bosses, a rich farm village. **Thirty-seven more regions are built and locked: Underworld, Celestial, Frozen Peaks, Spirit Festival, Clockwork City, Ink Scroll, Giant's Garden, Storm Isles, Sugar Dynasty, Amber Age, Midnight Arcade, Pillow Kingdom, Safari Symphony, Pumpkin Hollow, Kintsugi Valley, Gleamdeep, Foldaway Isles, The Last Stop, Drizzletop, The Velvet Circus, Simmerwater, The Mirror Flats, The Long Game, The Weather Works, The Night Post, Thistledown Moor, Sudsea, Off the Map, Saltlick Observatory, The Big Dig, After Hours, The Hedge Fund, Eavesdrop, The Marble Run, Ragnarok, Iron Eden, Crimson Pass** (222 creatures, see below). Nothing is published, nothing survives the server closing. Everything is on `main` and pushed to GitHub on 2026-12-26 with all 39 regions, so ChatGPT can read about them in `GAME_STATE.md`. The next push needs a new OK from Artemis.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, Rojo on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Until the playtest and the ChatGPT talk: no new mechanics** (Artemis, 2026-12-25), and since 2026-12-26 no new regions either. Weapons for the locked regions come later, after Artemis' feedback on the current ones.
- **Merge in a separate folder.** Rojo sends every file in `src` to Studio at once, conflict markers included. Use a worktree under `.tmp/wt` (the last one is `worlds`, equal to `main`) and fast-forward `main` when the tests pass. The other worktrees in `.tmp/wt` belong to finished helpers and are all merged; they can go (`git worktree remove`), about 3.3 GB.
- **Git:** private GitHub repository `bndtt/boss-hunt` (remote `origin`), first pushed 2026-12-25 at Artemis' request so ChatGPT can read `GAME_STATE.md`, last pushed 2026-12-26. Only `main` is pushed. The pictures make it large, over 2 GB, and GitHub takes at most 2 GB in one push: push often, or in parts. Artemis says when to push, at the end of each session.
- **Mouse stuck on one side of Studio?** Close and reopen Studio (`tools/reopen.sh`, with Artemis' OK), then Artemis reconnects Rojo. That fixed it on 2026-12-25.
- **Mouse and keyboard:** ask Artemis before using them.
- **How Artemis likes big building jobs done** (2026-12-26, newer than the line in `CLAUDE.md` about making the 3D yourself): the main chat only orchestrates and stays small. A helper on the main model builds one whole piece from idea to notes; the main chat checks commit, tests and pictures, passes on what is weak, and starts a fresh helper when the context of the old one is used up. Two helpers at once are welcome, each in its own worktree and never both in Studio (`docs/new_region.md`, "Two builders at once"). Artemis then gets the pictures and one plain line per creature.

## Switches
| What | Where | Now |
|---|---|---|
| Open regions | `OPEN` in `src/shared/Config.luau` | 5, also for launch. More only once those regions have weapons |
| Real saving (DataStore) | `RealStore.ENABLED` | off; how to turn it on: `docs/saving_switch_on.md`. Artemis decides |
| Weapon attachments | `Config.attachments.on` | off, prototype |
| Daily tasks | `Config.daily.on` | off, prototype |
| Own sounds, own music | `src/shared/SoundBank.luau`, `Music.ASSETS` | no ids yet, so the built-in sounds play. Nobody has listened to them. Uploading is Artemis' decision |

## Decided at the end of the session, 2026-12-25 (not built yet)
1. **Longer regions.** The road takes about half an hour because every region is tuned to 6-7 minutes. Artemis wants the Forest to stay at about 7 minutes and each later region to be clearly longer; "7, 15, 30, 60 and 120 minutes, about 4 hours in total" was the example Artemis said yes to. Simulate with `tools/sim_economy.luau`. Longer must not mean more repeats of the same fight, so do it together with whatever gives players more to do.
2. **Launch with all five regions** (replaces "Forest, Desert and Lava first"). `OPEN` stays 5. The launch texts still describe three regions, eight weapons and one world boss: `docs/launch/`.
3. **Icon C:** `assets/store/icon_c.png`, the dark fox on teal. Uploading still needs Artemis.
4. **Trading: yes.** The rules are still open. It needs real saving first.
5. **Pushing:** Artemis says when, at the end of a session.

## The thirty-seven locked regions
| | Creatures | Boss | Look |
|---|---|---|---|
| 6 Underworld | Candle Imp, Grave Toad, Ferryman, Skull Spider, Soul Warden | Soul Judge | night, teal fire, red lilies |
| 7 Celestial | Planet Snail, Moon Moth, Star Stag, Eclipse Keeper, Nova Samurai | Star Whale | space, planets, a black hole |
| 8 Frozen Peaks | Snow Monkey, Tusk Seal, Frost Owl, Lantern Yeti, Snow Maiden | Glacier Mammoth | sunny winter afternoon |
| 9 Spirit Festival | Umbrella Imp, Drum Tanuki, Koi Kite, Mask Dancer, Firework Oni | Fortune Cat | evening, lanterns, fireworks |
| 10 Clockwork City (`Clockwork`) | Tea Page, Wooden Ox, Cog Peacock, String Ronin, Hour Golem | Clockwork Empress | bright toy town, brass and turquoise |
| 11 Ink Scroll (`Ink`) | Blot, Paper Tiger, Stamp Lion, Scroll Serpent, Mountain Elder | Ink Qilin | black ink on paper, one red, white sky |
| 12 Giant's Garden (`Garden`) | Dew Ladybug, Toadstool Caterpillar, Thorn Bee, Peony Snapper, Orchid Mantis | Scarecrow King | a garden seen by an ant |
| 13 Storm Isles (`Storm`) | Bottle Imp, Captain Gull, Thunder Ray, Hollow Diver, Lighthouse Crab | Drowned Junk | grey sea fog, lime lanterns, wrecks |
| 14 Sugar Dynasty (`Sugar`) | Dango Trio, Burnt Taiyaki, Boba Tortoise, Cane Flamingo, Cookie Shogun | Birthday Behemoth | sweets and cakes, pink sky |
| 15 Amber Age (`Amber`) | Eggshell Raptor, Moss Ankylo, Amber Ptero, Bloom Triceratops, Cloudneck | Fossil Tyrant | dinosaurs, amber, golden sky |
| 16 Midnight Arcade (`Arcade`) | Lucky Token, 8-Bit Hound, Prize Crane, Bass Gorilla, Vending Golem | Final Boss | neon city of game machines, night |
| 17 Pillow Kingdom (`Pillow`) | Bunny Slippers, Odd Sock, Sheet Ghost, Quilt Hippo, Teddy Knight | The Thing Under the Bed | one giant unmade bed, blue hour |
| 18 Safari Symphony (`Savanna`) | Maraca Meerkat, Squeezebox Croc, Harp Gazelle, Timpani Rhino, Cello Giraffe | The Grand Maestro | blazing noon, every plant an instrument |
| 19 Pumpkin Hollow (`Hollow`) | Trick Bucket, Broom Bandit, Two-Ply Mummy, Runaway Coach, Willow Witch | The Crooked Manor | Halloween village, burnt orange dusk |
| 20 Kintsugi Valley (`Porcelain`) | Rainy-Day Pig, Nesting Panda, China Shop Bull, Blossom Jar, Teetering Tower | The Thousand-Year Teapot | blue-and-white china mended with gold, jade sky |
| 21 Gleamdeep (`Gleam`) | Geodehog, Minecart Mole, Stained-Glass Bat, Drillhorn Beetle, Opal Axolotl | The Motherlode | underground, violet dark, crystals and lanterns |
| 22 Foldaway Isles (`Origami`) | Chatterfrog, Chainipede, Homework Hawk, Boxadillo, Flockephant | Once Upon a Dragon | bright blue afternoon, everything folded from printed paper |
| 23 The Last Stop (`Rail`) | Emotional Baggage, Punchpecker, Porter Camel, Level Croc, Rush Hour | The Iron Horse | petrol night, brass, lit windows, one train as long as the road |
| 24 Drizzletop (`Canopy`) | Sleepless Tarsier, Toucan't, Seedcopter, Touch-Up Chameleon, Rosette Panther | The Hundred-Year Nap | rainforest canopy in green mist, giant leaves, orchids, waterfalls, rope village |
| 25 The Velvet Circus (`Circus`) | Popcorn Poodle, Loose Cannon, Trapeze Lemur, Carousel Hare, Firehoop Lion | The Wandering Big Top | wine-red sky, midnight blue, cream and gold; one velvet curtain as long as the road, a stage with a moon on ropes |
| 26 Simmerwater (`Broth`) | Potsnapper, Chopstick Insect, Sunny Side Up, Dim Sumo, Yakitori | Noodle-Doodle-Doo | floating market at sunrise on a river of soup; one row of shops on stilts as long as the road, rice mountains, an egg for a sun |
| 27 The Mirror Flats (`Mirror`) | Skipping Stone, Early Riser, Swan Another, Nobody's Reflection, Mola Mola | Fata Morgana | dried salt lake at first light, white and pale lilac; above the water it is morning, in every reflection it is still night |
| 28 The Long Game (`Baize`) | Usual Suspects, Domino Effect, Card Shark, Knightmare, Kangaroll | Nobody | a table as large as a country in a dark green room, one brass lamp over all of it; ivory, ebony, red; one row of dominoes as long as the road |
| 29 The Weather Works (`Weather`) | Watering Gander, Lightning Bug, Windbag, Rainbow's End, Cold Draft | The Thunderhead | a factory above the clouds where weather is made by hand; azure sky, white cloud floor, copper and enamel; one conveyor belt of rain clouds as long as the road |
| 30 The Night Post (`Post`) | Snail Mail, P.S., Seal of Approval, Overdue Bill, Guess Who | Return to Sender | a sorting office as large as a town for letters that never arrived; ink-blue night, lanterns, brass tubes, letters falling like snow; one wall of pigeonholes as long as the road, behind the arena somebody's front door |
| 31 Thistledown Moor (`Moor`) | Wild Haggis, Woolly Jumper, Itsy Bitsy Piper, Moohair, Plaid Eagle | The Loch Mess Monster | a moor where everything is knitted, woven or felted, golden first light; standing stones in jumpers, thistles as tall as trees; the hills lie under one tartan blanket as long as the road, behind the arena a castle that is still on the needles |
| 32 Sudsea (`Suds`) | Hare Dryer, Tap Dancer, Comb Jelly, Terry Dactyl, Molar Bear | The Rubber Duchess | a bathroom as large as an ocean; aqua sky, mint tiles, foam mountains, bubbles as large as houses, taps like waterfalls; one procession of rubber ducks as long as the road on the edge of the bath, behind the arena the Duchess's own bath with a striped curtain |
| 33 Off the Map (`Chart`) | Topogopher, Globetrotter, Frillseeker, Narwhere, Cartogiraffe | The Anonymoose | the unfinished edge of an old sea chart, coloured in by hand; parchment sky, land in contour steps, little drawn mountains, compass roses; the further the road goes, the less of it is drawn; one range of hills in contour steps as long as the road, behind the arena the largest mountain there is, the left half of it |
| 34 Saltlick Observatory (`Salt`) | Gerbital, Earwitness, Weldebeest, Lladder, Nightjar | The Great Telescopine | a desert hill at night where fallen stars are mended and hung back; violet sky, turquoise sand, brass and lamplight; one line of mended stars from ladder to ladder as long as the road, behind the arena the observatory with its dome wide open |
| 35 The Big Dig (`Dig`) | Jack Hamster, Inchworm, Mixed Feelings, Bulldozer, Crane Fly | The Hydraulic Hydra | a building site as large as a city that will never be finished; clear blue morning, red clay, painted steel, a sky full of tower cranes; one street of houses in every stage of building as long as the road, behind the arena the largest dump truck there is, with grass and a house on its load |
| 36 After Hours (`Museum`) | Point Taken, Shortcuttle, Pollygon, Primate Collection, Pop Goes the Easel | Still Alive | a museum at night when the paintings come out of their frames; deep cobalt sky, gilding, velvet ropes; each of the five steps is painted by another hand (dots, flat shapes, planes, thick strokes, bold outlines); one green gallery wall as long as the road, some of its pictures only have a white gap left, behind the arena the front of the museum with a glass dome and two brushes as tall as towers |
| 37 The Hedge Fund (`Hedge`) | Grass Hopper, Box Jellyfish, Privet Detective, Lawn Moa, Yewnicorn | The Dead End | the garden of a palace that has been empty for a hundred years, on a summer evening that does not end; box, yew, ivy, white gravel, marble, coral and lemon roses, gilded tools; one hedge as long as the road with a clipped hunt on top, in which the fox runs behind the last hound; the gate is two swans of box whose necks make a heart, behind the arena the palace between two hills with a maze on each |
| 38 Eavesdrop (`Eaves`) | Screech Cowl, Clean Sweep, Catwalk, Flying Buttress, Water Strider | The Rookery | a city made of nothing but roofs, because nobody has ever seen the streets below; violet and rose dusk, slate, clay tiles, green copper, amber windows, smoke, swallows; one row of roofs as long as the road, the gate is an attic window as high as a house with green shutters, behind the arena the longest roof of all with two onion towers and the weathercock that decides where the wind blows |
| 39 The Marble Run (`Marble`) | Teeter Otter, Newt's Cradle, Hard to Swallow, Buckshot, Nautiloop | The Rampage | a wooden marble track as large as a mountain range in a playroom that has lost its walls; a bright mid-morning, blue above and cream along the horizon; pale beech, primary colours close by and pastels further off, glass marbles with a swirl in them; one red track as long as the road, through a wooden rainbow, round a loop, through the next rainbow; five floors in five colours, the gate has a loop on either side and a round labyrinth game for doors, behind the arena the tower where every marble starts, with the largest funnel there is |
| 40 Ragnarok (`Ragnarok`), **super epic** | Grimhound, Dread Raven, Spearback, Eightstorm, Rootwyrm | Fenrir | black-teal night, northern lights over the road, snow and sparks, cold lamps, fire only far off and above; along the whole road the wolf's chain with links as long as ships, behind the arena the world tree, half in leaf, half on fire |
| 41 Iron Eden (`Eden`) | Briarclaw, Veilwing, Ivory Fang, Siegetail, Grovestrider | Heartwood | a pale blue morning in the mist over fresh green, teal, rose and gold ground; the road runs through the ribs of a fallen war machine, waterfalls out of its plates, blossom trees; behind the arena a giant hand holding a wood |
| 42 Crimson Pass (`Crimson`) | Gale Reaper, Hellwheel, Storm Tengu, Thunder Nue, Silk Widow | Bone Shogun | a rose and gold dusk over cool stone, red maples, falling leaves; swords in the ground everywhere and as a row along every step, one rope bridge along both cliffs as long as the road, the gate a horned war helmet with a face for a door; behind the arena a mountain split by a sword taller than itself, and a white fortress |

- **Done for each:** scenery, gate, light, creatures with walks, a shared soul and a boss soul (both open with the usual "shards fly"; no trick of their own, because nine boss rarities may change the opening).
- **Missing before one can open:** a shop weapon and a boss weapon (twice as strong each time) with finishing scenes, a power check of its first numbers with `tools/sim_economy.luau`, music, and the tests that count on five regions.
- **Look at them in Studio:** `sh tools/region_studio.sh 12 .tmp/x.png` opens it, photographs it and locks it again; it also works from the worktree, once `main` has the new files. Photos: `assets/preview/studio_{underworld,celestial,frozen,festival,clockwork,ink,garden,storm,sugar,amber,arcade,pillow,savanna,hollow,porcelain,gleam,origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves,marble,ragna,eden,crimson}*.jpg`; souls: `studio_souls_10_16.jpg`, `studio_souls_17_21.jpg`, `studio_{origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves,marble,ragna,eden,crimson}_souls.jpg`. All creatures of a region large, once each: `assets/preview/{origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves,marble,ragna,eden,crimson}_creatures.jpg` (`tools/lineup.sh`). Both souls of a region: `sh tools/region_souls.sh 22 Chatterfrog OnceDragon .tmp/s.jpg`.
- **Players don't download them:** `src/server/Locked.server.luau` removes the models of locked regions when the server starts. Checked in Studio.
- **Order:** 37 and 38 both end with a boss that spreads its wings (the Dead End, the Rookery). If the order is ever changed, put another region between them; nothing depends on the numbers while they are locked.
- **Designs left out on purpose:** figures close to a living religion (a four-armed monk), a totem pole, a fan that looked like the Rising Sun flag.

## Ideas for later regions
Only when Artemis asks for more. Not discussed with Artemis; change or drop them freely.

**How a region is made**
1. Read `docs/new_region.md`: the whole recipe with sizes, numbers and traps. Then the files of one finished region: `marble_kit.py`, `creatures_marble1.py`, `creatures_marble2.py` (with `creatures_marble_boss.py`), `souls_marble.py`, `scenery_marble.py` in `assets/blender/` (or the same of `eaves`, `hedge` or `museum`), `src/client/fx/MovesFarthest.luau` (all walks from region 35 on), their sizes and steps in `src/client/fx/CreatureData.luau`, and `Marble.luau` in both `regions` folders.
2. Work in the worktree `.tmp/wt/worlds` (branch `worlds`, clean, equal to `main`). Begin every command with `cd` to it: the shell sometimes wakes up in another folder. Two builders can work at once, the second in `.tmp/wt/worlds2`; Studio only while you hold the landing turn.
3. Order that worked, 30 to 60 minutes a region: kit and three creatures → look → two strongest and the boss → look → walks and `walk.sh` → souls → scenery and gate in one file → look → data, `region_add.py`, weigh → all tests → commit → `git -C ../../.. merge --ff-only worlds` → `region_studio.sh` → fix the light → notes.
4. Studio must say `Mode: Edit` (`python3 tools/studio.py info`) before you photograph. If Artemis is playing, wait or go on in Blender.
5. After each region: commit, `GAME_STATE.md`, `docs/CONTRACT.md`, the table above, the wiki, and show Artemis the photo with one line per creature.

**Light:** neighbours should differ in light: 20 is a pale jade morning, 21 a dark cave, 22 a bright blue afternoon, 23 a petrol-blue night with amber windows, 24 a leaf-green noon in the mist, 25 a wine-red velvet sky with strings of lamps, 26 a coral and cream sunrise, 27 a pale lilac first light, 28 a dark bottle-green room under one lamp, 29 a clear azure late morning above white clouds, 30 a deep ink-blue night full of warm lanterns and falling letters, 31 a golden first light over moss and heather, 32 a bright aqua morning over mint tiles and white foam, 33 a late, warm parchment light with a peach glow low in the sky, 34 a clear indigo desert night over turquoise sand, full of hanging stars, 35 a clear cyan-blue morning over red clay, full of tower cranes, 36 a deep cobalt night over gilded frames, with five grounds in five strong colours, 37 a long golden summer evening, blue above and peach along the horizon, over gravel, marble and every green there is, 38 a violet and rose dusk over slate, clay and green copper, with a thousand amber windows, 39 a bright mid-morning, blue above and cream along the horizon, 40 a black-teal night with northern lights, 41 a pale blue misty morning, aqua and a breath of peach along the horizon, 42 a rose and gold dusk, wine-red to one side and pale rose to the other, over slate, moss and red maples.
| | Idea | Creatures | Boss |
|---|---|---|---|
| | **Shelfwood**, a lamplit forest of bookshelves (the Night Post's pigeonhole walls came close: give it trees, not walls) | a dinosaur called The Saurus, a bookworm | open |
| | **The Understudy**, backstage of an enormous theatre: painted seas on rollers, ropes, sandbags, a cardboard moon | animals made of props, costumes and stage machinery | an animal played by a crew that never comes out (not a dragon, region 22 has one) |
| | **Rise and Shine**, a breakfast table at dawn as large as a valley: toast cliffs, a river of milk, jam lakes | a toaster frog, a cereal shoal, a croissant armadillo | The Alarm Cluck: an alarm clock and a rooster in one |
| | **Do Not Disturb**, a grand hotel where every step is another floor | animals made of keys, bells and luggage lifts | the revolving door |
| | **The Drive-In**, a roadside cinema in salmon-pink dusk | animals that are chrome cars and diners | climbs down from the screen |
| | **Lost and Found**, a hall of everything anybody ever lost | a glove spider, an umbrella heron | the Odd One Out |
| | **The Glassworks**, a volcano where glass is blown: orange glow below, cool clear greens and blues above, bottles growing like trees | animals of blown glass, molten on one side and finished on the other | a glass whale still on the blowpipe, not cooled yet |
| | **The Perfumery**, a city of scent bottles in rose and gold haze, clouds of scent in the streets, stoppers like domes | a skunk that sells scent, a pug with a spray bulb | something with a very large nose |
| | **The Overpass**, a motorway junction so high and tangled that weather happens between its levels; everything on it is a road sign, a lane or a traffic light, at rush hour in a violet drizzle | a zebra crossing, a cat's eye, a roundabout that is a merry animal chasing its own tail | the Tailback: one very long animal that is its own traffic jam |
| | **The Greenhouse Effect**, a kitchen garden at night under one glass roof, where vegetables as large as houses are asleep and lit from inside like lanterns, frost flowers on the panes | a leek that wades, a pea pod rowed by its five peas, a garlic moth, an artichoke that folds up shy | the Compost Heap: warm, kind, enormous, and everything comes back to it |
| | **The Long Weekend**, a seaside pier in November, closed and foggy | a deckchair mantis, a rubber-ring walrus | the Pier itself, walking |
| | **Low Tide**, a harbour floor when the sea has gone out for the day: boats lying on their sides, ropes, buoys, pools that hold a piece of sky | whatever has been left behind and has to wait six hours | the Tide itself, coming back |
| | **The Sleeper Hold**, the cargo deck of an airship in moonlight, where the freight wakes up | crates, trunks and birdcages that stretch their legs | the ballast that wants to go up |
| | **The Hum**, a beehive as large as a cathedral at noon: walls of light coming through honey, wax galleries, everybody on a shift | a drone that has no idea what it is for, a waxwing, a bear nobody has noticed yet | the Queue: everyone in the hive, standing in line |
| | **Fossil Fuel Station**, a petrol station in a painted desert at first light that has been closed since before there were cars | animals of stone that still want to be filled up | whatever the oil used to be |

**Seen often already,** so think twice: samurai armour and horned helmets (7, 10, 42: enough), a skeleton giant, a spider lady, a face in a wheel, scythes for arms (41, 42), a snake as a tail, red maples, swords in the ground, a giant sword in a mountain (42), machines overgrown with plants, ivory armour with brass rims, a scorpion with a gun, a sabre-toothed cat, a ray (13, 41), a raptor (15, 41), a walking garden, giant ribs over the road and a giant hand (41), blossom trees (41), wolves and hounds (Moon Wolf 1, Lava Hound 3, the Grimhound and Fenrir 40: enough), a raven, a boar and a war horse (40), burning roots and a world tree (40), giant chains and northern lights (40), rams and goats (Cloud Ram 5, a flying goat 38, the Rampage 39), deer (Star Stag 7, Buckshot 39), marbles (39), toys in primary colours (10, 39), loops and spirals (39), cats (Catwalk 38), anteaters (37: enough; region 38 had built one on the same morning), bosses with raised wings (37 and 38, one after the other: enough), wings made of buildings (38), a skunk, a flying goat and a cat in two halves (38), lit windows on a body (19, 38), owls (8, 38), maze wings and a griffin (37), topiary and roses (37), a unicorn (37), a detective with a magnifying glass (37), croquet (37), jellyfish (1, 32, 37), long necks bent to the ground (37), tall wading birds, turtles and crabs, snakes, knights and samurai, golems, things in a top hat, ghosts, bosses that sleep (24), an octopus with raised arms (Tide Kraken), a sun or moon as a large disc behind the arena (25, 27), a boss in an armchair (28), sharks (Shark Guard, Card Shark, the Thunderhead), moths (Moon Moth, Return to Sender), snails (7, 30), a sea monster with a long neck (31), patchwork and wool (17, 31), bears (2nd creature of the Forest, 17, 32), hares and rabbits (5, 25, 32), birds in a costume (29, 30, 32), **moose (Guess Who in the Night Post, 30, and the Anonymoose, 33: enough)**, giraffes (18, 33), beetles (21, 33), small rodents (33, 34, 35: enough), a ball that an animal rolls (33, 34), long necks (15, 18, 31, 33, 34), moustaches and buck teeth (33, 34), bulls (3, 20, 35), many necks on one body (the Hydraulic Hydra, 35), half-built houses (35), dogs (3, 5, 16, 25, 36), lobsters and gilded frames (36), and an unfinished building behind the arena (a castle on the needles 31, half a mountain 33). Before choosing an animal, look it up by its kind and not only by its name: `grep -il moose assets/blender/creatures_*.py`; Guess Who says nothing about a moose in its name, and region 33 got a second one that way. **With two builders at work also look into the other one's branch** (`git show worlds:src/client/fx/CreatureData.luau | tail`): both had made a frilled lizard called Frillseeker on the same morning.

## Waiting for Artemis
1. **The brief from ChatGPT.** Artemis talks with ChatGPT (it reads `GAME_STATE.md` on GitHub) about what "not enough to do" means, monster types, nine boss rarities, trading and how other games keep players. Don't design these alone; build from the brief Artemis brings back.
2. **Playtest.** Artemis has not played the five-region version yet. Expect feedback on pace, scenes and the new creatures, and on the photos of the locked regions.
3. **Listen** to the previews in `assets/audio/preview/` and the tracks in `assets/audio/music/`.
4. **Magma Turtle:** its health jump is bigger than the Volcano Dragon's. A tested fix is ready, not applied: `tools/proposal_magma.luau`. It can go in with the longer regions.
5. **Controller:** Home, shrine and shop need the View button first and nothing says so. The D-pad's left, right and down are free.
6. Selling a world-boss summon for Robux may count as a paid random item, because the soul's rarity is random.
7. **Crane Fly (region 35)** carries a portable toilet on its hook: keep it, or swap it for something else? Asked on 2026-12-26, no answer yet.
8. **Order of regions 37 and 38:** both end with a boss that spreads its wings. Change places with another region if it bothers Artemis.
9. **Wild Boar and Sea Horse** (open regions) move slightly less since 2026-12-26, because the walk test caught them now and then. Ask whether they still look right.

## Checked in Studio, 2026-12-28: the packed models
- Roblox's own code opened all 474 files and unpacked all 9,852 meshes to the right bytes; opening costs 0.4 ms a file, rearranging 0.2 ms a mesh on average.
- Loading takes as long as before (Wild Boar 361 ms, before 344; Heaven's scenery 1,166, before 1,167; the fox 2,450, before 2,466): waiting for frames decides, not the unpacking. From Play to the finished village 11.3 s, before 11.4. LuaHeap 771 MB, before 785.
- Forest and Heaven (gate, steps, herds, bosses) photographed before and after from the same places, Simmerwater and The Hedge Fund against their old photos, souls of both kinds, a Sun Spear scene: no difference, nothing in the log.

## Checked in Studio, 2026-12-25 and 26
- **The thirty-seven locked regions:** most steps, the gates and all bosses in their arenas; the Star Bow's scene against the Glacier Mammoth; the Fortune Cat's soul up to Rare; a Skull Spider landing on a farm. Heaven unchanged with five regions open.
- **Whole road through all five regions** by real server requests (`road_run`): 239 catches, all five bosses, no fault in the game. The script's very first check asks before its jump has reached the server and may print one `far`.
- Underwater and Heaven: scenery, gates, their ten creatures and two bosses, full scenes of the four new weapons, the souls of the Sea Dragon King, Star Emperor, Thunder God and Phoenix. Pictures: `assets/preview/studio_*.jpg`.
- Plaza, village, first herd and Lava; the fox, Thunder God and Phoenix arriving in turn; walking in the herds and on a neighbour's farm.

## Not checked yet
- **The packed models on a phone and in a published place.** On this PC they are proven (see "Checked in Studio, 2026-12-28"). The largest mesh takes 18 ms to rearrange here, so a phone may need 50 to 100 ms for the handful of meshes above 10,000 triangles (in Sugar, Moor, Suds and Chart), all in locked regions: watch for a hitch there.
- **The locked regions 6 to 39.** They were looked at in Studio on photos: scenery, gate, one herd per step, the boss standing in its arena, both souls while they open. Nobody has yet
  - walked through one by hand (getting stuck, seeing under a floor, things that stand in the way);
  - fought one of their creatures or bosses with the finishing scenes (only the Glacier Mammoth was): does the camera still see a boss that is 80 wide, does the weapon reach it, does the giant fall without cutting through the scenery;
  - filled a farm with them, large ones side by side, flying ones among them;
  - measured the frame rate, least of all on a phone or with several players; or seen them on a phone screen at all;
  - simulated their first numbers. Health, soul power and gold only follow fixed steps from the region before.
- **Close to the triangle limit of 255,000 for a whole region:** 29, 31, 32, 33, 35 and 37. Should a phone struggle, start there: fewer far pieces, lighter cliffs. The lightest are the Foldaway Isles (22) and the Mirror Flats (27); The Marble Run has about 197,000, Ragnarok 202,000, Iron Eden 231,000 (its creatures are heavy too: 12,000 to 16,000 each), Crimson Pass 246,000 (creatures 7,000 to 16,000). Heaven, which is open, has 209,000.
- The darker stairs of regions 11 and 12, changed after their photos, were only seen in Blender.
- The new world bosses being hit, falling, and living on a farm. The shared souls of the ten new creatures. The four new weapons in the hand while walking. Bubbles and light rays with a player standing in Underwater.
- A full trident scene right after buying it: its water model loads late, and until then the short scene plays.
- Fight cameras against the new gate and trees in the village; a giant landing on a farm.
- The menus of attachments and daily tasks, switched on.
- Phones, controllers and two real players: tested only in imitation (`tests/`). Frame rate on a phone is unmeasured; the counts are in `docs/performance.md`.
- What each helper wanted looked at: `docs/merge/<name>.md`, "Look at in Studio".

## Known problems
- Saved power and gold stop at 9e15 (`LARGEST` in `src/server/Save.luau`), and one Fortune Cat is worth 1.8e16. Harmless while saving is off and region 9 is locked; raise it before that region opens.
- A standing foot still slips 12 to 33% of the ground covered; with very short legs (Trick Bucket, Rainy-Day Pig, Geodehog and others) about half.
- `tests/walk.sh` starts at random moments, so a creature that is only just over the limit of 9 degrees a frame fails in one run of twenty. On 2026-12-26 one run failed, most likely on the Woolly Jumper's knee (9.005 in one of 60 tries). It, the Wild Boar and the Sea Horse now move a tenth less and reach 8.5 at most in 70 tries each; the Paper Tiger was cured before. The Broom Bandit's head reached 9.28 once and 8.6 at most in the last 60 tries. If a run fails, look at the name with `sh tests/walk.sh snap:Name:60` before you look anywhere else.
- **Roblox publishes places up to 100 MB.** The built place has 34.5 MB with 39 regions since the models are packed (2026-12-28; 80.1 MB before), and a new region adds about 1 MB, the largest so far 1.6: room for about 60 more. For the launch the locked regions have to be left out of the published build anyway: `Locked.server.luau` only removes them once the server is running, so the file on Roblox would still hold all of them. **This step isn't set up yet.** Ways: a build without the files of locked regions, or a second place. Artemis decides.
- `tools/count_cost.py` without `--models` (hands the game's code over on the command line, too much for Linux by now), `tools/film.py` (gets no picture from the game's code) and `tools/world_view.sh` (doesn't load `shared/regions`) don't run either. All three were broken before the models were packed.
- `tools/storyboard.sh` (finishing scenes as pictures without Studio) is broken: it still calls `Mesh.preload`, which is gone, and behind that `Fx.strike` ends at once in the imitation. Found on 2026-12-26, older than region 37. Use `tools/show.py` in Studio, or repair it before new weapons are made.
- Roblox needs "Allow Mesh / Image APIs" on, and an ID-verified owner, or no model appears in the published game.
- A script that times every hit perfectly wins about 17 times a minute; the fastest honest player about 13. All attacks tried: `docs/security_review.md`.
- Gold: about 694K left after Lava, 3.6M after Underwater, 20M after Heaven, unless attachments are switched on.
- `Save.VERSION` is 2 once a save holds attachments or daily tasks. Older code refuses newer saves.

## Next steps, in order
1. **Artemis plays** the five open regions, looks at the photos of the locked ones, and says what to change. Do that first.
2. **The brief from ChatGPT** about giving players more to do. Build from it, not from guesses.
3. **Longer regions,** together with the new things to do.
4. The list under "Not checked yet".
5. **Launch:** `docs/launch/checklist.md`, after its texts are brought up to five regions, and with a published build that leaves the locked regions out (see "Known problems").

New regions are not on this list. They start again only when Artemis asks.

## Commands
- All tests: `sh tests/all.sh` (three minutes); with a number behind it, on a copy with that many regions open. One region: `sh tests/region.sh Heaven open`. After adding a creature with legs: `python3 tools/soles.py`.
- Compile check and place file: `tools/build.sh`.
- A scene in Studio: `python3 tools/show.py out.png "strike TideTrident SeaDragonKing full boss 0 0 0 1 Underwater" 1.3 1.9 2.9` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`). The same without Studio, `tools/storyboard.sh`, has not worked since an older change of `Mesh` and `Fx.strike`.
- One Blender file: `sh tools/blender.sh creatures_storm1.py -- look back BottleImp`; one creature large, from any side: `sh tools/closeup.sh`; a sheet of pictures: `sh tools/sheet.sh .tmp/x.png BottleImp CaptainGull`.
- A region's scenery: `sh tools/region_build.sh Frozen frozen [night]` exports, checks and draws it; `python3 tools/region_cost.py FrozenScenery .tmp/frozen.txt` says what weighs most. Light tried live: `sh tools/region_moods.sh`.
- Places in Studio: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|herd walk Heaven"`. Far regions load only near the player: raise `regionScenery` and `regionNear` first.
- Real play by script: the commands at the top of `src/client/dev/Showcase.client.luau`. World bosses come in list order: `world 3`, again for the next.
- The whole road: `python3 tools/check.py road_run --fresh`, then again without `--fresh` until the last boss falls.
- Economy: `nice -n 19 tools/bin/luau tools/sim_economy.luau`. Results for the new regions: `docs/economy_new_regions.md`.
