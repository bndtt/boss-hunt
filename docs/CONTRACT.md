# Boss Hunt: build contract

Design: wiki `boss-hunt`. This file fixes the names and shapes every module shares. Do not change it without the orchestrator.

## File ownership
| Owner | Files |
|---|---|
| Rules + server helper | `src/shared/Config.luau`, `src/shared/Rules.luau`, `src/server/**`, `tests/**`, `tools/sim_economy.luau` |
| Client helper | `src/client/Main.client.luau`, `src/client/Game/**`, `src/client/ui/**` |
| Dev menu helper | `src/shared/DevSpecs.luau`, `src/server/Dev.server.luau`, `src/client/Game/LiveConfig.luau`, `src/client/ui/DevMenu.luau`, `tests/dev.luau` |
| 3D, animation and UI look | `src/client/fx/**`, `src/client/ui/{Kit,Theme,Icons,Art}.luau`, `src/client/ui/art/**` (generated), `src/shared/Tune.luau` (adjustable constants), `src/shared/Layout.luau`, `src/shared/World.luau`, `assets/**`, `default.project.json`, `tools/*.py` |

## Where files land in the game (Rojo)
- `src/shared` -> `ReplicatedStorage.BossHunt.Shared`
- `src/server` -> `ServerScriptService.BossHunt`
- `src/client` -> `StarterPlayer.StarterPlayerScripts.BossHunt`

`--!strict` where practical, tabs, no `wait/spawn/delay` (use `task`), no deprecated APIs. `Config` and `Rules` must be pure Luau (no Roblox globals) and must not `require` anything by Instance path except each other through an injected argument, so they run in the standalone `luau` binary at `tools/bin/luau`.

