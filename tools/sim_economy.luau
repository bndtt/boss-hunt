-- nice -n 19 tools/bin/luau tools/sim_economy.luau
-- Whole runs from a new player to the first Forest King win, using the real Config, Rules and Session.
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")

local RUNS = 300
local FIGHT_SECONDS = 6
local WALK_SPEED = 16
local TIME_LIMIT = 3600
local SEED = 20261224
-- the mix keeps a catch on the farm when it earns at least this many times its creature's base gold (4 = Rare)
local KEEP_AT = 4

local REGION = Config.regions[1]
-- studs of road from the spawn to each step and then the boss, as laid out in shared/Layout
local ROAD = { 113, 207, 301, 395, 489, 646 }

local LADDER = table.clone(REGION.species)
table.insert(LADDER, REGION.boss)

local function hpOf(index: number): number
	return Rules.species(Config, LADDER[index]).hp
end

local function shopTotal(): number
	local total = 0
	for _, weapon in Config.weapons do
		total += weapon.price or 0
	end
	for _, price in Config.slotPrices do
		total += price
	end
	return total
end

-- Cheapest affordable item first. Slots are useless to a player who never farms.
-- weapons: nil buys all of them, a list only those
local function shop(ctx, profile, wantsSlots: boolean, weapons: { string }?)
	while true do
		local kind, id, cheapest = nil, nil, math.huge
		for _, weapon in Config.weapons do
			local wanted = not weapons or table.find(weapons, weapon.id) ~= nil
			if wanted and weapon.price and not profile.owned[weapon.id] and weapon.price < cheapest then
				kind, id, cheapest = "weapon", weapon.id, weapon.price
			end
		end
		local slot = if wantsSlots then Rules.slotPrice(Config, profile.slots) else nil
		if slot and slot < cheapest then
			kind, id, cheapest = "slot", nil, slot
		end
		if not kind or Rules.spendable(profile.gold) < cheapest then
			return
		end
		Session.buy(ctx, profile, kind, id)
	end
end

local function weaponLeftToBuy(profile, weapons: { string }?): boolean
	for _, weapon in Config.weapons do
		local wanted = not weapons or table.find(weapons, weapon.id) ~= nil
		if wanted and weapon.price and not profile.owned[weapon.id] then
			return true
		end
	end
	return false
end

local function beats(profile, power: number, quality, index: number): boolean
	return Rules.damage(Config, power, profile.weapon, quality) >= hpOf(index)
end

-- A dark seal that can be lit now comes first, then the boss, then the strongest beatable.
local function choose(profile, power: number, quality): number
	for index, species in REGION.species do
		if not profile.seals[species] and beats(profile, power, quality, index) then
			return index
		end
	end
	local top = if Rules.sealsLit(Config, REGION.id, profile.seals) then #LADDER else #LADDER - 1
	for index = top, 1, -1 do
		if beats(profile, power, quality, index) then
			return index
		end
	end
	return 1
end

local function worstResident(profile)
	local worst = nil
	for _, resident in profile.residents do
		if not worst or resident.gold < worst.gold then
			worst = resident
		end
	end
	return worst
end

-- Retires the lowest earners only when that unlocks a stronger creature right now.
local function retireToAdvance(ctx, profile, quality): number
	local current = choose(profile, profile.power, quality)
	local pool = 0
	for _, resident in profile.residents do
		pool += resident.retire
	end
	local reachable = choose(profile, profile.power + pool, quality)
	if reachable <= current then
		return current
	end
	while not beats(profile, profile.power, quality, reachable) do
		Session.retire(ctx, profile, worstResident(profile).id)
	end
	return choose(profile, profile.power, quality)
end

local policies = {
	absorb = function(_profile, _catch, _weapons): (string, string?)
		return "absorb", nil
	end,
	-- farm whenever the farm can take it or it out-earns the weakest resident
	farm = function(profile, catch, _weapons): (string, string?)
		if #profile.residents < profile.slots then
			return "farm", nil
		end
		local worst = worstResident(profile)
		if catch.gold > worst.gold then
			return "farm", worst.id
		end
		return "absorb", nil
	end,
	-- keep the Rare and better ones while a weapon is still to be bought, absorb everything else
	mix = function(profile, catch, weapons): (string, string?)
		if not weaponLeftToBuy(profile, weapons) or catch.gold / Rules.species(Config, catch.species).gold < KEEP_AT then
			return "absorb", nil
		end
		if #profile.residents < profile.slots then
			return "farm", nil
		end
		local worst = worstResident(profile)
		if catch.gold >= worst.gold * 2 then
			return "farm", worst.id
		end
		return "absorb", nil
	end,
}

