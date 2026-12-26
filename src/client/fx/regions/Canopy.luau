-- Drizzletop: high up in the rainforest at a wet green noon. It has stopped raining up here, but the leaves have not noticed.
-- Its five steps: fern landing, orchid gallery, rain basin, rope village, nap grove. At the end stands the old kapok, which
-- everybody lives in; the river comes down on both sides of it.
local rgb = Color3.fromRGB
return {
	asset = "CanopyScenery",
	steps = {
		{ tall = { "fernT", "monsT", "bananaT", "fernT" }, low = { "fernL", "fernL", "cala1L", "mossL", "bromL" }, big = { "logB", "nestB" } },
		{ tall = { "orchidT", "orchuT", "heliT" }, low = { "orchidL", "orchidL", "bromL", "broaL", "cala1L" }, big = { "fluteB", "archB" } },
		{ tall = { "spillT", "pitchT", "monsT" }, low = { "lilyL", "lilyL", "dripL", "dripL", "reedL" }, big = { "lilyB", "fallB" } },
		{ tall = { "hutT", "flagT", "bananaT" }, low = { "basketL", "stoolL", "coilL", "fernL", "broaL" }, big = { "bridgeB", "hammB" } },
		{ tall = { "podT", "hollowT", "podT", "fernT" }, low = { "pillowL", "cocoL", "petalL", "petalL", "mossL" }, big = { "mugB", "bedB" } },
	},
	cliffs = { "cliffC1", "cliffC2" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "fartreeA", "farrock", "fartreeB", "fartreeA" },
	small = 24,
	flat = {
		"fernL", "cala1L", "mossL", "bromL", "orchidL", "broaL", "lilyL", "dripL", "reedL", "basketL", "stoolL", "coilL", "pillowL", "cocoL", "petalL",
		"fartreeA", "fartreeB", "farrock", "kapok", "cliffC1", "cliffC2",
	},
	stairs = "stairs",
	behind = { seg = "kapok", back = 206, up = -1, scale = 1.05 },
	gate = { asset = "CanopyGate", lit = rgb(255, 196, 70) },
	mood = { sky = "paper", ambient = rgb(114, 132, 106), outdoor = rgb(132, 146, 114), air = rgb(150, 188, 132), decay = rgb(100, 164, 120), haze = 2.4, density = 0.28, clock = 12.4, brightness = 1.4 },
}
