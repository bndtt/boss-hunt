-- Iron Eden: a machine as long as the valley lay down here a thousand years ago, and a forest has grown through it. The road runs
-- through its ribs; water falls out of its broken plates. Far off in the mist stand the others, and behind the arena one last hand
-- holds a wood up to the light. Its five steps: the fern meadow, the falls, the blossom grove, the golden wood, the glowing roots.
local rgb = Color3.fromRGB
return {
	asset = "EdenScenery",
	steps = {
		{ tall = { "plateT", "treeT", "treeT" }, low = { "fernL", "daisyL", "plateL", "shootL", "fernL" }, big = { "handB", "kneeB" } },
		{ tall = { "fallT", "irisT", "irisT" }, low = { "poolL", "irisL", "stoneL", "pipeL", "irisL" }, big = { "helmB", "gunB" } },
		{ tall = { "blosT", "ribT", "blosT" }, low = { "petalL", "roseL", "lensL", "sapL", "roseL" }, big = { "ringB", "swordB" } },
		{ tall = { "goldT", "pierT", "goldT" }, low = { "shroomL", "leafL", "clawL", "fern2L", "leafL" }, big = { "hullB", "footB" } },
		{ tall = { "rootT", "spireT", "rootT" }, low = { "bulbL", "rootL", "seedL", "sproutL", "bulbL" }, big = { "nestB", "archB" } },
	},
	cliffs = { "cliffA", "cliffB" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farhill", "farwalk", "farhill", "farkneel" },
	small = 20,
	flat = {
		"fernL", "daisyL", "plateL", "shootL", "poolL", "irisL", "stoneL", "pipeL", "petalL", "roseL", "lensL", "sapL", "shroomL", "leafL", "clawL", "fern2L",
		"bulbL", "rootL", "seedL", "sproutL", "farhill", "farwalk", "farkneel", "openhand", "cliffA", "cliffB",
	},
	stairs = "stairs",
	behind = { seg = "openhand", back = 250, up = -1, scale = 1.25 },
	gate = { asset = "EdenGate", lit = rgb(120, 255, 225) },
	mood = { sky = "paper", ambient = rgb(162, 156, 148), outdoor = rgb(158, 154, 148), air = rgb(134, 188, 208), decay = rgb(255, 206, 136), haze = 2.25, density = 0.26, clock = 7.8, brightness = 1.35 },
}
