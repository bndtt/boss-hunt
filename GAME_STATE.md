# Boss Hunt: game state and intent

Updated 2026-12-25. One page about what the game is, how it plays today, and what its creator, Artemis, wants from it.

**If you are an AI helping Artemis with ideas, start here.** You are the sparring partner for design; a separate coding agent (Claude Code) builds the game. See "How to help" at the end. Exact numbers are in [`src/shared/Config.luau`](src/shared/Config.luau); it is always right when this page disagrees. Technical status is in [`HANDOFF.md`](HANDOFF.md).

## In one paragraph
Boss Hunt is a Roblox game in an anime-mythology style. You walk up one long mountain road, destroy giant creatures in **one cinematic hit**, tap their soul open to see how rare it is, and then make one choice: **absorb** it for power, or **farm** it so the giant walks around your plot and earns gold. More power and better weapons let you take on bigger creatures, up to a boss at the end of each region.

**Status:** playable in Roblox Studio, not published. No real player has tried it yet; pace and balance come from simulations. Artemis has not played the five-region version yet. Until then only regions and creatures are added, no new mechanics (Artemis, 2026-12-25).

## What Artemis wants
- **Goal:** a game that makes good money, with kids as the main audience and cool enough for teenagers.
- **Approach:** take formulas that already work on Roblox (Steal An Egg, Snipe For Animals) and add an original twist.
- **How it should feel:** cinematic and "super satisfying". Every weapon has its own finishing scene. Opening a soul feels like a slot machine crossed with a star drop.
- **How Artemis feels about it now (2026-12-25):** "I feel like the animations and monsters feel really cool, but I think there's not enough to do in the game." **This is the biggest open problem. Judge every idea by whether it fixes this.**
- **Fast release**, then new regions and events as updates.

## The core loop
1. **Find a creature.** Herds roam the road. A creature's tag shows whether you can win, need a timed hit, or are too weak.
2. **Strike once.** Damage = power x weapon x timing. Tap = 1x, good timing 1.15x, perfect timing 1.5x. If the damage reaches the creature's health, you win. If not, nothing is lost.
3. **Tap the soul open.** Each tap climbs one rarity and cracks it open further. The result is fixed at the hit; tapping only reveals it.
4. **Choose.** *Absorb*: power now. *Farm*: gold every second. A farm starts with 3 places and grows to 6. When it is full, a new creature can replace one, and the old one pays half its power.
5. **Spend gold** on weapons and farm places, beat the five creatures of a region to open its boss gate, beat the boss, and enter the next region.

Hitting harder than needed pays bonus gold, never a rarer soul. A new player's fifth catch is always Epic or better, once.

### Rarity and size
| Rarity | Chance | Power | Gold |
|---|---|---|---|
| Normal | 60% | x1 | x1 |
| Uncommon | 25% | x1.2 | x2 |
| Rare | 10% | x1.5 | x4 |
| Epic | 3.5% | x2 | x8 |
| Legendary | 1.2% | x3 | x20 |
| Mythical | 0.25% | x4 | x60 |
| Celestial | 0.05% | x5 | x200 |

Size is rolled separately: Normal 80%, Big 15%, Giant 4%, Colossal 1%. Size multiplies gold (x1, x1.5, x3, x8) and how big the creature is. A Colossal towers over the whole village, and everyone can see it.

## The world
One road that climbs a mountain. Behind the start is the **farm village**: 8 players, 8 plots, everyone sees everyone's giants. Fences and gates turn from wood to stone to gold as a farm earns more.

