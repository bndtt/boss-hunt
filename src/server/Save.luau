--!strict
-- A player's profile as plain data to store, and back. Pure Luau. ctx is the server's context:
-- { cfg = Config, rules = Rules, session = Session, daily = Daily }. Stored data is never trusted: whatever is
-- wrong with it, unpack keeps the rest. Only names, tiers and amounts are stored; what a catch is worth always comes from Config.
local Save = {}

export type Away = { seconds: number, gold: number }

-- Raise it when the shape below changes, and add the step from the old number to migrations.
Save.VERSION = 2

-- [n] gets a shallow copy of data at version n and returns it at version n + 1.
Save.migrations = {
	-- 2 adds attachments and daily tasks; a save without them stays at 1
	function(data)
		return data
	end,
} :: { [number]: (any) -> any }

-- the largest number that still counts in ones
local LARGEST = 2 ^ 53
local ID_LENGTH = 32
local MOST_UNKNOWN = 200

-- one character per rarity holds the sizes caught, one bit each
local DIGITS = "0123456789abcdefghijklmnopqrstuv"
local SIZE_BITS = 5

local function amount(value: any): number?
	if type(value) ~= "number" or value ~= value or value < 0 or value == math.huge then
		return nil
	end
	return math.min(value, LARGEST)
end

local function count(value: any): number?
	local number = amount(value)
	return if number then math.floor(number) else nil
end

local function isId(value: any): boolean
	return type(value) == "string" and #value <= ID_LENGTH and string.match(value, "^[%w_]+$") ~= nil
end

local function isTier(value: any, tiers: { any }): boolean
	return type(value) == "number" and value % 1 == 0 and value >= 1 and value <= #tiers
end

local function each(value: any): { [any]: any }
	return if type(value) == "table" then value else {}
end

function Save.isCreature(ctx: any, id: any): boolean
	local rules: any = ctx.rules
	if rules.species(ctx.cfg, id) then
		return true
	end
	local worldBoss: ((any, any) -> any)? = rules.worldBoss
	return if worldBoss then worldBoss(ctx.cfg, id) ~= nil else false
end

-- What a stored catch is today, or nil when its creature is no longer in the game. The one place to change for
-- creatures whose worth has rules of its own; the profile already has its seals here.
function Save.remake(ctx: any, profile: any, id: string, species: string, rarity: number, size: number): any
	if ctx.rules.worldBoss(ctx.cfg, species) then
		return ctx.rules.makeWorldCatch(ctx.cfg, id, species, rarity, profile.seals)
	end
	if not ctx.rules.species(ctx.cfg, species) then
		return nil
	end
	return ctx.rules.makeCatch(ctx.cfg, id, species, rarity, size)
end

-- [5] is only read when the creature has left the game: it is then what its owner is paid for it.
local function packCatch(catch: any): any
	return { catch.id, catch.species, catch.rarity, catch.size, amount(catch.retire) or 0 }
end

local function packSeen(seen: { [string]: boolean }): { [string]: string }
	local masks: { [string]: { number } } = {}
	for key in seen do
		local species, rarityText, sizeText = string.match(key, "^(.-):(%d+):(%d+)$")
		local rarity, size = tonumber(rarityText), tonumber(sizeText)
		if species and rarity and size and rarity >= 1 and size >= 1 and size <= SIZE_BITS then
			local mask = masks[species] or {}
			masks[species] = mask
			while #mask < rarity do
				table.insert(mask, 0)
			end
			mask[rarity] = bit32.bor(mask[rarity], bit32.lshift(1, size - 1))
		end
	end
	local packed = {}
	for species, mask in masks do
		local text = ""
		for _, bits in mask do
			text ..= string.sub(DIGITS, bits + 1, bits + 1)
		end
		packed[species] = text
	end
	return packed
end

local function sortedKeys(set: { [string]: any }): { string }
	local list = {}
	for key in set do
		table.insert(list, key)
	end
	table.sort(list)
	return list
end

-- Without a purchase there is nothing to store, and the save stays readable for a server from before attachments.
local function packKit(kit: any): any
	if not kit then
		return nil
	end
	local fitted = {}
	for weaponId, sockets in kit.fitted do
		fitted[weaponId] = table.clone(sockets)
	end
	local charge = {}
	for id, wins in kit.charge do
		charge[id] = count(wins)
	end
	return { owned = sortedKeys(kit.owned), fitted = fitted, charge = charge }
end