type Options = { weapons: { string }?, noRares: boolean? }

local function playOnce(policyName: string, quality: string, options: Options)
	local ctx = { cfg = Config, rules = Rules, random = math.random }
	local profile = Session.new(ctx)
	local held = if quality == "perfect" then (Config.timing.perfectMin + Config.timing.perfectMax) / 2 else 0
	local elapsed, earned, position = 0, 0, 0
	local fights, rares = 0, 0
	local reachedAt = {}
	local longest = {}
	local last, streak = nil, 0

	local function nextGap(): number
		return Config.rare.minEvery + math.random() * (Config.rare.maxEvery - Config.rare.minEvery)
	end
	local rareAt = nextGap()
	local rare = nil
	local rareCount = 0

	local function pass(seconds: number)
		Session.accrue(ctx, profile, seconds)
		elapsed += seconds
	end

	while not profile.kingBeaten and elapsed < TIME_LIMIT do
		local goldBefore = profile.gold
		shop(ctx, profile, policyName ~= "absorb", options.weapons)
		-- buying equips what was just bought, so put the strongest owned weapon back in the hand
		for _, weapon in Config.weapons do
			if profile.owned[weapon.id] then
				Session.equip(ctx, profile, weapon.id)
			end
		end
		goldBefore = profile.gold

		local target = retireToAdvance(ctx, profile, quality)
		for index = 2, target do
			reachedAt[index] = reachedAt[index] or elapsed
		end

		if not options.noRares and elapsed >= rareAt then
			rareCount += 1
			rare = Rules.rollRare(Config, math.random, 50, 20)
			rare.id = `rare{rareCount}`
			rare.expiresAt = rareAt + Config.rare.life
			rareAt += nextGap()
		end

		local attempt = nil
		if rare and target ~= #LADDER and beats(profile, profile.power, quality, rare.step) then
			local walk = math.abs(ROAD[rare.step] - position) / WALK_SPEED
			if elapsed + walk < rare.expiresAt then
				target = rare.step
				attempt = { id = rare.id, rare = rare, now = elapsed + walk }
			end
		end

		pass(math.abs(ROAD[target] - position) / WALK_SPEED)
		position = ROAD[target]

		local ok, result = Session.strike(ctx, profile, LADDER[target], held, attempt)
		assert(ok and result.win, "the simulation only picks fights it can win")
		pass(FIGHT_SECONDS)
		fights += 1
		if attempt then
			rares += 1
			rare = nil
		end

		local species = LADDER[target]
		streak = if species == last then streak + 1 else 1
		last = species
		longest[species] = math.max(longest[species] or 0, streak)

		if not profile.kingBeaten then
			local mode, replaceId = policies[policyName](profile, result.catch, options.weapons)
			assert(Session.choose(ctx, profile, result.catch.id, mode, replaceId))
		end
		earned += profile.gold - goldBefore
	end

	local weapons = 0
	for _, weapon in Config.weapons do
		if weapon.price and weapon.price > 0 and profile.owned[weapon.id] then
			weapons += 1
		end
	end
	local worst = 0
	for _, count in longest do
		worst = math.max(worst, count)
	end
	local out: any = {
		time = elapsed,
		earned = earned,
		fights = fights,
		rares = rares,
		weapons = weapons,
		slots = profile.slots,
		worst = worst,
	}
	for index = 2, #LADDER do
		out[`at{index}`] = reachedAt[index] or elapsed
	end
	for index, species in LADDER do
		out[`streak{index}`] = longest[species] or 0
	end
	return out
end

