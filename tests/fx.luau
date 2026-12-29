-- sh tests/fx.sh
-- Cuts every scene off at many moments and checks that nothing of it stays behind.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
-- weapons of a region that is still closed; until their own model is in the folder another one stands in for it
local HEAVEN = { "CloudFan", "StarBow" }
local supplied: { [string]: any } = {}
for i = 1, #arguments, 2 do
	supplied[arguments[i]] = arguments[i + 1]
end
for _, id in HEAVEN do
	if not supplied[`client/fx/meshes/{id}`] then
		Roblox.source(`client/fx/meshes/{id}`, supplied["client/fx/meshes/JadeSaber"])
	end
end
-- the interface only has to exist here: every call gives a frame, every colour is white
local frame = function()
	local made = Roblox.new("Frame")
	Roblox.new("UIStroke").Parent = made
	return made
end
Roblox.source("client/ui/Theme", setmetatable({ rarity = {} }, { __index = function() return {} end }))
Roblox.source("client/ui/Kit", setmetatable({}, { __index = function() return frame end }))
Roblox.source("client/ui/Modal", { apply = function() end, isOpen = function() return false end })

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
	task.spawn(function()
		for _, name in names do
			Mesh.get(name)
		end
	end)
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

test("the underwater weapons are carried", function()
	for _, weapon in { "TideTrident", "AbyssAnchor" } do
		Weapons.equip(character, weapon)
		Roblox.run(1)
		local held = Weapons.held(character)
		equal(held.kind, weapon)
		equal(held.model.Parent, workspace, weapon)
		equal(held.shown ~= nil or held.sized ~= nil, true, `{weapon} was placed`)
	end
	Weapons.equip(character, "JadeSaber")
	Roblox.run(1)
end)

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
local function cutEverywhere(label: string, start: () -> (() -> ())?, every: number?)
	local step = every or CUT_EVERY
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
		if cuts * step < t - 1.5 * step then
			break
		end
		t += step
	end
	assert(cuts > 4, `{label} was over too soon`)
end

-- Scenes of weapons whose region is not open yet are cut off too. Until its model is there, a bare handle stands in.
local weapons = table.clone(Config.weapons)
for _, id in { "TideTrident", "AbyssAnchor", "CloudFan", "StarBow" } do
	local listed = false
	for _, weapon in Config.weapons do
		listed = listed or weapon.id == id
	end
	if not listed then
		table.insert(weapons, { id = id })
	end
	if not table.find(arguments, `client/fx/meshes/{id}`) then
		Roblox.source(`client/fx/meshes/{id}`, { segs = { { "hold", false, 0, 0, 0 }, { "chain", "hold", 0, 0, 0 } }, parts = 1, meshes = { { "hold", "m", 0, 5, 0, 1, 14, 9, "A" }, { "chain", "g", 0, 1, 0, 1, 1, 1, "A" } } })
	end
end

for _, weapon in weapons do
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

for _, weapon in weapons do
	test(`{weapon.id} wind-up`, function()
		Weapons.equip(character, weapon.id)
		local before = mark()
		for _, held in { 0.1, 0.7, 1.6 } do
			for _, cut in { false, true } do
				local charge
				task.spawn(function()
					charge = Fx.charge(character, weapon.id)
				end)
				for i = 1, 10 do
					charge.set(i / 10)
					Roblox.run(held / 10)
				end
				if cut then
					Vfx.clear()
					Roblox.run(0.1)
				end
				charge.stop()
				Roblox.run(3)
				same(before, `wind-up {held}`)
			end
		end
	end)
end

