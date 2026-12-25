--!strict
return {
	-- absorb and gold are what a Normal catch of that creature is worth
	species = {
		{ id = "JellySpirit", name = "Jelly Spirit", hp = 100, absorb = 10, gold = 1 },
		{ id = "WildBoar", name = "Wild Boar", hp = 260, absorb = 16, gold = 2 },
		{ id = "MoonWolf", name = "Moon Wolf", hp = 750, absorb = 24, gold = 3 },
		{ id = "BambooBear", name = "Bamboo Bear", hp = 2000, absorb = 60, gold = 5 },
		{ id = "JadeGolem", name = "Jade Golem", hp = 5000, absorb = 200, gold = 8 },
		{ id = "BullDemon", name = "Bull Demon", hp = 5000, absorb = 150, gold = 5 },
		{ id = "ForestKing", name = "Forest King", hp = 16000, absorb = 1000, gold = 10 },
	},
	finalSpecies = "ForestKing",

	-- only open regions. species is weakest first: the creature at index k lives on step k of the road
	regions = {
		{
			id = "Forest",
			species = { "JellySpirit", "WildBoar", "MoonWolf", "BambooBear", "JadeGolem" },
			boss = "ForestKing",
		},
	},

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

	-- price is absent on the reward weapon, which is what keeps it out of the shop
	weapons = {
		{ id = "JadeSaber", name = "Jade Saber", damage = 1, price = 0 },
		{ id = "SunSpear", name = "Sun Spear", damage = 1.5, price = 1000 },
		{ id = "ThunderHammer", name = "Thunder Hammer", damage = 2.5, price = 2000 },
		{ id = "JinguBang", name = "Ruyi Jingu Bang", damage = 4 },
	} :: { { id: string, name: string, damage: number, price: number? } },
	rewardWeapon = "JinguBang",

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

	timing = {
		goodMin = 0.40,
		goodMax = 0.80,
		perfectMin = 0.55,
		perfectMax = 0.65,
		goodBonus = 1.15,
		perfectBonus = 1.5,
		tolerance = 0.15,
		strikeCooldown = 0.75,
		slotBuyCooldown = 0.5,
	},
}
