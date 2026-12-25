-- sh tests/fx.sh
-- Cuts every scene off at many moments and checks that nothing of it stays behind.
local Roblox = require("./roblox")
local arguments = { ... }
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
-- the interface only has to exist here: every call gives a frame, every colour is white
local frame = function()
	local made = Roblox.new("Frame")
	Roblox.new("UIStroke").Parent = made
	return made
end
Roblox.source("client/ui/Theme", setmetatable({ rarity = {} }, { __index = function() return {} end }))
Roblox.source("client/ui/Kit", setmetatable({}, { __index = function() return frame end }))
Roblox.source("client/ui/Modal", { apply = function() end })

Roblox.source("client/ui/Art", { set = function() end })
Roblox.source("client/ui/Icons", { make = frame })
Roblox.source("client/ui/Format", { short = tostring })

local passed, failed = 0, 0
local function test(name: string, body: () -> ())
	Roblox.errors = {}
	local thread = coroutine.create(function()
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
	end)
	coroutine.resume(thread)
	assert(coroutine.status(thread) == "dead", `{name} waits for something that never comes`)
end
local function equal(actual: any, expected: any, label: string?)
	if actual ~= expected then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

local workspace, CFrame, Vector3, task = Roblox.workspace, Roblox.CFrame, Roblox.Vector3, Roblox.task
local Clock = Roblox.require("client/fx/Clock")
local jobs = 0
local each = Clock.each
function Clock.each(job)
	jobs += 1
	local over = false
	local function ended()
		if not over then
			over = true
			jobs -= 1
		end
	end
	local stop = each(function(dt)
		local ok, done = pcall(job, dt)
		if not ok then
			table.insert(Roblox.errors, done)
		end
		if done or not ok then
			ended()
			return true
		end
		return
	end)
	return function()
		ended()
		stop()
	end
end

local Mesh = Roblox.require("client/fx/Mesh")
local Stage = Roblox.require("client/fx/Stage")
local Vfx = Roblox.require("client/fx/Vfx")
local Creatures = Roblox.require("client/fx/Creatures")
local Weapons = Roblox.require("client/fx/Weapons")
local Strikes = Roblox.require("client/fx/Strikes")
local RareBeam = Roblox.require("client/fx/RareBeam")
local Safety = Roblox.require("client/Game/Safety")
local Fx = Roblox.require("client/Game/Fx")
local Layout = Roblox.require("shared/Layout")
local Config = Roblox.require("shared/Config")

local R15 = { "Waist", "Neck", "RightShoulder", "LeftShoulder", "RightHip", "LeftHip" }
local function hunter(r6: boolean?): any
	local character = Roblox.new("Model")
	local humanoid = Roblox.new("Humanoid")
	humanoid.RigType = if r6 then Roblox.Enum.HumanoidRigType.R6 else Roblox.Enum.HumanoidRigType.R15
	humanoid.HipHeight, humanoid.Health = if r6 then 0 else 2, 100
	humanoid.Parent = character
	for _, name in { "HumanoidRootPart", if r6 then "Right Arm" else "RightHand" } do
		local part = Roblox.new("Part")
		part.Name, part.Size = name, Vector3.new(2, 2, 1)
		part.Parent = character
	end
	for _, name in if r6 then { "Neck", "Right Shoulder", "RootJoint" } else R15 do
		local joint = Roblox.new("Motor6D")
		joint.Name, joint.Transform = name, CFrame.identity
		joint.Parent = character
	end
	character.Parent = workspace
	Roblox.player.Character = character
	Safety.watch(character, humanoid)
	return character
end

test("every model loads", function()
	local names = {}
	for i = 1, #arguments, 2 do
		local name = arguments[i]:match("^client/fx/meshes/(.+)$")
		if name and not name:match("_%d$") then
			table.insert(names, name)
		end
	end
	task.spawn(Mesh.preload, names)
	Roblox.run(20)
	for _, name in names do
		equal(Mesh.ready(name), true, name)
	end
end)

local character = hunter()
local at = CFrame.new(Layout.herd("Forest", 1))
RareBeam.show(Vector3.new(40, 0, 40), 3)
Weapons.equip(character, "JadeSaber")
Stage.night(Vector3.zero, 0)
Stage.night(nil, 0)
Roblox.run(3)

