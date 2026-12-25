-- nice -n 19 tools/bin/luau tools/sim_economy.luau            the regions that are open today
-- nice -n 19 tools/bin/luau tools/sim_economy.luau -a new     with the new regions of shared/NewRegions opened
-- Whole runs from a new player to the last open boss, using the real Config, Rules and Session. Each region is timed
-- from the boss before it to its own, and reported on its own.
-- With "-a attachments" behind it: the same runs without weapon attachments and with several ways of using them.
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")
local Attachments = require("../src/shared/Attachments")

local ATTACHMENTS = table.find({ ... }, "attachments") ~= nil
local NewRegions = require("../src/shared/NewRegions")

local TODAY = #Config.regions
if table.find({ ... }, "new") then
	NewRegions.apply(Config)
end
if table.find({ ... }, "magma") then
	for id, hp in require("./proposal_magma") :: any do
		Rules.species(Config, id).hp = hp
	end
end

local RUNS = 300
local FIGHT_SECONDS = 6
local WALK_SPEED = 16
local TIME_LIMIT = 3600
local SEED = 20261224
-- the mix keeps a catch on the farm when it earns at least this many times its creature's base gold (4 = Rare)
local KEEP_AT = 4
-- how long each later region should take a normal run (mix tap), in seconds after the boss before it
local WINDOWS: { [string]: { number } } = { Desert = { 345, 450 }, Lava = { 360, 450 }, Underwater = { 360, 450 }, Heaven = { 360, 450 } }
-- what one world boss takes out of a run: the jump there, a fight alone or with friends, the soul, and the jump back
local WORLD_SECONDS = 45

-- studs of road from the spawn to each step and then the boss of the first region, as laid out in shared/Layout;
-- every later region lies REGION_LENGTH further on
local ROAD = { 113, 207, 301, 395, 489, 646 }
local REGION_LENGTH = 654

