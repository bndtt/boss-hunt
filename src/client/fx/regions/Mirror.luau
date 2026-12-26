-- The Mirror Flats: a dried lake before sunrise, white and pale lilac, wide and quiet. One rule holds everywhere: above the water
-- it is morning, in the reflection it is still night. Its five steps: salt shore, cactus island, open lake, village, first light.
-- At the end the sun comes up, and what it sees in the water is the moon.
local rgb = Color3.fromRGB
return {
	asset = "MirrorScenery",
	steps = {
		{ tall = { "reedT", "spireT", "reedT" }, low = { "crustL", "wortL", "puddleL", "crustL", "cairnL" }, big = { "conesB", "boatB" } },
		{ tall = { "cactusT", "reedT", "cactusT" }, low = { "crustL", "ballL", "puddleL", "cubesL", "wortL" }, big = { "archB", "conesB" } },
		{ tall = { "treeT", "treeT", "reedT" }, low = { "moonL", "cloudL", "puddleL", "stepL", "crustL" }, big = { "boatB", "doorB" } },
		{ tall = { "millT", "treeT", "millT" }, low = { "puddleL", "bucketL", "fenceL", "crustL", "wortL" }, big = { "hutB", "hutB" } },
		{ tall = { "sunT", "spireT", "treeT" }, low = { "dropL", "moonL", "gullL", "crustL", "cloudL" }, big = { "archB", "doorB" } },
	},
	cliffs = { "cliffM", "cliffN" },
	ledge = "ledgeM",
	lamp = "lampM",
	far = { "farisle", "farcloud", "farisle2", "farcloud" },
	small = 18,
	flat = {
		"crustL", "wortL", "puddleL", "cairnL", "ballL", "cubesL", "moonL", "cloudL", "stepL", "bucketL", "fenceL", "dropL", "gullL",
		"farisle", "farisle2", "farcloud", "daybreak", "cliffM", "cliffN",
	},
	stairs = "stairs",
	behind = { seg = "daybreak", back = 214, up = -1, scale = 1.05 },
	gate = { asset = "MirrorGate", lit = rgb(255, 214, 140) },
	mood = { sky = "paper", ambient = rgb(150, 140, 168), outdoor = rgb(156, 148, 176), air = rgb(188, 172, 214), decay = rgb(244, 190, 170), haze = 2.6, density = 0.3, clock = 8.2, brightness = 1.3 },
}