| Region | Creatures, weakest first | Boss | Shop weapon | Boss's weapon | Power needed |
|---|---|---|---|---|---|
| Forest | Jelly Spirit, Wild Boar, Moon Wolf, Bamboo Bear, Jade Golem | Forest King | Sun Spear x1.5, Thunder Hammer x2.5 | Ruyi Jingu Bang x4 | none |
| Desert | Scarab, Scorpion, Cobra, Jackal Guard, Stone Sphinx | Sand Colossus | Scarab Sickle x6 | Eye of the Storm x8 | 5 thousand |
| Lava | Fire Lizard, Magma Turtle, Lava Hound, Obsidian Knight, Bull Demon | Volcano Dragon | Dragonmaw x12 | Dragonfang Scythe x16 | 350 thousand |
| Underwater Palace | Pearl Crab, Lantern Fish, Sea Horse, Shark Guard, Tide Kraken | Sea Dragon King | Tide Trident x24 | Abyss Anchor x32 | 15 million |
| Heavenly Palace | Cloud Ram, Jade Rabbit, Storm Crane, Lion Dog, Heaven Guard | Star Emperor | Cloud Fan x48 | Star Bow x64 | 750 million |

**Built but locked (2026-12-26): twenty-one more regions, 126 more creatures.** Players can't see or reach them yet. They come after Heaven, in this order, as future updates. Each has five steps, a gate and a boss like the others; their weapons are not made yet.

