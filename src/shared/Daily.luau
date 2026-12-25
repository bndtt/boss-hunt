--!strict
-- The three small tasks of a day. Pure Luau: Config, Rules and the time are given. Only the server gives tasks, counts and
-- pays; the client reads names and pictures. With Config.daily.on false nothing here changes or answers anything, but
-- tasks from a day when it was on stay in the profile, so switching it off and on cannot pay a day twice.
local Daily = {}

export type Task = {
	id: string,
	species: string?, -- which creature or boss, for the tasks that name one
	have: number,
	need: number,
	reward: number,
	claimed: boolean,
}
export type Today = { day: number, tasks: { Task } }
export type Context = { cfg: any, rules: any }

local DAY = 86400
local LARGEST = 2 ^ 53

function Daily.isOn(cfg: any): boolean
	return cfg.daily ~= nil and cfg.daily.on == true
end

function Daily.day(cfg: any, now: number): number
	return math.floor((now - cfg.daily.hour * 3600) / DAY)
end

function Daily.task(cfg: any, id: any): any
	for _, task in cfg.daily.tasks do
		if task.id == id then
			return task
		end
	end
	return nil
end

-- 1234 becomes 1200: easier to read, and never more than was worked out.
local function round(value: number): number
	if value < 100 then
		return math.floor(value)
	end
	local unit = 10 ^ (math.floor(math.log10(value)) - 1)
	return math.floor(value / unit) * unit
end

