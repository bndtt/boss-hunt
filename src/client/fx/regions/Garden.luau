-- The Giant's Garden, a summer morning seen from as low as an ant sees it. Its five steps: long lawn, mushroom ring, puddle,
-- flower bed, vegetable patch. The gardener's shed stands at the end like a mountain.
local rgb = Color3.fromRGB
return {
	asset = "GardenScenery",
	steps = {
		{ tall = { "bladeG1", "bladeG1", "bladeG2", "daisyG" }, low = { "clover", "clover", "dewdrop", "pebbleG" }, big = { "leafarch", "snailshell" } },
		{ tall = { "mushT1", "mushT2", "bladeG2" }, low = { "shroomlets", "puffball", "acornG", "clover" }, big = { "mushhouse", "twiglog" } },
		{ tall = { "lotusG", "cattail", "cattail" }, low = { "lilypadG", "lilypadG", "duckweed", "dewdrop" }, big = { "paperboat", "canG" } },
		{ tall = { "tulipT1", "tulipT2", "sunflowerT" }, low = { "petalG", "petalG", "fluffG", "sproutG" }, big = { "potcave", "trowel", "labelG" } },
		{ tall = { "cornT", "cornT", "beanpole" }, low = { "radish", "berryG", "soilrow", "sproutG" }, big = { "pumpkinG", "cabbage", "melonG" } },
	},
	cliffs = { "cliffG1", "cliffG2" },
	ledge = "ledgeG",
	lamp = "lampG",
	far = { "fartrunk", "farsun", "fartrunk" },
	small = 24,
	flat = {
		"clover", "dewdrop", "pebbleG", "shroomlets", "puffball", "acornG", "lilypadG", "duckweed", "petalG", "fluffG", "sproutG", "radish",
		"berryG", "soilrow", "fartrunk", "farsun", "shed", "cliffG1", "cliffG2",
	},
	stairs = "stairs",
	behind = { seg = "shed", back = 206, up = -1, scale = 1.25 },
	gate = { asset = "GardenGate", lit = rgb(255, 214, 90) },
	mood = { ambient = rgb(120, 134, 118), outdoor = rgb(136, 152, 130), air = rgb(220, 250, 220), decay = rgb(150, 200, 170), haze = 1.4, density = 0.24, clock = 9.8, brightness = 2.3 },
}