## Ids
Regions, in order: `Forest`, `Desert`, `Lava`, `Underwater`, `Heaven`; `OPEN` in `Config.luau` says how many of them exist. `Config.regions = { { id, species = { five ids, weakest first }, boss = id } }` lists only regions that are open.
Desert: `Scarab`, `Scorpion`, `Cobra`, `JackalGuard`, `StoneSphinx`, boss `SandColossus`.
Forest: `JellySpirit`, `WildBoar`, `MoonWolf`, `BambooBear`, `JadeGolem`, boss `ForestKing`.
Lava: `FireLizard`, `MagmaTurtle`, `LavaHound`, `ObsidianKnight`, `BullDemon`, boss `VolcanoDragon`.
Underwater: `PearlCrab`, `LanternFish`, `SeaHorse`, `SharkGuard`, `TideKraken`, boss `SeaDragonKing`.
Heaven: `CloudRam`, `JadeRabbit`, `StormCrane`, `LionDog`, `HeavenGuard`, boss `StarEmperor`.
Built, closed, in this order after Heaven:
Underworld: `CandleImp`, `GraveToad`, `Ferryman`, `SkullSpider`, `SoulWarden`, boss `SoulJudge`.
Celestial: `PlanetSnail`, `MoonMoth`, `StarStag`, `EclipseKeeper`, `NovaSamurai`, boss `StarWhale`.
Frozen: `SnowMonkey`, `TuskSeal`, `FrostOwl`, `LanternYeti`, `SnowMaiden`, boss `GlacierMammoth`.
Festival: `UmbrellaImp`, `DrumTanuki`, `KoiKite`, `MaskDancer`, `FireworkOni`, boss `FortuneCat`.
Clockwork: `TeaPage`, `WoodenOx`, `CogPeacock`, `StringRonin`, `HourGolem`, boss `ClockworkEmpress`.
Ink: `Blot`, `PaperTiger`, `StampLion`, `ScrollSerpent`, `MountainElder`, boss `InkQilin`.
Garden: `DewLadybug`, `ToadCaterpillar`, `ThornBee`, `PeonySnapper`, `OrchidMantis`, boss `ScarecrowKing`.
Storm: `BottleImp`, `CaptainGull`, `ThunderRay`, `HollowDiver`, `LighthouseCrab`, boss `DrownedJunk`.
Sugar: `DangoTrio`, `BurntTaiyaki`, `BobaTortoise`, `CaneFlamingo`, `CookieShogun`, boss `BirthdayBehemoth`.
Amber: `EggRaptor`, `MossAnkylo`, `AmberPtero`, `BloomTops`, `Cloudneck`, boss `FossilTyrant`.
Arcade: `LuckyToken`, `BitHound`, `PrizeCrane`, `BassGorilla`, `VendingGolem`, boss `FinalBoss`.
Pillow: `BunnySlippers`, `OddSock`, `SheetGhost`, `QuiltHippo`, `TeddyKnight`, boss `UnderBed`.
Savanna: `MaracaMeerkat`, `SqueezeCroc`, `HarpGazelle`, `TimpaniRhino`, `CelloGiraffe`, boss `GrandMaestro`.
Hollow: `TrickBucket`, `BroomBandit`, `TwoPlyMummy`, `RunawayCoach`, `WillowWitch`, boss `CrookedManor`.
Porcelain: `RainyPig`, `NestingPanda`, `ChinaBull`, `BlossomJar`, `TeeterTower`, boss `DragonTeapot`.
Gleam: `Geodehog`, `MinecartMole`, `GlassBat`, `DrillBeetle`, `OpalAxolotl`, boss `Motherlode`.
Origami: `Chatterfrog`, `Chainipede`, `HomeworkHawk`, `Boxadillo`, `Flockephant`, boss `OnceDragon`.
Rail: `Baggage`, `Punchpecker`, `PorterCamel`, `LevelCroc`, `RushHour`, boss `IronHorse`.
Canopy: `Tarsier`, `Toucant`, `Seedcopter`, `TouchUp`, `Rosette`, boss `LongNap`.
Circus: `PopcornPoodle`, `LooseCannon`, `TrapezeLemur`, `CarouselHare`, `FirehoopLion`, boss `BigTop`.
Broth (Simmerwater): `Potsnapper`, `ChopstickInsect`, `SunnySideUp`, `DimSumo`, `Yakitori`, boss `NoodleDoo`.
Mirror (The Mirror Flats): `Skipstone`, `EarlyRiser`, `SwanAnother`, `NobodysReflection`, `MolaMola`, boss `FataMorgana`.
Baize (The Long Game): `UsualSuspects`, `DominoEffect`, `CardShark`, `Knightmare`, `Kangaroll`, boss `Nobody`.
Weather (The Weather Works): `WateringGander`, `LightningBug`, `Windbag`, `RainbowsEnd`, `ColdDraft`, boss `Thunderhead`.
Post (The Night Post): `SnailMail`, `PostScript` (shown as "P.S."), `SealApproval`, `OverdueBill`, `GuessWho`, boss `ReturnSender`.
Moor (Thistledown Moor): `WildHaggis`, `WoollyJumper`, `ItsyPiper`, `Moohair`, `PlaidEagle`, boss `LochMess`.
Suds (Sudsea): `HareDryer`, `TapDancer`, `CombJelly`, `TerryDactyl`, `MolarBear`, boss `RubberDuchess`.
Chart (Off the Map): `Topogopher`, `Globetrotter`, `Frillseeker`, `Narwhere`, `Cartogiraffe`, boss `Anonymoose`.
Salt (Saltlick Observatory): `Gerbital`, `Earwitness`, `Weldebeest`, `Lladder`, `Nightjar`, boss `Telescopine`.
Dig (The Big Dig): `JackHamster`, `Inchworm`, `MixedFeelings`, `Bulldozer`, `CraneFly`, boss `HydraulicHydra`.
Museum (After Hours): `PointTaken`, `Shortcuttle`, `Pollygon`, `PrimateCollection`, `PopEasel`, boss `StillAlive`.
Hedge (The Hedge Fund): `GrassHopper`, `BoxJellyfish`, `PrivetDetective`, `LawnMoa`, `Yewnicorn`, boss `DeadEnd`.
Eaves (Eavesdrop): `ScreechCowl`, `CleanSweep`, `Catwalk`, `FlyingButtress`, `WaterStrider`, boss `Rookery`.
Marble (The Marble Run): `TeeterOtter`, `NewtsCradle`, `HardToSwallow`, `Buckshot`, `Nautiloop`, boss `Rampage`.
Ragnarok: `Grimhound`, `DreadRaven`, `Spearback`, `Eightstorm`, `Rootwyrm`, boss `Fenrir`.
Iron Eden: `Briarclaw`, `Veilwing`, `IvoryFang`, `Siegetail`, `Grovestrider`, boss `Heartwood`.
Crimson Pass: `GaleReaper`, `Hellwheel`, `StormTengu`, `ThunderNue`, `SilkWidow`, boss `BoneShogun`.
Leviathan Trench: `Gloomfang`, `Emberfist`, `Nightmantle`, `Dreadhelm`, `Siren` (shown as Abyss Siren), boss `Leviathan`.
Kaiju Bay: `Reefjaw`, `Faultmaw`, `Venomlash`, `Stormweaver`, `Cindercrag`, boss `Harbinger`.
Labyrinth: `Argus`, `Gorgon`, `Chimera`, `Hundredhand`, `Minotaur`, boss `LastTitan`.
Nightspire: `Stonewrath`, `Umbra`, `Dirge`, `Oathbane`, `Vespera`, boss `Evernight`.
Xenith: `Vyrax`, `Dawnbearer`, `Gyrath`, `Mercurial`, `Paragon`, boss `Axiom`.
Obsidian Temple: `Smokehowl`, `HollowKing`, `Razorveil`, `Drowngrasp`, `Emberglass`, boss `Worldbearer`.
Wyrmspine (id `Wyrm`): `Vitriol`, `Deepthorn`, `Moonveil`, `Fourwind`, `Anvilhorn`, boss `Aurumbra`.
Four Perils (id `Perils`): `Bifang`, `Bashe`, `Taowu`, `Hundun`, `Qiongqi`, boss `Taotie`.
Weapons, in order: `JadeSaber`, `SunSpear`, `ThunderHammer`, `JinguBang`, `ScarabSickle`, `StormRing`, `Dragonmaw`, `DragonScythe`, `TideTrident`, `AbyssAnchor`, `CloudFan`, `StarBow`. Scenes of the last four are in `fx/strikes/`.
Rarity is a number 1-7: Normal, Uncommon, Rare, Epic, Legendary, Mythical, Celestial.
Size is a number 1-4: Normal, Big, Giant, Colossal.

