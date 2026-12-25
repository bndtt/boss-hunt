-- The Frozen Peaks, late on a clear winter afternoon. Its five steps: snowy pines, hot springs, frozen lake, ice caves,
-- summit temple. The northern lights stand over the winter palace.
local rgb = Color3.fromRGB
return {
	asset = "FrozenScenery",
	steps = {
		{ tall = { "snowpine1", "snowpine1", "snowpine2" }, low = { "snowtuft", "snowpile", "berrybush" }, big = { "rocksnow", "snowman", "snowlantern" } },
		{ tall = { "lanternpost", "snowpine2", "steamvent" }, low = { "steamrock", "towelbasket", "snowpile", "snowtuft" }, big = { "spring", "bathhouse" } },
		{ tall = { "icespire", "iceberg" }, low = { "iceshard", "iceplate", "iceplate" }, big = { "icefish", "hutice" } },
		{ tall = { "stalagmite", "stalagmite", "icearch" }, low = { "glowshroom", "glowshroom", "iceshard" }, big = { "mammothice", "geodeice" } },
		{ tall = { "snowpost", "snowpost", "bunting" }, low = { "snowpile", "snowtuft", "berrybush" }, big = { "bellshrine", "icestatue", "brazier" } },
	},
	cliffs = { "cliffF1", "cliffF2" },
	ledge = "ledgeF",
	lamp = "lampF",
	far = { "farpeak", "farshrine", "farpeak" },
	small = 24,
	flat = {
		"snowtuft", "snowpile", "berrybush", "steamrock", "towelbasket", "iceshard", "iceplate", "glowshroom", "farpeak", "farshrine",
		"winterpalace", "cliffF1", "cliffF2",
	},
	stairs = "stairs",
	behind = { seg = "winterpalace", back = 200, up = -1, scale = 1.3 },
	gate = { asset = "FrozenGate", lit = rgb(120, 236, 255) },
	mood = { ambient = rgb(110, 120, 160), outdoor = rgb(130, 144, 190), air = rgb(255, 206, 214), decay = rgb(150, 130, 200), haze = 1.6, density = 0.28, clock = 17.3, brightness = 1.8 },
}
