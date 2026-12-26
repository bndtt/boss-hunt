-- Kintsugi Valley: a world of blue-and-white china that fell once, long ago, and was mended with gold. Its five steps: teacup
-- meadow, kiln yard, willow pond, field of shards, the long table. At the end the cabinet with everything that was never broken.
local rgb = Color3.fromRGB
return {
	asset = "PorcelainScenery",
	steps = {
		{ tall = { "vaseT", "bambooT", "bambooT" }, low = { "cupL", "shardL", "spoonL", "grassL", "grassL" }, big = { "bigcupB", "bridgeB" } },
		{ tall = { "kilnT", "shelfT", "vaseT" }, low = { "wheelL", "brickL", "potL", "brushL" }, big = { "kilnB", "strawB" } },
		{ tall = { "willowT", "willowT", "lotusT" }, low = { "lilyL", "koiL", "boatL", "grassL" }, big = { "pavB", "swallowB" } },
		{ tall = { "shardT", "stackT", "shardT" }, low = { "shardL", "shardL", "goldL", "handleL", "grassL" }, big = { "mendB", "archB" } },
		{ tall = { "towerT", "lantT", "lantT" }, low = { "chopL", "baoL", "mooncakeL", "cupL" }, big = { "steamerB", "partyB" } },
	},
	cliffs = { "cliffK1", "cliffK2" },
	ledge = "ledgeK",
	lamp = "lampK",
	far = { "farkarst", "farpagoda", "farvase", "farkarst" },
	small = 24,
	flat = {
		"cupL", "shardL", "spoonL", "grassL", "wheelL", "brickL", "potL", "brushL", "lilyL", "koiL", "boatL", "goldL", "handleL", "chopL", "baoL", "mooncakeL",
		"farvase", "farpagoda", "farkarst", "cabinet", "cliffK1", "cliffK2",
	},
	stairs = "stairs",
	behind = { seg = "cabinet", back = 210, up = -1, scale = 1.05 },
	gate = { asset = "PorcelainGate", lit = rgb(255, 206, 90) },
	mood = { sky = "paper", ambient = rgb(112, 116, 126), outdoor = rgb(126, 132, 142), air = rgb(134, 204, 188), decay = rgb(190, 226, 220), haze = 2.4, density = 0.29, clock = 10.2, brightness = 1.2 },
}
