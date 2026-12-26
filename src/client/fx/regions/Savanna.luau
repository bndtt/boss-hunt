-- The Safari Symphony: a savanna at high noon where everything that grows is an instrument. Its five steps: cymbal plain, brass
-- canyon, watering hole, string grove, open-air stage. At the end the Baobab Opera; the tree was there first.
local rgb = Color3.fromRGB
return {
	asset = "SavannaScenery",
	steps = {
		{ tall = { "cymbalT", "cymbalT", "drumsT" }, low = { "grassL", "grassL", "noteL", "triangleL", "shakerL" }, big = { "drumB", "marimbaB" } },
		{ tall = { "trumpetT", "trumpetT", "saxT" }, low = { "bugleL", "valveL", "rockL", "grassL" }, big = { "tubaB", "hornB" } },
		{ tall = { "fluteT", "panT", "fluteT" }, low = { "padL", "frogL", "duckL", "grassL" }, big = { "hippoB", "glassB" } },
		{ tall = { "harpT", "banjoT", "cymbalT" }, low = { "pickL", "cricketL", "acornL", "grassL" }, big = { "guitarB", "webB" } },
		{ tall = { "standT", "metroT", "standT" }, low = { "scoreL", "stoolL", "roseL", "noteL" }, big = { "pianoB", "gramB" } },
	},
	cliffs = { "cliffS1", "cliffS2" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "faracacia", "farmesa", "farhorn", "faracacia" },
	small = 24,
	flat = {
		"grassL", "noteL", "triangleL", "shakerL", "bugleL", "valveL", "rockL", "padL", "frogL", "duckL", "pickL", "cricketL", "acornL", "scoreL",
		"stoolL", "roseL", "farmesa", "farhorn", "faracacia", "opera", "cliffS1", "cliffS2",
	},
	stairs = "stairs",
	behind = { seg = "opera", back = 206, up = -1, scale = 1.1 },
	gate = { asset = "SavannaGate", lit = rgb(255, 206, 90) },
	mood = { ambient = rgb(128, 118, 108), outdoor = rgb(146, 136, 122), air = rgb(255, 230, 190), decay = rgb(240, 180, 110), haze = 1.3, density = 0.22, clock = 13.2, brightness = 2.3 },
}
