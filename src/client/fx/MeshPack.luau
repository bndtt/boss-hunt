--!strict
--!optimize 2
-- Undoes the rearranging of tools/meshpack.py, which wrote the files in fx/meshes and explains the layout. Pure Luau.
local MeshPack = { VERSION = 1 }

-- The low bytes of `count` numbers start at `at`, their high bytes behind them. Even = up, odd = down.
local function step(from: buffer, at: number, count: number): number
	local z = buffer.readu8(from, at) + buffer.readu8(from, at + count) * 256
	return if z % 2 == 0 then z / 2 else -(z + 1) / 2
end

-- Where each of the meshes in an unpacked file starts.
function MeshPack.starts(from: buffer, count: number): { number }
	local starts: { number }, at = table.create(count), 0
	for i = 1, count do
		starts[i] = at
		at += 6 + buffer.readu16(from, at) * 6 + buffer.readu16(from, at + 2) * 9 + buffer.readu16(from, at + 4) * 3
	end
	return starts
end

-- One mesh in the layout Mesh.luau reads: sizes, palette, vertices, corners, colours.
function MeshPack.restore(from: buffer, at: number): buffer
	local nv, nf, np = buffer.readu16(from, at), buffer.readu16(from, at + 2), buffer.readu16(from, at + 4)
	local out = buffer.create(6 + np * 3 + nv * 6 + nf * 9)
	buffer.copy(out, 0, from, at, 6)
	at += 6
	for channel = 6, 8 do
		local value = 0
		for to = channel, channel + (np - 1) * 3, 3 do
			value += buffer.readu8(from, at)
			buffer.writeu8(out, to, value)
			at += 1
		end
	end
	local vertices = 6 + np * 3
	for axis = vertices, vertices + 4, 2 do
		local value = 0
		for to = axis, axis + (nv - 1) * 6, 6 do
			value += step(from, at, nv)
			buffer.writei16(out, to, value)
			at += 1
		end
		at += nv
	end
	local corners = vertices + nv * 6
	local colors = corners + nf * 6
	local corner, count = 0, nf * 3
	local steps = at + count * 2
	local last: { number } = table.create(nv, -1)
	local color = 0
	for face = 0, nf - 1 do
		corner += step(from, at + face, count)
		local a = bit32.band(corner, 0xFFFF)
		local b = bit32.band(corner + step(from, at + nf + face, count), 0xFFFF)
		local c = bit32.band(corner + step(from, at + nf * 2 + face, count), 0xFFFF)
		local to = corners + face * 6
		buffer.writeu16(out, to, a)
		buffer.writeu16(out, to + 2, b)
		buffer.writeu16(out, to + 4, c)
		-- each corner counts from the colour its vertex had last; a new vertex from the corner before
		to = colors + face * 3
		local known = last[a + 1]
		color = ((if known < 0 then color else known) + buffer.readu8(from, steps + face)) % 256
		last[a + 1] = color
		buffer.writeu8(out, to, color)
		known = last[b + 1]
		color = ((if known < 0 then color else known) + buffer.readu8(from, steps + nf + face)) % 256
		last[b + 1] = color
		buffer.writeu8(out, to + 1, color)
		known = last[c + 1]
		color = ((if known < 0 then color else known) + buffer.readu8(from, steps + nf * 2 + face)) % 256
		last[c + 1] = color
		buffer.writeu8(out, to + 2, color)
	end
	return out
end

return MeshPack
