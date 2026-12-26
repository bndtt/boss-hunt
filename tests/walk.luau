-- sh tests/walk.sh, or for the quickest turns of some alone: sh tests/walk.sh snap:Name,Name:60
-- Every creature must move its limbs when it is carried over the ground, and its feet must keep up with the ground.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 2, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
Roblox.source("client/ui/Modal", { apply = function() end, isOpen = function() return false end })
Roblox.source("client/ui/Theme", {})
Roblox.source("client/ui/Kit", {})

local CFrame, Vector3 = Roblox.CFrame, Roblox.Vector3
-- the shared stand-in ignores rotations; here they are the whole point
local function rotation(x: number, y: number, z: number): any
	local cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
	return CFrame.fromMatrix(
		Vector3.zero,
		Vector3.new(cy * cz + sy * sx * sz, cx * sz, cy * sx * sz - sy * cz),
		Vector3.new(sy * sx * cz - cy * sz, cx * cz, cy * sx * cz + sy * sz)
	)
end
CFrame.fromOrientation = rotation

local passed, failed = 0, 0
local snapsOnly = arguments[1]:match("^snap:") ~= nil
local function test(name: string, body: () -> ())
	if snapsOnly and not name:match("snaps") then
		return
	end
	Roblox.errors = {}
	local ok, problem = xpcall(body, debug.traceback)
	if ok and #Roblox.errors > 0 then
		ok, problem = false, tostring(Roblox.errors[1])
	end
	passed += if ok then 1 else 0
	failed += if ok then 0 else 1
	if not ok then
		print(`FAIL {name}: {problem}`)
	end
end

local Creatures = Roblox.require("client/fx/Creatures")
local Clock = Roblox.require("client/fx/Clock")
local Soles = Roblox.require("client/fx/Soles")
local Tune = Roblox.require("shared/Tune")
local Config = Roblox.require("shared/Config")
Clock.each(function()
	return
end)

local species = {}
for name in Creatures.info do
	table.insert(species, name)
end
table.sort(species)
-- sh tests/walk.sh snap:PaperTiger,Blot:60 = only the quickest turn of these, sixty times over: a run of all starts at one random moment
local only, times = (arguments[1] :: string):match("^snap:([%w,]+):(%d+)$")
if only then
	species = {}
	for name in only:gmatch("%w+") do
		for _ = 1, tonumber(times) :: number do
			table.insert(species, name)
		end
	end
end

local SPEED, FRAME = 5, 1 / 60
local function build(name: string, size: number?): any
	local creature
	Roblox.task.spawn(function()
		creature = Creatures.build(name, { size = size })
	end)
	Roblox.run(1)
	assert(creature, `{name} was not built`)
	return creature
end
-- Carries it forward (towards -z) for a while, as the farm and the herds do; each() sees every frame.
local function carry(creature: any, seconds: number, speed: number, each: ((any) -> ())?)
	local z = creature.cf.Position.Z
	for _ = 1, math.floor(seconds / FRAME + 0.5) do
		z -= speed * FRAME
		local at = Vector3.new(0, 0, z)
		creature:setCFrame(CFrame.lookAt(at, at - Vector3.zAxis))
		Roblox.run(FRAME)
		if each then
			each(creature)
		end
	end
end
-- How far a joint is turned from its place, in degrees.
local function turnOf(pose: any): number
	return math.deg(math.acos(math.clamp((pose.RightVector.X + pose.UpVector.Y - pose.LookVector.Z - 1) / 2, -1, 1)))
end
local function legsOf(creature: any): { string }
	local list = {}
	for name in creature.puppet.asset.segs do
		if name:match("^leg") then
			table.insert(list, name)
		end
	end
	return list
end

test("every species of the game has a walk", function()
	for _, region in Config.regions do
		for _, name in region.species do
			assert(Creatures.info[name], `{name} has no info`)
			assert(Creatures.gait[name], `{name} has no gait`)
		end
		assert(Creatures.gait[region.boss], `{region.boss} has no gait`)
	end
	for _, name in species do
		assert(Creatures.gait[name], `{name} has no line in GAIT (fx/CreatureData.luau)`)
	end
end)

