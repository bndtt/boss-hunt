-- Ragnarok: the field of the last battle, at the foot of the burning world tree. A black-teal night, curtains of northern lights over
-- the road, snow and sparks in the air; the fire is far away and high up. To both sides lies the chain that held the wolf, its links
-- as long as ships. Its five steps: the frozen field, the rune stones, the ships, the shards of the bridge to the sky, the roots.
local rgb = Color3.fromRGB
return {
	asset = "RagnaScenery",
	steps = {
		{ tall = { "spearT", "axeT", "spearT" }, low = { "shieldL", "tealL", "helmL", "arrowL", "shieldL" }, big = { "houseB", "bladeB" } },
		{ tall = { "runeT", "archT", "runeT" }, low = { "runeL", "rune2L", "cairnL", "fireL", "runeL" }, big = { "ringB", "perchB" } },
		{ tall = { "prowT", "mastT", "prowT" }, low = { "oarL", "kegL", "hoardL", "ankL", "tealL" }, big = { "shipB", "ribsB" } },
		{ tall = { "shardT", "pillT", "shardT" }, low = { "shardL", "shard2L", "hoofL", "iceL", "shardL" }, big = { "bridgeB", "hornB" } },
		{ tall = { "rootT", "stumpT", "rootT" }, low = { "emberL", "rootL", "coalL", "eggL", "rootL" }, big = { "knotB", "spanB" } },
	},
	cliffs = { "cliffR", "cliffS" },
	ledge = "ledgeR",
	lamp = "lampR",
	far = { "farpeak", "farroot", "farpeak", "farspear" },
	small = 20,
	flat = {
		"shieldL", "tealL", "helmL", "arrowL", "runeL", "rune2L", "cairnL", "fireL", "oarL", "kegL", "hoardL", "ankL", "shardL", "shard2L", "hoofL", "iceL",
		"emberL", "rootL", "coalL", "eggL", "farpeak", "farroot", "farspear", "worldtree", "cliffR", "cliffS",
	},
	stairs = "stairs",
	behind = { seg = "worldtree", back = 270, up = -1, scale = 1.8 },
	gate = { asset = "RagnaGate", lit = rgb(255, 150, 60) },
	mood = { sky = "paper", ambient = rgb(150, 156, 166), outdoor = rgb(146, 154, 166), air = rgb(9, 46, 56), decay = rgb(255, 112, 44), haze = 2.9, density = 0.3, clock = 17.6, brightness = 1.6 },
}
