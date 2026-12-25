-- The ground the server lays in the Celestial region: moon meadow, meteor field, crystal nebula, observatory, eclipse
-- court. Lighter than it should look: this region lies in the dark.
local rgb = Color3.fromRGB
return {
	steps = { rgb(158, 154, 188), rgb(112, 80, 100), rgb(132, 74, 150), rgb(84, 100, 164), rgb(66, 56, 118) },
	patch = rgb(214, 200, 232),
	wild = rgb(44, 38, 84),
	stone = rgb(196, 190, 214),
	stone2 = rgb(112, 104, 160),
	path = rgb(168, 160, 200),
	path2 = rgb(222, 168, 84),
	seat = rgb(214, 74, 142),
	pools = { [3] = { color = rgb(226, 84, 168), neon = true } },
}
