-- Runs a creature's real MOVES outside Roblox and prints its poses as JSON, so Blender can photograph them.
-- tools/bin/luau tools/pose_dump.luau -a "$(cat src/client/fx/Creatures.luau)" CloudRam idle:1 walk:0.2 > .tmp/look/pose.json
-- then: creatures_heaven1.py -- look CloudRam pose=<that file>
local arguments = { ... }
local source, species = arguments[1], arguments[2]
local M = {}
M.__mul = function(a, b)
	local c = {}
	for i = 0, 3 do
		for j = 1, 4 do
			local v = 0
			for k = 0, 3 do
				v += a[i * 4 + k + 1] * b[k * 4 + j]
			end
			c[i * 4 + j] = v
		end
	end
	return setmetatable(c, M)
end
local function matrix(...) return setmetatable({ ... }, M) end
local function new(x, y, z) return matrix(1, 0, 0, x or 0, 0, 1, 0, y or 0, 0, 0, 1, z or 0, 0, 0, 0, 1) end
local function fromOrientation(x, y, z)
	local a, b, c, d, e, f = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
	return matrix(c, 0, d, 0, 0, 1, 0, 0, -d, 0, c, 0, 0, 0, 0, 1) * matrix(1, 0, 0, 0, 0, a, -b, 0, 0, b, a, 0, 0, 0, 0, 1) * matrix(e, -f, 0, 0, f, e, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1)
end
local CFrame = { new = new, fromOrientation = fromOrientation, identity = new() }
local from = assert(source:find("local sin, cos = math.sin, math.cos", 1, true))
local to = assert(source:find("local Creature = {}", from, true))
local moves = assert(loadstring("local CFrame = ...\n" .. source:sub(from, to - 1) .. "\nreturn MOVES"))(CFrame)
local shots = {}
for i = 3, #arguments do
	local mode, t = arguments[i]:match("(%a+):([%d%.]+)")
	local pose = {}
	local bob = moves[species](tonumber(t), if mode == "walk" then 1 else 0, pose)
	local parts = { `"bob":{bob}` }
	for name, m in pose do
		local rows = {}
		for r = 0, 3 do
			table.insert(rows, "[" .. table.concat(m, ",", r * 4 + 1, r * 4 + 4) .. "]")
		end
		table.insert(parts, `"{name}":[{table.concat(rows, ",")}]`)
	end
	table.insert(shots, "{" .. table.concat(parts, ",") .. "}")
end
print(`\{"{species}":[{table.concat(shots, ",")}]}`)
