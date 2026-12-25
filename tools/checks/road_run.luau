-- Plays on from the Forest through every later region, through the real server requests, and reports what happened.
--   python3 tools/check.py road_run      (Play running; after forest_run, or on a fresh session, which plays the Forest
--   too. Run again until the last boss falls)
local RS = game:GetService("ReplicatedStorage").BossHunt
local N, C, R = RS.Net, require(RS.Shared.Config), require(RS.Shared.Rules)
local log, bad, t0 = {}, 0, os.clock()
local function say(...)
	local t = { ... }
	for i, v in t do t[i] = tostring(v) end
	log[#log + 1] = table.concat(t, " ")
end
local function expect(label, got, want)
	if got ~= want then bad += 1 end
	say(if got == want then "ok  " else "BAD ", label, if got == want then "" else `got {got}, wanted {want}`)
end
local forest, desert, last = C.regions[1], C.regions[2], C.regions[#C.regions]
local rares = {}
local listening = N.Rare.OnClientEvent:Connect(function(rare, gone)
	if rare then
		expect(`rare {rare.id} in {rare.region} has an id of its own`, rares[rare.id], nil)
		rares[rare.id] = true
	else
		expect("a leaving rare names itself", type(gone), "string")
	end
end)

local function damage(st, quality)
	return R.damage(C, st.power, st.weapon, quality)
end

local function strike(species, held)
	task.wait(0.8)
	N.Hold:FireServer(species)
	task.wait(held)
	return N.Strike:InvokeServer(species, held)
end

local function weapons(st)
	local list = {}
	for id in st.owned do list[#list + 1] = id end
	table.sort(list)
	return table.concat(list, ",")
end

-- the next dark seal or the boss if a perfect hit takes it, else the strongest creature it takes anywhere open
local function pick(st)
	local region = R.currentRegion(C, st.seals)
	local goal = R.nextGoal(C, region.id, st.seals)
	if goal and damage(st, "perfect") >= R.species(C, goal).hp then return goal, region end
	local target = forest.species[1]
	for _, entry in C.regions do
		for _, id in entry.species do
			if damage(st, "perfect") >= R.species(C, id).hp then target = id end
		end
		if entry == region then break end
	end
	return target, region
end

local st = N.GetState:InvokeServer()
local untouched = true
for _, id in desert.species do
	if st.seals[id] then untouched = false end
end
if not st.seals[forest.boss] and st.catches == 0 then
	expect("Desert is closed at the start", select(2, N.Strike:InvokeServer(desert.species[1], 0)), "sealed")
	expect("so is its boss", select(2, N.Strike:InvokeServer(desert.boss, 0)), "sealed")
end

local did = {}
while os.clock() - t0 < 46 and not st.seals[last.boss] do
	if st.seals[forest.boss] and untouched and not did.arrival and not st.pending then
		did.arrival = true
		expect("Desert boss is sealed on arrival", select(2, strike(desert.boss, 0)), "sealed")
		local far = desert.species[#desert.species]
		if damage(st, "tap") < R.species(C, far).hp then
			local ok, r = strike(far, 0)
			expect("the open Desert answers", ok, true)
			expect("a too weak strike loses", ok and r.win, false)
		end
		task.wait(0.8)
		expect("made-up rare id", select(2, N.Strike:InvokeServer(desert.species[1], 0, "rare999")), "gone")
		say("     arrived: power", math.floor(st.power), "weapon", st.weapon, "first Desert creature", R.hint(C, st.power, st.weapon, desert.species[1]))
		st = N.GetState:InvokeServer()
	end

	if st.pending then
		local c = st.pending
		local mode, replaced = "absorb", nil
		if #st.residents < st.slots then
			mode = "farm"
		elseif table.find(desert.species, c.species) then
			-- swap the farm over: the first Desert soul that out-earns a Forest resident takes its place
			for _, resident in st.residents do
				if not table.find(desert.species, resident.species) and c.gold > resident.gold then
					mode, replaced = "farm", resident
					break
				end
			end
		end
		local ok, why = N.Choose:InvokeServer(c.id, mode, replaced and replaced.id)
		if not ok then
			expect("choose " .. mode, why, true)
		elseif replaced and not did.swap then
			did.swap = true
			expect("swapping in a Desert creature raises the farm's gold", N.GetState:InvokeServer().goldPerSec > st.goldPerSec, true)
		end
	end
	for _, w in C.weapons do
		if w.price and not st.owned[w.id] and st.gold >= w.price then
			say("     bought", w.id, N.Buy:InvokeServer("weapon", w.id), "at catch", st.catches)
		end
	end
	if forest.reward and st.owned[forest.reward] and st.weapon ~= forest.reward then
		N.Equip:InvokeServer(forest.reward)
	end

	st = N.GetState:InvokeServer()
	local target, region = pick(st)
	local lit = st.seals[target]
	local owned = weapons(st)
	local ok, r = strike(target, 0.6)
	if not ok and r ~= "busy" then expect("strike " .. target, r, true) end
	task.wait(0.1)
	st = N.GetState:InvokeServer()
	if ok and r.win and not lit then
		say("     first", target, "at catch", st.catches, "power", math.floor(st.power), r.quality)
		expect("its seal is lit", st.seals[target], true)
		if target == region.boss then
			expect(`first win over {target}`, r.firstKing, true)
			expect("its reward", r.reward, region.reward)
			if not region.reward then
				expect("no new weapon from it", weapons(st), owned)
			end
		end
	end
end

if st.seals[last.boss] then
	if st.pending then expect("absorb the last boss", (N.Choose:InvokeServer(st.pending.id, "absorb")), true) end
	for _, entry in C.regions do
		local ok, r = strike(entry.boss, 0.6)
		expect(`{entry.boss} can be beaten again`, ok and r.win, true)
		if ok and r.win then
			expect("not a first win", r.firstKing, false)
			expect("no second reward", r.reward, nil)
			expect("absorb it", (N.Choose:InvokeServer(r.catch.id, "absorb")), true)
		end
	end
	st = N.GetState:InvokeServer()
end
listening:Disconnect()
say("now: power", math.floor(st.power), "gold", math.floor(st.gold), "+" .. st.goldPerSec, "/s farm", #st.residents, "catches", st.catches, "region", R.currentRegion(C, st.seals).id, "done", st.seals[last.boss] == true)
say(bad, "bad")
return table.concat(log, "\n")
