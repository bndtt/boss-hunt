-- The ground the server lays at the Weather Works: the top side of a cloud, a little darker where the storms are cooked.
local rgb = Color3.fromRGB
return {
	steps = { rgb(144, 162, 198), rgb(166, 174, 202), rgb(150, 172, 196), rgb(182, 160, 184), rgb(108, 100, 154) },
	patch = rgb(180, 192, 218),
	wild = rgb(112, 132, 178),
	stone = rgb(140, 154, 190),
	stone2 = rgb(150, 86, 54),
	path = rgb(168, 104, 72),
	path2 = rgb(94, 50, 40),
	seat = rgb(204, 156, 84),
	pools = { [1] = { color = rgb(84, 158, 214) } },
}
