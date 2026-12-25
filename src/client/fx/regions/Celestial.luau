-- The Celestial region, out among the planets. Its five steps: moon meadow, meteor field, crystal nebula, observatory,
-- eclipse court. The road ends at a black hole.
local rgb = Color3.fromRGB
return {
	asset = "CelestialScenery",
	steps = {
		{ tall = { "moontree", "moontree", "moonarch" }, low = { "moonflower", "moonflower", "stargrass", "craterlet" }, big = { "fallenmoon", "moontree" } },
		{ tall = { "burntspire", "burntspire", "meteor" }, low = { "cinder", "cinder", "ashgrassC", "craterlet" }, big = { "hotcrater", "meteor" } },
		{ tall = { "nebulatree", "crystalbig" }, low = { "crystalbit", "crystalbit2", "nebulapuff" }, big = { "geode", "crystalmid" } },
		{ tall = { "zodiac", "zodiac", "telescope" }, low = { "starlamp", "chartstone", "stargrass" }, big = { "orrery", "armillary" } },
		{ tall = { "sunpillar", "bannerC", "bannerC" }, low = { "sunbloom", "starlamp", "sunbloom" }, big = { "sundial", "starwell" } },
	},
	cliffs = { "cliffC1", "cliffC2" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "planetA", "skyisle", "skyisle", "planetB", "skyisle" },
	small = 26,
	flat = {
		"moonflower", "stargrass", "craterlet", "ashgrassC", "crystalbit", "crystalbit2", "nebulapuff", "starlamp", "sunbloom", "cinder",
		"planetA", "planetB", "skyisle", "blackhole", "cliffC1", "cliffC2",
	},
	stairs = "stairs",
	behind = { seg = "blackhole", back = 200, up = -1, scale = 1.35 },
	gate = { asset = "CelestialGate", lit = rgb(255, 176, 84) },
	mood = { ambient = rgb(136, 118, 168), outdoor = rgb(150, 128, 184), air = rgb(104, 62, 136), decay = rgb(196, 92, 120), haze = 1.1, density = 0.2, clock = 21, brightness = 2.6 },
}
