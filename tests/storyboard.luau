-- sh tools/storyboard.sh <weapon> <creature> <full|short|windup> [time of the first picture] [seconds between]
-- Plays one finishing scene outside Studio with real rotations and prints what the camera would see at many moments, for
-- tools/storyboard.py to draw. No particles, highlights or light: it is for framing, sizes and timing.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
local weapon, species, kind, first, every = arguments[1], arguments[2], arguments[3], tonumber(arguments[4]), tonumber(arguments[5])

-- The test stand-in ignores rotations. These replace them.
local CFrame, Vector3 = Roblox.CFrame, Roblox.Vector3
local identity = CFrame.identity
local CF = getmetatable(identity)
local function make(p: any, r: any, u: any): any
	return setmetatable({ Position = p, RightVector = r, UpVector = u, LookVector = -r:Cross(u), X = p.X, Y = p.Y, Z = p.Z }, CF)
end
local function axisAngle(axis: any, angle: number): any
	local c, s = math.cos(angle), math.sin(angle)
	local function turn(v: any): any
		return v * c + axis:Cross(v) * s + axis * (axis:Dot(v) * (1 - c))
	end
	return make(Vector3.zero, turn(Vector3.xAxis), turn(Vector3.yAxis))
end
CFrame.fromAxisAngle = axisAngle
CFrame.Angles = function(x: number, y: number?, z: number?)
	return axisAngle(Vector3.xAxis, x) * axisAngle(Vector3.yAxis, y or 0) * axisAngle(Vector3.zAxis, z or 0)
end
CFrame.fromOrientation = function(x: number, y: number?, z: number?)
	return axisAngle(Vector3.yAxis, y or 0) * axisAngle(Vector3.xAxis, x) * axisAngle(Vector3.zAxis, z or 0)
end
CFrame.fromMatrix = make
local flatLook = CFrame.lookAt
CFrame.lookAt = function(from: any, to: any, up: any?)
	if not up then
		return flatLook(from, to)
	end
	local l = (to - from).Unit
	local r = l:Cross(up).Unit
	return make(from, r, r:Cross(l))
end
local get = CF.__index
local function blend(a: any, b: any, t: number): any
	local d = a.Rotation:Inverse() * b.Rotation
	local cos = math.clamp((d.RightVector.X + d.UpVector.Y - d.LookVector.Z - 1) / 2, -1, 1)
	local angle = math.acos(cos)
	local p = a.Position:Lerp(b.Position, t)
	if angle < 1e-4 then
		return make(p, a.RightVector, a.UpVector)
	end
	local back = -d.LookVector
	local axis = Vector3.new(d.UpVector.Z - back.Y, back.X - d.RightVector.Z, d.RightVector.Y - d.UpVector.X)
	axis = if axis.Magnitude < 1e-3 then Vector3.yAxis else axis.Unit
	local turned = a.Rotation * axisAngle(axis, angle * t)
	return make(p, turned.RightVector, turned.UpVector)
end
CF.__index = function(c, key)
	return if key == "Lerp" then blend else get(c, key)
end

for i = 6, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local frame = function()
	return Roblox.new("Frame")
end
Roblox.source("client/ui/Theme", setmetatable({ rarity = {} }, { __index = function() return {} end }))
Roblox.source("client/ui/Kit", setmetatable({}, { __index = function() return frame end }))
Roblox.source("client/ui/Modal", { apply = function() end })
Roblox.source("client/ui/Art", { set = function() end })
Roblox.source("client/ui/Icons", { make = frame })
Roblox.source("client/ui/Format", { short = tostring })

local workspace, task = Roblox.workspace, Roblox.task
local Mesh = Roblox.require("client/fx/Mesh")
local names = { "Fx", "SeaFx", weapon, species, "DragonSpirit", "Scarab", "SunBird" }
for i = 6, #arguments, 2 do
	local soul = arguments[i]:match("^client/fx/meshes/(Soul%a*)$")
	if soul then
		table.insert(names, soul)
	end
end
task.spawn(Mesh.preload, names)
Roblox.run(20)
for _, name in names do
	if Mesh.ready(name) then
		for i, piece in Mesh.get(name).pieces do
			piece.part:SetAttribute("Key", `{name}:{i}`)
		end
	end
end

