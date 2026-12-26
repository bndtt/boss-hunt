-- sh tests/attack.sh
-- Runs the real server scripts and plays a cheater against them: any call, any argument, any order.
-- What was tried and what is left is in docs/security_review.md.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end

local probe = {}
Roblox.source("server/Probe", "return { game = game, os = os, Instance = Instance }")
Roblox.source("shared/World", { build = function() end })
probe = Roblox.require("server/Probe")
local realClock = os.clock
local clock = probe.os.clock
probe.os.time = function(): number
	return 1_800_000_000 + math.floor(clock())
end

local function signal(): any
	local list = {}
	return {
		Connect = function(_, f)
			table.insert(list, f)
			return { Disconnect = function() end }
		end,
		Fire = function(_, ...)
			for _, f in table.clone(list) do
				Roblox.task.spawn(f, ...)
			end
		end,
	}
end

-- everything the server sent, by remote and player, when a test asks for it
local sent: { [string]: number } = {}
local lastState: { [any]: any } = {}
local rare: any = nil
probe.Instance.new = function(class: string): any
	local made = Roblox.new(class)
	if class == "RemoteEvent" then
		made.OnServerEvent = signal()
		made.FireClient = function(self, player, first)
			sent[self.Name] = (sent[self.Name] or 0) + 1
			if self.Name == "State" and not first.partial then
				lastState[player] = first
			end
		end
		made.FireAllClients = function(self, first)
			if self.Name == "Rare" and first then
				rare = first
			end
		end
	end
	return made
end

local studio = false
local players = Roblox.new("Players")
players.PlayerAdded, players.PlayerRemoving = signal(), signal()
local original = probe.game.GetService
local services = {
	Players = players,
	HttpService = { JSONEncode = function() return "[]" end, GenerateGUID = function() return "server" end },
	RunService = { IsStudio = function() return studio end },
}
probe.game.GetService = function(self, name)
	return services[name] or original(self, name)
end
probe.game.JobId = "job"
probe.game.CreatorType = Roblox.Enum.CreatorType.User
probe.game.CreatorId = 999
probe.game.BindToClose = function() end

local Config = Roblox.require("shared/Config")
local Rules = Roblox.require("shared/Rules")
local Layout = Roblox.require("shared/Layout")
local WorldBoss = Roblox.require("server/WorldBoss")
-- the server's own store, made slow by the tests that need the time around a yield
local storeSeconds = 0
local storeDown = false
local Vault = Roblox.require("server/Vault")
local memory = Vault.memory
Vault.memory = function()
	local store = memory()
	return {
		get = store.get,
		update = function(key, transform)
			if storeSeconds > 0 then
				Roblox.task.wait(storeSeconds)
			end
			if storeDown then
				error("the store is down", 0)
			end
			return store.update(key, transform)
		end,
	}
end
-- a script gives no value back, which the module loader cannot remember: loaded once here
for _, path in { "server/Main", "server/Dev" } do
	local ok, problem = pcall(Roblox.require, path)
	assert(ok, problem)
end
local net = original(probe.game, "ReplicatedStorage").BossHunt.Net

local passed, failed = 0, 0
local function test(name: string, body: () -> ())
	Roblox.errors = {}
	local ok, problem = xpcall(body, debug.traceback)
	if ok and #Roblox.errors > 0 then
		ok, problem = false, Roblox.errors[1]
	end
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

local V = Roblox.Vector3
local nextId = 0
local function join(id: number?): any
	nextId += 1
	local player = Roblox.new("Player")
	player.Name = `Player{nextId}`
	player.UserId = id or nextId
	player.CharacterAdded = signal()
	local character, humanoid, root = Roblox.new("Model"), Roblox.new("Humanoid"), Roblox.new("Part")
	humanoid.Health = 100
	root.Name = "HumanoidRootPart"
	humanoid.Parent, root.Parent = character, character
	player.Character = character
	player.Parent = players
	players.PlayerAdded:Fire(player)
	Roblox.run(0.2)
	return player
end
local function leave(player: any)
	players.PlayerRemoving:Fire(player)
	player.Parent = nil
end
local function stand(player: any, at: any)
	player.Character.HumanoidRootPart.Position = at
