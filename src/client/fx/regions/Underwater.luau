-- The Underwater Palace. Fields: fx/RegionLook; `water` belongs to fx/Water.
local rgb = Color3.fromRGB
return {
	asset = "UnderwaterScenery",
	steps = {
		-- the coral garden, the kelp forest, the pearl shoals, the drowned court, the glowing deep
		{ tall = { "coralA", "coralB", "sponge" }, low = { "anemone", "anemone", "starfish", "seagrass" }, big = { "brain", "brain", "sponge" } },
		{ tall = { "kelp1", "kelp1", "kelp2" }, low = { "seagrass", "seagrass", "seafern" }, big = { "rockU", "kelp2" } },
		{ tall = { "fanshell", "conch", "conch" }, low = { "pearls", "shellS", "shellS", "starfish" }, big = { "clam" } },
		{ tall = { "columnU", "columnU", "columnB" }, low = { "seagrass", "vase", "seafern" }, big = { "ruinU", "anchor" } },
		{ tall = { "glowbulb", "glowbulb", "crystalU" }, low = { "polyp", "polyp", "polyp", "seafern" }, big = { "chimney", "crystalU" } },
	},
	cliffs = { "cliffU1", "cliffU2" },
	ledge = "ledgeU",
	lamp = "pearllamp",
	far = { "kelp1", "coralA", "conch", "rockU" },
	small = 24,
	flat = { "seagrass", "anemone", "starfish", "seafern", "pearls", "shellS", "polyp", "palaceU", "reefhill" },
	skyline = {
		-- the Sea Dragon King's hall looks over the cliffs from beside his arena, where the next region leaves room for it
		{ seg = "palaceU", x = -245, up = 33, ahead = 690, yaw = 3.7, scale = 1.5 },
		{ seg = "reefhill", x = 330, up = 20, ahead = 560, yaw = 1, scale = 1.2 },
		{ seg = "reefhill", x = -480, up = -30, ahead = 240, yaw = 2.4, scale = 1.4 },
		{ seg = "reefhill", x = 500, up = -30, ahead = 120, yaw = 4.1, scale = 1.1 },
	},
	gate = { asset = "UnderwaterGate", lit = rgb(80, 225, 255) },
	mood = { ambient = rgb(86, 114, 152), outdoor = rgb(98, 136, 172), air = rgb(128, 206, 230), decay = rgb(44, 96, 158), haze = 2.3, density = 0.35 },
	water = { ray = rgb(170, 240, 255), bubble = rgb(214, 248, 255), fish = "school" },
}
