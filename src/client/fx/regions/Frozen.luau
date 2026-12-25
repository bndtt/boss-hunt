-- The Frozen Peaks, in the blue hour after sunset. Its five steps: snowy pines, hot springs, frozen lake, ice caves,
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
	mood = { ambient = rgb(112, 124, 168), outdoor = rgb(124, 140, 190), air = rgb(150, 180, 236), decay = rgb(120, 110, 190), haze = 1.5, density = 0.28, clock = 18.5, brightness = 2.2 },
}