for _, name in species do
	test(`{name} moves its limbs when it is carried`, function()
		local creature = build(name)
		creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
		Roblox.run(1)
		assert(creature.walk == 0, "walks while it stands")
		local gait = creature.gait
		Roblox.run(1)
		assert(creature.gait == gait, "steps while it stands")
		-- the breathing runs on its own clock: hold that, so all that is left to move is the walk
		creature.t = 3
		creature.still = true
		Roblox.run(0.1)
		local rest = table.clone(creature.puppet.pose)
		creature.still = false
		local widest = 0
		local moved: { [string]: number } = {}
		carry(creature, 8, SPEED, function(c)
			c.t = 3
			for part, pose in c.puppet.pose do
				local before = rest[part] or CFrame.identity
				local amount = turnOf(before:ToObjectSpace(pose)) + (pose.Position - before.Position).Magnitude * 5
				moved[part] = math.max(moved[part] or 0, amount)
				widest = math.max(widest, amount)
			end
		end)
		assert(creature.walk == 1, "is not walking")
		local count = 0
		for part, amount in moved do
			assert(creature.puppet.asset.segs[part] or amount == 0, `{part} is no part of the model`)
			count += if amount > 6 then 1 else 0
		end
		assert(widest > 10 and count >= 2, `only {count} parts move, by at most {widest}`)
		for _, leg in legsOf(creature) do
			assert((moved[leg] or 0) > 10, `{leg} moves {moved[leg]}`)
		end
		Roblox.run(1)
		assert(creature.walk == 0, "keeps walking after it stopped")
		creature:destroy()
	end)
end

test("legs on a straight or sideways stride push back while they carry weight", function()
	for _, name in species do
		local gait = Creatures.gait[name]
		if not gait.leg then
			continue
		end
		local creature = build(name)
		creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
		carry(creature, 1, SPEED)
		-- the foot in the world, over whole cycles: standing on the ground it should hardly move
		local segs, order = creature.puppet.asset.segs, creature.puppet.asset.order
		local list = legsOf(creature)
		if name == "NineTails" then
			list = { "legFL", "legFR" } -- the folded back legs only shuffle
		end
		local last: { [string]: any } = {}
		local slip, planted, lowest, highest = 0, 0, math.huge, -math.huge
		carry(creature, 6, SPEED, function(c)
			local best, bestSlip = math.huge, 0
			local place: { [string]: any } = {}
			for _, seg in order do
				local own = segs[seg]
				local up = if own.parent then place[own.parent] else CFrame.identity
				local pose = c.puppet.pose[seg] or CFrame.identity
				place[seg] = up * CFrame.new(own.pivot) * pose * CFrame.new(-own.pivot)
			end
			for _, leg in list do
				local pivot = segs[leg].pivot
				local shin, foot = leg:gsub("leg", "shin"), leg:gsub("leg", "foot")
				local points = {}
				if Soles[name] then
					for i, point in Soles[name][leg] do
						points[i] = Vector3.new(pivot.X, point[1], point[2])
					end
				else
					points[1] = Vector3.new(pivot.X + (if leg:sub(-1) == "R" then 1 else -1) * gait.leg, 0, pivot.Z)
				end
				for i, point in points do
					local key = leg .. i
					local world = c.puppet.cf.Position + (place[if segs[foot] then foot elseif segs[shin] then shin else leg] * point) * c.scale
					local before = last[key]
					last[key] = world
					if before and world.Y < best then
						best, bestSlip = world.Y, math.abs(world.Z - before.Z)
					end
				end
			end
			if best < math.huge then
				slip += bestSlip
				planted += 1
				lowest, highest = math.min(lowest, best), math.max(highest, best)
			end
		end)
		local share = slip / planted / (SPEED * FRAME)
		if arguments[1] == "poses" then
			print(string.format("%-14s slip %.2f of the way, standing foot between %.2f and %.2f studs", name, share, lowest, highest))
		end
		if share >= 0.35 then
			table.insert(Roblox.errors, `{name} skates: its standing foot slides {share} of the way`)
		end
		if not (lowest > -0.02 * creature.height - 0.1 and highest < 0.02 * creature.height + 0.1) then
			table.insert(Roblox.errors, `{name} stands at {lowest} to {highest}`)
		end
		creature:destroy()
	end
end)

