-- Plays a whole Forest run through the real server requests, as a client would, and reports what happened.
--   python3 tools/check.py forest_run      (Play must be running on a fresh session)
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
local region, beyond = C.regions[1], C.regions[2]
local reward = region.reward
local st = N.GetState:InvokeServer()
if st.catches == 0 then
	local _, why = N.Strike:InvokeServer(region.boss, 0)
	expect("boss is sealed at the start", why, "sealed")
	local ok, r = N.Strike:InvokeServer(region.species[5], 0)
	expect("a too weak strike is answered", ok, true)
	expect("a too weak strike loses", ok and r.win, false)
	task.wait(0.8)
	expect("unknown species", select(2, N.Strike:InvokeServer("Nope", 0)), "bad")
	expect("species in no region", select(2, N.Strike:InvokeServer("BullDemon", 0)), "sealed")
	expect("closed region species", select(2, N.Strike:InvokeServer(beyond.species[1], 0)), "sealed")
	expect("made-up rare id", select(2, N.Strike:InvokeServer(region.species[1], 0, "rare999")), "gone")
	expect("weapon while poor", select(2, N.Buy:InvokeServer("weapon", "SunSpear")), "poor")
	expect("reward weapon is not for sale", (N.Buy:InvokeServer("weapon", reward)), false)
end
local did = {}
while os.clock() - t0 < 52 and not st.seals[region.boss] do
	if st.pending then
		local c = st.pending
		if not did.pending then
			did.pending = true
			task.wait(0.8)
			expect("strike with a soul waiting", select(2, N.Strike:InvokeServer(region.species[1], 0)), "pending")
		end
		local mode = if #st.residents < st.slots then "farm" else "absorb"
		if mode == "absorb" and not did.full then
			did.full = true
			expect("farm when full", select(2, N.Choose:InvokeServer(c.id, "farm")), "full")
			local old = st.residents[1]
			expect("replace a resident", (N.Choose:InvokeServer(c.id, "farm", old.id)), true)
			local now = N.GetState:InvokeServer()
			expect("replaced resident pays half", now.power - st.power, old.retire)
			local gone = now.residents[1]
			expect("retire", (N.Retire:InvokeServer(gone.id)), true)
			expect("retire pays half", N.GetState:InvokeServer().power - now.power, gone.retire)
		else
			local ok, why = N.Choose:InvokeServer(c.id, mode)
			if not ok then expect("choose " .. mode, why, true) end
			if mode == "absorb" and not did.absorb then
				did.absorb = true
				expect("absorb pays in full", N.GetState:InvokeServer().power - st.power, c.absorb)
			end
		end
	end
	for _, w in C.weapons do
		if w.price and not st.owned[w.id] and st.gold >= w.price then
			say("     bought", w.id, N.Buy:InvokeServer("weapon", w.id), "at catch", st.catches)
		end
	end
	st = N.GetState:InvokeServer()
	local goal = R.nextGoal(C, region.id, st.seals)
	local target = goal
	if not (goal and R.damage(C, st.power, st.weapon, "perfect") >= R.species(C, goal).hp) then
		for _, id in region.species do
			if R.damage(C, st.power, st.weapon, "perfect") >= R.species(C, id).hp then target = id end
		end
	end
	N.Hold:FireServer(target)
	task.wait(0.6)
	local lit = st.seals[target]
	local ok, r = N.Strike:InvokeServer(target, 0.6)
	if not ok and r ~= "busy" then expect("strike " .. target, r, true) end
	task.wait(0.2)
	st = N.GetState:InvokeServer()
	if ok and r.win and not lit then
		say("     first", target, "at catch", st.catches, "power", math.floor(st.power), r.quality)
		expect("its seal is lit", st.seals[target], true)
		if target == region.boss then
			expect("first king", r.firstKing, true)
			expect("the king gives the weapon", r.reward, reward)
			expect("owns the reward weapon", st.owned[reward], true)
		end
	end
end
if st.seals[region.boss] then
	if st.pending then expect("absorb the king", (N.Choose:InvokeServer(st.pending.id, "absorb")), true) end
	expect("equip the reward weapon", (N.Equip:InvokeServer(reward)), true)
	expect("it is equipped", N.GetState:InvokeServer().weapon, reward)
end
say("now: power", math.floor(st.power), "gold", math.floor(st.gold), "+" .. st.goldPerSec, "/s farm", #st.residents, "catches", st.catches, "king", st.seals[region.boss] == true)
say(bad, "bad")
return table.concat(log, "\n")
