--!strict
-- Underwater and Heaven as Config takes them in, in the same shapes and under the same rules as Config's own lists.
-- They stay out of the game until apply is called. How the numbers were found: docs/economy_new_regions.md.
local NewRegions = {}

NewRegions.species = {
	{ id = "PearlCrab", name = "Pearl Crab", hp = 240000000, absorb = 2600000, gold = 650 },
	{ id = "LanternFish", name = "Lantern Fish", hp = 600000000, absorb = 4400000, gold = 850 },
	{ id = "SeaHorse", name = "Sea Horse", hp = 1300000000, absorb = 7000000, gold = 1100 },
	{ id = "SharkGuard", name = "Shark Guard", hp = 2800000000, absorb = 11000000, gold = 1400 },
	{ id = "TideKraken", name = "Tide Kraken", hp = 5500000000, absorb = 45000000, gold = 1800 },
	{ id = "SeaDragonKing", name = "Sea Dragon King", hp = 15000000000, absorb = 120000000, gold = 2800 },
	{ id = "CloudRam", name = "Cloud Ram", hp = 19000000000, absorb = 130000000, gold = 3600 },
	{ id = "JadeRabbit", name = "Jade Rabbit", hp = 47000000000, absorb = 210000000, gold = 4700 },
	{ id = "StormCrane", name = "Storm Crane", hp = 100000000000, absorb = 330000000, gold = 6000 },
	{ id = "LionDog", name = "Lion Dog", hp = 220000000000, absorb = 520000000, gold = 7700 },
	{ id = "HeavenGuard", name = "Heaven Guard", hp = 440000000000, absorb = 2200000000, gold = 10000 },
	{ id = "StarEmperor", name = "Star Emperor", hp = 1200000000000, absorb = 5000000000, gold = 15000 },
}

NewRegions.regions = {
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
}

NewRegions.weapons = {
	{ id = "TideTrident", name = "Tide Trident", damage = 24, price = 2500000, region = "Underwater" },
	{ id = "AbyssAnchor", name = "Abyss Anchor", damage = 32 },
	{ id = "CloudFan", name = "Cloud Fan", damage = 48, price = 12000000, region = "Heaven" },
	{ id = "StarBow", name = "Star Bow", damage = 64 },
} :: { { id: string, name: string, damage: number, price: number?, region: string? } }

-- Opens the first `count` new regions (both when nil) by putting them, their creatures and their weapons into cfg.
-- What cfg already holds by the same id stays as it is there.
function NewRegions.apply(cfg: any, count: number?)
	local function add(list: any, entry: any)
		for _, known in list do
			if known.id == entry.id then
				return
			end
		end
		table.insert(list, entry)
	end
	local function entryOf(list: any, id: string): any
		for _, entry in list do
			if entry.id == id then
				return entry
			end
		end
		error(`{id} is missing`)
	end
	for index = 1, math.min(count or #NewRegions.regions, #NewRegions.regions) do
		local region = NewRegions.regions[index]
		for _, id in region.species do
			add(cfg.species, entryOf(NewRegions.species, id))
		end
		add(cfg.species, entryOf(NewRegions.species, region.boss))
		for _, weapon in NewRegions.weapons do
			if weapon.region == region.id or weapon.id == region.reward then
				add(cfg.weapons, weapon)
			end
		end
		add(cfg.regions, region)
	end
end

return NewRegions
