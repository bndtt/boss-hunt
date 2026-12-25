-- The ground the server lays in the Clockwork City: winding lane, puppet workshop, water clock, clock square, theatre
-- street. Warm paving, so that the turquoise roofs and the brass stand out.
local rgb = Color3.fromRGB
local BASIN = { color = rgb(92, 206, 216) }
return {
	steps = { rgb(150, 200, 150), rgb(214, 170, 128), rgb(150, 188, 186), rgb(222, 178, 142), rgb(206, 138, 126) },
	patch = rgb(246, 214, 160),
	wild = rgb(150, 116, 112),
	stone = rgb(232, 200, 172),
	stone2 = rgb(168, 126, 122),
	path = rgb(226, 190, 158),
	path2 = rgb(208, 88, 72),
	seat = rgb(226, 166, 74),
	pools = { [3] = BASIN },
}
