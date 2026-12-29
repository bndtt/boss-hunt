-- sh tests/meshpack.sh   The game's own unpacking of real models, with stand-ins for what only Roblox has.
local Roblox = require("./roblox")
local MeshPack = require("../src/client/fx/MeshPack")
local files = (require :: any)((...))

local LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
local value = {}
for i = 1, 64 do
	value[LETTERS:byte(i)] = i - 1
end
value[("="):byte()] = 0
local function unbase(from: buffer): buffer
	local n = buffer.len(from)
	local pad = 0
	while pad < n and buffer.readu8(from, n - 1 - pad) == 61 do
		pad += 1
	end
	local size = n / 4 * 3 - pad
	local out = buffer.create(n / 4 * 3)
	local to = 0
	for i = 0, n - 4, 4 do
		local word = value[buffer.readu8(from, i)] * 262144 + value[buffer.readu8(from, i + 1)] * 4096
			+ value[buffer.readu8(from, i + 2)] * 64 + value[buffer.readu8(from, i + 3)]
		buffer.writeu8(out, to, word // 65536)
		buffer.writeu8(out, to + 1, word // 256)
		buffer.writeu8(out, to + 2, word)
		to += 3
	end
	local exact = buffer.create(size)
	buffer.copy(exact, 0, out, 0, size)
	return exact
end
local function text(data: string): string
	return buffer.tostring(unbase(buffer.fromstring(data)))
end

local contents, count = {}, 0
local slowest, triangles = 0, 0
for _, file in files do
	local raw = unbase(buffer.fromstring(file.raw))
	contents[text(file.frame)] = raw
	local starts = MeshPack.starts(raw, #file.blobs)
	for i, blob in file.blobs do
		local before = os.clock()
		local got = MeshPack.restore(raw, starts[i])
		local took = os.clock() - before
		if took > slowest then
			slowest, triangles = took, buffer.readu16(got, 2)
		end
		assert(buffer.tostring(got) == text(blob), `{file.name}: mesh {i} comes out different`)
		count += 1
	end
end
print(count)

if not files[1].packed then
	return
end

-- the whole way through Mesh.luau, once with the packed files and once with the old form, noting all it builds
local made: { any }
local Encoding, Assets = Roblox.service("EncodingService"), Roblox.service("AssetService")
Encoding.Base64Decode = function(_, from) return unbase(from) end
Encoding.DecompressBuffer = function(_, frame, algorithm)
	assert(algorithm == Roblox.Enum.CompressionAlgorithm.Zstd, "Zstd")
	return assert(contents[buffer.tostring(frame)], "a frame no file has")
end
Assets.CreateEditableMesh = function()
	local corners, faces = 0, 0
	return {
		AddColor = function(_, c)
			table.insert(made, `colour {c.R} {c.G} {c.B}`)
			return #made
		end,
		AddVertex = function(_, p)
			corners += 1
			table.insert(made, `{p.X} {p.Y} {p.Z}`)
			return corners
		end,
		AddTriangle = function(_, a, b, c)
			faces += 1
			table.insert(made, `{a} {b} {c}`)
			return faces
		end,
		SetFaceColors = function(_, face, colors)
			table.insert(made, `{face}: {table.concat(colors, " ")}`)
		end,
		Destroy = function() end,
	}
end
Roblox.source("shared/Tune", { get = function() return 1 end })
for _, name in { "Mesh", "MeshPack" } do
	Roblox.source(`client/fx/{name}`, assert((require :: any)((...) .. "_" .. name)))
end
for _, file in files do
	Roblox.source(`client/fx/meshes/{file.name}`, file.packed)
	Roblox.source(`client/fx/meshes/Old{file.name}`, file.old)
end
local Mesh = Roblox.require("client/fx/Mesh")
local function build(name: string): ({ any }, any)
	made = {}
	local ok, asset
	Roblox.task.spawn(function()
		ok, asset = pcall(Mesh.get, name)
	end)
	Roblox.run(60)
	assert(ok, asset)
	return made, asset
end
local models = 0
for _, file in files do
	if file.name:match("_%d$") then
		continue
	end
	local new, asset = build(file.name)
	local old, before = build("Old" .. file.name)
	assert(#new == #old and #new > 0, `{file.name}: builds {#new} things instead of {#old}`)
	for i, what in new do
		assert(what == old[i], `{file.name}: {what} instead of {old[i]}`)
	end
	assert(#asset.pieces == #before.pieces, file.name)
	models += 1
end
print(string.format("Mesh.luau builds %d models as it did from the old form; slowest mesh %d triangles, %.1f ms", models, triangles, slowest * 1000))
