-- sh tests/store.sh
-- The real store against a DataStoreService that is made here: it can fail, be slow, answer in the wrong order, and
-- write without saying so. Nothing in this file can reach Roblox.
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")
local Save = require("../src/server/Save")
local Vault = require("../src/server/Vault")
local RealStore = require("../src/server/RealStore")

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

local function text(value: any): string
	if type(value) ~= "table" then
		return tostring(value)
	end
	local parts = {}
	for key, child in value do
		table.insert(parts, `{key}={text(child)}`)
	end
	table.sort(parts)
	return `\{{table.concat(parts, ",")}}`
end

local NOW = 1_800_000_000
local ctx = { cfg = Config, rules = Rules, session = Session, random = function() return 0 end }

-- A clock and a scheduler of its own, so that hours pass at once.
local function world()
	local time, order = 0, 0
	local sleeping: { any } = {}
	local self = {}
	function self.now(): number
		return NOW + time
	end
	function self.wait(seconds: number)
		order += 1
		table.insert(sleeping, { at = time + seconds, order = order, thread = coroutine.running() })
		coroutine.yield()
	end
	function self.spawn(body: () -> ())
		local ok, problem = coroutine.resume(coroutine.create(body))
		assert(ok, problem)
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
			local ok, problem = coroutine.resume(entry.thread)
			assert(ok, problem)
		end
		time = stop
	end
	return self
end

-- Works as Roblox documents UpdateAsync: read, transform, write only if nobody wrote meanwhile, else transform again.
-- Every call takes the next entry of plan, or else the settings below:
--   before / between: seconds until the read, and between the read and the write
--   fail: errors without writing; lie: writes, then errors; silent: never answers and never reads
local function service(clock: any)
	local self = {
		records = {} :: { [string]: any },
		plan = {} :: { any },
		down = false,
		noRelease = false,
		before = 0,
		between = 0,
		budget = math.huge,
		calls = 0,
		writes = 0,
		transforms = 0,
		names = {},
	}
	local store = {}
	function store.UpdateAsync(_: any, key: string, transform: (any, any) -> (any, any, any)): any
		self.calls += 1
		self.budget -= 1
		local how = table.remove(self.plan, 1) or {}
		if how.silent then
			coroutine.yield()
		end
		local before, between = how.before or self.before, how.between or self.between
		if before > 0 then
			clock.wait(before)
		end
		if self.down or how.fail then
			error("502: API Services rejected request with error. HTTP 503 (Service Unavailable)")
		end
		while true do
			local seen = self.records[key]
			self.transforms += 1
			local info = if seen
				then {
					GetUserIds = function()
						return table.clone(seen.ids)
					end,
					GetMetadata = function()
						return table.clone(seen.meta)
					end,
				}
				else nil
			local value, ids, meta = transform(if seen then copy(seen.value) else nil, info)
			if value == nil then
				return nil
			end
			value = copy(value)
			if self.noRelease and value.lock == nil then
				error("the last save is refused")
			end
			if between > 0 then
				clock.wait(between)
			end
			if self.records[key] == seen then
				self.records[key] = { value = value, ids = ids or {}, meta = meta or {} }
				self.writes += 1
				if how.lie then
					error("504: the answer got lost")
				end
				return copy(value)
			end
		end
	end
	self.game = {
		GetDataStore = function(_: any, name: string)
			table.insert(self.names, name)
			return store
		end,
		GetRequestBudgetForRequestType = function()
			return self.budget
		end,
	}
	function self.value(id: string): any
		local record = self.records[RealStore.PREFIX .. id]
		return if record then record.value else nil
	end
	function self.put(id: string, value: any)
		self.records[RealStore.PREFIX .. id] = { value = copy(value), ids = {}, meta = {} }
	end
	return self
end

local function real(clock: any, fake: any): any
	return RealStore.choose({
		enabled = true,
		studio = false,
		service = function()
			return fake.game
		end,
		updateRequest = function()
			return "UpdateAsync"
		end,
		memory = function()
			error("memory was used")
		end,
		now = clock.now,
		wait = clock.wait,
		spawn = clock.spawn,
	})
end

