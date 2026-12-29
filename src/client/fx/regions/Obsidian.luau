-- The Obsidian Temple: a city of black glass and gold that the jungle has kept for itself, on a warm green night. Along both sides stone
-- beasts carry a channel of jade water as long as the road; it ends at the great pyramid beside the arena. Its five steps: the drowned
-- garden with orchids that glow, the grove where the kings' masks lie, the garden of blades, the baths, the square of the feathers.
local rgb = Color3.fromRGB
return {
	asset = "ObsidianScenery",
	steps = {
		{ tall = { "kapokT", "orchT", "orchT" }, low = { "fernL", "bloomL", "rootL", "padL", "bloomL", "fernL" }, big = { "poolB", "archB" } },
		{ tall = { "kingT", "jagT", "birdT" }, low = { "maskL", "carvL", "jarL", "bowlL", "fernL", "carvL" }, big = { "kingB", "ruinB" } },
		{ tall = { "shardT", "fanT", "shardT" }, low = { "shardL", "flakeL", "axeL", "shardL", "bowlL", "flakeL" }, big = { "bladeB", "forgeB" } },
		{ tall = { "spoutT", "lilyT", "lilyT" }, low = { "basinL", "reedL", "frogL", "padL", "reedL" }, big = { "bathB", "ductB" } },
		{ tall = { "plumeT", "fireT", "steleT" }, low = { "featherL", "shieldL", "drumL", "bowlL", "featherL", "jarL" }, big = { "ringB", "courtB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farpyr", "fartree", "fartree", "fartower" },
	small = 22,
	flat = {
		"fernL", "bloomL", "rootL", "padL", "maskL", "carvL", "jarL", "bowlL", "shardL", "flakeL", "axeL", "basinL", "reedL", "frogL", "featherL", "shieldL", "drumL",
		"farpyr", "fartree", "fartower", "citadel", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "citadel", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "ObsidianGate", lit = rgb(255, 160, 60) },
	mood = { sky = "paper", ambient = rgb(158, 154, 136), outdoor = rgb(150, 146, 128), air = rgb(24, 66, 44), decay = rgb(214, 168, 70), haze = 2.9, density = 0.3, clock = 13.4, brightness = 1.45 },
}
