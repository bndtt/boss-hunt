-- sh tests/strips.sh: the real walk poses of every creature as numbers, for tools/walkstrips.py to draw and measure.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 2, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
Roblox.source("client/ui/Modal", { isOpen = function() return false end })
local CFrame, Vector3 = Roblox.CFrame, Roblox.Vector3
CFrame.fromOrientation = function(x: number, y: number, z: number): any
	local cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
	return CFrame.fromMatrix(
		Vector3.zero,
		Vector3.new(cy * cz + sy * sx * sz, cx * sz, cy * sx * sz - sy * cz),
		Vector3.new(sy * sx * cz - cy * sz, cx * cz, cy * sx * cz + sy * sz)
	)
end

local Creatures = Roblox.require("client/fx/Creatures")
local Clock = Roblox.require("client/fx/Clock")
local Tune = Roblox.require("shared/Tune")
local Config = Roblox.require("shared/Config")
Clock.each(function()
	return
end)

local FRAME, STEPS = 1 / 60, 32
local names = {}
for name in Creatures.info do
	if arguments[1] == "all" or arguments[1] == name then
		table.insert(names, name)
	end
end
table.sort(names)

local function dump(creature: any, label: string)
	local puppet = creature.puppet
	local segs, place = puppet.asset.segs, {}
	print(string.format("M %s %.4f %.4f %.4f", label, creature.walk, creature.cf.Position.Z, creature.gait))
	for _, name in puppet.asset.order do
		local own = segs[name]
		local up = if own.parent then place[own.parent] else CFrame.identity
		local pose = puppet.pose[name]
		place[name] = if pose then up * CFrame.new(own.pivot) * pose * CFrame.new(-own.pivot) else up
		local c = place[name]
		local x, y, z = c.RightVector, c.UpVector, -c.LookVector
		print(string.format("S %s %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f", name, c.Position.X, c.Position.Y, c.Position.Z, x.X, x.Y, x.Z, y.X, y.Y, y.Z, z.X, z.Y, z.Z))
	end
	local at = puppet.cf.Position
	print(string.format("P %.5f %.5f %.5f %.5f %.5f %.5f", at.X, at.Y, at.Z, puppet.stretch.X, puppet.stretch.Y, puppet.stretch.Z))
end

for _, name in names do
	for _, size in { 1, #Config.sizes } do
		local creature
		Roblox.task.spawn(function()
			creature = Creatures.build(name, { size = size, limit = true })
		end)
		Roblox.run(1)
		-- as Game/Wander: a capped boss walks by its real size
		local real = creature.scale / (Creatures.info[name].base or 1)
		local speed = Tune.get("farmWalkSpeed") * math.sqrt(math.min(Config.sizes[size].scale, real))
		local z = 0
		local function step(pace: number)
			z -= pace * FRAME
			local at = Vector3.new(0, 0, z)
			creature:setCFrame(CFrame.lookAt(at, at - Vector3.zAxis))
			Roblox.run(FRAME)
		end
		step(0)
		creature.t, creature.gait = 3, 0
		Roblox.run(0.5)
		print(string.format("C %s %d %.5f %.3f %.3f", name, size, creature.scale, speed, creature.height))
		dump(creature, "stand")
		for _ = 1, 60 do
			step(speed)
		end
		local cell = 2 * math.pi / STEPS
		local first = (math.floor(creature.gait / (2 * math.pi)) + 1) * 2 * math.pi
		local at, frames = 0, 0
		while at < STEPS and frames < 6000 do
			step(speed)
			frames += 1
			if creature.gait >= first + at * cell then
				dump(creature, `g{at}`)
				at += 1
			end
		end
		print(string.format("E %.3f", frames * FRAME))
		creature:destroy()
	end
end