-- Ids this version does not know are kept as they are: Attachments and Rules pass over them.
local function readKit(cfg: any, stored: any): any
	local owned, held = {}, 0
	for _, id in each(each(stored).owned) do
		if isId(id) and not owned[id] and held < MOST_UNKNOWN then
			owned[id] = true
			held += 1
		end
	end
	if held == 0 then
		return nil
	end
	local fitted, weapons = {}, 0
	local most = if cfg.attachments then cfg.attachments.sockets else 0
	for weaponId, sockets in each(each(stored).fitted) do
		if isId(weaponId) and weapons < MOST_UNKNOWN then
			local list, used = {}, {}
			for socket = 1, most do
				local id = each(sockets)[socket]
				local fits = type(id) == "string" and owned[id] and not used[id]
				list[socket] = if fits then id else ""
				if fits then
					used[id] = true
				end
			end
			if next(used) then
				fitted[weaponId] = list
				weapons += 1
			end
		end
	end
	local charge = {}
	for id, wins in each(each(stored).charge) do
		if type(id) == "string" and owned[id] then
			charge[id] = count(wins)
		end
	end
	return { owned = owned, fitted = fitted, charge = charge }
end

-- now is in Unix seconds. The profile's farm must be paid up to this moment.
function Save.pack(ctx: any, profile: any, now: number): any
	local residents = {}
	for _, resident in profile.residents do
		table.insert(residents, packCatch(resident))
	end
	local owned, seals, seen = table.clone(profile.owned), table.clone(profile.seals), packSeen(profile.seen)
	-- what this version did not know goes back where it was found, for the version that does
	local unknown = profile.unknown
	if unknown then
		for id in unknown.owned do
			owned[id] = true
		end
		for id in unknown.seals do
			seals[id] = true
		end
		for id, text in unknown.seen do
			seen[id] = text
		end
	end
	local queue = {}
	for _, catch in profile.queue do
		table.insert(queue, packCatch(catch))
	end
	local kit = packKit(profile.attachments)
	local daily = if ctx.daily then ctx.daily.pack(profile.daily) else nil
	return {
		-- the oldest version that can hold all of this: an older server must not open the save and so lose attachments,
		-- or a day's tasks, which could then be paid twice
		version = if kit or daily then 2 else 1,
		at = math.floor(now),
		-- a store refuses the whole save over one NaN, so a broken amount is left out instead
		power = amount(profile.power),
		gold = amount(profile.gold),
		weapon = profile.weapon,
		owned = sortedKeys(owned),
		slots = profile.slots,
		residents = residents,
		pending = if profile.pending then packCatch(profile.pending) else nil,
		queue = if #queue > 0 then queue else nil,
		seen = seen,
		catches = profile.catches,
		rolled = profile.rolled,
		seals = sortedKeys(seals),
		opened = sortedKeys(profile.opened),
		daily = daily,
		attachments = kit,
	}
end

local function upgrade(data: any): (any, string?)
	local version: number = tonumber(data.version) or 1
	if version ~= version or version < 1 then
		version = 1
	end
	if version > Save.VERSION then
		return nil, "newer"
	end
	for step = math.floor(version), Save.VERSION - 1 do
		local ok, upgraded = pcall(Save.migrations[step], table.clone(data))
		if not ok or type(upgraded) ~= "table" then
			return nil, "broken"
		end
		data = upgraded
	end
	return data, nil
end

local function bestOwned(cfg: any, owned: { [string]: boolean }, start: string): string
	local best, most = start, 0
	for _, weapon in cfg.weapons do
		if owned[weapon.id] and weapon.damage > most then
			best, most = weapon.id, weapon.damage
		end
	end
	return best
end

