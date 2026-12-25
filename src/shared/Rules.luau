--!strict
-- Every function takes the Config table as an argument so this file runs both in Roblox and in the standalone luau binary.
local Rules = {}

export type Random = () -> number
export type Quality = "tap" | "good" | "perfect"
export type Hint = "yes" | "good" | "perfect" | "no"
export type Catch = {
	id: string,
	species: string,
	rarity: number,
	size: number,
	absorb: number,
	gold: number,
	retire: number,
}

-- Absorbs float error such as 100 * 1.15 landing just under 115.
local EPSILON = 1e-6

local function findById(list: any, id: any): (any, number?)
	for index, entry in list do
		if entry.id == id then
			return entry, index
		end
	end
	return nil, nil
end

function Rules.species(cfg: any, id: any): any
	return (findById(cfg.species, id))
end

function Rules.weapon(cfg: any, id: any): any
	return (findById(cfg.weapons, id))
end

function Rules.quality(cfg: any, heldSeconds: number): Quality
	local timing = cfg.timing
	if heldSeconds >= timing.perfectMin and heldSeconds <= timing.perfectMax then
		return "perfect"
	end
	if heldSeconds >= timing.goodMin and heldSeconds <= timing.goodMax then
		return "good"
	end
	return "tap"
end

-- serverHeld is nil when no matching Hold arrived. A disagreement counts as a tap.
function Rules.verifiedHeld(cfg: any, claimed: number, serverHeld: number?): number
	if serverHeld == nil or math.abs(serverHeld - claimed) > cfg.timing.tolerance + EPSILON then
		return 0
	end
	return claimed
end

function Rules.qualityBonus(cfg: any, quality: Quality): number
	if quality == "perfect" then
		return cfg.timing.perfectBonus
	elseif quality == "good" then
		return cfg.timing.goodBonus
	end
	return 1
end

function Rules.damage(cfg: any, power: number, weaponId: string, quality: Quality): number
	local weapon = Rules.weapon(cfg, weaponId)
	return math.floor(power * weapon.damage * Rules.qualityBonus(cfg, quality) + EPSILON)
end

function Rules.isWin(damage: number, hp: number): boolean
	return damage >= hp
end

function Rules.shortfall(damage: number, hp: number): number
	return math.max(0, hp - damage)
end

function Rules.hint(cfg: any, power: number, weaponId: string, speciesId: string): Hint
	local hp = Rules.species(cfg, speciesId).hp
	if Rules.isWin(Rules.damage(cfg, power, weaponId, "tap"), hp) then
		return "yes"
	elseif Rules.isWin(Rules.damage(cfg, power, weaponId, "good"), hp) then
		return "good"
	elseif Rules.isWin(Rules.damage(cfg, power, weaponId, "perfect"), hp) then
		return "perfect"
	end
	return "no"
end

-- first limits the roll to that entry and the better ones, keeping their odds relative to each other.
local function pickByChance(list: any, random: Random, first: number?): number
	local from = first or 1
	local span = 100
	if from > 1 then
		span = 0
		for index = from, #list do
			span += list[index].chance
		end
	end
	local roll = random() * span
	local total = 0
	for index = from, #list do
		total += list[index].chance
		if roll < total then
			return index
		end
	end
	return #list
end

function Rules.rollRarity(cfg: any, random: Random): number
	return pickByChance(cfg.rarities, random)
end

function Rules.rollSize(cfg: any, random: Random): number
	return pickByChance(cfg.sizes, random)
end

function Rules.goldPerSecond(cfg: any, speciesId: string, rarity: number, size: number): number
	return Rules.species(cfg, speciesId).gold * cfg.rarities[rarity].gold * cfg.sizes[size].gold
end

