-- The ground the server lays on the Frozen Peaks: snowy pines, hot springs, frozen lake, ice caves, summit temple. The
-- snow stays well below white: this region has little light, but the plaster of World brightens it.
local rgb = Color3.fromRGB
local HOT = { color = rgb(84, 214, 214), neon = true }
return {
	steps = { rgb(186, 206, 236), rgb(166, 188, 222), rgb(112, 176, 226), rgb(104, 136, 200), rgb(196, 206, 238) },
	patch = rgb(222, 234, 250),
	wild = rgb(150, 176, 220),
	stone = rgb(176, 190, 222),
	stone2 = rgb(116, 134, 184),
	path = rgb(150, 166, 206),
	path2 = rgb(190, 62, 76),
	seat = rgb(62, 130, 206),
	pools = { [2] = HOT, [3] = { color = rgb(150, 214, 246) } },
}