## Data
```luau
type Catch = {
	id: string, species: string, rarity: number, size: number,
	absorb: number,      -- power if absorbed now
	gold: number,        -- gold per second on the farm
	retire: number,      -- power when removed from the farm: exactly half of absorb
}
type StrikeResult = {
	win: boolean, species: string, weapon: string,
	quality: "tap" | "good" | "perfect",
	damage: number, hp: number, shortfall: number,  -- shortfall 0 on a win
	overkill: number,    -- damage / hp
	bonusGold: number,   -- 0 on a loss
	firstKing: boolean,  -- this strike just won the Jingu Bang
	catch: Catch?,       -- nil on a loss
}
type State = {
	power: number, gold: number, goldPerSec: number,
	weapon: string, owned: { [string]: boolean },
	slots: number, residents: { Catch }, pending: Catch?,
	seen: { [string]: boolean },   -- "species:rarity:size"
	kingBeaten: boolean, catches: number,
	seals: { [string]: boolean },  -- species beaten at least once; all five of a region open its boss gate for this player
	away: { seconds: number, gold: number }?,  -- see Saves groundwork
	opened: { [string]: boolean }, -- regions that have let this player in; they stay open
}
-- What the once-a-second State holds. Store.set lays it over the State it has; in a full State a missing field is nil.
type Tick = { partial: true, gold: number, goldPerSec: number }
type Rare = {   -- one golden or giant creature on the road, the same for everyone; each player may beat it once
	id: string, species: string, region: string, step: number,
	x: number, z: number,          -- offset from the centre of Layout.herd(region, step)
	rarity: number, size: number,  -- what the catch will be: at least Rare, or at least Giant
	endsIn: number,                -- seconds left when sent
}
```

## Network: `ReplicatedStorage.BossHunt.Net` (created by the server before anything else)
| Name | Kind | Call | Returns |
|---|---|---|---|
| `Hold` | RemoteEvent | client -> server `(species)` when a press starts | |
| `Strike` | RemoteFunction | `(species, heldSeconds, rareId?)` | `(true, StrikeResult)` or `(false, reason)` |
| `Choose` | RemoteFunction | `(catchId, "absorb" or "farm", replaceResidentId?)` | `(ok, reason?)` |
| `Retire` | RemoteFunction | `(residentId)` | `(ok, reason?)` |
| `Buy` | RemoteFunction | `("weapon", weaponId)`, `("slot")` or `("attachment", id)` | `(ok, reason?)` |
| `Equip` | RemoteFunction | `(weaponId)` | `(ok, reason?)` |
| `Fit` | RemoteFunction | `(weaponId, socket, attachmentId?)`, no id empties the socket | `(ok, reason?)` |
| `Daily` | RemoteFunction | `(taskId)` collects a finished task | `(ok, reason?)` |
| `GetState` | RemoteFunction | `()` | `State`, or nil while the save is still being read or after too many requests (ask again) |
| `World` | RemoteEvent | server -> client, see World bosses | |
| `WorldStrike` | RemoteFunction | `(key, heldSeconds)`, see World bosses | `(true, result)` or `(false, reason)` |
| `Rare` | RemoteEvent | server -> client `(Rare)` when one appears (and to a player who joins during one), `(nil)` when it leaves | |
| `Dev` | RemoteFunction | see Dev menu | `(ok, reason?)` |
| `State` | RemoteEvent | server -> client `(State)` after loading and after every change, `(Tick)` once a second while gold is earned | |

