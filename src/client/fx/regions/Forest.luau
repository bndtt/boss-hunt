-- Every step has its own trees, so you can tell where you are without a sign. Fields: fx/RegionLook.
local rgb = Color3.fromRGB
return {
	asset = "Scenery",
	steps = {
		{ tall = { "blossom", "blossom", "pine2" }, low = { "grass", "grass", "flowerA", "flowerB", "flowerB" }, big = { "bush", "rock1" } },
		{ tall = { "maple", "maple", "pine2" }, low = { "grass", "fern", "shroom", "shroom" }, big = { "bush", "rock1" } },
		{ tall = { "pine1", "pine1", "pine2" }, low = { "fern", "fern", "grass", "shroom" }, big = { "rock1", "rock2" } },
		{ tall = { "bamboo", "bamboo", "bamboo", "pine2" }, low = { "grass", "fern", "flowerA" }, big = { "bush", "rock1" } },
		{ tall = { "pine1", "rock2", "rock2" }, low = { "fern", "grass", "shroom" }, big = { "rock2", "rock1" } },
	},
	cliffs = { "cliff1", "cliff2" },
	ledge = "ledge",
	lamp = "lantern",
	far = { "pine1", "pine2" },
	small = 46,
	flat = { "grass", "flowerA", "flowerB", "fern", "shroom", "fence", "cloud" },
	gate = { asset = "ForestGate", lit = rgb(150, 255, 110) },
	mood = { ambient = rgb(118, 104, 130), outdoor = rgb(146, 128, 152), air = rgb(255, 208, 206), decay = rgb(190, 120, 170), haze = 1.4, density = 0.24 },
}