local function server(clock: any, fake: any, name: string): any
	local self = { lost = {}, trouble = {}, said = {} } :: any
	local vault = Vault.new({
		store = real(clock, fake),
		server = name,
		unpack = function(data)
			return Save.unpack(ctx, data, clock.now())
		end,
		now = clock.now,
		wait = clock.wait,
		spawn = clock.spawn,
		onLost = function(session)
			table.insert(self.lost, session)
		end,
		onTrouble = function(_, troubled)
			table.insert(self.trouble, troubled)
		end,
		warn = function(problem)
			table.insert(self.said, problem)
		end,
	})
	self.vault = vault
	function self.join(key: string): any
		local session = vault.open(key, function(profile)
			return Save.pack(ctx, profile, clock.now())
		end)
		clock.spawn(function()
			vault.load(session)
		end)
		return session
	end
	function self.leave(session: any)
		clock.spawn(function()
			vault.close(session)
		end)
	end
	function self.heard(what: string): boolean
		for _, line in self.said do
			if string.find(line, what, 1, true) then
				return true
			end
		end
		return false
	end
	return self
end

-- Runs one update of the store by itself. Afterwards: { ok, result, done }
local function one(clock: any, store: any, key: string, transform: (any) -> any): any
	local answer = { done = false } :: any
	clock.spawn(function()
		answer.ok, answer.result = pcall(store.update, key, transform)
		answer.done = true
	end)
	return answer
end

local function setup(): (any, any, any)
	local clock = world()
	local fake = service(clock)
	return clock, fake, server(clock, fake, "a")
end

local function forbidden(): any
	error("DataStoreService was asked for")
end

local function chooseQuietly(enabled: any, studio: boolean): (any, any)
	local memory = Vault.memory()
	return RealStore.choose({
		enabled = enabled,
		studio = studio,
		service = forbidden,
		updateRequest = forbidden,
		memory = function()
			return memory
		end,
		now = os.clock,
		wait = forbidden,
		spawn = forbidden,
	}),
		memory
end

test("the switch is off", function()
	equal(RealStore.ENABLED, false)
end)

test("switched off, or in Studio, DataStoreService is never fetched", function()
	for _, case in { { false, false }, { RealStore.ENABLED, false }, { true, true }, { "yes", false } } :: { any } do
		local store, memory = chooseQuietly(case[1], case[2])
		equal(store, memory)
		store.update("1", function()
			return { gold = 1 }
		end)
		equal(store.get("1").gold, 1)
	end
end)