type Mark = { [string]: any }
local function mark(): Mark
	return {
		world = #workspace:GetChildren(),
		bin = #Vfx.bin:GetChildren(),
		beam = #Vfx.lasting:GetChildren(),
		gui = #Stage.gui:GetChildren(),
		flash = Stage.gui.Flash.Transparency .. "/" .. (Stage.gui.Flash.BackgroundTransparency or 1),
		jobs = jobs,
		links = Roblox.PreSimulation.count,
		light = Roblox.Lighting.ExposureCompensation,
		camera = workspace.CurrentCamera.CameraType,
		active = Stage.active,
		reset = Roblox.StarterGui.reset,
		anchored = character.HumanoidRootPart.Anchored,
		speed = Clock.scale,
	}
end
local function same(before: Mark, label: string)
	for key, value in mark() do
		equal(value, before[key], `{label}, {key}`)
	end
	local held = assert(Weapons.held(character), `{label}: the hand is empty`)
	equal(held.model.Parent, workspace, `{label}, weapon in hand`)
	equal(held.rush, 1, `{label}, weapon spin`)
end

local CUT_EVERY = 0.2
-- Runs a scene again and again, each time cutting it off a little later, until it gets to its end by itself.
local function cutEverywhere(label: string, start: () -> (() -> ())?)
	local before = mark()
	local cuts, t = 0, 0
	while true do
		local ended = false
		local check: (() -> ())?
		task.spawn(function()
			check = start()
			ended = true
		end)
		Roblox.run(t)
		if not ended then
			equal(Roblox.StarterGui.reset, false, `{label}, reset button during the show`)
			cuts += 1
			Fx.abort()
		end
		equal(ended, true, `{label} gives control back`)
		Roblox.run(3)
		if check then
			check()
		end
		same(before, `{label} cut at {string.format("%.2f", t)}`)
		if #Roblox.errors > 0 then
			error(`{label} cut at {t}: {Roblox.errors[1]}`)
		end
		if cuts * CUT_EVERY < t - 1.5 * CUT_EVERY then
			break
		end
		t += CUT_EVERY
	end
	assert(cuts > 4, `{label} was over too soon`)
end

for _, weapon in Config.weapons do
	for _, full in { false, true } do
		local label = `{weapon.id} {if full then "full" else "short"}`
		test(label, function()
			Weapons.equip(character, weapon.id)
			cutEverywhere(label, function()
				local creature = Creatures.build("WildBoar", {})
				creature:setCFrame(at)
				Fx.strike({
					character = character,
					creature = creature,
					full = full,
					result = { win = true, species = "WildBoar", weapon = weapon.id, quality = "perfect", damage = 5000, hp = 240 },
				})
				return function()
					equal(creature.squash, Vector3.one, "squash")
					equal(creature.mask, nil, "white body")
					equal(creature.shake + creature.lift, 0, "shake and lift")
					equal(creature.still or creature.extra ~= nil, false, "frozen pose")
					creature:destroy()
					Vfx.clear()
				end
			end)
		end)
	end
end

local catch = { id = "1", species = "WildBoar", rarity = 5, size = 3 }
local function open(): any
	return Fx.openSoul({ character = character, from = at.Position, catch = catch })
end
test("soul opening", function()
	cutEverywhere("soul opening", function()
		Fx.dropReveal(open())
		Stage.reset()
		return nil
	end)
end)
for _, ending in { "absorb", "toFarm" } do
	test(ending, function()
		cutEverywhere(ending, function()
			local reveal
			local tapping = true
			task.spawn(function()
				while tapping do
					Fx.skip()
					task.wait()
				end
			end)
			reveal = open()
			tapping = false
			if reveal then
				(Fx :: any)[ending](reveal, at)
			end
			return nil
		end)
	end)
end

test("a scene that errors cleans up too", function()
	local before = mark()
	local creature = Creatures.build("WildBoar", {})
	creature:setCFrame(at)
	local clear = Vfx.slash
	Vfx.slash = function()
		error("broken on purpose")
	end
	local finished: boolean?
	task.spawn(function()
		finished = Fx.strike({ character = character, creature = creature, full = false, result = { win = true, species = "WildBoar", weapon = "JadeSaber", quality = "tap", damage = 1, hp = 1 } })
	end)
	Roblox.run(6)
	Vfx.slash = clear
	equal(finished, false)
	creature:destroy()
	same(before, "error")
end)

