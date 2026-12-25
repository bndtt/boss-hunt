-- tools/bin/luau tests/attachments.luau
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Attachments = require("../src/shared/Attachments")
local DevSpecs = require("../src/shared/DevSpecs")
local Session = require("../src/server/Session")
local Save = require("../src/server/Save")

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

local function copy(value: any): any
	if type(value) ~= "table" then
		return value
	end
	local result = {}
	for key, child in value do
		result[key] = copy(child)
	end
	return result
end

local function same(a: any, b: any, path: string)
	if type(a) ~= "table" or type(b) ~= "table" then
		equal(a, b, path)
		return
	end
	for key, value in a do
		same(value, b[key], `{path}.{key}`)
	end
	for key in b do
		assert(a[key] ~= nil, `{path}.{key} is extra`)
	end
end

-- a Config of its own for every test, with the flag as asked
local function context(on: boolean): any
	local cfg = copy(Config)
	cfg.attachments.on = on
	return { cfg = cfg, rules = Rules, session = Session, attachments = Attachments, random = function() return 0 end }
end

local REGIONS = {}
for _, region in Config.regions do
	REGIONS[region.id] = true
end

-- Someone rich with every region open and the first weapon in hand.
local function rich(ctx: any): any
	local profile = Session.new(ctx)
	profile.gold = 1e9
	profile.power = 1000
	profile.opened = table.clone(REGIONS)
	for _, region in ctx.cfg.regions do
		for _, species in region.species do
			profile.seals[species] = true
		end
		profile.seals[region.boss] = true
		profile.owned[region.reward] = true
	end
	return profile
end

local function buy(ctx: any, profile: any, ...: string)
	for _, id in { ... } do
		local ok, reason = Session.buy(ctx, profile, "attachment", id)
		assert(ok, `{id}: {reason}`)
	end
end

-- Hits a creature whose health is made to be exactly this, and clears the soul away.
local function hit(ctx: any, profile: any, hp: number, held: number?, speciesId: string?): any
	local id = speciesId or "JellySpirit"
	Rules.species(ctx.cfg, id).hp = hp
	local ok, result = Session.strike(ctx, profile, id, held or 0)
	assert(ok, result)
	profile.pending = nil
	return result
end

local PERFECT = (Config.timing.perfectMin + Config.timing.perfectMax) / 2

test("it is switched off in the game", function()
	equal(Config.attachments.on, false)
end)

