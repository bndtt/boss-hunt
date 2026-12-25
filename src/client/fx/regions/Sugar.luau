-- The Sugar Dynasty: everything is edible, also the sky. Its five steps: mochi meadow, bakery lane, strawberry milk lake,
-- ice cream hills, the banquet table. At the end a palace that was baked in one night for one guest.
local rgb = Color3.fromRGB
return {
	asset = "SugarScenery",
	steps = {
		{ tall = { "lollyT1", "flossT", "flossT" }, low = { "mochiL", "mochiL", "gumdropL", "bonbonL" }, big = { "mochihill", "donutB" } },
		{ tall = { "biscuitT", "biscuitT", "signT" }, low = { "cookieL", "croissantL", "rollpinL", "melonpanL" }, big = { "gingerhouse", "ovenB" } },
		{ tall = { "strawT", "pockyT", "pockyT" }, low = { "pearlL", "pearlL", "marshL", "cerealL" }, big = { "teacupB", "cartonB", "waferboat" } },
		{ tall = { "coneT", "popT", "popT" }, low = { "scoopL", "berryL", "jellyL", "rollL" }, big = { "sundaeB", "bananaB" } },
		{ tall = { "candleT", "forkT", "etagereT" }, low = { "macaronL", "sugarL", "petitL", "partyL" }, big = { "sliceB", "teapotB", "giftB" } },
	},
	cliffs = { "cliffC1", "cliffC2" },
	ledge = "ledgeC",
	lamp = "lampC",
	far = { "farsoft", "farmac", "farlolly" },
	small = 24,
	flat = {
		"mochiL", "gumdropL", "bonbonL", "cookieL", "croissantL", "rollpinL", "melonpanL", "pearlL", "marshL", "cerealL", "scoopL", "berryL", "jellyL",
		"rollL", "macaronL", "sugarL", "petitL", "partyL", "farsoft", "farmac", "farlolly", "sugarpalace", "cliffC1", "cliffC2",
	},
	stairs = "stairs",
	behind = { seg = "sugarpalace", back = 206, up = -1, scale = 1.25 },
	gate = { asset = "SugarGate", lit = rgb(255, 120, 170) },
	mood = { sky = "paper", ambient = rgb(124, 106, 120), outdoor = rgb(134, 116, 130), air = rgb(240, 150, 180), decay = rgb(214, 130, 170), haze = 2.8, density = 0.34, clock = 9.2, brightness = 1.2 },
}
