-- sh tests/daily.sh
-- Runs the real server script with daily tasks off and then on: what is wired to what.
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
			return store.update(key, transform)
		end,
	}
end
-- a script gives no value back, which the module loader cannot remember: loaded once here
pcall(Roblox.require, "server/Main")
pcall(Roblox.require, "server/Dev")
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

local function strike(player: any, species: string, held: number): any
	player.Character.HumanoidRootPart.Position = Layout.herd("Forest", 1) + V.new(0, 3, 0)
	net.Hold.OnServerEvent:Fire(player, species)
	Roblox.run(held)
	local ok, result = net.Strike.OnServerInvoke(player, species, held)
	assert(ok, tostring(result))
	return result
end
local function state(player: any): any
	return net.GetState.OnServerInvoke(player)
end
local function round(player: any, held: number, mode: string)
	local result = strike(player, "JellySpirit", held)
	assert(net.Choose.OnServerInvoke(player, result.catch.id, mode))
	Roblox.run(4)
end
local function have(player: any, id: string): any
	for _, task in state(player).daily do
		if task.id == id then
			return task
		end
	end
	return nil
end

test("off: the request answers bad, no State speaks of it", function()
	local player = join()
	equal(state(player).daily, nil)
	for _, id in { "beat", 5, {}, "" } :: { any } do
		local ok, reason = net.Daily.OnServerInvoke(player, id)
		equal(ok, false)
		equal(reason, "bad")
	end
	round(player, 0.6, "absorb")
	equal(lastState[player].daily, nil)
	leave(player)
end)

Config.daily.on = true
local function only(...: string)
	Config.daily.tasks = {}
	for index, id in { ... } do
		table.insert(Config.daily.tasks, { id = id, group = tostring(index), need = 2, name = id })
	end
end

test("on: strikes, choices and claims arrive, and rejoining keeps them", function()
	only("beat", "perfect", "farm")
	local player = join()
	equal(#state(player).daily, 3)
	round(player, 0.6, "farm")
	equal(have(player, "beat").have, 1)
	equal(have(player, "perfect").have, 1)
	equal(have(player, "farm").have, 1)
	equal(net.Daily.OnServerInvoke(player, "beat"), false)
	round(player, 0, "absorb")
	equal(have(player, "beat").have, 2)
	equal(have(player, "farm").have, 1)
	local before = state(player).gold
	assert(net.Daily.OnServerInvoke(player, "beat"))
	local gained = state(player).gold - before
	assert(gained >= 50 and gained < 60, `gained {gained}`)
	local ok, reason = net.Daily.OnServerInvoke(player, "beat")
	equal(ok, false)
	equal(reason, "gone")
	leave(player)
	Roblox.run(1)
	local again = join(player.UserId)
	equal(have(again, "beat").claimed, true)
	equal(have(again, "farm").have, 1)
	leave(again)
end)

test("on: farm gold moves the gold task, and the day turns while playing", function()
	Config.daily.on = false
	local player = join()
	round(player, 0, "farm")
	Config.daily.on = true
	only("gold")
	Config.daily.tasks[1].need = 0
	Roblox.run(1.5)
	local task = have(player, "gold")
	assert(task, "switched on while playing gives the tasks")
	local need = task.need
	local rate = state(player).goldPerSec
	assert(need > 0 and need <= rate * 300)
	Roblox.run(10)
	assert(have(player, "gold").have >= 9 * rate, `only {have(player, "gold").have}`)
	Roblox.run(400)
	equal(have(player, "gold").have, need)
	local time = probe.os.time
	probe.os.time = function() return time() + 86400 end
	lastState[player] = nil
	Roblox.run(1.5)
	assert(lastState[player] and lastState[player].daily, "nobody told the client of the new day")
	assert(have(player, "gold").have < 5 * rate)
	probe.os.time = time
	leave(player)
end)

test("on: a third strike at the world boss counts and is told", function()
	only("world")
	Config.daily.tasks[1].need = 1
	local player = join()
	leave(player)
	equal(player.Parent, nil)
	local seals = Config.regions[1].species
	local helper = join()
	Config.daily.on = false
	-- the task wants three creatures beaten, which takes too long here
	local strongest = seals[3]
	seals[3] = seals[1]
	round(helper, 0, "absorb")
	Config.daily.on = true
	Roblox.run(1.5)
	leave(helper)
	Roblox.run(1)
	Config.daily.tasks[1].group = "again"
	local fighter = join(helper.UserId)
	seals[3] = strongest
	local task = state(fighter).daily and have(fighter, "world")
	assert(task, "no world task")
	fighter.Character.HumanoidRootPart.Position = Layout.WORLD_BOSS.Position
	WorldBoss.ring(WorldBoss.live, 1)
	Roblox.run(2)
	for count = 1, 3 do
		equal(have(fighter, "world").have, 0)
		lastState[fighter] = nil
		local ok, result = net.WorldStrike.OnServerInvoke(fighter, WorldBoss.live.key, 0)
		assert(ok, tostring(result))
		equal(lastState[fighter] ~= nil, count == 3, "told")
		Roblox.run(2.1)
	end
	equal(have(fighter, "world").have, 1)
	leave(fighter)
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("daily server tests failed", 0)
end
