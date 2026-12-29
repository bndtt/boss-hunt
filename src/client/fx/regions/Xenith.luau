-- Xenith: a planet nobody has ever stood on, at the height of its noon. Rock hovers with its roots hanging down, plants of glass open and
-- close, and a river flows through the air along the whole road. Its five steps: the hunting ground, the nursery, the field of rings of a
-- people who are gone, the mirror marsh, the place where the world-ship came down.
local rgb = Color3.fromRGB
return {
	asset = "XenithScenery",
	steps = {
		{ tall = { "floatT", "hornT", "hornT" }, low = { "reedL", "pebbL", "reedL", "shellL" }, big = { "archB", "riseB" } },
		{ tall = { "crookT", "bellT", "crookT" }, low = { "budL", "eggL", "fernL", "budL" }, big = { "groveB", "nestB" } },
		{ tall = { "monoT", "ringT", "monoT" }, low = { "toothL", "ballL", "discL", "toothL" }, big = { "orreryB", "courtB" } },
		{ tall = { "mirrorT", "dropT", "mirrorT" }, low = { "glintL", "dripL", "poolL", "glintL" }, big = { "giantB", "shardB" } },
		{ tall = { "ribT", "finT", "ribT" }, low = { "plateL", "sparL", "cellL", "plateL" }, big = { "hullB", "engineB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farisle", "fararch", "farisle", "farmono" },
	small = 20,
	flat = {
		"reedL", "pebbL", "shellL", "budL", "eggL", "fernL", "toothL", "ballL", "discL", "glintL", "dripL", "poolL", "plateL", "sparL", "cellL",
		"farisle", "fararch", "farmono", "hangmount", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "hangmount", back = 270, up = -1, scale = 1.45 },
	gate = { asset = "XenithGate", lit = rgb(120, 240, 255) },
	mood = { sky = "paper", ambient = rgb(160, 152, 158), outdoor = rgb(146, 140, 150), air = rgb(236, 124, 92), decay = rgb(255, 214, 178), haze = 2.4, density = 0.28, clock = 11, brightness = 1.2 },
}
