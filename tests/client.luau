-- sh tests/client.sh
-- The client's own logic at awkward moments, with everything around the module under test replaced.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
local real: { [string]: string } = {}
for i = 1, #arguments, 2 do
	real[arguments[i]] = arguments[i + 1]
end
local task, Vector3, Enum = Roblox.task, Roblox.Vector3, Roblox.Enum

-- Answers every call it was not told about with nothing, and counts them.
local function fake(known: any?): any
	local calls: { [string]: number } = {}
	return setmetatable(known or {}, {
		__index = function(_, key)
			if key == "calls" then
				return calls
			end
			return function()
				calls[key] = (calls[key] or 0) + 1
			end
		end,
	})
end
local silent = function() return false end
Roblox.source("client/fx/OwnSound", { hit = silent, play = function() end, has = silent, step = function() end, volume = function() return 1 end, name = function() end })
Roblox.source("client/Game/Music", { available = function() return true end, hush = function() end, start = function() end, isOn = silent, setOn = function() end })
local function use(path: string, stubs: { [string]: any }): any
	for name, stub in stubs do
		Roblox.source(name, stub)
		Roblox.forget(name)
	end
	Roblox.source(path, real[path])
	Roblox.forget(path)
	return Roblox.require(path)
end
for _, name in { "Config", "Rules", "Layout", "Tune" } do
	Roblox.source(`shared/{name}`, real[`shared/{name}`])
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
end
local function equal(actual: any, expected: any, label: string)
	if actual ~= expected then
		error(`{label}: expected {expected}, got {actual}`, 2)
	end
end

local function character(): any
	local model, humanoid, root = Roblox.new("Model"), Roblox.new("Humanoid"), Roblox.new("Part")
	humanoid.Health = 100
	humanoid.Died = { Once = function() end }
	root.Name = "HumanoidRootPart"
	humanoid.Parent, root.Parent = model, model
	Roblox.player.Character = model
	return model
end

-- ---------------------------------------------------------------- rare spawns
local function rares(): any
	local world: any = { targets = {}, beams = 0, slow = 0 }
	local hear: any
	character()
	use("client/Game/RareSpawns", {
		["client/Game/Data"] = {
			Config = {},
			Rules = { regionOpen = function() return true end },
			Layout = { region = function() end, herd = function() return Vector3.zero end },
		},
		["client/Game/Net"] = { onRare = function(listener) hear = listener end },
		["client/Game/Store"] = { get = function() return {} end },
		["client/Game/Fx"] = {
			rareBeam = function()
				task.wait(world.slow)
				world.beams += 1
				return function() world.beams -= 1 end
			end,
		},
		["client/Game/Targets"] = {
			addRare = function(rare) world.targets[rare.id] = (world.targets[rare.id] or 0) + 1 end,
			removeRare = function(id) world.targets[id] = (world.targets[id] or 0) - 1 end,
		},
		["client/ui/RareNotice"] = fake(),
		["client/ui/Sfx"] = fake(),
	}).start()
	world.hear = function(...) hear(...) end
	return world
end
local RARE = { id = "r1", species = "MoonWolf", region = "Forest", step = 3, x = 0, z = 0, rarity = 3, size = 1, endsIn = 60 }

test("a rare that arrives before the models are loaded is put on the road once", function()
	local world = rares()
	world.slow = 3
	task.spawn(world.hear, RARE)
	Roblox.run(5)
	equal(world.targets.r1, 1, "creatures")
	equal(world.beams, 1, "beams")
	task.spawn(world.hear, nil, "r1")
	equal(world.targets.r1, 0, "creatures left")
	equal(world.beams, 0, "beams left")
end)

test("a rare that leaves while its beam is still loading leaves nothing behind", function()
	local world = rares()
	world.slow = 3
	task.spawn(world.hear, RARE)
	Roblox.run(1)
	task.spawn(world.hear, nil, "r1")
	Roblox.run(5)
	equal(world.targets.r1, 0, "creatures left")
	equal(world.beams, 0, "beams left")
end)

-- ---------------------------------------------------------------- pressing and tapping
local function signal(): any
	local listener: any
	return {
		Connect = function(_, f) listener = f end,
		Fire = function(_, ...) task.spawn(listener, ...) end,
	}
end
local input = Roblox.UserInputService
for _, name in { "InputBegan", "InputChanged", "InputEnded", "WindowFocusReleased", "GamepadDisconnected" } do
	input[name] = signal()
end
local function pointer(x: number, y: number): any
	return { UserInputType = Enum.UserInputType.MouseButton1, KeyCode = Enum.KeyCode.Unknown, Position = { X = x, Y = y } }
end
local function key(name: string): any
	return { UserInputType = Enum.UserInputType.Keyboard, KeyCode = (Enum.KeyCode :: any)[name], Position = { X = 0, Y = 0 } }
