-- sh tests/fx.sh tests/power.luau
-- What saves power on phones: the pose is still the same pose, nothing in view is left standing, and a PC changes nothing.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
Roblox.source("client/ui/Modal", { apply = function() end, isOpen = function() return false end })
local workspace, CFrame, Vector3 = Roblox.workspace, Roblox.CFrame, Roblox.Vector3
local Tune = Roblox.require("shared/Tune")
local Creatures = Roblox.require("client/fx/Creatures")
local Stage = Roblox.require("client/fx/Stage")

-- real turns, where the fake has none
local function about(axis: number, a: number): any
	local c, s = math.cos(a), math.sin(a)
	local V = Vector3.new
	if axis == 1 then
		return CFrame.fromMatrix(Vector3.zero, V(1, 0, 0), V(0, c, s))
	elseif axis == 2 then
		return CFrame.fromMatrix(Vector3.zero, V(c, 0, -s), V(0, 1, 0))
	end
	return CFrame.fromMatrix(Vector3.zero, V(c, s, 0), V(-s, c, 0))
end
CFrame.fromOrientation = function(x, y, z) return about(2, y) * about(1, x) * about(3, z) end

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
	if coroutine.status(thread) ~= "dead" then
		failed += 1
		print(`FAIL {name}: did not finish`)
	end
end

local function build(species: string, options: any?): any
	local made
	Roblox.task.spawn(function()
		made = Creatures.build(species, options)
	end)
	Roblox.run(3)
	return assert(made, species)
end

local camera = workspace.CurrentCamera
local function watch(from: any, at: any)
	camera.CFrame = CFrame.lookAt(from, at)
end

local V = Vector3.new
test("a pose puts every part where the plain way puts it", function()
	watch(V(0, 20, 60), Vector3.zero)
	for species in Creatures.info do
		local c = build(species, { size = 2 })
		c:setCFrame(CFrame.lookAt(V(5, 2, 1), V(-3, 2, 9)))
		c:play("walk")
		Roblox.run(0.5)
		local p = c.puppet
		if p.stretch ~= Vector3.one then
			c:destroy()
			continue
		end
		local asset, world = p.asset, {}
		for _, name in asset.order do
			local s = asset.segs[name]
			local up = if s.parent then world[s.parent] else CFrame.identity
			local pose = p.pose[name]
			world[name] = if pose then up * CFrame.new(s.pivot) * pose * CFrame.new(-s.pivot) else up
		end
		for i, piece in asset.pieces do
			local l = world[piece.seg] * CFrame.new(piece.center)
			local want = p.cf * (l.Rotation + l.Position * p.scale)
			local got = p.parts[i].CFrame
			local off = (want.Position - got.Position).Magnitude + (want.LookVector - got.LookVector).Magnitude + (want.UpVector - got.UpVector).Magnitude
			assert(off < 1e-6, `{species} {piece.seg}: {off} apart`)
			assert((p.parts[i].Size - piece.size * p.scale).Magnitude < 1e-6, `{species} {piece.seg}: size`)
		end
		c:destroy()
	end
end)

-- Walks a creature for a second and returns how often it was posed, and the longest it lagged behind.
local function follow(c: any, from: any): (number, number)
	local moves, last, waited, longest = 0, nil, 0, 0
	for i = 1, 30 do
		c:setCFrame(CFrame.new(from + V(i * 0.1, 0, 0)))
		Roblox.run(1 / 30)
		local at = c.puppet.cf.Position.X
		waited += 1
		if at ~= last then
			moves += 1
			waited = 0
		end
		longest = math.max(longest, waited)
		last = at
	end
	return moves, longest
end

local function set(values: { [string]: number })
	for id, value in values do
		Tune.set(id, value)
	end
end
local PHONE = { powerSmall = 26, powerTiny = 9, powerUnseen = 0, powerMargin = 1.3 }

test("on a PC everything in view is posed in every frame", function()
	local c = build("WildBoar")
	watch(V(0, 10, 200), Vector3.zero)
	assert(follow(c, Vector3.zero) >= 29)
	c:destroy()
end)

test("on a phone a small walker is never left more than two frames behind at 30 frames a second", function()
	set(PHONE)
	local c = build("WildBoar")
	watch(V(0, 10, 200), Vector3.zero)
	local moves, longest = follow(c, Vector3.zero)
	assert(moves >= 14 and moves <= 16 and longest <= 1, `{moves} moves, {longest} frames behind`)
	watch(V(0, 6, 16), Vector3.zero)
	assert(follow(c, Vector3.zero) >= 29, "near ones stay smooth")
	c:destroy()
end)

test("nothing is posed out of view, and it stands right as soon as it is seen", function()
	set(PHONE)
	watch(V(0, 10, 50), V(0, 10, 200))
	local c = build("WildBoar")
	assert(c.drawn, "drawn once, or it would lie at the middle of the world")
	c:setCFrame(CFrame.new(V(0, 0, 0)))
	Roblox.run(0.1)
	assert(follow(c, V(0, 0, -30)) == 1, "posed behind the camera")
	watch(V(0, 10, 50), V(0, 0, -30))
	Roblox.run(1 / 30)
	assert(math.abs(c.puppet.cf.Position.X - 3) < 1e-6, "not where it is")
	c:destroy()
end)

test("one that walked out of view is taken away from where it was last seen", function()
	set(PHONE)
	local c = build("WildBoar")
	watch(V(0, 10, 50), Vector3.zero)
	c:setCFrame(CFrame.new(Vector3.zero))
	Roblox.run(0.1)
	c:setCFrame(CFrame.new(V(0, 0, 400)))
	Roblox.run(0.2)
	assert(c.puppet.cf.Position.Z > 300, "a copy of it is still standing in the picture")
	c:destroy()
end)

test("a scene keeps everything moving", function()
	set(PHONE)
	local c = build("WildBoar")
	watch(V(0, 10, 50), V(0, 10, 200))
	Stage.active = true
	assert(follow(c, Vector3.zero) >= 9)
	Stage.active = false
	c:destroy()
end)

test("only the nearest outlines stay", function()
	set({ powerOutlines = 2 })
	watch(V(0, 10, 50), Vector3.zero)
	local all = {}
	for i = 1, 4 do
		all[i] = build("WildBoar", { rarity = 6 })
		all[i]:setCFrame(CFrame.new(V(0, 0, -20 * i)))
	end
	Roblox.run(1.2)
	for i, c in all do
		assert((c.outline.Enabled ~= false) == (i <= 2), `outline {i}`)
		c:destroy()
	end
end)

test("scenery too small to be seen hides, and comes back", function()
	local folder = Roblox.new("Folder")
	folder.Name, folder.Parent = "Scenery", workspace
	local function part(size: number): any
		local p = Roblox.new("Part")
		p.Size, p.LocalTransparencyModifier, p.Parent = V(size, size, size), 0, folder
		return p
	end
	local grass, tree = part(1), part(20)
	set({ powerScenery = 7 })
	watch(V(0, 0, 400), Vector3.zero)
	Roblox.task.spawn(Roblox.require, "client/fx/Thin")
	Roblox.run(3)
	assert(grass.LocalTransparencyModifier == 1 and tree.LocalTransparencyModifier == 0, "far away")
	watch(V(0, 0, 40), Vector3.zero)
	Roblox.run(1)
	assert(grass.LocalTransparencyModifier == 0, "near again")
	watch(V(0, 0, 400), Vector3.zero)
	Roblox.run(1)
	set({ powerScenery = 0 })
	Roblox.run(1)
	assert(grass.LocalTransparencyModifier == 0, "switched off")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