function Rules.makeCatch(cfg: any, id: string, speciesId: string, rarity: number, size: number): Catch
	local base = Rules.species(cfg, speciesId).absorb
	-- retire is rounded first so that it is always a whole number and exactly half of absorb
	local retire = math.floor(base * cfg.rarities[rarity].absorb / 2 + 0.5 + EPSILON)
	return {
		id = id,
		species = speciesId,
		rarity = rarity,
		size = size,
		absorb = retire * 2,
		gold = Rules.goldPerSecond(cfg, speciesId, rarity, size),
		retire = retire,
	}
end

-- catchNumber is 1 for a player's first catch. It only ever grows, so the guarantee fires once.
function Rules.rollCatch(cfg: any, id: string, speciesId: string, catchNumber: number, random: Random): Catch
	local rarity = Rules.rollRarity(cfg, random)
	local size = Rules.rollSize(cfg, random)
	if catchNumber == cfg.guarantee.catch then
		rarity = math.max(rarity, cfg.guarantee.rarity)
	end
	return Rules.makeCatch(cfg, id, speciesId, rarity, size)
end

function Rules.bonusGold(cfg: any, speciesId: string, damage: number): number
	local species = Rules.species(cfg, speciesId)
	local extra = math.clamp(damage / species.hp - 1, 0, cfg.overkill.cap)
	return math.floor(species.gold * cfg.overkill.goldSeconds * extra + EPSILON)
end

function Rules.farmGold(residents: { Catch }): number
	local total = 0
	for _, resident in residents do
		total += resident.gold
	end
	return total
end

export type Showing = { id: string, species: string, rarity: number, size: number, gold: number }

-- What everyone else may see of a farm.
function Rules.publicFarm(residents: { Catch }): { Showing }
	local list = {}
	for _, resident in residents do
		table.insert(list, {
			id = resident.id,
			species = resident.species,
			rarity = resident.rarity,
			size = resident.size,
			gold = resident.gold,
		})
	end
	return list
end