-- Rolls that only depend on the player and the day, so a session that was never saved gives the same tasks again.
local function roller(key: any, day: number): () -> number
	local seed = 2166136261
	for _, byte in { string.byte(`{key}:{day}`, 1, -1) } do
		seed = bit32.bxor(seed, byte)
		-- times 16777619, in two halves to stay within a double
		seed = (seed % 65536 * 16777619 + bit32.lshift(seed // 65536 * 403 % 65536, 16)) % 4294967296
	end
	return function()
		seed = (seed * 1103515 + 12345) % 4294967296
		return seed / 4294967296
	end
end

-- The creatures (or bosses) this player has beaten and can beat now, weakest first.
local function beatable(ctx: Context, profile: any, bosses: boolean): { string }
	local list = {}
	for _, region in ctx.cfg.regions do
		for _, id in if bosses then { region.boss } else region.species do
			if
				profile.seals[id]
				and not ctx.rules.strikeRefusal(ctx.cfg, id, profile)
				and ctx.rules.hint(ctx.cfg, profile.power, profile.weapon, id, profile.attachments) ~= "no"
			then
				table.insert(list, id)
			end
		end
	end
	return list
end

-- How the task would be for this player today, or nil when they cannot do it yet.
local function make(ctx: Context, profile: any, task: any, random: () -> number): Task?
	local cfg, rules = ctx.cfg, ctx.rules
	local settings = cfg.daily
	local need, species = task.need, nil :: string?
	local income = rules.farmGold(profile.residents)
	if task.id == "species" or task.id == "boss" then
		local list = beatable(ctx, profile, task.id == "boss")
		if #list == 0 then
			return nil
		end
		-- one of the three strongest, so nobody in Lava is sent all the way back
		local first = math.max(1, #list - 2)
		species = list[first + math.floor(random() * (#list - first + 1))]
	elseif task.id == "farm" then
		if #profile.residents >= profile.slots then
			return nil
		end
	elseif task.id == "gold" then
		need = round(income * settings.goldSeconds)
	elseif task.id == "overkill" then
		local weakest = rules.species(cfg, cfg.regions[1].species[1])
		if rules.damage(cfg, profile.power, profile.weapon, "tap", profile.attachments, weakest.id) < weakest.hp * settings.overkill then
			return nil
		end
	elseif task.id == "world" then
		if #cfg.world.bosses == 0 or not profile.seals[cfg.regions[1].species[3]] then
			return nil
		end
	end
	if need < 1 then
		return nil
	end
	local floor = rules.strongestBeaten(cfg, profile.seals).gold * settings.floorSeconds
	return {
		id = task.id,
		species = species,
		have = 0,
		need = need,
		reward = round(math.max(income * settings.rewardSeconds, floor)),
		claimed = false,
	}
end

function Daily.draw(ctx: Context, profile: any, day: number, key: any): Today
	local random = roller(key, day)
	local pool = table.clone(ctx.cfg.daily.tasks)
	for index = #pool, 2, -1 do
		local other = math.floor(random() * index) + 1
		pool[index], pool[other] = pool[other], pool[index]
	end
	local tasks: { Task } = {}
	local groups: { [string]: boolean } = {}
	for _, task in pool do
		if #tasks >= ctx.cfg.daily.count then
			break
		elseif not groups[task.group] then
			local made = make(ctx, profile, task, random)
			if made then
				groups[task.group] = true
				table.insert(tasks, made)
			end
		end
	end
	return { day = day, tasks = tasks }
end

-- Gives the day's tasks when there are none for it yet. Call after loading and about once a second. Returns whether they
-- are new, and the gold paid for tasks of the day before that were done but never collected.
function Daily.today(ctx: Context, profile: any, now: number, key: any): (boolean, number)
	if not Daily.isOn(ctx.cfg) then
		return false, 0
	end
	local day = Daily.day(ctx.cfg, now)
	local before: Today? = profile.daily
	-- a server whose clock runs a little behind keeps the newer day; more than one day ahead is no clock difference
	if before and (before.day == day or before.day == day + 1) then
		return false, 0
	end
	local paid = 0
	if before then
		for _, task in before.tasks do
			if not task.claimed and task.have >= task.need then
				paid += task.reward
			end
		end
	end
	profile.gold += paid
	profile.daily = Daily.draw(ctx, profile, day, key)
	return true, paid
end

-- Adds to the tasks that ask for this. amounts: how much by task id.
local function add(ctx: Context, profile: any, amounts: { [string]: number }): boolean
	local today: Today? = profile.daily
	if not Daily.isOn(ctx.cfg) or not today then
		return false
	end
	local changed = false
	for _, task in today.tasks do
		local amount = amounts[task.id]
		if amount and amount > 0 and task.have < task.need then
			task.have = math.min(task.need, task.have + amount)
			changed = true
		end
	end
	return changed
end

local function timed(quality: string, amounts: { [string]: number })
	amounts.perfect = if quality == "perfect" then 1 else 0
	amounts.good = if quality ~= "tap" then 1 else 0
end

-- These three take what the server just decided, once each. All return whether a task moved.
function Daily.struck(ctx: Context, profile: any, result: any): boolean
	local amounts: { [string]: number } = {}
	timed(result.quality, amounts)
	if result.win then
		amounts.beat = 1
		amounts.gold = result.bonusGold
		amounts.overkill = if result.overkill >= ctx.cfg.daily.overkill then 1 else 0
		for _, task in if profile.daily then profile.daily.tasks else {} do
			if task.species and task.species == result.species then
				amounts[task.id] = 1
			end
		end
	end
	return add(ctx, profile, amounts)
end

-- Counts as help from the strike that would earn the boss's soul, whether or not it falls in time.
function Daily.worldStruck(ctx: Context, profile: any, result: any): boolean
	local amounts: { [string]: number } = {}
	timed(result.quality, amounts)
	amounts.world = if result.yours >= ctx.cfg.world.minStrikes then 1 else 0
	return add(ctx, profile, amounts)
end

-- Souls count when their owner has chosen, not when they are won: the HUD must not tell what is inside before it is open.
function Daily.chose(ctx: Context, profile: any, catch: any, mode: string): boolean
	local amounts: { [string]: number } = { [mode] = 1 }
	for _, task in ctx.cfg.daily.tasks do
		if task.rarity and catch.rarity >= task.rarity then
			amounts[task.id] = 1
		end
	end
	return add(ctx, profile, amounts)
end

-- What the farm brought in while its owner is here. Never offline gold or rewards.
function Daily.earned(ctx: Context, profile: any, gold: number): boolean
	return add(ctx, profile, { gold = gold })
end

-- (true, gold) or (false, reason): "gone" when it has been collected already.
function Daily.claim(ctx: Context, profile: any, id: any): (boolean, any)
	local today: Today? = profile.daily
	if not Daily.isOn(ctx.cfg) or not today or type(id) ~= "string" then
		return false, "bad"
	end
	for _, task in today.tasks do
		if task.id == id then
			if task.claimed then
				return false, "gone"
			elseif task.have < task.need then
				return false, "bad"
			end
			task.claimed = true
			profile.gold += task.reward
			return true, task.reward
		end
	end
	return false, "bad"
end

-- For the State; nil while switched off. Copies, like everything a client gets.
function Daily.view(ctx: Context, profile: any): { Task }?
	if not Daily.isOn(ctx.cfg) or not profile.daily then
		return nil
	end
	local list = {}
	for _, task in profile.daily.tasks do
		local copy = table.clone(task)
		copy.have = math.floor(copy.have + 1e-6)
		table.insert(list, copy)
	end
	return list
end

-- Whether gold trickling in still moves a task, so the once-a-second State has to carry them.
function Daily.isEarning(ctx: Context, profile: any): boolean
	if Daily.isOn(ctx.cfg) and profile.daily then
		for _, task in profile.daily.tasks do
			if task.id == "gold" and task.have < task.need then
				return true
			end
		end
	end
	return false
end

-- For Save: { day, { { id, have, need, reward, 1 when claimed, species? }, ... } }
function Daily.pack(today: Today?): any
	if not today then
		return nil
	end
	local tasks = {}
	for _, task in today.tasks do
		table.insert(tasks, { task.id, task.have, task.need, task.reward, if task.claimed then 1 else 0, task.species } :: { any })
	end
	return { today.day, tasks }
end

local function amount(value: any): number?
	if type(value) ~= "number" or value ~= value or value < 0 or value > LARGEST then
		return nil
	end
	return value
end

-- nil for anything that is no day of tasks; a single broken or removed task is left out.
function Daily.read(cfg: any, stored: any): Today?
	if type(stored) ~= "table" then
		return nil
	end
	local day = amount(stored[1])
	if not day or day % 1 ~= 0 or type(stored[2]) ~= "table" or not cfg.daily then
		return nil
	end
	local tasks: { Task } = {}
	local seen: { [string]: boolean } = {}
	for _, entry in stored[2] do
		if #tasks >= cfg.daily.count then
			break
		elseif type(entry) == "table" then
			local id, species = entry[1], entry[6]
			local have, need, reward = amount(entry[2]), amount(entry[3]), amount(entry[4])
			local place = Daily.task(cfg, id)
			local known = species == nil
			for _, region in cfg.regions do
				known = known or species == region.boss or table.find(region.species, species) ~= nil
			end
			if place and known and not seen[id] and have and need and need >= 1 and reward then
				seen[id] = true
				table.insert(tasks, {
					id = id,
					species = species,
					have = math.min(have, need),
					need = need,
					reward = reward,
					claimed = entry[5] == 1,
				})
			end
		end
	end
	return if #tasks > 0 then { day = day, tasks = tasks } else nil
end

return Daily
