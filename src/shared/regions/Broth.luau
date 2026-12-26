-- The ground the server lays in Simmerwater: planks, wet slate, broth, lotus leaves, ash.
local rgb = Color3.fromRGB
return {
	steps = { rgb(158, 108, 78), rgb(76, 112, 134), rgb(230, 156, 66), rgb(104, 140, 104), rgb(92, 66, 78) },
	patch = rgb(222, 164, 96),
	wild = rgb(214, 142, 62),
	stone = rgb(176, 128, 96),
	stone2 = rgb(92, 60, 58),
	path = rgb(176, 146, 114),
	path2 = rgb(104, 66, 56),
	seat = rgb(214, 62, 56),
	pools = { [1] = { color = rgb(226, 150, 62) }, [3] = { color = rgb(250, 196, 108) } },
}
