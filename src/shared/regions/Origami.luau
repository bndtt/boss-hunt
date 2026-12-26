-- The ground the server lays in the Foldaway Isles, one sheet of coloured paper per step: butter yellow, party pink, sea blue,
-- parcel turquoise, spring green.
local rgb = Color3.fromRGB
return {
	steps = { rgb(196, 158, 74), rgb(196, 98, 106), rgb(48, 118, 186), rgb(58, 142, 146), rgb(112, 160, 74) },
	patch = rgb(222, 186, 116),
	wild = rgb(112, 160, 96),
	stone = rgb(196, 150, 104),
	stone2 = rgb(52, 112, 150),
	path = rgb(188, 172, 150),
	path2 = rgb(168, 62, 70),
	seat = rgb(216, 156, 50),
	pools = { [3] = { color = rgb(54, 150, 220) } },
}
