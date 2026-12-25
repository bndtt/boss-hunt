-- The Ink Scroll, a world painted in black ink on paper, with one red. Its five steps: bamboo margin, plum garden, empty
-- lake, library, the unfinished page. The sky is paper too, and what is far fades into it as it does in the paintings.
local rgb = Color3.fromRGB
return {
	asset = "InkScenery",
	steps = {
		{ tall = { "bambooI1", "bambooI1", "bambooI2" }, low = { "grassI", "grassI", "blotI", "pebbleI" }, big = { "rockI", "moongateI" } },
		{ tall = { "plum1", "plum1", "plum2" }, low = { "petalI", "petalI", "inkpot", "orchidI" }, big = { "inkstone", "brushrack" } },
		{ tall = { "willowI", "willowI", "bambooI2" }, low = { "lotusI", "lotusI", "reedI", "koiI" }, big = { "boatI", "pavilionI" } },
		{ tall = { "scrollhang", "bookstack", "plum2" }, low = { "craneP", "craneP", "scrollpile", "inkpot" }, big = { "openbook", "shelfI" } },
		{ tall = { "sketchtree", "sketchtree", "brushpillar" }, low = { "crumple", "strokes", "blotI", "strokes" }, big = { "stampstone", "sketchhouse" } },
	},
	cliffs = { "cliffI1", "cliffI2" },
	ledge = "ledgeI",
	lamp = "lampI",
	far = { "farrange", "farspire", "farrange" },
	small = 24,
	flat = {
		"grassI", "blotI", "pebbleI", "petalI", "inkpot", "orchidI", "lotusI", "reedI", "koiI", "craneP", "scrollpile", "crumple", "strokes",
		"farrange", "farspire", "screen", "cliffI1", "cliffI2",
	},
	stairs = "stairs",
	behind = { seg = "screen", back = 200, up = -1, scale = 1.25 },
	gate = { asset = "InkGate", lit = rgb(236, 52, 32) },
	mood = { sky = "paper", ambient = rgb(138, 134, 130), outdoor = rgb(152, 147, 140), air = rgb(250, 238, 216), decay = rgb(250, 238, 216), haze = 2.2, density = 0.28, clock = 10.5, brightness = 1.5 },
}
