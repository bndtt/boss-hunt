-- sh tests/together.sh
-- The real server with several players at once. Each has the real client modules that show the others, the rare spawns
-- and the world boss; what they would draw is counted instead.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
local real: { [string]: string } = {}
for i = 1, #arguments, 2 do
	real[arguments[i]] = arguments[i + 1]
	Roblox.source(arguments[i], arguments[i + 1])
end
local task, V = Roblox.task, Roblox.Vector3

Roblox.source("server/Probe", "return { game = game, os = os, Instance = Instance }")
Roblox.source("shared/World", { build = function() end })
local probe = Roblox.require("server/Probe")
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
				task.spawn(f, ...)
			end
		end,
	}
end
local function copy(value: any): any
	if type(value) ~= "table" or getmetatable(value) then
		return value
	end
	local result = {}
	for key, inside in value do
		result[key] = copy(inside)
	end
	return result
end

-- ---------------------------------------------------------------- the wire
-- What a client has been sent, kept until it listens, as Roblox does for one that is still loading.
type Client = any
local clients: { [any]: Client } = {}
local function deliver(client: Client, name: string, ...: any)
	local listener = client.listeners[name]
	local packed = table.pack(...)
	for index = 1, packed.n do
		packed[index] = copy(packed[index])
	end
	if listener then
		task.spawn(listener, table.unpack(packed, 1, packed.n))
	else
		client.waiting[name] = client.waiting[name] or {}
		table.insert(client.waiting[name], packed)
	end
end
probe.Instance.new = function(class: string): any
	local made = Roblox.new(class)
	if class == "RemoteEvent" then
		made.OnServerEvent = signal()
		made.FireClient = function(self, player, ...)
			local client = clients[player]
			if client then
				deliver(client, self.Name, ...)
			end
		end
		made.FireAllClients = function(self, ...)
			for _, client in clients do
				deliver(client, self.Name, ...)
			end
		end
	end
	return made
end

local players = Roblox.new("Players")
players.PlayerAdded, players.PlayerRemoving = signal(), signal()
local json: { any } = {}
local apart: { [string]: boolean } = {}
local storage = probe.game:GetService("ReplicatedStorage")
local original = probe.game.GetService
local wire: any = nil -- the ReplicatedStorage of the client that is loading now
local services: { [string]: any } = {
	Players = players,
	PhysicsService = {
		RegisterCollisionGroup = function() end,
		CollisionGroupSetCollidable = function(_, a, b, value) apart[`{a} {b}`] = not value end,
	},
	HttpService = {
		JSONEncode = function(_, value)
			table.insert(json, copy(value))
			return `json{#json}`
		end,
		JSONDecode = function(_, text)
			return copy(json[tonumber(text:sub(5)) :: number])
		end,
		GenerateGUID = function() return "server" end,
	},
}
local run = original(probe.game, "RunService")
run.IsStudio = function() return false end
probe.game.GetService = function(self, name)
	if name == "ReplicatedStorage" and wire then
		return wire
	end
	return services[name] or original(self, name)
end
probe.game.JobId = "job"
probe.game.CreatorType, probe.game.CreatorId = Roblox.Enum.CreatorType.User, 999
probe.game.BindToClose = function() end

local Config, Rules, Layout = Roblox.require("shared/Config"), Roblox.require("shared/Rules"), Roblox.require("shared/Layout")
Roblox.require("shared/Tune")
-- a new player beats these with one tap
Rules.species(Config, "WildBoar").hp = 1
local WorldBoss = Roblox.require("server/WorldBoss")
pcall(Roblox.require, "server/Main")
pcall(Roblox.require, "server/Dev")
pcall(Roblox.require, "server/Bodies")
local net = storage.BossHunt.Net

-- ---------------------------------------------------------------- the clients
local function quiet(known: any): any
	return setmetatable(known, { __index = function() return function() end end })
end
local CLIENT = { "Net", "Store", "Wander", "Neighbours", "RareSpawns", "WorldBosses", "Farm", "Board", "OthersWeapons" }
local board = Roblox.new("Folder")
board.Name = "Scenery"
board.Parent = Roblox.workspace
local face = Roblox.new("Part")
face.Name = "BoardFace"
face.Size = V.new(8, 6, 0.1)
face.Parent = board

