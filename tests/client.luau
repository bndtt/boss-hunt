-- sh tests/client.sh
-- The client's own logic at awkward moments, with everything around the module under test replaced.
local Roblox = require("./roblox")
local arguments = { ... }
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

-- NEXT

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed")
end
