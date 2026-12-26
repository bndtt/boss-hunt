-- The ground the server lays in the museum: each room in the colours of whoever painted it, a parquet path through all of them.
local rgb = Color3.fromRGB
return {
	steps = { rgb(46, 112, 96), rgb(186, 124, 40), rgb(106, 82, 76), rgb(44, 70, 148), rgb(172, 60, 104) },
	patch = rgb(120, 112, 160),
	wild = rgb(34, 76, 80),
	stone = rgb(66, 62, 104),
	stone2 = rgb(186, 134, 66),
	path = rgb(158, 104, 62),
	path2 = rgb(186, 138, 74),
	seat = rgb(190, 140, 66),
	pools = { [4] = { color = rgb(40, 116, 170) } },
}
