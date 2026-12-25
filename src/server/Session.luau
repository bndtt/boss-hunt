--!strict
-- One player's session state and every change that can happen to it. No Roblox globals, so it is testable
-- outside Studio. ctx = { cfg = Config, rules = Rules, random = () -> number }, and attachments = Attachments for a game
-- that has them.
local Session = {}

export type Context = { cfg: any, rules: any, random: () -> number, attachments: any? }
export type Profile = {
	power: number,
	gold: number,
	weapon: string,
	owned: { [string]: boolean },
	slots: number,
	residents: { any },
	pending: any?,
	-- world-boss souls earned while another soul was still waiting to be chosen, oldest first
	queue: { any },
	seen: { [string]: boolean },
	catches: number,
	-- catches whose rarity and size were rolled here; a rare spawn's were announced, so it does not count
	rolled: number,
	seals: { [string]: boolean },
	-- what a save held that this version does not know, kept for the version that does. Set by Save.unpack
	unknown: { owned: { [string]: boolean }, seals: { [string]: boolean }, seen: { [string]: string } }?,
	-- regions that have let this player in once; a later, higher power number never shuts them again
	opened: { [string]: boolean },
	-- today's tasks (shared/Daily), nil while they have never been switched on
	daily: any?,
	-- an Attachments.Kit, from the first one bought on
	attachments: any?,
}

-- A strike at the rare spawn: the id the client sent, the one the server has on the road, and who strikes. The rare
-- itself remembers who has beaten it, so leaving and coming back does not bring it back.
export type Attempt = { id: any, rare: any, now: number, player: any }

function Session.new(ctx: Context): Profile
	local start = ctx.cfg.start
	local profile: Profile = {
		power = start.power,
		gold = start.gold,
		weapon = start.weapon,
		owned = { [start.weapon] = true },
		slots = start.slots,
		residents = {},
		pending = nil,
		queue = {},
		seen = {},
		catches = 0,
		rolled = 0,
		seals = {},
		opened = {},
	}
	ctx.rules.recordOpened(ctx.cfg, profile)
	return profile
end

-- Call before anything that changes the farm, so elapsed time is paid at the rate that applied to it.
function Session.accrue(ctx: Context, profile: Profile, seconds: number)
	if seconds > 0 then
		profile.gold += ctx.rules.farmGold(profile.residents) * seconds
	end
end

local function findResident(profile: Profile, residentId: any): number?
	for index, resident in profile.residents do
		if resident.id == residentId then
			return index
		end
	end
	return nil
end

function Session.strike(
	ctx: Context,
	profile: Profile,
	speciesId: any,
	heldSeconds: any,
	attempt: Attempt?
): (boolean, any)
	local cfg, rules = ctx.cfg, ctx.rules
	local species = if type(speciesId) == "string" then rules.species(cfg, speciesId) else nil
	-- the self comparison rejects NaN
	if not species or type(heldSeconds) ~= "number" or heldSeconds ~= heldSeconds or heldSeconds < 0 then
		return false, "bad"
	end
	rules.recordOpened(cfg, profile)
	local refusal = rules.strikeRefusal(cfg, speciesId, profile)
	if refusal then
		return false, refusal
	end
	if profile.pending then
		return false, "pending"
	end
	if attempt then
		refusal = rules.rareRefusal(cfg, attempt.rare, attempt.id, speciesId, attempt.now, attempt.player)
		if refusal then
			return false, refusal
		end
	end

	local quality = rules.quality(cfg, heldSeconds)
	local damage = rules.damage(cfg, profile.power, profile.weapon, quality, profile.attachments, speciesId)
	local win = rules.isWin(damage, species.hp)
	local extra = if ctx.attachments
		then ctx.attachments.settle(cfg, rules, profile, speciesId, quality, damage)
		else nil
	if extra and extra.saved then
		damage, win = species.hp, true
	end
	local result = {
		win = win,
		species = speciesId,
		weapon = profile.weapon,
		quality = quality,
		damage = damage,
		hp = species.hp,
		shortfall = rules.shortfall(damage, species.hp),
		overkill = damage / species.hp,
		bonusGold = 0,
		firstKing = false,
		firstWin = false,
		reward = nil :: string?,
		catch = nil :: any,
		-- the attachments that made something of this hit, and whether one of them struck a second time
		fired = if extra and #extra.fired > 0 then extra.fired else nil,
		second = if extra and extra.saved then true else nil,
	}
	if not win then
		return true, result
	end

	profile.catches += 1
	local id = tostring(profile.catches)
	local catch
	if attempt then
		catch = rules.makeCatch(cfg, id, speciesId, attempt.rare.rarity, attempt.rare.size)
		attempt.rare.beatenBy[attempt.player] = true
	else
		profile.rolled += 1
		catch = rules.rollCatch(cfg, id, speciesId, profile.rolled, ctx.random)
	end
	profile.pending = catch
	local region = rules.place(cfg, speciesId)
	local firstWin = not profile.seals[speciesId]
	local firstKing = region.boss == speciesId and firstWin
	profile.seals[speciesId] = true
	rules.recordOpened(cfg, profile)
	profile.seen[rules.seenKey(speciesId, catch.rarity, catch.size)] = true
	result.catch = table.clone(catch)

	result.bonusGold = rules.bonusGold(cfg, speciesId, damage) + (if extra then extra.gold else 0)
	profile.gold += result.bonusGold

	if firstWin then
		result.firstWin = true
		-- a resident world boss is worth more the further its owner has come
		for index, resident in profile.residents do
			if rules.worldBoss(cfg, resident.species) then
				profile.residents[index] =
					rules.makeWorldCatch(cfg, resident.id, resident.species, resident.rarity, profile.seals)
			end
		end
	end
	if firstKing then
		result.firstKing = true
		if region.reward then
			profile.owned[region.reward] = true
			result.reward = region.reward
		end
	end
	return true, result
