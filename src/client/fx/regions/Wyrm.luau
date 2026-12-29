-- Wyrmspine: a mountain range above a sea of clouds, and it is the backbone of the first dragon. The road runs along it between bones as
-- large as cathedrals, ribs stand over it, gold runs in the cracks, and at the end the skull looks back along the way. Its five steps:
-- the riders' road, the rose valley, the terraces of the wind, the aeries, the hoard.
local rgb = Color3.fromRGB
return {
	asset = "WyrmScenery",
	steps = {
		{ tall = { "towerT", "pennT", "pennT" }, low = { "blockL", "grassL", "dragonL", "grassL", "ribL" }, big = { "fortB", "statueB" } },
		{ tall = { "thornT", "scaleT", "thornT" }, low = { "roseL", "vineL", "clodL", "budL", "roseL" }, big = { "roseB", "skullB" } },
		{ tall = { "bellT", "veilT", "veilT" }, low = { "bowlL", "bellL", "slabL", "tuftL", "tuftL" }, big = { "moonB", "harpB" } },
		{ tall = { "aerieT", "perchT", "aerieT" }, low = { "nestL", "featherL", "boneL", "hatchL" }, big = { "nestB", "wingB" } },
		{ tall = { "lanceT", "hoardT", "lanceT" }, low = { "coinL", "helmL", "shieldL", "emberL", "coinL" }, big = { "armorB", "hoardB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farridge", "farrib", "farridge", "fartower" },
	small = 20,
	flat = {
		"blockL", "grassL", "dragonL", "ribL", "roseL", "vineL", "clodL", "budL", "bowlL", "bellL", "slabL", "tuftL", "nestL", "featherL", "boneL", "hatchL",
		"coinL", "helmL", "shieldL", "emberL", "farridge", "farrib", "fartower", "firstskull", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "firstskull", back = 270, up = -1, scale = 1.6 },
	gate = { asset = "WyrmGate", lit = rgb(255, 190, 90) },
	mood = { sky = "day", ambient = rgb(168, 154, 140), outdoor = rgb(156, 146, 138), air = rgb(255, 200, 142), decay = rgb(255, 172, 92), haze = 2.08, density = 0.24, clock = 15.6, brightness = 1.7 },
}
