-- Sudsea: a bathroom as large as an ocean. Mint and turquoise tiles, foam mountains, bubbles as large as houses, and along the
-- edge of the bath a procession of rubber ducks as long as the road, on its way to the Duchess. Its five steps: duck harbour,
-- washstand, comb reef, towel cove, foam mountains. At the end stands her own bath, with a curtain, because nobody may see that
-- she never gets in.
local rgb = Color3.fromRGB
return {
	asset = "SudsScenery",
	steps = {
		{ tall = { "tapT", "sailT", "tapT" }, low = { "duckL", "foamL", "ringL", "dripL", "duckL" }, big = { "tubB", "duckB" } },
		{ tall = { "cupT", "mirrorT", "cupT" }, low = { "soapL", "pasteL", "capL", "foamL", "soapL" }, big = { "basinB", "shelfB" } },
		{ tall = { "combT", "spongeT", "combT" }, low = { "rollerL", "combL", "clipL", "bubL", "rollerL" }, big = { "shellB", "spongeB" } },
		{ tall = { "railT", "flagT", "railT" }, low = { "rollL", "slipL", "pegL", "foamL", "rollL" }, big = { "stackB", "hamperB" } },
		{ tall = { "foamT", "bottleT", "foamT" }, low = { "peakL", "bombL", "squigL", "bubL", "peakL" }, big = { "bombB", "bubB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farfoam", "farbubble", "farbottle", "farfoam", "fartap" },
	small = 22,
	flat = {
		"duckL", "foamL", "ringL", "dripL", "soapL", "pasteL", "capL", "rollerL", "combL", "clipL", "bubL", "rollL", "slipL", "pegL", "peakL", "bombL", "squigL",
		"farfoam", "farbubble", "farbottle", "fartap", "bath", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "bath", back = 208, up = -1, scale = 1.25 },
	gate = { asset = "SudsGate", lit = rgb(180, 255, 236) },
	mood = { sky = "paper", ambient = rgb(158, 164, 160), outdoor = rgb(166, 176, 172), air = rgb(96, 196, 196), decay = rgb(255, 214, 196), haze = 2.6, density = 0.27, clock = 10.8, brightness = 1.25 },
}