end

-- The soul of a fallen world boss. Its rarity is rolled at the normal odds and never uses up the guarantee.
function Session.earnWorld(ctx: Context, profile: Profile, bossId: string): any
	local rules = ctx.rules
	profile.catches += 1
	local rarity = rules.rollRarity(ctx.cfg, ctx.random)
	local catch = rules.makeWorldCatch(ctx.cfg, tostring(profile.catches), bossId, rarity, profile.seals)
	profile.seen[rules.seenKey(bossId, catch.rarity, catch.size)] = true
	if profile.pending then
		table.insert(profile.queue, catch)
	else
		profile.pending = catch
	end
	return catch
end

function Session.choose(ctx: Context, profile: Profile, catchId: any, mode: any, replaceId: any): (boolean, string?)
	local catch = profile.pending
	if not catch or catch.id ~= catchId then
		return false, "bad"
	end

	if mode == "absorb" then
		profile.power += catch.absorb
	elseif mode == "farm" then
		local room = ctx.rules.makeRoom(ctx.cfg, profile.residents, profile.slots, catch.species)
		if not room then
			table.insert(profile.residents, catch)
		else
			local twin = room[1].species == catch.species and ctx.rules.worldBoss(ctx.cfg, catch.species) ~= nil
			if twin and replaceId ~= room[1].id then
				return false, "one"
			elseif replaceId == nil then
				return false, "full"
			end
			local index = findResident(profile, replaceId)
			if not index then
				return false, "bad"
			end
			-- the replaced resident is retired, so it pays out like any retirement
			profile.power += profile.residents[index].retire
			profile.residents[index] = catch
		end
	else
		return false, "bad"
	end

	profile.pending = table.remove(profile.queue, 1)
	ctx.rules.recordOpened(ctx.cfg, profile)
	return true, nil
end

function Session.retire(ctx: Context, profile: Profile, residentId: any): (boolean, string?)
	local index = findResident(profile, residentId)
	if not index then
		return false, "bad"
	end
	local resident = table.remove(profile.residents, index) :: any
	profile.power += resident.retire
	ctx.rules.recordOpened(ctx.cfg, profile)
	return true, nil
end

function Session.buy(ctx: Context, profile: Profile, kind: any, id: any): (boolean, string?)
	local cfg, rules = ctx.cfg, ctx.rules
	if kind == "weapon" then
		local price = if type(id) == "string" then rules.weaponPrice(cfg, id) else nil
		if profile.owned[id] then
			return false, "owned"
		elseif not price then
			return false, "bad"
		elseif not rules.weaponSold(cfg, id, profile) then
			return false, "sealed"
		elseif rules.spendable(profile.gold) < price then
			return false, "poor"
		end
		profile.gold -= price
		profile.owned[id] = true
		profile.weapon = id
		return true, nil
	elseif kind == "slot" then
		local price = rules.slotPrice(cfg, profile.slots)
		if not price then
			return false, "full"
		elseif rules.spendable(profile.gold) < price then
			return false, "poor"
		end
		profile.gold -= price
		profile.slots += 1
		return true, nil
	elseif kind == "attachment" and ctx.attachments then
		return ctx.attachments.buy(cfg, rules, profile, id)
	end
	return false, "bad"
end

-- id nil takes out what is in that socket.
function Session.fit(ctx: Context, profile: Profile, weaponId: any, socket: any, id: any): (boolean, string?)
	if not ctx.attachments then
		return false, "bad"
	end
	return ctx.attachments.fit(ctx.cfg, profile, weaponId, socket, id)
end

function Session.equip(ctx: Context, profile: Profile, weaponId: any): (boolean, string?)
	if type(weaponId) ~= "string" or not profile.owned[weaponId] then
		return false, "bad"
	end
	profile.weapon = weaponId
	return true, nil
end

-- The State shape the client receives. Copies, so the client can never share a table with the server.
function Session.snapshot(ctx: Context, profile: Profile): any
	local residents = {}
	for _, resident in profile.residents do
		table.insert(residents, table.clone(resident))
	end
	return {
		power = profile.power,
		gold = ctx.rules.spendable(profile.gold),
		goldPerSec = ctx.rules.farmGold(profile.residents),
		weapon = profile.weapon,
		owned = table.clone(profile.owned),
		slots = profile.slots,
		residents = residents,
		pending = if profile.pending then table.clone(profile.pending) else nil,
		seen = table.clone(profile.seen),
		catches = profile.catches,
		seals = table.clone(profile.seals),
		opened = table.clone(profile.opened),
		attachments = if ctx.attachments and ctx.attachments.on(ctx.cfg)
			then ctx.attachments.copy(profile.attachments)
			else nil,
	}
end

-- The State of a second in which nothing but gold came in. partial tells the client to keep the rest of what it has.
function Session.tick(ctx: Context, profile: Profile): any
	return {
		partial = true,
		gold = ctx.rules.spendable(profile.gold),
		goldPerSec = ctx.rules.farmGold(profile.residents),
	}
end

return Session