test("a farm comes back, under the name, the key and the user id that deletion needs", function()
	local clock, fake, a = setup()
	local session = a.join("77")
	clock.run(1)
	equal(session.state, "ready")
	session.profile.gold = 55
	a.leave(session)
	clock.run(1)
	equal(fake.names[1], "BossHuntFarms_v1")
	equal(fake.value("77").lock, nil)
	equal(fake.records["Player_77"].ids[1], 77)
	equal(#fake.records["Player_77"].ids, 1)
	local again = server(clock, fake, "b").join("77")
	clock.run(1)
	equal(again.profile.gold, 55)
end)

test("metadata and user ids that are already there are kept", function()
	local clock, fake = setup()
	fake.records["Player_5"] = { value = { a = 1 }, ids = { 9 }, meta = { note = "x" } }
	local store = real(clock, fake)
	equal(one(clock, store, "5", function(old)
		old.a = 2
		return old
	end).ok, true)
	local record = fake.records["Player_5"]
	equal(text(record), "{ids={1=9,2=5},meta={note=x},value={a=2}}")
end)

test("a nil from the change writes nothing, and get never writes", function()
	local clock, fake = setup()
	fake.put("1", { a = 1 })
	local store = real(clock, fake)
	local answer = one(clock, store, "1", function()
		return nil
	end)
	equal(answer.ok, true)
	equal(answer.result, nil)
	local found: any
	clock.spawn(function()
		found = store.get("1")
	end)
	equal(found.a, 1)
	equal(fake.writes, 0)
end)

test("an error in the middle of the change writes nothing and is heard", function()
	local clock, fake = setup()
	fake.put("1", { a = 1 })
	local answer = one(clock, real(clock, fake), "1", function()
		error("half way")
	end)
	equal(answer.ok, false)
	assert(string.find(answer.result, "half way"))
	equal(fake.writes, 0)
	equal(fake.value("1").a, 1)
end)

test("when two servers write at once the change is made again on the newer record", function()
	local clock, fake = setup()
	fake.put("1", { count = 0 })
	local store = real(clock, fake)
	local function add(old)
		old.count += 1
		return old
	end
	fake.plan = { { between = 3 }, { between = 1 }, { before = 2, between = 2 } }
	for _ = 1, 3 do
		one(clock, store, "1", add)
	end
	clock.run(20)
	equal(fake.value("1").count, 3)
	assert(fake.transforms > 3, "nothing was made again")
end)

test("data a store would refuse or bend is refused before it is written", function()
	local clock, fake = setup()
	fake.put("1", { good = true })
	local store = real(clock, fake)
	local deep: any = {}
	for _ = 1, 200 do
		deep = { deep }
	end
	local bad: { [string]: any } = {
		large = { string.rep("a", 4194304) },
		escaped = { string.rep("\n", 1000000) },
		nan = { 0 / 0 },
		infinite = { math.huge },
		bytes = { "\255" },
		callback = { print },
		mixed = { 1, 2, name = 3 },
		holes = { [1] = 1, [4] = 4 },
		deep = deep,
	}
	for name, value in bad do
		equal(one(clock, store, "1", function()
			return value
		end).ok, false, name)
	end
	equal(fake.writes, 0)
	equal(fake.value("1").good, true)
end)

test("a full farm fits a thousand times over", function()
	local profile = Session.new(ctx)
	for _, species in Config.species do
		for rarity = 1, #Config.rarities do
			for size = 1, #Config.sizes do
				profile.seen[Rules.seenKey(species.id, rarity, size)] = true
			end
		end
	end
	local size, problem = RealStore.measure({ data = Save.pack(ctx, profile, NOW) })
	assert(size, problem)
	assert(size * 1000 < 4194304, tostring(size))
end)

test("without budget it waits, and gives up in time without having asked", function()
	local clock, fake = setup()
	local store = real(clock, fake)
	fake.budget = 0
	local function change()
		return { a = 1 }
	end
	local first = one(clock, store, "1", change)
	clock.run(5)
	equal(fake.calls, 0)
	fake.budget = 5
	clock.run(1)
	equal(first.ok, true)
	fake.budget = 0
	local second = one(clock, store, "1", change)
	clock.run(11)
	equal(second.ok, false)
	equal(fake.calls, 1)
end)

test("throttled for a while: the pauses grow, and the save gets through", function()
	local clock, fake, a = setup()
	fake.down = true
	local session = a.join("1")
	clock.run(60)
	equal(session.state, "loading")
	assert(fake.calls <= 11, `asked {fake.calls} times in a minute`)
	fake.down = false
	clock.run(9)
	equal(session.state, "ready")
end)

test("a call that never answers does not hold up the next", function()
	local clock, fake, a = setup()
	fake.plan = { { silent = true } }
	local session = a.join("1")
	clock.run(15)
	equal(session.state, "ready")
end)

test("a store slower than the first patience still gets there", function()
	local clock, fake, a = setup()
	fake.before = 20
	local session = a.join("1")
	clock.run(100)
	equal(session.state, "ready")
end)

test("an old save that gets its turn after a newer one writes nothing", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 10
	-- the first save has read the record when it goes silent; it wakes up long after the second
	fake.plan = { { between = 40 } }
	clock.run(61)
	session.profile.gold = 99
	clock.run(30)
	equal(fake.value("1").data.gold, 99)
	clock.run(20)
	equal(fake.value("1").data.gold, 99)
	equal(#a.lost, 0)
end)

test("a save that was given up on writes nothing when it comes through after all", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 100
	fake.plan = { { before = 30 } }
	clock.run(72.2)
	equal(fake.calls, 2, "the first save has been given up on, the next has not started")
	session.profile.gold = 200
	clock.run(5)
	equal(fake.value("1").data.gold, 200)
	clock.run(20)
	equal(fake.value("1").data.gold, 200)
end)

test("an autosave that arrives after the last save changes nothing", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 10
	fake.plan = { { before = 8 } }
	clock.run(61)
	session.profile.gold = 20
	a.leave(session)
	clock.run(30)
	equal(session.state, "closed")
	equal(fake.value("1").data.gold, 20)
	equal(fake.value("1").lock, nil)
	equal(#a.lost, 0)
end)

test("a write that worked but answered with an error loses nothing", function()
	local clock, fake, a = setup()
	fake.plan = { { lie = true } }
	local session = a.join("1")
	clock.run(5)
	equal(session.state, "ready")
	session.profile.gold = 12
	fake.plan = { { lie = true } }
	a.leave(session)
	clock.run(5)
	equal(session.state, "closed")
	equal(fake.value("1").data.gold, 12)
end)

test("leaving after a load that locked the farm but said it failed frees it again", function()
	local clock, fake, a = setup()
	fake.put("1", { data = { version = 1, gold = 9 } })
	fake.plan = { { lie = true } }
	local session = a.join("1")
	clock.run(0.5)
	equal(fake.value("1").lock.id, session.id)
	a.leave(session)
	clock.run(5)
	equal(fake.value("1").lock, nil)
	equal(fake.value("1").data.gold, 9)
end)

test("two servers at once: the second waits for the first and gets its last save", function()
	local clock, fake, a = setup()
	local b = server(clock, fake, "b")
	fake.between = 1
	local first, second = a.join("1"), b.join("1")
	clock.run(5)
	equal(first.state, "ready")
	equal(second.state, "loading")
	first.profile.gold = 5
	a.leave(first)
	clock.run(20)
	equal(second.state, "ready")
	equal(second.profile.gold, 5)
end)

test("a crashed server's lock runs out on its own, with its last autosave", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 7
	clock.run(61)
	session.closing = true
	local b = server(clock, fake, "b")
	local second = b.join("1")
	clock.run(140)
	equal(second.state, "loading")
	clock.run(30)
	equal(second.state, "ready")
	equal(second.profile.gold, 7)
end)

test("the lock of a crash long ago costs no waiting", function()
	local clock, fake, a = setup()
	fake.put("1", { lock = { id = "x:1", at = NOW - 90000 }, data = Save.pack(ctx, Session.new(ctx), NOW - 90000) })
	local session = a.join("1")
	clock.run(1)
	equal(session.state, "ready")
end)

test("a server that sat out a long outage saves before another may take the farm", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	clock.run(61)
	fake.down = true
	session.profile.gold = 500
	clock.run(400)
	a.leave(session)
	clock.run(30)
	local b = server(clock, fake, "b")
	local second = b.join("1")
	clock.run(10)
	fake.down = false
	clock.run(40)
	equal(session.state, "closed")
	equal(second.state, "ready")
	equal(second.profile.gold, 500)
end)

test("rejoining the same server never gets a copy older than what is still to be saved", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	clock.run(61)
	fake.down = true
	session.profile.gold = 500
	clock.run(200)
	a.leave(session)
	clock.run(160)
	local back = a.join("1")
	clock.run(20)
	equal(back.state, "loading")
	fake.down = false
	clock.run(30)
	equal(back.state, "ready")
	equal(back.profile.gold, 500)
end)

test("rejoining the same server waits even when only the last save keeps failing", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	clock.run(61)
	session.profile.gold = 500
	fake.noRelease = true
	a.leave(session)
	clock.run(200)
	local back = a.join("1")
	clock.run(60)
	equal(back.state, "loading")
	fake.noRelease = false
	clock.run(20)
	equal(back.state, "ready")
	equal(back.profile.gold, 500)
end)

test("leaving during loading, at every moment of the call, keeps the farm and frees it", function()
	for _, moment in { 0.5, 1.5, 2.5, 3.5, 13 } do
		local clock, fake, a = setup()
		local data = Save.pack(ctx, Session.new(ctx), NOW)
		data.gold = 321
		fake.put("1", { data = data })
		fake.before, fake.between = 1, 2
		local session = a.join("1")
		clock.run(moment)
		a.leave(session)
		clock.run(60)
		equal(session.state, "closed", `left after {moment}`)
		equal(fake.value("1").lock, nil, `left after {moment}`)
		equal(fake.value("1").data.gold, 321)
	end
end)

test("shutting down with 8 players on a slow, failing store saves all of them in time", function()
	local clock, fake, a = setup()
	local all = {}
	for index = 1, 8 do
		all[index] = a.join(tostring(index))
		all[index].profile.gold = index
	end
	fake.before = 2
	fake.plan = { { fail = true }, {}, { fail = true }, { silent = true }, {}, { lie = true } }
	local done = false
	clock.spawn(function()
		a.vault.shutdown(25)
		done = true
	end)
	for _, session in all do
		a.leave(session)
	end
	clock.run(25)
	equal(done, true)
	for index = 1, 8 do
		equal(fake.value(tostring(index)).data.gold, index)
		equal(fake.value(tostring(index)).lock, nil)
	end
end)

test("a shutdown that cannot save ends in time and says whose farm it was", function()
	local clock, fake, a = setup()
	a.join("41")
	fake.down = true
	local done = false
	clock.spawn(function()
		a.vault.shutdown(25)
		done = true
	end)
	clock.run(26)
	equal(done, true)
	equal(a.heard("without saving 41"), true)
end)

test("a load that never works gives no empty farm and writes nothing", function()
	local clock, fake, a = setup()
	fake.put("1", { data = { version = 1, gold = 900 } })
	local before = text(fake.value("1"))
	fake.down = true
	local session = a.join("1")
	clock.run(250)
	equal(session.state, "failed")
	equal(session.reason, "error")
	equal(session.profile, nil)
	fake.down = false
	a.leave(session)
	clock.run(200)
	equal(text(fake.value("1")), before)
	equal(fake.writes, 0)
end)

test("newer and broken saves are left exactly as they are", function()
	local clock, fake, a = setup()
	local cases: { [string]: any } = {
		["1"] = { data = { version = Save.VERSION + 1, gold = 5 } },
		["2"] = "text",
		["3"] = { gold = 5 },
		["4"] = { data = "text" },
		["5"] = 12,
	}
	for id, value in cases do
		fake.put(id, value)
		local session = a.join(id)
		equal(session.state, "failed", id)
		equal(session.reason, if id == "1" then "newer" else "broken", id)
		a.leave(session)
		clock.run(200)
		equal(text(fake.value(id)), text(value), id)
	end
	equal(fake.writes, 0)
end)

test("a store that is down for minutes: the player is told, plays on, and keeps everything", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	clock.run(61)
	fake.down = true
	clock.run(100)
	equal(#a.trouble, 0, "a short outage is not worth a word")
	clock.run(300)
	equal(session.state, "ready")
	equal(#a.trouble, 1)
	equal(a.trouble[1], true)
	session.profile.gold = 4000
	fake.down = false
	clock.run(70)
	equal(a.trouble[2], false)
	equal(#a.trouble, 2)
	equal(fake.value("1").data.gold, 4000)
end)

test("a player who left during an outage is saved up to half an hour later, or it is reported", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 8
	fake.down = true
	a.leave(session)
	clock.run(1000)
	fake.down = false
	clock.run(10)
	equal(fake.value("1").data.gold, 8)

	local other = a.join("2")
	fake.down = true
	a.leave(other)
	clock.run(1900)
	equal(other.state, "closed")
	equal(a.heard("gave up on 2"), true)
end)

test("a farm that cannot be packed keeps the last good save, and the player is told", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	session.profile.gold = 30
	clock.run(61)
	session.pack = function()
		error("cannot pack")
	end
	clock.run(300)
	equal(fake.value("1").data.gold, 30)
	equal(a.trouble[1], true)
end)

test("a record deleted while its owner plays is not brought back", function()
	local clock, fake, a = setup()
	local session = a.join("1")
	clock.run(61)
	fake.records["Player_1"] = nil
	clock.run(61)
	equal(session.state, "lost")
	a.leave(session)
	clock.run(60)
	equal(fake.records["Player_1"], nil)
end)

-- Thousands of random moments. In every one: one owner at a time, and nobody ever loads less than what was last kept.
test("a random storm of failures, delays, crashes and server changes never goes backwards", function()
	-- a generator of its own, so that a failure can be repeated
	local seed = 12345
	local function roll(): number
		seed = (seed * 1103515245 + 12345) % 2147483648
		return seed / 2147483648
	end
	local loads = 0
	for round = 1, 150 do
		local clock = world()
		local fake = service(clock)
		local servers = { server(clock, fake, `{round}a`), server(clock, fake, `{round}b`), server(clock, fake, `{round}c`) }
		local kept, amount = 0, 0
		for _ = 1, 12 do
			local host = servers[math.floor(roll() * 3) + 1]
			for _ = 1, 40 do
				local kind = roll()
				table.insert(fake.plan, {
					before = roll() * 6,
					between = roll() * 6,
					fail = kind < 0.15,
					lie = kind > 0.85,
					silent = kind > 0.4 and kind < 0.45,
				})
			end
			local session = host.join("1")
			clock.run(roll() * 200)
			if session.state == "ready" then
				loads += 1
				assert(session.profile.gold >= kept, `round {round}: had {kept}, loaded {session.profile.gold}`)
				amount = math.max(amount, session.profile.gold) + 1
				session.profile.gold = amount
				clock.run(roll() * 200)
				assert(session.state == "ready", `round {round}: {session.state}`)
			end
			host.leave(session)
			clock.run(roll() * 300)
			local stored = fake.value("1")
			local gold = if stored and stored.data then stored.data.gold else 0
			assert(gold >= kept, `round {round}: the store went from {kept} to {gold}`)
			kept = gold
		end
		clock.run(400)
		if amount > 0 then
			equal(fake.value("1").data.gold, amount, `round {round}, in the end`)
		end
	end
	assert(loads > 500, `only {loads} loads`)
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("store tests failed", 0)
end
