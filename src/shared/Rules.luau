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

function Rules.worldBoss(cfg: any, id: any): any
	return (findById(cfg.world.bosses, id))
end

-- Anything that can stand on a farm. A world boss only has an id and a name: no hp, absorb or gold of its own.
function Rules.creature(cfg: any, id: any): any
	return Rules.species(cfg, id) or Rules.worldBoss(cfg, id)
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

-- Seconds until this player's next strike may land; 0 when it may land now. bossWonAt is when they last beat the region
-- boss they strike at, nil for any other creature.
function Rules.strikeWait(cfg: any, now: number, struckAt: number, wonAt: number, bossWonAt: number?): number
	local timing = cfg.timing
	local boss = if bossWonAt then bossWonAt + timing.bossCooldown - now else 0
	return math.max(0, struckAt + timing.strikeCooldown - now, wonAt + timing.winCooldown - now, boss)
end

-- Whether someone at x, z stands close enough to strike what lives in this area. The heights never matter: the road's
-- steps are far apart.
function Rules.inReach(cfg: any, x: number, z: number, centre: Spot, half: Spot): boolean
	-- math.max drops a NaN, and a client may put its own character at one
	if x ~= x or z ~= z then
		return false
	end
	local offX = math.max(0, math.abs(x - centre.x) - half.x)
	local offZ = math.max(0, math.abs(z - centre.z) - half.z)
	return math.sqrt(offX * offX + offZ * offZ) <= cfg.reach
end

export type Allowance = { left: number, at: number }

-- Takes one request out of a player's allowance; false when nothing is left. It fills up again with time.
function Rules.allow(cfg: any, allowance: Allowance, now: number): boolean
	local limits = cfg.limits
	allowance.left = math.min(limits.burst, allowance.left + (now - allowance.at) * limits.perSecond)
	allowance.at = now
	if allowance.left < 1 then
		return false
	end
	allowance.left -= 1
	return true
end

-- How long the press lasted by the server's clock, nil without a matching Hold. The first call settles it, so a strike
-- that is turned away for coming early and asked again keeps its timing.
function Rules.serverHeld(hold: { species: string, at: number, letGo: number? }?, species: string, now: number): number?
	if not hold or hold.species ~= species then
		return nil
	end
	local letGo = hold.letGo or now
	hold.letGo = letGo
	return letGo - hold.at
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

-- How many times harder this hit lands through the attachments on that weapon. kit is the attachments field of a server
-- profile or a client State; speciesId is who is hit, when that is known.
function Rules.boost(cfg: any, kit: any, weaponId: string, quality: Quality, speciesId: string?): number
	local fitted = if kit and cfg.attachments and cfg.attachments.on then kit.fitted[weaponId] else nil
	if not fitted then
		return 1
	end
	local more, times = 1, 1
	for index = 1, cfg.attachments.sockets do
		local entry = findById(cfg.attachments.list, fitted[index])
		if not entry or not kit.owned[entry.id] then
			continue
		elseif entry.kind == "damage" or (entry.kind == "perfect" and quality == "perfect") then
			more += entry.value
		elseif entry.kind == "boss" then
			local region, step = Rules.place(cfg, speciesId)
			more += if region and not step then entry.value else 0
		elseif entry.kind == "drum" and quality == "perfect" and (kit.charge[entry.id] or 0) >= entry.charge then
			times *= entry.value
		end
	end
	return more * times
end

-- kit and speciesId: see boost
function Rules.damage(cfg: any, power: number, weaponId: string, quality: Quality, kit: any?, speciesId: string?): number
	local weapon = Rules.weapon(cfg, weaponId)
	local boost = Rules.boost(cfg, kit, weaponId, quality, speciesId)
	return math.floor(power * weapon.damage * Rules.qualityBonus(cfg, quality) * boost + EPSILON)
end

function Rules.isWin(damage: number, hp: number): boolean
	return damage >= hp
end

function Rules.shortfall(damage: number, hp: number): number
	return math.max(0, hp - damage)
end

function Rules.hint(cfg: any, power: number, weaponId: string, speciesId: string, kit: any?): Hint
	local hp = Rules.species(cfg, speciesId).hp
	if Rules.isWin(Rules.damage(cfg, power, weaponId, "tap", kit, speciesId), hp) then
		return "yes"
	elseif Rules.isWin(Rules.damage(cfg, power, weaponId, "good", kit, speciesId), hp) then
		return "good"
	elseif Rules.isWin(Rules.damage(cfg, power, weaponId, "perfect", kit, speciesId), hp) then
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
			and Rules.creature(cfg, entry.species)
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

-- Whether the smith sells it to this player yet. A boss's weapon is never for sale.
function Rules.weaponSold(cfg: any, weaponId: any, who: any): boolean
	local weapon = Rules.weapon(cfg, weaponId)
	return weapon ~= nil and weapon.price ~= nil and (not weapon.region or Rules.regionOpen(cfg, weapon.region, who))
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

-- What decides how far the road is open. A server profile and a client State both are one.
export type Progress = { seals: { [string]: boolean }, power: number, opened: { [string]: boolean } }

