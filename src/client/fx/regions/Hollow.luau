-- Pumpkin Hollow: a village at the last orange minute of the day, where it is always the thirty-first. Its five steps: pumpkin
-- patch, crooked lane, witch's bog, graveyard, midnight fair. At the end the castle of a thousand candles.
local rgb = Color3.fromRGB
return {
	asset = "HollowScenery",
	steps = {
		{ tall = { "cornT", "vineT", "vineT" }, low = { "pumpL", "pumpL", "jackL", "leafL", "hayL" }, big = { "giantB", "cartB" } },
		{ tall = { "gaslampT", "gaslampT", "chimneyT" }, low = { "broomL", "bottleL", "catL", "jackL", "leafL" }, big = { "shopB", "doorB" } },
		{ tall = { "deadT", "mushT", "mushT" }, low = { "bubbleL", "potionL", "eyesL", "reedL", "reedL" }, big = { "cauldronB", "hatB" } },
		{ tall = { "tombT", "gateT", "deadT" }, low = { "graveL", "graveM", "handL", "candleL", "leafL" }, big = { "cryptB", "coffinB" } },
		{ tall = { "candelT", "maskT", "gaslampT" }, low = { "sweetL", "gobletL", "candleL", "jackL" }, big = { "carouselB", "stallB" } },
	},
	cliffs = { "cliffH1", "cliffH2" },
	ledge = "ledgeH",
	lamp = "lampH",
	far = { "fartower", "fartree", "farmill", "fartree" },
	small = 24,
	flat = {
		"pumpL", "jackL", "leafL", "hayL", "broomL", "bottleL", "catL", "bubbleL", "potionL", "eyesL", "reedL", "graveL", "graveM", "handL", "candleL",
		"sweetL", "gobletL", "fartower", "fartree", "farmill", "castle", "cliffH1", "cliffH2",
	},
	stairs = "stairs",
	behind = { seg = "castle", back = 214, up = -1, scale = 1.15 },
	gate = { asset = "HollowGate", lit = rgb(255, 170, 60) },
	mood = { sky = "paper", ambient = rgb(112, 92, 128), outdoor = rgb(124, 100, 138), air = rgb(222, 104, 56), decay = rgb(150, 70, 110), haze = 2.6, density = 0.32, clock = 17.4, brightness = 1.3 },
}
