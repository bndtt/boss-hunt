-- The ground the server lays in the Clockwork City: winding lane, puppet workshop, water clock, clock square, theatre
-- street. Warm paving, so that the turquoise roofs and the brass stand out.
local rgb = Color3.fromRGB
local BASIN = { color = rgb(92, 206, 216) }
return {
	steps = { rgb(126, 178, 128), rgb(186, 142, 104), rgb(130, 170, 170), rgb(192, 146, 112), rgb(178, 108, 100) },
	patch = rgb(218, 180, 124),
	wild = rgb(150, 116, 112),
	stone = rgb(190, 156, 132),
	stone2 = rgb(136, 98, 98),
	path = rgb(184, 148, 122),
	path2 = rgb(178, 62, 54),
	seat = rgb(226, 166, 74),
	pools = { [3] = BASIN },
}
