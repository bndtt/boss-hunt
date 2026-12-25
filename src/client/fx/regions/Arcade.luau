-- The Midnight Arcade: a city of game machines that wakes up after closing time. Its five steps: ticket street, claw machine
-- alley, ball pit, pinball park, dance floor. At the end stands the first machine; everything here is plugged into it.
local rgb = Color3.fromRGB
return {
	asset = "ArcadeScenery",
	steps = {
		{ tall = { "signT", "signT", "trafficT", "vendT" }, low = { "canL", "ticketL", "coneL", "coinL" }, big = { "shopB", "boothB" } },
		{ tall = { "clawT", "clawT", "plushT" }, low = { "plushL", "diceL", "duckL", "coinL" }, big = { "bearB", "hoopB" } },
		{ tall = { "slideT", "ringsT", "ringsT" }, low = { "ballsL", "balls2L", "ballsL", "tubeL", "duckL" }, big = { "whaleB", "trampB" } },
		{ tall = { "bumperT", "bumperT", "springT" }, low = { "marbleL", "pegL", "targetL" }, big = { "flipperB", "loopB", "spinB" } },
		{ tall = { "speakerT", "speakerT", "spotT" }, low = { "tileL", "tileL", "vinylL", "micL", "glowL" }, big = { "mirrorB", "djB" } },
	},
	cliffs = { "cliffN1", "cliffN2" },
	ledge = "ledgeN",
	lamp = "lampN",
	far = { "fartower", "farwheel", "farscreen", "fartower" },
	small = 24,
	flat = {
		"canL", "ticketL", "coneL", "coinL", "plushL", "diceL", "duckL", "ballsL", "balls2L", "tubeL", "marbleL", "pegL", "targetL", "tileL", "vinylL",
		"micL", "glowL", "fartower", "farwheel", "farscreen", "mothermachine", "cliffN1", "cliffN2",
	},
	stairs = "stairs",
	behind = { seg = "mothermachine", back = 206, up = -1, scale = 1.2 },
	gate = { asset = "ArcadeGate", lit = rgb(255, 60, 150) },
	mood = { ambient = rgb(124, 108, 166), outdoor = rgb(136, 120, 182), air = rgb(80, 40, 140), decay = rgb(240, 60, 150), haze = 1.2, density = 0.2, clock = 23, brightness = 2.2 },
}
