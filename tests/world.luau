-- tools/bin/luau tests/world.luau
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local DevSpecs = require("../src/shared/DevSpecs")
local Session = require("../src/server/Session")
local WorldBoss = require("../src/server/WorldBoss")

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

local FOX = "NineTails"
local world = Config.world
local FOREST, DESERT = Config.regions[1], Config.regions[2]

-- Every roll in order, then zeros (Normal rarity).
local function context(...: number)
	local queue = { ... }
	return {
		cfg = Config,
		rules = Rules,
		random = function(): number
			return table.remove(queue, 1) or 0
		end,
	}
end

-- A machine with the boss just arrived, and the moment it did.
local function arrived(): (WorldBoss.Machine, number)
	local machine = WorldBoss.new(context(), 0)
	local bell = world.every - world.warn
	WorldBoss.step(machine, bell, 1)
	local event = WorldBoss.step(machine, bell + world.warn, 1)
	assert(event and event.phase == "here", "it arrived")
	return machine, bell + world.warn
end

local function hit(machine: WorldBoss.Machine, now: number, who: any, changes: { [string]: any }?): (boolean, any, any)
	local attempt: any = { who = who, key = machine.key, held = 0, serverHeld = nil, distance = 40, pending = false }
	for key, value in changes or {} do
		attempt[key] = value
	end
	return WorldBoss.strike(machine, now, attempt)
end

-- One player strikes this many times, as fast as allowed. Returns the time of the last strike and its event.
local function hits(machine: WorldBoss.Machine, from: number, who: any, count: number): (number, any)
	local now, event = from, nil
	for index = 1, count do
		now = from + (index - 1) * world.strikeEvery
		local ok, reason, told = hit(machine, now, who)
		assert(ok, `strike {index}: {reason}`)
		event = told
	end
	return now, event
end

test("a world boss is not a creature of the road", function()
	assert(Rules.worldBoss(Config, FOX), "known")
	equal(Rules.species(Config, FOX), nil)
	equal(Rules.worldBoss(Config, "ForestKing"), nil)
	equal(Rules.worldBoss(Config, nil), nil)
	assert(Rules.creature(Config, FOX) and Rules.creature(Config, "WildBoar"), "both are creatures")
	equal(Rules.creature(Config, "Nobody"), nil)
	equal(Rules.strikeRefusal(Config, FOX, {}), "bad")
	local ok, reason = Session.strike(context(), Session.new(context()), FOX, 0)
	equal(ok, false)
	equal(reason, "bad")
	for _, boss in world.bosses do
		equal(Rules.species(Config, boss.id), nil, `{boss.id} is only a world boss`)
	end
end)

test("the bell, the arrival and the leaving come on time", function()
	local machine = WorldBoss.new(context(), 100)
	equal(WorldBoss.step(machine, 100, 1), nil)
	equal(WorldBoss.message(machine, 100, 1), nil)
	local bell = 100 + world.every - world.warn
	equal(WorldBoss.step(machine, bell - 0.1, 1), nil)
	equal((WorldBoss.step(machine, bell, 1) :: any).phase, "warn")
	equal(WorldBoss.message(machine, bell + 5, 1).startsIn, world.warn - 5)
	equal(WorldBoss.step(machine, bell + world.warn - 0.1, 1), nil)
	local start = bell + world.warn
	equal((WorldBoss.step(machine, start, 1) :: any).phase, "here")
	equal(WorldBoss.message(machine, start + 10, 1).endsIn, world.life - 10)
	equal(WorldBoss.step(machine, start + world.life, 1), nil, "a late hit may still come")
	local left: any = WorldBoss.step(machine, start + world.life + world.grace, 1)
	equal(left.phase, "left")
	equal(left.earned, nil)
	equal(WorldBoss.message(machine, start + 200, 1), nil)
	-- counted from one arrival to the next
	equal(WorldBoss.step(machine, start + world.every - world.warn - 0.1, 1), nil)
	equal((WorldBoss.step(machine, start + world.every - world.warn, 1) :: any).phase, "warn")
end)

test("no two appearances share a key", function()
	local machine, start = arrived()
	local first = machine.key
	WorldBoss.step(machine, start + 1000, 1)
	WorldBoss.step(machine, start + 2000, 1)
	assert(machine.key ~= first, "new key")
end)

