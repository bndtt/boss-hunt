-- Plays one strike in the fake Roblox of tests/ and prints what stands where, for tools/film.py to draw.
local Roblox = require("../tests/roblox")
local arguments = { ... }
local weapon, species, mode, step = arguments[1], arguments[2], arguments[3], tonumber(arguments[4]) :: number
local supplied: { [string]: string } = {}
for i = 5, #arguments, 2 do
	supplied[arguments[i]] = arguments[i + 1]
	Roblox.source(arguments[i], arguments[i + 1])
end
local CFrame, Vector3 = Roblox.CFrame, Roblox.Vector3
-- the tests ignore turns; a picture needs them
function CFrame.fromAxisAngle(axis, angle)
	local a, c, s = axis.Unit, math.cos(angle), math.sin(angle)
	local function turn(v)
		return v * c + a:Cross(v) * s + a * (a:Dot(v) * (1 - c))
	end
	return CFrame.fromMatrix(Vector3.zero, turn(Vector3.xAxis), turn(Vector3.yAxis))
end
function CFrame.Angles(x, y, z)
	return CFrame.fromAxisAngle(Vector3.xAxis, x or 0) * CFrame.fromAxisAngle(Vector3.yAxis, y or 0) * CFrame.fromAxisAngle(Vector3.zAxis, z or 0)
end
function CFrame.fromOrientation(x, y, z)
	return CFrame.fromAxisAngle(Vector3.yAxis, y or 0) * CFrame.fromAxisAngle(Vector3.xAxis, x or 0) * CFrame.fromAxisAngle(Vector3.zAxis, z or 0)
end
function CFrame.lookAt(from, to, up)
	local l = (to - from).Unit
	local r = l:Cross(up or Vector3.yAxis)
	r = if r.Magnitude < 1e-6 then Vector3.xAxis else r.Unit
	return CFrame.fromMatrix(from, r, r:Cross(l))
end
local make = CFrame.fromMatrix
function CFrame.fromMatrix(p, r, u, _)
	return make(p, r, u)
end

local Mesh = Roblox.require("client/fx/Mesh")
local Strikes = Roblox.require("client/fx/Strikes")
local Creatures = Roblox.require("client/fx/Creatures")
local Weapons = Roblox.require("client/fx/Weapons")
local Layout = Roblox.require("shared/Layout")
for name in supplied do
	local asset = name:match("^client/fx/meshes/(.+)$")
	if asset and not asset:match("_%d$") then
		Roblox.task.spawn(function()
			for i, piece in Mesh.get(asset).pieces do
				piece.part.Key = `{asset}#{i}`
			end
		end)
	end
end
Roblox.run(1)

local character = Roblox.new("Model")
local humanoid = Roblox.new("Humanoid")
humanoid.RigType, humanoid.HipHeight = Roblox.Enum.HumanoidRigType.R15, 2
humanoid.Parent = character
for name, size in { HumanoidRootPart = Vector3.new(2, 4.6, 1), RightHand = Vector3.new(0.7, 0.7, 0.7) } do
	local part = Roblox.new("Part")
	part.Name, part.Size, part.Color = name, size, { R = 0.9, G = 0.35, B = 0.3 }
	part.Parent = character
end
character.Parent = Roblox.workspace
Roblox.player.Character = character
Weapons.equip(character, weapon)

local creature = Creatures.build(species, {})
-- a boss stands in its arena, everything else in its herd
creature:setCFrame(if creature.height > 25 then Layout.boss("Forest") else CFrame.new(Layout.herd("Forest", 1)))
local over = false
Roblox.task.spawn(function()
	Strikes.play({ character = character, creature = creature, full = mode == "full", result = { win = true, species = species, weapon = weapon, quality = "perfect", damage = 5000, hp = 240 } })
	over = true
end)
local function n(x: number): string
	return string.format("%.3f", x)
end
local t = 0
while not over and t < 15 do
	local cam = Roblox.workspace.CurrentCamera
	local root = character.HumanoidRootPart
	character.RightHand.CFrame = root.CFrame * CFrame.new(1.3, 1.6, -1.2) * CFrame.Angles(math.rad(130), 0, 0)
	local function row(v: any)
		local p, r, u, l = v.Position, v.RightVector, v.UpVector, v.LookVector
		return table.concat({ n(p.X), n(p.Y), n(p.Z), n(r.X), n(r.Y), n(r.Z), n(u.X), n(u.Y), n(u.Z), n(l.X), n(l.Y), n(l.Z) }, " ")
	end
	print(`F {n(t)} {n(cam.FieldOfView)} {row(cam.CFrame)}`)
	for _, p in Roblox.workspace:GetDescendants() do
		if (p.ClassName == "Part" or p.ClassName == "MeshPart") and p.Transparency < 0.98 then
			local c = p.Color or { R = 1, G = 1, B = 1 }
			local ball = p.Shape and p.Shape.Name == "Ball"
			print(`P {p.Key or (if ball then "ball" else "box")} {if p.Material and p.Material.Name == "Neon" then 1 else 0} {n(p.Transparency)} {n(c.R)} {n(c.G)} {n(c.B)} {n(p.Size.X)} {n(p.Size.Y)} {n(p.Size.Z)} {row(p.CFrame)}`)
		end
	end
	Roblox.run(step)
	t += step
end
for _, problem in Roblox.errors do
	print("E " .. problem)
end
