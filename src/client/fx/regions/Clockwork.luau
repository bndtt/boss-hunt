-- The Clockwork City, a bright morning in a town somebody built and forgot to switch off. Its five steps: winding lane,
-- puppet workshop, water clock, clock square, theatre street. The great clock stands at the end.
local rgb = Color3.fromRGB
return {
	asset = "ClockworkScenery",
	steps = {
		{ tall = { "geartree1", "geartree1", "geartree2" }, low = { "gearflower", "gearflower", "coilgrass", "bolts" }, big = { "windmill", "geartree2" } },
		{ tall = { "spools", "spools", "geartree2" }, low = { "blocks", "paintpots", "headpegs", "bolts" }, big = { "puppetrack", "scissors", "bench" } },
		{ tall = { "pipes", "pipes", "geartree1" }, low = { "lilygear", "lilygear", "reedC", "fountainC" }, big = { "waterwheel", "seismo" } },
		{ tall = { "clockpost", "metronome", "clockpost" }, low = { "hourglass", "alarm", "gearflower", "coilgrass" }, big = { "hourglassbig", "pocketwatch" } },
		{ tall = { "curtain", "curtain", "clockpost" }, low = { "roses", "roses", "footlight", "stool" }, big = { "musicbox", "bighand" } },
	},
	cliffs = { "cliffC1", "cliffC2" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "farcog", "fartower", "farcog" },
	small = 24,
	flat = {
		"gearflower", "coilgrass", "bolts", "blocks", "paintpots", "headpegs", "lilygear", "reedC", "fountainC", "hourglass", "alarm", "roses",
		"footlight", "stool", "farcog", "fartower", "greatclock", "cliffC1", "cliffC2",
	},
	stairs = "stairs",
	behind = { seg = "greatclock", back = 200, up = -1, scale = 1.2 },
	gate = { asset = "ClockworkGate", lit = rgb(255, 206, 110) },
	mood = { ambient = rgb(130, 124, 136), outdoor = rgb(144, 140, 152), air = rgb(255, 222, 190), decay = rgb(130, 190, 220), haze = 1.3, density = 0.24, clock = 9.4, brightness = 2.1 },
}
