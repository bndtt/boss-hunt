# Boss Hunt: handoff

Updated 2026-12-26, 13:13. Rules: `CLAUDE.md`. Design: wiki `boss-hunt`.

## Your job now
**Build the next region, then keep going: more worlds, more creatures.** 38 regions stand. Two builders can work at once, in `.tmp/wt/worlds` and `.tmp/wt/worlds2` (rules in `docs/new_region.md`); Studio only while you hold the landing turn. Artemis, 2026-12-25, after the report on regions 18 to 21: "keep going with more regions and mobs". Names and looks are yours ("surprise me"), so don't ask, build. Finish one region before the next, keep them locked, **no new mechanics and no new weapons**. Artemis playtests later.

**Start here**
1. Read `docs/new_region.md`: the whole recipe with sizes, numbers and traps. Then read the files of one finished region: `eaves_kit.py`, `creatures_eaves1.py`, `creatures_eaves2.py` (with `creatures_eaves_boss.py`), `souls_eaves.py`, `scenery_eaves.py` in `assets/blender/` (or the same of `hedge`, `museum` or `dig`), `src/client/fx/MovesFarthest.luau` (all walks from region 35 on go in there; the older files are closed), their sizes and steps in `src/client/fx/CreatureData.luau`, and `Eaves.luau` in both `regions` folders. That is all you need to know.
2. Work in the worktree `.tmp/wt/worlds` (branch `worlds`, clean, equal to `main`). Begin every command with `cd` to it: the shell sometimes wakes up in another folder.
3. Order that worked, about 30 minutes a region: kit and three creatures → look → two strongest and the boss → look → walks and `walk.sh` → souls → scenery and gate in one file → look → data, `region_add.py`, weigh → all tests → commit → `git -C ../../.. merge --ff-only worlds` → `region_studio.sh` → fix the light → notes.
4. Studio must say `Mode: Edit` (`python3 tools/studio.py info`) before you photograph. If Artemis is playing, wait or go on in Blender.
5. After each region: commit, `GAME_STATE.md`, `docs/CONTRACT.md`, the table below, the wiki, and show Artemis the photo with one line per creature.

