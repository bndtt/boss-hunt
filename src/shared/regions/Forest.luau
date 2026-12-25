-- The ground the server lays. steps = the five levels, wild = around the arena, seat = the disc the boss stands on.
-- pools (optional) = small round pools along the edges of a step: [step] = { color, neon? }.
local rgb = Color3.fromRGB
return {
	steps = { rgb(118, 198, 88), rgb(186, 186, 78), rgb(66, 150, 94), rgb(142, 200, 78), rgb(88, 168, 108) },
	patch = rgb(255, 250, 170),
	wild = rgb(66, 150, 94),
	stone = rgb(222, 208, 206),
	stone2 = rgb(168, 146, 168),
	path = rgb(236, 206, 164),
	path2 = rgb(204, 164, 124),
	seat = rgb(86, 74, 112),
}
