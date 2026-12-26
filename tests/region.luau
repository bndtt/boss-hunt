-- sh tests/region.sh   A closed region costs nothing, and an open one places every piece it names.
-- With `dump` it prints where every block and mesh of the open region stands, for a picture made outside Studio.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
local id, dump = arguments[1], arguments[2] == "dump"
local texts = {}
for i = 3, #arguments, 2 do
	texts[arguments[i]] = arguments[i + 1]
end
local open = arguments[2] ~= "closed"
if not open then
	local text, n = texts["shared/Config"]:gsub("local OPEN = 5", "local OPEN = 3")
	assert(n == 1, "Config opens its regions differently")
	texts["shared/Config"] = text
else
	-- a region that players cannot reach yet is opened here, with every one before it
	local list = texts["shared/Config"]:match("\n\tregions = {(.-)\n\t} ::")
	local number, at = 0, 0
	for name in list:gmatch('\n\t\t\tid = "(%w+)"') do
		number += 1
		at = if name == id then number else at
	end
	assert(at > 0, `Config has no region {id}`)
	texts["shared/Config"] = texts["shared/Config"]:gsub("local OPEN = 5", `local OPEN = {math.max(5, at)}`)
end
for path, text in texts do
	Roblox.source(path, text)
end
Roblox.source("client/ui/Art", { set = function() end })
Roblox.source("client/ui/Format", { short = tostring })
-- The stub leaves turns out; here they decide where things end up.
local V = Roblox.Vector3.new
function Roblox.CFrame.Angles(x: number, y: number, z: number)
	local cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
	return Roblox.CFrame.fromMatrix(V(0, 0, 0), V(cy * cz, cx * sz + sx * sy * cz, sx * sz - cx * sy * cz), V(-cy * sz, cx * cz - sx * sy * sz, sx * cz + cx * sy * sz))
end

local Mesh = Roblox.require("client/fx/Mesh")
local look = Roblox.require(`client/fx/regions/{id}`)
if not open then
	Roblox.task.spawn(Roblox.require, "client/fx/Scenery")
	Roblox.run(30)
	assert(#Roblox.errors == 0, Roblox.errors[1])
	assert(not Mesh.ready(look.asset) and not Mesh.ready(look.gate.asset), "a model of the closed region was loaded")
	print(`{id} closed: nothing loaded, {#Roblox.workspace.Scenery:GetChildren()} pieces of the open road`)
	return
end

local Layout = Roblox.require("shared/Layout")
Roblox.require("shared/World").build()
-- regions load by distance; here all of them are wanted at once
local Tune = Roblox.require("shared/Tune")
Tune.set("regionScenery", 60000)
Tune.set("regionNear", 60000)
Roblox.task.spawn(Roblox.require, "client/fx/Preload")
Roblox.task.spawn(Roblox.require, "client/fx/Scenery")
Roblox.run(40 * #Layout.REGIONS)
assert(#Roblox.errors == 0, Roblox.errors[1])
local segs: { [string]: number } = {}
for _, piece in Mesh.get(look.asset).pieces do
	segs[piece.seg] = 0
end
local from = Layout.region(id).z + 20
local count, shadows = 0, 0
local function visit(item: any, kind: string)
	for _, p in item:GetChildren() do
		if p.ClassName == "Folder" then
			visit(p, kind)
		elseif p.CFrame and p.Position then
			local at = p.CFrame.Position
			if at.Z < from then
				if segs[p.Name] and kind == "mesh" then
					segs[p.Name] += 1
					count += 1
					shadows += if p.CastShadow then 1 else 0
				end
				if dump then
					local c, x, y, z = p.Color, p.CFrame:VectorToWorldSpace(Roblox.Vector3.new(1, 0, 0)), p.CFrame:VectorToWorldSpace(Roblox.Vector3.new(0, 1, 0)), p.CFrame:VectorToWorldSpace(Roblox.Vector3.new(0, 0, 1))
					local s = p.Size
					print("P", kind, p.Name, if p.Shape then "cylinder" else "block", p.Transparency, s.X, s.Y, s.Z, at.X, at.Y, at.Z, x.X, x.Y, x.Z, y.X, y.Y, y.Z, z.X, z.Y, z.Z, if c then `{c.R} {c.G} {c.B}` else "1 1 1")
				end
			end
		end
	end
end
visit(Roblox.workspace.World, "part")
visit(Roblox.workspace.Scenery, "mesh")
local gate = Layout.gate(id).Position
if dump then
	print("GATE", gate.X, gate.Y, gate.Z, look.asset, look.gate.asset)
end
local named = {}
local function name(list: { string })
	for _, seg in list do
		assert(segs[seg], `{seg} is not a piece of {look.asset}`)
		named[seg] = true
	end
end
for _, step in look.steps do
	name(step.tall)
	name(step.low)
	name(step.big)
end
name(look.cliffs)
name(look.far)
name(look.flat or {})
if look.water then
	named[look.water.fish] = true -- swims beside the player, see fx/Water
	segs[look.water.fish] = 1
end
name({ look.ledge, look.lamp, look.stairs, look.behind and look.behind.seg })
for seg in segs do
	assert(named[seg], `{seg} is never placed`)
end
print(`{id} open: {count} meshes placed, {shadows} cast a shadow, every piece known and used`)
