-- The ground the server lays at the Last Stop: moonlit sand, platform tiles, dark water, cinders between the sidings, station marble.
local rgb = Color3.fromRGB
return {
	steps = { rgb(88, 138, 142), rgb(128, 96, 88), rgb(24, 74, 108), rgb(70, 78, 92), rgb(142, 124, 100) },
	patch = rgb(110, 152, 146),
	wild = rgb(38, 88, 104),
	stone = rgb(74, 108, 118),
	stone2 = rgb(38, 62, 78),
	path = rgb(142, 130, 116),
	path2 = rgb(112, 32, 50),
	seat = rgb(206, 148, 52),
	pools = { [3] = { color = rgb(34, 104, 140) } },
}
