-- Eavesdrop: a city made of nothing but roofs, because nobody has ever seen the streets below. The best quarter of an hour of
-- the day: violet and rose sky, the first windows lit, swallows, smoke going straight up. Its five steps: chimney row (slate),
-- washing day (clay tiles), the roof gardens, the skylights (zinc and glass), green copper. To both sides roofs as far as the
-- road goes; at the end the longest roof of all, and on top of it the weathercock that decides where the wind blows.
local rgb = Color3.fromRGB
return {
	asset = "EavesScenery",
	steps = {
		{ tall = { "stackT", "hatT", "stackT" }, low = { "potsL", "dormL", "sweepL", "cowlL", "potsL" }, big = { "atticB", "stacksB" } },
		{ tall = { "poleT", "aeriT", "poleT" }, low = { "geraL", "tubL", "baskL", "teaL", "geraL" }, big = { "lineB", "clayB" } },
		{ tall = { "treeT", "loftT", "treeT" }, low = { "bedL", "hiveL", "canL", "tomaL", "bedL" }, big = { "glasB", "thatB" } },
		{ tall = { "tankT", "lantT", "tankT" }, low = { "skyL", "ventL", "teleL", "paintL", "hatcL" }, big = { "sawB", "bridB" } },
		{ tall = { "onioT", "vaneT", "onioT" }, low = { "finiL", "domeL", "bellL", "spouL", "sunL" }, big = { "belfB", "domeB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeE",
	lamp = "lampE",
	far = { "farspir", "farheap", "faronio", "farstak", "farheap", "farspir" },
	small = 22,
	flat = {
		"potsL", "dormL", "sweepL", "cowlL", "geraL", "tubL", "baskL", "teaL", "bedL", "hiveL", "canL", "tomaL", "skyL", "ventL", "teleL", "paintL", "hatcL", "finiL",
		"domeL", "bellL", "spouL", "sunL", "farspir", "farheap", "faronio", "farstak", "greatroof", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "greatroof", back = 214, up = -1, scale = 1.3 },
	gate = { asset = "EavesGate", lit = rgb(255, 196, 110) },
	mood = { sky = "paper", ambient = rgb(174, 158, 172), outdoor = rgb(170, 154, 170), air = rgb(138, 92, 160), decay = rgb(255, 155, 115), haze = 2.25, density = 0.285, clock = 17.57, brightness = 1.65 },
}