test("starting and stopping never snaps a limb", function()
	for _, name in species do
		local creature = build(name)
		creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
		Roblox.run(1)
		local last = table.clone(creature.puppet.pose)
		local worst, where = 0, ""
		local function calm(c: any)
			for part, pose in c.puppet.pose do
				local before = last[part]
				-- whirls turn, the Thunder God's sticks land on his drums, the Lion Dog lifts his paw off the ball: all meant
				local meant = part:match("^storm") or name == "ThunderGod" and (part:match("^arm") or part:match("^drum")) or name == "LionDog" and part:match("FR$")
				if before and not meant then
					local jump = turnOf(before:ToObjectSpace(pose))
					if jump > worst then
						worst, where = jump, `{part} with walk {c.walk}`
					end
				end
			end
			last = table.clone(c.puppet.pose)
		end
		for _ = 1, 4 do
			carry(creature, 1.3, SPEED, calm)
			carry(creature, 0.7, 0, calm)
		end
		if arguments[1] == "poses" or only then
			print(string.format("%-14s fastest turn %.1f degrees in a frame: %s", name, worst, where))
		end
		if worst > 9 then
			table.insert(Roblox.errors, `{name} snaps: {worst} degrees in one frame, {where}`)
		end
		creature:destroy()
	end
end)

test("giants step more slowly", function()
	local small, giant = build("WildBoar", 1), build("WildBoar", 4)
	local function steps(creature: any, speed: number): number
		creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
		Roblox.run(0.1)
		local before = creature.gait
		carry(creature, 4, speed)
		return creature.gait - before
	end
	local a, b = steps(small, SPEED), steps(giant, SPEED * 2)
	assert(b < a * 0.6 and b > 3, `{a} against {b}`)
	small:destroy()
	giant:destroy()
end)

test("a jump to another place is not walking, a turn on the spot is", function()
	local creature = build("BullDemon")
	creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
	Roblox.run(0.5)
	creature:setCFrame(CFrame.lookAt(Vector3.new(80, 0, 0), Vector3.new(80, 0, -1)))
	Roblox.run(FRAME * 2)
	assert(creature.walk == 0, "walked while jumping")
	for i = 1, 40 do
		local angle = i * math.rad(2)
		local at = Vector3.new(80, 0, 0)
		creature:setCFrame(CFrame.lookAt(at, at + Vector3.new(math.sin(angle), 0, -math.cos(angle))))
		Roblox.run(FRAME)
	end
	assert(creature.walk > 0.9, `turning gives {creature.walk}`)
	creature:destroy()
end)

test("far away it updates less often but steps as fast", function()
	local creature = build("MoonWolf")
	creature:setCFrame(CFrame.lookAt(Vector3.zero, -Vector3.zAxis))
	local camera = Roblox.workspace.CurrentCamera
	local before = camera.CFrame
	camera.CFrame = CFrame.lookAt(Vector3.new(0, 0, 700), Vector3.zero)
	Roblox.run(1)
	local start, updates, last = creature.gait, 0, creature.gait
	carry(creature, 4, SPEED, function(c)
		updates += if c.gait ~= last then 1 else 0
		last = c.gait
	end)
	camera.CFrame = before
	local gait = Creatures.gait.MoonWolf
	local wanted = 4 * SPEED / (4 * gait.leg * math.sin(math.rad(gait.swing)) * creature.scale) * 2 * math.pi
	local got = creature.gait - start
	assert(updates > 30 and updates < 100, `{updates} updates in 240 frames`)
	assert(math.abs(got - wanted) < wanted * 0.06, `{got} instead of {wanted}`)
	creature:destroy()
end)

test("a resident turns before it walks and never slides sideways", function()
	local Wander = Roblox.require("client/Game/Wander")
	local plot = CFrame.new(0, 0, 0)
	for _, size in { 1, 4 } do
		local walker
		Roblox.task.spawn(function()
			walker = Wander.create({ species = "BambooBear", rarity = 1, size = size }, Vector3.zero, Vector3.zAxis)
		end)
		Roblox.run(1)
		local travelled, sideways = 0, 0
		for _ = 1, 60 * 60 do
			local before = walker.position
			Wander.step(walker, FRAME, plot, { walker })
			local moved = walker.position - before
			travelled += moved.Magnitude
			sideways += (moved - walker.facing * moved:Dot(walker.facing)).Magnitude
			assert(walker.position.Magnitude < 200, "left the farm")
		end
		assert(travelled > 40, `size {size} only went {travelled}`)
		assert(sideways < travelled * 0.12, `size {size}: {sideways} of {travelled} sideways`)
		walker.creature:destroy()
	end
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
