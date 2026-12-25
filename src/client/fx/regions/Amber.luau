-- The Amber Age: a jungle under a golden sky, long before anybody had thought of people. Its five steps: fern meadow, hot springs,
-- resin lake, nesting ground, and a dig whose diggers left in a hurry. At the end the tree that wept all the amber.
local rgb = Color3.fromRGB
return {
	asset = "AmberScenery",
	steps = {
		{ tall = { "treefernT", "treefernT", "horsetailT" }, low = { "fernL", "fernL", "fiddleL", "stoneL" }, big = { "logA", "footB" } },
		{ tall = { "geyserT", "stackT", "treefernT" }, low = { "mudL", "steamL", "mineralL", "fernL" }, big = { "terraceB", "hornskullB" } },
		{ tall = { "weepT", "weepT", "spireT" }, low = { "blobL", "beetleL", "padL", "blobL" }, big = { "trappedB", "raftB" } },
		{ tall = { "snagT", "ribT", "treefernT" }, low = { "eggL", "hatchL", "boneL", "twigL" }, big = { "nestB", "momB" } },
		{ tall = { "scaffoldT", "signpostT", "ribT" }, low = { "toolL", "crateL", "lampoilL", "boneL" }, big = { "tentB", "digB", "wagonB" } },
	},
	cliffs = { "cliffA1", "cliffA2" },
	ledge = "ledgeA",
	lamp = "lampA",
	far = { "farneck", "fartree", "farmesa", "fartree" },
	small = 24,
	flat = {
		"fernL", "fiddleL", "stoneL", "mudL", "steamL", "mineralL", "blobL", "beetleL", "padL", "eggL", "hatchL", "boneL", "twigL", "toolL", "crateL",
		"lampoilL", "farneck", "fartree", "farmesa", "mothertree", "cliffA1", "cliffA2",
	},
	stairs = "stairs",
	behind = { seg = "mothertree", back = 210, up = -1, scale = 1.15 },
	gate = { asset = "AmberGate", lit = rgb(255, 176, 60) },
	mood = { sky = "paper", ambient = rgb(136, 116, 94), outdoor = rgb(152, 128, 102), air = rgb(240, 168, 90), decay = rgb(220, 138, 72), haze = 2.5, density = 0.31, clock = 16.6, brightness = 2 },
}