local function closed(cfg: any, regionId: any, who: Progress): string?
	local region, index = findById(cfg.regions, regionId)
	if not region or not index then
		return "sealed"
	elseif index == 1 or who.opened[region.id] then
		return nil
	elseif not who.seals[cfg.regions[index - 1].boss] then
		return "sealed"
	end
	return if who.power < (region.power or 0) then "power" else nil
end

-- A region opens once the boss of the one before it is beaten and the player has its power, and then stays open.
function Rules.regionOpen(cfg: any, regionId: string, who: Progress): boolean
	return closed(cfg, regionId, who) == nil
end

-- Remembers every region that is open now. Only the server keeps this.
function Rules.recordOpened(cfg: any, who: Progress)
	for _, region in cfg.regions do
		if Rules.regionOpen(cfg, region.id, who) then
			who.opened[region.id] = true
		end
	end
end

-- The region whose boss before it is beaten and which only wants more power, or nil.
function Rules.powerLock(cfg: any, who: Progress): any
	for _, region in cfg.regions do
		if closed(cfg, region.id, who) == "power" then
			return region
		end
	end
	return nil
end

-- The strongest normal creature this player has beaten, or the very first one. No boss counts.
function Rules.strongestBeaten(cfg: any, seals: { [string]: boolean }): any
	local best = cfg.regions[1].species[1]
	for _, region in cfg.regions do
		for _, speciesId in region.species do
			if seals[speciesId] then
				best = speciesId
			end
		end
	end
	return Rules.species(cfg, best)
end

-- A world boss's soul, worth what the owner's own progress says. Make it again with the same id and rarity when
-- they beat something new.
function Rules.makeWorldCatch(cfg: any, id: string, bossId: string, rarity: number, seals: { [string]: boolean }): Catch
	local base = Rules.strongestBeaten(cfg, seals)
	local worth, tier = cfg.world.worth, cfg.rarities[rarity]
	local retire = math.floor(base.absorb * cfg.world.worthPower * tier.absorb / 2 + 0.5 + EPSILON)
	return {
		id = id,
		species = bossId,
		rarity = rarity,
		size = cfg.world.size,
		absorb = retire * 2,
		gold = base.gold * worth * tier.gold,
		retire = retire,
	}
end

-- The residents that may make room for this creature, or nil when it can simply move in. Only one of each world boss
-- lives on a farm, so a second one can only take the first one's place.
function Rules.makeRoom(cfg: any, residents: { Catch }, slots: number, speciesId: string): { Catch }?
	if Rules.worldBoss(cfg, speciesId) then
		for _, resident in residents do
			if resident.species == speciesId then
				return { resident }
			end
		end
	end
	return if #residents >= slots then residents else nil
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
function Rules.strikeRefusal(cfg: any, speciesId: any, who: Progress): string?
	local region, step = Rules.place(cfg, speciesId)
	if not region then
		return "bad"
	end
	local reason = closed(cfg, region.id, who)
	if reason then
		return reason
	end
	return if step == nil and not Rules.sealsLit(cfg, region.id, who.seals) then "sealed" else nil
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

export type Goal = { region: string, species: string?, value: number, max: number, hint: Hint }

-- What the bar at the top measures: one tap against the next creature's health, or, with species nil, the player's
-- power against what the next region asks. nil when every boss is beaten.
function Rules.goal(cfg: any, who: any): Goal?
	local locked = Rules.powerLock(cfg, who)
	if locked then
		return { region = locked.id, species = nil, value = who.power, max = locked.power, hint = "no" :: Hint }
	end
	local region = Rules.currentRegion(cfg, who.seals)
	local speciesId = Rules.nextGoal(cfg, region.id, who.seals)
	if not speciesId then
		return nil
	end
	return {
		region = region.id,
		species = speciesId,
		value = Rules.damage(cfg, who.power, who.weapon, "tap", who.attachments, speciesId),
		max = Rules.species(cfg, speciesId).hp,
		hint = Rules.hint(cfg, who.power, who.weapon, speciesId, who.attachments),
	}
end

-- The soul that raised the power between two States: absorbed, or sent off the farm. nil when neither explains it.
function Rules.gainedFrom(before: any, after: any): Catch?
	local kept: { [string]: boolean } = {}
	for _, resident in after.residents do
		kept[resident.id] = true
	end
	for _, resident in before.residents do
		if not kept[resident.id] then
			return resident
		end
	end
	local pending = before.pending
	if pending and not kept[pending.id] and not (after.pending and after.pending.id == pending.id) then
		return pending
	end
	return nil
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

-- rare is the one on the road with that id, with its id, expiresAt and beatenBy (by player key). nil when this player may
-- still take it.
function Rules.rareRefusal(
	cfg: any,
	rare: any,
	rareId: any,
	speciesId: any,
	now: number,
	player: any
): string?
	if not rare or rare.id ~= rareId or rare.species ~= speciesId then
		return "gone"
	end
	if now > rare.expiresAt + cfg.rare.grace or rare.beatenBy[player] then
		return "gone"
	end
	return nil
end