-- Starts this player's own copy of the client.
local function load(client: Client)
	local player = client.player
	client.drawn, client.shows, client.card, client.bar, client.notice = {}, 0, nil, nil, nil
	client.rares, client.ends, client.hands, client.equips = {}, {}, {}, 0
	local own = Roblox.new("Folder")
	for _, remote in net:GetChildren() do
		local mine = Roblox.new(remote.ClassName)
		mine.Name = remote.Name
		mine.Parent = own
		mine.OnClientEvent = {
			Connect = function(_, listener)
				client.listeners[remote.Name] = listener
				local waiting = client.waiting[remote.Name] or {}
				client.waiting[remote.Name] = nil
				for _, packed in waiting do
					task.spawn(listener, table.unpack(packed, 1, packed.n))
				end
			end,
		}
		mine.InvokeServer = function(_, ...)
			return remote.OnServerInvoke(player, ...)
		end
		mine.FireServer = function(_, ...)
			remote.OnServerEvent:Fire(player, ...)
		end
	end
	wire = {
		WaitForChild = function()
			return {
				WaitForChild = function(_, name)
					return if name == "Net" then own else storage.BossHunt:FindFirstChild(name)
				end,
			}
		end,
	}
	local stubs = {
		["client/Game/Data"] = { Config = Config, Rules = Rules, Layout = Layout },
		["client/Game/Fx"] = quiet({
			buildCreature = function(species)
				task.wait(client.slow or 0)
				local creature = { species = species, height = 6, radius = 3 }
				client.drawn[creature] = true
				return creature
			end,
			creature = function(creature, method)
				if method == "destroy" then
					client.drawn[creature] = nil
				end
			end,
			equip = function(character, weapon)
				client.hands[character] = weapon
				client.equips += 1
			end,
			height = function() return 6 end,
			radius = function() return 3 end,
			rareBeam = function() return function() end end,
			worldShow = function()
				client.shows += 1
				return { position = Layout.WORLD_BOSS.Position }
			end,
			worldEnd = function(_, how) table.insert(client.ends, how) end,
		}),
		["client/Game/Flow"] = quiet({
			isBusy = function() return client.busy == true end,
			perform = function(body) body(function() return true end) end,
		}),
		["client/Game/Project"] = {},
		["client/Game/Targets"] = quiet({
			addRare = function(rare) client.rares[rare.id] = true end,
			removeRare = function(id) client.rares[id] = nil end,
		}),
		["client/ui/Kit"] = quiet({
			new = function(class, _, parent)
				local made = Roblox.new(class)
				made.Parent = parent
				return made
			end,
			box = function() return Roblox.new("Frame") end,
			panel = function() return Roblox.new("Frame") end,
			text = function() return Roblox.new("TextLabel") end,
		}),
		["client/ui/Icons"] = quiet({}),
		["client/ui/Tags"] = quiet({
			anchor = function() return Roblox.new("Part") end,
			create = function() return Roblox.new("Frame") end,
			isVisible = function() return true end,
		}),
		["client/ui/Theme"] = quiet({ gold = 1, white = 1, red = 1, panel = 1, ink = 1 }),
		["client/ui/Format"] = { short = tostring },
		["client/ui/Popup"] = quiet({}),
		["client/ui/Sfx"] = quiet({}),
		["client/ui/Hud"] = quiet({}),
		["client/ui/WorldBar"] = quiet({
			bar = function(show) client.bar = show end,
			card = function(show) client.card = show end,
		}),
		["client/ui/RareNotice"] = quiet({
			show = function(species) client.notice = { species = species } end,
			update = function(seconds) client.notice.seconds = seconds end,
			hide = function() client.notice = nil end,
		}),
	}
	for name, stub in stubs do
		Roblox.source(name, stub)
		Roblox.forget(name)
	end
	-- the board only draws, so what it ranks is read here
	local ranked = setmetatable({
		board = function(list, limit)
			client.board = Rules.board(list, limit)
			return client.board
		end,
	}, { __index = Rules })
	stubs["client/Game/Data"].Rules = ranked
	players.LocalPlayer = player
	for _, name in CLIENT do
		Roblox.source(`client/Game/{name}`, real[`client/Game/{name}`])
		Roblox.forget(`client/Game/{name}`)
	end
	local loaded = {}
	for _, name in CLIENT do
		loaded[name] = Roblox.require(`client/Game/{name}`)
	end
	client.game = loaded
	local function apply(state: any)
		client.state = state
		loaded.Farm.sync(state)
	end
	loaded.Store.changed(apply)
	for _, name in { "Neighbours", "RareSpawns", "WorldBosses", "Farm", "Board", "OthersWeapons" } do
		loaded[name].start()
	end
	if loaded.Store.get() then
		task.spawn(apply, loaded.Store.get())
	end
	wire = nil
	Roblox.run(0.2)
end

