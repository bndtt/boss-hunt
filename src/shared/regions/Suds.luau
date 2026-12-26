-- The ground the server lays in Sudsea: tiles under a little water, warmer where the towels lie, deep where the foam is.
local rgb = Color3.fromRGB
return {
	steps = { rgb(74, 160, 164), rgb(116, 176, 158), rgb(146, 128, 178), rgb(196, 152, 124), rgb(92, 142, 170) },
	patch = rgb(150, 194, 188),
	wild = rgb(62, 132, 142),
	stone = rgb(96, 164, 160),
	stone2 = rgb(176, 84, 92),
	path = rgb(178, 158, 134),
	path2 = rgb(196, 92, 96),
	seat = rgb(208, 164, 72),
	pools = { [1] = { color = rgb(44, 148, 176) } },
}
