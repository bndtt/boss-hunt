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
	mood = { sky = "day", ambient = rgb(184, 152, 122), outdoor = rgb(172, 142, 118), air = rgb(250, 150, 100), decay = rgb(255, 190, 100), haze = 2.32, density = 0.28, clock = 17.3, brightness = 1.9 },
}