local nextId = 100
type Joining = { id: number?, loading: number?, slow: number? }
local function join(how: Joining?): Client
	local options: any = how or {}
	nextId += 1
	local player = Roblox.new("Player")
	player.Name, player.DisplayName = `Player{nextId}`, `Player{nextId}`
	player.UserId = options.id or nextId
	player.CharacterAdded = signal()
	local character, humanoid, root = Roblox.new("Model"), Roblox.new("Humanoid"), Roblox.new("Part")
	humanoid.Health = 100
	root.Name = "HumanoidRootPart"
	local hand = Roblox.new("Part")
	hand.Name = "RightHand"
	hand.Parent = character
	humanoid.Parent, root.Parent = character, character
	character.DescendantAdded = signal()
	player.Character = character
	player.Parent = players
	local client: Client = { player = player, listeners = {}, waiting = {}, slow = options.slow }
	clients[player] = client
	players.PlayerAdded:Fire(player)
	Roblox.run(options.loading or 0.2)
	load(client)
	return client
end
local function leave(client: Client)
	-- Roblox still lists the player while this runs
	players.PlayerRemoving:Fire(client.player)
	client.player.Parent = nil
	clients[client.player] = nil
	client.busy = true
	Roblox.run(0.3)
end
local function stand(client: Client, at: any)
	client.player.Character.HumanoidRootPart.Position = at
	client.player.Character.CFrame = Roblox.CFrame.new(at)
end
local function win(client: Client, species: string): any
	local region, step = Rules.place(Config, species)
	stand(client, Layout.herd(region.id, step) + V.new(20, 3, 10))
	Roblox.run(12)
	client.game.Net.hold(species)
	Roblox.run(0.6)
	local ok, result = client.game.Net.strike(species, 0.6)
	assert(ok, `strike at {species}: {result}`)
	assert(result.win, `{species} was not beaten`)
	return result
end
local function farm(client: Client, species: string): string
	local catch = win(client, species).catch
	assert(client.game.Net.choose(catch.id, "farm"))
	stand(client, V.new(0, 4, 12))
	return catch.id
end
local function drawn(client: Client): number
	local count = 0
	for _ in client.drawn do
		count += 1
	end
	return count
end
local function atBoss(client: Client)
	stand(client, Layout.WORLD_BOSS.Position + V.new(0, 4, -40))
end
local function callBoss(bell: number?): any
	local live = WorldBoss.live
	if live.phase ~= "wait" then
		live.endsAt = -math.huge
		Roblox.run(1)
	end
	assert(WorldBoss.ring(live, bell or 0), "it can be called")
	Roblox.run(1)
	return live
end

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
	for _, client in table.clone(clients) do
		leave(client)
	end
	Roblox.run(1)
end
local function equal(actual: any, expected: any, label: string)
	if actual ~= expected then
		error(`{label}: expected {expected}, got {actual}`, 2)
	end
end