local function percentile(runs, key: string, fraction: number): number
	local values = {}
	for _, run in runs do
		table.insert(values, run[key])
	end
	table.sort(values)
	return values[math.max(1, math.ceil(fraction * #values))]
end

local function many(policyName: string, quality: string, options: Options?)
	math.randomseed(SEED)
	local runs = {}
	for _ = 1, RUNS do
		table.insert(runs, playOnce(policyName, quality, options or {}))
	end
	return runs
end

local function clock(seconds: number): string
	return string.format("%d:%02d", seconds // 60, seconds % 60)
end

-- each strategy plays the same seeded runs
local strategies = {
	{ "mix tap", "mix", "tap" },
	{ "mix perfect", "mix", "perfect" },
	{ "absorb tap", "absorb", "tap" },
	{ "farm tap", "farm", "tap" },
	{ "mix tap, no shop", "mix", "tap", { weapons = {} } },
	{ "mix tap, Spear only", "mix", "tap", { weapons = { "SunSpear" } } },
	{ "mix tap, Hammer only", "mix", "tap", { weapons = { "ThunderHammer" } } },
	{ "mix tap, no rares", "mix", "tap", { noRares = true } },
}

print(`{RUNS} runs per strategy, {FIGHT_SECONDS} s per fight plus walking, seed {SEED}. Shop total: {shopTotal()} gold.`)
print("")
print("strategy               King p10  median    p90  fights  rares  gold med  weapons  slots  streak med  p90")
local results = {}
for _, strategy in strategies do
	local runs = many(strategy[2] :: any, strategy[3] :: any, strategy[4] :: any)
	results[strategy[1] :: any] = runs
	print(string.format(
		"%-21s  %8s  %6s  %5s  %6d  %5d  %8d  %7d  %5d  %10d  %3d",
		strategy[1] :: any,
		clock(percentile(runs, "time", 0.1)),
		clock(percentile(runs, "time", 0.5)),
		clock(percentile(runs, "time", 0.9)),
		percentile(runs, "fights", 0.5),
		percentile(runs, "rares", 0.5),
		percentile(runs, "earned", 0.5),
		percentile(runs, "weapons", 0.5),
		percentile(runs, "slots", 0.5),
		percentile(runs, "worst", 0.5),
		percentile(runs, "worst", 0.9)
	))
end

print("")
print("Longest run of fights against one creature (median / p90), and when it first becomes beatable:")
for _, name in { "mix tap", "mix perfect" } do
	local runs = results[name]
	local parts = {}
	for index, species in LADDER do
		local from = if index == 1 then "0:00" else clock(percentile(runs, `at{index}`, 0.5))
		table.insert(parts, `{species} {percentile(runs, `streak{index}`, 0.5)}/{percentile(runs, `streak{index}`, 0.9)} from {from}`)
	end
	print(`  {name}: {table.concat(parts, "; ")}`)
end
print("")

local function median(name: string, key: string): number
	return percentile(results[name], key, 0.5)
end
local function check(label: string, pass: boolean)
	print(`{if pass then "PASS" else "FAIL"}  {label}`)
end

check("the first hit on a Jelly Spirit wins", Rules.damage(Config, Config.start.power, Config.start.weapon, "tap") >= hpOf(1))
local mix = median("mix tap", "time")
local perfect = median("mix perfect", "time")
check(`Forest King at 6:30-7:30 (mix tap, median {clock(mix)})`, mix >= 390 and mix <= 450)
check(
	`perfect hits are clearly faster but do not skip the road (mix perfect {clock(perfect)})`,
	perfect <= mix * 0.85 and perfect >= 285
)
for _, name in { "mix tap", "mix perfect" } do
	check(`at most 12 in a row on one creature ({name}, median {median(name, "worst")})`, median(name, "worst") <= 12)
	local shortest = math.huge
	for index = 2, #REGION.species do
		shortest = math.min(shortest, median(name, `streak{index}`))
	end
	check(`no creature after the first is over in under 4 fights ({name}, shortest {shortest})`, shortest >= 4)
end
check(`weapons matter (no shop {clock(median("mix tap, no shop", "time"))})`, median("mix tap, no shop", "time") >= mix * 1.2)
check(
	`both weapons are bought in a normal run (median {median("mix tap", "weapons")} tap, {median("mix perfect", "weapons")} perfect)`,
	median("mix tap", "weapons") == 2 and median("mix perfect", "weapons") == 2
)
check(
	`Hammer can be bought without the Spear (Hammer only {clock(median("mix tap, Hammer only", "time"))})`,
	median("mix tap, Hammer only", "time") <= median("mix tap, no shop", "time")
)
for _, name in { "absorb tap", "farm tap" } do
	local time = median(name, "time")
	check(`{name} is slower than mixing but not hopeless ({clock(time)})`, time > mix and time < mix * 1.6)
end

local rising, biggestJump = true, true
for index = 2, #LADDER do
	local low, high = Rules.species(Config, LADDER[index - 1]), Rules.species(Config, LADDER[index])
	rising = rising and high.hp > low.hp and high.absorb > low.absorb and high.gold > low.gold
	if index < #LADDER then
		biggestJump = biggestJump
			and hpOf(#LADDER) / hpOf(#LADDER - 1) > high.hp / low.hp
			and hpOf(#LADDER) - hpOf(#LADDER - 1) > high.hp - low.hp
	end
end
check("hp, absorb and gold all rise along the road", rising)
check("the boss is the biggest jump in hp", biggestJump)
