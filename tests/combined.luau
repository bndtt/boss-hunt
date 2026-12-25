-- tools/bin/luau tests/combined.luau
-- Saves of every shape the game has ever written, read and written again with attachments and daily tasks off and on.
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Attachments = require("../src/shared/Attachments")
local Daily = require("../src/shared/Daily")
local Session = require("../src/server/Session")
local Save = require("../src/server/Save")
local RealStore = require("../src/server/RealStore")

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
		if a ~= b then
			error(`{path}: {a} is not {b}`, 0)
		end
		return
	end
	for key, value in a do
		same(value, b[key], `{path}.{key}`)
	end
	for key in b do
		if a[key] == nil then
			error(`{path}.{key} is extra`, 0)
		end
	end
end

local DAY = 86400
local NOW = 20000 * DAY + Config.daily.hour * 3600 + 60

local function context(attachments: boolean, daily: boolean): any
	local cfg = copy(Config)
	cfg.attachments.on, cfg.daily.on = attachments, daily
	return {
		cfg = cfg,
		rules = Rules,
		session = Session,
		attachments = Attachments,
		daily = Daily,
		random = function()
			return 0
		end,
	}
end

local FLAGS = { { false, false }, { true, false }, { false, true }, { true, true } }

local KIT = {
	owned = { "OniHorn", "PhoenixFeather" },
	fitted = { SunSpear = { "PhoenixFeather", "OniHorn" } },
	charge = { PhoenixFeather = 3 },
}
local TASKS = { 20000, { { "beat", 5, 5, 700, 1 }, { "gold", 12.5, 900, 700, 0 }, { "species", 1, 3, 700, 0, "WildBoar" } } }

local function caught(id: string, species: string, rarity: number, size: number): any
	return { id, species, rarity, size, Rules.makeCatch(Config, id, species, rarity, size).retire }
end

local function base(version: number?): any
	return {
		version = version,
		at = NOW,
		power = 4321,
		gold = 98765,
		weapon = "SunSpear",
		owned = { "JadeSaber", "SunSpear" },
		slots = 4,
		residents = { caught("7", "WildBoar", 2, 3) },
		pending = caught("9", "JellySpirit", 1, 1),
		seen = { JellySpirit = "1", WildBoar = "04" },
		catches = 9,
		rolled = 9,
		seals = { "JellySpirit", "WildBoar" },
		opened = { "Forest" },
	}
end
local function with(version: number?, kit: boolean, tasks: boolean): any
	local data = base(version)
	data.attachments = if kit then copy(KIT) else nil
	data.daily = if tasks then copy(TASKS) else nil
	return data
end

local SHAPES = {
	{ name = "without a version", data = with(nil, false, false) },
	{ name = "1", data = with(1, false, false) },
	{ name = "1 with tasks", data = with(1, false, true), tasks = true },
	{ name = "2 with attachments", data = with(2, true, false), kit = true },
	{ name = "2 with tasks", data = with(2, false, true), tasks = true },
	{ name = "2 with both", data = with(2, true, true), kit = true, tasks = true },
}

test("both are switched off in the game, and there is one step for every version", function()
	assert(Config.attachments.on == false and Config.daily.on == false)
	for version = 1, Save.VERSION - 1 do
		assert(Save.migrations[version], `no step from {version}`)
	end
	assert(#Save.migrations == Save.VERSION - 1, "a step too many")
end)

for _, shape in SHAPES :: { any } do
	for _, flags in FLAGS do
		test(`save {shape.name}, attachments {flags[1]}, daily {flags[2]}`, function()
			local ctx = context(flags[1], flags[2])
			local stored = copy(shape.data)
			local profile, _, reason = Save.unpack(ctx, stored, NOW)
			assert(profile, reason)
			same(stored, shape.data, "reading changed the stored data")
			local expected = copy(shape.data)
			expected.version = if shape.kit or shape.tasks then 2 else 1
			local packed = Save.pack(ctx, profile, NOW)
			same(packed, expected, "save")
			assert(RealStore.measure(packed), select(2, RealStore.measure(packed)))

			-- one more round under each of the other switches loses nothing either
			for _, other in FLAGS do
				local elsewhere = context(other[1], other[2])
				same(Save.pack(elsewhere, Save.unpack(elsewhere, packed, NOW), NOW), expected, "second round")
			end
		end)
	end
end

test("a server that knows only version 1 is told not to touch attachments or tasks", function()
	local ctx = context(true, true)
	local newest, steps = Save.VERSION, table.clone(Save.migrations)
	Save.VERSION = 1
	local answers = {}
	for _, shape in SHAPES :: { any } do
		answers[shape.name] = select(3, Save.unpack(ctx, copy(shape.data), NOW)) or "read"
	end
	Save.VERSION = newest
	assert(#steps == newest - 1)
	assert(answers["1"] == "read" and answers["2 with both"] == "newer" and answers["2 with tasks"] == "newer")
end)

test("a new player, bought attachments and a day of tasks go through a save together", function()
	local ctx = context(true, true)
	local profile = Session.new(ctx)
	for _, region in ctx.cfg.regions do
		profile.opened[region.id] = true
		profile.seals[region.boss] = true
		for _, species in region.species do
			profile.seals[species] = true
		end
	end
	profile.power, profile.gold = 1e6, 1e7
	assert(Session.buy(ctx, profile, "attachment", "PhoenixFeather"))
	assert(Session.buy(ctx, profile, "attachment", "LuckyCat"))
	Daily.today(ctx, profile, NOW, 5)
	assert(#profile.daily.tasks == 3)
	for _, task in profile.daily.tasks do
		task.have = task.need
	end
	assert(Daily.claim(ctx, profile, profile.daily.tasks[1].id))
	local packed = Save.pack(ctx, profile, NOW)
	assert(packed.version == 2 and RealStore.measure(packed))
	local back = Save.unpack(ctx, packed, NOW)
	same(back.attachments, profile.attachments, "kit")
	same(back.daily, profile.daily, "daily")
	assert(not Daily.claim(ctx, back, profile.daily.tasks[1].id), "paid twice")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("combined tests failed", 0)
end
