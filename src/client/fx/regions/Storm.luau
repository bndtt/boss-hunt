-- The Storm Isles: grey sea fog in daylight, in which only the lanterns have a colour. Its five steps: wreck beach, harbour,
-- strait, graveyard of anchors, eye of the storm. At the end stands a fortress of everything the storm ever caught.
local rgb = Color3.fromRGB
return {
	asset = "StormScenery",
	steps = {
		{ tall = { "mastW1", "palmW", "palmW", "mastW2" }, low = { "driftwood", "chestW", "conchW", "bottleW" }, big = { "halfbow", "shipribs" } },
		{ tall = { "craneH", "lanternmast", "mastW2" }, low = { "barrelH", "ropepile", "floatsH", "bollardH" }, big = { "dockhouse", "netrack" } },
		{ tall = { "spoutS", "buoyS", "buoyS" }, low = { "foamS", "foamS", "finS", "raftS" }, big = { "waveS", "archS", "rowboat" } },
		{ tall = { "anchorT1", "chainT", "chainT" }, low = { "shotG", "cannonG", "urchinG", "linkG" }, big = { "bellG", "tentacleG" } },
		{ tall = { "basaltE", "basaltE", "rodE" }, low = { "fulgurE", "stubE", "puddleE", "kiteE" }, big = { "drumE", "cloudE" } },
	},
	cliffs = { "cliffS1", "cliffS2" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farstack", "farwreck", "farsail" },
	small = 24,
	flat = {
		"driftwood", "conchW", "bottleW", "ropepile", "floatsH", "foamS", "finS", "raftS", "shotG", "urchinG", "linkG", "fulgurE", "stubE",
		"puddleE", "kiteE", "farwreck", "farstack", "farsail", "wreckfort", "cliffS1", "cliffS2",
	},
	stairs = "stairs",
	behind = { seg = "wreckfort", back = 206, up = -1, scale = 1.25 },
	gate = { asset = "StormGate", lit = rgb(190, 240, 60) },
	mood = { sky = "paper", ambient = rgb(110, 116, 123), outdoor = rgb(124, 130, 137), air = rgb(166, 176, 182), decay = rgb(126, 136, 146), haze = 4, density = 0.42, clock = 15.2, brightness = 1.5 },
}