Until a player's save has been read, every request answers `busy`, and so it does to a client that sends more than `Config.limits` (every handler gets its record through `getRecord` or `act`, which count). Reasons are short codes: `sealed` (boss gate not open for this player), `power` (the region wants more power), `gone` (rare spawn over or already beaten, daily task already collected), `busy`, `pending`, `poor`, `owned`, `full`, `one` (this world boss already lives on the farm), `far` (more than `Config.reach` outside the area the creature lives in, dead, or the world boss out of reach), `bad`. A catch and its numbers are decided once, on the server, at the strike; nothing is ever rolled or recalculated later (only a resident world boss is worth more once its owner opens a region). With a pending catch, `Strike` returns `false, "pending"`. The server checks held time against its own clock from `Hold` (tolerance 0.15 s; if they disagree, treat it as a tap).

Every player fights their **own** copy of each creature, drawn on their own client, so nobody can take a kill.

## Effects API (orchestrator writes these; stubs exist from the start)
```luau
-- fx/Creatures
Creatures.build(species, { rarity: number?, size: number?, limit: boolean? }): Creature   -- limit = farm size cap (70 studs tall, 24 radius)
  Creature = { model: Model, height: number, radius: number,
    setCFrame(self, CFrame),       -- feet on the ground at this CFrame, facing -Z
    play(self, "idle" | "walk" | "shrug" | "hidden" | "march"),   -- march = steps on the spot, for the dev showcase
                                   -- it steps by itself whenever setCFrame carries it over the ground, whatever the mode
    destroy(self) }                -- it animates itself; no step call needed
-- fx/Weapons
Weapons.equip(character: Model, weapon: string)     -- shows it in the hand, replaces the old one
Weapons.icon(weapon: string, parent: GuiObject)     -- fills parent with a live picture
-- fx/Strikes.  Yields until the attack is over and control returns.
Strikes.play({ character: Model, creature: Creature, result: StrikeResult, onImpact: (() -> ())? })
Strikes.charge(character: Model, weapon: string): { set(self, 0..1 number), stop(self) }   -- wind-up while holding
-- fx/SoulOpening.  Yields until the reveal has finished; returns the revealed creature floating in front of the camera.
SoulOpening.play({ character: Model, from: Vector3, catch: Catch }): Reveal
  SoulOpening.skip()               -- one player tap: climbs one rarity, or breaks the soul open once it is at its real result
  Reveal = { absorb(self), toFarm(self, CFrame) }   -- both yield until finished
-- fx/Picture
Picture.creature(parent: GuiObject, species, rarity, size)   -- a live picture for buttons and cards
-- fx/Gates: the boss gates, drawn and blocked on this client only
Gates.update(state)                                 -- State, or its seals, power and opened: lights the seals, opens a gate whose five are lit and an exit whose next region is open; call on every State
Gates.onOpen(listener: (regionId) -> ())            -- the moment a gate opens in front of the player
-- fx/RareBeam: the light beam over a rare spawn
RareBeam.show(position: Vector3, rarity: number): () -> ()   -- returns the function that removes it
```
Movement, camera and the controls are locked by the effects while they play; the client code must hide the HUD during `Strikes.play` and `SoulOpening.play` and bring it back afterwards.

## World (`src/shared/Layout.luau`, all positions in studs)
Read the file: it is short and is the only source for positions. The ground is **not** at y = 0 everywhere: each step of a region is 6 studs higher than the last, so always take the height from `Layout`.
- `Layout.SPAWN`, `Layout.plot(i)` (8 plots), `Layout.PLOT_SIZE`, `Layout.herd(region, step)` (centre, half extents; step k holds species k), `Layout.boss(region)`, `Layout.gate(region)`, `Layout.arena(region)`.
- The server calls `World.build()` once. It gives each player a plot index as the player attribute `Plot`.

