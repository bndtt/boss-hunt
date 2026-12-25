--!strict
-- What Artemis sees on the Creator Hub: how far a first session gets, where gold comes from and goes, and progress.
-- Pure Luau with the service handed in (nil keeps everything silent), so nothing here can fail the game.
-- Roblox allows a server 120 + 20 x players requests a minute; this stays inside the players' share of it.
local Analytics = {}

export type Options = {
	-- AnalyticsService, or nil for silence
	service: any?,
	source: any?,
	sink: any?,
	now: () -> number,
	players: () -> number,
}

-- Roblox completes every step below the one it receives, so these are in the order they really happen.
Analytics.steps = {
	{ id = "joined", name = "Joined" },
	{ id = "strike", name = "First strike" },
	{ id = "soul", name = "First soul" },
	{ id = "choice", name = "First choice" },
	{ id = "species", name = "Second species" },
	{ id = "weapon", name = "First weapon bought" },
	{ id = "boss1", name = "Forest King" },
	{ id = "boss2", name = "Sand Colossus" },
	{ id = "boss3", name = "Volcano Dragon" },
}

local MINUTE = 60
local PER_PLAYER = 20
-- waiting events beyond this are dropped, oldest first
local LONGEST_QUEUE = 300
local CURRENCY = "Gold"

type Visitor = { done: { [string]: boolean }, earned: { [string]: number }, gold: number, catches: number }
type Event = { player: any, method: string, arguments: { any }, count: number }

local stepNumber: { [string]: number } = {}
for number, step in Analytics.steps do
	stepNumber[step.id] = number
end

local function bossStep(cfg: any, speciesId: string): string?
	for index, region in cfg.regions do
		if region.boss == speciesId then
			return `boss{index}`
		end
	end
	return nil
end

function Analytics.new(options: Options)
	local analytics = {}
	local visitors: { [any]: Visitor } = {}
	local queue: { Event } = {}
	local windowStart, sentInWindow = -math.huge, 0

	local function pump()
		local now = options.now()
		if now - windowStart >= MINUTE then
			windowStart, sentInWindow = now, 0
		end
		local room = PER_PLAYER * math.max(1, options.players()) - sentInWindow
		local sending = math.min(room, #queue)
		if sending <= 0 then
			return
		end
		local batch = table.move(queue, 1, sending, 1, {})
		queue = table.move(queue, sending + 1, #queue, 1, {})
		sentInWindow += sending
		for _, event in batch do
			pcall(function()
				local service = options.service
				service[event.method](service, event.player, table.unpack(event.arguments, 1, event.count))
			end)
		end
	end

	local function send(player: any, method: string, ...: any)
		if not options.service then
			return
		end
		if #queue >= LONGEST_QUEUE then
			table.remove(queue, 1)
		end
		table.insert(queue, { player = player, method = method, arguments = { ... }, count = select("#", ...) })
		pump()
	end

	local function economy(player: any, flow: any, amount: number, balance: number, kind: string, item: string)
		send(player, "LogEconomyEvent", flow, CURRENCY, amount, math.max(0, math.floor(balance)), kind, item)
	end

	-- a step is sent once per session; Roblox itself counts only the first ever
	local function step(player: any, visitor: Visitor, id: string)
		local number = stepNumber[id]
		if number and not visitor.done[id] then
			visitor.done[id] = true
			send(player, "LogOnboardingFunnelStepEvent", number, Analytics.steps[number].name)
		end
	end

	-- Sends the whole coins and keeps the rest for next time.
	local function settle(player: any, visitor: Visitor)
		for item, amount in visitor.earned do
			local whole = math.floor(amount)
			if whole > 0 then
				visitor.earned[item] = amount - whole
				economy(player, options.source, whole, visitor.gold, "Gameplay", item)
			end
		end
	end

	-- The profile tells which steps an earlier session has already been through.
	function analytics.join(player: any, cfg: any, profile: any, offlineGold: number)
		local done: { [string]: boolean } = {}
		local species = 0
		for id in profile.seals do
			species += 1
			local boss = bossStep(cfg, id)
			if boss then
				done[boss] = true
			end
		end
		if profile.catches > 0 then
			done.joined, done.strike, done.soul = true, true, true
			done.choice = profile.catches > 1 or profile.pending == nil
		end
		done.species = species > 1
		for _, weapon in cfg.weapons do
			if (weapon.price or 0) > 0 and profile.owned[weapon.id] then
				done.weapon = true
			end
		end
		local visitor: Visitor = { done = done, earned = {}, gold = profile.gold, catches = 0 }
		visitors[player] = visitor
		step(player, visitor, "joined")
		if offlineGold >= 1 then
			economy(player, options.source, math.floor(offlineGold), profile.gold, "TimedReward", "Offline")
		end
	end

	-- item is "Farm" or "Overkill". Only added up here: flush sends the sum.
	function analytics.earned(player: any, item: string, amount: number, balance: number)
		local visitor = visitors[player]
		if visitor and amount > 0 then
			visitor.earned[item] = (visitor.earned[item] or 0) + amount
			visitor.gold = balance
		end
	end

	-- After every strike the server accepted, with the profile as the strike left it.
	function analytics.struck(player: any, cfg: any, profile: any, result: any)
		local visitor = visitors[player]
		if not visitor then
			return
		end
		step(player, visitor, "strike")
		if not result.win then
			return
		end
		visitor.catches += 1
		step(player, visitor, "soul")
		analytics.earned(player, "Overkill", result.bonusGold, profile.gold)
		local first = next(profile.seals)
		if first and next(profile.seals, first) then
			step(player, visitor, "species")
		end
		if result.firstKing then
			step(player, visitor, bossStep(cfg, result.species) or "")
			-- how strong players are when they get there
			send(player, "LogCustomEvent", "BossBeaten", profile.power, { CustomField01 = result.species })
		end
	end

	function analytics.chose(player: any)
		local visitor = visitors[player]
		if visitor then
			step(player, visitor, "choice")
		end
	end

	-- item is the weapon's id, or "Slot" and its number.
	function analytics.spent(player: any, item: string, price: number, balance: number, isWeapon: boolean)
		local visitor = visitors[player]
		if not visitor or price <= 0 then
			return
		end
		visitor.gold = balance
		economy(player, options.sink, price, balance, "Shop", item)
		if isWeapon then
			step(player, visitor, "weapon")
		end
	end

	-- Call once a minute.
	function analytics.flush()
		for player, visitor in visitors do
			settle(player, visitor)
		end
		pump()
	end

	function analytics.leave(player: any)
		local visitor = visitors[player]
		if not visitor then
			return
		end
		settle(player, visitor)
		if visitor.catches > 0 then
			send(player, "LogCustomEvent", "SoulsInSession", visitor.catches)
		end
		visitors[player] = nil
	end

	return analytics
end

return Analytics