export type BookEntry = { rarities: { [number]: boolean }, size: number }

-- size is the biggest caught, 0 while never caught. The two numbers count creature and rarity pairs: found, of all.
function Rules.book(cfg: any, seen: { [string]: boolean }): ({ [string]: BookEntry }, number, number)
	local entries: { [string]: BookEntry } = {}
	local total = 0
	local function add(speciesId: string)
		entries[speciesId] = { rarities = {}, size = 0 }
		total += #cfg.rarities
	end
	for _, region in cfg.regions do
		for _, speciesId in region.species do
			add(speciesId)
		end
		add(region.boss)
	end
	local found = 0
	for key, value in seen do
		local speciesId, rarityText, sizeText = string.match(key, "^(.-):(%d+):(%d+)$")
		local entry = if speciesId then entries[speciesId] else nil
		local rarity, size = tonumber(rarityText), tonumber(sizeText)
		if value and entry and rarity and size and cfg.rarities[rarity] and cfg.sizes[size] then
			if not entry.rarities[rarity] then
				entry.rarities[rarity] = true
				found += 1
			end
			entry.size = math.max(entry.size, size)
		end
	end
	return entries, found, total
end

export type Farmer = { userId: number, name: string, gold: number }
export type Ranked = { userId: number, name: string, gold: number, rank: number }

-- The richest first. Equal farms share a rank and stand in a fixed order, so rows never swap about.
function Rules.board(farmers: { Farmer }, limit: number): { Ranked }
	local list: { Ranked } = {}
	for _, farmer in farmers do
		table.insert(list, { userId = farmer.userId, name = farmer.name, gold = farmer.gold, rank = 0 })
	end
	table.sort(list, function(a, b)
		if a.gold ~= b.gold then
			return a.gold > b.gold
		elseif a.name ~= b.name then
			return a.name < b.name
		end
		return a.userId < b.userId
	end)
	for index, entry in list do
		local above = list[index - 1]
		entry.rank = if above and above.gold == entry.gold then above.rank else index
	end
	for index = #list, limit + 1, -1 do
		list[index] = nil
	end
	return list
end

-- Where the guide sends a player: the next goal; while that is still too strong, the strongest creature that one tap
-- beats; while only power is missing for the next region, whatever can be beaten that gives the most of it.
function Rules.guideSpecies(cfg: any, who: any): string?
	local function hintFor(speciesId: string): Hint
		return if Rules.strikeRefusal(cfg, speciesId, who) then "no" else Rules.hint(cfg, who.power, who.weapon, speciesId, who.attachments)
	end
	if Rules.powerLock(cfg, who) then
		local richest: any = nil
		for _, species in cfg.species do
			if hintFor(species.id) ~= "no" and (not richest or species.absorb >= richest.absorb) then
				richest = species
			end
		end
		return if richest then richest.id else nil
	end
	local goal = Rules.nextGoal(cfg, Rules.currentRegion(cfg, who.seals).id, who.seals)
	if goal and hintFor(goal) ~= "no" then
		return goal
	end
	local best: string? = nil
	for _, open in cfg.regions do
		for _, speciesId in open.species do
			if hintFor(speciesId) == "yes" then
				best = speciesId
			end
		end
	end
	return best or goal
end

export type Spot = { x: number, z: number }

-- A walk that keeps to the road. ramps holds the z each ramp starts at (z falls along the road); villageZ is where
-- the village road begins and roadHalf half its width.
function Rules.roadPath(
	ramps: { number },
	rampLength: number,
	villageZ: number,
	roadHalf: number,
	from: Spot,
	to: Spot
): { Spot }
	local points: { Spot } = { from }
	if from.z > villageZ and math.abs(from.x) > roadHalf then
		table.insert(points, { x = 0, z = from.z })
	end
	local low, high = math.min(from.z, to.z), math.max(from.z, to.z)
	local ends: { number } = {}
	for _, start in ramps do
		for _, z in { start, start - rampLength } do
			if z > low and z < high then
				table.insert(ends, z)
			end
		end
	end
	local forward = to.z < from.z
	table.sort(ends, function(a, b)
		if forward then
			return a > b
		end
		return a < b
	end)
	for _, z in ends do
		table.insert(points, { x = 0, z = z })
	end
	table.insert(points, to)
	return points
end

function Rules.pathLength(points: { Spot }): number
	local length = 0
	for index = 2, #points do
		local a, b = points[index - 1], points[index]
		length += math.sqrt((b.x - a.x) ^ 2 + (b.z - a.z) ^ 2)
	end
	return length
end

-- The point so far along a path, and the unit direction of travel there. nil past its end.
function Rules.along(points: { Spot }, distance: number): (Spot?, Spot?)
	local left = distance
	for index = 2, #points do
		local a, b = points[index - 1], points[index]
		local x, z = b.x - a.x, b.z - a.z
		local length = math.sqrt(x * x + z * z)
		if length > 0 and left <= length then
			local t = left / length
			return { x = a.x + x * t, z = a.z + z * t }, { x = x / length, z = z / length }
		end
		left -= length
	end
	return nil, nil
end

return Rules