end
local function ask(player: any, name: string, ...: any): (any, any)
	return net[name].OnServerInvoke(player, ...)
end
local function hold(player: any, species: any)
	net.Hold.OnServerEvent:Fire(player, species)
end
local function state(player: any): any
	Roblox.run(1)
	return assert(ask(player, "GetState"), "no state")
end
-- Where an honest player stands to strike this creature.
local function near(species: string): any
	local region, step = Rules.place(Config, species)
	if step then
		return Layout.herd(region.id, step) + V.new(20, 3, 10)
	end
	return Layout.boss(region.id).Position + V.new(0, 3, 30)
end
local function win(player: any, species: string): any
	stand(player, near(species))
	Roblox.run(12)
	hold(player, species)
	Roblox.run(0.6)
	local ok, result = ask(player, "Strike", species, 0.6)
	assert(ok, `strike at {species}: {result}`)
	assert(result.win, `{species} was not beaten`)
	return result
end
-- A player who has beaten the whole Forest, by giving the server cheap creatures for a moment.
local function veteran(): any
	local player = join()
	local saved = {}
	for _, species in Config.species do
		saved[species.id] = species.hp
		species.hp = 1
	end
	local forest = Config.regions[1]
	for _, species in forest.species do
		win(player, species)
		assert(ask(player, "Choose", lastState[player].pending.id, "absorb"))
	end
	for _, species in Config.species do
		species.hp = saved[species.id]
	end
	return player
end

local long = string.rep("x", 200_000)
local ODD: { any } = {
	0 / 0, math.huge, -math.huge, -1, 0, 1e308, -1e308, 0.6, true, false, "", "WildBoar", "NineTails", "JadeSaber",
	"__index", "Nobody", "weapon", "slot", "absorb", "farm", "1", long, {}, { 1, 2, 3 }, { id = "1" }, { [1.5] = "x" },
	V.new(0 / 0, 0, 0),
}

test("the server is up", function()
	for _, name in { "Strike", "Choose", "Retire", "Buy", "Equip", "Fit", "Daily", "GetState", "WorldStrike", "Dev" } do
		assert(net[name].OnServerInvoke, `{name} is not answered`)
	end
end)

