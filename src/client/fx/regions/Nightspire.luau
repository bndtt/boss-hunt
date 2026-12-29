-- Nightspire: one single castle, built upwards for a thousand years because its king wanted to touch the night. Silver mist, bats like
-- smoke, iron roses on every wall. To both sides runs the king's gallery with its pointed windows, as long as the road; behind the arena
-- stands the great tower with the rose window. Its five steps: the frozen moat of black glass, the garden of forged roses, the hall of
-- candles, the court of the guard, the ballroom.
local rgb = Color3.fromRGB
return {
	asset = "NightspireScenery",
	steps = {
		{ tall = { "gargT", "lampT", "spireT" }, low = { "shardL", "fenceL", "waveL", "snagL", "shardL" }, big = { "bargeB", "archB" } },
		{ tall = { "roseT", "bowerT", "roseT" }, low = { "rosesL", "thornL", "urnL", "rosesL", "benchL" }, big = { "fountB", "gloryB" } },
		{ tall = { "candT", "pipesT", "candT" }, low = { "candleL", "standL", "stoolL", "musicL", "candleL" }, big = { "organB", "chandB" } },
		{ tall = { "guardT", "bannT", "guardT" }, low = { "shieldL", "helmL", "lancesL", "portL", "fenceL" }, big = { "wallB", "ironB" } },
		{ tall = { "curtT", "mirrT", "curtT" }, low = { "maskL", "petalL", "tableL", "mask2L", "fanL" }, big = { "stairB", "windowB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farspire", "farbridge", "farspire", "farkeep" },
	small = 20,
	flat = {
		"shardL", "fenceL", "waveL", "snagL", "rosesL", "thornL", "urnL", "benchL", "candleL", "standL", "stoolL", "musicL", "shieldL", "helmL", "lancesL", "portL",
		"maskL", "mask2L", "petalL", "tableL", "fanL", "farspire", "farbridge", "farkeep", "castle", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "castle", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "NightspireGate", lit = rgb(255, 176, 80) },
	mood = { sky = "paper", ambient = rgb(146, 152, 176), outdoor = rgb(138, 146, 172), air = rgb(26, 38, 84), decay = rgb(130, 156, 210), haze = 2.9, density = 0.3, clock = 13.4, brightness = 1.4 },
}
