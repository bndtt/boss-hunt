-- tools/bin/luau tests/save.luau
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")
local Save = require("../src/server/Save")
local Vault = require("../src/server/Vault")
local Analytics = require("../src/server/Analytics")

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

local function near(actual: number, expected: number, label: string?)
	if math.abs(actual - expected) > 1e-6 then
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

local function same(a: any, b: any, path: string)
	if type(a) ~= "table" or type(b) ~= "table" then
		equal(a, b, path)
		return
	end
	for key, value in a do
		same(value, b[key], `{path}.{key}`)
	end
	for key in b do
		assert(a[key] ~= nil, `{path}.{key} is extra`)
	end
end

-- Errors on anything a store would refuse.
local function json(value: any): string
	local kind = type(value)
	if kind == "string" then
		return `"{value}"`
	elseif kind == "number" then
		assert(value == value and math.abs(value) ~= math.huge, "not a JSON number")
		return if value % 1 == 0 then string.format("%d", value) else tostring(value)
	elseif kind == "boolean" then
		return tostring(value)
	end
	assert(kind == "table", `cannot store a {kind}`)
	local parts = {}
	if #value > 0 then
		local entries = 0
		for _ in value do
			entries += 1
		end
		assert(entries == #value, "a list with names or holes in it")
		for _, child in value do
			table.insert(parts, json(child))
		end
		return `[{table.concat(parts, ",")}]`
	end
	for key, child in value do
		assert(type(key) == "string", "a key that is no string")
		table.insert(parts, `"{key}":{json(child)}`)
	end
	return `\{{table.concat(parts, ",")}\}`
end

local NOW = 1_800_000_000

local function context(cfg: any?): any
	return {
		cfg = cfg or Config,
		rules = Rules,
		session = Session,
		random = function()
			return 0
		end,
	}
end

local ctx = context()

-- Someone who has everything.
local function rich(): any
	local profile = Session.new(ctx)
	profile.power, profile.gold = 1234567.5, 98765.25
	profile.slots = Config.maxSlots
	for _, weapon in Config.weapons do
		profile.owned[weapon.id] = true
	end
	profile.weapon = "ThunderHammer"
	for index, species in Config.species do
		profile.seals[species.id] = true
		for rarity = 1, #Config.rarities do
			for size = 1, #Config.sizes do
				profile.seen[Rules.seenKey(species.id, rarity, size)] = true
			end
		end
		if index <= profile.slots then
			table.insert(profile.residents, Rules.makeCatch(Config, tostring(990 + index), species.id, 7, 4))
		end
	end
	profile.catches, profile.rolled = 1000, 940
	profile.pending = Rules.makeCatch(Config, "1000", "VolcanoDragon", 6, 2)
	return profile
end

local function reload(profile: any, cfg: any?): any
	local loaded = Save.unpack(context(cfg), Save.pack(ctx, profile, NOW), NOW)
	assert(loaded, "refused")
	return loaded
end

-- A normal small save with one field replaced.
local function damaged(field: string, value: any): any
	local profile = Session.new(ctx)
	profile.power, profile.gold, profile.catches, profile.rolled = 500, 70, 9, 8
	profile.owned.SunSpear, profile.weapon, profile.seals.JellySpirit = true, "SunSpear", true
	profile.residents = { Rules.makeCatch(Config, "3", "WildBoar", 2, 1) }
	local data = Save.pack(ctx, profile, NOW)
	data[field] = value
	local loaded = Save.unpack(ctx, data, NOW)
	assert(loaded, `{field} made it refuse`)
	json(Save.pack(ctx, loaded, NOW))
	return loaded
end

local NAN = 0 / 0

test("a new player's profile comes back the same", function()
	same(reload(Session.new(ctx)), Session.new(ctx), "profile")
	same(Save.unpack(ctx, nil, NOW), Session.new(ctx), "nothing stored")
end)

test("a full profile comes back the same, and is small", function()
	local profile = rich()
	Rules.recordOpened(Config, profile)
	same(reload(profile), profile, "profile")
	local small, full = json(Save.pack(ctx, Session.new(ctx), NOW)), json(Save.pack(ctx, profile, NOW))
	print(`a new profile takes {#small} bytes, a full one {#full}`)
	assert(#full < 4000, "too big")
end)

test("a saved profile plays on, and names stay unique", function()
	local profile = Session.new(ctx)
	for _ = 1, 3 do
		Session.strike(ctx, profile, "JellySpirit", 0)
		Session.choose(ctx, profile, profile.pending.id, "farm", nil)
	end
	local loaded = reload(profile)
	Session.strike(ctx, loaded, "JellySpirit", 0)
	equal(loaded.pending.id, "4")
	Session.choose(ctx, loaded, "4", "farm", "2")
	local data = Save.pack(ctx, loaded, NOW)
	data.catches = 0
	loaded = Save.unpack(ctx, data, NOW)
	Session.strike(ctx, loaded, "JellySpirit", 0)
	equal(loaded.pending.id, "5", "a lost counter does not name two alike")
	equal(#loaded.residents, 3)
end)

test("two residents with one name, or a broken one, get names of their own", function()
	local loaded = damaged("residents", {
		{ "9", "WildBoar", 1, 1, 9 }, { "9", "MoonWolf", 1, 1, 12 }, { NAN, "JellySpirit", 1, 1, 6 },
	})
	equal(#loaded.residents, 3)
	equal(loaded.residents[1].id, "9")
	equal(loaded.residents[2].id, "10")
	equal(loaded.residents[3].id, "11")
	equal(loaded.catches, 11)
end)

test("worth follows Config, on the farm and for the waiting soul", function()
	local profile = Session.new(ctx)
	profile.residents = { Rules.makeCatch(Config, "1", "WildBoar", 3, 2) }
	profile.pending = Rules.makeCatch(Config, "2", "WildBoar", 1, 1)
	profile.catches = 2
	local cfg = copy(Config)
	Rules.species(cfg, "WildBoar").gold = 20
	Rules.species(cfg, "WildBoar").absorb = 100
	local loaded = reload(profile, cfg)
	equal(loaded.residents[1].gold, 20 * 4 * 1.5)
	equal(loaded.pending.absorb, 100)
	equal(loaded.pending.retire, 50)
end)

test("the way a stored catch is remade can be replaced", function()
	local remake = Save.remake
	Save.remake = function(from, profile, id, species, rarity, size)
		if species == "NineTails" then
			return { id = id, species = species, rarity = rarity, size = size, absorb = 8, gold = 6, retire = 4 }
		end
		return remake(from, profile, id, species, rarity, size)
	end
	local loaded = damaged("residents", { { "3", "NineTails", 1, 3, 1 }, { "4", "WildBoar", 1, 1, 9 } })
	Save.remake = remake
	equal(#loaded.residents, 2)
	equal(loaded.residents[1].gold, 6)
end)

test("a creature that left the game pays what it was worth", function()
	local cfg = copy(Config)
	for index, species in cfg.species do
		if species.id == "WildBoar" then
			table.remove(cfg.species, index)
			break
		end
	end
	local profile = Session.new(ctx)
	profile.residents = { Rules.makeCatch(Config, "1", "WildBoar", 1, 1), Rules.makeCatch(Config, "2", "MoonWolf", 1, 1) }
	profile.pending = Rules.makeCatch(Config, "3", "WildBoar", 1, 1)
	profile.catches = 3
	local loaded = reload(profile, cfg)
	equal(#loaded.residents, 1)
	equal(loaded.residents[1].species, "MoonWolf")
	equal(loaded.pending, nil)
	equal(loaded.power, 100 + 9 + 18, "half for the resident, all of it for the waiting soul")
end)

test("bad amounts fall back, and the rest survives", function()
	for _, bad in { NAN, math.huge, -math.huge, -5, "500", {}, true } :: { any } do
		local label = tostring(bad)
		equal(damaged("power", bad).power, Config.start.power, label)
		equal(damaged("gold", bad).gold, 0, label)
		equal(damaged("catches", bad).catches, 3, label)
		equal(damaged("rolled", bad).rolled, 9, label)
		equal(damaged("slots", bad).slots, Config.start.slots, label)
		equal(damaged("at", bad).gold, 70, label)
		equal(damaged("power", bad).gold, 70, label)
		equal(#damaged("gold", bad).residents, 1, label)
	end
	equal(damaged("power", 1e300).power, 2 ^ 53)
	equal(damaged("slots", 99).slots, Config.maxSlots)
	equal(damaged("slots", 4.7).slots, 4)
	equal(damaged("rolled", 50).rolled, 9, "never more rolls than catches")
end)

test("a missing or misshapen field does not touch the others", function()
	for _, field in
		{ "power", "gold", "weapon", "owned", "slots", "residents", "pending", "seen", "catches", "rolled", "seals", "at", "version" }
	do
		for _, value in { false, "x", 3, { a = { 1 } }, { { {} } } } :: { any } do
			-- a version above ours is a save from the future, tested below
			if not (field == "version" and value == 3) then
				damaged(field, value)
			end
		end
		local loaded = damaged(field, nil)
		equal(loaded.power, if field == "power" then 100 else 500, field)
		equal(#loaded.residents, if field == "residents" then 0 else 1, field)
		equal(loaded.owned.JadeSaber, true, field)
	end
	assert(Save.unpack(ctx, {}, NOW), "an empty table is an empty save")
end)

test("a weapon that is unknown or not owned is not held", function()
	equal(damaged("weapon", "JinguBang").weapon, "SunSpear", "not owned: the best that is")
	equal(damaged("weapon", "Bazooka").weapon, "SunSpear")
	equal(damaged("weapon", NAN).weapon, "SunSpear")
	equal(damaged("owned", { "Bazooka", 7, NAN }).weapon, "JadeSaber")
	equal(damaged("owned", { "Bazooka", 7, NAN }).owned.Bazooka, nil)
end)

test("broken residents are dropped, and too many pay", function()
	local loaded = damaged("residents", {
		{ "1", "WildBoar", 0, 1, 9 }, { "2", "WildBoar", 1, 5, 9 }, { "3", "WildBoar", 1.5, 1, 9 }, { "4", "WildBoar", "1", 1, 9 },
		{ "5", 12, 1, 1, NAN }, "junk", { "6", "Unicorn", 1, 1, -4 }, { "7", "WildBoar", 1, 1, 1e9 },
	})
	equal(#loaded.residents, 1)
	equal(loaded.residents[1].id, "7")
	equal(loaded.residents[1].retire, 9, "the stored worth is not believed for a creature the game knows")
	equal(loaded.power, 500 + 4 * 9)

	local many = {}
	for index = 1, 10 do
		many[index] = { tostring(index), "WildBoar", 1, 1, 9 }
	end
	loaded = damaged("residents", many)
	equal(#loaded.residents, 3)
	equal(loaded.power, 500 + 7 * 9)
	-- without a slot count, the farm shows how many there must have been
	local data = Save.pack(ctx, loaded, NOW)
	data.residents, data.slots = { many[1], many[2], many[3], many[4], many[5] }, nil
	loaded = Save.unpack(ctx, data, NOW)
	equal(loaded.slots, 5)
	equal(#loaded.residents, 5)
end)

test("what this version does not know is kept for the one that does", function()
	local data = Save.pack(ctx, rich(), NOW)
	table.insert(data.owned, "IceBlade")
	table.insert(data.seals, "Yeti")
	data.seen.Yeti = "100000f"
	local loaded = Save.unpack(ctx, data, NOW)
	equal(loaded.owned.IceBlade, nil)
	equal(loaded.seals.Yeti, nil)
	local again = Save.pack(ctx, loaded, NOW)
	assert(table.find(again.owned, "IceBlade"))
	assert(table.find(again.seals, "Yeti"))
	equal(again.seen.Yeti, "100000f")
end)

test("a boss that is given a reward later pays it to those who beat it before", function()
	local cfg = copy(Config)
	table.insert(cfg.weapons, { id = "SandScythe", name = "Sand Scythe", damage = 6 })
	cfg.regions[2].reward = "SandScythe"
	local profile = Session.new(ctx)
	equal(reload(profile, cfg).owned.SandScythe, nil)
	profile.seals.SandColossus = true
	equal(reload(profile, cfg).owned.SandScythe, true)
end)

test("a newer save is refused, an older one is brought up step by step", function()
	local data = Save.pack(ctx, rich(), NOW)
	data.version = Save.VERSION + 1
	local profile, _, reason = Save.unpack(ctx, data, NOW)
	equal(profile, nil)
	equal(reason, "newer")
	profile, _, reason = Save.unpack(ctx, "text", NOW)
	equal(profile, nil)
	equal(reason, "broken")

	local version = Save.VERSION
	Save.VERSION = version + 2
	Save.migrations[version] = function(old)
		old.coins = old.gold
		old.gold = nil
		return old
	end
	Save.migrations[version + 1] = function(old)
		old.gold = old.coins * 2
		return old
	end
	data.version = version
	local before = json(data)
	local ok, problem = pcall(function()
		equal(Save.unpack(ctx, data, NOW).gold, 98765.25 * 2)
		equal(#json(data), #before, "the stored data itself is left alone")
		Save.migrations[version] = function()
			error("a bug")
		end
		local none, _, why = Save.unpack(ctx, data, NOW)
		equal(none, nil)
		equal(why, "broken", "a failed step never leads to a fresh profile")
	end)
	Save.VERSION = version
	Save.migrations[version], Save.migrations[version + 1] = nil :: any, nil :: any
	assert(ok, problem)
end)

test("nothing unusable is ever stored", function()
	local profile = rich()
	profile.power, profile.gold = NAN, math.huge
	profile.residents[1].retire = NAN
	json(Save.pack(ctx, profile, NOW))
end)

test("a farm pays half while its owner is away, for at most eight hours", function()
	local profile = Session.new(ctx)
	profile.residents = { Rules.makeCatch(Config, "1", "JadeGolem", 1, 1) }
	profile.catches = 1
	local data = Save.pack(ctx, profile, NOW)
	local function after(seconds: number): (number, any)
		local loaded, away = Save.unpack(ctx, data, NOW + seconds)
		return loaded.gold, away
	end
	local gold, away = after(3600)
	near(gold, 8 * 3600 * 0.5)
	equal(away.gold, 8 * 3600 * 0.5)
	equal(away.seconds, 3600)
	gold, away = after(100 * 3600)
	near(gold, 8 * 8 * 3600 * 0.5)
	equal(away.seconds, 8 * 3600)
	gold, away = after(10)
	near(gold, 40, "a quick rejoin is paid")
	equal(away, nil, "without a word")
	gold, away = after(-5000)
	equal(gold, 0, "a clock that went back")
	equal(away, nil)
	local empty, none = Save.unpack(ctx, Save.pack(ctx, Session.new(ctx), NOW), NOW + 3600)
	equal(empty.gold, 0)
	equal(none, nil)
end)

-- A clock and a scheduler of its own, so that hours pass at once.
local function world()
	local time = 0
	local sleeping: { { at: number, order: number, thread: thread } } = {}
	local order = 0
	local self = {}
	function self.now(): number
		return NOW + time
	end
	function self.wait(seconds: number)
		order += 1
		table.insert(sleeping, { at = time + seconds, order = order, thread = coroutine.running() })
		coroutine.yield()
	end
	local function resume(thread: thread)
		local ok, problem = coroutine.resume(thread)
		assert(ok, problem)
	end
	function self.spawn(body: () -> ())
		resume(coroutine.create(body))
	end
	function self.run(seconds: number)
		local stop = time + seconds
		while true do
			local first: number? = nil
			for index, entry in sleeping do
				local best = if first then sleeping[first] else nil
				if entry.at <= stop and (not best or entry.at < best.at or (entry.at == best.at and entry.order < best.order)) then
					first = index
				end
			end
			if not first then
				break
			end
			local entry = table.remove(sleeping, first) :: any
			time = entry.at
			resume(entry.thread)
		end
		time = stop
	end
	return self
end

-- A store that can be made to fail, to answer late, or to write and then say it failed.
local function shaky(clock: any)
	local inner = Vault.memory()
	local store = { broken = false, late = 0, lying = 0, writes = 0, get = inner.get } :: any
	function store.update(key: string, transform: (any) -> any): any
		if store.late > 0 then
			clock.wait(store.late)
		end
		if store.broken then
			error("the store is down")
		end
		local result = inner.update(key, transform)
		if result ~= nil then
			store.writes += 1
		end
		if store.lying > 0 then
			store.lying -= 1
			error("no answer")
		end
		return result
	end
	return store
end

local function server(clock: any, store: any, name: string): any
	local lost = {}
	local vault = Vault.new({
		store = store,
		server = name,
		unpack = function(data)
			return Save.unpack(ctx, data, clock.now())
		end,
		now = clock.now,
		wait = clock.wait,
		spawn = clock.spawn,
		onLost = function(session)
			table.insert(lost, session)
		end,
	})
	local function pack(profile)
		return Save.pack(ctx, profile, clock.now())
	end
	return {
		vault = vault,
		lost = lost,
		join = function(key: string)
			local session = vault.open(key, pack)
			clock.spawn(function()
				vault.load(session)
			end)
			return session
		end,
		leave = function(session)
			clock.spawn(function()
				vault.close(session)
			end)
		end,
	}
end

test("what a player leaves with is there on the next server", function()
	local clock = world()
	local store = shaky(clock)
	local a, b = server(clock, store, "a"), server(clock, store, "b")
	local session = a.join("1")
	equal(session.state, "ready")
	session.profile.gold = 55
	a.leave(session)
	equal(session.state, "closed")
	equal(store.get("1").lock, nil)
	equal(b.join("1").profile.gold, 55)
end)

test("the server's own copy and the stored one never share a table", function()
	local clock = world()
	local store = shaky(clock)
	local session = server(clock, store, "a").join("1")
	session.profile.seals.JellySpirit = true
	equal(store.get("1").data, nil)
	clock.run(61)
	store.get("1").data.gold = 1e9
	equal(store.get("1").data.gold, 0)
end)

test("saves by itself once a minute, until the player leaves", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	session.profile.gold = 10
	clock.run(61)
	equal(store.get("1").data.gold, 10)
	session.profile.gold = 20
	clock.run(60)
	equal(store.get("1").data.gold, 20)
	a.leave(session)
	local writes = store.writes
	clock.run(600)
	equal(store.writes, writes)
end)

test("two servers never both have a profile", function()
	local clock = world()
	local store = shaky(clock)
	local a, b = server(clock, store, "a"), server(clock, store, "b")
	local first = a.join("1")
	first.profile.gold = 5
	local second = b.join("1")
	clock.run(100)
	equal(second.state, "loading", "as long as the first one lives")
	equal(second.profile, nil)
	a.leave(first)
	clock.run(10)
	equal(second.state, "ready")
	equal(second.profile.gold, 5)
	equal(#a.lost, 0)
end)

test("a player who stays on one server is told no on another in the end", function()
	local clock = world()
	local store = shaky(clock)
	local a, b = server(clock, store, "a"), server(clock, store, "b")
	local first, second = a.join("1"), b.join("1")
	clock.run(300)
	equal(second.state, "failed")
	equal(second.reason, "locked")
	equal(first.state, "ready")
end)

test("a crashed server's lock runs out, and what it does later is ignored", function()
	local clock = world()
	local store = shaky(clock)
	local a, b = server(clock, store, "a"), server(clock, store, "b")
	local crashed = a.join("1")
	crashed.profile.gold = 7
	clock.run(61)
	-- the first server freezes: its writes stop, and it knows nothing of what happens
	crashed.closing = true
	local second = b.join("1")
	clock.run(140)
	equal(second.state, "loading")
	clock.run(25)
	equal(second.state, "ready")
	equal(second.profile.gold, 7)
	second.profile.gold = 9
	clock.run(61)
	crashed.closing = false
	crashed.profile.gold = 1e6
	clock.spawn(function()
		equal(a.vault.save(crashed), false)
	end)
	equal(crashed.state, "lost")
	equal(a.lost[1], crashed, "the game hears of it")
	equal(store.get("1").data.gold, 9)
	a.leave(crashed)
	equal(store.get("1").data.gold, 9)
end)

test("a store that is down for a while only delays loading", function()
	local clock = world()
	local store = shaky(clock)
	store.broken = true
	local session = server(clock, store, "a").join("1")
	clock.run(20)
	equal(session.state, "loading")
	store.broken = false
	clock.run(10)
	equal(session.state, "ready")
end)

test("a player whose load failed never overwrites the save", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	session.profile.gold = 1000
	a.leave(session)
	local before = json(store.get("1"))

	store.broken = true
	local failing = a.join("1")
	clock.run(400)
	equal(failing.state, "failed")
	equal(failing.reason, "error")
	equal(failing.profile, nil)
	store.broken = false
	a.leave(failing)
	clock.spawn(function()
		equal(a.vault.save(failing), false)
	end)
	clock.run(400)
	equal(json(store.get("1")), before)
end)

test("a save this version cannot read is left exactly as it is", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local newer = { data = { version = Save.VERSION + 1, gold = 5 } }
	for key, record in { newer = newer, broken = "text", foreign = { gold = 5 } } :: { [string]: any } do
		store.update(key, function()
			return record
		end)
		local session = a.join(key)
		equal(session.state, "failed", key)
		equal(session.reason, if key == "newer" then "newer" else "broken")
		a.leave(session)
		clock.run(200)
		same(store.get(key), record, key)
	end
end)

test("a failed autosave is tried again and loses nothing", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	store.broken = true
	session.profile.gold = 30
	clock.run(200)
	equal(session.state, "ready", "down for longer than the lock lasts, but nobody else came")
	store.broken = false
	clock.run(70)
	equal(store.get("1").data.gold, 30)
end)

test("a write that worked but answered with an error is not a loss", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	store.lying = 1
	local session = a.join("1")
	clock.run(5)
	equal(session.state, "ready")
	session.profile.gold = 12
	store.lying = 1
	a.leave(session)
	clock.run(5)
	equal(session.state, "closed")
	equal(#a.lost, 0)
	equal(store.get("1").data.gold, 12)
	equal(a.join("1").state, "ready")
end)

test("leaving while the store is down still saves, once it is back", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	session.profile.gold = 44
	store.broken = true
	a.leave(session)
	clock.run(20)
	store.broken = false
	clock.run(10)
	equal(session.state, "closed")
	equal(store.get("1").data.gold, 44)
end)

test("leaving and coming straight back waits for the first save", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local first = a.join("1")
	store.late = 3
	first.profile.gold = 21
	a.leave(first)
	local second = a.join("1")
	clock.run(1)
	equal(second.state, "loading")
	clock.run(20)
	equal(second.state, "ready")
	equal(second.profile.gold, 21)
end)

test("leaving before the load is done lets go of the save untouched", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	session.profile.gold = 3
	a.leave(session)
	store.late = 5
	local quick = a.join("1")
	clock.run(1)
	a.leave(quick)
	clock.run(30)
	equal(quick.state, "closed")
	equal(store.get("1").lock, nil)
	equal(store.get("1").data.gold, 3)
end)

test("an autosave that is overtaken by leaving does nothing", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local session = a.join("1")
	store.late = 4
	clock.run(61)
	session.profile.gold = 77
	a.leave(session)
	clock.run(30)
	equal(session.state, "closed")
	equal(#a.lost, 0)
	equal(store.get("1").data.gold, 77)
	equal(store.get("1").lock, nil)
end)

test("a server going down saves everyone and lets nobody in", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	local all = {}
	for index = 1, 8 do
		all[index] = a.join(tostring(index))
		all[index].profile.gold = index
	end
	store.late = 2
	local done = false
	clock.spawn(function()
		a.vault.shutdown(25)
		done = true
	end)
	-- Roblox tells the server about each of them leaving as well
	for _, session in all do
		a.leave(session)
	end
	clock.run(1)
	equal(done, false)
	clock.run(4)
	equal(done, true, "all at once, not one after another")
	for index = 1, 8 do
		equal(store.get(tostring(index)).data.gold, index)
		equal(store.get(tostring(index)).lock, nil)
	end
	equal(a.join("9").state, "closed")
	equal(store.get("9"), nil)
end)

test("going down with the store out of order ends in time", function()
	local clock = world()
	local store = shaky(clock)
	local a = server(clock, store, "a")
	a.join("1")
	store.broken = true
	local done = false
	clock.spawn(function()
		a.vault.shutdown(25)
		done = true
	end)
	clock.run(24)
	equal(done, false)
	clock.run(2)
	equal(done, true)
end)

-- Records every call the way AnalyticsService would receive it.
local function recorder()
	local calls = {}
	local service = setmetatable({}, {
		__index = function(_, method)
			return function(_, _player, ...)
				table.insert(calls, { method, ... })
			end
		end,
	})
	return calls, service
end

local function analytics(service: any, clock: any, players: number?): any
	return Analytics.new({
		service = service,
		source = "Source",
		sink = "Sink",
		now = clock.now,
		players = function()
			return players or 1
		end,
	})
end

local function names(calls, method: string): string
	local list = {}
	for _, call in calls do
		if call[1] == method then
			table.insert(list, if method == "LogOnboardingFunnelStepEvent" then tostring(call[2]) else tostring(call[7] or call[2]))
		end
	end
	return table.concat(list, " ")
end

test("the funnel follows a first session, each step once", function()
	local clock = world()
	local calls, service = recorder()
	local log = analytics(service, clock)
	local profile = Session.new(ctx)
	log.join("p", Config, profile, 0)
	for _ = 1, 2 do
		local _, result = Session.strike(ctx, profile, "JellySpirit", 0)
		log.struck("p", Config, profile, result)
		Session.choose(ctx, profile, profile.pending.id, "absorb", nil)
		log.chose("p")
	end
	equal(names(calls, "LogOnboardingFunnelStepEvent"), "1 2 3 4")
	profile.power = 1e9
	for _, species in { "WildBoar", "MoonWolf", "BambooBear", "JadeGolem", "ForestKing" } do
		local _, result = Session.strike(ctx, profile, species, 0)
		log.struck("p", Config, profile, result)
		Session.choose(ctx, profile, profile.pending.id, "absorb", nil)
	end
	equal(names(calls, "LogOnboardingFunnelStepEvent"), "1 2 3 4 5 7")
	log.spent("p", "SunSpear", 600, 12.5, true)
	equal(names(calls, "LogOnboardingFunnelStepEvent"), "1 2 3 4 5 7 6")

	calls, service = recorder()
	log = analytics(service, clock)
	log.join("p", Config, profile, 250.5)
	local _, result = Session.strike(ctx, profile, "WildBoar", 0)
	log.struck("p", Config, profile, result)
	equal(names(calls, "LogOnboardingFunnelStepEvent"), "", "a returning player starts nothing again")
	equal(names(calls, "LogEconomyEvent"), "Offline")
	equal(calls[1][4], 250)
end)

test("farm gold is sent as one sum a minute, and nothing gets lost", function()
	local clock = world()
	local calls, service = recorder()
	local log = analytics(service, clock)
	log.join("p", Config, Session.new(ctx), 0)
	for second = 1, 90 do
		log.earned("p", "Farm", 1.5, second * 1.5)
	end
	equal(names(calls, "LogEconomyEvent"), "")
	log.flush()
	equal(names(calls, "LogEconomyEvent"), "Farm")
	local call = calls[#calls]
	equal(call[4], 135)
	equal(call[5], 135)
	log.flush()
	equal(names(calls, "LogEconomyEvent"), "Farm", "nothing new to send")
	log.earned("p", "Farm", 2.9, 137.9)
	log.leave("p")
	equal(calls[#calls][4], 2)
	log.earned("p", "Farm", 5, 5)
	log.flush()
	equal(calls[#calls][4], 2, "gone")
end)

test("analytics stays inside Roblox's limit and sends the rest later", function()
	local clock = world()
	local calls, service = recorder()
	local log = analytics(service, clock, 2)
	log.join("p", Config, Session.new(ctx), 0)
	for _ = 1, 60 do
		log.spent("p", "Slot4", 100, 0, false)
	end
	equal(#calls, 40)
	clock.run(61)
	log.flush()
	equal(#calls, 61)
end)

test("analytics never fails the game, and is silent without its service", function()
	local clock = world()
	for _, service in { false, setmetatable({}, { __index = function() error("down") end }) } :: { any } do
		local log = analytics(service or nil, clock)
		local profile = Session.new(ctx)
		log.join("p", Config, profile, 10)
		local _, result = Session.strike(ctx, profile, "JellySpirit", 0)
		log.struck("p", Config, profile, result)
		log.chose("p")
		log.spent("p", "SunSpear", 600, 0, true)
		log.earned("stranger", "Farm", 1, 1)
		log.flush()
		log.leave("p")
		log.leave("p")
	end
end)

test("a world boss on the farm and souls still waiting come back", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local fox = Config.world.bosses[1].id
	Session.choose(ctx, profile, Session.earnWorld(ctx, profile, fox).id, "farm")
	Session.earnWorld(ctx, profile, fox)
	Session.earnWorld(ctx, profile, fox)
	local back = Save.unpack(ctx, Save.pack(ctx, profile, 1000), 1000)
	equal(back.residents[1].species, fox)
	equal(back.residents[1].gold, profile.residents[1].gold)
	equal(back.pending.id, profile.pending.id)
	equal(#back.queue, 1)
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("save tests failed", 0)
end