-- Another player's list as it arrived: only the entries that can be drawn, and no more than a farm holds.
function Rules.readFarm(cfg: any, list: any): { Showing }
	local result: { Showing } = {}
	if type(list) ~= "table" then
		return result
	end
	local function isTier(value: any, count: number): boolean
		return type(value) == "number" and value % 1 == 0 and value >= 1 and value <= count
	end
	local ids: { [string]: boolean } = {}
	for _, entry in ipairs(list :: { any }) do
		if #result >= cfg.maxSlots then
			break
		end
		if
			type(entry) == "table"
			and type(entry.id) == "string"
			and not ids[entry.id]
			and Rules.species(cfg, entry.species)
			and isTier(entry.rarity, #cfg.rarities)
			and isTier(entry.size, #cfg.sizes)
		then
			ids[entry.id] = true
			table.insert(result, {
				id = entry.id,
				species = entry.species,
				rarity = entry.rarity,
				size = entry.size,
				gold = if type(entry.gold) == "number" then entry.gold else 0,
			})
		end
	end
	return result
end

-- nil when the weapon cannot be bought
function Rules.weaponPrice(cfg: any, weaponId: any): number?
	local weapon = Rules.weapon(cfg, weaponId)
	return if weapon then weapon.price else nil
end

-- nil when the farm is already at its largest
function Rules.slotPrice(cfg: any, slots: number): number?
	if slots >= cfg.maxSlots then
		return nil
	end
	return cfg.slotPrices[slots - cfg.start.slots + 1]
end

function Rules.spendable(gold: number): number
	return math.floor(gold + EPSILON)
end

function Rules.seenKey(speciesId: string, rarity: number, size: number): string
	return `{speciesId}:{rarity}:{size}`
end

function Rules.region(cfg: any, regionId: any): any
	return (findById(cfg.regions, regionId))
end

-- Where a species lives: its open region and its step. A boss has no step. nil when it is in no open region.
function Rules.place(cfg: any, speciesId: any): (any, number?)
	for _, region in cfg.regions do
		if region.boss == speciesId then
			return region, nil
		end
		local step = table.find(region.species, speciesId)
		if step then
			return region, step
		end
	end
	return nil, nil
end

-- A region opens once the boss of the one before it on the road has been beaten.
function Rules.regionOpen(cfg: any, regionId: string, seals: { [string]: boolean }): boolean
	local _, index = findById(cfg.regions, regionId)
	if not index then
		return false
	end
	return index == 1 or seals[cfg.regions[index - 1].boss] == true
end

-- The boss whose first win gives this weapon, or nil.
function Rules.rewardBoss(cfg: any, weaponId: string): string?
	for _, region in cfg.regions do
		if region.reward == weaponId then
			return region.boss
		end
	end
	return nil
end

function Rules.sealsLit(cfg: any, regionId: string, seals: { [string]: boolean }): boolean
	for _, speciesId in Rules.region(cfg, regionId).species do
		if not seals[speciesId] then
			return false
		end
	end
	return true
end

-- nil when it may be struck, otherwise the reason code.
function Rules.strikeRefusal(cfg: any, speciesId: any, seals: { [string]: boolean }): string?
	local region, step = Rules.place(cfg, speciesId)
	if not region then
		return "bad"
	end
	if not Rules.regionOpen(cfg, region.id, seals) or (step == nil and not Rules.sealsLit(cfg, region.id, seals)) then
		return "sealed"
	end
	return nil
end

-- The first region whose boss is still standing, or the last one.
function Rules.currentRegion(cfg: any, seals: { [string]: boolean }): any
	for _, region in cfg.regions do
		if not seals[region.boss] then
			return region
		end
	end
	return cfg.regions[#cfg.regions]
end

-- The next creature to beat: the first dark seal, then the boss. nil once the boss is beaten.
function Rules.nextGoal(cfg: any, regionId: string, seals: { [string]: boolean }): string?
	local region = Rules.region(cfg, regionId)
	for _, speciesId in region.species do
		if not seals[speciesId] then
			return speciesId
		end
	end
	return if seals[region.boss] then nil else region.boss
end

-- The furthest region whose gate is open.
function Rules.openGate(cfg: any, seals: { [string]: boolean }): string?
	local open: string? = nil
	for _, region in cfg.regions do
		if Rules.sealsLit(cfg, region.id, seals) then
			open = region.id
		end
	end
	return open
end

export type Rare = {
	species: string,
	region: string,
	step: number,
	x: number,
	z: number,
	rarity: number,
	size: number,
}

-- Never a boss. halfX and halfZ are how far from the middle of the herd area it may stand.
function Rules.rollRare(cfg: any, regionId: string, random: Random, halfX: number, halfZ: number): Rare
	local function upTo(count: number): number
		return math.min(count, math.floor(random() * count) + 1)
	end
	local region = Rules.region(cfg, regionId)
	local step = upTo(#region.species)
	local x = math.floor((random() * 2 - 1) * halfX + 0.5)
	local z = math.floor((random() * 2 - 1) * halfZ + 0.5)
	local giant = random() < cfg.rare.giantChance
	local rarity = pickByChance(cfg.rarities, random, if giant then 1 else cfg.rare.minRarity)
	local size = pickByChance(cfg.sizes, random, if giant then cfg.rare.minSize else 1)
	return {
		species = region.species[step],
		region = region.id,
		step = step,
		x = x,
		z = z,
		rarity = rarity,
		size = size,
	}
end

-- rare is the one on the road with that id, with its id and expiresAt. nil when this player may still take it.
function Rules.rareRefusal(
	cfg: any,
	rare: any,
	rareId: any,
	speciesId: any,
	now: number,
	beaten: { [string]: boolean }
): string?
	if not rare or rare.id ~= rareId or rare.species ~= speciesId then
		return "gone"
	end
	if now > rare.expiresAt + cfg.rare.grace or beaten[rare.id] then
		return "gone"
	end
	return nil
end

return Rules
