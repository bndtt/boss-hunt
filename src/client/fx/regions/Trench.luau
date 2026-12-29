-- Leviathan Trench: the deepest place of the sea. Almost black, and every light in it belongs to an animal. To both sides, half buried in
-- the slope and as long as the road, lies something with scales; at the end the player sees whose they are. Its five steps: the graveyard
-- of the whales, the black smokers, the garden of glass, the drowned city, the lake at the bottom of the sea.
local rgb = Color3.fromRGB
return {
	asset = "TrenchScenery",
	steps = {
		{ tall = { "ribT", "spineT", "ribT" }, low = { "vertL", "boneL", "starL", "fishL", "boneL" }, big = { "whaleB", "skullB" } },
		{ tall = { "smokeT", "wormT", "smokeT" }, low = { "wormL", "ventL", "clamL", "sulphL", "wormL" }, big = { "smokerB", "wormB" } },
		{ tall = { "spongeT", "fanT", "spongeT" }, low = { "penL", "vaseL", "lilyL", "egglL", "penL" }, big = { "chainB", "glassB" } },
		{ tall = { "columnT", "statueT", "columnT" }, low = { "drumL", "headL", "urnL", "ringL", "drumL" }, big = { "templeB", "towersB" } },
		{ tall = { "mastT", "stalkT", "stalkT" }, low = { "shellL", "bellL", "anchL", "budL", "budL" }, big = { "lakeB", "trapB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farspire", "farcity", "farspire", "fardrift" },
	small = 20,
	flat = {
		"vertL", "boneL", "starL", "fishL", "wormL", "ventL", "clamL", "sulphL", "penL", "vaseL", "lilyL", "egglL", "drumL", "headL", "urnL", "ringL",
		"shellL", "bellL", "anchL", "budL", "farspire", "farcity", "fardrift", "citadel", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "citadel", back = 270, up = -1, scale = 1.7 },
	gate = { asset = "TrenchGate", lit = rgb(60, 220, 190) },
	mood = { sky = "paper", ambient = rgb(146, 156, 172), outdoor = rgb(140, 152, 170), air = rgb(8, 22, 40), decay = rgb(24, 70, 96), haze = 3.1, density = 0.33, clock = 13.4, brightness = 1.3 },
}
