-- The Spirit Festival, an evening that never ends. Its five steps: cherry lane, food stalls, goldfish pond, stage of
-- masks, fireworks hill. A castle of paper and light stands at the end.
local rgb = Color3.fromRGB
return {
	asset = "FestivalScenery",
	steps = {
		{ tall = { "cherry1", "cherry1", "cherry2" }, low = { "petalpile", "petalpile", "grassF", "tulipF", "footlamp" }, big = { "foxstone", "cherry2" } },
		{ tall = { "stallred", "stallblue", "cherry2" }, low = { "barrel", "footlamp", "petalpile", "pinwheels" }, big = { "maskrack", "stallblue", "stallred" } },
		{ tall = { "willowF", "willowF", "cherry2" }, low = { "lotusF", "lotusF", "floatlamp", "grassF" }, big = { "bridge", "fishbowl" } },
		{ tall = { "masktotem", "masktotem", "cherry2" }, low = { "confetti", "footlamp", "pinwheels" }, big = { "stage", "bigdrum", "fanstand" } },
		{ tall = { "burst", "burst", "flagpoleF" }, low = { "sparkler", "sparkler", "grassF", "picnic" }, big = { "mortars", "rocketrack" } },
	},
	cliffs = { "cliffS1", "cliffS2" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farpagoda", "wheel", "farpagoda" },
	small = 24,
	flat = {
		"petalpile", "grassF", "footlamp", "tulipF", "barrel", "lotusF", "floatlamp", "confetti", "picnic", "sparkler", "wheel", "farpagoda",
		"papercastle", "cliffS1", "cliffS2",
	},
	stairs = "stairs",
	behind = { seg = "papercastle", back = 200, up = -1, scale = 1.25 },
	gate = { asset = "FestivalGate", lit = rgb(255, 190, 90) },
	mood = { ambient = rgb(150, 116, 150), outdoor = rgb(164, 128, 168), air = rgb(176, 96, 150), decay = rgb(255, 140, 90), haze = 1.8, density = 0.26, clock = 18.25, brightness = 2.4 },
}