end

-- One creature that only keys reach, and one resident under every screen point.
local function control(): (any, any)
	character()
	local world: any = { strikes = 0, cards = 0, modal = false, busy = false }
	local module = use("client/Game/StrikeControl", {
		["client/Game/Data"] = { Config = {}, BAR_SECONDS = 1, Rules = { quality = function() return "tap" end } },
		["client/Game/Net"] = fake(),
		["client/Game/Store"] = { get = function() return { weapon = "JadeSaber" } end },
		["client/Game/Fx"] = { charge = function() return { set = function() end, stop = function() end } end },
		["client/Game/Flow"] = fake({
			isBusy = function() return world.busy end,
			strike = function() world.strikes += 1 end,
		}),
		["client/Game/Targets"] = fake({
			pick = function() return nil, math.huge end,
			nearest = function() return "boar" end,
			get = function() return { species = "WildBoar", alive = true } end,
		}),
		["client/Game/Farm"] = fake({ pick = function() return { id = "c1" }, 10 end }),
		["client/Game/Places"] = fake({ pick = function() return nil, math.huge end }),
		["client/Game/WorldBosses"] = fake({
			is = function() return false end,
			pick = function() return nil, math.huge end,
		}),
		["client/ui/Modal"] = { isOpen = function() return world.modal end, focus = function() end },
		["client/ui/TimingBar"] = fake(),
		["client/ui/Shop"] = fake(),
		["client/ui/Stats"] = fake(),
		["client/ui/Daily"] = fake(),
		["client/ui/Choice"] = fake(),
		["client/ui/RetireCard"] = fake({ open = function() world.cards += 1 end }),
		["client/ui/Reward"] = fake(),
		["client/ui/WelcomeBack"] = fake(),
		["client/ui/Book"] = fake(),
		["client/ui/Sfx"] = fake(),
		["client/ui/Popup"] = fake(),
		["client/ui/Theme"] = {},
	})
	module.start()
	return module, world
end

test("a key pressed during a tap takes over, and the next tap works again", function()
	local _, world = control()
	input.InputBegan:Fire(pointer(10, 10), false)
	input.InputBegan:Fire(key("E"), false)
	input.InputEnded:Fire(pointer(10, 10), false)
	input.InputEnded:Fire(key("E"), false)
	equal(world.strikes, 1, "strikes")
	equal(world.cards, 0, "cards opened by the tap that was given up")
	input.InputBegan:Fire(pointer(300, 200), false)
	input.InputEnded:Fire(pointer(300, 200), false)
	equal(world.cards, 1, "cards opened by the next tap")
end)

-- ---------------------------------------------------------------- fight, soul, choice
local function flow(world: any): any
	character()
	world.rewards, world.modal, world.gaining, world.souls = 0, false, false, 0
	world.state = world.state or {}
	local module = use("client/Game/Flow", {
		["client/Game/Data"] = {
			Config = { timing = { winCooldown = 0 }, world = { reach = 100 } },
			Rules = { worldBoss = function(_, id) return if id == "NineTails" then {} else nil end },
			Layout = { WORLD_BOSS = Roblox.CFrame.new(0, 0, 0) },
		},
		["client/Game/Net"] = fake({
			strike = function() return true, world.result end,
			choose = function() return true end,
		}),
		["client/Game/Store"] = { get = function() return world.state end },
		["client/Game/Fx"] = fake({
			height = function() return 6 end,
			openSoul = function() world.souls += 1 return nil end,
		}),
		["client/ui/Sparks"] = fake(),
		["client/ui/Attach"] = fake(),
		["client/Game/Safety"] = fake(),
		["client/Game/Targets"] = fake({ get = function() return { species = "ForestKing", creature = {}, position = Vector3.zero } end }),
		["client/Game/RareSpawns"] = fake(),
		["client/Game/Farm"] = fake(),
		["client/ui/Hud"] = fake({ isGaining = function() return world.gaining end }),
		["client/ui/Shop"] = fake(),
		["client/ui/Stats"] = fake(),
		["client/ui/Daily"] = fake(),
		["client/ui/Choice"] = fake({ wait = function() return "absorb" end }),
		["client/ui/RetireCard"] = fake(),
		["client/ui/Reward"] = fake({ show = function() world.rewards += 1 end }),
		["client/ui/Tags"] = fake(),
		["client/ui/Popup"] = fake(),
		["client/ui/Theme"] = {},
		["client/ui/Format"] = {},
		["client/ui/Sfx"] = fake(),
		["client/ui/Modal"] = { isOpen = function() return world.modal end, focus = function() end },
	})
	module.setHolding(function() return world.holding == true end)
	return module
end
input.InputBegan = signal()

