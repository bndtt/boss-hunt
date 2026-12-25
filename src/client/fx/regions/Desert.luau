local rgb = Color3.fromRGB
return {
	asset = "DesertScenery",
	steps = {
		{ tall = { "palm1", "palm2", "rockD2" }, low = { "drygrass", "drygrass", "drygrass", "bloom" }, big = { "rockD1", "cactus" } },
		{ tall = { "cactus", "rockD2", "rockD2" }, low = { "drygrass" }, big = { "rockD1", "bones", "cactus" } },
		{ tall = { "palm1", "palm1", "palm2" }, low = { "bloom", "bloom", "drygrass" }, big = { "palm2", "pot" } },
		{ tall = { "obelisk", "column", "broken" }, low = { "drygrass", "pot", "drygrass" }, big = { "ruin", "broken" } },
		{ tall = { "column", "obelisk", "column" }, low = { "pot", "drygrass", "drygrass" }, big = { "ruin", "bones" } },
	},
	cliffs = { "cliffD1", "cliffD2" },
	ledge = "ledgeD",
	lamp = "brazier",
	far = { "palm1", "rockD2", "rockD2", "obelisk" },
	small = 26,
	flat = { "drygrass", "bloom" },
	skyline = {
		{ seg = "pyramid", x = -430, up = -26, ahead = 230, yaw = 0.4, scale = 1.05 },
		{ seg = "pyramid", x = 470, up = -26, ahead = 360, yaw = 0.8, scale = 1.3 },
		{ seg = "pyramid", x = -520, up = -26, ahead = 630, yaw = 1.2, scale = 1.4 },
		{ seg = "pyramid", x = 440, up = -26, ahead = 720, yaw = 1.6, scale = 1 },
	},
	gate = { asset = "DesertGate", lit = rgb(110, 250, 255) },
	mood = { ambient = rgb(138, 112, 96), outdoor = rgb(164, 138, 118), air = rgb(255, 222, 168), decay = rgb(222, 140, 90), haze = 1.8, density = 0.27 },
}