## Herds
Drawn and moved on each player's own client; positions need not match between players. A herd exists only while the player is near it. A kill removes that one creature for that player; another walks in later. They never attack.

## Dev settings (`src/shared/Tune.luau`)
Client look and feel constants (herd size, walk speeds, distances, delays) are added there as `spec(group, id, name, default, min, max, step)` and read with `Tune.get(id)` at the moment of use. Server and economy numbers stay in `Config.luau`.

## Dev menu
For Artemis while playing. Allowed for a player when `RunService:IsStudio()` or they own the game (`game.CreatorType == User` and `UserId == game.CreatorId`); decided by the server, which sets the player attribute `Dev = true`. The menu is only built for them.
- **Look and feel** (`Tune.specs`): the client calls `Tune.set(id, value)`; it changes for that player only.
- **Server numbers** (`Config`): `src/shared/DevSpecs.luau`, pure Luau, `DevSpecs.list(Config) -> { { path, group, name, default, min, max, step } }`, made from Config's own lists so a new creature or weapon appears by itself. Never rarity or size odds. `path` is dotted with ids, not indexes: `species.WildBoar.hp`, `weapons.SunSpear.price`, `rare.minEvery`.
- `Net.Dev`: RemoteFunction `(path, value or nil)` -> `(ok, reason?)`; nil puts the default back. The server checks the player, that the path is in the list and that the value is a real number, clamps it, writes it into its own `Config` table, and sets it as an attribute on the folder `ReplicatedStorage.BossHunt.LiveConfig`. Every client applies those attributes to its own `Config`, at start and on change, and redraws. It changes for everyone on that server.
- Nothing is kept after Play stops. The menu's save button prints one line, `[BossHunt tune] id=value, path=value`, which an agent reads from the Studio log and writes into the files.

## Other players' farms
Everyone sees everyone's giants. The server puts a public summary on each `Player` as the attribute `Farm`: a JSON list `[{ id, species, rarity, size, gold }]`, rewritten only when that player's residents change, never with the once-a-second gold. Attributes reach players who join later by themselves. Only the server writes it; a client treats other players' lists as display only.
- `Game/Farm.luau` draws the local player's residents as before (tag, coin pops, retire tap). `Game/Neighbours.luau` draws the other players' residents on their plots with `limit = true`: no coin pops, no retire, never picked by a tap.
- Positions need not match between players. Distances and counts are dev settings in `Tune` (group "Neighbours"): appear within, leave beyond, most giants drawn at once (nearest and biggest first), and a cheaper far mode in which a giant stands still.
- Each plot's sign shows the owner's total gold per second.

The attribute `Weapon` names what is in a player's hand; `Game/OthersWeapons.luau` draws it for everyone else. `endsIn` and `startsIn` in `Rare` and `World` messages come with `sentAt` (server time), which `Net` uses to take off the time a loading client has waited.

## More than one region
- `Config.regions = { { id, species, boss, reward: weaponId?, power: number? } }`, in road order. `power` is what a player needs to be let in, absent for the first. `reward` is the weapon for the first win over that boss; the Desert has none until Artemis chooses it. A weapon that is not for sale names its boss through this; `finalSpecies` and `rewardWeapon` are gone.
- **A region is open to a player when the boss of the region before it is in their `seals` and they have `Config.regions[i].power`** (the first always is): `Rules.regionOpen(cfg, regionId, who)`, where `who` is a server profile or a client State (anything with `seals`, `power`, `opened`). Once open it stays open, even if the number is raised: the server keeps it in `profile.opened` (`Rules.recordOpened`, called by Session whenever seals or power change), and `State.opened` carries it.
- `Rules.strikeRefusal(cfg, species, who)` answers `sealed` for every creature of a region whose boss before it still stands, `power` when only power is missing, and `sealed` for a boss until its five seals are lit.
- `Rules.powerLock(cfg, who)` is the region that only wants power, or nil. `Rules.goal(cfg, who)` is what the bar at the top measures: damage against the next creature, or power against that region. `Rules.guideSpecies(cfg, who)` then names the beatable creature that gives the most power, bosses included.
- The sign on the exit's veil shows the needed power and a bar; the power numbers are in the dev menu (`regions.Desert.power`).
- `StrikeResult.firstKing` = this strike was the first win over any boss. `StrikeResult.reward` = the weapon id it gave, or nil. `State.kingBeaten` is gone; use `seals`.
- **Rare spawns:** each region has its own, on its own timer, with ids that never repeat across regions. `Net.Rare` server -> client: `(Rare)` when one appears, `(nil, id)` when that one leaves. A client only shows rares of regions open to it; with two out, the notice card follows the nearer one.
- `Layout.REGIONS` is made from `Config.regions`. A region's look is one table in `fx/regions/<Region>.luau` (type in `fx/RegionLook`), its ground colours are in `shared/regions/<Region>.luau`; Scenery, Gates, Mood and World read those. `fx/Regions` loads the models by distance (dev settings, group "Regions"); `Mesh.get(name)` loads a missing one at once, `Mesh.get(name, true)` behind everything somebody waits for. The barrier between a boss arena and the next region is drawn and blocked on the client by `fx/Gates` from the State.
- **Closed regions:** `Config.locked` lists them (same shape), for `src/server/Locked.server.luau` only: it destroys their models when the server starts, so players never download them. Everything else must behave as if they don't exist.
- **Time of day:** a region's `mood` may have `clock` and `brightness` (else the day of `World.light`). Such a region also hides the white mountain at the end of the road.
- `behind` (the building past the arena) stands beside the arena once another region follows, because the road goes on where it stood.
- Travel: the shrine button goes to the furthest open gate, as before.

