-- The Weather Works: the factory above the clouds where the weather is made by hand. Copper, enamel, washing in the sun, and a
-- belt as long as the road that carries tomorrow's rain. Its five steps: rain yard, cloud laundry, wind store, dye house, storm
-- kitchen. At the end stands the works itself, a dome like the lid of a kettle and a rainbow going from one chimney to the other.
local rgb = Color3.fromRGB
return {
	asset = "WeatherScenery",
	steps = {
		{ tall = { "pipeT", "tankT", "pipeT" }, low = { "canL", "bootL", "puffL", "valveL", "dripL" }, big = { "kettleB", "crateB" } },
		{ tall = { "lineT", "pegT", "lineT" }, low = { "basketL", "pegL", "puffL", "soapL", "basketL" }, big = { "tubB", "tubB" } },
		{ tall = { "sockT", "sackT", "sockT" }, low = { "sackL", "pinL", "vaneL", "puffL", "pinL" }, big = { "bellowsB", "sackB" } },
		{ tall = { "rackT", "spoolT", "rackT" }, low = { "potL", "brushL", "spoolL", "puffL", "potL" }, big = { "bowB", "vatB" } },
		{ tall = { "coilT", "cageT", "coilT" }, low = { "boltL", "jarL", "stormL", "gaugeL", "stormL" }, big = { "cauldB", "cauldB" } },
	},
	cliffs = { "cliffW", "cliffX" },
	ledge = "ledgeW",
	lamp = "lampW",
	far = { "fartower", "farstack", "fartower", "farballoon" },
	small = 22,
	flat = {
		"canL", "bootL", "puffL", "valveL", "dripL", "basketL", "pegL", "soapL", "sackL", "pinL", "vaneL", "potL", "brushL", "spoolL", "boltL", "jarL", "stormL", "gaugeL",
		"fartower", "farstack", "farballoon", "works", "cliffW", "cliffX",
	},
	stairs = "stairs",
	behind = { seg = "works", back = 208, up = -1, scale = 1.1 },
	gate = { asset = "WeatherGate", lit = rgb(255, 214, 120) },
	mood = { sky = "paper", ambient = rgb(160, 156, 164), outdoor = rgb(170, 168, 176), air = rgb(84, 156, 226), decay = rgb(250, 226, 200), haze = 2.6, density = 0.27, clock = 10.4, brightness = 1.25 },
}
