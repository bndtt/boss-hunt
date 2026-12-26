-- Off the Map: the unfinished edge of an old sea chart, coloured in by hand. The land rises in contour steps, the mountains are
-- little drawings, and the further the road goes the less of it has been drawn. Its five steps: finished coast, engraved sea,
-- unclimbed mountains, surveyors' camp, not drawn yet. At the end stands the largest mountain there is, the left half of it.
local rgb = Color3.fromRGB
return {
	asset = "ChartScenery",
	steps = {
		{ tall = { "treeT", "beaconT", "treeT" }, low = { "bushL", "hillL", "fieldL", "bushL" }, big = { "townB", "hillB" } },
		{ tall = { "mastT", "spoutT", "mastT" }, low = { "waveL", "fishL", "isleL", "waveL" }, big = { "shipB", "waveB" } },
		{ tall = { "peakT", "pineT", "peakT" }, low = { "peakL", "pineL", "rockL", "peakL" }, big = { "rangeB", "volcanoB" } },
		{ tall = { "rodT", "scopeT", "pineT" }, low = { "inkL", "pinL", "rulerL", "compassL" }, big = { "armilB", "tentB" } },
		{ tall = { "wireT", "stakeT", "wireT" }, low = { "lineL", "ghosttreeL", "scrapL", "lineL" }, big = { "houseB", "curlB" } },
	},
	cliffs = { "cliffA", "cliffB" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "farpeak", "farhill", "farpeak", "farwire", "farhill" },
	small = 24,
	flat = {
		"bushL", "hillL", "fieldL", "waveL", "fishL", "isleL", "peakL", "pineL", "rockL", "inkL", "pinL", "rulerL", "compassL", "lineL", "ghosttreeL", "scrapL",
		"farpeak", "farhill", "farwire", "mountain", "cliffA", "cliffB",
	},
	stairs = "stairs",
	behind = { seg = "mountain", back = 208, up = -1, scale = 1.05 },
	gate = { asset = "ChartGate", lit = rgb(255, 204, 96) },
	mood = { sky = "paper", ambient = rgb(168, 152, 132), outdoor = rgb(180, 164, 142), air = rgb(214, 184, 136), decay = rgb(236, 158, 104), haze = 2.3, density = 0.29, clock = 16.8, brightness = 1.35 },
}
