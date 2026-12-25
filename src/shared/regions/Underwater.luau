-- The ground of the Underwater Palace. Fields: shared/regions/Forest.
local rgb = Color3.fromRGB
return {
	-- warm sand, kelp green, pearl lilac, drowned stone, deep blue
	steps = { rgb(246, 222, 178), rgb(78, 156, 128), rgb(208, 196, 234), rgb(122, 168, 192), rgb(66, 76, 142) },
	patch = rgb(214, 250, 240),
	wild = rgb(62, 100, 148),
	stone = rgb(206, 224, 234),
	stone2 = rgb(116, 150, 184),
	path = rgb(232, 228, 218),
	path2 = rgb(146, 166, 194),
	seat = rgb(226, 92, 112),
	pools = { [3] = { color = rgb(110, 228, 226) }, [5] = { color = rgb(40, 176, 226), neon = true } },
}
