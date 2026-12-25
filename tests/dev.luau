-- tools/bin/luau tests/dev.luau
local Config = require("../src/shared/Config")
local DevSpecs = require("../src/shared/DevSpecs")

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

local specs = DevSpecs.list(Config)
local byPath = DevSpecs.index(specs)

-- a fresh Config for each test that writes
local function fresh(): any
	return copy(Config)
end

local function apply(cfg: any, path: any, value: any): (boolean, string?, number?)
	return DevSpecs.apply(cfg, byPath, path, value)
end

test("every species has health, power and gold", function()
	for _, species in Config.species do
		for _, field in { "hp", "absorb", "gold" } do
			local spec = byPath[`species.{species.id}.{field}`]
			assert(spec, `missing {species.id}.{field}`)
			equal(spec.default, (species :: any)[field], spec.path)
		end
	end
end)

test("weapons have damage, and a price when they are sold", function()
	for _, weapon in Config.weapons do
		assert(byPath[`weapons.{weapon.id}.damage`], `missing {weapon.id}.damage`)
		equal(byPath[`weapons.{weapon.id}.price`] ~= nil, weapon.price ~= nil, `{weapon.id} has a price spec`)
	end
end)

test("slot prices, rare timing and the timing windows are listed", function()
	for index in Config.slotPrices do
		assert(byPath[`slotPrices.{index}`], `missing slot price {index}`)
	end
	for _, key in { "minEvery", "maxEvery", "life", "grace" } do
		assert(byPath[`rare.{key}`], `missing rare.{key}`)
	end
	for key in Config.timing do
		assert(byPath[`timing.{key}`], `missing timing.{key}`)
	end
end)

test("a region that asks for power can have it changed", function()
	for _, region in Config.regions do
		local spec = byPath[`regions.{region.id}.power`]
		equal(spec ~= nil, region.power ~= nil, region.id)
	end
	local cfg = fresh()
	equal((apply(cfg, "regions.Desert.power", 500)), true)
	equal(cfg.regions[2].power, 500)
end)

test("no odds, guarantee or start values", function()
	for _, spec in specs do
		for _, banned in { "chance", "Chance", "rarit", "Rarity", "sizes", "minSize", "guarantee", "start%." } do
			assert(not string.find(spec.path, banned), `{spec.path} must not be listed`)
		end
	end
end)

