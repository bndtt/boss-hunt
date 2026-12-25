-- tools/bin/luau tests/new_regions.luau
-- The numbers of Underwater and Heaven against the rules the first three regions follow.
local Config = require("../src/shared/Config")
local Rules = require("../src/shared/Rules")
local Session = require("../src/server/Session")

local failed = 0
local function check(label: string, pass: boolean)
	if not pass then
		failed += 1
		print(`FAIL {label}`)
	end
end

check("all five are open", #Config.regions == 5 and #Config.species == 30 and #Config.weapons == 12)

for index = 2, #Config.weapons do
	local low, high = Config.weapons[index - 1], Config.weapons[index]
	check(`{high.id} is stronger than {low.id}`, high.damage > low.damage)
end
for index = 2, #Config.species do
	local low, high = Config.species[index - 1], Config.species[index]
	local entry = index > 6 and (index - 1) % 6 == 0
	check(`{high.id} hp`, high.hp >= low.hp * (if entry then 1.2 else 1.5))
	check(`{high.id} absorb`, high.absorb > low.absorb)
	check(`{high.id} gold`, high.gold > low.gold)
end
for number = 4, 5 do
	local region = Config.regions[number]
	check(`{region.id} asks for more power than the one before`, region.power > Config.regions[number - 1].power)
	check(`{region.id}'s boss gives a weapon`, Rules.rewardBoss(Config, region.reward) == region.boss)
	local jumps, boss = 0, Rules.species(Config, region.boss).hp / Rules.species(Config, region.species[5]).hp
	for step = 2, 5 do
		jumps = math.max(jumps, Rules.species(Config, region.species[step]).hp / Rules.species(Config, region.species[step - 1]).hp)
	end
	check(`{region.id}'s boss is its biggest jump`, boss > jumps)
end

local ctx = { cfg = Config, rules = Rules, random = math.random }
local profile = Session.new(ctx)
profile.power = 1e15
for number, region in Config.regions do
	local list = table.clone(region.species)
	table.insert(list, region.boss)
	for _, species in list do
		local ok, result = Session.strike(ctx, profile, species, 0)
		check(`{species} can be beaten in road order`, ok and result.win)
		Session.choose(ctx, profile, result.catch.id, "absorb")
	end
	check(`{region.reward} is won`, profile.owned[region.reward] == true)
end
check("numbers stay whole", profile.power % 1 == 0 and profile.power < 2 ^ 53)

print(if failed == 0 then "all passed" else `{failed} failed`)
if failed > 0 then
	error("new regions")
end
