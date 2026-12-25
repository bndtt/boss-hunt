-- The ground the server lays in the Underworld: lily shore, river of souls, field of giants, street of lanterns, court.
-- Lighter than it should look: this region is the only one that lies in the dark.
local rgb = Color3.fromRGB
local SOULS = { color = rgb(56, 214, 204), neon = true }
return {
	steps = { rgb(92, 70, 138), rgb(62, 104, 134), rgb(142, 128, 172), rgb(128, 62, 96), rgb(74, 66, 134) },
	patch = rgb(168, 150, 214),
	wild = rgb(66, 56, 112),
	stone = rgb(150, 140, 190),
	stone2 = rgb(96, 84, 144),
	path = rgb(126, 114, 168),
	path2 = rgb(178, 46, 66),
	seat = rgb(40, 150, 152),
	pools = { [1] = SOULS, [2] = SOULS },
}
