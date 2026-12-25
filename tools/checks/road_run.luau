-- Plays on from the first region through every later one, through the real server requests, and reports what happened.
--   python3 tools/check.py road_run      (Play running; after forest_run, or on a fresh session, which plays the first
--   region too. Run again until the last boss falls)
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
local first, last = C.regions[1], C.regions[#C.regions]
-- the pause between wins is for people; this script would spend its whole time waiting
N.Dev:InvokeServer("timing.winCooldown", 0)
N.Dev:InvokeServer("timing.bossCooldown", 0)
local Layout = require(RS.Shared.Layout)
-- the server only accepts a strike from beside the creature
local function visit(species)
	local region, step = R.place(C, species)
	local spot = if step and region.species[step] == species then (Layout.herd(region.id, step)) else Layout.boss(region.id).Position + Vector3.new(0, 0, 30)
	game.Players.LocalPlayer.Character:PivotTo(CFrame.new(spot + Vector3.new(0, 4, 0)))
	task.wait(0.35)
end
-- how far along the road the region of a creature is
local function along(species)
	return table.find(C.regions, (R.place(C, species)))
end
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
	visit(species)
	task.wait(0.45)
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
	if goal and not R.strikeRefusal(C, goal, st) and damage(st, "perfect") >= R.species(C, goal).hp then return goal, region end
	local target = first.species[1]
	for _, entry in C.regions do
		for _, id in entry.species do
			if not R.strikeRefusal(C, id, st) and damage(st, "perfect") >= R.species(C, id).hp then target = id end
		end
		if entry == region then break end
	end
	return target, region
end

local st = N.GetState:InvokeServer()
if not st.seals[first.boss] and st.catches == 0 then
	for i = 2, #C.regions do
		local entry = C.regions[i]
		visit(entry.species[1])
		expect(`{entry.id} is closed at the start`, select(2, N.Strike:InvokeServer(entry.species[1], 0)), "sealed")
		visit(entry.boss)
		expect("so is its boss", select(2, N.Strike:InvokeServer(entry.boss, 0)), "sealed")
	end
end

-- true from the moment a later region opens until its first seal is lit
local function justArrived(i)
	if not R.regionOpen(C, C.regions[i].id, st) then return false end
	for _, id in C.regions[i].species do
		if st.seals[id] then return false end
	end
	return true
end

local did = {}
while os.clock() - t0 < 46 and not st.seals[last.boss] do
	for i = 2, #C.regions do
		local entry = C.regions[i]
		if not did[entry.id] and not st.pending and justArrived(i) then
			did[entry.id] = true
			expect(`{entry.boss} is sealed on arrival`, select(2, strike(entry.boss, 0)), "sealed")
			if C.regions[i + 1] then
				visit(C.regions[i + 1].species[1])
				task.wait(0.5)
				expect(`{C.regions[i + 1].id} is still closed`, select(2, N.Strike:InvokeServer(C.regions[i + 1].species[1], 0)), "sealed")
			end
			local far = entry.species[#entry.species]
			if damage(st, "tap") < R.species(C, far).hp then
				local ok, r = strike(far, 0)
				expect(`the open {entry.id} answers`, ok, true)
				expect("a too weak strike loses", ok and r.win, false)
			end
			visit(entry.species[1])
			task.wait(0.5)
			expect("made-up rare id", select(2, N.Strike:InvokeServer(entry.species[1], 0, "rare999")), "gone")
			say("     arrived in", entry.id, "power", math.floor(st.power), "weapon", st.weapon, "first creature", R.hint(C, st.power, st.weapon, entry.species[1]))
			st = N.GetState:InvokeServer()
		end
	end

	if st.pending then
		local c = st.pending
		local mode, replaced = "absorb", nil
		if #st.residents < st.slots then
			mode = "farm"
		else
			-- swap the farm over: the first soul that out-earns a resident from an earlier region takes its place
			for _, resident in st.residents do
				if along(c.species) > along(resident.species) and c.gold > resident.gold then
					mode, replaced = "farm", resident
					break
				end
			end
		end
		local ok, why = N.Choose:InvokeServer(c.id, mode, replaced and replaced.id)
		local id = R.place(C, c.species).id
		if not ok then
			expect("choose " .. mode, why, true)
		elseif replaced and not did["swap" .. id] then
			did["swap" .. id] = true
			expect(`swapping in a {id} creature raises the farm's gold`, N.GetState:InvokeServer().goldPerSec > st.goldPerSec, true)
		end
	end
	for _, w in C.weapons do
		if w.price and not st.owned[w.id] and st.gold >= w.price then
			say("     bought", w.id, N.Buy:InvokeServer("weapon", w.id), "at catch", st.catches)
		end
	end
	local best = R.weapon(C, st.weapon)
	for _, w in C.weapons do
		if st.owned[w.id] and w.damage > best.damage then best = w end
	end
	if best.id ~= st.weapon then
		N.Equip:InvokeServer(best.id)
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
