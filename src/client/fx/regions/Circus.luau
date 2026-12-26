-- The Velvet Circus: it stands there one morning, and the next morning it is gone. A sky of wine-red velvet, midnight blue, cream
-- and gold, strings of lamps. On both sides of the road hangs one curtain that is as long as the region, and something is waiting
-- behind it. Its five steps: dew meadow, caravans, midway, backstage, ring. At the end a stage with a moon on two ropes.
local rgb = Color3.fromRGB
return {
	asset = "CircusScenery",
	steps = {
		{ tall = { "mastT", "postT", "mastT" }, low = { "cloverL", "pegL", "spokeL", "cloverL" }, big = { "smalltentB", "haycartB" } },
		{ tall = { "irontT", "washT", "irontT" }, low = { "trunkL", "stoolL", "campL", "cloverL" }, big = { "vanB", "cageB" } },
		{ tall = { "balloonT", "strikerT", "balloonT" }, low = { "popL", "ticketL", "bottleL", "popL" }, big = { "stallB", "merryB" } },
		{ tall = { "stackT", "ladderT", "stackT" }, low = { "pinsL", "ballsL", "heavyL", "hoopL" }, big = { "mirrorB", "wireB" } },
		{ tall = { "spotT", "bannerT", "spotT" }, low = { "curbL", "roseL", "drumL", "roseL" }, big = { "seatsB", "entryB" } },
	},
	cliffs = { "curtA", "curtB" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "fartent", "farlights", "fartent", "farlights", "farballoon" },
	small = 24,
	flat = {
		"cloverL", "pegL", "spokeL", "trunkL", "stoolL", "campL", "popL", "ticketL", "bottleL", "pinsL", "ballsL", "heavyL", "hoopL", "curbL", "roseL", "drumL",
		"farlights", "fartent", "farballoon", "stage", "curtA", "curtB",
	},
	stairs = "stairs",
	behind = { seg = "stage", back = 212, up = -1, scale = 1.05 },
	gate = { asset = "CircusGate", lit = rgb(255, 200, 110) },
	mood = { sky = "paper", ambient = rgb(140, 124, 128), outdoor = rgb(148, 130, 136), air = rgb(96, 14, 38), decay = rgb(170, 60, 60), haze = 3, density = 0.31, clock = 13.4, brightness = 1.5 },
}
