-- Labyrinth: a maze as large as a country, built to lock up the monsters of the old stories. Its walls run along both sides of the road,
-- with a golden thread from door to door that somebody has laid for whoever comes next. Its five steps: the watchman's court, the garden of
-- those who looked, the burnt quarter, the place where the gates used to be, the court of the king.
local rgb = Color3.fromRGB
return {
	asset = "LabyrinthScenery",
	steps = {
		{ tall = { "colT", "eyeT", "colT" }, low = { "drumL", "capL", "featL", "drumL", "featL" }, big = { "stairB", "colonB" } },
		{ tall = { "hopT", "cypT", "fleeT" }, low = { "handL", "headL", "bustL", "ferL", "ferL" }, big = { "poolB", "oliveB" } },
		{ tall = { "brazT", "archT", "brazT" }, low = { "shardL", "emberL", "clawL", "shardL" }, big = { "vaseB", "ruinB" } },
		{ tall = { "doorT", "chainT", "doorT" }, low = { "linkL", "printL", "hingeL", "linkL" }, big = { "gateB", "pileB" } },
		{ tall = { "axeT", "hornT", "hornT" }, low = { "shieldL", "spearL", "crownL", "spearL" }, big = { "throneB", "mazeB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "fartower", "farstair", "fartower", "farhead" },
	small = 20,
	flat = {
		"drumL", "capL", "featL", "handL", "headL", "bustL", "ferL", "shardL", "emberL", "clawL", "linkL", "printL", "hingeL", "shieldL", "spearL", "crownL",
		"fartower", "farstair", "farhead", "prison", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "prison", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "LabyrinthGate", lit = rgb(255, 196, 80) },
	mood = { sky = "paper", ambient = rgb(168, 154, 160), outdoor = rgb(160, 146, 156), air = rgb(64, 40, 128), decay = rgb(255, 196, 110), haze = 2.6, density = 0.29, clock = 16.9, brightness = 1.6 },
}