test("the first saber kill does not wait for the dragon model", function()
	local ready, puppet = Mesh.ready, Mesh.puppet
	local dragons = 0
	Mesh.puppet = function(name, parent)
		dragons += if name == "DragonSpirit" then 1 else 0
		return puppet(name, parent)
	end
	local function kill()
		local creature = Creatures.build("WildBoar", {})
		creature:setCFrame(at)
		task.spawn(Fx.strike, { character = character, creature = creature, full = true, result = { win = true, species = "WildBoar", weapon = "JadeSaber", quality = "tap", damage = 1, hp = 1 } })
		Roblox.run(8)
		creature:destroy()
		Vfx.clear()
	end
	Mesh.ready = function() return false end
	kill()
	equal(dragons, 0, "dragon while loading")
	Mesh.ready = ready
	kill()
	assert(dragons > 0, "dragon once loaded")
	Mesh.puppet = puppet
end)

test("an R6 hunter stands on the ground, unposed", function()
	local Rig = Roblox.require("client/fx/Rig")
	local old = hunter(true)
	local rig = Rig.new(old)
	rig:place(CFrame.new(0, 10, 0))
	equal(old.HumanoidRootPart.CFrame.Position.Y, 13)
	rig:pose({ Neck = { 40 } }, 0)
	rig:release()
	Roblox.run(1)
	old:Destroy()
	Roblox.player.Character = character
end)

-- Making this one model fails until the returned function is called.
local function shortOfMemory(broken: string): () -> ()
	local get = Mesh.get
	Mesh.get = function(name)
		if name == broken then
			error("no memory")
		end
		return get(name)
	end
	return function()
		Mesh.get = get
	end
end

