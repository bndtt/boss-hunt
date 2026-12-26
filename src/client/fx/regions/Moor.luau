-- Thistledown Moor: hills under one tartan blanket, thistles as tall as trees, standing stones in jumpers, an early silver light. Its
-- five steps: thistle brae, shearing, piping stones, loch shore, eagle top. At the end stands a castle that has been on the needles
-- for four hundred years, because nobody dares to cast off.
local rgb = Color3.fromRGB
return {
	asset = "MoorScenery",
	steps = {
		{ tall = { "thistleT", "stoneT", "thistleU" }, low = { "heathL", "thistleL", "cairnL", "heathL", "fernL", "heathL" }, big = { "stoneB", "ballB" } },
		{ tall = { "skeinT", "crookT", "skeinT" }, low = { "woolL", "bobL", "heathL", "shearL", "buttonL", "heathL" }, big = { "sackB", "ballB" } },
		{ tall = { "droneT", "stoneT", "droneT" }, low = { "drumL", "fernL", "peatL", "heathL", "cairnL", "fernL" }, big = { "bothyB", "stoneB" } },
		{ tall = { "reedT", "crookT", "reedT" }, low = { "waveL", "duckL", "lilyL", "waveL", "heathL" }, big = { "boatB", "boatB" } },
		{ tall = { "needleT", "thistleT", "needleT" }, low = { "featherL", "bobbinL", "heathL", "buttonL", "heathL" }, big = { "nestB", "stoneB" } },
	},
	cliffs = { "cliffM", "cliffN" },
	ledge = "ledgeM",
	lamp = "lampM",
	far = { "farthistle", "farpine", "farben", "farpine", "farthistle" },
	small = 26,
	flat = {
		"heathL", "thistleL", "cairnL", "fernL", "woolL", "bobL", "shearL", "buttonL", "drumL", "peatL", "waveL", "duckL", "lilyL", "featherL", "bobbinL",
		"farpine", "farben", "farthistle", "castle", "cliffM", "cliffN",
	},
	stairs = "stairs",
	behind = { seg = "castle", back = 208, up = -1, scale = 1.1 },
	gate = { asset = "MoorGate", lit = rgb(255, 206, 110) },
	mood = { sky = "paper", ambient = rgb(166, 154, 150), outdoor = rgb(178, 166, 158), air = rgb(172, 186, 180), decay = rgb(255, 210, 144), haze = 2.3, density = 0.29, clock = 7, brightness = 1.35 },
}
