-- Saltlick Observatory: a desert hill at night, full of telescopes, where fallen stars are picked up, mended and hung back.
-- Turquoise sand with violet shadows, brass and lamplight, and along the old sea bed one line of mended stars as long as the
-- road. Its five steps: the field where they come down, workshop, instruments, salt garden, ladders. At the end stands the
-- observatory itself, its dome wide open.
local rgb = Color3.fromRGB
return {
	asset = "SaltScenery",
	steps = {
		{ tall = { "hookT", "netT", "hookT" }, low = { "emberL", "duneL", "pailL", "emberL", "duneL" }, big = { "craterB", "cartB" } },
		{ tall = { "forgeT", "rackT", "forgeT" }, low = { "crateL", "anvilL", "toolL", "spoolL", "crateL" }, big = { "benchB", "grindB" } },
		{ tall = { "scopeT", "dishT", "scopeT" }, low = { "globeL", "lensL", "ballsL", "sextL", "emberL" }, big = { "orreryB", "domeB" } },
		{ tall = { "cactT", "saltT", "cactT" }, low = { "saltL", "pearL", "agavL", "lickL", "pearL" }, big = { "geodB", "poolB" } },
		{ tall = { "stepT", "craneT", "stepT" }, low = { "coilL", "pullL", "baskL", "crateL", "baskL" }, big = { "liftB", "towerB" } },
	},
	cliffs = { "cliffS", "cliffT" },
	ledge = "ledgeS",
	lamp = "lampS",
	far = { "farbutte", "fardune", "farladder", "fardune", "farscope" },
	small = 22,
	flat = {
		"emberL", "duneL", "pailL", "crateL", "anvilL", "toolL", "spoolL", "globeL", "lensL", "ballsL", "sextL", "saltL", "pearL", "agavL", "lickL", "coilL", "pullL", "baskL",
		"farbutte", "fardune", "farladder", "farscope", "obsy", "cliffS", "cliffT",
	},
	stairs = "stairs",
	behind = { seg = "obsy", back = 214, up = -1, scale = 1.55 },
	gate = { asset = "SaltGate", lit = rgb(255, 206, 110) },
	mood = { sky = "paper", ambient = rgb(168, 159, 173), outdoor = rgb(162, 155, 172), air = rgb(44, 34, 104), decay = rgb(60, 200, 190), haze = 2.8, density = 0.31, clock = 17.7, brightness = 1.3 },
}