test("the dev menu lists them only while they are on, and can change every number", function()
	local on, off = context(true).cfg, context(false).cfg
	off.attachments = nil
	local without = DevSpecs.list(off)
	same(DevSpecs.list(context(false).cfg), without, "specs")
	local all = DevSpecs.list(on)
	equal(#all - #without, #Config.attachments.list * 2 + 3 + 3)
	for _, spec in all do
		equal(DevSpecs.read(on, spec.path), spec.default, spec.path)
	end
end)

test("the list is sound", function()
	local ids, kinds = {}, { damage = 1, boss = 1, perfect = 1, drum = 1, second = 1, overkill = 1, jackpot = 1 }
	for _, entry in Config.attachments.list do
		assert(not ids[entry.id], entry.id)
		ids[entry.id] = true
		assert(kinds[entry.kind], entry.kind)
		assert(entry.value > 0 and entry.price > 0 and entry.price % 1 == 0, entry.id)
		assert(string.match(entry.id, "^%w+$"), entry.id)
		assert(not entry.region or REGIONS[entry.region], entry.id)
		local charged = entry.kind == "drum" or entry.kind == "second" or entry.kind == "jackpot"
		equal(entry.charge ~= nil, charged, entry.id)
	end
end)

test("switched off: every request is bad, nothing is sent, nothing is stored", function()
	local ctx = context(false)
	local plain = { cfg = ctx.cfg, rules = Rules, session = Session, random = ctx.random }
	local profile, before = rich(ctx), rich(plain)
	for _, entry in Config.attachments.list do
		local ok, reason = Session.buy(ctx, profile, "attachment", entry.id)
		equal(ok, false)
		equal(reason, "bad")
	end
	for _, id in { "OniHorn", nil :: any } do
		local ok, reason = Session.fit(ctx, profile, "JadeSaber", 1, id)
		equal(ok, false)
		equal(reason, "bad")
	end
	same(hit(ctx, profile, 500), hit(plain, before, 500), "win")
	same(hit(ctx, profile, 1100), hit(plain, before, 1100), "loss")
	same(profile, before, "profile")
	same(Session.snapshot(ctx, profile), Session.snapshot(plain, before), "state")
	equal(Session.snapshot(ctx, profile).attachments, nil)
	local data = Save.pack(ctx, profile, 1000)
	equal(data.version, 1)
	equal(data.attachments, nil)
	equal(Attachments.shown(ctx.cfg, Rules, profile), false)
end)

test("switched off again: bought ones sleep in the save and wake up later", function()
	local on, off = context(true), context(false)
	local profile = rich(on)
	buy(on, profile, "OniHorn", "PhoenixFeather")
	local data = Save.pack(on, profile, 1000)
	equal(data.version, 2)
	local asleep = Save.unpack(off, data, 1000)
	same(asleep.attachments, profile.attachments, "kit")
	equal(Session.snapshot(off, asleep).attachments, nil)
	equal(hit(off, asleep, 1050).win, false, "no horn, no feather")
	equal(Session.fit(off, asleep, "JadeSaber", 1, nil), false)
	local awake = Save.unpack(on, Save.pack(off, asleep, 1000), 1000)
	same(awake.attachments, profile.attachments, "kit")
	equal(hit(on, awake, 1050).win, true)
end)

test("buying: gold, region, twice, nonsense", function()
	local ctx = context(true)
	local profile = Session.new(ctx)
	profile.gold = 1e9
	local function refused(id: any, expected: string)
		local ok, reason = Session.buy(ctx, profile, "attachment", id)
		equal(ok, false)
		equal(reason, expected)
	end
	equal(Attachments.shown(ctx.cfg, Rules, profile), false, "a new player sees nothing of it")
	refused("OniHorn", "sealed")
	profile.opened.Desert = true
	equal(Attachments.shown(ctx.cfg, Rules, profile), true)
	refused("DragonPearl", "sealed")
	refused("Nothing", "bad")
	refused("JadeSaber", "bad")
	refused(nil, "bad")
	refused(5, "bad")
	refused({}, "bad")
	local price = Attachments.find(ctx.cfg, "OniHorn").price
	profile.gold = price - 0.5
	refused("OniHorn", "poor")
	equal(profile.attachments, nil)
	profile.gold = price
	buy(ctx, profile, "OniHorn")
	equal(profile.gold, 0)
	equal(profile.attachments.fitted.JadeSaber[1], "OniHorn", "into the weapon in hand")
	profile.gold = 1e9
	refused("OniHorn", "owned")
	buy(ctx, profile, "GoldToad", "CraneMirror")
	equal(table.concat(profile.attachments.fitted.JadeSaber, " "), "OniHorn GoldToad", "a third waits to be fitted")
end)

test("fitting, swapping, moving and taking out", function()
	local ctx = context(true)
	local profile = rich(ctx)
	buy(ctx, profile, "OniHorn", "GoldToad", "CraneMirror")
	local function sockets(weapon: string): string
		return table.concat(Attachments.sockets(ctx.cfg, profile.attachments, weapon), ",")
	end
	assert(Session.fit(ctx, profile, "JadeSaber", 2, "CraneMirror"))
	equal(sockets("JadeSaber"), "OniHorn,CraneMirror")
	assert(Session.fit(ctx, profile, "JadeSaber", 2, "OniHorn"))
	equal(sockets("JadeSaber"), ",OniHorn", "never twice on one weapon")
	assert(Session.fit(ctx, profile, "JadeSaber", 2, nil))
	equal(sockets("JadeSaber"), ",")
	equal(profile.attachments.fitted.JadeSaber, nil)
	profile.owned.SunSpear = true
	assert(Session.fit(ctx, profile, "SunSpear", 1, "OniHorn"))
	assert(Session.fit(ctx, profile, "JadeSaber", 1, "OniHorn"))
	equal(sockets("SunSpear"), "OniHorn,", "one serves every weapon")
	for _, wrong in
		{
			{ "Dragonmaw", 1, "OniHorn" },
			{ "Nothing", 1, "OniHorn" },
			{ 7, 1, "OniHorn" },
			{ "JadeSaber", 0, "OniHorn" },
			{ "JadeSaber", 3, "OniHorn" },
			{ "JadeSaber", 1.5, "OniHorn" },
			{ "JadeSaber", 0 / 0, "OniHorn" },
			{ "JadeSaber", "1", "OniHorn" },
			{ "JadeSaber", 1, "DragonPearl" },
			{ "JadeSaber", 1, "" },
			{ "JadeSaber", 1, 4 },
			{ "JadeSaber", 1, {} },
		} :: { { any } }
	do
		local ok, reason = Session.fit(ctx, profile, wrong[1], wrong[2], wrong[3])
		equal(ok, false)
		equal(reason, "bad")
	end
	equal(sockets("JadeSaber"), "OniHorn,")
	local state = Session.snapshot(ctx, profile)
	state.attachments.fitted.JadeSaber[1] = "changed"
	equal(sockets("JadeSaber"), "OniHorn,", "the client gets a copy")
end)

test("damage, boss and perfect add up, and the screen says what the server does", function()
	local ctx = context(true)
	local cfg = ctx.cfg
	for _, id in { "OniHorn", "CraneMirror", "DemonMask", "DragonPearl" } do
		local profile = rich(ctx)
		buy(ctx, profile, id)
		local entry = Attachments.find(cfg, id)
		for _, species in { "JellySpirit", "ForestKing" } do
			for quality, bonus in { tap = 1, good = cfg.timing.goodBonus, perfect = cfg.timing.perfectBonus } do
				local works = entry.kind == "damage"
					or (entry.kind == "boss" and species == "ForestKing")
					or (entry.kind == "perfect" and quality == "perfect")
				local expected = math.floor(1000 * bonus * (if works then 1 + entry.value else 1) + 1e-6)
				local kit = Session.snapshot(ctx, profile).attachments
				equal(Rules.damage(cfg, 1000, "JadeSaber", quality :: any, kit, species), expected, `{id} {species} {quality}`)
			end
		end
		local least = Rules.damage(cfg, 1000, "JadeSaber", "tap", profile.attachments, "ForestKing")
		Rules.species(cfg, "ForestKing").hp = least
		equal(Rules.hint(cfg, 1000, "JadeSaber", "ForestKing", profile.attachments), "yes")
		equal(hit(ctx, profile, least, 0, "ForestKing").win, true)
		equal(hit(ctx, profile, least + 1, 0, "ForestKing").win, false)
	end
	local profile = rich(ctx)
	buy(ctx, profile, "OniHorn", "DragonPearl")
	local both = 1 + Attachments.find(cfg, "OniHorn").value + Attachments.find(cfg, "DragonPearl").value
	equal(Rules.damage(cfg, 1000, "JadeSaber", "tap", profile.attachments, "JellySpirit"), math.floor(1000 * both + 1e-6), "added, not multiplied")
end)

test("the feather turns a near miss into a win, then has to charge", function()
	local ctx = context(true)
	local profile = rich(ctx)
	buy(ctx, profile, "PhoenixFeather")
	local entry = Attachments.find(ctx.cfg, "PhoenixFeather")
	local reach = 1000 / (1 - entry.value)
	local far = hit(ctx, profile, math.ceil(reach) + 1)
	equal(far.win, false)
	equal(far.fired, nil)
	local near = hit(ctx, profile, math.floor(reach))
	equal(near.win, true)
	equal(near.second, true)
	equal(near.fired[1], "PhoenixFeather")
	equal(near.shortfall, 0)
	equal(near.damage, near.hp)
	equal(near.bonusGold, 0)
	assert(near.catch, "the soul is won")
	for win = 1, entry.charge do
		equal(hit(ctx, profile, math.floor(reach)).win, false, `still charging after {win - 1}`)
		equal(hit(ctx, profile, 500).second, nil)
	end
	equal(hit(ctx, profile, math.floor(reach)).second, true, "charged again")
end)

test("the drum doubles the perfect hit after enough perfect wins, and a loss costs nothing", function()
	local ctx = context(true)
	local profile = rich(ctx)
	buy(ctx, profile, "ThunderDrum")
	local entry = Attachments.find(ctx.cfg, "ThunderDrum")
	for _ = 1, entry.charge do
		equal(hit(ctx, profile, 500, PERFECT).damage, 1500)
		hit(ctx, profile, 500, 0)
		hit(ctx, profile, 1e9, PERFECT)
	end
	equal(Rules.damage(ctx.cfg, 1000, "JadeSaber", "tap", profile.attachments, "JellySpirit"), 1000)
	equal(hit(ctx, profile, 1e9, PERFECT).damage, 3000, "ready, and too weak even so")
	equal(hit(ctx, profile, 500, 0).fired, nil, "a tap leaves it ready")
	local big = hit(ctx, profile, 3000, PERFECT)
	equal(big.win, true)
	equal(big.fired[1], "ThunderDrum")
	equal(hit(ctx, profile, 500, PERFECT).damage, 1500)
end)

test("extra gold: the toad on overkill, the cat every so many wins", function()
	local ctx = context(true)
	local profile = rich(ctx)
	local plain = hit(ctx, profile, 500).bonusGold
	assert(plain > 0)
	buy(ctx, profile, "GoldToad")
	local shower = hit(ctx, profile, 500)
	equal(shower.bonusGold, plain * Attachments.find(ctx.cfg, "GoldToad").value)
	equal(shower.fired[1], "GoldToad")
	equal(hit(ctx, profile, 1000).fired, nil, "no overkill, no shower")

	profile = rich(ctx)
	buy(ctx, profile, "LuckyCat")
	table.insert(profile.residents, Rules.makeCatch(ctx.cfg, "r", "BullDemon", 2, 1))
	local entry = Attachments.find(ctx.cfg, "LuckyCat")
	for _ = 1, entry.charge do
		equal(hit(ctx, profile, 1000).bonusGold, 0)
	end
	local gold = profile.gold
	local lucky = hit(ctx, profile, 1000)
	equal(lucky.bonusGold, Rules.farmGold(profile.residents) * entry.value)
	equal(profile.gold - gold, lucky.bonusGold)
	equal(hit(ctx, profile, 1000).bonusGold, 0)
end)

test("the soul is exactly the same with and without attachments", function()
	for _, id in { "PhoenixFeather", "ThunderDrum", "LuckyCat", "GoldToad", "DragonPearl" } do
		local seen = {}
		for run = 1, 2 do
			local ctx = context(true)
			local state = 7
			ctx.random = function()
				state = (state * 16807) % 2147483647
				return state / 2147483647
			end
			local profile = rich(ctx)
			if run == 2 then
				buy(ctx, profile, id)
			end
			local souls = {}
			for _ = 1, 40 do
				local soul = hit(ctx, profile, 900, PERFECT).catch
				table.insert(souls, `{soul.rarity} {soul.size} {soul.absorb} {soul.gold}`)
			end
			seen[run] = table.concat(souls, ";")
		end
		equal(seen[1], seen[2], id)
	end
end)

test("saves: a round trip, and broken or strange ones", function()
	local ctx = context(true)
	local profile = rich(ctx)
	buy(ctx, profile, "OniHorn", "PhoenixFeather", "ThunderDrum")
	profile.owned.SunSpear = true
	assert(Session.fit(ctx, profile, "SunSpear", 2, "ThunderDrum"))
	hit(ctx, profile, 500, PERFECT)
	same(Save.unpack(ctx, Save.pack(ctx, profile, 1000), 1000), profile, "profile")

	local function read(kit: any): any
		local data = Save.pack(ctx, profile, 1000)
		data.attachments = kit
		return Save.unpack(ctx, data, 1000).attachments
	end
	for _, broken in { 1, "x", true, {}, { owned = 3 }, { owned = { {}, 5, "a b" } } } :: { any } do
		equal(read(broken), nil)
	end
	local odd = read({
		owned = { "OniHorn", "OniHorn", "FutureThing", "PhoenixFeather" },
		fitted = { JadeSaber = { "OniHorn", "OniHorn", "PhoenixFeather" }, SunSpear = { "DragonPearl", 7 }, [5] = { "OniHorn" }, FutureBow = { "FutureThing" } },
		charge = { PhoenixFeather = -4, ThunderDrum = 3, OniHorn = 0 / 0 },
	})
	equal(table.concat(odd.fitted.JadeSaber, ","), "OniHorn,")
	equal(odd.fitted.SunSpear, nil, "not owned")
	equal(odd.fitted.FutureBow[1], "FutureThing", "kept for the version that knows it")
	equal(odd.owned.FutureThing, true)
	equal(next(odd.charge), nil)
	profile.attachments = odd
	profile.attachments.fitted.JadeSaber[2] = "FutureThing"
	equal(hit(ctx, profile, 1100).win, true, "one that is unknown here does nothing")
	equal(Save.unpack(ctx, { version = 1, gold = 5 }, 1000).attachments, nil, "a save from before")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
