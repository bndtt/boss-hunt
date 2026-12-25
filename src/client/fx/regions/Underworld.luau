-- The Underworld, the only region at night. Its five steps: lily shore, river of souls, field of giants, street of
-- lanterns, court of judgement.
local rgb = Color3.fromRGB
return {
	asset = "UnderworldScenery",
	steps = {
		{ tall = { "willow", "willow", "deadtree" }, low = { "lilies", "lilies", "lily1", "ghostgrass" }, big = { "jizo", "jizo", "tombs" } },
		{ tall = { "bonepost", "deadtree", "willow" }, low = { "soullotus", "soullotus", "ghostgrass" }, big = { "wreck", "cairn" } },
		{ tall = { "ribs", "hornspire", "gianthand" }, low = { "smallskull", "bonebits", "bonebits", "lily1" }, big = { "giantskull" } },
		{ tall = { "lanternpole", "lanternpole", "redgate" }, low = { "candles", "candles", "lily1" }, big = { "stall", "tombs" } },
		{ tall = { "pillarU", "pillarU", "bannerU" }, low = { "candles", "lilies" }, big = { "scales", "mirror" } },
	},
	cliffs = { "cliffU1", "cliffU2" },
	ledge = "ledgeU",
	lamp = "lampU",
	far = { "farspire", "hornspire", "farspire", "gianthand" },
	small = 24,
	flat = { "ghostgrass", "lilies", "lily1", "soullotus", "bonebits", "smallskull", "candles", "farspire", "hall", "cliffU1", "cliffU2" },
	stairs = "stairs",
	behind = { seg = "hall", back = 190, up = -1, scale = 1.4 },
	gate = { asset = "UnderworldGate", lit = rgb(70, 240, 224) },
	mood = { ambient = rgb(120, 104, 168), outdoor = rgb(132, 118, 186), air = rgb(92, 76, 160), decay = rgb(48, 120, 140), haze = 1.6, density = 0.28, clock = 19.6, brightness = 2.4 },
}