-- every creature of every region in road order, and where it stands. FIRST and BOSS are a region's ends in that list
local LADDER, AT, FIRST, BOSS = {}, {}, {}, {}
for number, region in Config.regions do
	FIRST[number] = #LADDER + 1
	for step, species in region.species do
		table.insert(LADDER, species)
		AT[#LADDER] = ROAD[step] + (number - 1) * REGION_LENGTH
	end
	table.insert(LADDER, region.boss)
	BOSS[number] = #LADDER
	AT[#LADDER] = ROAD[#ROAD] + (number - 1) * REGION_LENGTH
end

-- the weapon each later region sells
local SHOP: { [number]: string } = {}
for number, region in Config.regions do
	for _, weapon in Config.weapons do
		if weapon.region == region.id then
			SHOP[number] = weapon.id
		end
	end
end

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
			if wanted and Rules.weaponSold(Config, weapon.id, profile) and not profile.owned[weapon.id] and weapon.price < cheapest then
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

-- wanted: the attachments this player buys, the ones to fit first at the front. One at a time, once nothing else is left
local function shopAttachments(ctx, profile, wanted: { string })
	for _, id in wanted do
		if not (profile.attachments and profile.attachments.owned[id]) then
			Session.buy(ctx, profile, "attachment", id)
		end
	end
	if profile.attachments then
		local socket = 0
		for _, id in wanted do
			if profile.attachments.owned[id] and socket < Config.attachments.sockets then
				socket += 1
				assert(Session.fit(ctx, profile, profile.weapon, socket, id))
			end
		end
	end
end

local function weaponLeftToBuy(profile, weapons: { string }?): boolean
	for _, weapon in Config.weapons do
		local wanted = not weapons or table.find(weapons, weapon.id) ~= nil
		if wanted and Rules.weaponSold(Config, weapon.id, profile) and not profile.owned[weapon.id] then
			return true
		end
	end
	return false
end

-- buying equips what was just bought, so this puts the strongest owned weapon back in the hand
local function equipBest(ctx, profile)
	for _, weapon in Config.weapons do
		if profile.owned[weapon.id] then
			Session.equip(ctx, profile, weapon.id)
		end
	end
end

local function beats(profile, power: number, quality, index: number): boolean
	local kit = profile.attachments
	local hp = hpOf(index)
	if kit then
		for _, id in Attachments.sockets(Config, kit, profile.weapon) do
			local entry = Attachments.find(Config, id)
			if entry and entry.kind == "second" and Attachments.isReady(entry, kit) then
				hp *= 1 - entry.value
			end
		end
	end
	return Rules.damage(Config, power, profile.weapon, quality, kit, LADDER[index]) >= hp
end

-- A dark seal that can be lit now comes first, then the boss, then the strongest beatable anywhere behind.
local function choose(profile, power: number, quality, number: number): number
	for index = FIRST[number], BOSS[number] - 1 do
		if Rules.strikeRefusal(Config, LADDER[index], { seals = profile.seals, power = power, opened = profile.opened }) then
			break
		end
		if not profile.seals[LADDER[index]] and beats(profile, power, quality, index) then
			return index
		end
	end
	local region = Config.regions[number]
	local top = if Rules.sealsLit(Config, region.id, profile.seals) then BOSS[number] else BOSS[number] - 1
	-- too little power to be let in yet: back to what is already open
	if not Rules.regionOpen(Config, region.id, { seals = profile.seals, power = power, opened = profile.opened }) then
		top = BOSS[number - 1]
	end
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
local function retireToAdvance(ctx, profile, quality, number: number): number
	local current = choose(profile, profile.power, quality, number)
	local pool = 0
	for _, resident in profile.residents do
		pool += resident.retire
	end
	local reachable = choose(profile, profile.power + pool, quality, number)
	if reachable <= current then
		return current
	end
	while not beats(profile, profile.power, quality, reachable) do
		Session.retire(ctx, profile, worstResident(profile).id)
	end
	return choose(profile, profile.power, quality, number)
end

-- a world boss takes room like anything else, but only one of each kind lives on a farm
local function chooseWorld(profile, catch): (string, string?)
	for _, resident in profile.residents do
		if resident.species == catch.species then
			return if catch.gold > resident.gold then "farm" else "absorb", resident.id
		end
	end
	if #profile.residents < profile.slots then
		return "farm", nil
	end
	local worst = worstResident(profile)
	if catch.gold >= worst.gold * 2 then
		return "farm", worst.id
	end
	return "absorb", nil
end

-- keeps a Rare or better one when there is room, or when it earns far more than the weakest resident
local function keepGood(profile, catch): (string, string?)
	if catch.gold / Rules.species(Config, catch.species).gold < KEEP_AT then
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
end

local policies = {
	absorb = function(_profile, _catch, _number, _options): (string, string?)
		return "absorb", nil
	end,
	-- farm whenever the farm can take it or it out-earns the weakest resident
	farm = function(profile, catch, _number, _options): (string, string?)
		if #profile.residents < profile.slots then
			return "farm", nil
		end
		local worst = worstResident(profile)
		if catch.gold > worst.gold then
			return "farm", worst.id
		end
		return "absorb", nil
	end,
	-- in the first region: keep the Rare and better ones while a weapon is still to be bought, absorb everything else.
	-- later: swap the farm over to the Rare and better ones of the new region, whose giants are the better ones to own
	mix = function(profile, catch, number, options): (string, string?)
		if number == 1 then
			if not weaponLeftToBuy(profile, options.weapons) then
				return "absorb", nil
			end
		elseif options.noSwap or not table.find(Config.regions[number].species, catch.species) then
			return "absorb", nil
		end
		return keepGood(profile, catch)
	end,
}

type Options = { weapons: { string }?, noRares: boolean?, noSwap: boolean?, attachments: { string }?, world: boolean? }

local function inRegion(number: number, speciesId: string): boolean
	local region = Config.regions[number]
	return region.boss == speciesId or table.find(region.species, speciesId) ~= nil
end

local function playOnce(policyName: string, quality: string, options: Options)
	local ctx = { cfg = Config, rules = Rules, random = math.random, attachments = Attachments }
	Config.attachments.on = options.attachments ~= nil
	local profile = Session.new(ctx)
	local held = if quality == "perfect" then (Config.timing.perfectMin + Config.timing.perfectMax) / 2 else 0
	local elapsed, position = 0, 0
	local rareCount = 0
	local out = {}
	-- a boss's soul is chosen on the way into the next region, so adding a region leaves the report of the one before it
	-- as it was
	local bossSoul = nil
	local worldAt = if options.world then math.random() * Config.world.every else math.huge
	local worldCount = 0

	local function nextGap(): number
		return Config.rare.minEvery + math.random() * (Config.rare.maxEvery - Config.rare.minEvery)
	end

	local function pass(seconds: number)
		Session.accrue(ctx, profile, seconds)
		elapsed += seconds
	end

	for number, region in Config.regions do
		local first, boss = FIRST[number], BOSS[number]
		local began = elapsed
		if bossSoul then
			local mode, replaceId = policies[policyName](profile, bossSoul, number - 1, options)
			assert(Session.choose(ctx, profile, bossSoul.id, mode, replaceId))
			bossSoul = nil
		end
		equipBest(ctx, profile)
		local arrivalPower, arrivalGold = profile.power, profile.gold
		local arrivalWins = beats(profile, profile.power, "tap", first)
		local earned, spent, fights, rares = 0, 0, 0, 0
		local reachedAt = {}
		local longest = {}
		local last, streak = nil, 0
		-- each region has its own rares. This player only goes after those of the region they are in: the others
		-- are a long walk back for a weaker creature
		local rareAt = if number == 1 then nextGap() else elapsed + math.random() * Config.rare.maxEvery
		local rare = nil
		local lastBuy = 0
		local shopAt = nil
		local unlockedAt = nil
		-- the farm at its best: the last fights before a boss are often reached by retiring all of it
		local peakRate, peakNative = 0, 0

		while not profile.seals[region.boss] and elapsed - began < TIME_LIMIT do
			if elapsed >= worldAt then
				worldAt += Config.world.every
				worldCount += 1
				local bosses = Config.world.bosses
				pass(WORLD_SECONDS)
				position = AT[boss]
				local catch = Session.earnWorld(ctx, profile, bosses[(worldCount - 1) % #bosses + 1].id)
				local mode, replaceId = chooseWorld(profile, catch)
				assert(Session.choose(ctx, profile, catch.id, mode, replaceId))
			end
			local goldBefore = profile.gold
			shop(ctx, profile, policyName ~= "absorb", options.weapons)
			equipBest(ctx, profile)
			if options.attachments then
				shopAttachments(ctx, profile, options.attachments)
			end
			if profile.gold < goldBefore then
				spent += goldBefore - profile.gold
				lastBuy = elapsed - began
			end
			if not shopAt and SHOP[number] and profile.owned[SHOP[number]] then
				shopAt = elapsed - began
			end
			if not unlockedAt and Rules.regionOpen(Config, region.id, profile) then
				unlockedAt = elapsed - began
			end
			goldBefore = profile.gold

			local target = retireToAdvance(ctx, profile, quality, number)
			for index = first + 1, math.min(target, boss) do
				reachedAt[index] = reachedAt[index] or elapsed - began
			end

			if not options.noRares and elapsed >= rareAt then
				rareCount += 1
				rare = Rules.rollRare(Config, region.id, math.random, 50, 20)
				rare.id = `rare{rareCount}`
				rare.expiresAt = rareAt + Config.rare.life
				rare.beatenBy = {}
				rareAt += nextGap()
			end

			local attempt = nil
			local open = Rules.regionOpen(Config, region.id, profile)
			if rare and open and target ~= boss and beats(profile, profile.power, quality, first + rare.step - 1) then
				local index = first + rare.step - 1
				local walk = math.abs(AT[index] - position) / WALK_SPEED
				if elapsed + walk < rare.expiresAt then
					target = index
					attempt = { id = rare.id, rare = rare, now = elapsed + walk, player = 1 }
				end
			end

			pass(math.abs(AT[target] - position) / WALK_SPEED)
			position = AT[target]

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

			if profile.seals[region.boss] then
				bossSoul = result.catch
			else
				local mode, replaceId = policies[policyName](profile, result.catch, number, options)
				assert(Session.choose(ctx, profile, result.catch.id, mode, replaceId))
			end
			local native = 0
			for _, resident in profile.residents do
				if inRegion(number, resident.species) then
					native += 1
				end
			end
			peakRate = math.max(peakRate, Rules.farmGold(profile.residents))
			peakNative = math.max(peakNative, native)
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
		local stats: any = {
			time = elapsed - began,
			finished = if profile.seals[region.boss] then 1 else 0,
			earned = earned,
			spent = spent,
			fights = fights,
			rares = rares,
			weapons = weapons,
			slots = profile.slots,
			worst = worst,
			arrivalPower = arrivalPower,
			arrivalGold = arrivalGold,
			arrivalWins = if arrivalWins then 1 else 0,
			endPower = profile.power,
			endGold = profile.gold,
			lastBuy = lastBuy,
			shopAt = shopAt or TIME_LIMIT,
			shopShare = (shopAt or elapsed - began) / (elapsed - began),
			unlockedAt = unlockedAt or TIME_LIMIT,
			peakRate = peakRate,
			peakNative = peakNative,
		}
		for index = first + 1, boss do
			stats[`at{index}`] = reachedAt[index] or elapsed - began
		end
		for index = first, boss do
			stats[`streak{index}`] = longest[LADDER[index]] or 0
		end
		out[number] = stats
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

-- results[strategy][region number] = the runs' numbers for that region
local function many(policyName: string, quality: string, options: Options?)
	local regions = {}
	for number in Config.regions do
		regions[number] = {}
	end
	for run = 1, RUNS do
		-- seeded run by run, so that tuning a later region does not reshuffle the earlier ones
		math.randomseed(SEED + run * 7919)
		for number, stats in playOnce(policyName, quality, options or {}) do
			table.insert(regions[number], stats)
		end
	end
	return regions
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
	{ "mix tap, keeps farm", "mix", "tap", { noSwap = true } },
	{ "mix tap, world bosses", "mix", "tap", { world = true } },
	{ "mix perfect, world", "mix", "perfect", { world = true } },
}
if #Config.regions > TODAY then
	local old = {}
	for _, weapon in Config.weapons do
		local number = nil
		for index, region in Config.regions do
			if region.id == weapon.region then
				number = index
			end
		end
		if weapon.price and (not number or number <= TODAY) then
			table.insert(old, weapon.id)
		end
	end
	table.insert(strategies, { "mix tap, skips new shop", "mix", "tap", { weapons = old } })
end

if ATTACHMENTS then
	strategies = {
		{ "mix tap", "mix", "tap" },
		{ "tap, horn+pearl", "mix", "tap", { attachments = { "DragonPearl", "OniHorn" } } },
		{ "tap, mask+pearl", "mix", "tap", { attachments = { "DemonMask", "DragonPearl", "OniHorn" } } },
		{ "tap, feather+horn", "mix", "tap", { attachments = { "PhoenixFeather", "OniHorn" } } },
		{ "tap, toad+cat", "mix", "tap", { attachments = { "GoldToad", "LuckyCat" } } },
		{ "tap, cheapest first", "mix", "tap", { attachments = { "GoldToad", "OniHorn", "PhoenixFeather", "CraneMirror", "LuckyCat", "ThunderDrum", "DemonMask", "DragonPearl" } } },
		{ "mix perfect", "mix", "perfect" },
		{ "perfect, horn+mirror", "mix", "perfect", { attachments = { "OniHorn", "CraneMirror" } } },
		{ "perfect, pearl+mirror", "mix", "perfect", { attachments = { "DragonPearl", "CraneMirror", "OniHorn" } } },
		{ "perfect, drum+mirror", "mix", "perfect", { attachments = { "ThunderDrum", "CraneMirror", "OniHorn" } } },
		{ "farm tap", "farm", "tap" },
	} :: any
end

local results = {}
for _, strategy in strategies do
	results[strategy[1] :: any] = many(strategy[2] :: any, strategy[3] :: any, strategy[4] :: any)
end

local number = 1

local function median(name: string, key: string): number
	return percentile(results[name][number], key, 0.5)
end

local function share(name: string, key: string): number
	local total = 0
	for _, run in results[name][number] do
		total += run[key]
	end
	return math.floor(total / RUNS * 100 + 0.5)
end

local function check(label: string, pass: boolean)
	print(`{if pass then "PASS" else "FAIL"}  {label}`)
end

local function report()
	local region = Config.regions[number]
	local bossName = Rules.species(Config, region.boss).name
	print(`==== {region.id} ====`)
	print(`strategy                 {bossName} p10  median    p90  fights  rares  gold med  weapons  slots  streak med  p90`)
	for _, strategy in strategies do
		local runs = results[strategy[1] :: any][number]
		print(string.format(
			`%-23s  %{#bossName + 4}s  %6s  %5s  %6d  %5d  %8d  %7d  %5d  %10d  %3d`,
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
		local runs = results[name][number]
		local parts = {}
		for index = FIRST[number], BOSS[number] do
			local from = if index == FIRST[number] then "0:00" else clock(percentile(runs, `at{index}`, 0.5))
			table.insert(
				parts,
				`{LADDER[index]} {percentile(runs, `streak{index}`, 0.5)}/{percentile(runs, `streak{index}`, 0.9)} from {from}`
			)
		end
		print(`  {name}: {table.concat(parts, "; ")}`)
	end
	print("")
end

local function shortestAfterFirst(name: string): number
	local shortest = math.huge
	for index = FIRST[number] + 1, BOSS[number] - 1 do
		shortest = math.min(shortest, median(name, `streak{index}`))
	end
	return shortest
end

local function everyoneFinishes()
	for _, strategy in strategies do
		if share(strategy[1] :: any, "finished") < 100 then
			check(`{strategy[1] :: any}: every run reaches the boss within an hour`, false)
		end
	end
end

local function commonChecks()
	for _, name in { "mix tap", "mix perfect" } do
		check(`at most 12 in a row on one creature ({name}, median {median(name, "worst")})`, median(name, "worst") <= 12)
		local shortest = shortestAfterFirst(name)
		check(`no creature after the first is over in under 4 fights ({name}, shortest {shortest})`, shortest >= 4)
	end
	everyoneFinishes()
end

local function bossIsBiggestJump(): boolean
	local biggest = true
	local top = BOSS[number]
	for index = FIRST[number] + 1, top - 1 do
		biggest = biggest
			and hpOf(top) / hpOf(top - 1) > hpOf(index) / hpOf(index - 1)
			and hpOf(top) - hpOf(top - 1) > hpOf(index) - hpOf(index - 1)
	end
	return biggest
end

local function rising(from: number, to: number): boolean
	local all = true
	for index = from + 1, to do
		local low, high = Rules.species(Config, LADDER[index - 1]), Rules.species(Config, LADDER[index])
		all = all and high.hp > low.hp and high.absorb > low.absorb and high.gold > low.gold
	end
	return all
end

print(`{RUNS} runs per strategy, {FIGHT_SECONDS} s per fight plus walking, seed {SEED}. Shop total: {shopTotal()} gold.`)
print("Every run goes on from one region into the next with the same power, gold, farm and weapons.")
print("")

if ATTACHMENTS then
	for region in Config.regions do
		number = region
		print(`==== {Config.regions[number].id} ====`)
		for _, strategy in strategies do
			local name = strategy[1] :: any
			print(string.format(
				"%-22s boss %5s (p10 %5s, p90 %5s)  %3d fights  earned %8d  spent %7d  left %8d",
				name,
				clock(median(name, "time")),
				clock(percentile(results[name][number], "time", 0.1)),
				clock(percentile(results[name][number], "time", 0.9)),
				median(name, "fights"),
				median(name, "earned"),
				median(name, "spent"),
				median(name, "endGold")
			))
		end
	end
	return
end

report()
check("the first hit on a Jelly Spirit wins", Rules.damage(Config, Config.start.power, Config.start.weapon, "tap") >= hpOf(1))
local mix = median("mix tap", "time")
local perfect = median("mix perfect", "time")
check(`Forest King at 6:30-7:30 (mix tap, median {clock(mix)})`, mix >= 390 and mix <= 450)
check(
	`perfect hits are clearly faster but do not skip the road (mix perfect {clock(perfect)})`,
	perfect <= mix * 0.85 and perfect >= 285
)
commonChecks()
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
check("hp, absorb and gold all rise along the road", rising(FIRST[1], BOSS[1]))
check("the boss is the biggest jump in hp", bossIsBiggestJump())

for later = 2, #Config.regions do
	number = later
	print("")
	report()

	local region = Config.regions[number]
	local bossName = Rules.species(Config, region.boss).name
	local firstName = Rules.species(Config, LADDER[FIRST[number]]).name
	local arrival = median("mix tap", "arrivalPower")
	check(
		`the first {firstName} is beatable with a tap on arrival (median power {arrival}, {share("mix tap", "arrivalWins")}% of runs)`,
		share("mix tap", "arrivalWins") >= 50
	)
	local time = median("mix tap", "time")
	local fast = median("mix perfect", "time")
	local window = WINDOWS[region.id]
	check(
		`{bossName} {clock(window[1])}-{clock(window[2])} after the boss before (mix tap, median {clock(time)})`,
		time >= window[1] and time <= window[2]
	)
	check(`perfect hits are clearly faster (mix perfect {clock(fast)})`, fast <= time * 0.85)
	commonChecks()
	for _, name in { "absorb tap", "farm tap" } do
		local other = median(name, "time")
		check(`{name} is not hopeless ({clock(other)})`, other < time * 1.6)
	end
	check(
		"hp, absorb and gold all rise along the road, from the boss before onwards",
		rising(BOSS[number - 1], BOSS[number])
	)
	check("the boss is the biggest jump in hp", bossIsBiggestJump())

	local bestBefore = 0
	for index = 1, BOSS[number - 1] do
		bestBefore = math.max(bestBefore, Rules.species(Config, LADDER[index]).gold)
	end
	local worstHere = Rules.species(Config, LADDER[FIRST[number]]).gold
	check(
		`farming the new creatures beats keeping the old ones (a Normal {firstName} {worstHere} gold/s, best before {bestBefore})`,
		worstHere > bestBefore
	)

	local shopWeapon = SHOP[number]
	if shopWeapon then
		local share50 = median("mix tap", "shopShare")
		print(
			`      {shopWeapon} is bought at {clock(median("mix tap", "shopAt"))} (mix tap), {clock(median("mix perfect", "shopAt"))} (mix perfect), `
				.. `{clock(median("farm tap", "shopAt"))} (farm tap)`
		)
		if number > TODAY then
			check(`{shopWeapon} is bought around the middle ({math.floor(share50 * 100 + 0.5)}% of the way)`, share50 >= 0.35 and share50 <= 0.65)
			local without = median("mix tap, skips new shop", "time")
			check(`{shopWeapon} is worth buying ({clock(without)} without)`, without >= time * 1.1)
		end
	end
	local withWorld = median("mix tap, world bosses", "time")
	check(
		`world bosses do not break the pace ({clock(withWorld)} with their {WORLD_SECONDS} s each)`,
		withWorld >= time * 0.85 and withWorld <= time * 1.2
	)
	print(
		`      let in {clock(median("mix tap", "unlockedAt"))} after the boss before (mix tap; p90 {clock(percentile(results["mix tap"][number], "unlockedAt", 0.9))}), `
			.. `{clock(median("mix perfect", "unlockedAt"))} (mix perfect), {clock(median("mix perfect, world", "unlockedAt"))} (mix perfect, world), `
			.. `{clock(median("absorb tap", "unlockedAt"))} (absorb tap), {clock(median("farm tap", "unlockedAt"))} (farm tap)`
	)
	if number > TODAY then
		local absorbs, farms = median("absorb tap", "time"), median("farm tap", "time")
		check(
			`absorbing and farming are about equally good ({clock(absorbs)} and {clock(farms)})`,
			math.max(absorbs, farms) <= math.min(absorbs, farms) * 1.15
		)
	end

	local left = {}
	for slots = median("mix tap", "slots"), Config.maxSlots - 1 do
		table.insert(left, Rules.slotPrice(Config, slots))
	end
	local unbought = 0
	for _, price in left do
		unbought += price
	end
	print("")
	print(
		`Gold has no other use than weapons and slots. A normal run (mix tap) ends the region `
			.. `with {math.floor(median("mix tap", "endGold"))} gold it cannot spend ({unbought} of slots still unbought).`
	)
	print("Gold and farm (medians):")
	for _, name in { "mix tap", "mix perfect", "absorb tap", "farm tap", "mix tap, keeps farm", "mix tap, world bosses" } do
		print(
			`  {name}: arrives with {math.floor(median(name, "arrivalGold"))}, earns {math.floor(median(name, "earned"))}, `
				.. `spends {median(name, "spent")} (last buy {clock(median(name, "lastBuy"))}), ends with {math.floor(median(name, "endGold"))}; `
				.. `{median(name, "slots")} slots; farm at its best {median(name, "peakRate")} gold/s with {median(name, "peakNative")} from here; `
				.. `power {median(name, "arrivalPower")} -> {median(name, "endPower")}`
		)
	end
end
