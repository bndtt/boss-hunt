-- Gleamdeep: a mine that dug too far and found something that glittered back. The first region without a sky: a dark violet haze
-- closes over the road. Its five steps: mine mouth, crystal garden, lake of light, bell gallery, treasury. At the end the
-- heart of the mountain; put your ear to the wall and you can hear it.
local rgb = Color3.fromRGB
return {
	asset = "GleamScenery",
	steps = {
		{ tall = { "propT", "propT", "hoistT", "crysaT" }, low = { "railL", "toolL", "oreL", "oreL", "gemL" }, big = { "mcartB", "drillB" } },
		{ tall = { "crysaT", "crysbT", "cryscT" }, low = { "gemL", "gemM", "geodeL", "oreL" }, big = { "geodeB", "archB" } },
		{ tall = { "columnT", "wormT", "wormT" }, low = { "stalL", "padL", "padL", "fishL", "gemM" }, big = { "boatB", "fallB" } },
		{ tall = { "bellT", "bellT", "ammoT" }, low = { "shroomL", "shroomL", "fernL", "shellL" }, big = { "bellsB", "campB" } },
		{ tall = { "coinT", "trophyT", "crysbT" }, low = { "coinL", "chestL", "crownL", "gemL", "coinL" }, big = { "chestB", "scaleB" } },
	},
	cliffs = { "cliffG1", "cliffG2" },
	ledge = "ledgeG",
	lamp = "lampG",
	far = { "farspireA", "farpillar", "farspireB", "farpillar" },
	small = 24,
	flat = {
		"railL", "toolL", "oreL", "gemL", "gemM", "geodeL", "stalL", "padL", "fishL", "shroomL", "fernL", "shellL", "coinL", "chestL", "crownL",
		"farspireA", "farspireB", "farpillar", "heart", "cliffG1", "cliffG2",
	},
	stairs = "stairs",
	behind = { seg = "heart", back = 212, up = -1, scale = 1.1 },
	gate = { asset = "GleamGate", lit = rgb(255, 176, 60) },
	mood = { sky = "paper", ambient = rgb(112, 98, 156), outdoor = rgb(122, 106, 168), air = rgb(44, 26, 84), decay = rgb(90, 40, 120), haze = 3.2, density = 0.33, clock = 13, brightness = 1.2 },
}
