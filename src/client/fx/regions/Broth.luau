-- Simmerwater: a floating market at sunrise, on a river that happens to be soup. The sky is apricot below and lilac above.
-- Its five steps: dumpling dock, sushi pier, the broth itself, Steam Street, Grill Row. At the end stands breakfast: a bowl as
-- large as a hill, and what looks like the sun coming up in it is the egg.
local rgb = Color3.fromRGB
return {
	asset = "BrothScenery",
	steps = {
		{ tall = { "stallT", "banT", "stallT" }, low = { "crateL", "crateL", "dumpL", "sackL", "baoL" }, big = { "boatB", "dumpB" } },
		{ tall = { "chopT", "rackT", "banT" }, low = { "makiL", "makiL", "nigiL", "soyL" }, big = { "sushiB", "rollB" } },
		{ tall = { "noodT", "leekT", "leekT" }, low = { "narL", "narL", "oniL", "cornL", "eggL" }, big = { "bowlB", "isleB" } },
		{ tall = { "towerT", "potT", "towerT" }, low = { "baoL", "lidL", "lidL", "cabL", "teaL" }, big = { "bunB", "cartB" } },
		{ tall = { "skewT", "cornT", "chilT" }, low = { "coalL", "coalL", "mushL", "onigL", "limeL" }, big = { "grillB", "wokB" } },
	},
	cliffs = { "cliffM1", "cliffM2" },
	ledge = "ledgeM",
	lamp = "lampM",
	far = { "farpeak", "farpeak2", "fartower", "farpeak", "farnood" },
	small = 24,
	flat = {
		"crateL", "dumpL", "sackL", "makiL", "nigiL", "soyL", "narL", "oniL", "cornL", "eggL", "baoL", "lidL", "cabL", "teaL", "coalL", "mushL", "onigL", "limeL",
		"farpeak", "farpeak2", "fartower", "farnood", "bowl", "cliffM1", "cliffM2",
	},
	stairs = "stairs",
	behind = { seg = "bowl", back = 206, up = -1, scale = 1.05 },
	gate = { asset = "BrothGate", lit = rgb(255, 176, 60) },
	mood = { sky = "paper", ambient = rgb(150, 122, 128), outdoor = rgb(160, 134, 136), air = rgb(255, 190, 158), decay = rgb(184, 150, 206), haze = 2.5, density = 0.29, clock = 7.6, brightness = 1.7 },
}