test("both farms are drawn for both, and follow what their owners do", function()
	local one, two = join(), join()
	assert(one.player:GetAttribute("Plot") ~= two.player:GetAttribute("Plot"), "a plot each")
	local first = farm(one, "JellySpirit")
	farm(one, "JellySpirit")
	farm(two, "WildBoar")
	Roblox.run(3)
	equal(drawn(one), 3, "drawn for one")
	equal(drawn(two), 3, "drawn for two")
	assert(one.game.Net.retire(first))
	Roblox.run(1)
	equal(drawn(one), 2, "drawn for one after retiring")
	equal(drawn(two), 2, "drawn for two after retiring")
	equal(#one.state.residents, 1, "residents of one")
	equal(#two.state.residents, 1, "residents of two")
	-- the board is the same for both
	Roblox.run(2)
	equal(#one.board, 2, "rows")
	equal(one.board[1].userId, two.board[1].userId, "first")
	equal(one.board[1].gold, math.max(one.player:GetAttribute("FarmGold"), two.player:GetAttribute("FarmGold")), "gold")
end)

test("a farm is drawn once for a player who joins later, whose models load slowly", function()
	local one = join()
	farm(one, "JellySpirit")
	farm(one, "WildBoar")
	local late = join({ loading = 8, slow = 2 })
	Roblox.run(8)
	equal(drawn(late), 2, "drawn for the late one")
	local gone = one.state.residents[1].id
	assert(one.game.Net.retire(gone))
	Roblox.run(1)
	equal(drawn(late), 1, "after retiring")
end)

test("a plot is given back and cleared, and shows its next owner's farm only", function()
	local one, two = join(), join()
	farm(one, "JellySpirit")
	Roblox.run(1)
	equal(drawn(two), 1, "drawn for two")
	local plot, id = one.player:GetAttribute("Plot"), one.player.UserId
	leave(one)
	equal(drawn(two), 0, "after one has left")
	local three = join()
	equal(three.player:GetAttribute("Plot"), plot, "the plot is used again")
	Roblox.run(1)
	equal(drawn(two), 0, "nothing on it")
	equal(#two.board, 2, "rows")
	-- back again, on another plot, with the same farm
	local again = join({ id = id })
	Roblox.run(2)
	local taken = {}
	for _, client in { two, three, again } do
		local index = client.player:GetAttribute("Plot")
		assert(index and not taken[index], "a plot of its own")
		taken[index] = true
	end
	equal(drawn(two), 1, "the farm is back")
	equal(drawn(three), 1, "for the new one as well")
	equal(drawn(again), 1, "and for its owner")
end)

test("eight players each get a plot and see all farms", function()
	local all, taken = {}, {}
	for index = 1, Layout.PLOT_COUNT do
		all[index] = join()
		local plot = all[index].player:GetAttribute("Plot")
		assert(plot and not taken[plot], `player {index} has plot {plot}`)
		taken[plot] = true
	end
	farm(all[1], "JellySpirit")
	farm(all[8], "WildBoar")
	Roblox.run(3)
	for index, client in all do
		equal(drawn(client), 2, `drawn for player {index}`)
		equal(#client.board, 8, "rows")
	end
end)

test("a player who comes while another is leaving a full server gets the plot", function()
	local all = {}
	for index = 1, Layout.PLOT_COUNT do
		all[index] = join()
	end
	local extra = join()
	leave(all[3])
	Roblox.run(1)
	assert(extra.player:GetAttribute("Plot"), "no plot")
end)

local function waitForRare(client: Client): any
	for _ = 1, 400 do
		if client.notice then
			return client.notice
		end
		Roblox.run(2)
	end
	error("no rare came")
end

test("a rare spawn is there for both, and each beats it once", function()
	local one, two = join(), join()
	waitForRare(one)
	Roblox.run(0.5)
	local id = next(one.rares)
	assert(id and two.rares[id], "both see it")
	one.game.RareSpawns.done(id)
	equal(one.rares[id], nil, "gone for the one who beat it")
	equal(two.rares[id], true, "still there for the other")
	Roblox.run(Config.rare.life + 1)
	equal(two.rares[id], nil, "gone for all when its time is up")
end)

test("a slow loader who joins during a rare spawn sees the true seconds", function()
	local one = join()
	waitForRare(one)
	Roblox.run(3)
	local late = join({ loading = 12 })
	Roblox.run(0.5)
	assert(late.notice, "seen by the late one")
	assert(math.abs(late.notice.seconds - one.notice.seconds) < 1, `{late.notice.seconds} seconds left instead of {one.notice.seconds}`)
end)

test("a slow loader who joins during the bell or the fight sees the true seconds", function()
	local one = join()
	callBoss(40)
	local late = join({ loading = 15 })
	Roblox.run(0.5)
	assert(math.abs(late.card.seconds - one.card.seconds) < 1, `bell: {late.card.seconds} instead of {one.card.seconds}`)
	Roblox.run(30)
	equal(late.shows, 1, "it stepped out once")
	local later = join({ loading = 15 })
	Roblox.run(0.5)
	equal(later.shows, 1, "it stands there")
	assert(math.abs(later.card.seconds - one.card.seconds) < 1, `fight: {later.card.seconds} instead of {one.card.seconds}`)
end)

test("two last hits in one moment: one ending, and a soul for each who earned it", function()
	local one, two = join(), join()
	local live = callBoss()
	atBoss(one)
	atBoss(two)
	for _ = 1, 2 do
		assert(one.game.Net.worldStrike(live.key, 0))
		assert(two.game.Net.worldStrike(live.key, 0))
		Roblox.run(Config.world.strikeEvery + 0.1)
	end
	equal(live.max, 2 * Config.world.hpPerPlayer, "health for two")
	equal(one.bar.max, two.bar.max, "the same bar")
	equal(one.bar.hp, two.bar.hp, "the same health")
	-- both need their third strike, and the first of them to arrive ends it
	live.damage = live.max - 1
	local answers = {}
	for index, client in { one, two } do
		task.spawn(function()
			answers[index] = { client.game.Net.worldStrike(live.key, 0) }
		end)
	end
	equal(answers[1][1], true, "the first")
	equal(answers[2][1], false, "the second")
	equal(answers[2][2], "gone", "the second")
	Roblox.run(1)
	equal(one.ends[1], "fall", "falls for one")
	equal(two.ends[1], "fall", "falls for two")
	equal(#one.ends + #two.ends, 2, "once each")
	assert(one.state.pending, "a soul for the first")
end)

test("a fighter who leaves takes along what was still theirs to do, and the other can finish", function()
	local one, two = join(), join()
	local live = callBoss()
	atBoss(one)
	atBoss(two)
	assert(one.game.Net.worldStrike(live.key, 0))
	assert(two.game.Net.worldStrike(live.key, 0))
	Roblox.run(0.5)
	leave(two)
	Roblox.run(0.5)
	equal(one.bar.max, Config.world.hpPerPlayer + 1, "health after leaving")
	for _ = 1, 5 do
		Roblox.run(Config.world.strikeEvery + 0.1)
		assert(one.game.Net.worldStrike(live.key, 0))
	end
	Roblox.run(1)
	equal(one.ends[1], "fall", "it falls")
	assert(one.state.pending, "and leaves a soul")
end)

test("leaving in the middle of a fight or with a soul open disturbs nobody, and the soul is still there", function()
	local one, two = join(), join()
	two.game.Net.hold("WildBoar")
	local catch = win(one, "JellySpirit").catch
	local id = one.player.UserId
	leave(one)
	win(two, "WildBoar")
	assert(two.game.Net.choose(two.state.pending.id, "farm"))
	local again = join({ id = id })
	Roblox.run(2)
	equal(again.state.pending.id, catch.id, "the soul")
	equal(#two.state.residents, 1, "the other's farm")
end)

test("both strike the same kind of creature at once: each has its own", function()
	local one, two = join(), join()
	local region, step = Rules.place(Config, "JellySpirit")
	for _, client in { one, two } do
		stand(client, Layout.herd(region.id, step) + V.new(20, 3, 10))
	end
	Roblox.run(2)
	local a, first = one.game.Net.strike("JellySpirit", 0)
	local b, second = two.game.Net.strike("JellySpirit", 0)
	assert(a and b and first.win and second.win, "both win")
	assert(one.state.pending.id == first.catch.id and two.state.pending.id == second.catch.id, "each its own soul")
end)

test("a farm whose attributes come late, or in another order, is drawn all the same", function()
	local one, two = join(), join()
	farm(one, "JellySpirit")
	local plot, list = one.player:GetAttribute("Plot"), one.player:GetAttribute("Farm")
	one.player:SetAttribute("Plot", nil)
	one.player:SetAttribute("Farm", nil)
	Roblox.run(1)
	equal(drawn(two), 0, "with nothing known")
	one.player:SetAttribute("Farm", list)
	Roblox.run(1)
	equal(drawn(two), 0, "without a plot")
	one.player:SetAttribute("Plot", plot)
	Roblox.run(1)
	equal(drawn(two), 1, "with both")
end)

test("everyone sees the weapon in the others' hands, also after a change and a new body", function()
	local one = join()
	local two = join({ loading = 3 })
	Roblox.run(1)
	equal(two.hands[one.player.Character], "JadeSaber", "seen by the later one")
	equal(one.hands[two.player.Character], "JadeSaber", "seen by the first")
	equal(one.hands[one.player.Character], nil, "one's own is not its business")
	local spear = Rules.weapon(Config, "SunSpear")
	local price = spear.price
	spear.price = 0
	assert(one.game.Net.buy("weapon", "SunSpear"))
	spear.price = price
	Roblox.run(1)
	equal(two.hands[one.player.Character], "SunSpear", "after buying")
	local body = one.player.Character:Clone()
	body:FindFirstChild("RightHand"):Destroy()
	one.player.Character = body
	Roblox.run(1)
	equal(two.hands[body], nil, "a body without hands yet")
	local hand = Roblox.new("Part")
	hand.Name, hand.Parent = "RightHand", body
	Roblox.run(1)
	equal(two.hands[body], "SunSpear", "the new body")
	equal(two.equips, 3, "drawn once each time")
end)

test("two bodies on the same spot do not push each other", function()
	local one, two = join(), join()
	local a, b = one.player.Character.RightHand, two.player.Character.RightHand
	assert(a.CollisionGroup and apart[`{a.CollisionGroup} {b.CollisionGroup}`], "they collide")
	local hat = Roblox.new("Part")
	one.player.Character.DescendantAdded:Fire(hat)
	equal(hat.CollisionGroup, a.CollisionGroup, "a hat that comes later")
end)

-- NEXT

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
