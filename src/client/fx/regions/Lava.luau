local rgb = Color3.fromRGB
return {
	asset = "LavaScenery",
	steps = {
		{ tall = { "dead1", "dead2", "basalt2" }, low = { "ashgrass", "ashgrass", "fireflower" }, big = { "basalt2", "vent" } },
		{ tall = { "basalt1", "basalt1", "dead2" }, low = { "ashgrass" }, big = { "vent", "vent", "basalt2" } },
		{ tall = { "dead1", "dead1", "dead2" }, low = { "fireflower", "fireflower", "ashgrass" }, big = { "skull", "basalt2" } },
		{ tall = { "crystal", "crystal", "basalt1" }, low = { "ashgrass", "ashgrass", "fireflower" }, big = { "crystal", "skull" } },
		{ tall = { "basalt1", "dead1", "crystal" }, low = { "ashgrass" }, big = { "vent", "skull", "vent" } },
	},
	cliffs = { "cliffL1", "cliffL2" },
	ledge = "ledgeL",
	lamp = "firepot",
	far = { "basalt1", "basalt1", "dead1" },
	small = 24,
	flat = { "ashgrass", "fireflower" },
	skyline = {
		{ seg = "volcano", x = -470, up = -52, ahead = 266, yaw = 1.3, scale = 1.15 },
		{ seg = "volcano", x = 500, up = -52, ahead = 406, yaw = 2.6, scale = 1.4 },
		{ seg = "volcano", x = -540, up = -52, ahead = 666, yaw = 3.9, scale = 1.5 },
		{ seg = "volcano", x = 480, up = -52, ahead = 766, yaw = 5.2, scale = 1.2 },
	},
	gate = { asset = "LavaGate", lit = rgb(255, 150, 60) },
	mood = { ambient = rgb(122, 76, 84), outdoor = rgb(132, 86, 98), air = rgb(255, 142, 96), decay = rgb(132, 36, 44), haze = 2.6, density = 0.34 },
}
