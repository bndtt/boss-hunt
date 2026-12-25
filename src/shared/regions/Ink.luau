-- The ground the server lays in the Ink Scroll: paper in five shades, black edges along the path. Far below white, because
-- plaster in daylight turns out much brighter.
local rgb = Color3.fromRGB
local WATER = { color = rgb(168, 172, 178) }
return {
	steps = { rgb(178, 170, 154), rgb(186, 174, 160), rgb(160, 160, 160), rgb(180, 168, 146), rgb(192, 186, 174) },
	patch = rgb(150, 143, 132),
	wild = rgb(134, 129, 122),
	stone = rgb(172, 165, 154),
	stone2 = rgb(92, 88, 92),
	path = rgb(142, 137, 132),
	path2 = rgb(28, 26, 34),
	seat = rgb(178, 38, 26),
	pools = { [3] = WATER },
}
