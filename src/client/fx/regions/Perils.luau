-- The Four Perils: a palace of bronze at the edge of the world, built to lock something in, under the first snow of the year. The wall along
-- the whole road is cast from one piece, with spirals as high as a man, and in front of it hang bells, so that nobody leaves unheard.
-- Its five steps: the frozen moat, the court of the vessels, the prison, the court of the bells, the garden of bronze trees.
local rgb = Color3.fromRGB
return {
	asset = "PerilsScenery",
	steps = {
		{ tall = { "pineT", "steleT", "pineT" }, low = { "iceL", "lotusL", "driftL", "lotusL", "iceL" }, big = { "bridgeB", "spoutB" } },
		{ tall = { "dingT", "guT" }, low = { "jueL", "flaskL", "mirrorL", "dingL", "driftL" }, big = { "cauldronB", "vesselB" } },
		{ tall = { "pillarT", "stumpT", "pillarT" }, low = { "chainL", "tileL", "snareL", "driftL", "tileL" }, big = { "hallB", "cageB" } },
		{ tall = { "bellT", "chimeT", "bellT" }, low = { "bellL", "hangL", "malletL", "driftL" }, big = { "rackB", "greatbellB" } },
		{ tall = { "treeT", "birdT" }, low = { "birdL", "fruitL", "leafL", "fruitL" }, big = { "groveB", "screenB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farpeak", "farcrag", "farpeak", "fartower" },
	small = 22,
	flat = {
		"iceL", "lotusL", "driftL", "jueL", "flaskL", "mirrorL", "dingL", "chainL", "tileL", "snareL", "bellL", "hangL", "malletL", "birdL", "fruitL", "leafL",
		"farpeak", "farcrag", "fartower", "palace", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "palace", back = 270, up = -1, scale = 1.85 },
	gate = { asset = "PerilsGate", lit = rgb(255, 170, 70) },
	mood = { sky = "paper", ambient = rgb(150, 154, 166), outdoor = rgb(142, 148, 162), air = rgb(150, 166, 190), decay = rgb(214, 222, 232), haze = 2.6, density = 0.27, clock = 9.4, brightness = 1.15 },
}
