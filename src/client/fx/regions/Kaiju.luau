-- Kaiju Bay: a great harbour city at small scale, evacuated an hour ago, all its lights still on. An electric storm, slate and steel blue
-- with one sulphur break low in the sky. A suspension bridge runs along both sides of the whole road, an elevated railway along every step.
-- Its five steps: the avenue, the railway, the container port, the flooded docks, the power station. Behind the arena stands the centre,
-- with a tower that something has bent.
local rgb = Color3.fromRGB
return {
	asset = "KaijuScenery",
	steps = {
		{ tall = { "towerT", "glassT", "flatsT" }, low = { "carsL", "shopL", "signalL", "treesL", "slabL", "carsL" }, big = { "clawB", "fallenB" } },
		{ tall = { "viaT", "waterT", "sigT", "flatsT" }, low = { "trackL", "wagonL", "bufferL", "shopL", "slabL" }, big = { "trainB", "stationB" } },
		{ tall = { "craneT", "stackT", "craneT" }, low = { "contL", "cont2L", "bollL", "forkL", "contL" }, big = { "gantryB", "shipB" } },
		{ tall = { "buoyT", "pierT", "towerT" }, low = { "boatL", "buoyL", "waveL", "carsL", "slabL" }, big = { "ferryB", "printB" } },
		{ tall = { "pylonT", "chimT", "tankT" }, low = { "transL", "armyL", "searchL", "sandL", "signalL" }, big = { "plantB", "gridB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farcity", "farspire", "farcity", "farbolt" },
	small = 26,
	flat = {
		"carsL", "shopL", "signalL", "treesL", "slabL", "trackL", "wagonL", "bufferL", "contL", "cont2L", "bollL", "forkL", "boatL", "buoyL", "waveL",
		"transL", "armyL", "searchL", "sandL", "farcity", "farspire", "farbolt", "centre", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "centre", back = 270, up = -1, scale = 1.6 },
	gate = { asset = "KaijuGate", lit = rgb(255, 200, 80) },
	mood = { sky = "paper", ambient = rgb(150, 156, 172), outdoor = rgb(142, 150, 168), air = rgb(24, 50, 92), decay = rgb(172, 188, 116), haze = 2.9, density = 0.31, clock = 17.4, brightness = 1.4 },
}
