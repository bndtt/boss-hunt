-- The Foldaway Isles: everything folded from printed paper, on a bright morning with some wind in it. The hills are cut out and
-- stand one behind the other, the clouds hang on strings. Its five steps: fortune meadow, party street, paper sea, cardboard
-- quarter, crane grove. At the end sits the thousandth crane, made of a scrap of everything that was left over.
local rgb = Color3.fromRGB
return {
	asset = "OrigamiScenery",
	steps = {
		{ tall = { "pineT", "pinfT", "wheelT", "pineT" }, low = { "tulipL", "tulipL", "bladeL", "bladeL", "wheelL" }, big = { "cottageB", "tellerB" } },
		{ tall = { "pomT", "flagT", "flagT" }, low = { "giftL", "partyL", "streamL", "streamL", "giftL" }, big = { "popperB", "giftB" } },
		{ tall = { "waveT", "kiteT", "waveT" }, low = { "waveL", "boatL", "fishL", "waveL", "boatL" }, big = { "boatB", "whaleB" } },
		{ tall = { "boxT", "rollT", "boxT" }, low = { "boxL", "rollL", "tapeL", "boxL" }, big = { "robotB", "fortB" } },
		{ tall = { "cherryT", "stringT", "cherryT" }, low = { "lotusL", "screenL", "craneL", "lotusL" }, big = { "fansB", "nestB" } },
	},
	cliffs = { "cliffO1", "cliffO2" },
	ledge = "ledgeO",
	lamp = "lampO",
	far = { "farcloud", "farisleA", "farpeak", "farcloud", "farisleB" },
	small = 24,
	flat = {
		"tulipL", "bladeL", "wheelL", "giftL", "partyL", "streamL", "waveL", "boatL", "fishL", "boxL", "rollL", "tapeL", "lotusL", "screenL", "craneL",
		"farcloud", "farisleA", "farisleB", "farpeak", "thousandth", "cliffO1", "cliffO2",
	},
	stairs = "stairs",
	behind = { seg = "thousandth", back = 212, up = -1, scale = 1.05 },
	gate = { asset = "OrigamiGate", lit = rgb(255, 200, 80) },
	mood = { sky = "day", ambient = rgb(128, 128, 140), outdoor = rgb(142, 144, 158), air = rgb(170, 220, 240), decay = rgb(140, 190, 230), haze = 1.2, density = 0.24, clock = 10.6, brightness = 1.8 },
}
