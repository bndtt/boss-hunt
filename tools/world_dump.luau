-- Runs World and Scenery in the fake Roblox and prints every part, for assets/blender/world_view.py. Called by tools/world_view.sh.
local Roblox = require("../tests/roblox")
local arguments = require("../tests/handed")(...)
local farms = arguments[1]
for i = 2, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local nothing = setmetatable({}, { __index = function() return function() return Roblox.new("Frame") end end })
Roblox.source("client/ui/Art", { set = function() end })
Roblox.source("client/ui/Format", { short = tostring })
Roblox.source("client/ui/Icons", nothing)

-- the fake ignores rotations; a picture can't
local CFrame, Vector3 = Roblox.CFrame, Roblox.Vector3
function CFrame.Angles(rx: number, ry: number, rz: number)
	local function about(axis: string, a: number)
		local c, s = math.cos(a), math.sin(a)
		if axis == "x" then
			return CFrame.fromMatrix(Vector3.zero, Vector3.new(1, 0, 0), Vector3.new(0, c, s))
		elseif axis == "y" then
			return CFrame.fromMatrix(Vector3.zero, Vector3.new(c, 0, -s), Vector3.new(0, 1, 0))
		end
		return CFrame.fromMatrix(Vector3.zero, Vector3.new(c, s, 0), Vector3.new(-s, c, 0))
	end
	return about("x", rx) * about("y", ry) * about("z", rz)
end

local Mesh = Roblox.require("client/fx/Mesh")
local get, tagged = Mesh.get, {}
function Mesh.get(name: string)
	local asset = get(name)
	if not tagged[name] then
		tagged[name] = true
		for i, piece in asset.pieces do
			piece.part:SetAttribute("Mesh", `{name}:{i}`)
		end
	end
	return asset
end
local Players = Roblox.player.Parent
for i, rate in farms:split(",") do
	local p = if i == 1 then Roblox.player else Roblox.new("Player")
	p.UserId, p.DisplayName, p.Parent = i, "Player", Players
	p:SetAttribute("Plot", i)
	p:SetAttribute("FarmGold", tonumber(rate))
end
Roblox.require("shared/World").build()
Roblox.task.spawn(Roblox.require, "client/fx/Scenery")
Roblox.run(12)
for _, problem in Roblox.errors do
	print("ERROR", problem)
end
for _, p in Roblox.workspace:GetDescendants() do
	if p:IsA("BasePart") and p.Transparency < 1 then
		local c, r, u, l, s = p.CFrame, p.CFrame.RightVector, p.CFrame.UpVector, p.CFrame.LookVector, p.Size
		local color = p.Color or { R = 1, G = 1, B = 1 }
		local kind = p:GetAttribute("Mesh") or if p.Shape and p.Shape.Name == "Cylinder" then "cylinder" else "block"
		print("P", kind, c.X, c.Y, c.Z, r.X, r.Y, r.Z, u.X, u.Y, u.Z, -l.X, -l.Y, -l.Z, s.X, s.Y, s.Z, color.R, color.G, color.B, if p.Material == Roblox.Enum.Material.Neon then 1 else 0)
	end
end
