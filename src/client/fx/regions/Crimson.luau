-- The Crimson Pass: a mountain pass of red maples where an army fell in one night. A red-gold dusk, leaves falling through the whole sky,
-- swords in the ground like grass. Along both cliffs runs one rope bridge as long as the road; behind the arena stands a mountain that a
-- single stroke cut in two, with the sword still in it. Its five steps: the sword field, the maples, the gorge, the camp, the spirits.
local rgb = Color3.fromRGB
return {
	asset = "CrimsonScenery",
	steps = {
		{ tall = { "bladeT", "odaT", "banT" }, low = { "swordL", "sword2L", "swordL", "helmL", "sword2L", "swordL", "tateL", "arrowL" }, big = { "moundB", "bowB" } },
		{ tall = { "mapleT", "bladeT", "toroT" }, low = { "toroL", "swordL", "leafL", "sword2L", "rockL", "stumpL" }, big = { "oldB", "wallB" } },
		{ tall = { "postT", "bladeT", "arrowT" }, low = { "swordL", "plankL", "bambL", "sword2L", "slateL", "coilL" }, big = { "ropeB", "fallB" } },
		{ tall = { "rackT", "bladeT", "drumT" }, low = { "armorL", "sword2L", "fanL", "swordL", "drumL", "fireL" }, big = { "campB", "cartB" } },
		{ tall = { "webT", "bladeT", "fireT" }, low = { "wispL", "swordL", "ghostL", "sword2L", "cocoL", "boneL" }, big = { "handB", "silkB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farpeak", "farsword", "farpeak", "farban" },
	small = 26,
	flat = {
		"swordL", "sword2L", "helmL", "arrowL", "tateL", "toroL", "leafL", "rockL", "stumpL", "plankL", "coilL", "bambL", "slateL", "fanL", "drumL", "armorL", "fireL",
		"wispL", "ghostL", "cocoL", "boneL", "farpeak", "farsword", "farban", "mountain", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "mountain", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "CrimsonGate", lit = rgb(110, 150, 255) },
	mood = { sky = "paper", ambient = rgb(170, 150, 156), outdoor = rgb(162, 142, 150), air = rgb(138, 55, 92), decay = rgb(255, 202, 62), haze = 2.52, density = 0.295, clock = 17.45, brightness = 1.75 },
}