**Ideas for the next ones, not discussed with Artemis; change or drop them freely.** Neighbours should differ in light: 20 is a pale jade morning, 21 a dark cave, 22 a bright blue afternoon, 23 a petrol-blue night with amber windows, 24 a leaf-green noon in the mist, 25 a wine-red velvet sky with strings of lamps, 26 a coral and cream sunrise, 27 a pale lilac first light, 28 a dark bottle-green room under one lamp, 29 a clear azure late morning above white clouds, 30 a deep ink-blue night full of warm lanterns and falling letters, 31 a golden first light over moss and heather, 32 a bright aqua morning over mint tiles and white foam, 33 a late, warm parchment light with a peach glow low in the sky, 34 a clear indigo desert night over turquoise sand, full of hanging stars, 35 a clear cyan-blue morning over red clay, full of tower cranes, 36 a deep cobalt night over gilded frames, with five grounds in five strong colours, 37 a long golden summer evening, blue above and peach along the horizon, over gravel, marble and every green there is, 38 a violet and rose dusk over slate, clay and green copper, with a thousand amber windows.
| | Idea | Creatures | Boss |
|---|---|---|---|
| 39 | **Shelfwood**, a lamplit forest of bookshelves (the Night Post's pigeonhole walls came close: give it trees, not walls) | a dinosaur called The Saurus, a bookworm | open |
| | **The Understudy**, backstage of an enormous theatre: painted seas on rollers, ropes, sandbags, a cardboard moon | animals made of props, costumes and stage machinery | an animal played by a crew that never comes out (not a dragon, region 22 has one) |
| | **Rise and Shine**, a breakfast table at dawn as large as a valley: toast cliffs, a river of milk, jam lakes | a toaster frog, a cereal shoal, a croissant armadillo | The Alarm Cluck: an alarm clock and a rooster in one |
| | **The Marble Run**, a wooden marble track as large as a mountain range, glass marbles with a swirl of light in them, everything rolls downhill | animals that carry, juggle or swallow marbles | a giant that has lost its marbles and wants them back |
| | **Do Not Disturb**, a grand hotel where every step is another floor | animals made of keys, bells and luggage lifts | the revolving door |
| | **The Drive-In**, a roadside cinema in salmon-pink dusk | animals that are chrome cars and diners | climbs down from the screen |
| | **Lost and Found**, a hall of everything anybody ever lost | a glove spider, an umbrella heron | the Odd One Out |
| | **The Glassworks**, a volcano where glass is blown: orange glow below, cool clear greens and blues above, bottles growing like trees | animals of blown glass, molten on one side and finished on the other | a glass whale still on the blowpipe, not cooled yet |
| | **The Perfumery**, a city of scent bottles in rose and gold haze, clouds of scent in the streets, stoppers like domes | a skunk that sells scent, a pug with a spray bulb | something with a very large nose |
| | **The Overpass**, a motorway junction so high and tangled that weather happens between its levels; everything on it is a road sign, a lane or a traffic light, at rush hour in a violet drizzle | a zebra crossing, a cat's eye, a roundabout that is a merry animal chasing its own tail | the Tailback: one very long animal that is its own traffic jam |
| | **The Greenhouse Effect**, a kitchen garden at night under one glass roof, where vegetables as large as houses are asleep and lit from inside like lanterns, frost flowers on the panes | a leek that wades, a pea pod rowed by its five peas, a garlic moth, an artichoke that folds up shy | the Compost Heap: warm, kind, enormous, and everything comes back to it |
| | **The Long Weekend**, a seaside pier in November, closed and foggy | a deckchair mantis, a rubber-ring walrus | the Pier itself, walking |

**Seen often already,** so think twice: anteaters (37: enough; region 38 had built one on the same morning), bosses with raised wings (37 and 38, one after the other: enough), wings made of buildings (38), a skunk, a flying goat and a cat in two halves (38), lit windows on a body (19, 38), owls (8, 38), maze wings and a griffin (37), topiary and roses (37), a unicorn (37), a detective with a magnifying glass (37), croquet (37), jellyfish (1, 32, 37), long necks bent to the ground (37), tall wading birds, turtles and crabs, snakes, knights and samurai, golems, things in a top hat, ghosts, bosses that sleep (24), an octopus with raised arms (Tide Kraken), a sun or moon as a large disc behind the arena (25, 27), a boss in an armchair (28), sharks (Shark Guard, Card Shark, the Thunderhead), moths (Moon Moth, Return to Sender), snails (7, 30), a sea monster with a long neck (31), patchwork and wool (17, 31), bears (2nd creature of the Forest, 17, 32), hares and rabbits (5, 25, 32), birds in a costume (29, 30, 32), **moose (Guess Who in the Night Post, 30, and the Anonymoose, 33: enough)**, giraffes (18, 33), beetles (21, 33), small rodents (33, 34, 35: enough), a ball that an animal rolls (33, 34), long necks (15, 18, 31, 33, 34), moustaches and buck teeth (33, 34), bulls (3, 20, 35), many necks on one body (the Hydraulic Hydra, 35), half-built houses (35), dogs (3, 5, 16, 25, 36), lobsters and gilded frames (36), and an unfinished building behind the arena (a castle on the needles 31, half a mountain 33). Before choosing an animal, look it up by its kind and not only by its name: `grep -il moose assets/blender/creatures_*.py`; Guess Who says nothing about a moose in its name, and region 33 got a second one that way. **With two builders at work also look into the other one's branch** (`git show worlds:src/client/fx/CreatureData.luau | tail`): both had made a frilled lizard called Frillseeker on the same morning.

## Right now
**The road has five regions, playable in Studio: Forest, Desert, Lava, Underwater, Heaven.** 30 creatures, 12 weapons, three world bosses, a rich farm village. **Thirty-three more regions are built and locked: Underworld, Celestial, Frozen Peaks, Spirit Festival, Clockwork City, Ink Scroll, Giant's Garden, Storm Isles, Sugar Dynasty, Amber Age, Midnight Arcade, Pillow Kingdom, Safari Symphony, Pumpkin Hollow, Kintsugi Valley, Gleamdeep, Foldaway Isles, The Last Stop, Drizzletop, The Velvet Circus, Simmerwater, The Mirror Flats, The Long Game, The Weather Works, The Night Post, Thistledown Moor, Sudsea, Off the Map, Saltlick Observatory, The Big Dig, After Hours, The Hedge Fund, Eavesdrop** (198 creatures, see below). Nothing is published, nothing survives the server closing. Everything is on `main`, pushed to GitHub on 2026-12-25 with seven locked regions, so ChatGPT can read about them. Everything after that is only local; the next push needs a new OK from Artemis.

- **Studio** is open on `~/Documents/BossHunt/BossHunt.rbxl`, Rojo on port 34873. After a PC restart, start Rojo again (wiki `boss-hunt-tech`); Artemis types 34873 over 34872 and clicks Connect. After closing Studio, run `tools/build.sh` before opening the place.
- **Until the playtest and the ChatGPT talk: only regions and creatures, no new mechanics** (Artemis, 2026-12-25). Names and looks are the agent's choice; weapons for the new regions come later, after Artemis' feedback on the current ones.
- **Merge in a separate folder.** Rojo sends every file in `src` to Studio at once, conflict markers included. Use a worktree under `.tmp/wt` (the last one is `worlds`, equal to `main`) and fast-forward `main` when the tests pass. The other worktrees in `.tmp/wt` belong to finished helpers and are all merged; they can go (`git worktree remove`), about 3.3 GB.
- **Git:** private GitHub repository `bndtt/boss-hunt` (remote `origin`), first pushed 2026-12-25 at Artemis' request so ChatGPT can read `GAME_STATE.md`. Only `main` is pushed. Artemis says when to push, at the end of each session.
- **Mouse stuck on one side of Studio?** Close and reopen Studio (`tools/reopen.sh`, with Artemis' OK), then Artemis reconnects Rojo. That fixed it on 2026-12-25.
- **Mouse and keyboard:** ask Artemis before using them.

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

## The thirty-three locked regions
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

- **Done for each:** scenery, gate, light, creatures with walks, a shared soul and a boss soul (both open with the usual "shards fly"; no trick of their own, because nine boss rarities may change the opening).
- **Missing before one can open:** a shop weapon and a boss weapon (twice as strong each time) with finishing scenes, a power check of its first numbers with `tools/sim_economy.luau`, music, and the tests that count on five regions.
- **Look at them in Studio:** `sh tools/region_studio.sh 12 .tmp/x.png` opens it, photographs it and locks it again; it also works from the worktree, once `main` has the new files. Photos: `assets/preview/studio_{underworld,celestial,frozen,festival,clockwork,ink,garden,storm,sugar,amber,arcade,pillow,savanna,hollow,porcelain,gleam,origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves}*.jpg`; souls: `studio_souls_10_16.jpg`, `studio_souls_17_21.jpg`, `studio_{origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves}_souls.jpg`. All creatures of a region large, once each: `assets/preview/{origami,rail,canopy,circus,broth,mirror,baize,weather,post,moor,suds,chart,salt,dig,museum,hedge,eaves}_creatures.jpg` (`tools/lineup.sh`). Both souls of a region: `sh tools/region_souls.sh 22 Chatterfrog OnceDragon .tmp/s.jpg`.
- **Players don't download them:** `src/server/Locked.server.luau` removes the models of locked regions when the server starts. Checked in Studio.
- **Designs left out on purpose:** figures close to a living religion (a four-armed monk), a totem pole, a fan that looked like the Rising Sun flag.

## Waiting for Artemis
1. **The brief from ChatGPT.** Artemis talks with ChatGPT (it reads `GAME_STATE.md` on GitHub) about what "not enough to do" means, monster types, nine boss rarities, trading and how other games keep players. Don't design these alone; build from the brief Artemis brings back.
2. **Playtest.** Artemis has not played the five-region version yet. Expect feedback on pace, scenes and the new creatures, and on the photos of the locked regions.
3. **Listen** to the previews in `assets/audio/preview/` and the tracks in `assets/audio/music/`.
4. **Magma Turtle:** its health jump is bigger than the Volcano Dragon's. A tested fix is ready, not applied: `tools/proposal_magma.luau`. It can go in with the longer regions.
5. **Controller:** Home, shrine and shop need the View button first and nothing says so. The D-pad's left, right and down are free.
6. Selling a world-boss summon for Robux may count as a paid random item, because the soul's rarity is random.

## Checked in Studio, 2026-12-25
- **The thirty-three locked regions:** most steps, the gates and all bosses in their arenas; the Star Bow's scene against the Glacier Mammoth; the Fortune Cat's soul up to Rare; a Skull Spider landing on a farm. Heaven unchanged with five regions open.
- **Whole road through all five regions** by real server requests (`road_run`): 239 catches, all five bosses, no fault in the game. The script's very first check asks before its jump has reached the server and may print one `far`.
- Underwater and Heaven: scenery, gates, their ten creatures and two bosses, full scenes of the four new weapons, the souls of the Sea Dragon King, Star Emperor, Thunder God and Phoenix. Pictures: `assets/preview/studio_*.jpg`.
- Plaza, village, first herd and Lava; the fox, Thunder God and Phoenix arriving in turn; walking in the herds and on a neighbour's farm.

## Not checked yet
- In the locked regions: walking through by hand, the other souls and bosses in a fight, a farm full of the new giants, frame rate. Counted: 155,000 to 260,000 triangles for a whole region, Heaven has 209,000. The darker stairs of regions 11 and 12, changed after their photos, were only seen in Blender.
- The new world bosses being hit, falling, and living on a farm. The shared souls of the ten new creatures. The four new weapons in the hand while walking. Bubbles and light rays with a player standing in Underwater.
- A full trident scene right after buying it: its water model loads late, and until then the short scene plays.
- Fight cameras against the new gate and trees in the village; a giant landing on a farm.
- The menus of attachments and daily tasks, switched on.
- Phones, controllers and two real players: tested only in imitation (`tests/`). Frame rate on a phone is unmeasured; the counts are in `docs/performance.md`.
- What each helper wanted looked at: `docs/merge/<name>.md`, "Look at in Studio".

## Known problems
- Saved power and gold stop at 9e15 (`LARGEST` in `src/server/Save.luau`), and one Fortune Cat is worth 1.8e16. Harmless while saving is off and region 9 is locked; raise it before that region opens.
- A standing foot still slips 12 to 33% of the ground covered; with very short legs (Trick Bucket, Rainy-Day Pig, Geodehog and others) about half.
- `tests/walk.sh` starts at random moments and once in about twenty runs reported the Wild Boar's `legFR` at 9.3 degrees in one frame, just over the limit of 9. It paws the ground a little too fast when it sets off; older than these regions, not fixed. The Broom Bandit's head did the same once (9.28). The Paper Tiger's knee, which did the same, is cured since 2026-12-26 (steps one degree shorter; at most 6.7 in 200 tries).
- Roblox needs "Allow Mesh / Image APIs" on, and an ID-verified owner, or no model appears in the published game.
- A script that times every hit perfectly wins about 17 times a minute; the fastest honest player about 13. All attacks tried: `docs/security_review.md`.
- Gold: about 694K left after Lava, 3.6M after Underwater, 20M after Heaven, unless attachments are switched on.
- `Save.VERSION` is 2 once a save holds attachments or daily tasks. Older code refuses newer saves.

## Next steps, in order
1. **Go on with new regions, with the next one, for as long as Artemis hasn't playtested** (see "Your job now").
2. Artemis' playtest feedback, and the brief from ChatGPT. Both go before new regions as soon as they arrive.
3. Longer regions, together with the new things to do.
4. The list under "Not checked yet".
5. Launch: `docs/launch/checklist.md`, after its texts are brought up to five regions.

## Commands
- All tests: `sh tests/all.sh` (three minutes); with a number behind it, on a copy with that many regions open. One region: `sh tests/region.sh Heaven open`. After adding a creature with legs: `python3 tools/soles.py`.
- Compile check and place file: `tools/build.sh`.
- A scene in Studio: `python3 tools/show.py out.png "strike TideTrident SeaDragonKing full boss 0 0 0 1 Underwater" 1.3 1.9 2.9` (also `open|absorb|farm <creature> <rarity 1-7> <size 1-4>`). A scene without Studio: `sh tools/storyboard.sh <weapon> <creature> <full|short|windup>`.
- One Blender file: `sh tools/blender.sh creatures_storm1.py -- look back BottleImp`; one creature large, from any side: `sh tools/closeup.sh`; a sheet of pictures: `sh tools/sheet.sh .tmp/x.png BottleImp CaptainGull`.
- A region's scenery: `sh tools/region_build.sh Frozen frozen [night]` exports, checks and draws it; `python3 tools/region_cost.py FrozenScenery .tmp/frozen.txt` says what weighs most. Light tried live: `sh tools/region_moods.sh`.
- Places in Studio: `python3 tools/views.py out.png "spawn|0 9 30 0 14 -60" "do|herd walk Heaven"`. Far regions load only near the player: raise `regionScenery` and `regionNear` first.
- Real play by script: the commands at the top of `src/client/dev/Showcase.client.luau`. World bosses come in list order: `world 3`, again for the next.
- The whole road: `python3 tools/check.py road_run --fresh`, then again without `--fresh` until the last boss falls.
- Economy: `nice -n 19 tools/bin/luau tools/sim_economy.luau`. Results for the new regions: `docs/economy_new_regions.md`.