-- Returns the profile, and what the farm earned meanwhile when that is worth telling. No profile means the data must be
-- left exactly as it is: "newer" was written by a later version of the game, "broken" is not a save at all.
function Save.unpack(ctx: any, stored: any, now: number): (any, Away?, string?)
	local cfg, rules = ctx.cfg, ctx.rules
	local profile = ctx.session.new(ctx)
	if stored == nil then
		return profile, nil, nil
	elseif type(stored) ~= "table" then
		return nil, nil, "broken"
	end
	local data, refused = upgrade(stored)
	if refused then
		return nil, nil, refused
	end

	local unknown = { owned = {}, seals = {}, seen = {} }
	local strangers = 0
	local function keep(list: { [string]: any }, id: string, value: any)
		if strangers < MOST_UNKNOWN then
			strangers += 1
			list[id] = value
		end
	end

	-- power never falls below what everyone starts with
	profile.power = math.max(amount(data.power) or 0, cfg.start.power)
	profile.gold = amount(data.gold) or cfg.start.gold

	for _, id in each(data.seals) do
		if isId(id) then
			if Save.isCreature(ctx, id) then
				profile.seals[id] = true
			else
				keep(unknown.seals, id, true)
			end
		end
	end

	for _, id in each(data.opened) do
		if isId(id) and rules.region(cfg, id) then
			profile.opened[id] = true
		end
	end

	for _, id in each(data.owned) do
		if isId(id) then
			if rules.weapon(cfg, id) then
				profile.owned[id] = true
			else
				keep(unknown.owned, id, true)
			end
		end
	end
	-- also hands a weapon to those who beat its boss before the boss had one to give
	for _, region in cfg.regions do
		if region.reward and profile.seals[region.boss] then
			profile.owned[region.reward] = true
		end
	end
	profile.weapon = if type(data.weapon) == "string" and profile.owned[data.weapon]
		then data.weapon
		else bestOwned(cfg, profile.owned, cfg.start.weapon)

	for species, text in each(data.seen) do
		if isId(species) and type(text) == "string" and #text <= ID_LENGTH then
			if Save.isCreature(ctx, species) then
				for rarity = 1, math.min(#text, #cfg.rarities) do
					local bits = string.find(DIGITS, string.sub(text, rarity, rarity), 1, true)
					for size = 1, #cfg.sizes do
						if bits and bit32.btest(bits - 1, bit32.lshift(1, size - 1)) then
							profile.seen[rules.seenKey(species, rarity, size)] = true
						end
					end
				end
			else
				keep(unknown.seen, species, text)
			end
		end
	end

	-- the next catch is named catches + 1, so this must not be below any number already used as a name
	local used: { [string]: boolean } = {}
	profile.catches = count(data.catches) or 0
	local function note(entry: any)
		local id = if type(entry) == "table" then entry[1] else nil
		if type(id) == "string" and #id <= 15 and string.match(id, "^%d+$") then
			profile.catches = math.max(profile.catches, tonumber(id) :: number)
		end
	end
	for _, entry in each(data.residents) do
		note(entry)
	end
	note(data.pending)
	for _, entry in each(data.queue) do
		note(entry)
	end

	-- Returns today's catch, or nil and the power owed for one that cannot be had any more.
	local function read(entry: any): (any, number)
		if type(entry) ~= "table" then
			return nil, 0
		end
		local id, species, rarity, size = entry[1], entry[2], entry[3], entry[4]
		local owed = count(entry[5]) or 0
		if type(species) ~= "string" or not isTier(rarity, cfg.rarities) or not isTier(size, cfg.sizes) then
			return nil, owed
		end
		if not isId(id) or used[id] then
			profile.catches += 1
			id = tostring(profile.catches)
		end
		local catch = Save.remake(ctx, profile, id, species, rarity, size)
		if not catch then
			return nil, owed
		end
		used[id] = true
		return catch, 0
	end

	local residents = {}
	for _, entry in each(data.residents) do
		local catch, owed = read(entry)
		profile.power += owed
		if catch then
			table.insert(residents, catch)
		end
	end
	local slots = count(data.slots) or #residents
	profile.slots = math.clamp(slots, cfg.start.slots, cfg.maxSlots)
	for index, resident in residents do
		if index <= profile.slots then
			table.insert(profile.residents, resident)
		else
			profile.power += resident.retire
		end
	end
	if data.pending ~= nil then
		local catch, owed = read(data.pending)
		profile.pending = catch
		-- it was still waiting for a choice, so it is paid in full, as if absorbed
		profile.power += owed * 2
	end
	for _, entry in each(data.queue) do
		local catch, owed = read(entry)
		profile.power += owed * 2
		if catch then
			table.insert(profile.queue, catch)
		end
	end
	if not profile.pending then
		profile.pending = table.remove(profile.queue, 1)
	end
	profile.rolled = math.min(count(data.rolled) or profile.catches, profile.catches)

	profile.attachments = readKit(cfg, data.attachments)

	if next(unknown.owned) or next(unknown.seals) or next(unknown.seen) then
		profile.unknown = unknown
	end

	rules.recordOpened(cfg, profile)
	if ctx.daily then
		profile.daily = ctx.daily.read(cfg, data.daily)
	end

	local offline = cfg.offline
	-- a clock that went back, or a save without a time, counts as no time away
	local seconds = math.clamp(now - (amount(data.at) or now), 0, offline.hours * 3600)
	local earned = rules.farmGold(profile.residents) * seconds * offline.rate
	profile.gold += earned
	if seconds < offline.notice or earned < 1 then
		return profile, nil, nil
	end
	return profile, { seconds = seconds, gold = rules.spendable(earned) }, nil
end

return Save
