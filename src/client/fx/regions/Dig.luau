-- The Big Dig: a building site as large as a city, and nobody has the plan any more. Red clay, painted steel, a morning sky full
-- of cranes, and along the road one street of houses, each a little further than the last. Its five steps: roadworks,
-- carpenters' yard, concrete, pit, steel deck. At the end stands the largest dump truck there is, waiting so long that grass
-- grows on its load.
local rgb = Color3.fromRGB
return {
	asset = "DigScenery",
	steps = {
		{ tall = { "floodT", "signT", "floodT" }, low = { "coneL", "barL", "slabL", "holeL", "coneL" }, big = { "rollerB", "reelB" } },
		{ tall = { "pencilT", "ladderT", "pencilT" }, low = { "sawL", "planL", "paintL", "nailL", "sawL" }, big = { "timberB", "frameB" } },
		{ tall = { "siloT", "rebarT", "siloT" }, low = { "brickL", "sackL", "barrowL", "pawL", "brickL" }, big = { "wallB", "pipeB" } },
		{ tall = { "pillarT", "augerT", "pillarT" }, low = { "heapL", "rockL", "boneL", "flagL", "heapL" }, big = { "dumpB", "scoopB" } },
		{ tall = { "steelT", "mastT", "steelT" }, low = { "beamL", "nutL", "hookL", "coneL", "beamL" }, big = { "boxB", "looB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farcrane", "fartower", "farcraneR", "farsilo", "farcrane", "fartower" },
	small = 22,
	flat = {
		"coneL", "barL", "slabL", "holeL", "sawL", "planL", "paintL", "nailL", "brickL", "sackL", "barrowL", "pawL", "heapL", "rockL", "boneL", "flagL", "beamL", "nutL",
		"hookL", "farcrane", "farcraneR", "fartower", "farsilo", "truck", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "truck", back = 208, up = -1, scale = 1.3 },
	gate = { asset = "DigGate", lit = rgb(255, 226, 130) },
	mood = { sky = "paper", ambient = rgb(162, 156, 150), outdoor = rgb(170, 168, 164), air = rgb(92, 164, 232), decay = rgb(255, 220, 176), haze = 2.4, density = 0.27, clock = 9.4, brightness = 1.3 },
}
