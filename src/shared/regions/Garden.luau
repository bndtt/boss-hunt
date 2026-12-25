-- The ground the server lays in the Giant's Garden: long lawn, mushroom ring, puddle, flower bed, vegetable patch.
local rgb = Color3.fromRGB
local PUDDLE = { color = rgb(88, 186, 214) }
return {
	steps = { rgb(104, 166, 70), rgb(112, 124, 74), rgb(108, 160, 128), rgb(134, 98, 72), rgb(120, 86, 62) },
	patch = rgb(148, 190, 90),
	wild = rgb(74, 116, 60),
	stone = rgb(178, 166, 146),
	stone2 = rgb(120, 104, 92),
	path = rgb(176, 146, 108),
	path2 = rgb(116, 78, 52),
	seat = rgb(226, 168, 62),
	pools = { [3] = PUDDLE },
}