test("the bosses take turns in the order of the list", function()
	local machine = WorldBoss.new(context(0.99, 0.99, 0.99, 0.99), 0)
	local now = 0
	for turn = 1, #world.bosses * 2 + 1 do
		WorldBoss.ring(machine, 1)
		local bell: any = WorldBoss.step(machine, now, 1)
		equal(bell.id, world.bosses[(turn - 1) % #world.bosses + 1].id, `turn {turn}`)
		equal(WorldBoss.message(machine, now, 1).id, bell.id)
		equal((WorldBoss.step(machine, now + 1, 1) :: any).id, bell.id, "the one that was announced")
		now += 1 + world.life + world.grace
		equal((WorldBoss.step(machine, now, 1) :: any).id, bell.id, "the one that leaves")
	end
end)

test("the dev menu can call it, but not twice", function()
	local machine = WorldBoss.new(context(), 0)
	equal(WorldBoss.ring(machine, 3), true)
	equal((WorldBoss.step(machine, 1, 1) :: any).phase, "warn")
	equal(WorldBoss.ring(machine, 3), false)
	equal((WorldBoss.step(machine, 4, 1) :: any).phase, "here")
	equal(WorldBoss.ring(machine), false)
	WorldBoss.step(machine, 4 + world.life + world.grace, 1)
	equal(WorldBoss.step(machine, 200, 1), nil, "called once, not for ever")
end)

test("an empty server waits, and starts over when somebody comes", function()
	local machine = WorldBoss.new(context(), 0)
	equal(WorldBoss.step(machine, 5000, 0), nil)
	equal(WorldBoss.step(machine, 5001, 1), nil)
	equal((WorldBoss.step(machine, 5000 + world.every - world.warn, 1) :: any).phase, "warn")
	equal((WorldBoss.step(machine, 5000 + world.every, 0) :: any).phase, "left", "everybody left at the bell")
	local other, start = arrived()
	equal((WorldBoss.step(other, start + 1, 0) :: any).phase, "left")
	equal(WorldBoss.step(other, start + 2, 1), nil)
end)

test("health is players who struck times the share", function()
	local machine, start = arrived()
	equal(WorldBoss.message(machine, start, "a").hp, world.hpPerPlayer)
	equal(WorldBoss.message(machine, start, "a").players, 0)
	local _, result = hit(machine, start, "a")
	equal(result.max, world.hpPerPlayer)
	equal(result.hp, world.hpPerPlayer - 1)
	equal(result.yours, 1)
	_, result = hit(machine, start, "b")
	equal(result.max, world.hpPerPlayer * 2)
	equal(result.hp, world.hpPerPlayer * 2 - 2)
	local seen = WorldBoss.message(machine, start, "newcomer")
	equal(seen.players, 2)
	equal(seen.yours, 0)
	equal(WorldBoss.message(machine, start, "b").yours, 1)
end)

test("only timing counts, and the server's clock decides it", function()
	local machine, start = arrived()
	local _, result = hit(machine, start, "a", { held = 0.6, serverHeld = 0.6 })
	equal(result.quality, "perfect")
	equal(result.points, world.points.perfect)
	_, result = hit(machine, start, "b", { held = 0.45, serverHeld = 0.5 })
	equal(result.quality, "good")
	_, result = hit(machine, start, "c", { held = 0.6, serverHeld = 0.1 })
	equal(result.quality, "tap", "lied about it")
	_, result = hit(machine, start, "d", { held = 0.6 })
	equal(result.quality, "tap", "never pressed")
end)

test("forged and early strikes are refused and change nothing", function()
	local machine, start = arrived()
	local function refused(expected: string, now: number, who: any, changes: any)
		local ok, reason, event = hit(machine, now, who, changes)
		equal(ok, false, expected)
		equal(reason, expected)
		equal(event, nil)
	end
	refused("bad", start, "a", { held = "0.6" })
	refused("bad", start, "a", { held = 0 / 0 })
	refused("bad", start, "a", { held = -1 })
	refused("bad", start, "a", { key = 7 })
	refused("gone", start, "a", { key = "world99" })
	refused("far", start, "a", { distance = world.reach + 1 })
	refused("pending", start, "a", { pending = true })
	-- a table cannot hold a nil change
	local ok, reason = WorldBoss.strike(machine, start, { who = "a", key = machine.key, held = 0, serverHeld = nil, distance = nil, pending = false })
	equal(ok, false)
	equal(reason, "far", "dead or gone")
	equal(next(machine.fighters), nil)
	equal((hit(machine, start, "a", { distance = world.reach })), true)
	refused("busy", start + world.strikeEvery - 0.01, "a")
	equal(machine.damage, 1)
	equal((hit(machine, start + world.strikeEvery, "a")), true)
	local before = WorldBoss.new(context(), 0)
	equal(select(2, hit(before, 1, "a")), "gone")
	WorldBoss.ring(before, 5)
	WorldBoss.step(before, 1, 1)
	equal(select(2, hit(before, 2, "a")), "gone", "only the bell has rung")
end)

test("it falls when its health is gone, and three strikes earn the soul", function()
	local machine, start = arrived()
	hits(machine, start, "helper", world.minStrikes)
	hits(machine, start, "passer-by", world.minStrikes - 1)
	-- what is left after those two falls to the third player
	local rest = world.hpPerPlayer * 3 - world.minStrikes * 2 + 1
	local now, event = hits(machine, start, "main", rest)
	equal(event.phase, "fallen")
	equal(event.earned.helper, true)
	equal(event.earned.main, true)
	equal(event.earned["passer-by"], nil)
	equal(event.earned.watcher, nil)
	equal(select(2, hit(machine, now + 5, "helper", { key = event.key })), "gone")
	equal(WorldBoss.step(machine, start + world.life + world.grace, 1), nil, "it does not leave as well")
end)

test("one player alone can do it well within the time", function()
	local machine, start = arrived()
	local now, event = hits(machine, start, "solo", world.hpPerPlayer)
	equal(event.phase, "fallen")
	equal(event.earned.solo, true)
	assert(now - start < world.life / 2, "easily")
end)

test("time running out and the last hit give exactly one ending", function()
	local machine, start = arrived()
	hits(machine, start, "a", world.hpPerPlayer - 1)
	local last = start + world.life + world.grace
	local ok, _, event = hit(machine, last, "a")
	equal(ok, true, "in time to the very end")
	equal(event.phase, "fallen")
	equal(WorldBoss.step(machine, last, 1), nil)

	machine, start = arrived()
	hits(machine, start, "a", world.hpPerPlayer - 1)
	last = start + world.life + world.grace
	equal((WorldBoss.step(machine, last, 1) :: any).phase, "left")
	equal(select(2, hit(machine, last, "a")), "gone")

	machine, start = arrived()
	equal(select(2, hit(machine, start + world.life + world.grace + 0.1, "a")), "gone", "late, before the next step")
end)

test("a player who leaves takes along only what they had still to do", function()
	local machine, start = arrived()
	hits(machine, start, "a", 2)
	hits(machine, start, "b", 1)
	local event: any = WorldBoss.leave(machine, "b")
	equal(event.phase, "here")
	local message = WorldBoss.message(machine, start, "a")
	equal(message.max, world.hpPerPlayer + 1)
	equal(message.hp, world.hpPerPlayer - 2, "exactly a's own share is left")
	equal(message.players, 1)
	equal(WorldBoss.leave(machine, "b"), nil, "only once")
	equal(WorldBoss.leave(machine, "stranger"), nil)
	-- back again: the share returns with the strikes
	local _, result = hit(machine, start + 10, "b")
	equal(result.yours, 2)
	equal(result.max, world.hpPerPlayer * 2)
	equal(result.hp, world.hpPerPlayer * 2 - 4)
end)

test("a leaving can be what makes it fall, for those who stayed", function()
	local machine, start = arrived()
	hits(machine, start, "idle", 1)
	hits(machine, start, "a", world.hpPerPlayer)
	local event: any = WorldBoss.leave(machine, "idle")
	equal(event.phase, "fallen")
	equal(event.earned.a, true)
	equal(event.earned.idle, nil)
end)

test("somebody who left before the end earns nothing", function()
	local machine, start = arrived()
	hits(machine, start, "gone", world.minStrikes)
	hits(machine, start, "a", 1)
	WorldBoss.leave(machine, "gone")
	local _, event = hits(machine, start + 20, "a", world.hpPerPlayer - 1)
	equal(event.phase, "fallen")
	equal(event.earned.gone, nil)
	equal(event.earned.a, true)
end)

test("when all who fought it are gone, the next one finds it fresh", function()
	local machine, start = arrived()
	hits(machine, start, "a", 4)
	equal((WorldBoss.leave(machine, "a") :: any).phase, "here")
	local message = WorldBoss.message(machine, start + 10, "b")
	equal(message.hp, world.hpPerPlayer)
	equal(message.max, world.hpPerPlayer)
	local _, result = hit(machine, start + 10, "b")
	equal(result.hp, world.hpPerPlayer - 1)
end)

test("health changed in the dev menu counts for those who join afterwards", function()
	local machine, start = arrived()
	hit(machine, start, "a")
	local before = world.hpPerPlayer
	world.hpPerPlayer = 10
	local _, result = hit(machine, start, "b")
	world.hpPerPlayer = before
	equal(result.max, before + 10)
end)

test("the soul is worth twice the best normal creature its owner has beaten", function()
	local jelly = Rules.species(Config, FOREST.species[1])
	local golem = Rules.species(Config, FOREST.species[#FOREST.species])
	local scarab = Rules.species(Config, DESERT.species[1])
	local catch = Rules.makeWorldCatch(Config, "1", FOX, 1, {})
	equal(catch.gold, jelly.gold * world.worth, "a beginner's is small")
	equal(catch.absorb, jelly.absorb * world.worthPower)
	equal(catch.retire, catch.absorb / 2)
	equal(catch.size, world.size)
	equal(catch.species, FOX)
	assert(catch.absorb < Config.start.power / 2, "never a jump for a newcomer")
	local seals: { [string]: boolean } = {}
	for _, species in FOREST.species do
		seals[species] = true
	end
	seals[FOREST.boss] = true
	equal(Rules.makeWorldCatch(Config, "1", FOX, 1, seals).gold, golem.gold * world.worth, "bosses do not count")
	seals[scarab.id] = true
	equal(Rules.makeWorldCatch(Config, "1", FOX, 4, seals).absorb, scarab.absorb * world.worthPower * Config.rarities[4].absorb)
	equal(Rules.makeWorldCatch(Config, "1", FOX, 4, seals).gold, scarab.gold * world.worth * Config.rarities[4].gold)
end)

test("the size is for looks only", function()
	local before = world.size
	world.size = 1
	local small = Rules.makeWorldCatch(Config, "1", FOX, 3, {})
	world.size = before
	local giant = Rules.makeWorldCatch(Config, "1", FOX, 3, {})
	equal(small.gold, giant.gold)
	equal(small.absorb, giant.absorb)
end)

test("the soul is rolled at the normal odds and leaves the guarantee alone", function()
	local ctx = context(0.9, 0.62)
	local profile = Session.new(ctx)
	equal(Session.earnWorld(ctx, profile, FOX).rarity, 3)
	equal(profile.rolled, 0)
	equal(profile.catches, 1)
	equal(profile.pending.species, FOX)
	equal(profile.seen[Rules.seenKey(FOX, 3, world.size)], true)
	equal((Session.choose(ctx, profile, "1", "absorb")), true)
	equal(profile.power, Config.start.power + Rules.makeWorldCatch(Config, "1", FOX, 3, {}).absorb)
end)

test("the book leaves world bosses out", function()
	local ctx = context()
	local profile = Session.new(ctx)
	Session.earnWorld(ctx, profile, FOX)
	local entries, found = Rules.book(Config, profile.seen)
	equal(entries[FOX], nil)
	equal(found, 0)
end)

test("a soul earned while another waits is handed over next, oldest first", function()
	local ctx = context()
	local profile = Session.new(ctx)
	Session.strike(ctx, profile, "JellySpirit", 0)
	Session.earnWorld(ctx, profile, FOX)
	Session.earnWorld(ctx, profile, FOX)
	equal(profile.pending.species, "JellySpirit")
	equal(#profile.queue, 2)
	equal((Session.choose(ctx, profile, "2", "absorb")), false, "not its turn yet")
	equal((Session.choose(ctx, profile, "1", "absorb")), true)
	equal(profile.pending.id, "2")
	equal(Session.snapshot(ctx, profile).pending.id, "2")
	equal(select(2, Session.strike(ctx, profile, "JellySpirit", 0)), "pending")
	Session.choose(ctx, profile, "2", "absorb")
	Session.choose(ctx, profile, "3", "absorb")
	equal(profile.pending, nil)
	equal((Session.strike(ctx, profile, "JellySpirit", 0)), true)
end)

test("one of each on a farm: a second one replaces the first, even with room to spare", function()
	local ctx = context(0, 0.9)
	local profile = Session.new(ctx)
	Session.strike(ctx, profile, "JellySpirit", 0)
	Session.choose(ctx, profile, "1", "farm")
	local fox = Session.earnWorld(ctx, profile, FOX)
	equal((Session.choose(ctx, profile, fox.id, "farm")), true, "the first just moves in")
	local second = Session.earnWorld(ctx, profile, FOX)
	for _, other in { "1", "nobody", 5 } :: { any } do
		local ok, reason = Session.choose(ctx, profile, second.id, "farm", other)
		equal(ok, false)
		equal(reason, "one")
	end
	local ok, reason = Session.choose(ctx, profile, second.id, "farm")
	equal(ok, false)
	equal(reason, "one")
	equal(profile.pending.id, second.id, "still to be chosen")
	local power = profile.power
	equal((Session.choose(ctx, profile, second.id, "farm", fox.id)), true)
	equal(profile.power, power + fox.retire)
	equal(#profile.residents, 2)
	equal(profile.residents[2].id, second.id)
	equal(profile.residents[1].id, "1")
end)

test("on a full farm the first one replaces anybody, the second only the first", function()
	local ctx = context()
	local profile = Session.new(ctx)
	for _ = 1, profile.slots do
		Session.strike(ctx, profile, "JellySpirit", 0)
		Session.choose(ctx, profile, profile.pending.id, "farm")
	end
	local fox = Session.earnWorld(ctx, profile, FOX)
	equal(select(2, Session.choose(ctx, profile, fox.id, "farm")), "full")
	equal(select(2, Session.choose(ctx, profile, fox.id, "farm", "nobody")), "bad")
	equal((Session.choose(ctx, profile, fox.id, "farm", profile.residents[2].id)), true)
	local second = Session.earnWorld(ctx, profile, FOX)
	equal(select(2, Session.choose(ctx, profile, second.id, "farm", profile.residents[1].id)), "one")
	equal((Session.choose(ctx, profile, second.id, "farm", fox.id)), true)
	-- a normal creature may still take its place
	Session.strike(ctx, profile, "JellySpirit", 0)
	equal((Session.choose(ctx, profile, profile.pending.id, "farm", second.id)), true)
end)

test("who may make room", function()
	local fox = Rules.makeWorldCatch(Config, "f", FOX, 1, {})
	local jelly = Rules.makeCatch(Config, "j", "JellySpirit", 1, 1)
	equal(Rules.makeRoom(Config, {}, 3, FOX), nil)
	equal(Rules.makeRoom(Config, { fox, jelly }, 3, "JellySpirit"), nil)
	local only = Rules.makeRoom(Config, { jelly, fox }, 3, FOX) :: any
	equal(#only, 1)
	equal(only[1], fox)
	equal(#(Rules.makeRoom(Config, { jelly, fox }, 2, "WildBoar") :: any), 2)
end)

test("a resident grows when its owner beats something new, and only then", function()
	local ctx = context()
	local profile = Session.new(ctx)
	profile.power = 1e9
	local fox = Session.earnWorld(ctx, profile, FOX)
	Session.choose(ctx, profile, fox.id, "farm")
	Session.strike(ctx, profile, FOREST.species[1], 0)
	Session.choose(ctx, profile, profile.pending.id, "farm")
	equal(profile.residents[1].gold, fox.gold)
	local jellyGold = profile.residents[2].gold
	local _, result = Session.strike(ctx, profile, FOREST.species[2], 0)
	equal(result.firstWin, true)
	local grown = Rules.makeWorldCatch(Config, fox.id, FOX, fox.rarity, profile.seals)
	assert(grown.gold > fox.gold, "worth more")
	for _, key in { "id", "species", "rarity", "size", "gold", "absorb", "retire" } do
		equal((profile.residents[1] :: any)[key], (grown :: any)[key], key)
	end
	equal(profile.residents[2].gold, jellyGold)
	equal(Rules.publicFarm(profile.residents)[1].gold, grown.gold)
end)

test("other players can see one on a farm", function()
	local shown = Rules.publicFarm({ Rules.makeWorldCatch(Config, "7", FOX, 2, {}) })
	local read = Rules.readFarm(Config, shown)
	equal(#read, 1)
	equal(read[1].species, FOX)
	shown[1].species = "Nobody"
	equal(#Rules.readFarm(Config, shown), 0)
end)

test("every number of the world boss is in the dev menu", function()
	local byPath = DevSpecs.index(DevSpecs.list(Config))
	local function check(list: any, path: string)
		for key, value in list do
			if type(value) == "number" then
				local spec = byPath[`{path}.{key}`]
				assert(spec, `missing {path}.{key}`)
				equal(spec.group, "World boss")
			end
		end
	end
	check(world, "world")
	check(world.points, "world.points")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("world tests failed", 0)
end
