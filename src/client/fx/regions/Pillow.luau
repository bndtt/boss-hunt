-- The Pillow Kingdom: one enormous unmade bed in the blue hour before dawn. Its five steps: duvet meadow, sock drawer, moon
-- pond, toy corner, blanket fort. At the end stands the great bed, which has never once been made.
local rgb = Color3.fromRGB
return {
	asset = "PillowScenery",
	steps = {
		{ tall = { "pillowT", "pillowT", "flowerT", "flowerT" }, low = { "buttonL", "tuftL", "pinL", "cushionL" }, big = { "hillB", "bolsterB" } },
		{ tall = { "socktreeT", "socktreeT", "needleT" }, low = { "yarnL", "pegL", "spoolL", "sockL", "buttonL" }, big = { "drawerB", "basketB" } },
		{ tall = { "moonlampT", "starstringT", "starstringT" }, low = { "starL", "boatL", "boatL", "sheepL" }, big = { "moonboatB", "glassB" } },
		{ tall = { "blockT", "crayonT", "crayonT" }, low = { "blockL", "crayonL", "carL", "dominoL" }, big = { "horseB", "trainB" } },
		{ tall = { "chairT", "torchT", "pillowT" }, low = { "bookL", "mugL", "slipL", "cushionL" }, big = { "fortB", "bookhouseB" } },
	},
	cliffs = { "cliffP1", "cliffP2" },
	ledge = "ledgeP",
	lamp = "lampP",
	far = { "farlamp", "farpile", "farwindow" },
	small = 24,
	flat = {
		"buttonL", "tuftL", "pinL", "cushionL", "yarnL", "pegL", "spoolL", "sockL", "starL", "boatL", "sheepL", "blockL", "crayonL", "carL", "dominoL",
		"bookL", "mugL", "slipL", "farlamp", "farpile", "farwindow", "greatbed", "cliffP1", "cliffP2",
	},
	stairs = "stairs",
	behind = { seg = "greatbed", back = 206, up = -1, scale = 1.25 },
	gate = { asset = "PillowGate", lit = rgb(255, 214, 120) },
	mood = { sky = "paper", ambient = rgb(114, 112, 146), outdoor = rgb(126, 124, 164), air = rgb(116, 130, 214), decay = rgb(178, 150, 214), haze = 2.6, density = 0.32, clock = 7, brightness = 1.2 },
}
