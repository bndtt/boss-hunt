-- The Last Stop: a railway in a desert where the stars come down to land. Petrol night, brass and lit windows. On both sides
-- of the road a viaduct carries one train that is as long as the region. Its five steps: request stop, platform, a lake the line
-- runs straight through, sleeper sidings, concourse. At the end the terminus, with all its lights on.
local rgb = Color3.fromRGB
return {
	asset = "RailScenery",
	steps = {
		{ tall = { "signalT", "poleT", "tankT", "poleT" }, low = { "starL", "starL", "caseL", "tuftL", "leverL", "tuftL" }, big = { "shelterB", "handcarB" } },
		{ tall = { "clockT", "lampT", "lampT" }, low = { "benchL", "bagsL", "churnL", "starL", "bagsL" }, big = { "kioskB", "luggageB" } },
		{ tall = { "buoyT", "postT", "buoyT" }, low = { "ringL", "padL", "bagL", "ringL", "padL" }, big = { "diningB", "bridgeB" } },
		{ tall = { "carT", "spoutT", "carT" }, low = { "coalL", "axleL", "bufferL", "starL" }, big = { "bunkB", "shedB" } },
		{ tall = { "columnT", "globeT", "columnT" }, low = { "paperL", "ropeL", "teaL", "paperL", "starL" }, big = { "departB", "officeB" } },
	},
	cliffs = { "viaA", "viaB" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farmesa", "farstars", "farmesa", "farstars", "farloop" },
	small = 24,
	flat = {
		"starL", "caseL", "tuftL", "leverL", "benchL", "bagsL", "churnL", "ringL", "padL", "bagL", "coalL", "axleL", "bufferL", "paperL", "ropeL", "teaL",
		"farstars", "farmesa", "farloop", "terminus", "viaA", "viaB",
	},
	stairs = "stairs",
	behind = { seg = "terminus", back = 212, up = -1, scale = 1.05 },
	gate = { asset = "RailGate", lit = rgb(255, 190, 90) },
	mood = { sky = "paper", ambient = rgb(126, 124, 128), outdoor = rgb(134, 136, 142), air = rgb(16, 62, 84), decay = rgb(60, 110, 120), haze = 3, density = 0.31, clock = 13.4, brightness = 1.4 },
}