for _, id in HEAVEN do
	test(`{id} wind-up`, function()
		Weapons.equip(character, id)
		Roblox.run(0.2)
		local before = mark()
		for _, held in { 0, 0.3, 0.56, 1 } do
			local charge = Strikes.charge(character, id)
			for step = 0, 5 do
				charge:set(held * step / 5)
				Roblox.run(0.1)
			end
			charge:stop()
			Roblox.run(3)
			same(before, `{id} let go at {held}`)
		end
		equal(#Roblox.errors, 0, "errors")
	end)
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
test("the soul of every world boss opens with each rarity", function()
	local before = mark()
	for _, boss in Config.world.bosses do
		for _, rarity in { 1, 4, 7 } do
			local reveal
			task.spawn(function()
				reveal = Fx.openSoul({ character = character, from = at.Position, catch = { id = "1", species = boss.id, rarity = rarity, size = 3 } })
			end)
			Roblox.run(40)
			assert(reveal and reveal.creature, `{boss.id}, rarity {rarity}`)
			Fx.dropReveal(reveal)
			Stage.reset()
			Roblox.run(3)
			same(before, `{boss.id}, rarity {rarity}`)
		end
	end
end)

-- The Sea Dragon King's fist moves its own way.
test("soul opening, dragon fist", function()
	local souls = Roblox.require("client/fx/Palette").soul
	local boar = souls.WildBoar
	souls.WildBoar = souls.SeaDragonKing
	local ok, problem = pcall(cutEverywhere, "dragon fist", function()
		Fx.dropReveal(open())
		Stage.reset()
		return nil
	end)
	souls.WildBoar = boar
	assert(ok, problem)
end)

-- every soul with parts of its own in the opening, in the Wild Boar's place: some of their creatures are not built yet
for _, asset in { "SoulAstrolabe", "SoulPagoda", "SoulGourd" } do
	for _, rarity in { 1, 7 } do
		test(`{asset} opening, rarity {rarity}`, function()
			local souls = Roblox.require("client/fx/Palette").soul
			local boar, was = souls.WildBoar, catch.rarity
			souls.WildBoar = { asset = asset, scale = 1, sway = true }
			catch.rarity = rarity
			local ok, err = pcall(cutEverywhere, asset, function()
				Fx.dropReveal(open())
				Stage.reset()
				return nil
			end, if rarity == 7 then 3.7 else 0.6)
			souls.WildBoar, catch.rarity = boar, was
			assert(ok, err)
		end)
	end
end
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

local WorldBoss = Roblox.require("client/fx/WorldBoss")
for _, boss in Config.world.bosses do
	for _, how in { "fall", "leave" } do
		test(`{boss.id}, {how}`, function()
			local before = mark()
			-- 0.4: gone before it had even arrived
			for _, stay in { 0.4, 1.2, 9 } do
				Fx.worldWarn(boss.id, 4)
				Roblox.run(4)
				local shown = WorldBoss.show(boss.id)
				Fx.worldHealth(shown, 1)
				Roblox.run(stay)
				Fx.worldHealth(shown, 0.4)
				for _, quality in { "perfect", "tap" } do
					task.spawn(Fx.worldStrike, shown, { character = character, weapon = "JadeSaber", quality = quality })
					Roblox.run(if quality == "tap" then 0.5 else 3)
				end
				Fx.abort()
				local ended = false
				task.spawn(function()
					Fx.worldEnd(shown, how)
					ended = true
				end)
				Roblox.run(14)
				equal(ended, true, "over")
				same(before, `{how} after {stay}`)
			end
		end)
	end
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

-- Where the player stands on the road decides what is loaded. The queue runs from here on.
local Regions = Roblox.require("client/fx/Regions")
local RegionLook = Roblox.require("client/fx/RegionLook")
local Tune = Roblox.require("shared/Tune")
local function stand(z: number)
	character.CFrame = CFrame.new(0, 0, z)
	workspace.CurrentCamera.CFrame = CFrame.new(0, 10, z)
end
local function count(name: string): number
	local n = 0
	for _, item in workspace:GetChildren() do
		n += if item.Name == name then 1 else 0
	end
	return n
end

test("every open region has its look and its ground, made of pieces that exist", function()
	local function segments(asset: string): { [string]: boolean }
		local found = {}
		local main = Roblox.require(`client/fx/meshes/{asset}`)
		for part = 1, main.parts do
			for _, m in Roblox.require(`client/fx/meshes/{asset}{if part == 1 then "" else "_" .. part}`).meshes do
				found[m[1]] = true
			end
		end
		return found
	end
	for number, entry in Config.regions do
		equal(Layout.REGIONS[number].id, entry.id, "road order")
		local look = RegionLook.of(entry.id)
		assert(look, `fx/regions/{entry.id}`)
		local ground = Roblox.require(`shared/regions/{entry.id}`)
		equal(#ground.steps, Layout.STEPS, "coloured steps")
		equal(#look.steps, Layout.STEPS, "dressed steps")
		equal(#look.cliffs, 2, "cliffs")
		local pieces, used = segments(look.asset), { look.ledge, look.lamp }
		local function use(list: { string })
			for _, seg in list do
				table.insert(used, seg)
			end
		end
		for _, step in look.steps do
			use(step.tall)
			use(step.low)
			use(step.big)
		end
		use(look.cliffs)
		use(look.far)
		use(look.flat or {})
		for _, far in look.skyline or {} do
			table.insert(used, far.seg)
		end
		for _, seg in used do
			assert(pieces[seg], `{look.asset} has no {seg}`)
		end
		local gate = segments(look.gate.asset)
		for _, seg in { "socket", "socketGlow", "doorL", "doorR" } do
			assert(gate[seg], `{look.gate.asset} has no {seg}`)
		end
	end
end)

-- What would be loaded from these views, in order.
local function order(views: any): ({ string }, { [string]: number })
	local list, at = {}, {}
	while true do
		local asset = Regions.next(views, function(name)
			return at[name] == nil
		end)
		if not asset then
			return list, at
		end
		table.insert(list, asset)
		at[asset] = #list
	end
end

test("at the start only the shared models and the first region load, nearest first", function()
	local _, at = order({ { z = Layout.SPAWN.Position.Z } })
	equal(at.Scenery, 1)
	assert(at.Landmarks <= 4 and at.VillageScenery <= 4 and at.Fx <= 4, "shared models first")
	assert(at.JellySpirit < at.WildBoar and at.WildBoar < at.JadeGolem and at.JadeGolem < at.ForestKing, "along the road")
	assert(at.Soul and at.SoulLotus and at.ForestGate, "souls and gate")
	assert(at.ThunderHammer > at.ForestKing, "what only the shop shows comes last")
	for _, far in { "DesertScenery", "Scarab", "SoulSun", "DesertGate", "LavaScenery", "VolcanoDragon", "NineTails", "StormRing" } do
		equal(at[far], nil, far)
	end
end)

test("a region loads on the way to it: scenery first, creatures later", function()
	local border = Layout.region("Desert").z
	local _, early = order({ { z = border + Tune.get("regionScenery") - 1 } })
	assert(early.DesertScenery, "scenery in time")
	equal(early.Scarab, nil, "creatures not yet")
	local _, near = order({ { z = border + Tune.get("regionNear") - 1 } })
	assert(near.Scarab and near.SandColossus and near.DesertGate and near.SoulJar, "all of it")
	assert(near.DesertScenery < near.Scarab and near.Scarab < near.SandColossus, "in that order")
	equal(near.LavaScenery, nil, "the one after it")
	assert(Tune.get("regionNear") > Tune.get("bossBuildDistance") and Tune.get("regionNear") > Tune.get("herdBuildDistance"), "before herds appear")
	local _, back = order({ { z = Layout.gate("Desert").Position.Z + 5 } })
	assert(back.StoneSphinx < back.Scarab, "nearest first from the other end too")
end)

test("the region behind the shrine button loads after everything near", function()
	local _, at = order({ { z = 0 }, { z = Layout.gate("Lava").Position.Z, later = 3000 } })
	assert(at.VolcanoDragon and at.LavaScenery, "loaded")
	assert(at.ForestKing < at.BullDemon and at.ForestKing < at.LavaScenery, "after the Forest")
	equal(at.Scarab, nil, "not the one between")
end)

test("a gate whose model fails still blocks, does not stop the others, and comes later", function()
	local gates = Roblox.require("client/fx/Gates")
	local seals = {}
	for _, species in Config.regions[1].species do
		seals[species] = true
	end
	local restore = shortOfMemory("ForestGate")
	local ready = Mesh.ready
	Mesh.ready = function(name)
		return name ~= "ForestGate" and ready(name)
	end
	gates.update({ seals = {}, power = 0, opened = {} })
	Roblox.run(1)
	equal(count("GateBlock"), #Config.regions, "blocks from the start")
	equal(count("ForestGate"), 0, "the broken gate")
	equal(count("DesertGate"), 1, "another gate")
	equal(count("ExitForest"), 1, "exit")
	-- it opens while its model is missing, and is found open later
	gates.update({ seals = seals, power = 0, opened = {} })
	equal(workspace:FindFirstChild("GateBlock").CanCollide, false, "way through")
	restore()
	Mesh.ready = ready
	Roblox.run(6)
	gates.update({ seals = seals, power = 0, opened = {} })
	Roblox.run(6)
	equal(count("ForestGate"), 1, "gate afterwards")
	equal(count("GateBlock"), #Config.regions, "blocks, once")
	equal(count("ExitForest"), 1, "exit, once")
end)

test("a seal won while the gates still load lights up, and the gate opens", function()
	for _, item in workspace:GetChildren() do
		if item.Name == "GateBlock" then
			item:Destroy()
		end
	end
	local get = Mesh.get
	Mesh.get = function(name)
		task.wait(0.1)
		return get(name)
	end
	Roblox.forget("client/fx/Gates")
	local gates = Roblox.require("client/fx/Gates")
	task.spawn(gates.update, { seals = {}, power = 0, opened = {} })
	Roblox.run(0.5)
	local seals = {}
	for _, species in Config.regions[1].species do
		seals[species] = true
	end
	task.spawn(gates.update, { seals = seals, power = 0, opened = {} })
	Roblox.run(20)
	Mesh.get = get
	local open = 0
	for _, item in workspace:GetChildren() do
		if item.Name == "GateBlock" and item.CanCollide == false then
			open += 1
		end
	end
	equal(open, 1, "open gates")
end)

test("scenery comes with its region, once, and phones clear it again", function()
	stand(Layout.SPAWN.Position.Z)
	Regions.setShrine(nil)
	local ready = Mesh.ready
	local broken = true
	Mesh.ready = function(name)
		return not (broken and name == "DesertScenery") and ready(name)
	end
	task.spawn(Roblox.require, "client/fx/Scenery")
	Roblox.run(10)
	local scenery = workspace.Scenery
	local start = #scenery:GetChildren()
	assert(scenery:FindFirstChild("BoardFace") and start > 500, `only {start} pieces`)
	assert(scenery:FindFirstChild("pyramid") and scenery:FindFirstChild("volcano"), "the skyline does not wait for the regions")
	equal(scenery:FindFirstChild("cactus"), nil, "the far Desert")
	assert(workspace:GetAttribute("SceneryReady"), "settled")

	stand(Layout.region("Desert").z + 100)
	Roblox.run(5)
	equal(#scenery:GetChildren(), start, "while its model is missing")
	equal(workspace:GetAttribute("SceneryReady"), nil, "still to come")
	broken = false
	Roblox.run(5)
	local both = #scenery:GetChildren()
	assert(both > start + 200, `{start} pieces, then {both}`)
	Roblox.run(5)
	equal(#scenery:GetChildren(), both, "placed once")

	stand(400)
	Roblox.run(5)
	equal(#scenery:GetChildren(), both, "a computer keeps it")
	Tune.set("regionLeave", 760)
	Roblox.run(5)
	equal(#scenery:GetChildren(), start, "a phone clears it")
	equal(Regions.ready("Desert"), false, "cleared")
	stand(Layout.region("Desert").z + 100)
	Roblox.run(5)
	equal(#scenery:GetChildren(), both, "and gets it back")
	Tune.set("regionLeave", nil)
	Mesh.ready = ready
end)

test("a soul from a region that is not loaded waits before it takes the camera", function()
	local get = Mesh.get
	local there = false
	Mesh.get = function(name, later)
		while name == "SoulPyramid" and not there do
			task.wait()
		end
		return get(name, later)
	end
	local catch = { id = "far", species = "SandColossus", rarity = 1, size = 1, absorb = 1, gold = 1, retire = 0.5 }
	local before = mark()
	local thread = task.spawn(Fx.openSoul, { character = character, from = at.Position, catch = catch })
	Roblox.run(2)
	equal(Stage.active, false, "a show while waiting")
	there = true
	Roblox.run(0.5)
	equal(Stage.active, true, "the show, once loaded")
	Mesh.get = get
	assert(thread)
	Fx.abort()
	Roblox.run(6)
	same(before, "cut off")
end)

test("a jump waits for a region that is not there, and no longer than allowed", function()
	stand(Layout.SPAWN.Position.Z)
	equal(Regions.ready("Lava"), false, "not placed yet")
	local arrived = false
	task.spawn(function()
		Regions.visit("Lava", 20)
		arrived = true
	end)
	equal(arrived, false, "waits")
	Roblox.run(8)
	equal(arrived, true, "arrives")
	equal(Regions.ready("Lava"), true, "all there")

	Regions.setDressed("Lava", false)
	arrived = false
	task.spawn(function()
		Regions.visit("Lava", 2)
		arrived = true
	end)
	Roblox.run(1)
	equal(arrived, false, "still waiting")
	Roblox.run(1.5)
	equal(arrived, true, "gives up")
	Regions.setDressed("Lava", true)
	stand(0)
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
	local file = Roblox.require("client/fx/meshes/JadeSaber")
	equal(file.data, nil, "mesh text")
	equal(file.open, nil, "unpacked mesh data")
end)

test("a creature of a region nobody loaded goes ahead of the queue, and is whole", function()
	local mesh = freshMesh()
	Roblox.bakeSeconds = 0.1
	local done = {}
	local function load(name: string, later: boolean?)
		task.spawn(function()
			mesh.get(name, later)
			table.insert(done, name)
		end)
	end
	load("SunSpear", true)
	Roblox.run(0.5)
	load("WildBoar")
	Roblox.run(30)
	equal(done[1], "WildBoar", "the one somebody waits for")
	equal(done[2], "SunSpear", "the other one still comes")

	-- the queue already works on it when somebody needs it
	mesh, done = freshMesh(), {}
	load("SunSpear", true)
	load("WildBoar", true)
	Roblox.run(0.3)
	load("WildBoar")
	Roblox.run(30)
	assert(done[1] == "WildBoar" and #done == 3, "moved to the front")
	Roblox.bakeSeconds = 0
end)

test("one segment can be had before its model, also while that loads", function()
	Roblox.forget("client/fx/meshes/DesertScenery")
	Roblox.forget("client/fx/meshes/DesertScenery_2")
	local mesh = freshMesh()
	local before = Roblox.bakes
	local pieces
	Roblox.bakeSeconds = 0.05
	task.spawn(function()
		pieces = mesh.segment("DesertScenery", "pyramid")
	end)
	Roblox.run(0.1)
	task.spawn(mesh.get, "DesertScenery")
	Roblox.run(20)
	assert(pieces and #pieces > 0, "the segment")
	equal(mesh.ready("DesertScenery"), true)
	local all = mesh.get("DesertScenery").pieces
	equal(Roblox.bakes - before, #all, "each piece made once")
	Roblox.bakeSeconds = 0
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
