-- The Marble Run: a wooden marble track as large as a mountain range, in a playroom that has lost its walls. Everything rolls downhill.
-- Along the road one red track without an end, through a wooden rainbow, once round a loop, through the next rainbow; the sky is full
-- of spirals, slides and funnels. Its five steps: see-saws, bells and pendulums, bird boxes, skittles, spirals.
local rgb = Color3.fromRGB
return {
	asset = "MarbleScenery",
	steps = {
		{ tall = { "sawT", "topT", "sawT" }, low = { "marbL", "ringL", "blockL", "topL", "marbL" }, big = { "sawB", "stackB" } },
		{ tall = { "bellT", "metroT", "bellT" }, low = { "xyloL", "bellL", "forkL", "drumL", "marbL" }, big = { "cradB", "chimeB" } },
		{ tall = { "houseT", "millT", "houseT" }, low = { "nestL", "cloudL", "laceL", "kiteL", "nestL" }, big = { "treeB", "slopeB" } },
		{ tall = { "skitT", "aimT", "skitT" }, low = { "skitL", "spoonL", "mouseL", "cupL", "skitL" }, big = { "ninB", "castB" } },
		{ tall = { "spirT", "shavT", "spirT" }, low = { "shellL", "bowlL", "funL", "shavL", "marbL" }, big = { "bowlB", "wheelB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farzig", "fartower", "farglobe", "farzig", "fartower" },
	small = 20,
	flat = {
		"marbL", "ringL", "blockL", "topL", "xyloL", "bellL", "forkL", "drumL", "nestL", "cloudL", "laceL", "kiteL", "skitL", "spoonL", "mouseL", "cupL", "shellL", "bowlL",
		"funL", "shavL", "farzig", "fartower", "farglobe", "toptower", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "toptower", back = 210, up = -1, scale = 1.45 },
	gate = { asset = "MarbleGate", lit = rgb(255, 224, 120) },
	mood = { sky = "paper", ambient = rgb(162, 156, 148), outdoor = rgb(160, 156, 150), air = rgb(150, 194, 224), decay = rgb(255, 224, 176), haze = 2.4, density = 0.26, clock = 10.2, brightness = 1.2 },
}
