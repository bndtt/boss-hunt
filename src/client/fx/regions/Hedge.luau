-- The Hedge Fund: the garden of a palace that has been empty for a hundred years. White gravel, marble, roses, and the light of a
-- summer evening that does not end; along the road one hedge without a gap, and on top of it the hunt that somebody clipped, in
-- which the fox runs behind the last hound. Its five steps: croquet lawn, rose garden, maze, orangery, marble terrace.
local rgb = Color3.fromRGB
return {
	asset = "HedgeScenery",
	steps = {
		{ tall = { "hoopT", "pegT", "hoopT" }, low = { "ballL", "malletL", "hoopL", "daisyL", "ballL" }, big = { "teaB", "tentB" } },
		{ tall = { "archT", "standT", "standT" }, low = { "bushL", "canL", "shearL", "bathL", "bushL" }, big = { "fountB", "benchB" } },
		{ tall = { "doorT", "signT", "doorT" }, low = { "hatL", "parasolL", "printL", "lanternL", "printL" }, big = { "mazeB", "plinthB" } },
		{ tall = { "orangeT", "bladeT", "orangeT" }, low = { "cutL", "potsL", "dandL", "cloverL", "cutL" }, big = { "glassB", "barrowB" } },
		{ tall = { "urnT", "obelT", "urnT" }, low = { "scrollL", "lilyL", "globeL", "tulipL", "scrollL" }, big = { "poolB", "dialB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farcyp", "farspiral", "farcyp", "farballs", "fartemple", "farcyp" },
	small = 20,
	flat = {
		"ballL", "malletL", "hoopL", "daisyL", "bushL", "canL", "shearL", "bathL", "hatL", "parasolL", "printL", "lanternL", "cutL", "potsL", "dandL", "cloverL", "scrollL",
		"lilyL", "globeL", "tulipL", "farcyp", "farspiral", "farballs", "fartemple", "palace", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "palace", back = 226, up = -1, scale = 1.8 },
	gate = { asset = "HedgeGate", lit = rgb(255, 214, 130) },
	mood = { sky = "paper", ambient = rgb(164, 152, 138), outdoor = rgb(170, 158, 142), air = rgb(222, 196, 140), decay = rgb(255, 206, 130), haze = 1.8, density = 0.27, clock = 16.9, brightness = 1.5 },
}