-- An R15 body: joint = { parent, child, where it sits on each }
local V = Vector3.new
local LIMBS = {
	{ "Root", "HumanoidRootPart", "LowerTorso", V(0, -1, 0), V(0, 0, 0), V(2, 0.4, 1) },
	{ "Waist", "LowerTorso", "UpperTorso", V(0, 0.2, 0), V(0, -0.8, 0), V(2, 1.6, 1) },
	{ "Neck", "UpperTorso", "Head", V(0, 0.8, 0), V(0, -0.6, 0), V(1.2, 1.2, 1.2) },
	{ "RightShoulder", "UpperTorso", "RightUpperArm", V(1, 0.55, 0), V(-0.5, 0.4, 0), V(0.9, 1.2, 0.9) },
	{ "RightElbow", "RightUpperArm", "RightLowerArm", V(0, -0.35, 0), V(0, 0.25, 0), V(0.9, 1, 0.9) },
	{ "RightWrist", "RightLowerArm", "RightHand", V(0, -0.5, 0), V(0, 0.12, 0), V(0.9, 0.3, 0.9) },
	{ "LeftShoulder", "UpperTorso", "LeftUpperArm", V(-1, 0.55, 0), V(0.5, 0.4, 0), V(0.9, 1.2, 0.9) },
	{ "LeftElbow", "LeftUpperArm", "LeftLowerArm", V(0, -0.35, 0), V(0, 0.25, 0), V(0.9, 1, 0.9) },
	{ "RightHip", "LowerTorso", "RightUpperLeg", V(0.5, -0.2, 0), V(0, 0.5, 0), V(0.9, 1.3, 0.9) },
	{ "RightKnee", "RightUpperLeg", "RightLowerLeg", V(0, -0.5, 0), V(0, 0.4, 0), V(0.9, 1.4, 0.9) },
	{ "LeftHip", "LowerTorso", "LeftUpperLeg", V(-0.5, -0.2, 0), V(0, 0.5, 0), V(0.9, 1.3, 0.9) },
	{ "LeftKnee", "LeftUpperLeg", "LeftLowerLeg", V(0, -0.5, 0), V(0, 0.4, 0), V(0.9, 1.4, 0.9) },
}
local character = Roblox.new("Model")
local humanoid = Roblox.new("Humanoid")
humanoid.RigType, humanoid.HipHeight, humanoid.Health = Roblox.Enum.HumanoidRigType.R15, 2, 100
humanoid.Parent = character
local root = Roblox.new("Part")
root.Name, root.Size, root.Transparency = "HumanoidRootPart", V(2, 2, 1), 1
root.Parent = character
for _, limb in LIMBS do
	local part = Roblox.new("Part")
	part.Name, part.Size, part.Color = limb[3], limb[6], { R = 0.95, G = 0.62, B = 0.3 }
	part.Parent = character
	local joint = Roblox.new("Motor6D")
	joint.Name, joint.Transform = limb[1], CFrame.identity
	joint.Parent = character
end
character.Parent = workspace
Roblox.player.Character = character
Roblox.require("client/Game/Safety").watch(character, humanoid)
Roblox.PreSimulation:Connect(function()
	for _, limb in LIMBS do
		local joint = character:FindFirstChild(limb[1])
		character:FindFirstChild(limb[3]).CFrame = character:FindFirstChild(limb[2]).CFrame * CFrame.new(limb[4]) * joint.Transform * CFrame.new(-limb[5])
	end
end)

local Creatures = Roblox.require("client/fx/Creatures")
local Fx = Roblox.require("client/Game/Fx")
local Layout = Roblox.require("shared/Layout")
local boss = Creatures.info[species].height > 30
local at = if boss then Layout.boss("Forest") else CFrame.new(Layout.herd("Forest", 1))
local floor = at.Position.Y
root.CFrame = at * CFrame.new(0, 3, -20)
task.spawn(Fx.equip, character, weapon)
Roblox.run(1)

local function n(x: number): string
	return string.format("%.4g", x)
end
local function shot(t: number)
	local camera = workspace.CurrentCamera
	local function pose(c: any): string
		local p, r, u, b = c.Position, c.RightVector, c.UpVector, -c.LookVector
		return table.concat({ n(p.X), n(p.Y), n(p.Z), n(r.X), n(r.Y), n(r.Z), n(u.X), n(u.Y), n(u.Z), n(b.X), n(b.Y), n(b.Z) }, " ")
	end
	print(`shot {string.format("%.2f", t)} {n(camera.FieldOfView)} {n(floor)} {pose(camera.CFrame)}`)
	for _, p in workspace:GetDescendants() do
		if (p.ClassName == "MeshPart" or p.ClassName == "Part") and p.Transparency < 0.98 then
			local key = p:GetAttribute("Key") or (if p.Shape and p.Shape.Name == "Ball" then "ball" else "box")
			local c = p.Color or { R = 1, G = 1, B = 1 }
			local neon = p.Material and p.Material.Name == "Neon"
			print(`part {key} {n(p.Transparency)} {if neon then 1 else 0} {n(c.R)} {n(c.G)} {n(c.B)} {n(p.Size.X)} {n(p.Size.Y)} {n(p.Size.Z)} {pose(p.CFrame)}`)
		end
	end
end

local ended = false
if kind == "windup" then
	local charge = Fx.charge(character, weapon)
	workspace.CurrentCamera.CFrame = CFrame.lookAt(root.CFrame * V(7, 3, -12), root.CFrame.Position)
	Roblox.run(first)
	for i = 1, 6 do
		charge.set(i / 6)
		Roblox.run(every)
		shot(i * every)
	end
	charge.stop()
else
	local creature = Creatures.build(species, {})
	creature:setCFrame(at)
	Roblox.run(0.1)
	task.spawn(function()
		Fx.strike({ character = character, creature = creature, full = kind == "full", result = { win = true, species = species, weapon = weapon, quality = "perfect", damage = 5000, hp = 240 } })
		ended = true
	end)
	Roblox.run(first)
	local t = first
	while not ended do
		shot(t)
		Roblox.run(every)
		t += every
	end
	print(`end {string.format("%.2f", t)}`)
end
for _, problem in Roblox.errors do
	print("error", problem)
end