test("defaults equal Config, inside their range, with unique paths and attribute names", function()
	local names = {}
	for _, spec in specs do
		equal(spec.default, DevSpecs.read(Config, spec.path), spec.path)
		assert(spec.min <= spec.default and spec.default <= spec.max, `{spec.path} range`)
		assert(spec.min < spec.max and spec.step > 0, `{spec.path} slider`)
		local name = DevSpecs.attribute(spec.path)
		assert(string.match(name, "^[%w_]+$") and #name <= 100 and not names[name], `{spec.path} attribute`)
		names[name] = true
	end
end)

test("changed Config numbers never break the list", function()
	local cfg = fresh()
	cfg.species[1].hp = 137
	cfg.species[1].gold = 1.5
	cfg.species[2].absorb = 0
	cfg.weapons[2].damage = 30
	cfg.weapons[2].price = 1234567
	cfg.timing.perfectBonus = 9
	cfg.timing.newThing = 3
	table.insert(cfg.species, { id = "New", name = "New", hp = 1, absorb = 1, gold = 1 })
	local list = DevSpecs.list(cfg)
	local found = DevSpecs.index(list)
	assert(found["species.New.hp"] and found["timing.newThing"], "new entries appear")
	for _, spec in list do
		assert(spec.min <= spec.default and spec.default <= spec.max, `{spec.path} range`)
		assert(spec.step > 0, `{spec.path} step`)
	end
end)

test("set writes, nil puts the default back", function()
	local cfg = fresh()
	for _, path in { "species.WildBoar.hp", "weapons.SunSpear.price", "slotPrices.2", "rare.life", "timing.tolerance" } do
		local spec = byPath[path]
		local target = if spec.default + spec.step <= spec.max then spec.default + spec.step else spec.default - spec.step
		local ok, _, written = apply(cfg, path, target)
		equal(ok, true, path)
		equal(DevSpecs.read(cfg, path), written, path)
		assert(written ~= spec.default, `{path} did not change`)
		equal((apply(cfg, path, nil)), true, path)
		equal(DevSpecs.read(cfg, path), spec.default, path)
	end
	equal(cfg.species[2].id, "WildBoar")
	equal(cfg.species[2].hp, Config.species[2].hp)
end)

test("values are clamped, and whole where the steps are whole", function()
	local cfg = fresh()
	local spec = byPath["species.WildBoar.hp"]
	equal(select(3, apply(cfg, spec.path, 1e12)), spec.max)
	equal(select(3, apply(cfg, spec.path, -5)), spec.min)
	equal(select(3, apply(cfg, spec.path, 300.6)), 301)
	equal(select(3, apply(cfg, "weapons.SunSpear.damage", 1.75)), 1.75)
end)

test("bad paths and values are refused and change nothing", function()
	local cfg = fresh()
	for _, path in { "rarities.7.chance", "species.WildBoar.id", "weapons.JinguBang.price", "nothing", "" } do
		local ok, reason = apply(cfg, path, 1)
		equal(ok, false, path)
		equal(reason, "bad", path)
	end
	equal((apply(cfg, 5, 1)), false)
	equal((apply(cfg, nil, 1)), false)
	for _, value in { 0 / 0, math.huge, -math.huge, "5", true, {} } :: { any } do
		local ok, reason = apply(cfg, "species.WildBoar.hp", value)
		equal(ok, false, "value")
		equal(reason, "bad")
	end
	equal(cfg.species[2].hp, Config.species[2].hp)
	equal(cfg.weapons[4].price, nil)
end)

local function refused(cfg: any, path: string, value: number?)
	local before = DevSpecs.read(cfg, path)
	local ok, reason = apply(cfg, path, value)
	equal(ok, false, `{path} = {value}`)
	equal(reason, "range", path)
	equal(DevSpecs.read(cfg, path), before, path)
end

test("rare waits stay in order", function()
	local cfg = fresh()
	refused(cfg, "rare.minEvery", cfg.rare.maxEvery + 1)
	refused(cfg, "rare.maxEvery", cfg.rare.minEvery - 1)
	equal((apply(cfg, "rare.minEvery", cfg.rare.maxEvery)), true, "equal is allowed")
end)

test("timing windows stay strictly in order", function()
	local cfg = fresh()
	local t = cfg.timing
	refused(cfg, "timing.goodMin", t.perfectMin)
	refused(cfg, "timing.perfectMin", t.goodMin)
	refused(cfg, "timing.perfectMin", t.perfectMax)
	refused(cfg, "timing.perfectMax", t.perfectMin)
	refused(cfg, "timing.perfectMax", t.goodMax)
	refused(cfg, "timing.goodMax", t.perfectMax)
	equal((apply(cfg, "timing.perfectMax", t.goodMax - 0.01)), true)
end)

test("a reset that would break the order is refused until its neighbour is back", function()
	local cfg = fresh()
	equal((apply(cfg, "rare.maxEvery", cfg.rare.maxEvery * 3)), true)
	equal((apply(cfg, "rare.minEvery", byPath["rare.maxEvery"].default + 10)), true)
	refused(cfg, "rare.maxEvery", nil)
	equal((apply(cfg, "rare.minEvery", nil)), true)
	equal((apply(cfg, "rare.maxEvery", nil)), true)
end)

test("slider snapping", function()
	local spec = { default = 0.6, min = 0.1, max = 1.5, step = 0.05 }
	equal(DevSpecs.snap(spec, 0.61), 0.6)
	equal(DevSpecs.snap(spec, 0.701), 0.7)
	equal(DevSpecs.snap(spec, -3), 0.1)
	equal(DevSpecs.snap({ default = 137, min = 1, max = 700, step = 5 }, 136), 137)
	equal(DevSpecs.snap({ default = 137, min = 1, max = 700, step = 5 }, 151), 150)
end)

test("the saved line", function()
	equal(DevSpecs.line({}), "[BossHunt tune] nothing changed")
	equal(
		DevSpecs.line({ { key = "bloom", value = 0.45 }, { key = "species.WildBoar.hp", value = 300 } }),
		"[BossHunt tune] bloom=0.45, species.WildBoar.hp=300"
	)
	equal(DevSpecs.format(-0.5), "-0.5")
	equal(DevSpecs.format(0), "0")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("dev tests failed")
end
