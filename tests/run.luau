-- tools/bin/luau tests/run.luau
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")

local passed, failed = 0, 0

local function test(name: string, body: () -> ())
	local ok, problem = pcall(body)
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {name}: {problem}`)
	end
end

local function equal(actual: any, expected: any, label: string?)
	if actual ~= expected then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

local function near(actual: number, expected: number, label: string?)
	if math.abs(actual - expected) > 1e-6 then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

-- Returns the given rolls in order, then zeros (Normal rarity, Normal size).
local function rolls(...: number): () -> number
	local queue = { ... }
	return function()
		return table.remove(queue, 1) or 0
	end
end

local function context(random: (() -> number)?): Session.Context
	return { cfg = Config, rules = Rules, random = random or rolls() }
end

-- Someone with these seals, and power enough for every region unless told otherwise.
local function who(seals: { [string]: boolean }, power: number?, opened: { [string]: boolean }?)
	return { seals = seals, power = power or 1e9, opened = opened or {}, weapon = "JadeSaber" }
end

local FOREST, DESERT, LAVA = Config.regions[1], Config.regions[2], Config.regions[3]

local function lightSeals(profile, region: any?)
	for _, species in (region or FOREST).species do
		profile.seals[species] = true
	end
end

-- Opens the road as far as this creature, and its gate if it is a boss.
local function win(ctx, profile, species: string)
	local region = Rules.place(Config, species)
	for _, before in Config.regions do
		if before == region then
			break
		end
		profile.seals[before.boss] = true
	end
	if species == region.boss then
		lightSeals(profile, region)
	end
	profile.power = math.max(profile.power, Rules.species(Config, species).hp)
	local ok, result = Session.strike(ctx, profile, species, 0)
	equal(ok, true, "strike ok")
	equal(result.win, true, "win")
	return result
end

local function absorbPending(ctx, profile)
	equal((Session.choose(ctx, profile, profile.pending.id, "absorb", nil)), true, "absorb")
end

local function farmPending(ctx, profile, replaceId: string?)
	equal((Session.choose(ctx, profile, profile.pending.id, "farm", replaceId)), true, "farm")
end

local function total(list): number
	local sum = 0
	for _, entry in list do
		sum += entry.chance
	end
	return sum
end

test("strike quality at every boundary", function()
	local cases = {
		{ 0, "tap" }, { 0.399, "tap" }, { 0.40, "good" }, { 0.549, "good" }, { 0.55, "perfect" },
		{ 0.65, "perfect" }, { 0.651, "good" }, { 0.80, "good" }, { 0.801, "tap" }, { 30, "tap" },
	}
	for _, case in cases do
		equal(Rules.quality(Config, case[1]), case[2], `held {case[1]}`)
	end
end)

test("held time must agree with the server clock", function()
	equal(Rules.verifiedHeld(Config, 0.6, nil), 0, "no Hold")
	equal(Rules.verifiedHeld(Config, 0.6, 0.45), 0.6, "0.15 apart")
	equal(Rules.verifiedHeld(Config, 0.6, 0.75), 0.6, "0.15 apart the other way")
	equal(Rules.verifiedHeld(Config, 0.6, 0.44), 0, "too far")
	equal(Rules.verifiedHeld(Config, 0.6, 5), 0, "held far longer")
end)

test("damage exactly equal to HP wins", function()
	equal(Rules.damage(Config, 100, "JadeSaber", "tap"), 100)
	equal(Rules.damage(Config, 100, "JadeSaber", "good"), 115)
	equal(Rules.damage(Config, 100, "JadeSaber", "perfect"), 150)
	equal(Rules.isWin(100, 100), true)
	equal(Rules.isWin(99, 100), false)
	equal(Rules.shortfall(99, 100), 1)
	equal(Rules.shortfall(150, 100), 0)

	local ctx = context()
	local profile = Session.new(ctx)
	local _, result = Session.strike(ctx, profile, "JellySpirit", 0)
	equal(result.win, true)
	equal(result.damage, result.hp)
	equal(result.shortfall, 0)
	equal(result.bonusGold, 0, "no overkill at exactly HP")
end)

test("a loss changes nothing and shows the shortfall", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local ok, result = Session.strike(ctx, profile, "MoonWolf", 0)
	equal(ok, true)
	equal(result.win, false)
	equal(result.catch, nil)
	equal(result.shortfall, result.hp - 100)
	equal(result.bonusGold, 0)
	equal(profile.pending, nil)
	equal(profile.catches, 0)
	equal(profile.power, 100)
end)

test("can-win hint", function()
	equal(Rules.hint(Config, 200, "JadeSaber", "MoonWolf"), if Rules.species(Config, "MoonWolf").hp <= 200 then "yes" else "no")
	local hp = Rules.species(Config, "ForestKing").hp
	equal(Rules.hint(Config, hp, "JadeSaber", "ForestKing"), "yes")
	equal(Rules.hint(Config, math.ceil(hp / 1.15), "JadeSaber", "ForestKing"), "good")
	equal(Rules.hint(Config, math.ceil(hp / 1.5), "JadeSaber", "ForestKing"), "perfect")
	equal(Rules.hint(Config, math.ceil(hp / 1.5) - 1, "JadeSaber", "ForestKing"), "no")
end)

test("chances sum to 100", function()
	near(total(Config.rarities), 100, "rarities")
	near(total(Config.sizes), 100, "sizes")
end)

test("rolls can be forced to every rarity and size", function()
	local edges = { 0, 0.60, 0.85, 0.95, 0.985, 0.997, 0.9995 }
	for tier, roll in edges do
		equal(Rules.rollRarity(Config, rolls(roll + 1e-9)), tier, "rarity")
	end
	equal(Rules.rollRarity(Config, rolls(0.999999)), 7)
	for tier, roll in { 0, 0.80, 0.95, 0.99 } do
		equal(Rules.rollSize(Config, rolls(roll + 1e-9)), tier, "size")
	end
end)

test("retire is exactly half of absorb, and both are whole numbers", function()
	for _, species in Config.species do
		for rarity = 1, #Config.rarities do
			for size = 1, #Config.sizes do
				local catch = Rules.makeCatch(Config, "1", species.id, rarity, size)
				equal(catch.retire * 2, catch.absorb, "half")
				equal(catch.retire % 1, 0, "whole")
				equal(catch.gold, species.gold * Config.rarities[rarity].gold * Config.sizes[size].gold, "gold")
			end
		end
	end
end)

test("a Normal catch is worth the creature's listed numbers", function()
	for _, species in Config.species do
		local catch = Rules.makeCatch(Config, "1", species.id, 1, 1)
		equal(catch.absorb, species.absorb, species.id)
		equal(catch.gold, species.gold, species.id)
	end
end)

test("choosing twice pays once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local result = win(ctx, profile, "JellySpirit")
	local before = profile.power
	equal((Session.choose(ctx, profile, result.catch.id, "absorb", nil)), true)
	equal(profile.power, before + result.catch.absorb)
	local ok, reason = Session.choose(ctx, profile, result.catch.id, "absorb", nil)
	equal(ok, false)
	equal(reason, "bad")
	equal((Session.choose(ctx, profile, result.catch.id, "farm", nil)), false)
	equal(profile.power, before + result.catch.absorb)
	equal(#profile.residents, 0)
end)

test("an old catch id cannot claim the new catch", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local first = win(ctx, profile, "JellySpirit").catch
	absorbPending(ctx, profile)
	local second = win(ctx, profile, "JellySpirit").catch
	equal(first.id ~= second.id, true)
	equal((Session.choose(ctx, profile, first.id, "absorb", nil)), false)
	equal(profile.pending.id, second.id)
end)

test("a pending catch blocks another strike", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	local ok, reason = Session.strike(ctx, profile, "JellySpirit", 0)
	equal(ok, false)
	equal(reason, "pending")
	equal(profile.catches, 1)
end)

test("a full farm needs a replacement, which pays retire once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	for _ = 1, Config.start.slots do
		win(ctx, profile, "JellySpirit")
		farmPending(ctx, profile)
	end
	equal(#profile.residents, profile.slots)
	win(ctx, profile, "JellySpirit")
	local id = profile.pending.id

	local ok, reason = Session.choose(ctx, profile, id, "farm", nil)
	equal(ok, false)
	equal(reason, "full")
	ok, reason = Session.choose(ctx, profile, id, "farm", "nobody")
	equal(ok, false)
	equal(reason, "bad")

	local old = profile.residents[2]
	local before = profile.power
	farmPending(ctx, profile, old.id)
	equal(#profile.residents, profile.slots)
	equal(profile.residents[2].id, id)
	equal(profile.power, before + old.retire)
	equal((Session.choose(ctx, profile, id, "farm", old.id)), false)
	equal((Session.retire(ctx, profile, old.id)), false, "replaced resident is gone")
	equal(profile.power, before + old.retire)
end)

test("a replacement id is ignored while there is room", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	local first = profile.residents[1].id
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile, first)
	equal(#profile.residents, 2)
end)

test("retiring twice pays once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	local resident = profile.residents[1]
	local before = profile.power
	equal((Session.retire(ctx, profile, resident.id)), true)
	equal((Session.retire(ctx, profile, resident.id)), false)
	equal(profile.power, before + resident.retire)
end)

test("buying a weapon twice charges once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local price = Rules.weaponPrice(Config, "SunSpear") :: number
	local _, reason = Session.buy(ctx, profile, "weapon", "SunSpear")
	equal(reason, "poor")
	profile.gold = price * 3
	equal((Session.buy(ctx, profile, "weapon", "SunSpear")), true)
	equal(profile.weapon, "SunSpear")
	local ok, again = Session.buy(ctx, profile, "weapon", "SunSpear")
	equal(ok, false)
	equal(again, "owned")
	equal(profile.gold, price * 2)
end)

test("slots rise in price up to the maximum", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local all = 0
	for _, price in Config.slotPrices do
		all += price
	end
	equal(#Config.slotPrices, Config.maxSlots - Config.start.slots)
	profile.gold = all
	for _ = 1, #Config.slotPrices do
		equal((Session.buy(ctx, profile, "slot", nil)), true)
	end
	local ok, reason = Session.buy(ctx, profile, "slot", nil)
	equal(ok, false)
	equal(reason, "full")
	equal(profile.slots, Config.maxSlots)
	equal(profile.gold, 0)
end)

test("the reward weapon cannot be bought, and only owned weapons equip", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.gold = 1e9
	equal((Session.buy(ctx, profile, "weapon", "JinguBang")), false)
	equal((Session.equip(ctx, profile, "JinguBang")), false)
	equal((Session.equip(ctx, profile, "SunSpear")), false)
	equal((Session.equip(ctx, profile, "JadeSaber")), true)
end)

test("bad arguments are refused", function()
	local ctx = context()
	local profile = Session.new(ctx)
	for _, held in { -1, 0 / 0, "0.6" :: any, nil :: any } do
		equal((Session.strike(ctx, profile, "JellySpirit", held)), false, "held")
	end
	equal((Session.strike(ctx, profile, "Dragon", 0)), false)
	equal((Session.strike(ctx, profile, 3, 0)), false)
	equal((Session.choose(ctx, profile, nil, "absorb", nil)), false)
	equal((Session.retire(ctx, profile, nil)), false)
	equal((Session.buy(ctx, profile, "weapon", nil)), false)
	equal((Session.buy(ctx, profile, "gems", "x")), false)
	equal((Session.equip(ctx, profile, {})), false)
	win(ctx, profile, "JellySpirit")
	equal((Session.choose(ctx, profile, profile.pending.id, "eat", nil)), false)
	equal(profile.pending ~= nil, true)
end)

test("the fifth catch is at least Epic, exactly once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local epic = Config.guarantee.rarity
	for catch = 1, 12 do
		local result = win(ctx, profile, "JellySpirit")
		equal(result.catch.rarity, if catch == Config.guarantee.catch then epic else 1, `catch {catch}`)
		absorbPending(ctx, profile)
	end
end)

test("losses do not use up the guarantee", function()
	local ctx = context()
	local profile = Session.new(ctx)
	for _ = 1, 10 do
		local _, result = Session.strike(ctx, profile, "JadeGolem", 0)
		equal(result.win, false)
	end
	for _ = 1, 4 do
		win(ctx, profile, "JellySpirit")
		absorbPending(ctx, profile)
	end
	equal(win(ctx, profile, "JellySpirit").catch.rarity, Config.guarantee.rarity)
end)

test("the guarantee never downgrades a better roll", function()
	local catch = Rules.rollCatch(Config, "5", "JellySpirit", Config.guarantee.catch, rolls(0.999999, 0))
	equal(catch.rarity, 7)
end)

test("the first Forest King win grants the Jingu Bang in the same strike, once", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local first = win(ctx, profile, "ForestKing")
	equal(first.firstKing, true)
	equal(first.reward, "JinguBang")
	equal(profile.owned.JinguBang, true)
	equal(first.weapon, "JadeSaber")
	absorbPending(ctx, profile)
	local second = win(ctx, profile, "ForestKing")
	equal(second.firstKing, false)
	equal(second.reward, nil)
end)

test("only a boss gives a first win or a reward", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local result = win(ctx, profile, "JellySpirit")
	equal(result.firstKing, false)
	equal(result.reward, nil)
end)

test("every boss gives its own weapon, once, and it is not for sale", function()
	for _, region in Config.regions do
		local ctx = context()
		local profile = Session.new(ctx)
		local result = win(ctx, profile, region.boss)
		equal(result.firstKing, true)
		equal(result.reward, region.reward)
		equal(profile.owned[region.reward], true)
		equal(Rules.weaponPrice(Config, region.reward), nil)
	end
end)

test("the smith sells a region's weapon once that region is open", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.gold = 1e9
	local ok, reason = Session.buy(ctx, profile, "weapon", "ScarabSickle")
	equal(ok, false)
	equal(reason, "sealed")
	profile.seals[FOREST.boss] = true
	profile.power = DESERT.power
	equal(Session.buy(ctx, profile, "weapon", "ScarabSickle"), true)
	equal(profile.weapon, "ScarabSickle")
	equal(select(2, Session.buy(ctx, profile, "weapon", "Dragonmaw")), "sealed")
end)

test("a boss without a reward gives no weapon and does not fail", function()
	local reward = DESERT.reward
	DESERT.reward = nil
	local ctx = context()
	local profile = Session.new(ctx)
	local result = win(ctx, profile, DESERT.boss)
	DESERT.reward = reward
	equal(result.firstKing, true, "still the first win over it")
	equal(result.reward, nil)
	equal(profile.owned[reward], nil)
end)

test("the reward weapon knows which boss gives it", function()
	equal(Rules.rewardBoss(Config, "JinguBang"), "ForestKing")
	equal(Rules.rewardBoss(Config, "SunSpear"), nil)
	for _, weapon in Config.weapons do
		if not weapon.price then
			equal(Rules.rewardBoss(Config, weapon.id) ~= nil, true, `{weapon.id} can be won`)
		end
	end
	for _, region in Config.regions do
		if region.reward then
			equal(Rules.weapon(Config, region.reward) ~= nil, true, region.reward)
		end
	end
end)

test("overkill pays bonus gold up to a cap", function()
	equal(Rules.bonusGold(Config, "MoonWolf", Rules.species(Config, "MoonWolf").hp), 0)
	local hp = Rules.species(Config, "JadeGolem").hp
	local gold = Rules.species(Config, "JadeGolem").gold
	local capped = math.floor(gold * Config.overkill.goldSeconds * Config.overkill.cap)
	equal(Rules.bonusGold(Config, "JadeGolem", hp * 100), capped)
	equal(Rules.bonusGold(Config, "JadeGolem", hp * (1 + Config.overkill.cap)), capped)
end)

test("gold accumulates the same over uneven time steps", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	profile.gold = 0
	local rate = Rules.farmGold(profile.residents)
	local elapsed = 0
	for step = 1, 5000 do
		local seconds = ({ 0.0166, 0.1, 0.0333, 1.007 })[step % 4 + 1]
		elapsed += seconds
		Session.accrue(ctx, profile, seconds)
	end
	near(profile.gold, rate * elapsed, "gold")

	profile.gold = 0
	for _ = 1, 10 do
		Session.accrue(ctx, profile, 0.1)
	end
	equal(Session.snapshot(ctx, profile).gold, math.floor(rate), "ten tenths make a whole second")
	Session.accrue(ctx, profile, -5)
	equal(Session.snapshot(ctx, profile).gold, math.floor(rate), "negative time is ignored")
end)

test("the snapshot is a copy", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	local state = Session.snapshot(ctx, profile)
	state.residents[1].retire = 1e9
	state.owned.JinguBang = true
	equal(profile.residents[1].retire < 1e9, true)
	equal(profile.owned.JinguBang, nil)
	equal(state.goldPerSec, Rules.farmGold(profile.residents))
	equal(state.seen["JellySpirit:1:1"], true)

	local tick = Session.tick(ctx, profile)
	equal(tick.partial, true)
	equal(tick.gold, state.gold)
	equal(tick.goldPerSec, state.goldPerSec)
	equal(tick.seen, nil, "the book is not sent every second")
end)

test("the Forest has five steps and a boss", function()
	equal(table.concat(FOREST.species, ","), "JellySpirit,WildBoar,MoonWolf,BambooBear,JadeGolem")
	equal(FOREST.boss, "ForestKing")
	for step, species in FOREST.species do
		local region, found = Rules.place(Config, species)
		equal(region.id, "Forest")
		equal(found, step, species)
	end
	local region, step = Rules.place(Config, "ForestKing")
	equal(region.id, "Forest")
	equal(step, nil, "boss step")
	equal((Rules.place(Config, "Dragon")), nil)
	for _, entry in Config.species do
		equal(entry.name ~= nil, true)
	end
end)

test("the Desert comes second, with five steps and a boss", function()
	equal(DESERT.id, "Desert")
	equal(table.concat(DESERT.species, ","), "Scarab,Scorpion,Cobra,JackalGuard,StoneSphinx")
	equal(DESERT.boss, "SandColossus")
	for step, species in DESERT.species do
		local region, found = Rules.place(Config, species)
		equal(region.id, "Desert")
		equal(found, step, species)
	end
end)

test("Lava comes third, with five steps and a boss; Underwater and Heaven follow it", function()
	equal(#Config.regions, 5)
	equal(Config.regions[3], LAVA)
	equal(Config.regions[4].id, "Underwater")
	equal(Config.regions[5].id, "Heaven")
	equal(LAVA.id, "Lava")
	equal(table.concat(LAVA.species, ","), "FireLizard,MagmaTurtle,LavaHound,ObsidianKnight,BullDemon")
	equal(LAVA.boss, "VolcanoDragon")
	for step, species in LAVA.species do
		local region, found = Rules.place(Config, species)
		equal(region.id, "Lava")
		equal(found, step, species)
	end
	local names = {}
	for _, species in LAVA.species do
		table.insert(names, Rules.species(Config, species).name)
	end
	table.insert(names, Rules.species(Config, LAVA.boss).name)
	equal(table.concat(names, ","), "Fire Lizard,Magma Turtle,Lava Hound,Obsidian Knight,Bull Demon,Volcano Dragon")
end)

test("every species lives in exactly one place on the road", function()
	for _, species in Config.species do
		local places = 0
		for _, region in Config.regions do
			if region.boss == species.id then
				places += 1
			end
			for _, id in region.species do
				if id == species.id then
					places += 1
				end
			end
		end
		equal(places, 1, species.id)
	end
end)

test("each step is clearly tougher and pays more than the one below, all along the road", function()
	local ladder, jump = {}, {}
	for number, region in Config.regions do
		for step, species in region.species do
			table.insert(ladder, species)
			-- the way into a region is a small step: the boss's weapon is new, the shop's not bought yet
			jump[#ladder] = if step == 1 and number > 1 and not Config.regions[number - 1].reward then 1 elseif step == 1 and number > 1 then 1.2 else 1.5
		end
		table.insert(ladder, region.boss)
		jump[#ladder] = 1.5
	end
	for index = 2, #ladder do
		local low, high = Rules.species(Config, ladder[index - 1]), Rules.species(Config, ladder[index])
		equal(high.hp > low.hp and high.hp >= low.hp * jump[index], true, `{high.id} hp`)
		equal(high.gold > low.gold, true, `{high.id} gold`)
		equal(high.absorb > low.absorb, true, `{high.id} absorb`)
	end
	equal(Rules.species(Config, FOREST.species[1]).hp <= Config.start.power, true, "first hit wins")
end)

test("a region is closed until the boss before it is beaten", function()
	equal(Rules.regionOpen(Config, "Forest", who({})), true, "the first is always open")
	equal(Rules.regionOpen(Config, "Desert", who({})), false)
	equal(Rules.regionOpen(Config, "Lava", who({})), false)
	equal(Rules.regionOpen(Config, "Abyss", who({})), false, "no such region")

	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	lightSeals(profile, FOREST)
	equal(Rules.regionOpen(Config, "Desert", profile), false, "five seals are not the boss")
	for _, species in DESERT.species do
		local ok, reason = Session.strike(ctx, profile, species, 0)
		equal(ok, false, species)
		equal(reason, "sealed", species)
	end
	lightSeals(profile, DESERT)
	local ok, reason = Session.strike(ctx, profile, DESERT.boss, 0)
	equal(ok, false)
	equal(reason, "sealed", "its own five do not open a closed region")
	equal(profile.catches, 0)

	table.clear(profile.seals)
	win(ctx, profile, FOREST.boss)
	absorbPending(ctx, profile)
	equal(Rules.regionOpen(Config, "Desert", profile), true)
	for _, species in DESERT.species do
		equal(Rules.strikeRefusal(Config, species, profile), nil, species)
	end
end)

test("the Desert boss is sealed until its own five seals are lit", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, FOREST.boss)
	absorbPending(ctx, profile)
	profile.power = 1e9
	for index = 1, #DESERT.species do
		local ok, reason = Session.strike(ctx, profile, DESERT.boss, 0)
		equal(ok, false, `with {index - 1} seals`)
		equal(reason, "sealed")
		win(ctx, profile, DESERT.species[index])
		absorbPending(ctx, profile)
	end
	equal(win(ctx, profile, DESERT.boss).firstKing, true)
end)

test("Lava is closed until the Sand Colossus is beaten", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, FOREST.boss)
	absorbPending(ctx, profile)
	profile.power = 1e9
	lightSeals(profile, DESERT)
	lightSeals(profile, LAVA)
	equal(Rules.regionOpen(Config, "Lava", profile), false, "five seals are not the boss")
	for _, species in { "FireLizard", "MagmaTurtle", "LavaHound", "ObsidianKnight", "BullDemon", "VolcanoDragon" } do
		local ok, reason = Session.strike(ctx, profile, species, 0)
		equal(ok, false, species)
		equal(reason, "sealed", species)
	end

	win(ctx, profile, DESERT.boss)
	absorbPending(ctx, profile)
	equal(Rules.regionOpen(Config, "Lava", profile), true)
	for _, species in LAVA.species do
		equal(Rules.strikeRefusal(Config, species, profile), nil, species)
	end
end)

test("the Volcano Dragon is sealed until its own five seals are lit", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, DESERT.boss)
	absorbPending(ctx, profile)
	profile.power = 1e9
	for index = 1, #LAVA.species do
		local ok, reason = Session.strike(ctx, profile, LAVA.boss, 0)
		equal(ok, false, `with {index - 1} seals`)
		equal(reason, "sealed")
		win(ctx, profile, LAVA.species[index])
		absorbPending(ctx, profile)
	end
	equal(win(ctx, profile, LAVA.boss).firstKing, true)
end)

test("Bull Demon can be struck in Lava and nowhere else", function()
	for _, region in Config.regions do
		equal(table.find(region.species, "BullDemon") ~= nil, region == LAVA, region.id)
		equal(region.boss ~= "BullDemon", true, region.id)
	end
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	local ok, reason = Session.strike(ctx, profile, "BullDemon", 0)
	equal(ok, false)
	equal(reason, "sealed")
	equal(profile.catches, 0)
	profile.seals[DESERT.boss] = true
	local struck, result = Session.strike(ctx, profile, "BullDemon", 0)
	equal(struck, true)
	equal(result.win, true)
	equal(Rules.strikeRefusal(Config, "Dragon", profile), "bad", "a creature that is nowhere")
end)

test("the first win lights a seal, a loss does not", function()
	local ctx = context()
	local profile = Session.new(ctx)
	Session.strike(ctx, profile, "MoonWolf", 0)
	equal(profile.seals.MoonWolf, nil, "after a loss")
	win(ctx, profile, "JellySpirit")
	equal(profile.seals.JellySpirit, true)
	local state = Session.snapshot(ctx, profile)
	equal(state.seals.JellySpirit, true)
	state.seals.WildBoar = true
	equal(profile.seals.WildBoar, nil, "the snapshot's seals are a copy")
end)

test("the boss is sealed until all five seals are lit", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	for index = 1, #FOREST.species do
		local ok, reason = Session.strike(ctx, profile, "ForestKing", 0)
		equal(ok, false, `with {index - 1} seals`)
		equal(reason, "sealed")
		win(ctx, profile, FOREST.species[index])
		absorbPending(ctx, profile)
	end
	equal(Rules.sealsLit(Config, "Forest", profile.seals), true)
	equal(win(ctx, profile, "ForestKing").firstKing, true)
	equal(profile.seals.ForestKing, true)
end)

test("no single creature can be skipped on the way to the boss", function()
	for _, missing in FOREST.species do
		local seals = {}
		for _, species in FOREST.species do
			seals[species] = species ~= missing or nil
		end
		equal(Rules.strikeRefusal(Config, "ForestKing", who(seals)), "sealed", missing)
		equal(Rules.strikeRefusal(Config, missing, who(seals)), nil, "the creature itself can be struck")
		equal(Rules.openGate(Config, seals), nil)
	end
end)

test("the goal is the next dark seal, then the boss, then nothing", function()
	local seals: { [string]: boolean } = {}
	equal(Rules.currentRegion(Config, seals).id, "Forest")
	-- lit out of order: the lowest dark one stays the goal
	seals.MoonWolf = true
	for _, species in { "JellySpirit", "WildBoar", "BambooBear", "JadeGolem" } do
		equal(Rules.nextGoal(Config, "Forest", seals), species)
		seals[species] = true
	end
	equal(Rules.nextGoal(Config, "Forest", seals), "ForestKing")
	equal(Rules.openGate(Config, seals), "Forest")
	seals.ForestKing = true
	equal(Rules.nextGoal(Config, "Forest", seals), nil)

	equal(Rules.currentRegion(Config, seals).id, "Desert")
	equal(Rules.openGate(Config, seals), "Forest", "the Desert gate is still shut")
	for _, species in DESERT.species do
		equal(Rules.nextGoal(Config, "Desert", seals), species)
		seals[species] = true
	end
	equal(Rules.nextGoal(Config, "Desert", seals), "SandColossus")
	equal(Rules.openGate(Config, seals), "Desert")
	seals.SandColossus = true
	equal(Rules.nextGoal(Config, "Desert", seals), nil)

	equal(Rules.currentRegion(Config, seals).id, "Lava")
	equal(Rules.openGate(Config, seals), "Desert", "the Lava gate is still shut")
	for _, species in LAVA.species do
		equal(Rules.nextGoal(Config, "Lava", seals), species)
		seals[species] = true
	end
	equal(Rules.nextGoal(Config, "Lava", seals), "VolcanoDragon")
	equal(Rules.openGate(Config, seals), "Lava")
	seals.VolcanoDragon = true
	equal(Rules.nextGoal(Config, "Lava", seals), nil)
	for number = 4, 5 do
		local region = Config.regions[number]
		equal(Rules.currentRegion(Config, seals).id, region.id)
		for _, species in region.species do
			seals[species] = true
		end
		seals[region.boss] = true
	end
	equal(Rules.currentRegion(Config, seals).id, "Heaven", "the last one stays")
end)

-- A source of numbers that covers the range evenly enough for checking the roller's limits.
local function cycle(seed: number): () -> number
	local state = seed
	return function()
		state = (state * 48271) % 2147483647
		return state / 2147483647
	end
end

test("a rare spawn is golden or giant, on a step of its region, never a boss", function()
	local random = cycle(7)
	for _, entry in Config.regions do
		local golden, giant, steps = 0, 0, {}
		for _ = 1, 4000 do
			local rare = Rules.rollRare(Config, entry.id, random, 50, 20)
			equal(rare.region, entry.id)
			local region, step = Rules.place(Config, rare.species)
			equal(region.id, entry.id)
			equal(step, rare.step)
			steps[rare.step] = true
			equal(math.abs(rare.x) <= 50 and math.abs(rare.z) <= 20, true, "inside the area")
			equal(rare.rarity >= Config.rare.minRarity or rare.size >= Config.rare.minSize, true, "rare or giant")
			if rare.rarity >= Config.rare.minRarity then
				golden += 1
			end
			if rare.size >= Config.rare.minSize then
				giant += 1
			end
		end
		equal(#steps, #entry.species, "every step comes up")
		equal(golden > 1500 and giant > 1500, true, "both kinds come up")
	end
end)

test("the rare roll covers both ends of its tables", function()
	local golden = Rules.rollRare(Config, "Forest", rolls(0, 0, 0, 0.99, 0.999999, 0), 10, 10)
	equal(golden.rarity, #Config.rarities)
	equal(golden.size, 1)
	equal(golden.step, 1)
	local giant = Rules.rollRare(Config, "Forest", rolls(0.999999, 0.5, 0.5, 0, 0, 0.999999), 10, 10)
	equal(giant.size, #Config.sizes)
	equal(giant.rarity, 1)
	equal(giant.step, #FOREST.species)
	equal(giant.x, 0)
	local lowest = Rules.rollRare(Config, "Forest", rolls(0, 0.5, 0.5, 0, 0, 0), 10, 10)
	equal(lowest.size, Config.rare.minSize)
end)

local function rareOnRoad(species: string, rarity: number, size: number)
	return { id = "rare1", species = species, rarity = rarity, size = size, expiresAt = 100, beatenBy = {} }
end

local function strikeRare(ctx, profile, species: string, rare, id: any, now: number)
	return Session.strike(ctx, profile, species, 0, { id = id, rare = rare, now = now, player = profile })
end

test("a rare win gives exactly what was announced, once per player", function()
	local ctx = context()
	local rare = rareOnRoad("JellySpirit", 3, 4)
	local profile = Session.new(ctx)
	local ok, result = strikeRare(ctx, profile, "JellySpirit", rare, "rare1", 50)
	equal(ok, true)
	equal(result.catch.rarity, 3)
	equal(result.catch.size, 4)
	equal(result.catch.gold, Rules.goldPerSecond(Config, "JellySpirit", 3, 4))
	equal(profile.seals.JellySpirit, true, "a rare lights a seal too")
	absorbPending(ctx, profile)
	local again, reason = strikeRare(ctx, profile, "JellySpirit", rare, "rare1", 50)
	equal(again, false)
	equal(reason, "gone")

	local other = Session.new(ctx)
	equal((strikeRare(ctx, other, "JellySpirit", rare, "rare1", 50)), true, "everyone gets their own")
end)

test("a rare must match and still be there", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	local rare = rareOnRoad("WildBoar", 4, 1)
	local cases = {
		{ "WildBoar", rare, "rare2", 50 },
		{ "JellySpirit", rare, "rare1", 50 },
		{ "WildBoar", nil, "rare1", 50 },
		{ "WildBoar", rare, "rare1", rare.expiresAt + Config.rare.grace + 0.1 },
		{ "WildBoar", rare, 1, 50 },
	}
	for index, case in cases do
		local ok, reason = strikeRare(ctx, profile, case[1] :: any, case[2], case[3], case[4] :: any)
		equal(ok, false, `case {index}`)
		equal(reason, "gone", `case {index}`)
	end
	equal(profile.catches, 0)
	equal((strikeRare(ctx, profile, "WildBoar", rare, "rare1", rare.expiresAt + Config.rare.grace)), true)
end)

test("losing to a rare does not use it up", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local rare = rareOnRoad("JadeGolem", 3, 1)
	local ok, result = strikeRare(ctx, profile, "JadeGolem", rare, "rare1", 1)
	equal(ok, true)
	equal(result.win, false)
	profile.power = 1e9
	ok, result = strikeRare(ctx, profile, "JadeGolem", rare, "rare1", 2)
	equal(result.win, true)
end)

test("a rare in a closed region is refused, and is still there once the region opens", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	local rare = rareOnRoad("Scarab", 3, 1)
	local ok, reason = strikeRare(ctx, profile, "Scarab", rare, "rare1", 1)
	equal(ok, false)
	equal(reason, "sealed")
	equal(profile.catches, 0)
	equal(next(rare.beatenBy), nil)
	profile.seals[FOREST.boss] = true
	equal((strikeRare(ctx, profile, "Scarab", rare, "rare1", 2)), true)
end)

test("two rares out at once are told apart by id and each can be taken", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	profile.seals[FOREST.boss] = true
	local forest = rareOnRoad("JellySpirit", 3, 1)
	local desert = rareOnRoad("Scarab", 4, 1)
	desert.id = "rare2"

	local ok, reason = strikeRare(ctx, profile, "Scarab", desert, "rare1", 1)
	equal(ok, false, "the other one's id")
	equal(reason, "gone")
	ok, reason = strikeRare(ctx, profile, "Scarab", forest, "rare1", 1)
	equal(ok, false, "the other one's creature")
	equal(reason, "gone")

	equal((strikeRare(ctx, profile, "JellySpirit", forest, "rare1", 1)), true)
	absorbPending(ctx, profile)
	local took, result = strikeRare(ctx, profile, "Scarab", desert, "rare2", 1)
	equal(took, true, "the first one did not use up the second")
	equal(result.catch.rarity, 4)
	absorbPending(ctx, profile)
	equal((strikeRare(ctx, profile, "JellySpirit", forest, "rare1", 1)), false)
	equal((strikeRare(ctx, profile, "Scarab", desert, "rare2", 1)), false)
end)

test("a rare neither uses up nor skips the fifth-catch guarantee", function()
	local ctx = context()
	local epic = Config.guarantee.rarity
	for rareAt = 1, Config.guarantee.catch do
		local profile = Session.new(ctx)
		local rolled = 0
		for catch = 1, Config.guarantee.catch + 2 do
			if catch == rareAt then
				local rare = rareOnRoad("JellySpirit", Config.rare.minRarity, 1)
				local ok, result = strikeRare(ctx, profile, "JellySpirit", rare, "rare1", 1)
				equal(ok, true)
				equal(result.catch.rarity, Config.rare.minRarity, "exactly as announced")
			else
				rolled += 1
				local result = win(ctx, profile, "JellySpirit")
				local expected = if rolled == Config.guarantee.catch then epic else 1
				equal(result.catch.rarity, expected, `rare at {rareAt}, catch {catch}`)
			end
			absorbPending(ctx, profile)
		end
	end
end)

test("a pending catch blocks a rare too, and the rare stays", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	local rare = rareOnRoad("JellySpirit", 3, 1)
	local ok, reason = strikeRare(ctx, profile, "JellySpirit", rare, "rare1", 1)
	equal(ok, false)
	equal(reason, "pending")
	equal(next(rare.beatenBy), nil)
end)

local function fields(entry): string
	local names = {}
	for key in entry do
		table.insert(names, key)
	end
	table.sort(names)
	return table.concat(names, ",")
end

-- The public list must be exactly the residents, in order, with nothing but the five fields.
local function shows(profile)
	local list = Rules.publicFarm(profile.residents)
	equal(#list, #profile.residents, "entries")
	for index, entry in list do
		equal(fields(entry), "gold,id,rarity,size,species")
		for key, value in entry :: any do
			equal(value, profile.residents[index][key], key)
		end
	end
	return list
end

test("the public farm list holds five fields and follows farm, replace and retire", function()
	local ctx = context()
	local profile = Session.new(ctx)
	equal(#Rules.publicFarm(profile.residents), 0, "empty at join")
	for _ = 1, Config.start.slots do
		win(ctx, profile, "JellySpirit")
		farmPending(ctx, profile)
		shows(profile)
	end
	local old = profile.residents[2].id
	win(ctx, profile, "WildBoar")
	farmPending(ctx, profile, old)
	local list = shows(profile)
	equal(list[2].species, "WildBoar")
	for _, entry in list do
		equal(entry.id ~= old, true, "replaced one is gone")
	end
	local retired = profile.residents[1].id
	equal((Session.retire(ctx, profile, retired)), true)
	for _, entry in shows(profile) do
		equal(entry.id ~= retired, true, "retired one is gone")
	end
end)

test("gold, absorbing and buying leave the public list alone", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	local function written(): string
		local parts = {}
		for _, e in Rules.publicFarm(profile.residents) do
			table.insert(parts, `{e.id} {e.species} {e.rarity} {e.size} {e.gold}`)
		end
		return table.concat(parts, ";")
	end
	local before = written()
	Session.accrue(ctx, profile, 3600)
	win(ctx, profile, "JellySpirit")
	absorbPending(ctx, profile)
	profile.gold = 1e9
	equal((Session.buy(ctx, profile, "slot", nil)), true)
	equal(written(), before)
end)

test("the public list is a copy", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	farmPending(ctx, profile)
	Rules.publicFarm(profile.residents)[1].size = 4
	equal(profile.residents[1].size, 1)
end)

test("another player's list keeps only what can be drawn", function()
	local function entry(id: any, species: any, rarity: any, size: any)
		return { id = id, species = species, rarity = rarity, size = size, gold = 2 }
	end
	for _, junk in { nil :: any, "[]", 7, {}, { a = entry("1", "WildBoar", 1, 1) }, { "x", 3 } } do
		equal(#Rules.readFarm(Config, junk), 0)
	end
	local list = Rules.readFarm(Config, {
		entry("1", "Dragon", 1, 1),
		entry(2, "WildBoar", 1, 1),
		entry("3", "WildBoar", 0, 1),
		entry("4", "WildBoar", 8, 1),
		entry("5", "WildBoar", 1, 5),
		entry("6", "WildBoar", 1.5, 1),
		entry("7", "WildBoar", "2", 1),
		entry("8", "WildBoar", 7, 4),
		entry("8", "MoonWolf", 1, 1),
		entry("9", "ForestKing", 1, 1),
	})
	equal(#list, 2)
	equal(list[1].id, "8")
	equal(list[1].species, "WildBoar")
	equal(list[2].id, "9")

	local many = {}
	for index = 1, Config.maxSlots + 5 do
		many[index] = entry(tostring(index), "JellySpirit", 1, 1)
	end
	equal(#Rules.readFarm(Config, many), Config.maxSlots)
end)

test("the book counts creature and rarity pairs, and keeps the biggest size", function()
	local entries, found, total = Rules.book(Config, {})
	equal(found, 0)
	equal(total, #Config.species * #Config.rarities)
	equal(entries.JellySpirit.size, 0)
	equal(entries.VolcanoDragon.size, 0)

	entries, found = Rules.book(Config, {
		["JellySpirit:1:1"] = true,
		["JellySpirit:1:3"] = true,
		["JellySpirit:7:2"] = true,
		["ForestKing:2:4"] = true,
		["Dragon:1:1"] = true,
		["WildBoar:8:1"] = true,
		["WildBoar:1:5"] = true,
		["WildBoar"] = true,
	})
	equal(found, 3)
	equal(entries.JellySpirit.size, 3)
	equal(entries.JellySpirit.rarities[1], true)
	equal(entries.JellySpirit.rarities[2], nil)
	equal(entries.JellySpirit.rarities[7], true)
	equal(entries.ForestKing.size, 4)
	equal(entries.WildBoar.size, 0)
end)

test("a catch shows up in the book", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JellySpirit")
	local entries, found = Rules.book(Config, Session.snapshot(ctx, profile).seen)
	equal(found, 1)
	equal(entries.JellySpirit.size, 1)
end)

test("the board puts the richest first, shares equal ranks and keeps eight", function()
	local function farmer(userId: number, name: string, gold: number)
		return { userId = userId, name = name, gold = gold }
	end
	local list = Rules.board({ farmer(1, "bo", 5), farmer(2, "al", 20), farmer(3, "al", 5), farmer(4, "cy", 0) }, 8)
	equal(#list, 4)
	equal(list[1].userId, 2)
	equal(list[2].userId, 3)
	equal(list[3].userId, 1)
	equal(list[4].userId, 4)
	equal(list[1].rank, 1)
	equal(list[2].rank, 2)
	equal(list[3].rank, 2)
	equal(list[4].rank, 4)

	local same = Rules.board({ farmer(9, "x", 1), farmer(4, "x", 1) }, 8)
	equal(same[1].userId, 4)

	local many = {}
	for index = 1, 12 do
		many[index] = farmer(index, "p", index)
	end
	local top = Rules.board(many, 8)
	equal(#top, 8)
	equal(top[1].gold, 12)
	equal(top[8].gold, 5)
	equal(#Rules.board({}, 8), 0)
end)

test("the guide sends a player to the goal only once it can be beaten", function()
	equal(Rules.guideSpecies(Config, who({}, 100)), "JellySpirit")
	equal(Rules.guideSpecies(Config, who({ JellySpirit = true }, 112)), "JellySpirit")
	equal(Rules.guideSpecies(Config, who({ JellySpirit = true }, 160)), "WildBoar")
	equal(Rules.guideSpecies(Config, who({ JellySpirit = true }, 300)), "WildBoar")
end)

test("a region also waits for its power, and says so", function()
	local need = DESERT.power :: number
	local seals = { [FOREST.boss] = true }
	equal(FOREST.power, nil, "the first asks for nothing")
	equal(Rules.regionOpen(Config, "Desert", who(seals, need - 1)), false)
	equal(Rules.regionOpen(Config, "Desert", who(seals, need)), true, "exactly enough")
	equal(Rules.strikeRefusal(Config, DESERT.species[1], who(seals, need - 1)), "power")
	equal(Rules.strikeRefusal(Config, DESERT.boss, who(seals, need - 1)), "power")
	equal(Rules.strikeRefusal(Config, DESERT.boss, who(seals, need)), "sealed", "its own seals come after")
	equal(Rules.strikeRefusal(Config, DESERT.species[1], who({}, need - 1)), "sealed", "the boss comes first")
	equal(Rules.strikeRefusal(Config, FOREST.species[1], who(seals, 0)), nil)
	equal(Rules.powerLock(Config, who({}, 0)), nil)
	equal(Rules.powerLock(Config, who(seals, need - 1)).id, "Desert")
	equal(Rules.powerLock(Config, who(seals, need)), nil)
end)

test("the server refuses a strike in a region that wants more power", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.seals[FOREST.boss] = true
	profile.power = (DESERT.power :: number) - 1
	local ok, reason = Session.strike(ctx, profile, DESERT.species[1], 0)
	equal(ok, false)
	equal(reason, "power")
	equal(profile.opened.Desert, nil)
	profile.power += 1
	equal((Session.strike(ctx, profile, DESERT.species[1], 0)), true)
	equal(profile.opened.Desert, true)
end)

test("a region that was open once stays open when its number is raised", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.weapon = "DragonScythe"
	lightSeals(profile, FOREST)
	profile.power = (DESERT.power :: number) - 1
	local _, result = Session.strike(ctx, profile, FOREST.boss, 0)
	equal(result.win, true)
	equal(profile.opened.Desert, nil, "one short")
	absorbPending(ctx, profile)
	equal(profile.opened.Desert, true, "the soul was enough")
	local state = Session.snapshot(ctx, profile)
	equal(state.opened.Desert, true)
	state.opened.Lava = true
	equal(profile.opened.Lava, nil, "a copy")

	local before = DESERT.power
	DESERT.power = 1e12
	local stays, other = Rules.regionOpen(Config, "Desert", profile), Rules.regionOpen(Config, "Desert", who(profile.seals, 1e6))
	DESERT.power = before
	equal(stays, true)
	equal(other, false, "someone who was never let in")
end)

test("sending a giant off the farm can open a region", function()
	local ctx = context()
	local profile = Session.new(ctx)
	win(ctx, profile, "JadeGolem")
	farmPending(ctx, profile)
	profile.seals[FOREST.boss] = true
	profile.power = (DESERT.power :: number) - 1
	equal((Session.retire(ctx, profile, profile.residents[1].id)), true)
	equal(profile.opened.Desert, true)
end)

test("the bar measures damage against the next creature, or power against a locked region", function()
	local goal = Rules.goal(Config, who({}, 100))
	equal(goal.species, "JellySpirit")
	equal(goal.value, 100)
	equal(goal.max, 100)
	equal(goal.hint, "yes")
	goal = Rules.goal(Config, who({ JellySpirit = true }, 160))
	equal(goal.species, "WildBoar")
	equal(goal.hint, "perfect")

	local seals = {}
	for _, species in FOREST.species do
		seals[species] = true
	end
	seals[FOREST.boss] = true
	goal = Rules.goal(Config, who(seals, 1100))
	equal(goal.species, nil)
	equal(goal.region, "Desert")
	equal(goal.value, 1100)
	equal(goal.max, DESERT.power)
	equal(Rules.goal(Config, who(seals, DESERT.power)).species, DESERT.species[1])
	for _, region in Config.regions do
		for _, species in region.species do
			seals[species] = true
		end
		seals[region.boss] = true
	end
	equal(Rules.goal(Config, who(seals)), nil, "everything is beaten")
end)

test("short of a region's power, the guide leads to the soul that gives the most", function()
	local seals = { [FOREST.boss] = true }
	for _, species in FOREST.species do
		seals[species] = true
	end
	equal(Rules.guideSpecies(Config, who(seals, 1700)), "BambooBear")
	equal(Rules.guideSpecies(Config, who(seals, 1999)), "BambooBear")
	local strong = who(seals, 1999)
	strong.weapon = "JinguBang"
	equal(Rules.guideSpecies(Config, strong), "ForestKing", "beaten bosses count")
	equal(Rules.guideSpecies(Config, who(seals, 2e9)), "Scarab", "let in: on to the goal")
end)

test("the soul behind a rise in power is found by comparing two states", function()
	local ctx = context()
	local profile = Session.new(ctx)
	local function soulOf(change: () -> ()): string?
		local before = Session.snapshot(ctx, profile)
		change()
		local soul = Rules.gainedFrom(before, Session.snapshot(ctx, profile))
		return if soul then soul.species else nil
	end
	win(ctx, profile, "WildBoar")
	equal(soulOf(function()
		absorbPending(ctx, profile)
	end), "WildBoar", "absorbed")
	win(ctx, profile, "MoonWolf")
	equal(soulOf(function()
		farmPending(ctx, profile)
	end), nil, "moved to the farm")
	profile.slots = 1
	win(ctx, profile, "JadeGolem")
	equal(soulOf(function()
		farmPending(ctx, profile, profile.residents[1].id)
	end), "MoonWolf", "the one that was replaced")
	equal(soulOf(function()
		Session.retire(ctx, profile, profile.residents[1].id)
	end), "JadeGolem", "sent off")
end)

test("a guided walk keeps to the road and takes every ramp in between", function()
	local ramps = { -46, -140, -234 }
	local function path(fx: number, fz: number, tx: number, tz: number): string
		local points = Rules.roadPath(ramps, 16, 46, 14, { x = fx, z = fz }, { x = tx, z = tz })
		local parts = {}
		for _, point in points do
			table.insert(parts, `{point.x},{point.z}`)
		end
		return table.concat(parts, " ")
	end
	equal(path(0, 12, 20, -100), "0,12 0,-46 0,-62 20,-100")
	equal(path(30, -90, 20, -100), "30,-90 20,-100")
	equal(path(0, 12, 0, -200), "0,12 0,-46 0,-62 0,-140 0,-156 0,-200")
	equal(path(0, -200, 5, -100), "0,-200 0,-156 0,-140 5,-100")
	equal(path(52, 200, 20, -100), "52,200 0,200 0,-46 0,-62 20,-100")
	-- halfway up a ramp: on to its top, not back to its foot
	equal(path(0, -50, 20, -100), "0,-50 0,-62 20,-100")
end)

test("points along a path turn its corners and stop at its end", function()
	local points = { { x = 0, z = 0 }, { x = 0, z = -10 }, { x = 0, z = -10 }, { x = 5, z = -10 } }
	equal(Rules.pathLength(points), 15)
	local point, way = Rules.along(points, 4)
	assert(point and way)
	near(point.z, -4)
	near(way.z, -1)
	point, way = Rules.along(points, 12)
	assert(point and way)
	near(point.x, 2)
	near(way.x, 1)
	equal(Rules.along(points, 16), nil)
end)

test("strikes are spaced out, and more after a win", function()
	local t = Config.timing
	equal(Rules.strikeWait(Config, 100, -math.huge, -math.huge), 0, "first strike")
	near(Rules.strikeWait(Config, 100, 100, -math.huge), t.strikeCooldown, "after a loss")
	near(Rules.strikeWait(Config, 101, 100, 100), t.winCooldown - 1, "after a win")
	equal(Rules.strikeWait(Config, 100 + t.winCooldown, 100, 100), 0, "waited")
	assert(t.winCooldown > t.strikeCooldown and t.winCooldown < 4.4, "below the shortest honest round")
end)

test("a strike turned away for coming early keeps its timing when asked again", function()
	local hold = { species = "WildBoar", at = 10 }
	near(Rules.serverHeld(hold, "WildBoar", 10.6) :: number, 0.6)
	near(Rules.serverHeld(hold, "WildBoar", 12.9) :: number, 0.6)
	equal(Rules.quality(Config, Rules.verifiedHeld(Config, 0.6, Rules.serverHeld(hold, "WildBoar", 13))), "perfect")
	equal(Rules.serverHeld(hold, "MoonWolf", 13), nil, "another creature")
	equal(Rules.serverHeld(nil, "WildBoar", 13), nil, "no hold")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