## Soul book, board and guide
- **Book** (`ui/Book.luau`, a Modal like the shop): a page per region in `Config.regions`, a card per creature (five and the boss) with its picture, black until it has been caught once, seven rarity pips lit from `State.seen` and the biggest size caught as stars. No rewards. A closed region's page shows only black shapes. Opened by standing at `Layout.BOOK` and pressing the interact key, or by tapping the book.
- **Places** (`Game/Places.luau`): the interactive spots of the plaza: the book opens the book, the smith (`Layout.SHOP`) opens the shop. One floating icon over a spot when the player is near; the same tap, E and gamepad X as creatures, a creature in reach always wins.
- **Board** (`Game/Board.luau`): the richest farms on this server, from the `FarmGold` attribute of every player, at most eight rows: head picture, name, gold per second. Drawn on a SurfaceGui that `fx/Scenery` provides: `workspace.Scenery.BoardFace` (a Part, front face), found with WaitForChild.
- **Guide** (`Game/Guide.luau`): wordless help until the player has beaten the second species, and again whenever only power keeps the next region shut. Before the first strike: a bouncing arrow over the nearest creature that can be beaten. Before the first held hit: a pulsing ring on the tag when the goal needs a timed hit. Afterwards, whenever the player has done nothing useful for a while: a trail of small arrows on the ground towards the next goal (`Rules.nextGoal`) or an open gate. Times and distances are dev settings (`Tune`, group "Guide").

## Gain in power
- `ui/Gain.luau` is the show after the player is back in control: soul drops from the player into the power panel, the number counts up, then the bar at the top fills, with a "+N". Only the HUD calls it. `Hud.update` notices that `power` rose, finds the soul with `Rules.gainedFrom(before, after)`, and plays it as soon as the HUD is on screen and no fight runs; so absorbing, replacing and retiring need no call of their own.
- A gain during a gain takes over from what is on screen. When a region's power is reached, the bar fills up on that goal first and turns to the next creature afterwards. `Hud.isGaining()` is true until it is over; the reward card waits for it.
- Times and amounts are dev settings (`Tune`, group "Gain").

## Gamepad
- A opens and presses, B closes or goes back, X or R2 strikes, Y retires, D-pad up opens the stats. Home, shrine, shop and the boss card are reached with Roblox's own selection (View button).
- A menu has its own ScreenGui, tells `Modal.set(name, open)` and calls `Modal.focus(button)`; that keeps the selection inside. A card that comes by itself passes `Tune.get("padCardWait")` as well. `Modal.focus(nil)` gives the stick back.

## Stats menu
`ui/Stats.luau`, a Modal like the shop: `Stats.open()`, `close()`, `isOpen()`, `refresh(state)`. Opened by tapping the power panel, with T, or with up on a gamepad's D-pad. The strip under the boss pictures is kept free for a "train" button. Bosses come from `Config.regions`.

