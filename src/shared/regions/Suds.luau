-- The ground the server lays in Sudsea: tiles under a little water, warmer where the towels lie, deep where the foam is.
local rgb = Color3.fromRGB
return {
	steps = { rgb(92, 188, 196), rgb(136, 196, 174), rgb(158, 138, 192), rgb(206, 164, 134), rgb(102, 158, 190) },
	patch = rgb(168, 212, 206),
	wild = rgb(74, 156, 168),
	stone = rgb(112, 184, 180),
	stone2 = rgb(176, 84, 92),
	path = rgb(178, 158, 134),
	path2 = rgb(196, 92, 96),
	seat = rgb(208, 164, 72),
	pools = { [1] = { color = rgb(44, 148, 176) } },
}
