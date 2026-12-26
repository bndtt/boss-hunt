-- After Hours: a museum at night, when the paintings come out of their frames. Every step of the road is a room by another
-- hand: dots of pure colour, flat shapes, angular planes, thick strokes, bold outlines. One green gallery wall with gilded
-- frames holds it together, as long as the road; at the end stands the front of the museum, lit up, with a glass dome.
local rgb = Color3.fromRGB
return {
	asset = "MuseumScenery",
	steps = {
		{ tall = { "poplT", "paraT", "poplT" }, low = { "bushL", "flowL", "potsL", "bushL", "flowL" }, big = { "pondB", "treeB" } },
		{ tall = { "leafT", "mobiT", "leafT" }, low = { "petaL", "moonL", "pebbL", "snipL", "petaL" }, big = { "archB", "snipB" } },
		{ tall = { "hausT", "flasT", "hausT" }, low = { "jugsL", "fruiL", "shardL", "jugsL", "fruiL" }, big = { "tablB", "bergB" } },
		{ tall = { "windT", "gustT", "windT" }, low = { "gresL", "poppL", "curlL", "sheaL", "gresL" }, big = { "fielB", "whirB" } },
		{ tall = { "bangT", "talkT", "bangT" }, low = { "puffL", "oopsL", "sodaL", "bombL", "oopsL" }, big = { "rockB", "cityB" } },
	},
	cliffs = { "cliffV", "cliffO" },
	ledge = "ledgeM",
	lamp = "lampM",
	far = { "farcol", "farglas", "farbild", "farcol", "farpear", "farglas" },
	small = 22,
	flat = {
		"bushL", "flowL", "potsL", "petaL", "moonL", "pebbL", "snipL", "jugsL", "fruiL", "shardL", "gresL", "poppL", "curlL", "sheaL", "puffL", "oopsL", "sodaL", "bombL",
		"farcol", "farglas", "farpear", "farbild", "museum", "cliffV", "cliffO",
	},
	stairs = "stairs",
	behind = { seg = "museum", back = 214, up = -1, scale = 1.5 },
	gate = { asset = "MuseumGate", lit = rgb(255, 206, 110) },
	mood = { sky = "paper", ambient = rgb(158, 152, 160), outdoor = rgb(152, 150, 164), air = rgb(20, 58, 146), decay = rgb(90, 120, 220), haze = 3, density = 0.31, clock = 13.4, brightness = 1.35 },
}