test("odd arguments never error and never change anything", function()
	local player = join()
	local before = state(player)
	for _, name in { "Strike", "Choose", "Retire", "Buy", "Equip", "Fit", "Daily", "WorldStrike", "Dev" } do
		local ok = ask(player, name)
		equal(ok, false, name)
		for _, a in ODD do
			for _, b in ODD do
				-- the one honest pair in the list
				local ok2, reason = ask(player, name, a, b, a)
				if name == "Equip" and a == "JadeSaber" or name == "Strike" and a == "WildBoar" and ok2 then
					continue
				end
				equal(ok2, false, `{name} {type(a)} {type(b)}`)
				equal(type(reason), "string", name)
			end
			Roblox.run(1 / 30)
		end
	end
	for _, a in ODD do
		hold(player, a)
	end
	hold(player, nil)
	local after = state(player)
	equal(after.power, before.power)
	equal(after.gold, before.gold)
	equal(after.slots, before.slots)
	equal(#after.residents, 0)
	equal(after.pending, nil)
	leave(player)
end)

test("nothing answers before loading and after leaving", function()
	local stranger = Roblox.new("Player")
	stranger.UserId = 5000
	local function all(who: any)
		equal(ask(who, "Strike", "JellySpirit", 0), false)
		equal(ask(who, "Choose", "1", "absorb"), false)
		equal(ask(who, "Retire", "1"), false)
		equal(ask(who, "Buy", "slot"), false)
		equal(ask(who, "Equip", "JadeSaber"), false)
		equal(ask(who, "Daily", "beat"), false)
		equal(ask(who, "Fit", "JadeSaber", 1), false)
		equal(ask(who, "WorldStrike", "world1", 0), false)
		equal(ask(who, "GetState"), nil)
		hold(who, "JellySpirit")
	end
	all(stranger)
	local player = join()
	leave(player)
	all(player)
end)

test("a hold that disagrees with the server's clock is a tap", function()
	local player = join()
	stand(player, near("JellySpirit"))
	for _, case in { { 0, 0.6 }, { 0.2, 0.6 }, { 1.5, 0.6 }, { 0.6, math.huge }, { 0.6, 1e308 } } do
		Roblox.run(5)
		hold(player, "WildBoar")
		stand(player, near("WildBoar"))
		Roblox.run(case[1])
		local ok, result = ask(player, "Strike", "WildBoar", case[2])
		assert(ok, result)
		equal(result.quality, "tap", `{case[1]} {case[2]}`)
	end
	-- one press is good for one strike
	Roblox.run(5)
	hold(player, "WildBoar")
	Roblox.run(0.6)
	equal((select(2, ask(player, "Strike", "WildBoar", 0.6)) :: any).quality, "perfect")
	Roblox.run(0.8)
	equal((select(2, ask(player, "Strike", "WildBoar", 0.6)) :: any).quality, "tap")
	leave(player)
end)

test("a catch is chosen once, a resident retired once, and only one's own", function()
	local one, two = join(), join()
	local first = win(one, "JellySpirit").catch
	equal(ask(one, "Strike", "JellySpirit", 0), false, "with a soul waiting")
	equal(ask(two, "Choose", first.id, "absorb"), false, "somebody else's")
	assert(ask(one, "Choose", first.id, "farm"))
	equal(ask(one, "Choose", first.id, "farm"), false)
	equal(ask(one, "Choose", first.id, "absorb"), false)
	equal(ask(two, "Retire", first.id), false)
	for _ = 1, 2 do
		assert(ask(one, "Choose", win(one, "JellySpirit").catch.id, "farm"))
	end
	local last = win(one, "JellySpirit").catch
	equal(select(2, ask(one, "Choose", last.id, "farm")), "full")
	equal(select(2, ask(one, "Choose", last.id, "farm", "99")), "bad")
	equal(select(2, ask(one, "Choose", last.id, "farm", last.id)), "bad")
	assert(ask(one, "Choose", last.id, "farm", first.id))
	equal(#state(one).residents, 3)
	equal(ask(one, "Retire", first.id), false)
	assert(ask(one, "Retire", last.id))
	equal(ask(one, "Retire", last.id), false)
	leave(one)
	leave(two)
end)

test("nothing is bought for free, twice, or from a boss", function()
	local player = join()
	for _, weapon in Config.weapons do
		if weapon.id ~= "JadeSaber" then
			equal(ask(player, "Buy", "weapon", weapon.id), false, weapon.id)
			equal(ask(player, "Equip", weapon.id), false, weapon.id)
		end
	end
	equal(select(2, ask(player, "Buy", "weapon", "JadeSaber")), "owned")
	equal(select(2, ask(player, "Buy", "slot")), "poor")
	leave(player)
end)

test("a normal player cannot use the dev menu", function()
	local player = join()
	player:SetAttribute("Dev", true)
	equal(ask(player, "Dev", "species.JellySpirit.hp", 1), false)
	equal(ask(player, "Dev", "world.now", 1), false)
	equal(Rules.species(Config, "JellySpirit").hp, 100)
	leave(player)
	local owner = join(999)
	equal(ask(owner, "Dev", "world.now", 1), false, "calling a boss is for Studio")
	leave(owner)
end)

test("a creature cannot be struck from the other end of the map", function()
	local player = join()
	stand(player, V.new(0, 4, 300))
	equal(select(2, ask(player, "Strike", "JellySpirit", 0)), "far", "from the village")
	stand(player, near("Scarab"))
	equal(select(2, ask(player, "Strike", "JellySpirit", 0)), "far", "from the Desert")
	stand(player, V.new(0 / 0, 0 / 0, 0 / 0))
	equal(select(2, ask(player, "Strike", "JellySpirit", 0)), "far", "from nowhere")
	stand(player, near("JellySpirit"))
	player.Character.Humanoid.Health = 0
	equal(select(2, ask(player, "Strike", "JellySpirit", 0)), "far", "dead")
	player.Character.Humanoid.Health = 100
	assert(ask(player, "Strike", "JellySpirit", 0))
	leave(player)
end)

test("honest reach is never refused, 300 ms late", function()
	local player = join()
	-- the tap reach, the widest creature there is, and what a runner covers while the position is on its way
	local widest = 26
	local far = 70 + widest + 16 * 0.6
	for _, region in Config.regions do
		for step, species in region.species do
			local centre, half = Layout.herd(region.id, step)
			for _, side in { 1, -1 } do
				stand(player, V.new(0, centre.Y + 30, centre.Z + side * (half.Z + far)))
				assert(select(2, ask(player, "Strike", species, 0)) ~= "far", `{species} {side}`)
				Roblox.run(4)
			end
		end
		stand(player, Layout.boss(region.id).Position + V.new(0, 4, far))
		assert(select(2, ask(player, "Strike", region.boss, 0)) ~= "far", region.boss)
	end
	leave(player)
end)

test("a boss is not beaten again before it can be back", function()
	local player = veteran()
	local king = Rules.species(Config, "ForestKing")
	local hp = king.hp
	king.hp = 1
	win(player, "ForestKing")
	assert(ask(player, "Choose", lastState[player].pending.id, "absorb"))
	Roblox.run(Config.timing.winCooldown + 0.1)
	equal(select(2, ask(player, "Strike", "ForestKing", 0)), "busy", "too early")
	Roblox.run(Config.timing.bossCooldown - Config.timing.winCooldown)
	assert(ask(player, "Strike", "ForestKing", 0), "the honest time")
	king.hp = hp
	leave(player)
end)

local function callBoss(): any
	local live = WorldBoss.live
	if live.phase == "here" then
		live.endsAt = -math.huge
		Roblox.run(0.5)
	end
	assert(WorldBoss.ring(live, 0), "it can be called")
	Roblox.run(1)
	equal(live.phase, "here")
	return live
end

test("a rare spawn is struck at its place, once, and not after it has left", function()
	local player, late = join(), join()
	local species = Rules.species(Config, "JellySpirit")
	rare = nil
	while not rare or rare.region ~= "Forest" do
		Roblox.run(5)
	end
	-- others appear in other regions meanwhile
	local rare = rare
	local prey = Rules.species(Config, rare.species)
	local hp = prey.hp
	prey.hp = 1
	local id = rare.id
	stand(player, V.new(0, 4, 300))
	equal(select(2, ask(player, "Strike", rare.species, 0, id)), "far", "from the village")
	stand(player, near(rare.species))
	local other = if rare.species == species.id then "WildBoar" else species.id
	stand(player, near(other))
	equal(select(2, ask(player, "Strike", other, 0, id)), "gone", "another creature under its id")
	stand(player, near(rare.species))
	equal(select(2, ask(player, "Strike", rare.species, 0, "rare999")), "gone", "an id that was never out")
	local ok, result = ask(player, "Strike", rare.species, 0, id)
	assert(ok and result.win, "taken once")
	equal(result.catch.rarity, rare.rarity)
	assert(ask(player, "Choose", result.catch.id, "absorb"))
	Roblox.run(4)
	equal(select(2, ask(player, "Strike", rare.species, 0, id)), "gone", "twice")
	leave(player)
	Roblox.run(1)
	local again = join(player.UserId)
	stand(again, near(rare.species))
	equal(select(2, ask(again, "Strike", rare.species, 0, id)), "gone", "after joining again")
	Roblox.run(Config.rare.life + Config.rare.grace)
	stand(late, near(rare.species))
	equal(select(2, ask(late, "Strike", rare.species, 0, id)), "gone", "after it left")
	prey.hp = hp
	leave(again)
	leave(late)
end)

test("wins come no faster than the shortest honest round", function()
	local player = join()
	stand(player, near("JellySpirit"))
	Roblox.run(1)
	local wins = 0
	for _ = 1, 60 * 5 do
		local ok, result = ask(player, "Strike", "JellySpirit", 0)
		if ok and result.win then
			wins += 1
			ask(player, "Choose", result.catch.id, "absorb")
		end
		Roblox.run(0.2)
	end
	print(`  a robot wins {wins} times a minute; the shortest honest round allows about 13`)
	assert(wins <= 60 / Config.timing.winCooldown + 1, `{wins} wins`)
	leave(player)
end)

test("two purchases in one moment buy one", function()
	local player = join()
	local slots, spear = Config.slotPrices, Rules.weapon(Config, "SunSpear")
	local prices, price = table.clone(slots), spear.price
	slots[1], slots[2], slots[3], spear.price = 0, 0, 0, 0
	assert(ask(player, "Buy", "slot"))
	equal(select(2, ask(player, "Buy", "slot")), "busy")
	assert(ask(player, "Buy", "weapon", "SunSpear"))
	equal(select(2, ask(player, "Buy", "weapon", "SunSpear")), "owned")
	for _ = 1, 10 do
		Roblox.run(1)
		ask(player, "Buy", "slot")
	end
	equal(state(player).slots, Config.maxSlots)
	table.move(prices, 1, 3, 1, slots)
	spear.price = price
	leave(player)
end)

test("a slow store gives no second copy of anything", function()
	local player = join()
	local first = win(player, "JellySpirit").catch
	storeSeconds = 2
	-- leaving starts the last save, and everything asked while it runs comes too late
	leave(player)
	equal(ask(player, "Choose", first.id, "farm"), false)
	equal(ask(player, "Choose", first.id, "absorb"), false)
	local again = join(player.UserId)
	equal(ask(again, "Choose", first.id, "farm"), false, "still loading")
	equal(ask(again, "GetState"), nil)
	-- away before it has loaded, and back once more
	leave(again)
	local third = join(player.UserId)
	Roblox.run(20)
	assert(ask(third, "Choose", first.id, "farm"), "the soul is still there")
	equal(ask(third, "Choose", first.id, "farm"), false)
	leave(third)
	Roblox.run(10)
	local fourth = join(player.UserId)
	Roblox.run(20)
	local after = state(fourth)
	equal(#after.residents, 1)
	equal(after.pending, nil)
	equal(after.power, Config.start.power)
	storeSeconds = 0
	leave(fourth)
	Roblox.run(5)
end)

test("a farm stops at the moment its owner leaves, however long the last save takes", function()
	local player = join()
	assert(ask(player, "Choose", win(player, "JellySpirit").catch.id, "farm"))
	Roblox.run(60)
	local before = state(player)
	assert(before.goldPerSec > 0)
	storeDown = true
	leave(player)
	Roblox.run(600)
	storeDown = false
	-- the next try of the last save, and then the farm away from home
	Roblox.run(10)
	local again = join(player.UserId)
	Roblox.run(1)
	local after = state(again)
	local away = before.goldPerSec * Config.offline.rate * 612
	assert(math.abs(after.gold - before.gold - away) < before.goldPerSec * 5, `{after.gold - before.gold} gold, {away} expected`)
	leave(again)
end)

test("the world boss is struck from near, in its time, and at its pace", function()
	local player = join()
	equal(select(2, ask(player, "WorldStrike", "world1", 0)), "gone")
	local live = callBoss()
	local at = Layout.WORLD_BOSS.Position
	stand(player, at + V.new(0, 0, -400))
	equal(select(2, ask(player, "WorldStrike", live.key, 0)), "far")
	stand(player, V.new(0 / 0, 0 / 0, 0 / 0))
	equal(select(2, ask(player, "WorldStrike", live.key, 0)), "far", "a position that is no number")
	stand(player, at + V.new(0, 4, -40))
	local landed = 0
	for _ = 1, 90 do
		if ask(player, "WorldStrike", live.key, 0) then
			landed += 1
		end
		Roblox.run(1 / 30)
	end
	assert(landed <= 2, `{landed} strikes in 3 seconds`)
	-- a player who hits once and idles makes it bigger by one share, which one other can still bring down in its time
	local shares = Config.world.life / Config.world.strikeEvery * Config.world.points.tap / Config.world.hpPerPlayer
	assert(shares >= 7, `one player can make up for {shares} idle ones`)
	local key = live.key
	live.endsAt = -math.huge
	Roblox.run(0.5)
	equal(select(2, ask(player, "WorldStrike", key, 0)), "gone")
	leave(player)
end)

test("a flood of requests is cut down, and stops costing the others", function()
	local cheater, honest = join(), join()
	sent.State = 0
	local from = realClock()
	for _ = 1, 10 do
		for _ = 1, 500 do
			ask(cheater, "Equip", "JadeSaber")
			ask(cheater, "GetState")
			hold(cheater, "JellySpirit")
		end
		Roblox.run(0.1)
	end
	print(`  15000 requests took {math.floor((realClock() - from) * 1000)} ms and sent {sent.State} States`)
	assert(sent.State < 150, `{sent.State} full States in one second`)
	assert(ask(honest, "Equip", "JadeSaber"), "the others are served")
	Roblox.run(5)
	assert(ask(cheater, "Equip", "JadeSaber"), "and the flood is forgiven")
	leave(cheater)
	leave(honest)
end)

test("an honest burst after a frozen connection gets through", function()
	local player = join()
	for index = 1, 40 do
		assert(ask(player, "Equip", "JadeSaber"), `call {index}`)
	end
	leave(player)
end)

-- Everything that is still switched off in Config, switched on for one test.
local function switchedOn(body: () -> ())
	Config.attachments.on, Config.daily.on = true, true
	local ok, problem = xpcall(body, debug.traceback)
	Config.attachments.on, Config.daily.on = false, false
	if not ok then
		error(problem, 0)
	end
end
local function give(price: number, body: () -> ())
	local prices, regions = {}, {}
	for _, entry in Config.attachments.list do
		prices[entry.id], regions[entry.id] = entry.price, entry.region
		entry.price, entry.region = price, nil
	end
	body()
	for _, entry in Config.attachments.list do
		entry.price, entry.region = prices[entry.id], regions[entry.id]
	end
end

test("switched off, attachments and daily tasks answer bad and send nothing", function()
	local player = join()
	give(0, function()
		equal(select(2, ask(player, "Buy", "attachment", "OniHorn")), "bad")
	end)
	equal(select(2, ask(player, "Fit", "JadeSaber", 1, "OniHorn")), "bad")
	equal(select(2, ask(player, "Fit", "JadeSaber", 1)), "bad")
	equal(select(2, ask(player, "Daily", "beat")), "bad")
	local now = state(player)
	equal(now.attachments, nil)
	equal(now.daily, nil)
	leave(player)
end)

test("switched on, odd arguments still change nothing", function()
	switchedOn(function()
		local player = join()
		give(0, function()
			assert(ask(player, "Buy", "attachment", "OniHorn"))
			equal(select(2, ask(player, "Buy", "attachment", "OniHorn")), "owned")
		end)
		equal(select(2, ask(player, "Buy", "attachment", "LuckyCat")), "sealed")
		local before = state(player)
		for _, a in ODD do
			equal(ask(player, "Buy", "attachment", a), false)
			equal(ask(player, "Daily", a), false)
			equal(ask(player, "Fit", a, 1, "OniHorn"), a == "JadeSaber", "weapon")
			if a ~= 1 then
				equal(ask(player, "Fit", "JadeSaber", a, "OniHorn"), false, "socket")
			end
			equal(ask(player, "Fit", "JadeSaber", 2, a), false, "attachment")
			Roblox.run(0.3)
		end
		local after = state(player)
		equal(after.power, before.power)
		equal(after.gold, before.gold)
		equal(table.concat(after.attachments.fitted.JadeSaber, "+"), "OniHorn+")
		-- one attachment never counts twice on a weapon
		assert(ask(player, "Fit", "JadeSaber", 2, "OniHorn"))
		equal(table.concat(state(player).attachments.fitted.JadeSaber, "+"), "+OniHorn")
		leave(player)
	end)
end)

test("what attachments add stays inside the checks: reach, boss pace, one soul", function()
	switchedOn(function()
		local player = veteran()
		give(0, function()
			for _, id in { "PhoenixFeather", "DemonMask" } do
				assert(ask(player, "Buy", "attachment", id))
			end
		end)
		local king = Rules.species(Config, "ForestKing")
		local hp = king.hp
		local plain = Rules.damage(Config, state(player).power, "JadeSaber", "tap")
		-- the mask alone is a little short, and the feather makes up for it
		king.hp = math.floor(plain * 1.25 * 1.1)
		Roblox.run(Config.timing.winCooldown)
		stand(player, V.new(0, 4, 300))
		equal(select(2, ask(player, "Strike", "ForestKing", 0)), "far")
		equal(state(player).attachments.charge.PhoenixFeather, 5, "a refused strike uses no charge")
		stand(player, near("ForestKing"))
		local ok, result = ask(player, "Strike", "ForestKing", 0)
		assert(ok and result.win and result.second, "the feather did not save it")
		equal(result.damage, king.hp)
		equal(state(player).attachments.charge.PhoenixFeather, 0)
		equal(ask(player, "Strike", "ForestKing", 0), false, "a soul is waiting")
		assert(ask(player, "Choose", result.catch.id, "absorb"))
		equal(ask(player, "Choose", result.catch.id, "absorb"), false)
		king.hp = 1
		Roblox.run(Config.timing.winCooldown - 1)
		equal(select(2, ask(player, "Strike", "ForestKing", 0)), "busy", "a second chance is a win like any other")
		Roblox.run(Config.timing.bossCooldown)
		assert(ask(player, "Strike", "ForestKing", 0))
		king.hp = hp
		leave(player)
	end)
end)

test("a task is paid once, also around a rejoin while the store is down", function()
	switchedOn(function()
		local list = Config.daily.tasks
		Config.daily.tasks = { { id = "beat", group = "beat", need = 1, name = "beat" } } :: any
		local player = join()
		give(0, function()
			assert(ask(player, "Buy", "attachment", "OniHorn"))
		end)
		assert(ask(player, "Choose", win(player, "JellySpirit").catch.id, "absorb"))
		local before = state(player)
		equal(before.daily[1].have, 1)
		assert(ask(player, "Daily", "beat"))
		equal(select(2, ask(player, "Daily", "beat")), "gone")
		equal(state(player).gold, before.gold + before.daily[1].reward)
		storeDown = true
		leave(player)
		equal(select(2, ask(player, "Daily", "beat")), "busy")
		local again = join(player.UserId)
		Roblox.run(30)
		equal(select(2, ask(again, "Daily", "beat")), "busy", "not before the last save is in")
		storeDown = false
		Roblox.run(30)
		equal(select(2, ask(again, "Daily", "beat")), "gone")
		local after = state(again)
		equal(after.gold, before.gold + before.daily[1].reward)
		equal(after.attachments.fitted.JadeSaber[1], "OniHorn")
		leave(again)
		Config.daily.tasks = list
	end)
end)

test("the new requests share the limit of the old ones", function()
	switchedOn(function()
		local player = join()
		give(0, function()
			assert(ask(player, "Buy", "attachment", "OniHorn"))
		end)
		Roblox.run(5)
		local fitted, refused = 0, 0
		for index = 1, 300 do
			if ask(player, "Fit", "JadeSaber", index % 2 + 1, "OniHorn") then
				fitted += 1
			end
			if select(2, ask(player, "Daily", "nothing")) == "busy" then
				refused += 1
			end
		end
		assert(fitted <= Config.limits.burst, `{fitted} in one moment`)
		assert(refused > 200, `{refused} refused`)
		equal(ask(player, "GetState"), nil, "the same purse")
		leave(player)
	end)
end)

test("coming and going leaves nothing behind", function()
	-- the same instance each time: the stand-in for Roblox never lets go of one, which would drown what the server keeps
	local player = join(4242)
	leave(player)
	local function visit(count: number)
		for _ = 1, count do
			player.CharacterAdded = signal()
			player.Parent = players
			players.PlayerAdded:Fire(player)
			Roblox.run(0.1)
			ask(player, "Strike", "JellySpirit", 0)
			leave(player)
		end
		-- the autosave of a closed session wakes once more
		Roblox.run(70)
		lastState = {}
		collectgarbage()
		collectgarbage()
	end
	visit(50)
	local before = gcinfo()
	visit(300)
	local grown = gcinfo() - before
	print(`  300 visits by one player left {grown} KB`)
	assert(grown < 300, `{grown} KB`)
end)

print(`attack: {passed} passed, {failed} failed`)
if failed > 0 then
	error("attack tests failed", 0)
end
