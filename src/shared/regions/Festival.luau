-- The ground the server lays at the Spirit Festival: cherry lane, food stalls, goldfish pond, stage of masks, fireworks
-- hill. An evening region, so the colours are a little lighter than they should look.
local rgb = Color3.fromRGB
local POND = { color = rgb(84, 168, 230) }
return {
	steps = { rgb(134, 166, 104), rgb(176, 132, 128), rgb(104, 150, 140), rgb(142, 104, 168), rgb(120, 134, 92) },
	patch = rgb(244, 190, 214),
	wild = rgb(96, 84, 122),
	stone = rgb(206, 182, 198),
	stone2 = rgb(138, 110, 156),
	path = rgb(188, 160, 170),
	path2 = rgb(206, 62, 78),
	seat = rgb(232, 168, 66),
	pools = { [3] = POND },
}
