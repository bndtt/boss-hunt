--!strict
-- How many regions of the road exist, counted from the plaza. The ones after it leave no trace: no creature, weapon or model.
-- 3 = Forest, Desert and Lava only.
local OPEN = 5

local Config = {
	-- absorb and gold are what a Normal catch of that creature is worth. hp is measured by the simulation for a player who
	-- buys each region's shop weapon and wins its boss's
	species = {
		{ id = "JellySpirit", name = "Jelly Spirit", hp = 100, absorb = 12, gold = 1 },
		{ id = "WildBoar", name = "Wild Boar", hp = 240, absorb = 18, gold = 2 },
		{ id = "MoonWolf", name = "Moon Wolf", hp = 650, absorb = 24, gold = 3 },
		{ id = "BambooBear", name = "Bamboo Bear", hp = 1600, absorb = 60, gold = 5 },
		{ id = "JadeGolem", name = "Jade Golem", hp = 3500, absorb = 200, gold = 8 },
		{ id = "ForestKing", name = "Forest King", hp = 11000, absorb = 1000, gold = 10 },
		{ id = "Scarab", name = "Scarab", hp = 21000, absorb = 1100, gold = 14 },
		{ id = "Scorpion", name = "Scorpion", hp = 61000, absorb = 1800, gold = 20 },
		{ id = "Cobra", name = "Cobra", hp = 140000, absorb = 3000, gold = 28 },
		{ id = "JackalGuard", name = "Jackal Guard", hp = 270000, absorb = 5000, gold = 40 },
		{ id = "StoneSphinx", name = "Stone Sphinx", hp = 660000, absorb = 20000, gold = 56 },
		{ id = "SandColossus", name = "Sand Colossus", hp = 2200000, absorb = 60000, gold = 90 },
		{ id = "FireLizard", name = "Fire Lizard", hp = 2900000, absorb = 70000, gold = 120 },
		{ id = "MagmaTurtle", name = "Magma Turtle", hp = 10000000, absorb = 110000, gold = 150 },
		{ id = "LavaHound", name = "Lava Hound", hp = 21000000, absorb = 170000, gold = 200 },
		{ id = "ObsidianKnight", name = "Obsidian Knight", hp = 45000000, absorb = 260000, gold = 250 },
		{ id = "BullDemon", name = "Bull Demon", hp = 74000000, absorb = 800000, gold = 320 },
		{ id = "VolcanoDragon", name = "Volcano Dragon", hp = 190000000, absorb = 2500000, gold = 500 },
		{ id = "PearlCrab", name = "Pearl Crab", hp = 270000000, absorb = 2600000, gold = 650 },
		{ id = "LanternFish", name = "Lantern Fish", hp = 730000000, absorb = 4400000, gold = 850 },
		{ id = "SeaHorse", name = "Sea Horse", hp = 1500000000, absorb = 7000000, gold = 1100 },
		{ id = "SharkGuard", name = "Shark Guard", hp = 2800000000, absorb = 11000000, gold = 1400 },
		{ id = "TideKraken", name = "Tide Kraken", hp = 6600000000, absorb = 45000000, gold = 1800 },
		{ id = "SeaDragonKing", name = "Sea Dragon King", hp = 18000000000, absorb = 120000000, gold = 2800 },
		{ id = "CloudRam", name = "Cloud Ram", hp = 26000000000, absorb = 130000000, gold = 3600 },
		{ id = "JadeRabbit", name = "Jade Rabbit", hp = 69000000000, absorb = 210000000, gold = 4700 },
		{ id = "StormCrane", name = "Storm Crane", hp = 150000000000, absorb = 330000000, gold = 6000 },
		{ id = "LionDog", name = "Lion Dog", hp = 270000000000, absorb = 520000000, gold = 7700 },
		{ id = "HeavenGuard", name = "Heaven Guard", hp = 630000000000, absorb = 2200000000, gold = 10000 },
		{ id = "StarEmperor", name = "Star Emperor", hp = 1700000000000, absorb = 5000000000, gold = 15000 },
		-- Built but closed. First numbers, made with the steps of the regions before and weapons twice as strong each time;
		-- not simulated, and those weapons do not exist yet
		{ id = "CandleImp", name = "Candle Imp", hp = 2.4e12, absorb = 5.4e9, gold = 19500 },
		{ id = "GraveToad", name = "Grave Toad", hp = 6.4e12, absorb = 8.8e9, gold = 25000 },
		{ id = "Ferryman", name = "Ferryman", hp = 1.4e13, absorb = 1.4e10, gold = 32000 },
		{ id = "SkullSpider", name = "Skull Spider", hp = 2.6e13, absorb = 2.2e10, gold = 41000 },
		{ id = "SoulWarden", name = "Soul Warden", hp = 6e13, absorb = 9e10, gold = 53000 },
		{ id = "SoulJudge", name = "Soul Judge", hp = 1.6e14, absorb = 2.2e11, gold = 80000 },
		{ id = "PlanetSnail", name = "Planet Snail", hp = 2.3e14, absorb = 2.4e11, gold = 104000 },
		{ id = "MoonMoth", name = "Moon Moth", hp = 6.2e14, absorb = 3.9e11, gold = 134000 },
		{ id = "StarStag", name = "Star Stag", hp = 1.35e15, absorb = 6.1e11, gold = 172000 },
		{ id = "EclipseKeeper", name = "Eclipse Keeper", hp = 2.5e15, absorb = 9.6e11, gold = 220000 },
		{ id = "NovaSamurai", name = "Nova Samurai", hp = 5.8e15, absorb = 4e12, gold = 285000 },
		{ id = "StarWhale", name = "Star Whale", hp = 1.55e16, absorb = 9.5e12, gold = 430000 },
		{ id = "SnowMonkey", name = "Snow Monkey", hp = 2.2e16, absorb = 1e13, gold = 560000 },
		{ id = "TuskSeal", name = "Tusk Seal", hp = 6e16, absorb = 1.65e13, gold = 720000 },
		{ id = "FrostOwl", name = "Frost Owl", hp = 1.3e17, absorb = 2.6e13, gold = 920000 },
		{ id = "LanternYeti", name = "Lantern Yeti", hp = 2.4e17, absorb = 4.1e13, gold = 1180000 },
		{ id = "SnowMaiden", name = "Snow Maiden", hp = 5.5e17, absorb = 1.75e14, gold = 1530000 },
		{ id = "GlacierMammoth", name = "Glacier Mammoth", hp = 1.5e18, absorb = 4.1e14, gold = 2300000 },
		{ id = "UmbrellaImp", name = "Umbrella Imp", hp = 2.1e18, absorb = 4.3e14, gold = 3000000 },
		{ id = "DrumTanuki", name = "Drum Tanuki", hp = 5.7e18, absorb = 7e14, gold = 3900000 },
		{ id = "KoiKite", name = "Koi Kite", hp = 1.25e19, absorb = 1.1e15, gold = 5000000 },
		{ id = "MaskDancer", name = "Mask Dancer", hp = 2.3e19, absorb = 1.75e15, gold = 6500000 },
		{ id = "FireworkOni", name = "Firework Oni", hp = 5.3e19, absorb = 7.5e15, gold = 8400000 },
		{ id = "FortuneCat", name = "Fortune Cat", hp = 1.45e20, absorb = 1.8e16, gold = 12500000 },
		{ id = "TeaPage", name = "Tea Page", hp = 2e20, absorb = 1.89e16, gold = 16200000 },
		{ id = "WoodenOx", name = "Wooden Ox", hp = 5.5e20, absorb = 3.1e16, gold = 21000000 },
		{ id = "CogPeacock", name = "Cog Peacock", hp = 1.21e21, absorb = 5e16, gold = 27000000 },
		{ id = "StringRonin", name = "String Ronin", hp = 2.2e21, absorb = 8e16, gold = 36000000 },
		{ id = "HourGolem", name = "Hour Golem", hp = 5.1e21, absorb = 3.4e17, gold = 46000000 },
		{ id = "ClockworkEmpress", name = "Clockwork Empress", hp = 1.39e22, absorb = 8e17, gold = 70000000 },
		{ id = "Blot", name = "Blot", hp = 1.95e22, absorb = 8.4e17, gold = 91000000 },
		{ id = "PaperTiger", name = "Paper Tiger", hp = 5.3e22, absorb = 1.39e18, gold = 118000000 },
		{ id = "StampLion", name = "Stamp Lion", hp = 1.16e23, absorb = 2.2e18, gold = 154000000 },
		{ id = "ScrollSerpent", name = "Scroll Serpent", hp = 2.1e23, absorb = 3.5e18, gold = 200000000 },
		{ id = "MountainElder", name = "Mountain Elder", hp = 4.9e23, absorb = 1.49e19, gold = 260000000 },
		{ id = "InkQilin", name = "Ink Qilin", hp = 1.33e24, absorb = 3.6e19, gold = 390000000 },
		{ id = "DewLadybug", name = "Dew Ladybug", hp = 1.86e24, absorb = 3.8e19, gold = 510000000 },
		{ id = "ToadCaterpillar", name = "Toadstool Caterpillar", hp = 5e24, absorb = 6.2e19, gold = 660000000 },
		{ id = "ThornBee", name = "Thorn Bee", hp = 1.11e25, absorb = 10e19, gold = 860000000 },
		{ id = "PeonySnapper", name = "Peony Snapper", hp = 2e25, absorb = 1.6e20, gold = 1.11e9 },
		{ id = "OrchidMantis", name = "Orchid Mantis", hp = 4.7e25, absorb = 6.7e20, gold = 1.45e9 },
		{ id = "ScarecrowKing", name = "Scarecrow King", hp = 1.27e26, absorb = 1.61e21, gold = 2.2e9 },
		{ id = "BottleImp", name = "Bottle Imp", hp = 1.78e26, absorb = 1.69e21, gold = 2.9e9 },
		{ id = "CaptainGull", name = "Captain Gull", hp = 4.8e26, absorb = 2.8e21, gold = 3.7e9 },
		{ id = "ThunderRay", name = "Thunder Ray", hp = 1.06e27, absorb = 4.5e21, gold = 4.8e9 },
		{ id = "HollowDiver", name = "Hollow Diver", hp = 1.95e27, absorb = 7.1e21, gold = 6.3e9 },
		{ id = "LighthouseCrab", name = "Lighthouse Crab", hp = 4.5e27, absorb = 3e22, gold = 8.2e9 },
		{ id = "DrownedJunk", name = "Drowned Junk", hp = 1.21e28, absorb = 7.2e22, gold = 1.23e10 },
		{ id = "DangoTrio", name = "Dango Trio", hp = 1.69e28, absorb = 7.6e22, gold = 1.6e10 },
		{ id = "BurntTaiyaki", name = "Burnt Taiyaki", hp = 4.6e28, absorb = 1.25e23, gold = 2.1e10 },
		{ id = "BobaTortoise", name = "Boba Tortoise", hp = 1.01e29, absorb = 2e23, gold = 2.7e10 },
		{ id = "CaneFlamingo", name = "Cane Flamingo", hp = 1.86e29, absorb = 3.2e23, gold = 3.5e10 },
		{ id = "CookieShogun", name = "Cookie Shogun", hp = 4.3e29, absorb = 1.34e24, gold = 4.6e10 },
		{ id = "BirthdayBehemoth", name = "Birthday Behemoth", hp = 1.16e30, absorb = 3.2e24, gold = 6.9e10 },
		{ id = "EggRaptor", name = "Eggshell Raptor", hp = 1.62e30, absorb = 3.4e24, gold = 9e10 },
		{ id = "MossAnkylo", name = "Moss Ankylo", hp = 4.4e30, absorb = 5.5e24, gold = 1.17e11 },
		{ id = "AmberPtero", name = "Amber Ptero", hp = 9.6e30, absorb = 8.9e24, gold = 1.52e11 },
		{ id = "BloomTops", name = "Bloom Triceratops", hp = 1.78e31, absorb = 1.42e25, gold = 1.97e11 },
		{ id = "Cloudneck", name = "Cloudneck", hp = 4.1e31, absorb = 6e25, gold = 2.6e11 },
		{ id = "FossilTyrant", name = "Fossil Tyrant", hp = 1.11e32, absorb = 1.43e26, gold = 3.8e11 },
		{ id = "LuckyToken", name = "Lucky Token", hp = 1.55e32, absorb = 1.5e26, gold = 4.9e11 },
		{ id = "BitHound", name = "8-Bit Hound", hp = 4.2e32, absorb = 2.5e26, gold = 6.4e11 },
		{ id = "PrizeCrane", name = "Prize Crane", hp = 9.2e32, absorb = 4e26, gold = 8.3e11 },
		{ id = "BassGorilla", name = "Bass Gorilla", hp = 1.71e33, absorb = 6.3e26, gold = 1.09e12 },
		{ id = "VendingGolem", name = "Vending Golem", hp = 3.9e33, absorb = 2.7e27, gold = 1.41e12 },
		{ id = "FinalBoss", name = "Final Boss", hp = 1.06e34, absorb = 6.4e27, gold = 2.1e12 },
		{ id = "BunnySlippers", name = "Bunny Slippers", hp = 1.48e34, absorb = 6.7e27, gold = 2.7e12 },
		{ id = "OddSock", name = "Odd Sock", hp = 4e34, absorb = 1.11e28, gold = 3.5e12 },
		{ id = "SheetGhost", name = "Sheet Ghost", hp = 8.8e34, absorb = 1.77e28, gold = 4.6e12 },
		{ id = "QuiltHippo", name = "Quilt Hippo", hp = 1.63e35, absorb = 2.8e28, gold = 6e12 },
		{ id = "TeddyKnight", name = "Teddy Knight", hp = 3.8e35, absorb = 1.19e29, gold = 7.8e12 },
		{ id = "UnderBed", name = "The Thing Under the Bed", hp = 1.01e36, absorb = 2.9e29, gold = 1.17e13 },
		{ id = "MaracaMeerkat", name = "Maraca Meerkat", hp = 1.41e36, absorb = 3e29, gold = 1.52e13 },
		{ id = "SqueezeCroc", name = "Squeezebox Croc", hp = 3.8e36, absorb = 5e29, gold = 1.98e13 },
		{ id = "HarpGazelle", name = "Harp Gazelle", hp = 8.4e36, absorb = 8e29, gold = 2.6e13 },
		{ id = "TimpaniRhino", name = "Timpani Rhino", hp = 1.55e37, absorb = 1.29e30, gold = 3.3e13 },
		{ id = "CelloGiraffe", name = "Cello Giraffe", hp = 3.6e37, absorb = 5.4e30, gold = 4.3e13 },
		{ id = "GrandMaestro", name = "The Grand Maestro", hp = 9.6e37, absorb = 1.3e31, gold = 6.5e13 },
		{ id = "TrickBucket", name = "Trick Bucket", hp = 1.34e38, absorb = 1.37e31, gold = 8.4e13 },
		{ id = "BroomBandit", name = "Broom Bandit", hp = 3.6e38, absorb = 2.3e31, gold = 1.1e14 },
		{ id = "TwoPlyMummy", name = "Two-Ply Mummy", hp = 8e38, absorb = 3.6e31, gold = 1.43e14 },
		{ id = "RunawayCoach", name = "Runaway Coach", hp = 1.48e39, absorb = 5.8e31, gold = 1.86e14 },
		{ id = "WillowWitch", name = "Willow Witch", hp = 3.4e39, absorb = 2.4e32, gold = 2.4e14 },
		{ id = "CrookedManor", name = "The Crooked Manor", hp = 9.2e39, absorb = 5.8e32, gold = 3.6e14 },
		{ id = "RainyPig", name = "Rainy-Day Pig", hp = 1.29e40, absorb = 6.1e32, gold = 4.7e14 },
		{ id = "NestingPanda", name = "Nesting Panda", hp = 3.5e40, absorb = 1e33, gold = 6.1e14 },
		{ id = "ChinaBull", name = "China Shop Bull", hp = 7.7e40, absorb = 1.61e33, gold = 7.9e14 },
		{ id = "BlossomJar", name = "Blossom Jar", hp = 1.42e41, absorb = 2.6e33, gold = 1.03e15 },
		{ id = "TeeterTower", name = "Teetering Tower", hp = 3.3e41, absorb = 1.08e34, gold = 1.34e15 },
		{ id = "DragonTeapot", name = "The Thousand-Year Teapot", hp = 8.8e41, absorb = 2.6e34, gold = 2e15 },
		{ id = "Geodehog", name = "Geodehog", hp = 1.23e42, absorb = 2.7e34, gold = 2.6e15 },
		{ id = "MinecartMole", name = "Minecart Mole", hp = 3.3e42, absorb = 4.5e34, gold = 3.4e15 },
		{ id = "GlassBat", name = "Stained-Glass Bat", hp = 7.3e42, absorb = 7.2e34, gold = 4.4e15 },
		{ id = "DrillBeetle", name = "Drillhorn Beetle", hp = 1.35e43, absorb = 1.15e35, gold = 5.7e15 },
		{ id = "OpalAxolotl", name = "Opal Axolotl", hp = 3.1e43, absorb = 4.8e35, gold = 7.4e15 },
		{ id = "Motherlode", name = "The Motherlode", hp = 8.4e43, absorb = 1.16e36, gold = 1.11e16 },
		{ id = "Chatterfrog", name = "Chatterfrog", hp = 1.18e44, absorb = 1.22e36, gold = 1.44e16 },
		{ id = "Chainipede", name = "Chainipede", hp = 3.2e44, absorb = 2e36, gold = 1.88e16 },
		{ id = "HomeworkHawk", name = "Homework Hawk", hp = 7e44, absorb = 3.2e36, gold = 2.4e16 },
		{ id = "Boxadillo", name = "Boxadillo", hp = 1.29e45, absorb = 5.1e36, gold = 3.2e16 },
		{ id = "Flockephant", name = "Flockephant", hp = 3e45, absorb = 2.2e37, gold = 4.1e16 },
		{ id = "OnceDragon", name = "Once Upon a Dragon", hp = 8e45, absorb = 5.2e37, gold = 6.2e16 },
		{ id = "Baggage", name = "Emotional Baggage", hp = 1.12e46, absorb = 5.5e37, gold = 8.1e16 },
		{ id = "Punchpecker", name = "Punchpecker", hp = 3e46, absorb = 9e37, gold = 1.05e17 },
		{ id = "PorterCamel", name = "Porter Camel", hp = 6.7e46, absorb = 1.44e38, gold = 1.36e17 },
		{ id = "LevelCroc", name = "Level Croc", hp = 1.23e47, absorb = 2.3e38, gold = 1.77e17 },
		{ id = "RushHour", name = "Rush Hour", hp = 2.8e47, absorb = 9.7e38, gold = 2.3e17 },
		{ id = "IronHorse", name = "The Iron Horse", hp = 7.6e47, absorb = 2.3e39, gold = 3.5e17 },
		{ id = "Tarsier", name = "Sleepless Tarsier", hp = 1.06e48, absorb = 2.4e39, gold = 4.5e17 },
		{ id = "Toucant", name = "Toucan't", hp = 2.9e48, absorb = 4e39, gold = 5.9e17 },
		{ id = "Seedcopter", name = "Seedcopter", hp = 6.3e48, absorb = 6.4e39, gold = 7.7e17 },
		{ id = "TouchUp", name = "Touch-Up Chameleon", hp = 1.17e49, absorb = 1.02e40, gold = 1e18 },
		{ id = "Rosette", name = "Rosette Panther", hp = 2.7e49, absorb = 4.3e40, gold = 1.3e18 },
		{ id = "LongNap", name = "The Hundred-Year Nap", hp = 7.3e49, absorb = 1.03e41, gold = 1.95e18 },
		{ id = "PopcornPoodle", name = "Popcorn Poodle", hp = 1.02e50, absorb = 1.08e41, gold = 2.5e18 },
		{ id = "LooseCannon", name = "Loose Cannon", hp = 2.8e50, absorb = 1.78e41, gold = 3.3e18 },
		{ id = "TrapezeLemur", name = "Trapeze Lemur", hp = 6.1e50, absorb = 2.9e41, gold = 4.3e18 },
		{ id = "CarouselHare", name = "Carousel Hare", hp = 1.12e51, absorb = 4.6e41, gold = 5.6e18 },
		{ id = "FirehoopLion", name = "Firehoop Lion", hp = 2.6e51, absorb = 1.92e42, gold = 7.2e18 },
		{ id = "BigTop", name = "The Wandering Big Top", hp = 7e51, absorb = 4.6e42, gold = 1.09e19 },
		{ id = "Potsnapper", name = "Potsnapper", hp = 9.8e51, absorb = 4.8e42, gold = 1.42e19 },
		{ id = "ChopstickInsect", name = "Chopstick Insect", hp = 2.6e52, absorb = 8e42, gold = 1.84e19 },
		{ id = "SunnySideUp", name = "Sunny Side Up", hp = 5.8e52, absorb = 1.28e43, gold = 2.4e19 },
		{ id = "DimSumo", name = "Dim Sumo", hp = 1.08e53, absorb = 2e43, gold = 3.1e19 },
		{ id = "Yakitori", name = "Yakitori", hp = 2.5e53, absorb = 8.6e43, gold = 4e19 },
		{ id = "NoodleDoo", name = "Noodle-Doodle-Doo", hp = 6.7e53, absorb = 2.1e44, gold = 6.1e19 },
		{ id = "Skipstone", name = "Skipping Stone", hp = 9.4e53, absorb = 2.2e44, gold = 7.9e19 },
		{ id = "EarlyRiser", name = "Early Riser", hp = 2.5e54, absorb = 3.6e44, gold = 1.03e20 },
		{ id = "SwanAnother", name = "Swan Another", hp = 5.6e54, absorb = 5.8e44, gold = 1.34e20 },
		{ id = "NobodysReflection", name = "Nobody's Reflection", hp = 1.03e55, absorb = 9.3e44, gold = 1.74e20 },
		{ id = "MolaMola", name = "Mola Mola", hp = 2.4e55, absorb = 3.9e45, gold = 2.3e20 },
		{ id = "FataMorgana", name = "Fata Morgana", hp = 6.4e55, absorb = 9.4e45, gold = 3.4e20 },
		{ id = "UsualSuspects", name = "Usual Suspects", hp = 9e55, absorb = 9.9e45, gold = 4.4e20 },
		{ id = "DominoEffect", name = "Domino Effect", hp = 2.4e56, absorb = 1.63e46, gold = 5.7e20 },
		{ id = "CardShark", name = "Card Shark", hp = 5.3e56, absorb = 2.6e46, gold = 7.5e20 },
		{ id = "Knightmare", name = "Knightmare", hp = 9.8e56, absorb = 4.2e46, gold = 9.7e20 },
		{ id = "Kangaroll", name = "Kangaroll", hp = 2.3e57, absorb = 1.75e47, gold = 1.26e21 },
		{ id = "Nobody", name = "Nobody", hp = 6.1e57, absorb = 4.2e47, gold = 1.89e21 },
		{ id = "WateringGander", name = "Watering Gander", hp = 8.5e57, absorb = 4.4e47, gold = 2.5e21 },
		{ id = "LightningBug", name = "Lightning Bug", hp = 2.3e58, absorb = 7.3e47, gold = 3.2e21 },
		{ id = "Windbag", name = "Windbag", hp = 5.1e58, absorb = 1.16e48, gold = 4.2e21 },
		{ id = "RainbowsEnd", name = "Rainbow's End", hp = 9.4e58, absorb = 1.86e48, gold = 5.4e21 },
		{ id = "ColdDraft", name = "Cold Draft", hp = 2.2e59, absorb = 7.8e48, gold = 7e21 },
		{ id = "Thunderhead", name = "The Thunderhead", hp = 5.8e59, absorb = 1.88e49, gold = 1.05e22 },
		{ id = "SnailMail", name = "Snail Mail", hp = 8.1e59, absorb = 1.97e49, gold = 1.36e22 },
		{ id = "PostScript", name = "P.S.", hp = 2.2e60, absorb = 3.3e49, gold = 1.77e22 },
		{ id = "SealApproval", name = "Seal of Approval", hp = 4.8e60, absorb = 5.2e49, gold = 2.3e22 },
		{ id = "OverdueBill", name = "Overdue Bill", hp = 8.9e60, absorb = 8.3e49, gold = 3e22 },
		{ id = "GuessWho", name = "Guess Who", hp = 2.1e61, absorb = 3.5e50, gold = 3.9e22 },
		{ id = "ReturnSender", name = "Return to Sender", hp = 5.5e61, absorb = 8.4e50, gold = 5.8e22 },
		{ id = "WildHaggis", name = "Wild Haggis", hp = 7.7e61, absorb = 8.8e50, gold = 7.5e22 },
		{ id = "WoollyJumper", name = "Woolly Jumper", hp = 2.1e62, absorb = 1.46e51, gold = 9.8e22 },
		{ id = "ItsyPiper", name = "Itsy Bitsy Piper", hp = 4.6e62, absorb = 2.3e51, gold = 1.27e23 },
		{ id = "Moohair", name = "Moohair", hp = 8.5e62, absorb = 3.7e51, gold = 1.66e23 },
		{ id = "PlaidEagle", name = "Plaid Eagle", hp = 1.95e63, absorb = 1.56e52, gold = 2.2e23 },
		{ id = "LochMess", name = "The Loch Mess Monster", hp = 5.3e63, absorb = 3.8e52, gold = 3.2e23 },
		{ id = "HareDryer", name = "Hare Dryer", hp = 7.4e63, absorb = 4e52, gold = 4.2e23 },
		{ id = "TapDancer", name = "Tap Dancer", hp = 2e64, absorb = 6.6e52, gold = 5.4e23 },
		{ id = "CombJelly", name = "Comb Jelly", hp = 4.4e64, absorb = 1.05e53, gold = 7e23 },
		{ id = "TerryDactyl", name = "Terry Dactyl", hp = 8.2e64, absorb = 1.69e53, gold = 9.1e23 },
		{ id = "MolarBear", name = "Molar Bear", hp = 1.88e65, absorb = 7.1e53, gold = 1.19e24 },
		{ id = "RubberDuchess", name = "The Rubber Duchess", hp = 5.1e65, absorb = 1.7e54, gold = 1.78e24 },
		{ id = "Topogopher", name = "Topogopher", hp = 7.1e65, absorb = 1.78e54, gold = 2.3e24 },
		{ id = "Globetrotter", name = "Globetrotter", hp = 1.93e66, absorb = 2.9e54, gold = 3e24 },
		{ id = "Frillseeker", name = "Frillseeker", hp = 4.2e66, absorb = 4.7e54, gold = 3.9e24 },
		{ id = "Narwhere", name = "Narwhere", hp = 7.8e66, absorb = 7.5e54, gold = 5.1e24 },
		{ id = "Cartogiraffe", name = "Cartogiraffe", hp = 1.8e67, absorb = 3.2e55, gold = 6.6e24 },
		{ id = "Anonymoose", name = "The Anonymoose", hp = 4.9e67, absorb = 7.6e55, gold = 9.9e24 },
		{ id = "Gerbital", name = "Gerbital", hp = 6.9e67, absorb = 8e55, gold = 1.29e25 },
		{ id = "Earwitness", name = "Earwitness", hp = 1.85e68, absorb = 1.32e56, gold = 1.67e25 },
		{ id = "Weldebeest", name = "Weldebeest", hp = 4.1e68, absorb = 2.1e56, gold = 2.2e25 },
		{ id = "Lladder", name = "Lladder", hp = 7.5e68, absorb = 3.4e56, gold = 2.8e25 },
		{ id = "Nightjar", name = "Nightjar", hp = 1.73e69, absorb = 1.42e57, gold = 3.7e25 },
		{ id = "Telescopine", name = "The Great Telescopine", hp = 4.7e69, absorb = 3.4e57, gold = 5.5e25 },
		{ id = "JackHamster", name = "Jack Hamster", hp = 6.6e69, absorb = 3.6e57, gold = 7.2e25 },
		{ id = "Inchworm", name = "Inchworm", hp = 1.78e70, absorb = 5.9e57, gold = 9.3e25 },
		{ id = "MixedFeelings", name = "Mixed Feelings", hp = 3.9e70, absorb = 9.4e57, gold = 1.21e26 },
		{ id = "Bulldozer", name = "Bulldozer", hp = 7.2e70, absorb = 1.51e58, gold = 1.57e26 },
		{ id = "CraneFly", name = "Crane Fly", hp = 1.66e71, absorb = 6.3e58, gold = 2e26 },
		{ id = "HydraulicHydra", name = "The Hydraulic Hydra", hp = 4.5e71, absorb = 1.52e59, gold = 3.1e26 },
		{ id = "PointTaken", name = "Point Taken", hp = 6.3e71, absorb = 1.6e59, gold = 4e26 },
		{ id = "Shortcuttle", name = "Shortcuttle", hp = 1.7e72, absorb = 2.6e59, gold = 5.2e26 },
		{ id = "Pollygon", name = "Pollygon", hp = 3.7e72, absorb = 4.2e59, gold = 6.8e26 },
		{ id = "PrimateCollection", name = "Primate Collection", hp = 6.9e72, absorb = 6.7e59, gold = 8.9e26 },
		{ id = "PopEasel", name = "Pop Goes the Easel", hp = 1.59e73, absorb = 2.8e60, gold = 1.15e27 },
		{ id = "StillAlive", name = "Still Alive", hp = 4.3e73, absorb = 6.8e60, gold = 1.73e27 },
		{ id = "GrassHopper", name = "Grass Hopper", hp = 6e73, absorb = 7.1e60, gold = 2.2e27 },
		{ id = "BoxJellyfish", name = "Box Jellyfish", hp = 1.63e74, absorb = 1.18e61, gold = 2.9e27 },
		{ id = "PrivetDetective", name = "Privet Detective", hp = 3.6e74, absorb = 1.88e61, gold = 3.8e27 },
		{ id = "LawnMoa", name = "Lawn Moa", hp = 6.6e74, absorb = 3e61, gold = 4.9e27 },
		{ id = "Yewnicorn", name = "Yewnicorn", hp = 1.52e75, absorb = 1.27e62, gold = 6.4e27 },
		{ id = "DeadEnd", name = "The Dead End", hp = 4.1e75, absorb = 3e62, gold = 9.6e27 },
		{ id = "ScreechCowl", name = "Screech Cowl", hp = 5.7e75, absorb = 3.1e62, gold = 1.25e28 },
		{ id = "CleanSweep", name = "Clean Sweep", hp = 1.55e76, absorb = 5.2e62, gold = 1.62e28 },
		{ id = "Catwalk", name = "Catwalk", hp = 3.4e76, absorb = 8.3e62, gold = 2.1e28 },
		{ id = "FlyingButtress", name = "Flying Buttress", hp = 6.3e76, absorb = 1.33e63, gold = 2.7e28 },
		{ id = "WaterStrider", name = "Water Strider", hp = 1.45e77, absorb = 5.6e63, gold = 3.6e28 },
		{ id = "Rookery", name = "The Rookery", hp = 3.9e77, absorb = 1.34e64, gold = 5.3e28 },
	},

	-- only open regions, in road order: each opens when the boss before it is beaten. species is weakest first: the
	-- creature at index k lives on step k of the road. reward is the weapon for the first win over the boss. power is what
	-- a player needs, besides that boss, before the region lets them in
	regions = {
		{
			id = "Forest",
			species = { "JellySpirit", "WildBoar", "MoonWolf", "BambooBear", "JadeGolem" },
			boss = "ForestKing",
			reward = "JinguBang",
		},
		{
			id = "Desert",
			power = 5000,
			species = { "Scarab", "Scorpion", "Cobra", "JackalGuard", "StoneSphinx" },
			boss = "SandColossus",
			reward = "StormRing",
		},
		{
			id = "Lava",
			power = 350000,
			species = { "FireLizard", "MagmaTurtle", "LavaHound", "ObsidianKnight", "BullDemon" },
			boss = "VolcanoDragon",
			reward = "DragonScythe",
		},
		{
			id = "Underwater",
			power = 15000000,
			species = { "PearlCrab", "LanternFish", "SeaHorse", "SharkGuard", "TideKraken" },
			boss = "SeaDragonKing",
			reward = "AbyssAnchor",
		},
		{
			id = "Heaven",
			power = 750000000,
			species = { "CloudRam", "JadeRabbit", "StormCrane", "LionDog", "HeavenGuard" },
			boss = "StarEmperor",
			reward = "StarBow",
		},
		-- no weapons yet: before it opens it needs one for the shop and one as its boss's reward
		{
			id = "Underworld",
			power = 35e9,
			species = { "CandleImp", "GraveToad", "Ferryman", "SkullSpider", "SoulWarden" },
			boss = "SoulJudge",
		},
		{
			id = "Celestial",
			power = 1.55e12,
			species = { "PlanetSnail", "MoonMoth", "StarStag", "EclipseKeeper", "NovaSamurai" },
			boss = "StarWhale",
		},
		{
			id = "Frozen",
			power = 6.6e13,
			species = { "SnowMonkey", "TuskSeal", "FrostOwl", "LanternYeti", "SnowMaiden" },
			boss = "GlacierMammoth",
		},
		{
			id = "Festival",
			power = 2.85e15,
			species = { "UmbrellaImp", "DrumTanuki", "KoiKite", "MaskDancer", "FireworkOni" },
			boss = "FortuneCat",
		},
		{
			id = "Clockwork",
			power = 1.2e17,
			species = { "TeaPage", "WoodenOx", "CogPeacock", "StringRonin", "HourGolem" },
			boss = "ClockworkEmpress",
		},
		{
			id = "Ink",
			power = 5.2e18,
			species = { "Blot", "PaperTiger", "StampLion", "ScrollSerpent", "MountainElder" },
			boss = "InkQilin",
		},
		{
			id = "Garden",
			power = 2.2e20,
			species = { "DewLadybug", "ToadCaterpillar", "ThornBee", "PeonySnapper", "OrchidMantis" },
			boss = "ScarecrowKing",
		},
		{
			id = "Storm",
			power = 9.5e21,
			species = { "BottleImp", "CaptainGull", "ThunderRay", "HollowDiver", "LighthouseCrab" },
			boss = "DrownedJunk",
		},
		{
			id = "Sugar",
			power = 4.1e23,
			species = { "DangoTrio", "BurntTaiyaki", "BobaTortoise", "CaneFlamingo", "CookieShogun" },
			boss = "BirthdayBehemoth",
		},
		{
			id = "Amber",
			power = 1.76e25,
			species = { "EggRaptor", "MossAnkylo", "AmberPtero", "BloomTops", "Cloudneck" },
			boss = "FossilTyrant",
		},
		{
			id = "Arcade",
			power = 7.6e26,
			species = { "LuckyToken", "BitHound", "PrizeCrane", "BassGorilla", "VendingGolem" },
			boss = "FinalBoss",
		},
		{
			id = "Pillow",
			power = 3.3e28,
			species = { "BunnySlippers", "OddSock", "SheetGhost", "QuiltHippo", "TeddyKnight" },
			boss = "UnderBed",
		},
		{
			id = "Savanna",
			power = 1.42e30,
			species = { "MaracaMeerkat", "SqueezeCroc", "HarpGazelle", "TimpaniRhino", "CelloGiraffe" },
			boss = "GrandMaestro",
		},
		{
			id = "Hollow",
			power = 6.1e31,
			species = { "TrickBucket", "BroomBandit", "TwoPlyMummy", "RunawayCoach", "WillowWitch" },
			boss = "CrookedManor",
		},
		{
			id = "Porcelain",
			power = 2.6e33,
			species = { "RainyPig", "NestingPanda", "ChinaBull", "BlossomJar", "TeeterTower" },
			boss = "DragonTeapot",
		},
		{
			id = "Gleam",
			power = 1.12e35,
			species = { "Geodehog", "MinecartMole", "GlassBat", "DrillBeetle", "OpalAxolotl" },
			boss = "Motherlode",
		},
		{
			id = "Origami",
			power = 4.8e36,
			species = { "Chatterfrog", "Chainipede", "HomeworkHawk", "Boxadillo", "Flockephant" },
			boss = "OnceDragon",
		},
		{
			id = "Rail",
			power = 2.1e38,
			species = { "Baggage", "Punchpecker", "PorterCamel", "LevelCroc", "RushHour" },
			boss = "IronHorse",
		},
		{
			id = "Canopy",
			power = 9e39,
			species = { "Tarsier", "Toucant", "Seedcopter", "TouchUp", "Rosette" },
			boss = "LongNap",
		},
		{
			id = "Circus",
			power = 3.9e41,
			species = { "PopcornPoodle", "LooseCannon", "TrapezeLemur", "CarouselHare", "FirehoopLion" },
			boss = "BigTop",
		},
		{
			id = "Broth",
			power = 1.68e43,
			species = { "Potsnapper", "ChopstickInsect", "SunnySideUp", "DimSumo", "Yakitori" },
			boss = "NoodleDoo",
		},
		{
			id = "Mirror",
			power = 7.2e44,
			species = { "Skipstone", "EarlyRiser", "SwanAnother", "NobodysReflection", "MolaMola" },
			boss = "FataMorgana",
		},
		{
			id = "Baize",
			power = 3.1e46,
			species = { "UsualSuspects", "DominoEffect", "CardShark", "Knightmare", "Kangaroll" },
			boss = "Nobody",
		},
		{
			id = "Weather",
			power = 1.33e48,
			species = { "WateringGander", "LightningBug", "Windbag", "RainbowsEnd", "ColdDraft" },
			boss = "Thunderhead",
		},
		{
			id = "Post",
			power = 5.7e49,
			species = { "SnailMail", "PostScript", "SealApproval", "OverdueBill", "GuessWho" },
			boss = "ReturnSender",
		},
		{
			id = "Moor",
			power = 2.5e51,
			species = { "WildHaggis", "WoollyJumper", "ItsyPiper", "Moohair", "PlaidEagle" },
			boss = "LochMess",
		},
		{
			id = "Suds",
			power = 1.07e53,
			species = { "HareDryer", "TapDancer", "CombJelly", "TerryDactyl", "MolarBear" },
			boss = "RubberDuchess",
		},
		{
			id = "Chart",
			power = 4.6e54,
			species = { "Topogopher", "Globetrotter", "Frillseeker", "Narwhere", "Cartogiraffe" },
			boss = "Anonymoose",
		},
		{
			id = "Salt",
			power = 1.98e56,
			species = { "Gerbital", "Earwitness", "Weldebeest", "Lladder", "Nightjar" },
			boss = "Telescopine",
		},
		{
			id = "Dig",
			power = 8.5e57,
			species = { "JackHamster", "Inchworm", "MixedFeelings", "Bulldozer", "CraneFly" },
			boss = "HydraulicHydra",
		},
		{
			id = "Museum",
			power = 3.7e59,
			species = { "PointTaken", "Shortcuttle", "Pollygon", "PrimateCollection", "PopEasel" },
			boss = "StillAlive",
		},
		{
			id = "Hedge",
			power = 1.59e61,
			species = { "GrassHopper", "BoxJellyfish", "PrivetDetective", "LawnMoa", "Yewnicorn" },
			boss = "DeadEnd",
		},
		{
			id = "Eaves",
			power = 6.8e62,
			species = { "ScreechCowl", "CleanSweep", "Catwalk", "FlyingButtress", "WaterStrider" },
			boss = "Rookery",
		},
	} :: { { id: string, species: { string }, boss: string, reward: string?, power: number? } },

	-- the golden or giant creature on the road. Every is measured from one appearance to the next; grace lets a
	-- hit that was started in time still count
	rare = {
		minEvery = 120,
		maxEvery = 180,
		life = 60,
		grace = 1.5,
		giantChance = 0.5,
		minRarity = 3,
		minSize = 3,
	},

	-- the giant every player on the server fights together. every runs from one arrival to the next, and the bell rings
	-- warn seconds before it; hpPerPlayer is added by each player's first strike. worth (gold) and worthPower (absorb)
	-- are times those of the strongest normal creature the player has beaten; size is only for looks
	world = {
		bosses = {
			{ id = "NineTails", name = "Nine-Tailed Fox" },
			{ id = "ThunderGod", name = "Thunder God" },
			{ id = "Phoenix", name = "Phoenix" },
		},
		every = 480,
		warn = 20,
		life = 90,
		grace = 1.5,
		hpPerPlayer = 6,
		points = { tap = 1, good = 1, perfect = 1.5 },
		minStrikes = 3,
		strikeEvery = 2,
		reach = 110,
		worth = 2,
		-- twice the power would do the work of 10 to 34 fights at once (simulated)
		worthPower = 1,
		size = 3,
	},

	-- price is absent on a boss's reward, which is what keeps it from being sold. region: sold once that region is open
	weapons = {
		{ id = "JadeSaber", name = "Jade Saber", damage = 1, price = 0 },
		{ id = "SunSpear", name = "Sun Spear", damage = 1.5, price = 600 },
		{ id = "ThunderHammer", name = "Thunder Hammer", damage = 2.5, price = 2000 },
		{ id = "JinguBang", name = "Ruyi Jingu Bang", damage = 4 },
		{ id = "ScarabSickle", name = "Scarab Sickle", damage = 6, price = 20000, region = "Desert" },
		{ id = "StormRing", name = "Eye of the Storm", damage = 8 },
		{ id = "Dragonmaw", name = "Dragonmaw", damage = 12, price = 200000, region = "Lava" },
		{ id = "DragonScythe", name = "Dragonfang Scythe", damage = 16 },
		{ id = "TideTrident", name = "Tide Trident", damage = 24, price = 2000000, region = "Underwater" },
		{ id = "AbyssAnchor", name = "Abyss Anchor", damage = 32 },
		{ id = "CloudFan", name = "Cloud Fan", damage = 48, price = 10000000, region = "Heaven" },
		{ id = "StarBow", name = "Star Bow", damage = 64 },
	} :: { { id: string, name: string, damage: number, price: number?, region: string? } },

	rarities = {
		{ name = "Normal", chance = 60, absorb = 1, gold = 1 },
		{ name = "Uncommon", chance = 25, absorb = 1.2, gold = 2 },
		{ name = "Rare", chance = 10, absorb = 1.5, gold = 4 },
		{ name = "Epic", chance = 3.5, absorb = 2, gold = 8 },
		{ name = "Legendary", chance = 1.2, absorb = 3, gold = 20 },
		{ name = "Mythical", chance = 0.25, absorb = 4, gold = 60 },
		{ name = "Celestial", chance = 0.05, absorb = 5, gold = 200 },
	},
	sizes = {
		{ name = "Normal", chance = 80, gold = 1, scale = 1 },
		{ name = "Big", chance = 15, gold = 1.5, scale = 1.6 },
		{ name = "Giant", chance = 4, gold = 3, scale = 2.6 },
		{ name = "Colossal", chance = 1, gold = 8, scale = 4 },
	},

	start = { power = 100, gold = 0, weapon = "JadeSaber", slots = 3 },
	maxSlots = 6,
	slotPrices = { 2000, 5000, 10000 },

	guarantee = { catch = 5, rarity = 4 },

	overkill = { goldSeconds = 10, cap = 2 },

	-- a farm earns this share of its gold while its owner is away, for at most this many hours. Away for less than
	-- notice seconds it is paid without a word
	offline = { rate = 0.5, hours = 8, notice = 60 },

	-- three small tasks a day (shared/Daily). A new day starts at `hour` UTC; a missed one costs nothing. rewardSeconds is
	-- each task's gold in seconds of the farm's income when the tasks are given, floorSeconds the least of it in seconds
	-- of the strongest beaten creature; goldSeconds is how long the gold task takes. Never two tasks of one group.
	daily = {
		on = false,
		hour = 8,
		count = 3,
		rewardSeconds = 60,
		floorSeconds = 50,
		goldSeconds = 300,
		overkill = 2,
		tasks = {
			{ id = "beat", group = "beat", need = 5, name = "Any creature" },
			{ id = "species", group = "beat", need = 3, name = "Creature" },
			{ id = "boss", group = "beat", need = 1, name = "Boss" },
			{ id = "perfect", group = "timing", need = 3, name = "Perfect hits" },
			{ id = "good", group = "timing", need = 6, name = "Timed hits" },
			{ id = "uncommon", group = "soul", need = 3, name = "Green or better", rarity = 2 },
			{ id = "rare", group = "soul", need = 1, name = "Blue or better", rarity = 3 },
			{ id = "absorb", group = "choice", need = 4, name = "Absorb" },
			{ id = "farm", group = "choice", need = 1, name = "To the farm" },
			{ id = "gold", group = "gold", need = 0, name = "Earn gold" },
			{ id = "overkill", group = "strong", need = 3, name = "Double damage" },
			{ id = "world", group = "world", need = 1, name = "World boss" },
		} :: { { id: string, group: string, need: number, name: string, rarity: number? } },
	},

	-- prototype, switched off: weapon attachments, bought with gold. While on is false nothing of it shows and every
	-- request answers "bad". One attachment serves all of a player's weapons, sockets of them at a time on each.
	-- region: sold once that region is open. kind says what value does:
	--   damage   every hit is this much stronger (0.1 = +10%)       boss     the same, against a region's boss
	--   perfect  the same, for perfect hits                         drum     once charged, a perfect hit is this many times stronger
	--   second   once charged, a hit that misses by up to this share of the health still wins
	--   overkill the gold of overkill, times this                   jackpot  once charged, a win pays this many seconds of the farm
	-- charge: wins it takes to charge (perfect ones for the drum); starts: the charge it is sold with
	attachments = {
		on = false,
		sockets = 2,
		-- the picture that bursts in when one works, and the pause before a second hit
		show = { size = 120, seconds = 1.2, secondWait = 0.35 },
		list = {
			{ id = "OniHorn", name = "Oni Horn", kind = "damage", value = 0.1, price = 15000, region = "Desert" },
			{ id = "GoldToad", name = "Gold Toad", kind = "overkill", value = 3, price = 10000, region = "Desert" },
			{ id = "PhoenixFeather", name = "Phoenix Feather", kind = "second", value = 0.15, charge = 5, starts = 5, price = 30000, region = "Desert" },
			{ id = "CraneMirror", name = "Crane Mirror", kind = "perfect", value = 0.15, price = 40000, region = "Desert" },
			{ id = "LuckyCat", name = "Lucky Cat", kind = "jackpot", value = 20, charge = 7, price = 100000, region = "Lava" },
			{ id = "ThunderDrum", name = "Thunder Drum", kind = "drum", value = 2, charge = 4, price = 150000, region = "Lava" },
			{ id = "DemonMask", name = "Demon Mask", kind = "boss", value = 0.25, price = 250000, region = "Lava" },
			{ id = "DragonPearl", name = "Dragon Pearl", kind = "damage", value = 0.15, price = 500000, region = "Lava" },
		} :: { { id: string, name: string, kind: string, value: number, charge: number?, starts: number?, price: number, region: string? } },
	},

	timing = {
		goodMin = 0.40,
		goodMax = 0.80,
		perfectMin = 0.55,
		perfectMax = 0.65,
		goodBonus = 1.15,
		perfectBonus = 1.5,
		tolerance = 0.15,
		strikeCooldown = 0.75,
		-- after a win: the shortest honest round (short scene, soul tapped open, farm) is about 4.4
		winCooldown = 3.5,
		slotBuyCooldown = 0.5,
		-- after a win over a region's boss, before that boss may be struck again. The client brings it back 8 seconds
		-- after its fall, or sooner for a player who jumps home and walks up again
		bossCooldown = 6,
	},

	-- how far outside a creature's herd area (or from a region boss's feet) a player may stand and still strike it, in
	-- studs. The client allows 70 from the creature's side and the widest rare is 26 across the middle; the other 29 are
	-- for a position that reaches the server late: 1.8 seconds of walking
	reach = 125,

	-- requests a player may send: this many at once, and this many a second for as long as they like. Tapping as fast
	-- as fingers go takes about 10 a second
	limits = { burst = 60, perSecond = 20 },
}

-- what server/Locked keeps from being downloaded; nothing else may look at it
local locked = {}
for number = #Config.regions, OPEN + 1, -1 do
	local region = table.remove(Config.regions, number) :: any
	table.insert(locked, region)
	for index = #Config.species, 1, -1 do
		local id = Config.species[index].id
		if id == region.boss or table.find(region.species, id) then
			table.remove(Config.species, index)
		end
	end
	for index = #Config.weapons, 1, -1 do
		local weapon = Config.weapons[index]
		if weapon.region == region.id or weapon.id == region.reward then
			table.remove(Config.weapons, index)
		end
	end
end

(Config :: any).locked = locked

return Config
