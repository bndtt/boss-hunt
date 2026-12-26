-- The Long Game: a table as large as a country, under the only lamp there is. The room around it is dark green and very quiet.
-- Its five steps: the cup table, Dominohenge, Card House Row, the chess wood, Dice Heights. On both rims of the table stands
-- one row of dominoes as long as the road, and nobody has pushed it yet.
local rgb = Color3.fromRGB
return {
	asset = "BaizeScenery",
	steps = {
		{ tall = { "cupT", "bilbT", "bilbT" }, low = { "ballL", "marbL", "marbL", "cupL" }, big = { "spillB", "topB" } },
		{ tall = { "dolmT", "stoneT" }, low = { "flatL", "flatL", "rowL" }, big = { "hengeB", "spirB" } },
		{ tall = { "houseT", "heartT", "spadeT" }, low = { "finL", "finL", "deckL" }, big = { "handB", "castB" } },
		{ tall = { "bishT", "pawnT", "rookT" }, low = { "pawnL", "slabL", "slabL", "fallL" }, big = { "boardB", "queenB" } },
		{ tall = { "diceT", "diceT2", "glassT" }, low = { "dieL", "dieL", "drauL", "topL" }, big = { "heapB", "clockB" } },
	},
	cliffs = { "cliffM1", "cliffM2" },
	ledge = "ledgeM",
	lamp = "lampM",
	far = { "farqueen", "farbishop", "farrook", "farqueen", "farpawn", "fardice" },
	small = 24,
	flat = {
		"ballL", "marbL", "cupL", "flatL", "rowL", "finL", "deckL", "pawnL", "slabL", "fallL", "dieL", "drauL", "topL",
		"farqueen", "farbishop", "farrook", "farpawn", "fardice", "palace", "cliffM1", "cliffM2",
	},
	stairs = "stairs",
	behind = { seg = "palace", back = 206, up = -1, scale = 1 },
	gate = { asset = "BaizeGate", lit = rgb(255, 190, 90) },
	mood = { sky = "paper", ambient = rgb(150, 142, 122), outdoor = rgb(150, 140, 118), air = rgb(20, 58, 42), decay = rgb(20, 58, 42), haze = 3, density = 0.3, clock = 13.4, brightness = 1.5 },
}
