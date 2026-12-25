--!strict
-- Our own sounds, one line per moment. 0 = not uploaded: that moment then keeps the Roblox sound it has today, or stays
-- silent if it has none. The files are assets/audio/sfx/<moment>.ogg, built by assets/audio/sfx.py. After uploading one,
-- put the number of its asset id here; nothing else has to change. Loudness and pitch are in the dev settings ("Sounds").
local SoundBank = {}

SoundBank.ids = {
	-- strikes: wind-up, swing and hit of each weapon
	strikes = {
		jade_windup = 0, jade_swing = 0, jade_impact = 0,
		spear_windup = 0, spear_swing = 0, spear_impact = 0,
		hammer_windup = 0, hammer_swing = 0, hammer_fall = 0, hammer_impact = 0,
		staff_windup = 0, staff_swing = 0, staff_impact = 0,
		ring_windup = 0, ring_swing = 0, ring_close = 0, ring_impact = 0,
		scythe_windup = 0, scythe_swing = 0, scythe_harvest = 0, scythe_bite = 0, scythe_impact = 0,
		sickle_windup = 0, sickle_swing = 0, sickle_catch = 0, sickle_pull = 0, sickle_impact = 0,
		maw_windup = 0, maw_swing = 0, maw_rise = 0, maw_impact = 0,
		hit_good = 0, hit_perfect = 0,
		too_weak = 0,
		trident_windup = 0, trident_swing = 0, trident_impact = 0,
		anchor_windup = 0, anchor_swing = 0, anchor_impact = 0,
		fan_windup = 0, fan_swing = 0, fan_impact = 0,
		bow_windup = 0, bow_swing = 0, bow_impact = 0,
	},
	-- opening a soul, absorbing it, sending it to the farm
	soul = {
		soul_dive = 0, soul_squeeze = 0, tap_1 = 0, tap_2 = 0, tap_3 = 0, tap_4 = 0, tap_5 = 0, tap_6 = 0,
		tap_7 = 0, soul_leak = 0, soul_open = 0, soul_open_rare = 0, soul_reveal = 0, soul_grow = 0,
		soul_fold = 0, absorb_pour = 0, absorb_drop = 0, absorb_done = 0, farm_fall = 0, farm_land = 0,
	},
	-- buttons, gold, power
	menu = {
		click = 0, press = 0, deny = 0, bar_good = 0, bar_perfect = 0, coin = 0, coins = 0, buy = 0, equip = 0,
		tick = 0, appear = 0, bar_fill = 0, ready = 0, seal = 0, welcome = 0, reward = 0,
	},
	-- gates, spawns, world bosses, steps
	world = {
		gate_open = 0, gate_dissolve = 0, rare_spawn = 0, boss_bell = 0, thunder = 0, boss_rise = 0,
		boss_land = 0, boss_flame = 0, boss_hit = 0, boss_hit_perfect = 0, boss_dying = 0, boss_fall = 0,
		boss_leave = 0, step_small = 0, step_big = 0, step_giant = 0, travel = 0, gate_water = 0,
		gate_heaven = 0, phoenix_cry = 0, thunder_drum = 0,
	},
} :: { [string]: { [string]: number } }

-- What a weapon's moments begin with. A weapon that is missing here simply has no sounds of its own.
SoundBank.weapon = {
	JadeSaber = "jade", SunSpear = "spear", ThunderHammer = "hammer", JinguBang = "staff", StormRing = "ring", DragonScythe = "scythe",
	ScarabSickle = "sickle", Dragonmaw = "maw", TideTrident = "trident", AbyssAnchor = "anchor", CloudFan = "fan", StarBow = "bow",
} :: { [string]: string }

return SoundBank
