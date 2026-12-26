-- The ground the server lays on the Mirror Flats: salt crust, pale sand, wet blue salt, lilac salt, rose salt in the first sun.
local rgb = Color3.fromRGB
return {
	steps = { rgb(166, 152, 178), rgb(174, 152, 164), rgb(128, 146, 182), rgb(152, 142, 184), rgb(184, 150, 162) },
	patch = rgb(188, 176, 196),
	wild = rgb(112, 112, 160),
	stone = rgb(158, 150, 184),
	stone2 = rgb(64, 66, 122),
	path = rgb(106, 122, 172),
	path2 = rgb(58, 62, 120),
	seat = rgb(204, 156, 84),
	pools = { [3] = { color = rgb(92, 164, 196) } },
}
