-- tools/bin/luau tests/daily.luau
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Daily = require("../src/shared/Daily")
local Session = require("../src/server/Session")
local Save = require("../src/server/Save")

local passed, failed = 0, 0

local function test(name: string, body: () -> ())
	local ok, problem = pcall(body)
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {name}: {problem}`)
	end
end

local function equal(actual: any, expected: any, label: string?)
	if actual ~= expected then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

local function copy(value: any): any
	if type(value) ~= "table" then
		return value
	end
	local result = {}
	for key, child in value do
		result[key] = copy(child)
	end
	return result
end

-- one line for a table, whatever the order of its keys
local function text(value: any): string
	if type(value) ~= "table" then
		return tostring(value)
	end
	local parts = {}
	for key, child in value do
		table.insert(parts, `{key}={text(child)}`)
	end
	table.sort(parts)
	return `\{{table.concat(parts, ",")}\}`
end

local DAY = 86400
-- just after a day began
local NOW = 20000 * DAY + Config.daily.hour * 3600 + 60

local function context(on: boolean, random: (() -> number)?): any
	local cfg = copy(Config)
	cfg.daily.on = on
	return { cfg = cfg, rules = Rules, session = Session, daily = Daily, random = random or function()
		return 0
	end }
end

local function only(ctx: any, ...: string)
	local kept = {}
	for _, id in { ... } do
		table.insert(kept, Daily.task(ctx.cfg, id))
	end
	ctx.cfg.daily.tasks = kept
end

-- Someone who has beaten the first so many creatures of the road, bosses included.
local function reached(ctx: any, count: number, power: number): any
	local profile = Session.new(ctx)
	profile.power = power
	for index = 1, count do
		profile.seals[ctx.cfg.species[index].id] = true
	end
	Rules.recordOpened(ctx.cfg, profile)
	return profile
end

local function find(profile: any, id: string): any
	for _, task in profile.daily.tasks do
		if task.id == id then
			return task
		end
	end
	return nil
end

local function strike(ctx: any, profile: any, species: string, held: number): any
	local ok, result = Session.strike(ctx, profile, species, held)
	assert(ok, tostring(result))
	Daily.struck(ctx, profile, result)
	return result
end

local function choose(ctx: any, profile: any, mode: string)
	local catch = profile.pending
	assert(Session.choose(ctx, profile, catch.id, mode))
	Daily.chose(ctx, profile, catch, mode)
end

test("switched off in Config", function()
	equal(Config.daily.on, false)
end)

test("off: nothing is given, counted, shown or paid, and the save is the same byte for byte", function()
	local ctx = context(false)
	local bare = { cfg = Config, rules = Rules, session = Session, random = ctx.random }
	local a, b = Session.new(ctx), Session.new(bare)
	local new, paid = Daily.today(ctx, a, NOW, 1)
	equal(new, false)
	equal(paid, 0)
	for _ = 1, 6 do
		strike(ctx, a, "JellySpirit", 0.6)
		choose(ctx, a, "absorb")
		assert(Session.strike(bare, b, "JellySpirit", 0.6))
		assert(Session.choose(bare, b, b.pending.id, "absorb"))
	end
	equal(Daily.earned(ctx, a, 100), false)
	equal(Daily.worldStruck(ctx, a, { quality = "perfect", yours = 3 }), false)
	equal(Daily.isEarning(ctx, a), false)
	equal(Daily.view(ctx, a), nil)
	equal(a.daily, nil)
	local ok, reason = Daily.claim(ctx, a, "beat")
	equal(ok, false)
	equal(reason, "bad")
	equal(text(Save.pack(ctx, a, NOW)), text(Save.pack(bare, b, NOW)))
	equal(Save.pack(ctx, a, NOW).version, 1)
	equal(text(Save.unpack(ctx, Save.pack(ctx, a, NOW), NOW)), text(Save.unpack(bare, Save.pack(bare, b, NOW), NOW)))
end)

test("a new player gets three different tasks that can all be done now", function()
	local ctx = context(true)
	for key = 1, 2000 do
		local profile = Session.new(ctx)
		equal(Daily.today(ctx, profile, NOW, key), true)
		equal(#profile.daily.tasks, 3)
		local groups = {}
		for _, task in profile.daily.tasks do
			local group = Daily.task(ctx.cfg, task.id).group
			assert(not groups[group], "two of one group")
			groups[group] = true
			for _, id in { "species", "boss", "gold", "overkill", "world" } do
				assert(task.id ~= id, `a new player got {id}`)
			end
			equal(task.reward, 50)
		end
	end
end)

test("everyone along the road gets three different ones, never one they cannot do", function()
	local ctx = context(true)
	local times = {}
	-- power that just reaches each creature with a tap, as when they first beat it
	for count = 1, #ctx.cfg.species do
		for key = 1, 300 do
			local profile = reached(ctx, count, math.max(100, ctx.cfg.species[count].hp / 10))
			profile.weapon = "StormRing"
			if key % 2 == 0 then
				for index = 1, profile.slots do
					table.insert(profile.residents, Rules.makeCatch(ctx.cfg, tostring(index), ctx.cfg.species[count].id, 1, 1))
				end
			end
			Daily.today(ctx, profile, NOW, key)
			equal(#profile.daily.tasks, 3, `{count} {key}`)
			local groups = {}
			for _, task in profile.daily.tasks do
				local entry = Daily.task(ctx.cfg, task.id)
				assert(not groups[entry.group], "two of one group")
				groups[entry.group] = true
				times[task.id] = (times[task.id] or 0) + 1
				assert(task.need >= 1 and task.reward >= 50)
				if task.species then
					assert(profile.seals[task.species] and not Rules.strikeRefusal(ctx.cfg, task.species, profile))
					assert(Rules.hint(ctx.cfg, profile.power, profile.weapon, task.species) ~= "no", "too strong")
				end
				if task.id == "farm" then
					assert(#profile.residents < profile.slots, "a full farm was asked to take one in")
				elseif task.id == "gold" then
					local seconds = task.need / Rules.farmGold(profile.residents)
					assert(seconds > 250 and seconds <= 300, `gold takes {seconds} s`)
				end
			end
		end
	end
	for _, task in ctx.cfg.daily.tasks do
		assert((times[task.id] or 0) > 100, `{task.id} is hardly ever given: {times[task.id]}`)
	end
end)

test("the days differ, and every task gets its turn", function()
	local ctx = context(true)
	local kinds, lists = {}, {}
	for day = 0, 59 do
		local profile = Session.new(ctx)
		Daily.today(ctx, profile, NOW + day * DAY, 77)
		local ids = {}
		for _, task in profile.daily.tasks do
			kinds[task.id] = true
			table.insert(ids, task.id)
		end
		table.sort(ids)
		lists[table.concat(ids, " ")] = true
	end
	for _, id in { "beat", "perfect", "good", "uncommon", "rare", "absorb", "farm" } do
		assert(kinds[id], `{id} never came in 60 days`)
	end
	local count = 0
	for _ in lists do
		count += 1
	end
	assert(count >= 8, `only {count} different days`)
end)

test("rejoining keeps the tasks and what was done, also in a stored save", function()
	local ctx = context(true)
	local profile = reached(ctx, 8, 5e6)
	Daily.today(ctx, profile, NOW, 5)
	profile.daily.tasks[1].have = 1
	local before = text(profile.daily)
	local back = Save.unpack(ctx, Save.pack(ctx, profile, NOW + 10), NOW + 500)
	equal(text(back.daily), before)
	equal(Daily.today(ctx, back, NOW + 500, 5), false)
	equal(text(back.daily), before)
end)

test("a session that was lost before saving gives the same tasks again", function()
	local ctx = context(true)
	local a, b = reached(ctx, 8, 5e6), reached(ctx, 8, 5e6)
	Daily.today(ctx, a, NOW, 5)
	Daily.today(ctx, b, NOW + 3600, 5)
	equal(text(a.daily), text(b.daily))
end)

test("the day turns at the set hour, also while playing, and replaces an unfinished one", function()
	local ctx = context(true)
	local profile = reached(ctx, 8, 5e6)
	local ends = 20001 * DAY + ctx.cfg.daily.hour * 3600
	Daily.today(ctx, profile, NOW, 5)
	for _, task in profile.daily.tasks do
		task.have = task.need * 0.9
	end
	local gold = profile.gold
	equal(Daily.today(ctx, profile, ends - 1, 5), false)
	local new, paid = Daily.today(ctx, profile, ends, 5)
	equal(new, true)
	equal(paid, 0)
	equal(profile.gold, gold)
	for _, task in profile.daily.tasks do
		equal(task.have, 0)
		equal(task.claimed, false)
	end
	equal(Daily.today(ctx, profile, ends + 1, 5), false)
end)

test("missing a week costs nothing and gives one ordinary day", function()
	local ctx = context(true)
	local a, b = reached(ctx, 8, 5e6), reached(ctx, 8, 5e6)
	Daily.today(ctx, a, NOW, 5)
	Daily.today(ctx, a, NOW + 7 * DAY, 5)
	Daily.today(ctx, b, NOW + 7 * DAY, 5)
	equal(text(a.daily), text(b.daily))
	equal(a.gold, b.gold)
end)

test("done but not collected is paid when the day turns, once", function()
	local ctx = context(true)
	local profile = reached(ctx, 8, 5e6)
	Daily.today(ctx, profile, NOW, 5)
	local tasks = profile.daily.tasks
	tasks[1].have, tasks[2].have = tasks[1].need, tasks[2].need
	assert(Daily.claim(ctx, profile, tasks[1].id))
	local gold = profile.gold
	local _, paid = Daily.today(ctx, profile, NOW + DAY, 5)
	equal(paid, tasks[2].reward)
	equal(profile.gold, gold + paid)
	local _, again = Daily.today(ctx, profile, NOW + DAY + 1, 5)
	equal(again, 0)
end)

test("a server whose clock runs behind does not bring the old day back", function()
	local ctx = context(true)
	local profile = reached(ctx, 8, 5e6)
	Daily.today(ctx, profile, NOW + DAY, 5)
	local before = text(profile.daily)
	equal(Daily.today(ctx, profile, NOW + DAY - 120, 5), false)
	equal(text(profile.daily), before)
	equal(Daily.today(ctx, profile, NOW + DAY, 5), false)
	-- a day from far ahead is a broken save, and must not switch the tasks off for years
	profile.daily.day += 5000
	equal(Daily.today(ctx, profile, NOW + DAY, 5), true)
end)

test("strikes count once each, and only what the server saw", function()
	local ctx = context(true)
	only(ctx, "beat", "perfect", "overkill")
	local profile = reached(ctx, 3, 300)
	Daily.today(ctx, profile, NOW, 5)
	strike(ctx, profile, "JellySpirit", 0.6)
	equal(find(profile, "beat").have, 1)
	equal(find(profile, "perfect").have, 1)
	equal(find(profile, "overkill").have, 1)
	-- a refused strike never reaches the tasks
	equal(Session.strike(ctx, profile, "JellySpirit", 0.6), false)
	choose(ctx, profile, "absorb")
	-- a loss still was a perfect hit
	strike(ctx, profile, "BambooBear", 0.6)
	equal(find(profile, "beat").have, 1)
	equal(find(profile, "perfect").have, 2)
	for _ = 1, 9 do
		strike(ctx, profile, "JellySpirit", 0)
		choose(ctx, profile, "absorb")
	end
	equal(find(profile, "beat").have, 5, "never past what is asked")
	equal(find(profile, "perfect").have, 2)
end)

test("the named creature counts, another does not", function()
	local ctx = context(true)
	only(ctx, "species")
	local profile = reached(ctx, 3, 1e6)
	Daily.today(ctx, profile, NOW, 5)
	local task = profile.daily.tasks[1]
	local other = if task.species == "WildBoar" then "MoonWolf" else "WildBoar"
	strike(ctx, profile, other, 0)
	choose(ctx, profile, "absorb")
	equal(task.have, 0)
	strike(ctx, profile, task.species, 0)
	equal(task.have, 1)
end)

test("souls count when chosen, so the reveal is not given away", function()
	-- Epic, then Normal ones
	local first = true
	local ctx = context(true, function()
		if first then
			first = false
			return 0.96
		end
		return 0
	end)
	only(ctx, "rare", "absorb")
	local profile = Session.new(ctx)
	Daily.today(ctx, profile, NOW, 5)
	strike(ctx, profile, "JellySpirit", 0)
	equal(profile.pending.rarity, 4)
	equal(find(profile, "rare").have, 0)
	choose(ctx, profile, "absorb")
	equal(find(profile, "rare").have, 1)
	equal(find(profile, "absorb").have, 1)
	strike(ctx, profile, "JellySpirit", 0)
	choose(ctx, profile, "farm")
	equal(find(profile, "absorb").have, 1)
end)

test("the gold task counts farm and bonus gold, not rewards or time away", function()
	local ctx = context(true)
	only(ctx, "gold", "beat")
	local profile = reached(ctx, 3, 1e6)
	table.insert(profile.residents, Rules.makeCatch(ctx.cfg, "9", "MoonWolf", 1, 1))
	Daily.today(ctx, profile, NOW, 5)
	local task = find(profile, "gold")
	equal(task.need, 900)
	equal(Daily.isEarning(ctx, profile), true)
	local back = Save.unpack(ctx, Save.pack(ctx, profile, NOW), NOW + 3600)
	assert(back.gold > profile.gold, "away gold was paid")
	equal(find(back, "gold").have, 0)
	Daily.earned(ctx, profile, 3.4)
	equal(Daily.view(ctx, profile)[1].have + Daily.view(ctx, profile)[2].have, 3)
	find(profile, "beat").have = 5
	assert(Daily.claim(ctx, profile, "beat"))
	equal(task.have, 3.4)
	Daily.earned(ctx, profile, 1e9)
	equal(task.have, 900)
	equal(Daily.isEarning(ctx, profile), false)
end)

test("the world boss counts from the strike that earns its soul", function()
	local ctx = context(true)
	only(ctx, "world")
	local profile = reached(ctx, 3, 1000)
	Daily.today(ctx, profile, NOW, 5)
	Daily.worldStruck(ctx, profile, { quality = "tap", yours = 1 })
	Daily.worldStruck(ctx, profile, { quality = "tap", yours = 2 })
	equal(find(profile, "world").have, 0)
	Daily.worldStruck(ctx, profile, { quality = "tap", yours = 3 })
	equal(find(profile, "world").have, 1)
end)

test("collected once, and only when done", function()
	local ctx = context(true)
	local profile = reached(ctx, 3, 1000)
	Daily.today(ctx, profile, NOW, 5)
	local task = profile.daily.tasks[1]
	local gold = profile.gold
	local function refused(id: any, reason: string)
		local ok, why = Daily.claim(ctx, profile, id)
		equal(ok, false)
		equal(why, reason)
		equal(profile.gold, gold)
	end
	refused(task.id, "bad")
	task.have = task.need
	for _, id in { "nothing", 5, 0 / 0, {}, false } :: { any } do
		refused(id, "bad")
	end
	refused(nil, "bad")
	local ok, value = Daily.claim(ctx, profile, task.id)
	equal(ok, true)
	equal(value, task.reward)
	gold += task.reward
	refused(task.id, "gone")
	-- and not again after coming back
	local back = Save.unpack(ctx, Save.pack(ctx, profile, NOW), NOW)
	local _, why = Daily.claim(ctx, back, task.id)
	equal(why, "gone")
end)

test("switched off in between, a day cannot be paid twice", function()
	local ctx = context(true)
	local profile = reached(ctx, 3, 1000)
	Daily.today(ctx, profile, NOW, 5)
	local task = profile.daily.tasks[1]
	task.have = task.need
	assert(Daily.claim(ctx, profile, task.id))
	ctx.cfg.daily.on = false
	equal(Daily.view(ctx, profile), nil)
	local back = Save.unpack(ctx, Save.pack(ctx, profile, NOW), NOW)
	ctx.cfg.daily.on = true
	equal(Daily.today(ctx, back, NOW, 5), false)
	local _, why = Daily.claim(ctx, back, task.id)
	equal(why, "gone")
end)

test("what a client gets cannot change the server's", function()
	local ctx = context(true)
	local profile = reached(ctx, 3, 1000)
	Daily.today(ctx, profile, NOW, 5)
	Daily.view(ctx, profile)[1].have = 99
	equal(profile.daily.tasks[1].have, 0)
end)

test("broken stored tasks never error, and the good ones stay", function()
	local ctx = context(true)
	local good = { "beat", 2, 5, 50, 0 }
	for _, bad in
		{ 5, "x", true, {}, { 20000 }, { "a", {} }, { 0 / 0, { good } }, { 1.5, { good } }, { 20000, 7 }, { 20000, {} } } :: { any }
	do
		equal(Daily.read(ctx.cfg, bad), nil)
	end
	local read = Daily.read(ctx.cfg, {
		20000,
		{
			{ "gone_task", 1, 5, 50, 0 },
			{ "beat", -1, 5, 50, 0 },
			{ "beat", 1, 0, 50, 0 },
			{ "species", 1, 3, 50, 0, "Unicorn" },
			{ "species", 1, 3, 50, 0, {} },
			{ "perfect", 0 / 0, 3, 50, 0 },
			"text",
			{ "beat", 9, 5, 50, 0 },
			{ "beat", 2, 5, 1e6, 0 },
		} :: { any },
	})
	equal(#read.tasks, 1)
	equal(read.tasks[1].have, 5)
	equal(read.tasks[1].reward, 50)
	local stored = Save.pack(ctx, Session.new(ctx), NOW)
	stored.daily = { "rubbish" }
	equal(Save.unpack(ctx, stored, NOW).daily, nil)
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("daily tests failed", 0)
end