## World bosses
The rules are in the wiki note `boss-hunt-design` ("World bosses, balanced for new players"). `NineTails` (Nine-Tailed Fox), `ThunderGod`, `Phoenix`: they come in the order of `Config.world.bosses`. A boss with a scene of its own has it in `fx/worldbosses/<id>.luau`, a soul with its own trick in `fx/worldbosses/<soul>.luau`.
- **Place:** `Layout.WORLD_BOSS` (CFrame of its feet, at the far end of the village, facing it) and `Layout.WORLD_ARENA` (radius). Shared by everyone, unlike normal creatures: one position, one health bar.
- **Config:** `Config.world = { bosses = { { id, name } }, every, warn, life, grace, hpPerPlayer = 6, points = { tap = 1, good = 1, perfect = 1.5 }, minStrikes = 3, strikeEvery, reach, worth = 2, size = 3 }`. A world boss is **not** in `Config.species` or `Config.regions`; use `Rules.worldBoss(cfg, id)`, or `Rules.creature(cfg, id)` for "anything that can stand on a farm" (a world boss then has only `id` and `name`).
- **Time** (`src/server/WorldBoss.luau`, pure): `every` runs from one arrival to the next, the bell rings `warn` before it. A strike still counts up to `grace` after `life`; whichever the server handles first, the last hit or the leaving, is the only ending. With nobody on the server the clock starts over.
- **Health** = distinct players who have struck it x `hpPerPlayer`: a newcomer's first strike adds theirs. Power and weapon never matter. Until the first strike the bar shows one share. A player who leaves takes along what was left of their share (this can make it fall) and earns nothing unless they are back and strike again before the end; when everyone who fought it has left, it is fresh again.
- **Fallen in time:** everyone with `minStrikes` strikes gets a soul. Rarity is rolled per player with the normal odds; the size is always `size`, for looks only. Not fallen in time: it walks away, no soul.
- **Worth:** gold and absorb = `worth` x those of the strongest normal creature **that player has beaten** (`Rules.strongestBeaten`), times the rarity's multiplier, never the size's. A resident world boss grows whenever its owner beats something new. Only one of each world boss on a farm: a second can be absorbed, or replace the first: `Choose` with "farm" answers `one` unless `replaceResidentId` is that first one, also when the farm has room. `Rules.makeRoom(cfg, residents, slots, species)` lists who may make room, for the server and the menu. A resident's gold, absorb and retire are worked out again (same id and rarity) at the first win over a region's boss. The fifth-catch guarantee ignores these souls, and so does the book.
- A soul earned while another is still waiting to be chosen is kept in `profile.queue` and becomes `pending` next. `State` does not show the queue.
- **Network:** `World` RemoteEvent server -> client: `({ phase = "warn", id, startsIn })`, `({ phase = "here", id, key, endsIn, hp, max, players, yours })` on arrival and after every change, `({ phase = "fallen", id, key, earned })`, `({ phase = "left", id })`. `WorldStrike` RemoteFunction `(key, heldSeconds)` -> `(true, { quality, points, hp, max, yours })` or `(false, reason)`: `gone`, `busy`, `pending`, `far`, `bad`. The hold starts with `Hold` and the boss's id, like any other. `yours` is the number of strikes, not points. `fallen` is sent before the `State` that carries the soul.
- **Client:** `Game/WorldBosses.luau` shows and strikes it, `ui/WorldBar.luau` is the bar and the card. Within `worldBarDistance` the bar takes the place of the next goal and its seals; the card shows from the bell on while the player is out of reach, and a tap on it jumps to the boss. The HUD stays on during these strikes. The soul is opened by `Flow.checkPending`, once, after the fall and after any open fight or menu.
- **Studio:** `Net.Dev("world.now", seconds of bell or nil)` calls it now; Showcase `world [seconds]`, `world go`, `world hit 0.6`, `ui world`.
- **Effects** (`fx/WorldBoss`, orchestrator writes it; the client calls it through `Game/Fx`):
```luau
WorldBoss.warn(id, seconds)                         -- bell and darkening sky; returns straight away
WorldBoss.show(id): Boss                            -- it steps out; returns straight away
  Boss = { position: Vector3, height: number, radius: number,
    setHealth(self, 0..1),
    strike(self, { character, weapon, quality }),   -- yields until the player is back in control (about 1.5 s)
    fall(self), leave(self) }                       -- both yield until it is gone and clean up after themselves
```
Without `show`, or when it errors, `Game/Fx` puts a coloured giant there. Limits: `strike` 6 s, `fall` and `leave` 15 s. An optional `model` (Instance) on the Boss lets `Fx` remove it when `fall` or `leave` fails.

