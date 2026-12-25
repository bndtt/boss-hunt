--!strict
return {
	-- absorb and gold are what a Normal catch of that creature is worth
	species = {
		{ id = "JellySpirit", name = "Jelly Spirit", hp = 100, absorb = 12, gold = 1 },
		{ id = "WildBoar", name = "Wild Boar", hp = 240, absorb = 18, gold = 2 },
		{ id = "MoonWolf", name = "Moon Wolf", hp = 650, absorb = 24, gold = 3 },
		{ id = "BambooBear", name = "Bamboo Bear", hp = 1600, absorb = 60, gold = 5 },
		{ id = "JadeGolem", name = "Jade Golem", hp = 3500, absorb = 200, gold = 8 },
		{ id = "ForestKing", name = "Forest King", hp = 11000, absorb = 1000, gold = 10 },
		{ id = "Scarab", name = "Scarab", hp = 17000, absorb = 1100, gold = 14 },
		{ id = "Scorpion", name = "Scorpion", hp = 50000, absorb = 1800, gold = 20 },
		{ id = "Cobra", name = "Cobra", hp = 130000, absorb = 3000, gold = 28 },
		{ id = "JackalGuard", name = "Jackal Guard", hp = 260000, absorb = 5000, gold = 40 },
		{ id = "StoneSphinx", name = "Stone Sphinx", hp = 480000, absorb = 20000, gold = 56 },
		{ id = "SandColossus", name = "Sand Colossus", hp = 1500000, absorb = 60000, gold = 90 },
		-- Lava is measured for the Storm Ring in hand (x6): the same pace as before with 1.5 times the health
		{ id = "FireLizard", name = "Fire Lizard", hp = 2550000, absorb = 70000, gold = 120 },
		{ id = "MagmaTurtle", name = "Magma Turtle", hp = 6000000, absorb = 110000, gold = 150 },
		{ id = "LavaHound", name = "Lava Hound", hp = 12000000, absorb = 170000, gold = 200 },
		{ id = "ObsidianKnight", name = "Obsidian Knight", hp = 22500000, absorb = 260000, gold = 250 },
		{ id = "BullDemon", name = "Bull Demon", hp = 39000000, absorb = 800000, gold = 320 },
		{ id = "VolcanoDragon", name = "Volcano Dragon", hp = 97500000, absorb = 2500000, gold = 500 },
	},

	-- only open regions, in road order: each opens when the boss before it is beaten. species is weakest first: the
	-- creature at index k lives on step k of the road. reward is the weapon for the first win over the boss
	regions = {
		{
			id = "Forest",
			species = { "JellySpirit", "WildBoar", "MoonWolf", "BambooBear", "JadeGolem" },
			boss = "ForestKing",
			reward = "JinguBang",
		},
		{
			id = "Desert",
			species = { "Scarab", "Scorpion", "Cobra", "JackalGuard", "StoneSphinx" },
			boss = "SandColossus",
			reward = "StormRing",
		},
		{
			id = "Lava",
			species = { "FireLizard", "MagmaTurtle", "LavaHound", "ObsidianKnight", "BullDemon" },
			boss = "VolcanoDragon",
			reward = "DragonScythe",
		},
	} :: { { id: string, species: { string }, boss: string, reward: string? } },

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
	-- warn seconds before it; hpPerPlayer is added by each player's first strike. worth is times the strongest normal
	-- creature of the furthest region a player has open; size is only for looks
	world = {
		bosses = {
			{ id = "NineTails", name = "Nine-Tailed Fox" },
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
		size = 3,
	},

	-- price is absent on the reward weapon, which is what keeps it out of the shop
	weapons = {
		{ id = "JadeSaber", name = "Jade Saber", damage = 1, price = 0 },
		{ id = "SunSpear", name = "Sun Spear", damage = 1.5, price = 600 },
		{ id = "ThunderHammer", name = "Thunder Hammer", damage = 2.5, price = 2000 },
		{ id = "JinguBang", name = "Ruyi Jingu Bang", damage = 4 },
		{ id = "StormRing", name = "Eye of the Storm", damage = 6 },
		{ id = "DragonScythe", name = "Dragonfang Scythe", damage = 9 },
	} :: { { id: string, name: string, damage: number, price: number? } },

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
	},
}
