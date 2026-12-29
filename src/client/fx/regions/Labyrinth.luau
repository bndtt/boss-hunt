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
	far = { "fartower", "farstair", "fartower", "farcol" },
	small = 20,
	flat = {
		"drumL", "capL", "featL", "handL", "headL", "bustL", "ferL", "shardL", "emberL", "clawL", "linkL", "printL", "hingeL", "shieldL", "spearL", "crownL",
		"fartower", "farstair", "farcol", "prison", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "prison", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "LabyrinthGate", lit = rgb(255, 196, 80) },
	mood = { sky = "paper", ambient = rgb(168, 144, 132), outdoor = rgb(154, 132, 126), air = rgb(84, 58, 164), decay = rgb(162, 142, 192), haze = 2.4, density = 0.3, clock = 17, brightness = 3 },
}
