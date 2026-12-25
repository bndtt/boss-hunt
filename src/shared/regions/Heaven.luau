-- The ground the server lays in the Heavenly Palace. The lightest stone stays below white, because the sun and World's
-- plaster make it brighter still. A pool is { color, neon? }.
local rgb = Color3.fromRGB
local SKY_WATER = { color = rgb(92, 178, 240) }
return {
	steps = { rgb(132, 204, 162), rgb(160, 192, 230), rgb(226, 200, 146), rgb(172, 158, 214), rgb(104, 128, 194) },
	patch = rgb(222, 226, 244),
	wild = rgb(166, 186, 228),
	stone = rgb(200, 204, 226),
	stone2 = rgb(146, 150, 200),
	path = rgb(206, 206, 224),
	path2 = rgb(222, 178, 92),
	seat = rgb(74, 62, 158),
	pools = { [2] = SKY_WATER, [4] = SKY_WATER },
}
