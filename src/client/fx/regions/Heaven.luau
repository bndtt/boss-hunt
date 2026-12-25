-- The Heavenly Palace. Its five steps: peach orchard, sea of clouds, golden colonnade, lantern garden, star court.
local rgb = Color3.fromRGB
return {
	asset = "HeavenScenery",
	steps = {
		{ tall = { "peach1", "peach1", "peach2" }, low = { "jadegrass", "jadegrass", "peachbloom", "cloudlet" }, big = { "peach2", "puff" } },
		{ tall = { "puff2", "puff2", "pillarS" }, low = { "cloudlet", "cloudlet", "starbloom" }, big = { "puff", "puff", "moonrock" } },
		{ tall = { "pillarH", "pillarH", "pillarS" }, low = { "goldbloom", "goldbloom", "jadegrass" }, big = { "shrine", "censer" } },
		{ tall = { "wisteria", "wisteria", "skylamp" }, low = { "starbloom", "starbloom", "jadegrass" }, big = { "moonrock", "skylamp" } },
		{ tall = { "banner", "banner", "pillarH" }, low = { "starbloom", "cloudlet", "goldbloom" }, big = { "censer", "shrine" } },
	},
	cliffs = { "cliffH1", "cliffH2" },
	ledge = "ledgeH",
	lamp = "lampH",
	far = { "isle1", "isle2", "isle1", "puff2" },
	small = 26,
	flat = { "jadegrass", "cloudlet", "starbloom", "peachbloom", "goldbloom", "isle1", "isle2", "palaceH", "cliffH1", "cliffH2" },
	-- Placed by fx/RegionExtras. stairs lies on every ramp; behind stands past the boss arena, `back` studs from its centre,
	-- and hides the far summit palace while the player is in this region.
	stairs = "stairs",
	behind = { seg = "palaceH", back = 190, up = -1, scale = 1.5 },
	gate = { asset = "HeavenGate", lit = rgb(150, 214, 255) },
	mood = { ambient = rgb(118, 116, 150), outdoor = rgb(142, 146, 178), air = rgb(198, 220, 255), decay = rgb(172, 158, 226), haze = 1.2, density = 0.22 },
}
