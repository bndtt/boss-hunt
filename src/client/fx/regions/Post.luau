-- The Night Post: a sorting office as large as a town, for letters that never arrived. It is night, and one light is always on.
-- Its five steps: Posting Street, the tube works, the stamp gallery, the parcel yard, the letter wood. On both sides stands
-- one wall of pigeonholes as long as the road. Behind the arena is somebody's front door, and its flap is open.
local rgb = Color3.fromRGB
return {
	asset = "PostScenery",
	steps = {
		{ tall = { "boxT", "signT", "boxT" }, low = { "pileL", "pileL", "sackL" }, big = { "inkB", "mugB" } },
		{ tall = { "tubeT", "tubeT2" }, low = { "capL", "valveL", "pileL" }, big = { "junctB", "pumpB" } },
		{ tall = { "stampT", "stampT2", "stampT3", "punchT" }, low = { "padL", "loosL", "loosL" }, big = { "albumB", "franksB" } },
		{ tall = { "parcT", "twineT", "parcT" }, low = { "parcL", "parcL", "tagL" }, big = { "scaleB", "dareB" } },
		{ tall = { "treeT", "treeT2", "candT" }, low = { "letL", "waxL", "sproutL", "letL" }, big = { "benchB", "waxB" } },
	},
	cliffs = { "cliffP1", "cliffP2" },
	ledge = "ledgeP",
	lamp = "lampP",
	far = { "farcab", "farstack", "farcab2", "farhand", "farquill", "fartube" },
	small = 24,
	flat = {
		"pileL", "sackL", "capL", "valveL", "padL", "loosL", "parcL", "tagL", "letL", "waxL", "sproutL",
		"farcab", "farcab2", "farstack", "farhand", "farquill", "fartube", "door", "cliffP1", "cliffP2",
	},
	stairs = "stairs",
	behind = { seg = "door", back = 206, up = -1, scale = 1 },
	gate = { asset = "PostGate", lit = rgb(255, 190, 90) },
	mood = { sky = "paper", ambient = rgb(150, 141, 147), outdoor = rgb(148, 139, 148), air = rgb(14, 26, 66), decay = rgb(14, 26, 66), haze = 3, density = 0.31, clock = 13.4, brightness = 1.35 },
}