test("a gate whose model fails does not stop the others, and comes later", function()
	local gates = Roblox.require("client/fx/Gates")
	local function count(name: string): number
		local n = 0
		for _, item in workspace:GetChildren() do
			n += if item.Name == name then 1 else 0
		end
		return n
	end
	local restore = shortOfMemory("ForestGate")
	gates.update({ seals = {}, power = 0, opened = {} })
	equal(count("GateBlock"), #Config.regions - 1, "gates while one fails")
	equal(count("ExitForest"), 1, "exit")
	restore()
	gates.update({ seals = {}, power = 0, opened = {} })
	gates.update({ seals = {}, power = 0, opened = {} })
	equal(count("GateBlock"), #Config.regions, "gates afterwards")
	equal(count("ExitForest"), 1, "exit, once")
end)

test("scenery whose model fails does not stop the rest, and comes later", function()
	local restore = shortOfMemory("DesertScenery")
	task.spawn(Roblox.require, "client/fx/Scenery")
	Roblox.run(10)
	local some = #workspace.Scenery:GetChildren()
	assert(workspace.Scenery:FindFirstChild("BoardFace") and some > 500, `only {some} pieces`)
	restore()
	Roblox.run(10)
	local all = #workspace.Scenery:GetChildren()
	assert(all > some + 200, `{some} pieces, then {all}`)
	Roblox.run(10)
	equal(#workspace.Scenery:GetChildren(), all, "placed once")
end)

test("a farm looks better as it earns more, keeps that while its owner is here, and starts over for the next", function()
	local function count(name: string): number
		local n = 0
		for _, p in workspace.Scenery:GetChildren() do
			n += if p.Name == name then 1 else 0
		end
		return n
	end
	local plots, player = Roblox.require("shared/Layout").PLOT_COUNT, Roblox.player
	local owner = player:GetAttribute("Plot")
	local function expect(wood: number, stone: number, gold: number, label: string)
		Roblox.run(4)
		equal(count("woodside"), wood * 3, label .. ", wood")
		equal(count("stoneside"), stone * 3, label .. ", stone")
		-- red wood and shining gold are two parts
		equal(count("goldside"), gold * 6, label .. ", gold")
	end
	expect(plots, 0, 0, "nobody")
	player:SetAttribute("Plot", 3)
	player:SetAttribute("FarmGold", 60)
	expect(plots - 1, 1, 0, "sixty")
	player:SetAttribute("FarmGold", 5000)
	expect(plots - 1, 0, 1, "five thousand")
	player:SetAttribute("FarmGold", 0)
	expect(plots - 1, 0, 1, "all absorbed")
	player:SetAttribute("Plot", nil)
	expect(plots, 0, 0, "left")
	player:SetAttribute("Plot", owner)
	player:SetAttribute("FarmGold", nil)
end)

test("petals follow the dev setting and the bell swings back to rest", function()
	local Tune, Village = Roblox.require("shared/Tune"), Roblox.require("client/fx/Village")
	local function petals(): { any }
		local list = {}
		for _, p in workspace.Scenery:GetChildren() do
			if p.Name == "petal" then
				table.insert(list, p)
			end
		end
		return list
	end
	Roblox.run(3)
	equal(#petals(), Tune.get("villagePetals"), "at first")
	Tune.set("villagePetals", 5)
	Roblox.run(20)
	equal(#petals(), 5, "fewer")
	for _, p in petals() do
		assert(p.CFrame.Y > -1 and p.CFrame.Y < 30, `a petal at height {p.CFrame.Y}`)
	end
	Tune.set("villagePetals", nil)
	Village.ring()
	Roblox.run(9)
end)

local function freshMesh()
	Roblox.forget("client/fx/Mesh")
	for _, name in { "SunSpear", "JadeSaber", "WildBoar" } do
		Roblox.forget(`client/fx/meshes/{name}`)
	end
	return Roblox.require("client/fx/Mesh")
end

test("a model that fails a few times still loads, and frees every try", function()
	local mesh = freshMesh()
	Roblox.failures = 3
	local got
	task.spawn(function()
		got = mesh.get("SunSpear")
	end)
	Roblox.run(6)
	assert(got, "loaded")
	equal(mesh.ready("SunSpear"), true)
	equal(Roblox.openMeshes, 0, "editable meshes left open")
end)

test("a model that keeps failing can be asked for again, without its text", function()
	local mesh = freshMesh()
	Roblox.failures = 5
	local ok
	task.spawn(function()
		ok = pcall(mesh.get, "JadeSaber")
	end)
	Roblox.run(8)
	equal(ok, false, "first load")
	task.spawn(function()
		ok = pcall(mesh.get, "JadeSaber")
	end)
	Roblox.run(1)
	equal(ok, true, "second load")
	for _, m in Roblox.require("client/fx/meshes/JadeSaber").meshes do
		equal(m[9], nil, "mesh text")
	end
end)

test("cancelling whoever waits for a model does not stop the loading", function()
	local mesh = freshMesh()
	Roblox.bakeSeconds = 0.5
	local waiter = task.spawn(function()
		mesh.get("SunSpear")
	end)
	Roblox.run(0.2)
	task.cancel(waiter)
	Roblox.run(10)
	equal(mesh.ready("SunSpear"), true)
	local other = false
	task.spawn(function()
		mesh.get("WildBoar")
		other = true
	end)
	Roblox.run(10)
	equal(other, true, "the next model")
	Roblox.bakeSeconds = 0
end)

test("two equips while the models load leave one weapon, the last asked for", function()
	freshMesh()
	Roblox.forget("client/fx/Weapons")
	local weapons = Roblox.require("client/fx/Weapons")
	Roblox.bakeSeconds = 0.5
	local who = hunter()
	local before = #workspace:GetChildren()
	task.spawn(weapons.equip, who, "JadeSaber")
	Roblox.run(0.1)
	task.spawn(weapons.equip, who, "SunSpear")
	Roblox.run(20)
	equal(weapons.held(who).kind, "SunSpear")
	equal(#workspace:GetChildren(), before + 1, "weapons in the world")
	who:Destroy()
	equal(#workspace:GetChildren(), before - 1, "gone with the hunter")
	Roblox.bakeSeconds = 0
end)

test("phones get their own defaults, and those are what the dev menu lists", function()
	local function defaults(touch: boolean, mouse: boolean): (number, number)
		Roblox.UserInputService.TouchEnabled, Roblox.UserInputService.MouseEnabled = touch, mouse
		Roblox.forget("shared/Tune")
		local tune = Roblox.require("shared/Tune")
		for _, spec in tune.specs do
			equal(tune.get(spec.id), spec.default, spec.id)
			assert(spec.default >= spec.min and spec.default <= spec.max, spec.id)
		end
		return tune.get("herdSize"), tune.get("neighbourMax")
	end
	local herd, giants = defaults(true, false)
	equal(herd, 4)
	equal(giants, 8)
	herd, giants = defaults(true, true)
	equal(herd, 6)
	equal(giants, 18)
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
