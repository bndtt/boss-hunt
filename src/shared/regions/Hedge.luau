-- The ground the server lays in the Hedge Fund: golden gravel, rose gravel, the sand of the maze, a lawn, lilac marble, and one path of white gravel between two borders of box.
local rgb = Color3.fromRGB
return {
	steps = { rgb(188, 148, 84), rgb(170, 124, 116), rgb(182, 160, 122), rgb(112, 146, 62), rgb(128, 124, 148) },
	patch = rgb(176, 138, 92),
	wild = rgb(72, 108, 48),
	stone = rgb(158, 142, 132),
	stone2 = rgb(190, 104, 88),
	path = rgb(178, 164, 142),
	path2 = rgb(84, 128, 48),
	seat = rgb(196, 150, 60),
	pools = { [2] = { color = rgb(84, 160, 196) } },
}
