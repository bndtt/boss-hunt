-- How the creatures of the regions from the Big Dig on move: as MOVES in fx/Creatures, which explains the arguments and hands
-- over its helpers. The fourth such file: a test hands every file over as one argument, 128 KB at most.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local TWO = { { "legL", 0 }, { "legR", math.pi } }

-- 0 outside from..to, a soft hill between them.
local function wave(x: number, from: number, to: number): number
	return if x > from and x < to then sin((x - from) / (to - from) * math.pi) ^ 2 else 0
end
-- 0 outside from..to, 1 between them, soft at both ends; k = how quickly it gets there
local function hold(x: number, from: number, to: number, k: number): number
	local v = math.clamp(math.min(x - from, to - x) * k, 0, 1)
	return v * v * (3 - 2 * v)
end

return function(kit: any): { [string]: Move }
	local A, T, legs, raised, sweep = kit.A, kit.T, kit.legs, kit.raised, kit.sweep
	local gait, HOP, strideOf = kit.gait, kit.HOP, kit.stride
	-- caterpillar tracks from tracks() in dig_kit: the straight runs slide by one plate and start again, the end wheels turn
	local function roll(p: Pose, name: string, way: number, pitch: number, radius: number, up: number)
		local slip = way % pitch
		p[name .. "Low"], p[name .. "Top"] = T(0, up, slip), T(0, up, -slip)
		p[name .. "F"] = T(0, up, 0) * A(-math.deg(way / radius), 0, 0)
		p[name .. "B"] = p[name .. "F"]
	end
	return {
		JackHamster = function(t, w, p, g)
			-- drills. Stops, looks whether anybody has noticed. Drills. It does not get off the drill to walk
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.JackHamster.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.14 % 1
			local look = hold(round, 0.62, 1, 9) * calm
			local drill = (1 - look) * calm + (if flying then 0 else w * 0.7)
			local buzz = sin(t * 47) * drill
			local rise = air * 3.6
			p.drill = T(sin(t * 39) * 0.05 * drill, buzz * 0.1, slide) * A(push * 9 * w - air * 4, sin(t * 0.6) * 10 * calm, sin(t * 0.8) * 3 * calm)
			p.bit = T(0, -buzz * 0.22 - air * 0.25, 0)
			p.body = T(0, math.abs(buzz) * 0.1 + (w - air) * -0.25 * w, 0) * A(-push * 6, 0, sin(t * 1.1) * 2 * calm)
			p.head = T(0, buzz * 0.09, 0) * A(look * 9 - air * 7 + sin(t * 1.3) * 2, look * sin(t * 1.5) * 28, sin(t * 0.9) * 4 * calm)
			local jelly = sin(t * 41 + 1) * drill
			p.cheekR, p.cheekL = T(0.05 * jelly, 0.14 * jelly - push * 0.2, 0) * A(0, 0, jelly * 1.2 + air * 5), T(-0.05 * jelly, 0.14 * jelly - push * 0.2, 0) * A(0, 0, -jelly * 1.2 - air * 5)
			p.earR, p.earL = A(sin(t * 2.1) * 5 - air * 12, 0, -look * 6), A(sin(t * 2.1 + 1) * 5 - air * 12, 0, look * 6)
			p.pack = T(0, -buzz * 0.08, 0) * A(push * 4, 0, 0)
			-- what it has chipped off stays on the ground
			p.chips = T(0, math.abs(sin(t * 23)) * 0.3 * drill * calm - rise, slide) * A(0, sin(t * 0.6) * 10 * calm, 0)
			return rise, 0
		end,
		Inchworm = function(t, w, p, g)
			-- front feet down, back feet up to them, front feet on. That was one. When it stands it lifts its head and reckons
			local calm = 1 - w
			local u = g / (2 * math.pi) % 1
			local LINK, GROUND, REST, TOP = 4.8, 1.62, { -46, -30.36, -15.18, 0, 15.18, 30.36, 46 }, 8.756
			local arch = 12 + 62 * (0.5 - 0.5 * cos(u * 2 * math.pi))
			local first, second = wave(u, 0, 0.5) * w, wave(u, 0.5, 1) * w
			local nod, sway = sin(t * 0.8), sin(t * 0.5)
			local stand = { -34 + nod * 8, -20 + nod * 6, -6 + nod * 4, 8 + sin(t * 0.8 - 0.4) * 2, 26 - nod * 1.5, 48, 66 }
			local at, turn = {}, {}
			for i = 1, 7 do
				at[i] = stand[i] * calm + arch * REST[i] / 46 * w
			end
			at[1] += second * 13
			at[7] -= first * 13
			for i = 1, 7 do
				turn[i] = at[i] - REST[i]
			end
			local function high(a: number, b: number): number
				local sum = 0
				for i = a, b do
					sum += LINK * sin(math.rad(math.abs(at[i])))
				end
				return sum
			end
			local back, front = GROUND + high(5, 7) + LINK / 2 * sin(math.rad(at[4])), GROUND + high(1, 3)
			local y = if u < 0.5 then back + (front - back) * w else back
			-- one end stands still while the other one moves
			local function long(a: number): number
				return LINK * (1 + 2 * (cos(math.rad(a)) + cos(math.rad(a * 0.66)) + cos(math.rad(a * 0.33))))
			end
			local most, least, now = long(12), long(74), long(arch)
			local off = (if u < 0.5 then (most - now) / 2 else now / 2 + most / 2 - least) - u * (most - least)
			p.link3 = T(0, y - TOP, -off * w) * A(0, sway * 9 * calm + 24 * calm, 0) * A(turn[4], 0, 0)
			p.link2, p.link1, p.link0 = A(turn[3] - turn[4], sway * 7 * calm, 0), A(turn[2] - turn[3], sway * 8 * calm, 0), A(turn[1] - turn[2], sway * 8 * calm, 0)
			p.link4, p.link5, p.link6 = A(turn[5] - turn[4], 0, 0), A(turn[6] - turn[5], 0, 0), A(turn[7] - turn[6], 0, 0)
			p.head = A(-turn[1] + 4 + sin(t * 1.2) * 5 - second * 6, sin(t * 0.7) * 16 * calm, sin(t * 0.9) * 9 * calm)
			p.feetF, p.feetB = A(-turn[1] + calm * (12 + sin(t * 2.4) * 8), 0, 0), A(-turn[7], 0, 0)
			local tick = math.max(0, sin(t * 1.6)) ^ 6 * calm
			p.penR, p.penL = A(sin(t * 1.9) * 7 - w * 8, 0, -tick * 14 + sin(t * 1.3) * 4), A(sin(t * 1.9 + 1) * 7 - w * 8, 0, tick * 14 + sin(t * 1.3 + 1) * 4)
			return 0, 0
		end,
		MixedFeelings = function(t, w, p, g)
			-- three moods, three seconds each. It means every one of them
			local calm = 1 - w
			local way = g / (2 * math.pi) * (gait.MixedFeelings.stride or 0)
			local x = t * 0.26
			local turn = math.clamp((x % 1 - 0.66) / 0.34, 0, 1)
			turn = turn * turn * (3 - 2 * turn)
			local mood, now = math.floor(x) % 3, 1 - turn
			local joy = if mood == 0 then now elseif mood == 2 then turn else 0
			local sad = if mood == 1 then now elseif mood == 0 then turn else 0
			local rage = 1 - joy - sad
			local yaw = (math.floor(x) + turn) * 120
			local hop = math.abs(sin(t * 3.4)) * joy
			local bump = w * sin(g * 3) * 0.12
			p.frame = T(sin(t * 31) * 0.06 * rage, hop * 0.45 - sad * 0.25 + bump, 0) * A(sad * -5 + rage * 5 + w * sin(g * 2) * 1.5, sin(t * 0.7) * 8 * calm, sin(t * 3.4) * 4 * joy + sin(t * 0.8) * 3 * sad + sin(t * 13) * 1.3 * rage)
			p.drum = T(0, hop * 0.2, 0) * A(-5 - sad * 5 + rage * -3, 0, 0) * A(0, yaw, 0)
			p.slop = T(0, -hop * 0.25 + sin(t * 2.2) * 0.08, 0) * A(sin(t * 3.4 - 0.9) * 5 * joy + sin(t * 13 - 1) * 2 * rage, 0, cos(t * 2.6) * 4)
			p.wheels, p.caster = A(-math.deg(way / 2.4), 0, 0), A(0, w * sin(g) * 9, 0) * A(-math.deg(way / 1.2), 0, 0)
			p.crank = A(yaw, 0, 0)
			return 0, 0
		end,
		Bulldozer = function(t, w, p, g)
			-- in, and out. In, and out. Whatever stands in front of it meanwhile, it has never heard of
			local breath = sin(t * 1.05)
			local out = 0.5 + 0.5 * breath
			local way = g / (2 * math.pi) * (gait.Bulldozer.stride or 0)
			roll(p, "track", way, 1.2566, 2, 0)
			local drift = w * sin(g * 0.5) * 3
			p.chassis = T(0, math.abs(sin(t * 17)) * 0.05, 0) * A(w * sin(g * 2) * 0.7, 0, w * sin(g) * 0.8)
			p.blade = A(1.3 + out * 1.2 + w * sin(g * 2), 0, 0)
			p.body = A(-out * 0.8, 0, 0)
			p.head = T(0, out * 0.22, 0) * A(out * 2.5 - 1, drift + sin(t * 0.31) * 3, sin(t * 0.43) * 4)
			p.jaw = A(-out * 7, 0, 0)
			-- the bubble grows out of its nose and goes back in; now and then an ear hears something, and forgets it
			p.bubble = T(0.35 * out, out * 0.35 - 0.2, 2.9 - 4.3 * out)
			local twitch = math.max(0, sin(t * 0.7)) ^ 14
			p.earR, p.earL = A(0, 0, sin(t * 1.05 + 0.8) * 3 + twitch * sin(t * 11) * 12), A(0, 0, -sin(t * 1.05 + 0.8) * 3 - math.max(0, sin(t * 0.6 + 2)) ^ 14 * sin(t * 11) * 12)
			p.tail = A(-6 + sin(t * 0.9) * 5, sin(t * 0.6) * 6, sin(t * 1.3) * 17)
			p.flap = A(-out * 24 - math.abs(sin(t * 15)) * 3, 0, 0)
			for i, name in { "puffA", "puffB" } do
				local c = (t * 1.05 / (2 * math.pi) + i * 0.5) % 1
				p[name] = if c < 0.12 then T(0, 0, 0) else T(sin(c * 7 + i) * 0.5, 6.3 + c * 5, 0.6 + c * 2.6)
			end
			return 0, 0
		end,
		CraneFly = function(t, w, p, g)
			-- hangs in the air and lets everything hang that it has: six legs, and one customer
			local calm = 1 - w
			local bob = sin(t * 1.3)
			local sway, late = sin(t * 0.75), sin(t * 0.75 - 1.1)
			p.body = T(sway * 0.6 * calm, bob * 0.45, 0) * A(-w * 5 + sin(t * 1.3 - 1) * 1.6, sway * 5 * calm, sway * 2.4 + w * sin(g) * 2)
			p.head = A(w * 4 + sin(t * 0.9) * 4, sin(t * 0.45) * 13 * calm, sin(t * 0.7) * 3)
			p.antR, p.antL = A(sin(t * 2.7) * 8, sin(t * 1.9) * 7, 0), A(sin(t * 2.7 + 1.3) * 8, sin(t * 1.9 + 2) * 7, 0)
			p.abdomen = A(sin(t * 1.3 - 1.4) * 2 + w * 2, late * -3, 0)
			local beat = sin(t * 8.5)
			p.wingR, p.wingL = A(beat * 3, 0, beat * 11 + 3), A(beat * 3, 0, -beat * 11 - 3)
			p.halterR, p.halterL = A(0, 0, -beat * 13), A(0, 0, beat * 13)
			-- the load is always a little behind
			local pull = w * -5 + late * 3
			p.cable = A(pull + w * sin(g * 2) * 2 + w * 5, 0, -sway * 2.4 - w * sin(g) * 2 + late * 5)
			p.load = A(pull * 0.5 + sin(t * 1.9) * 2, late * 12, sin(t * 0.75 - 1.9) * 5)
			local open = math.max(0, sin(t * 0.62)) ^ 3
			p.door = A(0, -open * 30 - math.abs(sin(t * 2.3)) * 3, 0)
			p.paper = A(sin(t * 1.7) * 9 - w * 14, sin(t * 1.1) * 12, sin(t * 1.4) * 8)
			for k, name in { "A", "B", "C" } do
				for i, side in { "R", "L" } do
					local s = if i == 1 then 1 else -1
					local a = t * 0.9 + k * 1.3 + i * 0.7
					p["hip" .. name .. side] = A(sin(a) * 3 - w * (3 + k * 1.5) + bob * 0.8, 0, s * (sin(a + 0.5) * 2.4 - bob * 1.4))
					p["knee" .. name .. side] = A(sin(a - 0.8) * 5 - w * (4 + sin(g * 2 + k) * 2), 0, s * (sin(a - 0.4) * 3.5 - bob * 1.6))
				end
			end
			return 1.5, 0
		end,
		HydraulicHydra = function(t, w, p, g)
			-- five arms and four opinions. Two of them get it along: they reach out, bite into the ground and pull
			local calm = 1 - w
			local bob = legs("HydraulicHydra", TWO, w, g, p)
			local way = g / (2 * math.pi) * strideOf("HydraulicHydra")
			roll(p, "track", way, 2.74575, 4.37, -bob)
			local round = t * 0.045 % 1
			local roar, scoff, shake = hold(round, 0.52, 0.8, 9) * calm, hold(round, 0.08, 0.3, 8) * calm, hold(round, 0.3, 0.5, 9) * calm
			local s = sweep(g)
			local breath = sin(t * 0.8)
			p.base = T(0, -bob, 0) * A(w * sin(g * 2) * 0.6, 0, w * s * 0.8)
			p.house = T(0, breath * 0.12, 0) * A(roar * 2 + w * sin(g * 2 - 0.4) * 1.2, sin(t * 0.35) * 3 * calm + w * s * 4, w * s * 1.5)
			-- on the ground: chews, scrapes, and now and then lets go and shakes the earth out
			p.legR = (p.legR or CFrame.identity) * A(shake * 15 + math.max(0, sin(t * 1.7)) * 1.5 * calm, 0, 0)
			p.shinR = (p.shinR or CFrame.identity) * A(-shake * 7 + shake * sin(t * 5) * 5, 0, 0)
			p.legL = (p.legL or CFrame.identity) * A(roar * 10 + math.max(0, sin(t * 1.7 + 2.4)) * 1.5 * calm, 0, 0)
			p.shinL = (p.shinL or CFrame.identity) * A(roar * 9 + roar * sin(t * 4.3) * 4, 0, 0)
			-- the first one talks
			local pump = sin(t * 0.8 - 0.5)
			p.boomC = A(pump * 2.2 + roar * 5 - scoff * 4 + w * sin(g * 2 - 0.8) * 2.5, sin(t * 0.33) * 5 * calm, sin(t * 0.47) * 3 + w * s * 2)
			p.stickC = A(-pump * 3 + roar * 8 - scoff * 6, 0, 0)
			p.headC = A(pump * 2 - roar * 3 + scoff * 2 + sin(t * 1.1) * 2, sin(t * 0.33 - 0.6) * 11 * calm, sin(t * 0.6) * 5 + roar * sin(t * 6) * 2)
			local chat = (1 - roar) * math.max(0, sin(t * 0.5 + 1)) * (0.5 + 0.5 * sin(t * 4.6))
			p.jawC = A(4 - roar * (20 + sin(t * 8) * 2) - chat * 11 - w * (1 + sin(g * 2)) * 3, 0, 0)
			-- the second one feels about, all fingers
			p.boomL = A(sin(t * 0.7 + 1) * 3 - roar * 5, sin(t * 0.4 + 1) * 5, sin(t * 0.55) * 4 + w * s * 2)
			p.stickL = A(sin(t * 0.7) * 5 + roar * 9, sin(t * 0.5) * 6, 0)
			p.headL = A(sin(t * 0.9 + 2) * 6, sin(t * 0.6 + 1) * 10, sin(t * 0.7) * 6)
			local grip = math.max(0, sin(t * 0.9)) ^ 2 * (1 - roar)
			for i, name in { "A", "B", "C", "D", "E" } do
				local a = i * 72 - 36
				p["claw" .. name] = A(0, -22, 0) * A(-12, 0, 0) * A(0, 0, -a) * A(roar * 15 - grip * 21 + sin(t * 1.8 + i) * 3, 0, 0) * A(0, 0, a) * A(12, 0, 0) * A(0, 22, 0)
			end
			-- the third one bites
			p.boomB = A(sin(t * 0.75 + 2) * 3 + roar * 4, sin(t * 0.38 + 2) * 6, sin(t * 0.5 + 1) * 3 + w * s * 2)
			p.stickB = A(sin(t * 0.75 + 1.3) * 5 - scoff * 6, 0, 0)
			p.headB = A(sin(t * 0.85) * 4 + scoff * 5, sin(t * 0.55 + 3) * 13 * calm, sin(t * 0.65) * 5)
			local snap = math.max(0, sin(t * 0.8 + 3)) * math.abs(sin(t * 2.6))
			p.jawB = A(11 - snap * 26 * (1 - roar) - roar * 22, 0, 0)
			-- and the last one has a ball
			local swing, tilt = sin(t * 0.9) * (5 + roar * 9) + w * sin(g - 0.5) * 7, sin(t * 0.45) * 3 + w * s * 1.5
			p.jib = A(sin(t * 0.4) * 2, sin(t * 0.3) * 4, tilt)
			p.rope = A(sin(t * 0.7) * (3 + roar * 5) - w * sin(g * 2 - 1) * 4, 0, swing - tilt)
			p.ball = A(0, sin(t * 0.35) * 40, sin(t * 0.9 - 0.5) * 3)
			p.tail = A(sin(t * 0.8) * 4 - roar * 9 - w * 3, sin(t * 0.6) * 7, 0)
			return bob, 0
		end,
	}
end