test("the card of a new weapon waits for a press to be let go and for the player to be alive", function()
	local world: any = { result = { win = true, bonusGold = 0, reward = "JinguBang", catch = { id = "c1", species = "ForestKing" } } }
	local module = flow(world)
	world.holding = true
	task.spawn(module.strike, "boss", 0.1)
	Roblox.run(2)
	equal(world.rewards, 0, "cards during a press")
	world.holding = false
	Roblox.player.Character.Humanoid.Health = 0
	Roblox.run(1)
	equal(world.rewards, 0, "cards for a dead player")
	Roblox.player.Character.Humanoid.Health = 100
	Roblox.run(1)
	equal(world.rewards, 1, "cards")
end)

test("a world boss's soul does not cut off a press", function()
	local world: any = { state = { pending = { id = "w1", species = "NineTails" } }, holding = true }
	local module = flow(world)
	task.spawn(module.checkPending)
	equal(world.souls, 0, "souls opened during the press")
	world.holding = false
	task.spawn(module.checkPending)
	equal(world.souls, 1, "souls opened after it")
	Roblox.run(3)
	task.spawn(module.checkPending)
	equal(world.souls, 1, "souls opened in all")
end)

-- ---------------------------------------------------------------- a new State while the farm is still loading models
test("a farm that takes long to load does not close the choice with an old State", function()
	character()
	Roblox.player.CharacterAdded, Roblox.player.CharacterRemoving = signal(), signal()
	local hear: any
	local seen: { any } = {}
	local stubs: { [string]: any } = {
		["client/Game/Net"] = fake({ refresh = function() return true end }),
		["client/Game/Store"] = { get = function() return nil end, changed = function(listener) hear = listener end },
		["client/Game/Flow"] = fake({
			isBusy = function() return false end,
			dropStale = function(state) table.insert(seen, state) end,
		}),
		["client/Game/Farm"] = fake({
			sync = function(state)
				if state.slow then
					task.wait(5)
				end
			end,
		}),
	}
	for _, name in { "Fx", "Safety", "Targets", "Neighbours", "OthersWeapons", "StrikeControl", "RareSpawns", "WorldBosses", "Travel", "Places", "Board", "Guide", "LiveConfig" } do
		stubs[`client/Game/{name}`] = fake()
	end
	for _, name in { "Hud", "Shop", "Stats", "Book", "RetireCard", "Reward", "WelcomeBack", "DevMenu", "Art" } do
		stubs[`client/ui/{name}`] = fake()
	end
	use("client/Main", stubs)
	local first, second = { slow = true }, { pending = { id = "c1" } }
	task.spawn(hear, first)
	Roblox.run(1)
	task.spawn(hear, second)
	Roblox.run(6)
	equal(seen[#seen], second, "the last State the open choice was compared with")
end)

test("a resident retired while its model loads does not stay on the farm", function()
	character()
	local state: any = { residents = { { id = "a", species = "MoonWolf", rarity = 1, size = 1, gold = 1 } } }
	local built, gone = 0, 0
	Roblox.player:SetAttribute("Plot", 1)
	local farm = use("client/Game/Farm", {
		["client/Game/Data"] = { Config = {}, Layout = { plot = function() return Roblox.CFrame.new(0, 0, 0) end } },
		["client/Game/Store"] = { get = function() return state end },
		["client/Game/Fx"] = fake({
			height = function() return 6 end,
			creature = function(_, method)
				if method == "destroy" then
					gone += 1
				end
			end,
		}),
		["client/Game/Project"] = {},
		["client/Game/Wander"] = {
			radius = function() return 3 end,
			openPoint = function() return Vector3.zero end,
			create = function(catch, position)
				task.wait(3)
				built += 1
				return { catch = catch, creature = {}, position = position }
			end,
		},
		["client/ui/Kit"] = fake({ panel = function() return Roblox.new("Frame") end }),
		["client/ui/Icons"] = fake(),
		["client/ui/Tags"] = fake({
			anchor = function() return Roblox.new("Part") end,
			create = function() return Roblox.new("Frame") end,
		}),
		["client/ui/Theme"] = fake(),
		["client/ui/Format"] = fake(),
		["client/ui/Popup"] = fake(),
		["client/ui/Sfx"] = fake(),
	})
	task.spawn(farm.sync, state)
	Roblox.run(1)
	state = { residents = {} }
	task.spawn(farm.sync, state)
	Roblox.run(4)
	equal(built, 1, "built")
	equal(gone, 1, "taken away again")

	state = { residents = { { id = "b", species = "MoonWolf", rarity = 1, size = 1, gold = 1 } } }
	local over = false
	task.spawn(function()
		farm.release("b")
		over = true
	end)
	equal(over, true, "release goes on while the model loads")
	Roblox.run(4)
	equal(built, 2, "built")
end)

-- NEXT

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed")
end