| Region | Look | Creatures, weakest first | Boss |
|---|---|---|---|
| Underworld | Night. Red spider lilies, a river of souls, bones of giants, lantern street; the road ends at a hall built round a demon's skull | Candle Imp, Grave Toad, Ferryman (rows a boat of ribs over land), Skull Spider, Soul Warden | Soul Judge, a giant skeleton in a judge's hat who drags himself along on his hands, souls burning in his ribs |
| Celestial | Space. Moon meadow, meteors, crystals, an observatory; the road ends at a black hole | Planet Snail, Moon Moth, Star Stag, Eclipse Keeper, Nova Samurai | Star Whale, a whale with wings, after the old story of the Kunpeng |
| Frozen Peaks | Sunny winter afternoon. Snowy pines, hot springs, frozen lake, ice caves; northern lights over a winter palace | Snow Monkey (in a hot tub), Tusk Seal, Frost Owl, Lantern Yeti, Snow Maiden | Glacier Mammoth, with a palace on its back |
| Spirit Festival | Evening. Cherry lane, food stalls, goldfish pond, stage of masks, fireworks hill; a castle of paper and light | Umbrella Imp, Drum Tanuki, Koi Kite, Mask Dancer, Firework Oni | Fortune Cat, a giant lucky cat on a parade float full of gold |
| Clockwork City | Bright morning in a toy town of brass and turquoise. Trees with winding keys, a puppet workshop, a water clock, giant clocks, a theatre street; the great clock at the end | Tea Page (two faces, one kind, one furious), Wooden Ox (after the old legend of the self-walking ox), Cog Peacock, String Ronin (a puppet whose strings nobody holds), Hour Golem (strikes the hour on his own head; a tiny bird drives him) | Clockwork Empress, a porcelain lady on a walking roundabout; her face opens and shows the machine inside |
| Ink Scroll | A world painted in black ink on paper, with one red. Bamboo, plum garden, empty lake, library, a page that was never finished; a painted screen as wide as a valley | Blot (half hare, half cat, half fish: nobody had decided yet), Paper Tiger, Stamp Lion (hops and stamps red seals), Scroll Serpent, Mountain Elder (the mountain from the background of every painting) | Ink Qilin, whose hind half is only a sketch; a giant brush keeps trying to finish it |
| Giant's Garden | A summer morning seen by an ant. Grass as high as trees, mushrooms, a puddle, a flower bed, a vegetable patch; the gardener's shed as high as a mountain | Dew Ladybug (balances on a rolling dewdrop), Toadstool Caterpillar, Thorn Bee, Peony Snapper (a flower with teeth, walking in its pot), Orchid Mantis (always bows first) | Scarecrow King, hops on one pole; put there to frighten the insects, who made him their king |
| Storm Isles | Grey sea fog in which only the lanterns have a colour: lime, yellow, a little red. Wreck beach, harbour, a strait with waterspouts, a graveyard of anchors, the eye of the storm; at the end a fortress of everything the storm ever caught, with a lighthouse on top | Bottle Imp (keeps a storm in his glass belly), Captain Gull (stole the captain's hat), Thunder Ray (a rain cloud shaped like a manta), Hollow Diver (nobody is inside the suit; something is), Lighthouse Crab (its beams sweep through the fog) | Drowned Junk, a sunken ship that rows itself over land; the crew doesn't know it sank |
| Sugar Dynasty | A kingdom of sweets, many of them East Asian, under a pink sky; made for the youngest players. Mochi meadow, bakery lane, a lake of strawberry milk, ice cream hills, a banquet table; walls of cake, and a palace baked in one night for one guest | Dango Trio (one stick, three heads, three opinions), Burnt Taiyaki (burnt on one side, and only ever shows you the other), Boba Tortoise (his shell is a bubble tea; he never hurries, it would spill), Cane Flamingo (flamingos turn the colour of what they eat; she ate candy canes), Cookie Shogun (every battle cost him a bite) | Birthday Behemoth, the cake nobody came to eat. Now it goes to the guests |
| Amber Age | A prehistoric jungle under a golden sky. Fern meadow, hot springs, a lake of resin, a nesting ground, a dig whose diggers left in a hurry; at the end the tree that wept all the amber, with a horned skull for a door | Eggshell Raptor (hatched an hour ago, still wearing the shell), Moss Ankylo (his club is a lump of amber; whatever he hits, stays), Amber Ptero (a leaf, a beetle and a feather are stuck in her wings), Bloom Triceratops (his frill looks like a flower, and the bees believe it), Cloudneck (up where his head is it always rains, so he wears a hat) | Fossil Tyrant, a skeleton that put itself together in the dark; one rib is a stick, and an amber heart still beats |
| Midnight Arcade | A neon city of game machines that wakes up after closing time. Ticket street, claw machine alley, a ball pit for a lake, a pinball park, a dance floor; at the end a skyscraper that is one arcade machine, and everything is plugged into it | Lucky Token (tosses himself; heads he is happy, tails he isn't), 8-Bit Hound (not enough memory for the rest of his tail), Prize Crane (the only claw machine that plays itself; it never wins either), Bass Gorilla (loudspeakers in his chest), Vending Golem (takes your coin, gives you somebody else's drink) | Final Boss, the last enemy of a game nobody ever finished, with his own health bar over his head |
| Pillow Kingdom | One enormous unmade bed in the blue hour before dawn. Duvet meadow, sock drawer, moon pond, toy corner, a blanket fort; the great bed at the end has never once been made. The gate is a zip | Bunny Slippers (a pair; the left one is the brave one), Odd Sock (looking for the other one since Tuesday), Sheet Ghost (a ghost pretending to be a child pretending to be a ghost), Quilt Hippo (when he yawns, everyone yawns), Teddy Knight (nine years on guard, lost an eye and not a single night) | The Thing Under the Bed, who is afraid of children; the night light is his |
| Safari Symphony | A savanna at blazing noon where everything that grows is an instrument. Acacias with cymbals for crowns, a canyon of trumpets, a watering hole with a glass harp, a string grove, an open-air stage; the cliffs are sheet music, the gate is a keyboard, and at the end stands an opera house inside a baobab | Maraca Meerkat (sounds the alarm; nobody has found out what about), Squeezebox Croc (an accordion with teeth, can only breathe in tune), Harp Gazelle (runs when there is no wind, to hear itself), Timpani Rhino (the birds on his back do the drumming), Cello Giraffe (too tall for every room it was ever carried into) | The Grand Maestro, a lion with an organ on his shoulders and piano keys for teeth; his tail conducts |
| Pumpkin Hollow | A Halloween village at the last orange minute of the day. Pumpkin patch, crooked lane, witch's bog, graveyard, midnight fair, between streets of lit windows; the gate is a jack-o'-lantern in a witch's hat, and at the end a castle stands in front of a huge moon | Trick Bucket (says "treat", means the other one), Broom Bandit (a cat that stole the broom and the hat), Two-Ply Mummy (an ancient curse on a budget: toilet paper), Runaway Coach (should have been a pumpkin again by midnight), Willow Witch (she is not lost, she is waiting for you to be) | The Crooked Manor, a haunted house on striped stockings: nobody came to its door for a hundred years, so it comes to yours |
| Kintsugi Valley | A quiet morning in a world of blue-and-white porcelain under a jade sky. It fell and broke once, long ago, and somebody mended all of it with gold (kintsugi, the Japanese art of repairing with golden seams). Teacup meadow, kiln yard, a pond with a blue willow, a field of shards, a long table; at the end a cabinet as high as a palace holds everything that was never broken, and nobody ever comes to see it | Rainy-Day Pig (a piggy bank saving itself for something it has forgotten), Nesting Panda (open it and there is always one more), China Shop Bull (it was an accident; he has walked on tiptoe ever since), Blossom Jar (somebody planted a tree in him, so he is careful), Teetering Tower (eight teacups with a balancing pole; one more and it falls) | The Thousand-Year Teapot, with three dragons for spouts; it has been pouring for a thousand years because nobody dared to say "enough" |
| Gleamdeep | The first world without a sky: a mine that dug too far and found something that glittered back. A cavern in violet dark, lit by crystals and lanterns. Mine mouth, crystal garden, a lake of light with ten thousand glow-worms, a gallery of ringing bell mushrooms, a treasury; the gate is a wall of crystals grown shut, and at the end the heart of the mountain beats in a giant geode | Geodehog (rolls up when frightened, and is suddenly worth a fortune), Minecart Mole (blind; the canary steers), Stained-Glass Bat (there is no window down here, so it became one), Drillhorn Beetle (has never gone round anything), Opal Axolotl (has never seen the sun, and asks everybody what it is like) | The Motherlode, a giant pangolin whose every scale is a vein of gems, walking with its hands together; it is trying to give a mine cart back |
| Foldaway Isles | A bright, windy afternoon in a world folded from printed paper, every crease with a pale cut edge. The hills are cut out and stand one behind the other, the clouds hang on strings. Fortune meadow, party street, a paper sea, a cardboard quarter, a crane grove; the gate is a sealed letter with airmail edges, and at the end sits the thousandth crane, made of a scrap of everything | Chatterfrog (its mouth is a fortune-teller; it has already picked you), Chainipede (a paper chain that grew one link for every party it was invited to), Homework Hawk (a paper plane made of failed homework; it took the red pen along), Boxadillo (a parcel posted in 1987, still looking for the door; it shuts its flaps when frightened), Flockephant (a thousand cranes who agreed on an elephant, except for one that had voted for a giraffe) | Once Upon a Dragon, who grows out of an open pop-up book with reading glasses on his nose and pulls the book along by the elbows; it has only ever been opened at the page where the knight wins |
| The Last Stop | A railway in a desert where the stars come down to land: petrol-blue night, brass and warm lit windows. On both sides of the road a viaduct carries one train that is as long as the whole region. Request stop, platform, a dark lake the line runs straight through, sidings where the sleeping cars sleep, a concourse whose departure board has never let anything leave; the gate is a pair of carriage doors under a winged wheel, and at the end stands the terminus with all its lights on | Emotional Baggage (a suitcase packed for a journey in 1962; it has never got over it), Punchpecker ("Tickets, please"; it makes a hole whether you have one or not), Porter Camel (its humps are other people's luggage), Level Croc (its upper jaw is the barrier of a level crossing; first the lights, then the bell), Rush Hour (the station clock, late, running on its hands) | The Iron Horse, a real horse built from a locomotive, with wheels at its shoulders, steam for a mane and a carriage for a saddle; it ate the last mile of the line so that nobody could leave, and still chews on it |
| Drizzletop | The top of a rainforest at noon, in warm green mist. It has stopped raining, but the leaves have not noticed. Trunks stand shoulder to shoulder along the road, some trees on the skyline are in full pink bloom, thin rivers fall from stone towers. Fern landing, orchid gallery, rain basin, a village of rope bridges and hammocks, a grove for naps; the gate is two giant leaves with a "do not disturb" sign that shows two closed eyes, and at the end stands the old kapok tree everybody lives in, with a rainbow behind it | Sleepless Tarsier (it is noon and it should have been asleep for six hours; the mask on its forehead is), Toucan't (mostly beak; now and then the beak wins and he hangs on the end of it, kicking), Seedcopter (a tamarin who found out what those winged seeds are for), Touch-Up Chameleon (cannot change colour, but owns a brush; it is half finished), Rosette Panther (a panther's spots are called rosettes, and hers are in bloom) | The Hundred-Year Nap, a giant sloth who lay down for a moment; a forest grew on him, with a hut, a rope bridge and two waterfalls. He walks in his sleep. Once in a while one eye opens, thinks about it, and closes again |
| The Velvet Circus | A circus that simply stands there one morning and is gone the next. A sky of wine-red velvet, midnight blue, cream and gold, strings of lamps that hang from nothing. Along both sides of the road runs one curtain as long as the region; nobody has looked behind it, but under the hem you can see feet. Dew meadow, caravans, midway, backstage, ring; every stall is lit and nobody is there. The gate is the front of a tent with a velvet curtain for doors, and at the end is a stage with a moon on two ropes (look closely and you see the nails) | Popcorn Poodle (first prize at the dog show, then somebody turned up the heat; its curls are popcorn), Loose Cannon (slipped its chain, wants to play, throws its own ball and catches it), Trapeze Lemur (its trapeze is tied to two stars; it has let nobody know), Carousel Hare (the carousel stopped a hundred years ago, the hare is still going up and down on its pole; only its head ever turns to look at you), Firehoop Lion (a blue lion that no longer jumps through the burning hoop but wears it as a mane) | The Wandering Big Top, the circus tent itself. It swims through the night like a jellyfish: the striped canvas opens and closes, ropes with the pegs still in the earth and long silks trail behind it, a lamp and an empty trapeze hang inside. It has two amber eyes with long lashes and blinks very slowly |
| Simmerwater | A floating market at sunrise, on a wide river that happens to be soup. The sky is coral along the horizon and cream overhead. On both sides of the road stands one row of painted shops on stilts, with striped awnings, lit windows and heaps of vegetables; behind them rise mountains of rice wrapped in seaweed, steamer baskets stacked into towers, and noodles somebody is lifting out of the river with chopsticks as long as a ship. Dumpling dock, sushi pier, the broth, Steam Street, Grill Row. The gate is a giant bamboo steamer that opens in the middle. At the end stands breakfast: a bowl as large as a hill, and what looks like the sun coming up in it is the egg | Potsnapper (a dumpling that opens and snaps shut like a clam; its tongue is a prawn), Chopstick Insect (a stick insect on six chopsticks from three different restaurants, with somebody's sushi order on its back, which it keeps perfectly level), Sunny Side Up (a fried egg that swims through the air like a jellyfish, trailing bacon and noodles; the graceful one), Dim Sumo (a steamed bun and grand champion; lifts a leg, waits until everybody is looking, puts it down again), Yakitori (a yak whose horns are grilled skewers; carries the grill on its back and brushes itself with glaze, with its tail) | Noodle-Doodle-Doo, the rooster that is painted on every noodle bowl. It got up, and the bowl came along: it is his body, full of soup, eggs and seaweed, his tail is the noodles, and two giant chopsticks keep lifting them. He draws himself up and crows the sun out of bed |

Players start with the Jade Saber (x1). A region also needs the boss before it to be beaten. In simulations each region takes about 6 to 7 minutes, so **the whole road is only about half an hour for a player who never pauses and always chooses well.** Real players will be slower; nobody has measured it. The reason is a design choice, not a limit: Artemis asked for a Forest of about 7 minutes, and every later region was then tuned to the same length. Longer regions are easy to make with different numbers, but they need more to do, or they just mean more repeats of the same fight.

**Decided, not built yet:** the Forest stays at about 7 minutes and every later region gets clearly longer, for example 7, 15, 30, 60 and 120 minutes, about 4 hours in total.

**Launch plan:** the first five regions. The locked ones are ready-made updates for afterwards.

### Things that happen on the road
- **Rare spawn:** every 2 to 3 minutes a golden or giant creature appears for 60 seconds under a beam of light. Everyone gets their own fight with it.
- **World boss:** every 8 minutes a giant everyone fights together appears behind the village for 90 seconds. They take turns: Nine-Tailed Fox, Thunder God, Phoenix. Every hit counts the same whatever your power, so new players really help. Three hits earn its soul, which is worth more the further you are.

### Also in the game
Shop, stats menu, soul book (which creatures and rarities you have found, no rewards), a board of the richest farms, shrines to travel between regions, a wordless guide for the first minutes, gold while offline (half speed, up to 8 hours).

## Built, but switched off
- **Weapon attachments:** eight of them, two per weapon, bought with gold. More damage plus fun passives: Phoenix Feather gives a second chance when a hit was just too weak, Lucky Cat pays farm gold every eighth win, Thunder Drum doubles every fifth perfect hit.
- **Daily tasks:** three small ones a day. No streak, no punishment for missing a day.
- **Real saving:** written, not turned on. Today nothing survives the server closing.
- **Own music and sound effects:** made, not uploaded.

## Ideas Artemis wants to talk about (not designed, not built)
1. **Monster types, "sort of like Pokemon".** "Each monster is gonna have its own type. And in the shop, players can buy different passives to increase the rate of their farm for certain types. But I feel like there's more we can do with it."
   Open: which types, who has which, what types do beyond farm income.
2. **Nine rarities for bosses.** "There should be a shit ton of rarities. That way we can make legendaries and mythics more common, so there's more animation to it", with crazy animations at the top.
   Names chosen: Rare, Epic, Legendary, Mythical, Celestial, Divine, Transcendent, Primordial, Eternal.
   Open: the odds, what each tier is worth without breaking the economy, and whether it covers region bosses, world bosses or both.
3. **Trading: yes, how is open.** Artemis wants players to be able to trade and will decide the rules with an idea partner.
   Open: what can be traded (farm creatures, unopened souls, gold), how kids are protected from scams, what stops a beginner from being handed something that skips the whole road, and how copied items are prevented. Current rule: world-boss souls can't be traded.
4. **More to do.** Artemis will work out with an idea partner what exactly is missing. What does a player do after the last boss? Why come back tomorrow? What do players do with each other?
5. **How other Roblox games keep players.** Artemis doesn't play much Roblox and wants to learn what successful games do. Look at current games, name them, and explain the reason behind each trick in plain words.

## Weak spots we know about
- Once the last boss falls there is no goal left. The soul book gives no rewards.
- Players see each other's farms but can't trade yet, team up or compete, apart from world bosses and the board.
- Gold piles up: about 694 thousand unspent after Lava and 20 million after Heaven, unless attachments are switched on.
- Every fight is the same action, a timed hold and release. Only the scene and the numbers change.
- A creature can take up to about 12 fights in a row before the next one is beatable.

## Decisions that stand
- One hit decides a fight. Losing costs nothing.
- Weapons change damage, **never soul odds**. Never sell odds. No fake countdowns or pressure.
- The player never grows; the creatures do.
- Little text on screen: pictures and numbers. Everything must work on a small phone.
- Original designs. Myths are a source; characters from existing games, films or anime are not. No blood, aiming for Roblox's Mild rating.
- World bosses must not let a new player skip ahead.
- The ABSORB or FARM choice and its page are finished, and Artemis likes them.
- Anything that costs Robux gets decided by Artemis. Nothing is for sale yet. Ideas so far: double gold, gold packs, an extra farm place, skins, auras, kill effects.

## How to help
- Talk ideas through with Artemis: ask what they like about an idea, offer two or three clearly different directions, and say which you would pick and why.
- Say how an idea gives players **more to do**, and what it does to the loop, the economy and new players.
- Prefer ideas that reuse what exists: 30 creatures, 12 weapons, farms, souls, world bosses, and the 126 creatures waiting in the locked regions.
- New creatures, weapons and scenes are made by the coding agent in Blender and code, so new content is possible, but each piece takes work and phones limit how much can be on screen.
- When an idea is ready, write it as a short brief Artemis can paste to the coding agent: what the player sees and does, the rules, first numbers, what it should feel like, and what is still undecided.
- Don't treat this page as finished design. Artemis decides.