## Weapon attachments (`Config.attachments.on = false`)
- Rules in `src/shared/Attachments.luau`. While off, `Buy("attachment")` and `Fit` answer `bad` and no State speaks of them; what a save already holds is kept. `Rules.damage(..., kit?, speciesId?)` and `Rules.hint(..., kit?)`: every caller passes `state.attachments`.
- `State.attachments = { owned = {[id]: true}, fitted = {[weaponId]: {id or "", id or ""}}, charge = {[id]: wins} }?`. `StrikeResult.fired = {ids}?`, `.second = true?` (a hit that was too weak won after all; `damage` is then `hp`).
- One attachment serves all of a player's weapons, in one socket of each. Bonuses add up, the drum multiplies. Charges move only on wins.

## Daily tasks (`Config.daily.on = false`)
- Rules in `src/shared/Daily.luau`. `State.daily: { { id, species?, have, need, reward, claimed } }?`, nil while off; a Tick carries it only while the gold task is running. Souls count when chosen, not when won, so the HUD never gives a reveal away.

## Saves groundwork (the real store is switched off; only Artemis turns it on)
- `src/server/Save.luau`, pure Luau: `Save.pack(ctx, profile, now) -> data` (plain JSON-safe table with `version`), `Save.unpack(ctx, data, now) -> (profile?, away?, reason?)`, with `now` in Unix seconds and `ctx.session = Session`. No data gives a new profile. Broken values, unknown ids and older versions never error and never destroy what can be kept. Without a profile the data must be left alone: `newer` (written by a later version) or `broken` (not a save).
  - A catch is stored as `{ id, species, rarity, size, retire }`; its worth is remade from `Config` by `Save.remake(ctx, profile, id, species, rarity, size)`, the one function to replace for creatures with rules of their own (world bosses). The stored `retire` is only used when the creature has left the game: a resident then pays it as power, a waiting soul pays double.
  - Residents beyond the slots pay `retire`. Unknown weapons, seals and book pages are carried along in `profile.unknown` and written back.
  - A beaten boss always owns its `reward`, also when that reward was added after the win.
  - Version 2 adds `attachments` and `daily = { day, { { id, have, need, reward, 0 or 1, species? } } }`. A save that holds neither is still written as 1, so `pack` picks the oldest version that can hold everything. Both are kept while switched off.
  - Main packs with the moment the farm was last paid, not the moment of writing: the last save may be tried for half an hour after its owner left.
  - A new shape: raise `Save.VERSION` and add a step to `Save.migrations`. Raise it as well when a release adds creatures while old servers may still run, or an old server would pay out the new residents.
- `src/server/Vault.luau`, pure Luau: loading, autosave (60 s), leaving and server shutdown, with session locking, through an injected store `{ get(key), update(key, transform) }`. Record: `{ lock = { id, at }?, data? }`, key = the user id. Only `update` is used by the vault; a nil from `transform` must write nothing. A lock expires after 150 s without a save (crashed server); loading keeps trying for 170 s, then the player is kicked with a sentence saying why, and their save is never touched. A lock that ran out within the last hour is only taken after 20 s without a change, so a server that sat out an outage can still write. After leaving, the last write is tried for 30 minutes. `onTrouble(session, true/false)` tells when saves have failed for longer than a lock lasts; Main sets the player attribute `SaveTrouble`, shown by `src/client/SaveNotice`.
- `src/server/RealStore.luau`, pure Luau: `RealStore.choose(options)` gives the vault its store. **`RealStore.ENABLED` is `false`: everything stays in that server's memory (`Vault.memory()`) and DataStoreService is not even fetched.** Studio always uses memory. Switched on: store `BossHuntFarms_v1`, key `Player_<userId>`, one attempt per `update` (waits for budget up to 10 s, gives up on a silent call after 12 s and lets it write nothing later, refuses data Roblox would refuse or bend). Turning it on: `docs/saving_switch_on.md`.
- Offline gold: `Config.offline = { rate = 0.5, hours = 8, notice = 60 }`. Always paid on loading; full States carry `away = { seconds, gold }` (the seconds paid for) when the player was gone for at least `notice` seconds, and the client shows the first one it sees as a card (`ui/WelcomeBack`).
- `src/server/Analytics.luau`, pure Luau: the first-session funnel, gold in and out (farm and overkill as one sum a minute), `BossBeaten` and `SoulsInSession`, through AnalyticsService. Roblox completes all steps below the one it receives, so the second species comes before the first weapon. At most 20 events a minute per player, the rest wait. Does nothing in Studio and never errors into the game.
- A rare spawn remembers who has beaten it (`beatenBy[userId]`, server only), so rejoining does not bring it back.
- Tests: `tools/bin/luau tests/save.luau`, `sh tests/store.sh`.
