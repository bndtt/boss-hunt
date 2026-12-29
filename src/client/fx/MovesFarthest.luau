-- How the creatures of the regions from the Big Dig on move: as MOVES in fx/Creatures, which explains the arguments and hands
-- over its helpers. The fourth such file; Roblox takes 199,999 letters in one.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local FOUR = { { "legAR", 0 }, { "legBL", 0 }, { "legAL", math.pi }, { "legBR", math.pi } }
local TWO = { { "legL", 0 }, { "legR", math.pi } }
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }
-- the war horse: its first pair of legs never touches the ground
local STORM = {
	{ "legBR", 0 }, { "legBL", math.pi }, { "legCR", math.pi * 0.67 }, { "legCL", math.pi * 1.67 }, { "legDR", math.pi * 1.33 }, { "legDL", math.pi / 3 },
}
-- a gallop: both front paws almost together, then both hind paws
local BOUND = { { "legFL", 0 }, { "legFR", 0.7 }, { "legBL", math.pi }, { "legBR", math.pi + 0.7 } }
local EIGHT = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legDL", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi }, { "legDR", math.pi } }
-- one leg in front, two behind it
local TRIPOD = { { "legF", 0 }, { "legBR", math.pi }, { "legBL", math.pi } }
local SPRAWL = { { "legFR", 0 }, { "legBL", 0 }, { "legFL", math.pi }, { "legBR", math.pi } }
-- the centipede: each pair a little later than the one before it, left and right in turn
local WAVE: { { any } } = {}
for i = 1, 8 do
	local name = "leg" .. string.char(64 + i)
	WAVE[2 * i - 1], WAVE[2 * i] = { name .. "R", i * 1.1 }, { name .. "L", i * 1.1 + math.pi }
end
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }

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
	local A, T, legs, crawl, raised, sweep = kit.A, kit.T, kit.legs, kit.crawl, kit.raised, kit.sweep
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
			-- six arms and five opinions. Two of them get it along: they reach out, bite into the ground and pull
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
		PointTaken = function(t, w, p, g)
			-- sniffs, wags, and then it has seen something: one paw up, nose and tail in one line, and not a dot moves
			local calm = 1 - w
			local bob = legs("PointTaken", PAIRS, w, g, p)
			local round = t * 0.09 % 1
			local point = hold(round, 0.42, 0.96, 8)
			local still = point * calm
			local loose = 1 - still
			local sniff = hold(round, 0.06, 0.34, 8) * calm
			p.body = A(w * sin(g * 2) * 2 - still * 1.5, 0, w * sin(g) * 1.6)
			p.head = A(w * (sin(g * 2 + 0.6) * 4 - 3) - sniff * (22 + sin(t * 9) * 2) - still * 3, (sin(t * 0.8) * 16 * (1 - point) + sin(t * 2.3) * 6 * sniff) * calm, sin(t * 0.9) * 5 * loose)
			p.earR, p.earL = A(w * sin(g * 2) * 9, 0, (2 + sin(t * 2.1) * 3) * loose + w * (6 + sin(g * 2) * 6)), A(w * sin(g * 2) * 9, 0, -(2 + sin(t * 2.1 + 1) * 3) * loose - w * (6 + sin(g * 2) * 6))
			local wag = sin(t * 7.5) * 15 * loose
			p.tail = A(7 * loose - still * 6, wag, 0)
			p.dotB = A(0, sin(t * 7.5 - 0.9) * 13 * loose, 0)
			-- the dots that never settled anywhere drift about it, and stay behind a little when it runs
			p.dotA = T(0, 0.25 + sin(t * 1.3) * 0.25 * loose, w * (0.9 + sin(g * 2) * 0.3)) * A(sin(t * 0.9) * 5 * loose, sin(t * 0.7) * 14 * loose, sin(t * 1.1) * 7 * loose)
			p.legFR *= A(still * 30, 0, 0)
			p.shinFR = (if w > 0 then p.shinFR else CFrame.identity) * A(still * -52, 0, 0)
			return bob, 0
		end,
		Shortcuttle = function(t, w, p, g)
			-- hangs in the air like something on a wall. A wave runs up its hem, and that is all the effort it makes
			local calm = 1 - w
			local breath, turn = sin(t * 1.1), sin(t * 0.5)
			local push = 0.5 + 0.5 * sin(g * 2)
			p.body = T(sin(t * 0.6) * 0.5 * calm, breath * 0.4 + w * push * 0.5, 0) * A(-w * (9 + push * 6) + sin(t * 1.1 - 0.8) * 2.5, turn * 20 * calm + w * sin(g) * 7, sin(t * 0.7) * 3 + w * sin(g) * 3)
			p.head = A(w * (6 + push * 4) - breath * 2, turn * -7 * calm, sin(t * 0.7 - 0.6) * -2)
			for i = 0, 2 do
				local a = t * 2.8 - i * 0.95
				local fast = g * 2 - i * 0.95
				local v = calm * sin(a) + w * sin(fast)
				local late = calm * sin(a - 0.6) + w * sin(fast - 0.6)
				p[`fin{i}R`], p[`fin{i}L`] = A(0, v * 17, late * 5), A(0, -v * 17, -late * 5)
			end
			p.fin3 = A(sin(t * 2.8 - 2.9) * 13, 0, sin(t * 1.4) * 3)
			local drift = w * -(10 + push * 14)
			p.armR, p.armL = A(drift + sin(t * 1.7) * 8, 0, 3 + sin(t * 1.2) * 5), A(drift + sin(t * 1.7 + 0.8) * 8, 0, -3 - sin(t * 1.2 + 0.8) * 5)
			p.armBR, p.armBL = A(drift * 1.2 + sin(t * 1.7 + 1.7) * 9, 0, sin(t * 1.2 + 1.5) * 5), A(drift * 1.2 + sin(t * 1.7 + 2.5) * 9, 0, -sin(t * 1.2 + 2.3) * 5)
			-- two hands that wave everything away
			local lift = sin(t * 0.95)
			p.tenR, p.tenL = A(0, w * -24 + sin(t * 0.8) * 6, lift * 11 - w * 8), A(0, w * 24 - sin(t * 0.8 + 1) * 6, -sin(t * 0.95 + 0.9) * 11 + w * 8)
			p.padR, p.padL = A(0, sin(t * 0.8 - 0.9) * 12, sin(t * 0.95 - 1) * 17), A(0, -sin(t * 0.8 + 0.1) * 12, -sin(t * 0.95 - 0.1) * 17)
			return 1.4, 0
		end,
		Pollygon = function(t, w, p, g)
			-- flies, talks, and lets the frame swing. If it bumps into something, that was not her
			local calm = 1 - w
			local beat, late = sin(t * 5.2), sin(t * 5.2 - 0.8)
			local round = t * 0.12 % 1
			local look, other, chat = hold(round, 0.1, 0.34, 12), hold(round, 0.42, 0.7, 12), hold(round, 0.68, 0.98, 9)
			p.body = T(sin(t * 0.7) * 0.5 * calm, -late * 0.45, 0) * A(-w * 12 + sin(t * 1.3) * 2, sin(t * 0.6) * 9 * calm, sin(t * 0.7 - 0.5) * 3 + w * sin(g) * 3)
			p.wingR, p.wingL = A(beat * -5, beat * 6 - w * 7, beat * 19 + 3), A(beat * -5, -beat * 6 + w * 7, -beat * 19 - 3)
			p.tipR, p.tipL = A(0, late * 5, late * 16 + 2), A(0, -late * 5, -late * 16 - 2)
			p.head = A(w * 10 + late * 2 - look * 4, (look * 26 - other * 30) * calm + sin(t * 0.8) * 5, (look * -14 + other * 16) * calm + chat * sin(t * 4) * 5)
			p.jaw = A(-3 - chat * (7 + sin(t * 9) * 7), 0, 0)
			p.crest = A(4 - chat * 17 - look * 9 + sin(t * 2) * 2, 0, 0)
			p.tail = A(sin(t * 2.6) * 6 - w * 9, sin(t * 0.9) * 7, 0)
			p.frame = A(sin(t * 1.35) * 5 * calm + w * (-10 + sin(g * 2) * 4), sin(t * 0.55) * 11 * calm, sin(t * 0.95 - 0.7) * 6 + w * sin(g - 0.6) * 5)
			return 1.8, 0
		end,
		PrimateCollection = function(t, w, p, g)
			-- walks on his knuckles, and now and then he has to stop and look at one of them again
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("PrimateCollection", PAIRS, w, g, p)
			local round = t * 0.07 % 1
			local admire, show = hold(round, 0.12, 0.44, 7) * calm, hold(round, 0.6, 0.9, 7) * calm
			p.body = A(w * sin(g * 2) * 1.5 + sin(t * 0.9) * 1 - show * 2, s * 3, s * 3 + sin(t * 0.6) * 1.2 * calm)
			p.head = A(sin(t * 0.9 + 0.6) * 2 - admire * 17 + show * 9 - w * 3, sin(t * 0.5) * 17 * (1 - admire) * calm - s * 4, sin(t * 0.7) * 4 + admire * sin(t * 1.4) * 5)
			p.jaw = A(-1 - math.abs(sin(t * 1.3)) * 3 * admire - show * (8 + sin(t * 5) * 4), 0, 0)
			-- the best one goes up so that everybody can see it
			p.pic = T(0, show * 0.5 + admire * 0.4, -show * 0.5) * A(admire * 15 + show * 6 + sin(t * 1.5) * 1.5 + w * sin(g * 2) * 5, 0, sin(t * 1.1) * 3 + s * 6)
			p.picR, p.picL = A(w * sin(g + 1) * 9, 0, sin(t * 1.6) * 4 + show * sin(t * 6) * 5), A(w * sin(g + 4) * 9, 0, sin(t * 1.6 + 1.4) * 4 + show * sin(t * 6 + 1) * 5)
			local wave_ = show * (24 + sin(t * 4) * 6)
			p.legFR *= A(wave_, 0, show * 7)
			p.shinFR = (if w > 0 then p.shinFR else CFrame.identity) * A(show * (16 + sin(t * 4 - 0.8) * 7), 0, 0)
			return bob, 0
		end,
		PopEasel = function(t, w, p, g)
			-- three legs, so it hops. The weasel ducks into the picture, comes out with a bang, and goes on painting the air
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.PopEasel.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local rise = air * 3.4
			local round = t * 0.1 % 1
			local duck = hold(round, 0.08, 0.3, 7) * calm
			local pop = hold(round, 0.27, 0.42, 14) * calm
			local paint = hold(round, 0.46, 0.92, 8) * calm
			local bump = sin(t * 14) * pop
			local low = (w - air) * -0.3 * w
			p.body = T(0, low, slide) * A(push * 5, 0, sin(t * 0.9) * 0.8 * calm + bump * 1)
			local splay = (w - air) * 3 * w
			p.legR, p.legL, p.legB = T(0, 0, slide) * A(0, 0, splay - air * 5), T(0, 0, slide) * A(0, 0, -splay + air * 5), T(0, 0, slide) * A(-splay + air * 6, 0, 0)
			p.canvas = A(bump * 1.2 + air * 3, 0, 0)
			p.burst = T(0, 0, -pop * 0.5 + sin(t * 2.2) * 0.05) * A(0, 0, bump * 5 + sin(t * 1.1) * 3)
			p.neckA = T(0, -duck * 0.6 + pop * 0.3, duck * 2.6 - pop * 0.9) * A(-duck * 8 + pop * 4 + sin(t * 1.4) * 1.5 - push * 4, sin(t * 0.7) * 6 * calm, 0)
			p.neckB = A(-duck * 21 + pop * 7 + sin(t * 1.4 - 0.7) * 3 - push * 9 + air * 6, sin(t * 0.7 - 0.5) * 11 * calm, sin(t * 0.9) * 5 * calm)
			p.head = A(duck * 15 - pop * 5 + paint * sin(t * 2.4) * 4 + push * 6 + sin(t * 1.4 - 1.2) * 3, (sin(t * 1.0) * 19 * (1 - paint) + paint * (14 + sin(t * 2.4) * 8)) * calm, sin(t * 1.2) * 6 * calm + bump * 3)
			p.jaw = A(-3 - pop * 15 - math.abs(sin(t * 2.4)) * 4 * paint - air * 10, 0, 0)
			p.earR, p.earL = A(0, 0, sin(t * 2.6) * 4 - duck * 13 + air * 9), A(0, 0, -sin(t * 2.6 + 1) * 4 + duck * 13 - air * 9)
			p.pawR = A(paint * sin(t * 3.1) * 15 - duck * 9 + air * 14, paint * cos(t * 3.1) * 13, sin(t * 1.5) * 4 + pop * 12)
			p.pawL = A(sin(t * 1.5 + 1) * 4 - duck * 9 + air * 12, 0, -sin(t * 1.3) * 4 - pop * 12)
			p.back = T(0, 0, duck * 1.3 - pop * 0.6) * A(sin(t * 1.4 + 1) * 3 - air * 8, sin(t * 0.8) * 5, 0)
			p.tail = A(sin(t * 1.9) * 7 + pop * 12 - air * 12, sin(t * 2.7) * 19, 0)
			return rise, 0
		end,
		StillAlive = function(t, w, p, g)
			-- the claws have an argument, the feelers listen, the fruit jumps whenever a foot comes down. He would like it noted that he is well
			local calm, s = 1 - w, w * sin(g)
			crawl("StillAlive", SIX, w, g, p)
			local round = t * 0.05 % 1
			local rage, bow = hold(round, 0.5, 0.78, 8) * calm, hold(round, 0.1, 0.32, 6) * calm
			local breath = sin(t * 0.9)
			local thud = w * math.abs(cos(g)) ^ 3
			p.frame = T(0, breath * 0.12 + w * math.abs(sin(g)) * 0.7, 0) * A(rage * 1.6 - bow * 1.2 + w * sin(g * 2) * 0.8, s * 2.4, s * 1.7 + sin(t * 0.5) * 0.5 * calm)
			p.body = A(breath * 0.9 + rage * 4 - bow * 5, sin(t * 0.4) * 4 * calm - s * 3, sin(t * 0.55) * 1.2 - s * 1.5)
			p.head = A(sin(t * 0.9 - 0.7) * 1.5 - bow * 8 + rage * 5, sin(t * 0.4 - 0.5) * 9 * calm, sin(t * 0.62) * 3 + rage * sin(t * 7) * 1.5)
			p.mouth = A(sin(t * 3.1) * 4 - rage * (5 + sin(t * 9) * 4), 0, sin(t * 2.2) * 2)
			p.eyeR, p.eyeL = A(sin(t * 0.8) * 6 - bow * 7, sin(t * 0.6) * 12, 0), A(sin(t * 0.8 + 1.4) * 6 - bow * 7, sin(t * 0.6 + 0.7) * 12, 0)
			p.antR, p.antL = A(sin(t * 0.7) * 5 - rage * 5 + w * sin(g * 2) * 2, sin(t * 0.5) * 6, sin(t * 0.8) * 4 - rage * 4), A(sin(t * 0.7 + 1.1) * 5 - rage * 5 + w * sin(g * 2 + 1) * 2, sin(t * 0.5 + 2) * 6, -sin(t * 0.8 + 0.9) * 4 + rage * 4)
			p.antBR, p.antBL = A(sin(t * 0.7 - 0.9) * 8, sin(t * 0.5 - 0.8) * 7, sin(t * 0.8 - 0.9) * 6), A(sin(t * 0.7 + 0.2) * 8, sin(t * 0.5 + 1.2) * 7, -sin(t * 0.8) * 6)
			-- the heavy one threatens, the slim one makes its point
			p.armR, p.armL = A(sin(t * 0.7) * 3 + rage * 9 - bow * 6, rage * -5, sin(t * 0.7 - 0.4) * 3 + rage * 6 - bow * 5 + s * 3), A(sin(t * 0.7 + 1.6) * 3 + rage * 9 - bow * 6, rage * 5, -sin(t * 0.7 + 1.2) * 3 - rage * 6 + bow * 5 + s * 3)
			p.clawR, p.clawL = A(sin(t * 0.7 - 0.8) * 4 + rage * sin(t * 3.4) * 5, sin(t * 0.45) * 7, sin(t * 0.6) * 4 - rage * 5), A(sin(t * 0.7 + 0.8) * 4 + rage * sin(t * 3.4 + 1.6) * 5, sin(t * 0.45 + 1) * 7, -sin(t * 0.6 + 1) * 4 + rage * 5)
			local snapR, snapL = math.max(0, sin(t * 0.95)) ^ 2 * (1 - rage), math.max(0, sin(t * 1.3 + 2)) ^ 2 * (1 - rage)
			p.snipR, p.snipL = A(0, 0, -7 + snapR * 18 + rage * (9 + sin(t * 5.2) * 9)), A(0, 0, 7 - snapL * 18 - rage * (9 + sin(t * 5.2 + 1.5) * 9))
			for i, name in { "A", "B", "C" } do
				p["leg" .. name .. "R"] = (p["leg" .. name .. "R"] or CFrame.identity) * A(0, 0, math.max(0, sin(t * 0.8 + i * 2.1)) ^ 6 * 5 * calm)
				p["leg" .. name .. "L"] = (p["leg" .. name .. "L"] or CFrame.identity) * A(0, 0, -math.max(0, sin(t * 0.8 + i * 2.1 + 1)) ^ 6 * 5 * calm)
			end
			p.fruit = T(0, thud * 0.8 + rage * math.abs(sin(t * 6)) * 0.5, 0) * A(0, 0, w * sin(g * 2 + 0.6) * 2 + rage * sin(t * 6) * 1.2)
			p.cup = T(0, thud * 0.6 + rage * math.abs(sin(t * 6 + 1)) * 0.4, 0) * A(0, 0, w * sin(g * 2) * -2.4 + rage * sin(t * 6 + 1) * 1.5)
			p.flame = T(0, sin(t * 11) * 0.15, 0) * A(w * -9 + sin(t * 5.3) * 5, 0, sin(t * 4.1) * 6 - s * 6)
			p.tail = A(sin(t * 0.8) * 5 + rage * 6, sin(t * 0.6) * 9 + s * 6, 0)
			p.fan = A(sin(t * 0.8 - 0.9) * 9 + rage * sin(t * 5) * 6, sin(t * 0.6 - 0.8) * 7, 0)
			return 0, 0
		end,
		GrassHopper = function(t, w, p, g)
			-- chews, listens, chirps on its own legs. Then a croquet stroke, and it is somewhere else
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.GrassHopper.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.13 % 1
			local chirp = hold(round, 0.5, 0.86, 9) * calm
			local down = (w - air) * 0.35
			p.body = T(0, sin(t * 1.6) * 0.12 * calm - down * w, slide) * A(push * 13 * w, sin(t * 0.5) * 6 * calm, sin(t * 0.9) * 2 * calm)
			p.head = A(sin(t * 1.3) * 4 - push * 6 + chirp * 8, sin(t * 0.7) * 20 * (1 - chirp) * calm, sin(t * 0.9) * 5 * calm)
			p.tail = A(-push * 7 + sin(t * 1.6 - 1) * 3, sin(t * 0.8) * 5 * calm, 0)
			p.antR, p.antL = A(sin(t * 1.9) * 9 + push * 10, sin(t * 1.3) * 7, 0), A(sin(t * 1.9 + 1.4) * 9 + push * 10, sin(t * 1.3 + 2) * 7, 0)
			for i, side in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				local rub = chirp * sin(t * 17 + i * math.pi) * 4
				local bow = air * 34 - (w - air) * 4
				p["thigh" .. side] = A(bow + rub + chirp * 5, 0, s * air * 5)
				p["shin" .. side] = A(-bow * 1.36 - rub * 1.6 - chirp * 8 - push * 11 * w, 0, 0)
				p["armA" .. side] = A(-air * 26 + sin(t * 1.6 + i) * 2 * calm - push * 9 * w, 0, s * air * 9)
				p["armB" .. side] = A(-air * 38 + sin(t * 1.6 + i + 1) * 2 * calm - push * 9 * w, 0, s * air * 12)
			end
			return air * 5.2, 0
		end,
		BoxJellyfish = function(t, w, p, g)
			-- goes up when the roses pull together, comes down when they let go. No wind has ever been strong enough to argue
			local calm = 1 - w
			local beat = calm * sin(t * 1.7) + w * sin(g)
			local late, later = calm * sin(t * 1.7 - 0.9) + w * sin(g - 0.9), calm * sin(t * 1.7 - 1.8) + w * sin(g - 1.8)
			p.bell = T(sin(t * 0.6) * 0.5 * calm, 0, 0) * A(-w * 9 + sin(t * 0.9) * 2.5, sin(t * 0.37) * 16 * calm, sin(t * 0.7) * 4)
			p.knob = A(late * 4 - w * 5, 0, sin(t * 0.7 - 1) * 5)
			p.root = A(-w * 12 + late * 4, sin(t * 0.8) * 12, sin(t * 0.7 - 1.2) * 7)
			for i, corner in { { "FR", 1, -1 }, { "FL", -1, -1 }, { "BR", 1, 1 }, { "BL", -1, 1 } } do
				local name, x, z = corner[1] :: string, corner[2] :: number, corner[3] :: number
				local own = sin(t * 1.1 + i * 1.7)
				local out, far = 4 - late * 11 + own * 2, -later * 15 + own * 4
				p["vine" .. name] = A(-z * out - w * 13, 0, x * out)
				p["tip" .. name] = A(-z * far - w * 11, 0, x * far)
			end
			return 1.5 + beat * 0.85, 0
		end,
		PrivetDetective = function(t, w, p, g)
			-- follows a trail, stops, holds the glass up to it. The trail is always his own
			local calm = 1 - w
			local bob = legs("PrivetDetective", PAIRS, w, g, p)
			local s = sweep(g)
			local round = t * 0.09 % 1
			local study = hold(round, 0.5, 0.92, 7) * calm
			local sniff = (1 - study) * calm
			p.body = T(0, sin(t * 1.4) * 0.07, 0) * A(0, w * s * 1.5, w * s * 1.6)
			p.head = A(2 + study * 7 + math.max(0, sin(t * 1.2)) * 3 * sniff + w * (2 + sin(g * 2) * 2), sin(t * 0.8) * 13 * sniff + study * sin(t * 0.45) * 7 + w * s * 5, sin(t * 0.8 - 0.5) * 3 * sniff + study * 5)
			p.tongue = A(study * 9 + sin(t * 1.5) * 3 + 2, sin(t * 1.1) * 5 + w * s * 3, 0)
			p.lens = A(-study * 6 + sin(t * 1.5 - 0.8) * 3, study * sin(t * 0.7) * 14 + sin(t * 0.8) * 5 * sniff, sin(t * 1.2) * 5)
			p.cape = A(sin(t * 1.4 - 0.5) * 0.8 - w * 1.5, w * s * 2, 0)
			p.tail = A(sin(t * 0.7) * 2 + study * 4 + w * 3, sin(t * 0.9) * 8 * calm + w * sin(g - 0.6) * 7, 0)
			p.plume = A(sin(t * 0.7 - 0.8) * 2.5 + study * 3, sin(t * 0.9 - 0.9) * 11 * calm + w * sin(g - 1.4) * 10, 0)
			return bob, 0
		end,
		LawnMoa = function(t, w, p, g)
			-- up, and down. It has been doing this stripe since the year 1420
			local calm = 1 - w
			local bob = legs("LawnMoa", TWO, w, g, p)
			local s = sweep(g)
			local way = g / (2 * math.pi) * strideOf("LawnMoa")
			local shove = sin(t * 1.15) * 1.1 * calm
			p.mower = T(0, -bob, shove)
			p.wheels = A(-math.deg((way - shove) / 1.76), 0, 0)
			p.reel = A(-math.deg((way - shove) / 1.6), 0, 0)
			p.body = T(0, sin(t * 1.15 - 0.6) * 0.1 * calm, shove) * A(-shove * 0.5, 0, w * s * 1.4)
			p.neck = T(0, -bob, 0) * A(shove * 0.5 + sin(t * 2.3) * 0.5, 0, -w * s * 1.4)
			p.head = A(sin(t * 2.3) * 3, sin(t * 0.63) * 5 * calm, sin(t * 0.8) * 5 * calm + w * s * 3)
			p.tail = A(-4 + sin(t * 2.1) * 4, w * s * 8, sin(t * 1.7) * 5)
			local busy = math.max(w, 0.5 - 0.5 * cos(t * 1.15 + 0.3))
			for i, name in { "cutA", "cutB" } do
				local c = (t * 1.1 + i * 0.5) % 1
				p[name] = (if c < 0.08 then T(0, -1.2, 0.6) else T(sin(i * 2 + t) * 0.3, (-1.2 + sin(c * math.pi * 0.72) * 4.6) * busy, 0.4 + c * 2.4)) * A(0, 0, sin(t * 2 + i) * 9)
			end
			return bob, 0
		end,
		Yewnicorn = function(t, w, p, g)
			-- steps as if there were music. Paws, listens, and snips off whatever has come too near
			local calm = 1 - w
			local bob = legs("Yewnicorn", PAIRS, w, g, p)
			local s = sweep(g)
			local round = t * 0.075 % 1
			local paw, snip = hold(round, 0.08, 0.4, 7) * calm, hold(round, 0.52, 0.84, 9) * calm
			local beat = 0.5 - 0.5 * cos(t * 3)
			p.legFR = (p.legFR or CFrame.identity) * A(paw * (27 + sin(t * 2.6) * 11), 0, 0)
			p.shinFR = (p.shinFR or CFrame.identity) * A(-paw * (52 + sin(t * 2.6 - 0.7) * 14), 0, 0)
			p.body = T(0, sin(t * 1.2) * 0.08 + w * math.abs(s) * 0.12, 0) * A(w * sin(g * 2) * 1.2, 0, w * s * 1.2 - paw * 1.2)
			p.neck = A(-3 + sin(t * 1.2) * 1.8 - paw * 7 + snip * 5 + w * (sin(g * 2 - 0.4) * 4 - 3), sin(t * 0.41) * 9 * calm, sin(t * 0.55) * 2)
			p.head = A(sin(t * 1.2 - 0.7) * 2.5 - paw * 8 - snip * 6 + w * (sin(g * 2 - 0.9) * 4 - 4), sin(t * 0.41 - 0.5) * 9 * calm + snip * sin(t * 0.9) * 8, sin(t * 0.55 - 0.6) * 4)
			local open = 1.5 + snip * beat * 15 + w * 1.5 * (0.5 + 0.5 * sin(g * 2))
			p.hornR, p.hornL = A(-30, 0, 0) * A(0, 0, -open) * A(30, 0, 0), A(-30, 0, 0) * A(0, 0, open) * A(30, 0, 0)
			local flick = math.max(0, sin(t * 0.9)) ^ 10
			p.earR, p.earL = A(sin(t * 1.4) * 5, 0, -flick * 16 - snip * 5), A(sin(t * 1.4 + 1) * 5, 0, math.max(0, sin(t * 0.8 + 2)) ^ 10 * 16 + snip * 5)
			p.tail = A(4 + sin(t * 0.9) * 4 + w * (9 + sin(g * 2 - 0.5) * 3), sin(t * 0.7) * 9 * calm + w * s * 7, sin(t * 0.7) * 4)
			p.train = A(sin(t * 0.9 - 0.8) * 6 + w * (12 + sin(g * 2 - 1.3) * 5), sin(t * 0.7 - 0.9) * 12 * calm + w * sin(g - 1.1) * 9, 0)
			return bob, 0
		end,
		DeadEnd = function(t, w, p, g)
			-- opens both halves of the maze and waits for you to choose. Then it looks at the key, and you see that it is laughing
			local calm = 1 - w
			local bob = legs("DeadEnd", PAIRS, w, g, p)
			local s = sweep(g)
			local round = t * 0.045 % 1
			local boast, look = hold(round, 0.46, 0.8, 8) * calm, hold(round, 0.08, 0.36, 8) * calm
			local breath = sin(t * 0.85)
			p.body = T(0, breath * 0.14, 0) * A(boast * 1.2 + w * sin(g * 2) * 0.6, 0, w * s * 1.3)
			p.neck = A(breath * 1.3 + boast * 5 - look * 5 + w * (sin(g * 2 - 0.5) * 2 - 3), sin(t * 0.33) * 7 * (1 - look) * calm, sin(t * 0.47) * 2)
			p.head = A(boast * 7 - look * 17 + sin(t * 0.85 - 0.6) * 2 + w * (3 + sin(g * 2 - 1) * 2), sin(t * 0.33 - 0.6) * 15 * (1 - look) * (1 - boast) * calm, look * 15 + sin(t * 0.6) * 3)
			local laugh = look * (0.5 + 0.5 * sin(t * 5)) * 7
			p.jaw = A(-2 - boast * (17 + sin(t * 7) * 2.5) - laugh - math.max(0, sin(t * 0.7)) ^ 6 * 5, 0, 0)
			p.earR, p.earL = A(-boast * 9 + sin(t * 1.3) * 3, 0, -look * 9 - boast * 7), A(-boast * 9 + sin(t * 1.3 + 1) * 3, 0, look * 9 + boast * 7)
			p.key = A(sin(t * 1.2) * 3 - w * sin(g * 2 - 0.9) * 5 + boast * 4, 0, sin(t * 0.95) * 6 + w * sin(g - 0.7) * 6)
			-- the wings: folded forward a little, wide open when it boasts, one beat for each step
			local shake = boast * sin(t * 9) * 0.9
			local close = 9 + sin(t * 0.85 - 0.5) * 3 - boast * 15 + w * 5
			local lift = -5 + sin(t * 0.85 - 0.9) * 1.6 + boast * 9 + w * sin(g * 2) * 2.5
			p.wingR, p.wingL = A(0, close, lift + shake), A(0, -close, -lift + shake)
			local fan = -5 + boast * 11 + sin(t * 0.85 - 1.3) * 1.2 + w * sin(g * 2 - 0.6) * 1.6
			p.fanR, p.fanL = A(0, 0, fan), A(0, 0, -fan)
			p.tail = A(sin(t * 0.7) * 4 - boast * 6, sin(t * 0.55) * 11 * calm + w * s * 7, 0)
			p.tuft = A(sin(t * 0.7 - 0.9) * 7, 0, sin(t * 0.55 - 1) * 11)
			return bob, 0
		end,
		ScreechCowl = function(t, w, p, g)
			-- a chimney cannot walk, so it hops. The head follows the wind all the way round, squeaking, and comes back offended
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.ScreechCowl.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.1 % 1
			local u = math.clamp((round - 0.4) / 0.42, 0, 1)
			local cross = hold(round, 0.78, 1, 12)
			p.body = T(0, (w - air) * -0.3 * w, slide) * A(push * 7, sin(t * 0.7) * 6 * calm, sin(t * 0.9) * 1.5 * calm)
			p.head = T(0, air * 0.35 + math.abs(sin(t * 11)) * 0.06 * cross, 0) * A(-push * 5 + cross * 6, (u * u * (3 - 2 * u) * 360 + sin(t * 0.8) * 16 * (1 - cross)) % 360, sin(t * 1.3) * 2 + cross * sin(t * 9) * 2)
			local flap = air * 34 + cross * (9 + sin(t * 12) * 6)
			p.wingR, p.wingL = A(sin(t * 1.4) * 2, 0, flap + 2), A(sin(t * 1.4) * 2, 0, -flap - 2)
			p.puff = T(sin(t * 0.8) * 0.25, 0.3 * sin(t * 1.1) - air * 0.4, w * 0.5) * A(w * 12 + sin(t * 0.9) * 5, sin(t * 0.5) * 30, sin(t * 1.2) * 5)
			return air * 3.2, 0
		end,
		CleanSweep = function(t, w, p, g)
			-- stands on its hands to sweep something high up, and walks on them too if it must. Then it looks round for applause: nobody near
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("CleanSweep", PAIRS, w, g, p)
			local round = t * 0.075 % 1
			local up, look = hold(round, 0.34, 0.8, 5), hold(round, 0.84, 1, 12) * calm
			local lean = up * 54
			local raise = T(0, up * 0.6, up * 0.5) * A(-lean, up * sin(t * 1.1) * 4, up * sin(t * 1.7) * 3)
			p.body = raise * A(w * sin(g * 2) * 1.5 + sin(t * 1.2) * 0.8, s * 3, s * 3)
			-- the hind legs have no parent, or they would slide when it walks: here they go up with the body all the same
			for side, name in { [1] = "legBR", [-1] = "legBL" } do
				local from = Vector3.new(side * 1.5, 0, 4.2)
				p[name] = CFrame.new(raise * from - from) * raise.Rotation * p[name] * A(up * (sin(t * 2.3 + side) * 8 - 8), 0, 0)
			end
			p.head = A(lean * 0.72 + sin(t * 1.2 - 0.5) * 2 + w * (sin(g * 2) * 3 - 2), (sin(t * 0.7) * 17 * (1 - up) + look * sin(t * 2.1) * 14) * calm - s * 5, sin(t * 0.9) * 3 + up * sin(t * 1.7) * -5)
			p.jaw = A(-look * (4 + sin(t * 6) * 3) - math.max(0, sin(t * 0.9)) * 2, 0, 0)
			local swish = sin(t * 2.4)
			p.tail = A(up * 18 + sin(t * 1.1) * 3 - w * 4, sin(t * 0.8) * 5 * calm, sin(t * 0.8) * 7 * (1 - up) + up * swish * 14 - s * 5)
			p.tail2 = A(up * 12 + sin(t * 1.1 - 0.7) * 4 + w * sin(g * 2 - 0.8) * 4, 0, up * sin(t * 2.4 - 0.7) * 12 + sin(t * 0.8 - 0.7) * 6 - s * 5)
			p.brush = A(sin(t * 1.4) * 4, 0, sin(t * 0.9) * 16 + up * sin(t * 2.4 - 1.2) * 18)
			return bob, 0
		end,
		Catwalk = function(t, w, p, g)
			-- one foot in front of the other, chin up. The back half follows a moment later; it has its own idea of the rhythm
			local calm, s, late = 1 - w, w * sin(g), w * sin(g - 0.9)
			local bob = legs("Catwalk", PAIRS, w, g, p)
			for _, name in { "legFR", "legBR" } do
				p[name] *= A(0, 0, -3.4 * w)
			end
			for _, name in { "legFL", "legBL" } do
				p[name] *= A(0, 0, 3.4 * w)
			end
			local pose_ = hold(t * 0.07 % 1, 0.3, 0.74, 6) * calm
			local fy, ry = sin(t * 1.1) * 0.05 + w * math.abs(sin(g)) * 0.22, sin(t * 1.1 - 1) * 0.05 + w * math.abs(sin(g - 0.9)) * 0.26
			p.front = T(0, fy, 0) * A(sin(t * 1.1) * 0.6, s * -2, s * 2.6)
			p.rear = T(0, ry, 0) * A(0, late * 3, late * -4 + sin(t * 0.8) * 1 * calm)
			p.head = A(sin(t * 0.9) * 1.6 + pose_ * 5 - w * 2, (sin(t * 0.42) * 20 * (1 - pose_) - pose_ * 15) * calm + s * 1.5, sin(t * 0.6) * 3 + pose_ * -8 - s * 2)
			p.jaw = A(-pose_ * math.max(0, sin(t * 1.6)) * 7, 0, 0)
			p.earR, p.earL = A(0, wave(t * 0.31 % 1, 0.5, 0.62) * -24, sin(t * 0.9) * 2), A(0, wave(t * 0.23 % 1, 0.2, 0.33) * 24, -sin(t * 0.9 + 1) * 2)
			for i, name in { "spanA", "spanB", "spanC", "spanD", "spanE" } do
				local u = (i - 0.5) / 5
				local slack = sin(u * math.pi)
				local ripple = sin(t * 1.3 - i * 0.8) * 0.07 * calm + w * sin(g * 2 - i * 0.9) * 0.24
				p[name] = T(sin(t * 0.7) * 0.12 * slack, fy + (ry - fy) * u + ripple * slack, 0) * A(0, 0, (sin(t * 0.9 - i * 0.5) * 2.5 + w * sin(g - i * 0.5) * 5) * slack)
			end
			p.tail = A(sin(t * 0.9) * 4, sin(t * 0.6) * 7, sin(t * 0.8) * 6 - late * 6)
			p.tail2 = A(sin(t * 0.9 - 0.8) * 5, 0, sin(t * 0.8 - 0.8) * 8 + w * sin(g - 1.8) * 6)
			p.tail3 = A(sin(t * 0.9 - 1.6) * 6, 0, sin(t * 0.8 - 1.6) * 9 + w * sin(g - 2.6) * 6)
			p.lamp = A(sin(t * 2.1) * 6, 0, -sin(t * 0.8 - 1.4) * 15 + sin(t * 2.4) * 5 - w * sin(g - 2.2) * 9)
			return bob, 0
		end,
		FlyingButtress = function(t, w, p, g)
			-- gallops on nothing. When there is no wall to lean against it leans against the air, horns first
			local calm = 1 - w
			local s, c = w * sin(g), w * cos(g)
			local round = t * 0.09 % 1
			local back, butt = hold(round, 0.4, 0.62, 7) * calm, hold(round, 0.6, 0.76, 13) * calm
			local float = sin(t * 1.5)
			p.body = T(0, float * 0.35 * calm, back * 0.8 - butt * 1.3) * A(back * 9 - butt * 9 + c * 9 + sin(t * 1.5 - 0.8) * 1.5, sin(t * 0.5) * 6 * calm, sin(t * 0.8) * 2 * calm)
			p.head = A(back * 7 - butt * 25 - c * 7 - w * 4 + sin(t * 1.2) * 2, sin(t * 0.6) * 15 * calm * (1 - butt), sin(t * 0.7) * 3)
			p.jaw = A(-math.abs(sin(t * 2.6)) * 5 * calm - butt * 6, sin(t * 2.6) * 5 * calm, 0)
			local beat, after = calm * sin(t * 1.9) + s, calm * sin(t * 1.9 - 0.9) + w * sin(g - 0.9)
			p.wingR, p.wingL = A(0, beat * -4 - butt * 7, 7 + beat * 10 + back * 8), A(0, beat * 4 + butt * 7, -7 - beat * 10 - back * 8)
			p.wingBR, p.wingBL = A(0, after * -4, 4 + after * 11 + back * 5), A(0, after * 4, -4 - after * 11 - back * 5)
			local idle = sin(t * 1.5 - 0.5)
			p.limbFR, p.limbFL = A(idle * 5 * calm + c * 26 + butt * 16, 0, 0), A(-idle * 5 * calm + w * cos(g - 0.6) * 26 + butt * 16, 0, 0)
			p.hockFR, p.hockFL = A(idle * 7 * calm - w * 15 + s * 22 - butt * 22, 0, 0), A(-idle * 7 * calm - w * 15 + w * sin(g - 0.6) * 22 - butt * 22, 0, 0)
			p.limbBR, p.limbBL = A(-idle * 5 * calm - c * 24, 0, 0), A(idle * 5 * calm - w * cos(g - 0.6) * 24, 0, 0)
			p.hockBR, p.hockBL = A(-idle * 6 * calm - w * 6 - s * 17, 0, 0), A(idle * 6 * calm - w * 6 - w * sin(g - 0.6) * 17, 0, 0)
			p.tail = A(sin(t * 3.1) * 7 - back * 8, sin(t * 4.3) * 13, 0)
			return 1.3 + s * 1.3, 0
		end,
		WaterStrider = function(t, w, p, g)
			-- wades over the roofs, one long leg at a time, and slops over a little at every step. The dials know how full it is
			local calm, s = 1 - w, w * sin(g)
			crawl("WaterStrider", FOUR, w, g, p)
			local round = t * 0.08 % 1
			local hic, look = hold(round, 0.62, 0.72, 22) * calm, hold(round, 0.1, 0.44, 6) * calm
			local settle = sin(t * 1.0)
			p.body = T(s * 0.35, settle * 0.18 * calm + w * math.abs(cos(g)) * 0.45 + hic * 0.5, 0) * A(sin(t * 0.8) * 1.2 * calm + w * sin(g * 2) * 1.6 - look * 3, sin(t * 0.45) * 3 * calm, sin(t * 0.6) * 1.4 * calm + s * 2.6)
			local slosh = calm * sin(t * 1.7) * 2.5 + w * sin(g - 1.1) * 7
			p.water = T(0, hic * 0.7, 0) * A(w * sin(g * 2 - 1) * 5 + sin(t * 1.4) * 2, 0, -slosh)
			p.roof = T(0, hic * 1.9 + w * math.max(0, sin(g * 2 - 0.6)) * 0.35, 0) * A(hic * -5, 0, slosh * 0.5 + hic * sin(t * 9) * 3)
			p.head = A(sin(t * 1.0 - 0.6) * 2.5 - look * 11 + hic * 9 + w * sin(g * 2 - 0.7) * 3, sin(t * 0.6) * 18 * calm * (1 - look) - s * 4, sin(t * 0.7) * 5 + look * sin(t * 1.6) * 5)
			p.wheel = A(0, sin(t * 0.7) * 34 + sin(t * 0.31) * 40, 0)
			p.antR, p.antL = A(sin(t * 1.9) * 6 - hic * 9, sin(t * 1.3) * 7, sin(t * 1.6) * 4), A(sin(t * 1.9 + 1.3) * 6 - hic * 9, sin(t * 1.3 + 2) * 7, sin(t * 1.6 + 1) * 4)
			for side, name in { [1] = "needleR", [-1] = "needleL" } do
				local dial = A(12, side * -48, 0)
				p[name] = dial * A(0, 0, side * (-28 + 24 * look) + slosh * 3 + sin(t * 7 + side) * 3 + hic * 24) * dial:Inverse()
			end
			local fall = t * 0.7 % 1
			p.drop = T(0, if fall < 0.4 then 0.75 * (1 - fall / 0.4) else -((fall - 0.4) / 0.6) ^ 2 * 2.6, 0)
			p.armR, p.armL = A(sin(t * 1.0 + 0.5) * 2 + s * 2, 0, 0), A(sin(t * 1.0 + 0.5) * 2 + s * 2, 0, 0)
			p.pail = T(0, sin(t * 1.0 + 0.5) * -0.12 - s * 0.12, 0) * A(sin(t * 1.5) * 2 + w * sin(g * 2) * 3, 0, sin(t * 1.2) * 3 - s * 5)
			return 0, 0
		end,
		Rookery = function(t, w, p, g)
			-- when it breathes, a few hundred front doors open and close. When it calls, everybody comes out to see who died
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Rookery", TWO, w, g, p)
			local round = t * 0.045 % 1
			local caw, peer = hold(round, 0.5, 0.76, 9) * calm, hold(round, 0.08, 0.4, 7) * calm
			local breath, after = sin(t * 0.8), sin(t * 0.8 - 0.9)
			local croak = caw * (0.6 + 0.4 * math.max(0, sin(t * 4.2)))
			p.body = T(0, breath * 0.2, 0) * A(breath * 0.8 + caw * 4 - peer * 5 + w * sin(g * 2) * 1.2, s * 4 + sin(t * 0.35) * 3 * calm, s * 3.4 + sin(t * 0.5) * 0.8 * calm)
			p.neck = A(breath * 1.2 + caw * 7 - peer * 8 + w * (sin(g * 2 + 0.5) * 5 - 3), sin(t * 0.4) * 10 * calm * (1 - peer) + peer * 12 - s * 3, 0)
			p.head = A(sin(t * 0.8 - 0.5) * 1.5 + caw * 9 - peer * 4 - w * (sin(g * 2 + 0.5) * 4 - 2), sin(t * 0.4 - 0.4) * 11 * calm * (1 - peer) + peer * 19 - s * 2, peer * (15 + sin(t * 0.9) * 5) - s * 2)
			p.jaw = A(-1 - croak * 19 - math.max(0, sin(t * 0.7)) * 1.5, 0, 0)
			p.crest = A(caw * 9 + sin(t * 0.8 - 1) * 1.5 - peer * 4, 0, sin(t * 0.6) * 1)
			local lift = 3 + breath * 3 + caw * 9 + s * 3
			local lift2 = 3 + breath * 3 + caw * 9 - s * 3
			p.wingR, p.wingL = A(0, after * 2 - caw * 5 + peer * 6, lift - peer * 5), A(0, -after * 2 + caw * 5 - peer * 6, -lift2 + peer * 5)
			p.wingBR, p.wingBL = A(0, after * 2 - caw * 4 + peer * 7, after * 4 + caw * 7 - peer * 5 - w * 4), A(0, -after * 2 + caw * 4 - peer * 7, -after * 4 - caw * 7 + peer * 5 + w * 4)
			p.puffR, p.puffL = T(sin(t * 0.6) * 0.5, breath * 0.4 + caw * 1.2, 0) * A(sin(t * 0.7) * 4, sin(t * 0.3) * 25, -lift * 0.6 + sin(t * 0.9) * 4), T(sin(t * 0.6 + 1) * 0.5, after * 0.4 + caw * 1.2, 0) * A(sin(t * 0.7 + 2) * 4, sin(t * 0.3 + 1) * 25, lift2 * 0.6 + sin(t * 0.9 + 1) * 4)
			p.tail = A(after * 3 - caw * 9 + w * sin(g * 2) * 3, s * -5 + sin(t * 0.5) * 4 * calm, 0)
			p.flock = T(0, sin(t * 0.7) * 1.4 + caw * 4 - bob, 0) * A(sin(t * 0.5) * 4, -t * 21 % 360, sin(t * 0.6) * 4)
			return bob, 0
		end,
		TeeterOtter = function(t, w, p, g)
			-- the marble rolls to one end, the plank comes up under it, the marble rolls to the other end. This has been going on for years
			local calm = 1 - w
			local bob = legs("TeeterOtter", TWO, w, g, p)
			local s = sweep(g)
			local way, after = sin(t * 1.25), sin(t * 1.25 - 0.5)
			local tilt = way * 13 + w * s * 2
			p.body = T(way * 0.3, sin(t * 2.5) * 0.05, 0) * A(1.5 + sin(t * 0.9) * 1.5 - w * 3, -way * 4, -way * 4 + w * s * 4)
			p.head = A(3 + math.abs(way) * 3, -after * 5, way * 3 - w * s * 3)
			p.plank = A(0, 0, tilt)
			local x = way * 4.5
			p.ball = T(x, x * x * 0.0085, 0) * A(0, 0, -math.deg(x / 1.14) * 0.6)
			p.armR = A(sin(t * 3.1) * 5, 0, -way * 24 + sin(t * 5.2) * 4 + 4)
			p.armL = A(sin(t * 3.1 + 1.4) * 5, 0, -way * 24 + sin(t * 5.2 + 1.1) * 4 - 4)
			p.tail = A(sin(t * 1.1) * 3 * calm, after * 14 + w * s * 9, 0)
			return bob, 0
		end,
		NewtsCradle = function(t, w, p, g)
			-- click. Click. Click. It hears nothing else any more, and it has never slept better
			local calm = 1 - w
			crawl("NewtsCradle", PAIRS, w, g, p)
			local beat = sin(t * 2.6)
			local bend = w * sin(g) * 7 + sin(t * 0.5) * 3 * calm
			p.swR, p.swL = A(0, 0, 37 * math.max(0, beat)), A(0, 0, -37 * math.max(0, -beat))
			local hit = 1 - math.abs(beat)
			p.mid = A(0, 0, cos(t * 2.6) * hit * 1.6)
			p.frame = T(0, hit * hit * 0.05, 0) * A(sin(t * 0.8) * 0.8, 0, beat * 0.9 - w * sin(g) * 2)
			p.body = T(0, sin(t * 1.0) * 0.1, 0) * A(0, bend * 0.4, w * sin(g) * 2.2)
			p.head = A(4 + math.abs(beat) * 4 + sin(t * 0.6) * 2, -bend * 0.7 + beat * 5 * calm + sin(t * 0.31) * 9 * calm, beat * 2.5 * calm)
			local swish = sin(t * 1.3)
			p.tail = A(sin(t * 0.7) * 2, swish * 10 * calm - w * sin(g - 0.6) * 14, 0)
			p.tip = A(sin(t * 0.7 - 0.7) * 3, sin(t * 1.3 - 0.8) * 16 * calm - w * sin(g - 1.3) * 20, 0)
			return 0, 0
		end,
		HardToSwallow = function(t, w, p, g)
			-- a few good beats, then a pause, and in the pause the marble has its say
			local calm = 1 - w
			local round = t * 0.17 % 1
			local rest = hold(round, 0.62, 0.98, 7) * calm
			local work = 1 - rest * 0.85
			local beat = (calm * sin(t * 4.1) + w * sin(g * 2)) * work
			local late = (calm * sin(t * 4.1 - 0.9) + w * sin(g * 2 - 0.9)) * work
			local sink = -sin((round - 0.05) * 2 * math.pi) * 1.1 * calm
			local gulp = hold(t * 0.093 % 1, 0.1, 0.36, 8) * calm
			p.body = T(sin(t * 0.5) * 0.5 * calm, -beat * 0.4, 0) * A(13 - w * 6 + rest * 7 + beat * 2, sin(t * 0.37) * 11 * calm, sin(t * 0.5) * 6)
			p.head = A(-7 + w * 3 - gulp * 27 + rest * 6 + sin(t * 0.8) * 3, sin(t * 0.43) * 13 * (1 - gulp) * calm, sin(t * 0.7) * 4 + gulp * sin(t * 1.4) * 7)
			p.gem = T(0, late * 0.12 - rest * 0.1, 0) * A(sin(t * 0.9) * 7, 0, sin(t * 0.6) * 9)
			p.wingR, p.wingL = A(0, 0, 9 + beat * 19 + rest * 11), A(0, 0, -9 - beat * 19 - rest * 11)
			p.handR, p.handL = A(0, w * 7, -5 + late * 19 - rest * 7), A(0, -w * 7, 5 - late * 19 + rest * 7)
			p.tail = A(-5 - late * 5 - rest * 8, sin(t * 0.6) * 5, sin(t * 0.5 - 0.6) * 9)
			local open = 3 + rest * 9 + sin(t * 1.1) * 2
			p.forkR, p.forkL = A(-late * 5, open, 0), A(-late * 5, -open, 0)
			return 0.9 + sink, 0
		end,
		Buckshot = function(t, w, p, g)
			-- draws back, lets go, and watches the marble all the way up and all the way down
			local calm = 1 - w
			local bob = legs("Buckshot", PAIRS, w, g, p)
			local s = sweep(g)
			local round = t * 0.13 % 1
			local FREE, HOME = 0.44, 0.72
			local load = math.clamp((round - 0.08) / 0.22, 0, 1)
			load = load * load * (3 - 2 * load)
			local let = math.clamp((round - FREE) / 0.115, 0, 1)
			let = let * let * (3 - 2 * let)
			local rest = math.clamp((round - 0.58) / 0.13, 0, 1)
			rest = rest * rest * (3 - 2 * rest)
			local catch = wave(round, HOME, HOME + 0.14)
			-- positive = the sling hangs further back, negative = it flies up over the fork
			local turn = (load * (1 - let) * 13 - let * (1 - rest) * 52 + catch * 12) * calm + w * sin(g * 2) * 4 + sin(t * 1.2) * 2
			local a = math.rad(turn)
			local y, z = -1.1 * cos(a) - 3.55 * sin(a), -1.1 * sin(a) + 3.55 * cos(a)
			local f = math.clamp((round - FREE - 0.085) / (HOME - FREE - 0.085), 0, 1)
			local flight = 4 * f * (1 - f) * calm
			p.sling = A(turn, 0, 0)
			p.shot = T(0, y + 1.1 + flight * 10, z - 3.55 - flight * 4.5) * A(f * 360, 0, 0)
			local draw, watch = load * (1 - let) * calm, hold(round, FREE + 0.02, HOME + 0.08, 8) * calm
			p.body = T(0, sin(t * 1.3) * 0.06 - draw * 0.1, 0) * A(draw * 2 - catch * 1.5 * calm + w * sin(g * 2) * 1.2, 0, w * s * 1.6)
			p.neck = A(watch * 5 - draw * 7 + sin(t * 1.1) * 1.5 + w * (sin(g * 2 - 0.4) * 4 - 4), sin(t * 0.43) * 9 * (1 - watch) * (1 - draw) * calm, sin(t * 0.6) * 2)
			p.head = A(watch * (4 + flight * 8) - draw * 3 + sin(t * 1.1 - 0.6) * 2 + w * (sin(g * 2 - 0.9) * 3 + 2), sin(t * 0.43 - 0.5) * 13 * (1 - watch) * (1 - draw) * calm, watch * sin(t * 2) * 3 + sin(t * 0.6 - 0.6) * 3)
			local flick = math.max(0, sin(t * 0.83)) ^ 12
			p.earR, p.earL = A(sin(t * 1.4) * 4, 0, -draw * 14 - flick * 15), A(sin(t * 1.4 + 1) * 4, 0, draw * 14 + math.max(0, sin(t * 0.71 + 2)) ^ 12 * 15)
			p.tail = A(-draw * 16 + sin(t * 1.7) * 4 + catch * calm * sin(t * 9) * 5, w * s * 8, 0)
			return bob, 0
		end,
		Nautiloop = function(t, w, p, g)
			-- a small push, a long glide. Inside, one marble after the other finds the middle
			local calm = 1 - w
			local beat = calm * sin(t * 1.15) + w * sin(g)
			local late, later = calm * sin(t * 1.15 - 0.8) + w * sin(g - 0.8), calm * sin(t * 1.15 - 1.6) + w * sin(g - 1.6)
			p.shell = T(sin(t * 0.43) * 0.5 * calm, 0, beat * 0.35) * A(beat * 4 + w * 5, 37 + sin(t * 0.31) * 9, sin(t * 0.6) * 4)
			p.head = A(-beat * 3 + sin(t * 0.8) * 2, -21 + sin(t * 0.37 - 0.5) * 8, sin(t * 0.7) * 3)
			for i, name in { "armA", "armB", "armC" } do
				local own = sin(t * 1.3 + i * 1.9)
				p[name] = A((if i == 1 then 1 else -0.6) * late * 8 + later * 5 - w * 9 + own * 3, own * 5, sin(t * 0.9 + i) * 4)
			end
			-- the same spiral as in creatures_marble2.py
			local function spot(u: number): (number, number)
				local a = math.rad(24) + u * 1.75 * 2 * math.pi
				local r = 8.8 * 0.53 ^ (u * 1.75) - 1.45
				return sin(a) * r, -cos(a) * r
			end
			for i = 0, 6 do
				local y0, z0 = spot(0.06 + i * 0.13)
				local y, z = spot((t * 0.05 + i / 7) % 1)
				p["m" .. i] = T(0, y - y0, z - z0) * A(-t * 75 % 360, 0, 0)
			end
			return 0.8 + beat * 0.6, 0
		end,
		Rampage = function(t, w, p, g)
			-- counts them as they come round. When one is missing it lowers its head and looks at you
			local calm = 1 - w
			local bob = legs("Rampage", PAIRS, w, g, p)
			local s = sweep(g)
			local round = t * 0.05 % 1
			local threat, shake = hold(round, 0.1, 0.42, 7) * calm, hold(round, 0.6, 0.82, 9) * calm
			local breath = sin(t * 0.9)
			p.body = T(0, breath * 0.16, 0) * A(-threat * 2 + w * sin(g * 2) * 0.8, 0, w * s * 1.4)
			p.head = A(breath * 1.2 - threat * 11 + shake * 5 + w * (sin(g * 2 - 0.5) * 3 - 3), sin(t * 0.36) * 8 * (1 - threat) * calm + shake * sin(t * 3.1) * 7, sin(t * 0.5) * 2 + shake * sin(t * 3.1 - 0.7) * 5)
			p.jaw = T(sin(t * 2.2) * 0.35 * (1 - threat), 0, 0) * A(-2 - (0.5 + 0.5 * sin(t * 4.4)) * 4 * (1 - threat) - threat * 7, 0, 0)
			p.bell = A(sin(t * 1.5) * 5 + w * sin(g * 2 - 0.8) * 9, 0, sin(t * 1.2) * 6 + shake * sin(t * 3.1 - 1.2) * 11 + w * sin(g - 0.8) * 7)
			p.earR, p.earL = A(0, 0, sin(t * 1.3) * 4 - threat * 13 + shake * sin(t * 6.2) * 8), A(0, 0, -sin(t * 1.3 + 1) * 4 + threat * 13 + shake * sin(t * 6.2) * 8)
			p.tail = A(sin(t * 0.8) * 5, sin(t * 2.1) * 9 * calm + w * s * 9, 0)
			-- one front hoof scrapes the ground
			local scrape = threat * (0.5 - 0.5 * cos(t * 2.2))
			p.legFR = (p.legFR or CFrame.identity) * A(scrape * 13, 0, 0)
			p.shinFR = (p.shinFR or CFrame.identity) * A(-scrape * 30, 0, 0)
			local hum = sin(t * 5) * 0.25
			p.hornR, p.hornL = A(0, 0, hum - shake * sin(t * 3.1 - 0.9) * 1.5), A(0, 0, hum - shake * sin(t * 3.1 - 0.9) * 1.5)
			-- the marbles: the same loop as horn() in creatures_marble_boss.py
			local function spot(u: number, q: number): Vector3
				local f = math.rad(20) + u * 1.63 * 2 * math.pi
				local r, far = 16.6 - 6 * u ^ 1.15 - 2.95, 2 + 17.5 * u ^ 0.9
				local c, up = -cos(f) * r, sin(f) * r
				return Vector3.new(q * (16.6 + 0.8 * c + 0.6 * far), 41.5 + up, -3.6 + 0.6 * c - 0.8 * far)
			end
			for i = 0, 3 do
				for _, side in { { "R", 1 }, { "L", -1 } } do
					local q = side[2] :: number
					local from = math.floor((i + 0.5) / 4 * 46) / 46
					local u = (t * 0.13 + i / 4 + (if q > 0 then 0 else 0.125)) % 1
					local move = spot(u, q) - spot(from, q)
					p["m" .. i .. side[1]] = T(move.X, move.Y, move.Z) * A(-t * 110 % 360, 0, 0)
				end
			end
			return bob, 0
		end,
		Grimhound = function(t, w, p, g)
			-- stands with its nose at the ground and growls. When it runs, it bounds
			local calm = 1 - w
			local bob = legs("Grimhound", BOUND, w, g, p)
			local round = t * 0.075 % 1
			local growl, sniff = hold(round, 0.55, 0.85, 8) * calm, hold(round, 0.1, 0.42, 7) * calm
			local breath = sin(t * 1.9)
			p.body = T(0, breath * 0.07 - growl * 0.25 + w * math.max(0, sin(g - 0.5)) * 0.4, 0) * A(-growl * 4 + breath * 0.7 + w * sin(g + 0.6) * 5, 0, w * sin(g) * 1.6 + sin(t * 0.6) * calm)
			p.head = A(-sniff * 9 + growl * 5 + breath * 1.4 - w * (4 + sin(g + 0.2) * 5), sin(t * 0.7) * 15 * calm * (1 - growl) + growl * sin(t * 15) * 0.7, sniff * sin(t * 1.4) * 6)
			p.jaw = A(-1.5 - growl * 9 - math.max(0, breath) * 3 - w * 5, 0, 0)
			p.fire = T(0, breath * 0.12 + w * sin(g + 1) * 0.1, 0) * A(sin(t * 4.1) * 5, 0, sin(t * 3.3) * 6)
			p.tail = A(sin(t * 1.2) * 5 * calm + growl * 9 + w * (sin(g - 0.7) * 9 - 4), sin(t * 1.6) * 15 * calm, 0)
			p.tip = A(sin(t * 1.2 - 0.8) * 7 * calm + w * sin(g - 1.4) * 12, sin(t * 1.6 - 0.8) * 17 * calm, 0)
			return bob, 0
		end,
		DreadRaven = function(t, w, p, g)
			-- hangs in the air on slow beats. Now and then it spreads every blade and calls
			local calm = 1 - w
			local round = t * 0.07 % 1
			local call = hold(round, 0.6, 0.86, 8) * calm
			local beat = (calm * sin(t * 2.3) + w * sin(g * 2)) * (1 - call * 0.75)
			local late = (calm * sin(t * 2.3 - 0.9) + w * sin(g * 2 - 0.9)) * (1 - call * 0.75)
			p.body = T(sin(t * 0.5) * 0.4 * calm, -beat * 0.5, 0) * A(call * 9 - w * 15 + late * 2, sin(t * 0.4) * 7 * calm, sin(t * 0.55) * 4 + w * sin(g) * 3)
			p.neck = A(-call * 5 + w * 9 - late * 2, sin(t * 0.6) * 9 * calm * (1 - call), 0)
			p.head = A(-9 + call * 13 + w * 6 - late * 2, sin(t * 0.6 - 0.5) * 15 * calm * (1 - call), sin(t * 0.9) * 7 * calm * (1 - call))
			p.jaw = A(-2 - call * (12 + sin(t * 7) * 5) - math.max(0, sin(t * 0.8)) ^ 8 * 9, 0, 0)
			p.wingR, p.wingL = A(late * -4, beat * -5 + call * 6, 3 + beat * 17 + call * 9), A(late * -4, beat * 5 - call * 6, -3 - beat * 17 - call * 9)
			p.wingBR, p.wingBL = A(0, w * 6, late * 17 + call * 6 - 3), A(0, -w * 6, -late * 17 - call * 6 + 3)
			p.tail = A(-late * 6 - call * 8 + w * 11, sin(t * 0.8) * 6, sin(t * 0.55 - 0.6) * 7)
			local grab = sin(t * 1.7) * 4
			p.talonR, p.talonL = A(call * 15 - w * 24 + grab, 0, 4 + call * 5), A(call * 15 - w * 24 - grab, 0, -4 - call * 5)
			return 2.2 + sin(t * 0.7) * 0.7 * calm - beat * 0.3, 0
		end,
		Spearback = function(t, w, p, g)
			-- tears the ground open with its tusks, shakes itself, and all the spears rattle
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Spearback", PAIRS, w, g, p)
			local round = t * 0.07 % 1
			local dig, shake = hold(round, 0.12, 0.44, 7) * calm, hold(round, 0.62, 0.84, 9) * calm
			local breath = sin(t * 1.5)
			local rattle = shake * sin(t * 13)
			p.body = T(0, breath * 0.08, 0) * A(-dig * 4 + w * (sin(g * 2) * 1.8 - 2), 0, rattle * 1.5 + s * 1.6)
			p.head = A(breath * 1.2 - dig * (9 - math.max(0, sin(t * 2.4)) * 17) - w * (7 - sin(g * 2 - 0.6) * 4), dig * sin(t * 1.2) * 11 + sin(t * 0.55) * 11 * calm * (1 - dig) * (1 - shake), rattle * 1.8 - s * 2)
			p.jaw = A(-2 - math.max(0, sin(t * 2.4)) * 6 * dig - math.max(0, breath) * 2 - w * 4, sin(t * 3) * 2 * calm, 0)
			p.spears = A(breath * 0.8 + shake * 5 + w * sin(g * 2 - 0.8) * 2.5, 0, shake * sin(t * 13 - 0.8) * 2.6 - s * 1.5)
			p.spearsB = A(breath * 0.8 + shake * 5 + w * sin(g * 2 - 1.4) * 3, 0, shake * sin(t * 13 - 1.6) * 3 - s * 2)
			p.earR, p.earL = A(sin(t * 1.7) * 6 - dig * 10, w * -14, rattle * 4 - 4), A(sin(t * 1.7 + 1) * 6 - dig * 10, w * 14, rattle * 4 + 4)
			p.tail = A(sin(t * 4) * 8, sin(t * 5.1) * 20, 0)
			return bob, 0
		end,
		Eightstorm = function(t, w, p, g)
			-- six hooves, one after the other, sound like thunder coming nearer; the other two strike at whatever is in front of it
			local calm = 1 - w
			local bob = legs("Eightstorm", STORM, w, g, p)
			local round = t * 0.06 % 1
			local rear = hold(round, 0.56, 0.84, 6) * calm
			local breath = sin(t * 1.3)
			-- all in front of the hind legs turns about their hips
			local hips = Vector3.new(0, 14.4, 6.6)
			local turn = A(rear * (12 + sin(t * 1.9) * 1.5) + breath * 0.5 + w * sin(g * 2) * 3, 0, 0)
			local function about(x: number, y: number, z: number): CFrame
				local from = hips - Vector3.new(x, y, z)
				return CFrame.new(from) * turn * CFrame.new(-from)
			end
			p.body = about(0, 15, 0) * A(0, 0, w * sin(g) * 1.2)
			for side, name in { "R", "L" } do
				local x = if side == 1 then 1 else -1
				local strike = sin(t * 2.2 + side * 2.1) * (0.35 + rear) * calm + sin(g * 2 + side * math.pi) * w * 1.2
				p["legA" .. name] = about(x * 2.5, 16, -6.6) * A(strike * 10 + rear * 6, 0, 0)
				p["shinA" .. name] = A(sin(t * 2.2 + side * 2.1 - 0.8) * (0.35 + rear) * calm * 14 + sin(g * 2 + side * math.pi - 0.8) * w * 16, 0, 0)
				p["legB" .. name] = about(x * 3.6, 15, -4):Lerp(CFrame.identity, w) * (p["legB" .. name] or CFrame.identity) * A(rear * 7, 0, 0)
				p["shinB" .. name] = (p["shinB" .. name] or CFrame.identity) * A(-rear * 12, 0, 0)
			end
			p.neck = A(breath * 1.5 + rear * 5 - w * (9 - sin(g * 2 - 0.5) * 6), sin(t * 0.5) * 7 * calm * (1 - rear), 0)
			p.head = A(breath * 2 - rear * 7 + w * (11 - sin(g * 2 - 1) * 5), sin(t * 0.5 - 0.5) * 10 * calm * (1 - rear), sin(t * 0.7) * 3)
			p.jaw = A(-1 - rear * 10 - math.max(0, sin(t * 0.9)) ^ 6 * 8 - w * 4, 0, 0)
			local flow = calm * sin(t * 1.6) + w * sin(g * 2 - 0.9)
			p.mane = A(flow * 5 - w * 11, sin(t * 0.9) * 6, sin(t * 1.1) * 3)
			p.maneB = A(calm * sin(t * 1.6 - 0.8) * 6 + w * (sin(g * 2 - 1.6) * 6 - 9), sin(t * 0.9 - 0.7) * 6, 0)
			p.tail = A(calm * sin(t * 1.2) * 6 + w * (12 + sin(g * 2 - 1.2) * 7) - rear * 8, sin(t * 1.4) * 9, 0)
			p.tailB = A(calm * sin(t * 1.2 - 0.9) * 9 + w * (17 + sin(g * 2 - 2) * 9), sin(t * 1.4 - 0.9) * 13, 0)
			return bob, 0
		end,
		Rootwyrm = function(t, w, p, g)
			-- drags itself forward on its two arms, and the coils follow when they feel like it
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Rootwyrm", TWO, w, g, p)
			local round = t * 0.055 % 1
			local roar, look = hold(round, 0.56, 0.84, 7) * calm, hold(round, 0.08, 0.42, 6) * calm
			local breath = sin(t * 0.95)
			p.body = T(0, -bob * 0.7, 0) * A(breath * 0.7 + roar * 2 + w * sin(g * 2) * 1.6, s * 5 + sin(t * 0.4) * 2 * calm, -s * 3)
			p.neckA = A(breath * 1.6 + roar * 7 - look * 7 + w * (sin(g * 2 - 0.5) * 4 - 5), sin(t * 0.55) * 8 * calm * (1 - roar) - s * 6, sin(t * 0.7) * 3 * calm)
			p.neckB = A(breath * 1.8 + roar * 8 - look * 8 + w * (sin(g * 2 - 0.9) * 3 - 4), sin(t * 0.55 - 0.6) * 11 * calm * (1 - roar) - s * 5, sin(t * 0.7 - 0.6) * 4 * calm)
			p.head = A(-3 + sin(t * 0.95 - 0.7) * 2 - roar * 9 + look * 9 + w * 7, sin(t * 0.55 - 1.2) * 12 * calm * (1 - roar) + s * 6 + roar * sin(t * 3.1) * 4, sin(t * 0.7 - 1.2) * 5 * calm)
			p.jaw = A(9 - roar * 15 - math.max(0, breath) * 5 + sin(t * 2.3) * 1.5, 0, 0)
			p.coilA = A(0, calm * sin(t * 0.8) * 3 - w * sin(g - 0.6) * 9, 0)
			p.coilB = A(0, calm * sin(t * 0.8 - 0.9) * 6 + w * sin(g - 1.5) * 15, 0)
			p.tail = A(sin(t * 0.6) * 1.5, calm * sin(t * 0.8 - 1.8) * 11 - w * sin(g - 2.4) * 19, 0)
			return bob, 0
		end,
		Fenrir = function(t, w, p, g)
			-- breathes, and the fire in his throat gets brighter. Then he lifts his head and howls, and the chain comes up off the ground
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Fenrir", PAIRS, w, g, p)
			local round = t * 0.045 % 1
			local howl, stalk = hold(round, 0.52, 0.8, 7) * calm, hold(round, 0.06, 0.4, 6) * calm
			local breath, after = sin(t * 0.85), sin(t * 0.85 - 0.8)
			p.body = T(0, breath * 0.25 - stalk * 0.7, 0) * A(breath * 0.6 + howl * 2.5 - stalk * 1.5 + w * sin(g * 2) * 1.1, s * 1.5, s * 1.6 + sin(t * 0.4) * 0.6 * calm)
			p.neck = A(after * 1.2 + howl * 11 - stalk * 4 + w * (sin(g * 2 - 0.5) * 2.5 - 3), sin(t * 0.33) * 7 * calm * (1 - howl) - s * 2, howl * sin(t * 1.7) * 1.5)
			p.head = A(after * 1.2 + howl * 14 + stalk * 2 + w * (sin(g * 2 - 1) * 2 + 1), sin(t * 0.33 - 0.5) * 9 * calm * (1 - howl) - s * 2, stalk * sin(t * 0.8) * 5 + howl * sin(t * 1.7 - 0.5) * 2)
			p.jaw = A(10 - howl * 9 - stalk * 4 + math.sin(t * 7) * stalk * 0.8 - math.max(0, breath) * 4 - w * 4, 0, 0)
			local flick = math.max(0, sin(t * 0.9)) ^ 10
			p.earR, p.earL = A(-howl * 12 - stalk * 9, 0, -stalk * 7 - flick * 8), A(-howl * 12 - stalk * 9, 0, stalk * 7 + math.max(0, sin(t * 0.77 + 2)) ^ 10 * 8)
			p.mane = A(after * 1.3 + stalk * 3 - howl * 3 + w * sin(g * 2 - 1.2) * 2, 0, s * -1.5 + sin(t * 0.7) * 1)
			p.back = A(stalk * 5 + breath * 1.2 - w * 2, 0, sin(t * 0.7 - 0.7) * 1.2)
			p.tail = A(sin(t * 0.6) * 4 + howl * 5 - stalk * 5, sin(t * 0.8) * 7 * calm - s * 7, 0)
			p.tailB = A(sin(t * 0.6 - 0.9) * 6, sin(t * 0.8 - 0.9) * 10 * calm - w * sin(g - 0.8) * 10, 0)
			local rise = howl * 7 + math.max(0, after) * 0.8
			local swing, late = calm * sin(t * 1.1) * 2.2 + s * 4, calm * sin(t * 1.1 - 0.9) * 2.5 + w * sin(g - 0.9) * 5
			p.chainR, p.chainL = A(swing, late * 0.6, rise), A(swing, late * 0.6, -rise)
			p.chainBR, p.chainBL = A(late, late, howl * 5 - math.max(0, after) * 0.8), A(late, late, -howl * 5 + math.max(0, after) * 0.8)
			return bob, 0
		end,
		Briarclaw = function(t, w, p, g)
			-- listens, first on one side, then on the other, as a bird does. Then the scythes come up
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Briarclaw", TWO, w, g, p)
			local round = t * 0.085 % 1
			local strike = hold(round, 0.6, 0.84, 9) * calm
			local listen = (hold(round, 0.06, 0.28, 11) - hold(round, 0.32, 0.54, 11)) * calm
			local breath = sin(t * 1.9)
			p.body = T(0, breath * 0.07, 0) * A(strike * 5 + breath * 0.8 + w * (sin(g * 2) * 1.6 - 4), 0, s * 2)
			p.neck = A(strike * 7 - w * (3 + sin(g * 2 - 0.5) * 3) + breath, listen * 13, listen * -5)
			p.head = A(-strike * 11 + w * (6 + sin(g * 2 - 0.9) * 3) - breath, listen * 15 - s * 2, listen * -9)
			p.jaw = A(-1 - strike * (13 + sin(t * 9) * 3) - math.max(0, sin(t * 0.9)) ^ 8 * 8 - w * 4, 0, 0)
			local slash = strike * sin(t * 4.2)
			p.armR, p.armL = A(strike * 16 + slash * 9 + breath * 2 - s * 9, 0, strike * 13), A(strike * 16 - slash * 9 + breath * 2 + s * 9, 0, -strike * 13)
			p.foreR, p.foreL = A(strike * 9 + slash * 12, 0, breath * 2 + strike * 8), A(strike * 9 - slash * 12, 0, -breath * 2 - strike * 8)
			p.tail = A(-strike * 5 + sin(t * 1.1) * 3 + w * sin(g * 2 - 1) * 2, sin(t * 0.9) * 9 * calm - listen * 6 - s * 7, 0)
			p.tailB = A(-strike * 7 + sin(t * 1.1 - 0.8) * 4, sin(t * 0.9 - 0.9) * 13 * calm - w * sin(g - 0.9) * 11, 0)
			return bob, 0
		end,
		Veilwing = function(t, w, p, g)
			-- one beat, and then nothing for a long time. The veil arrives a little later than the wing
			local calm = 1 - w
			local beat = calm * sin(t * 1.25) + w * sin(g)
			local late, last = calm * sin(t * 1.25 - 0.9) + w * sin(g - 0.9), calm * sin(t * 1.25 - 1.9) + w * sin(g - 1.9)
			p.body = T(sin(t * 0.4) * 0.8 * calm, -beat * 0.45, 0) * A(3 + late * 2.5 - w * 6, sin(t * 0.33) * 9 * calm, sin(t * 0.47) * 6 * calm + w * sin(g * 0.5) * 5)
			p.wingR, p.wingL = A(late * -3, 0, beat * 12), A(late * -3, 0, -beat * 12)
			p.wingBR, p.wingBL = A(late * -3, 0, late * 15 - 2), A(late * -3, 0, -late * 15 + 2)
			p.veilR, p.veilL = A(last * 8 + w * 13, 0, -late * 9), A(last * 8 + w * 13, 0, late * 9)
			p.veilBR, p.veilBL = A(last * 10 + w * 15, 0, -last * 14), A(last * 10 + w * 15, 0, last * 14)
			local snap = math.max(0, sin(t * 0.6)) ^ 8 * calm
			p.hornR, p.hornL = A(sin(t * 0.9) * 5, snap * 13, 0), A(sin(t * 0.9 + 0.6) * 5, -snap * 13, 0)
			p.tail = A(-late * 5 - w * 3, sin(t * 0.55) * 9 * calm - w * sin(g * 0.5 - 0.8) * 9, 0)
			p.tailB = A(-last * 8, sin(t * 0.55 - 0.9) * 14 * calm - w * sin(g * 0.5 - 1.6) * 13, 0)
			return -1.4 + sin(t * 0.6) * 0.7 * calm - beat * 0.35, 0
		end,
		IvoryFang = function(t, w, p, g)
			-- whatever its shoulders do, its head stays where it is, and its eyes stay on you
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("IvoryFang", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local crouch, snarl = hold(round, 0.1, 0.46, 6) * calm, hold(round, 0.58, 0.84, 8) * calm
			local breath = sin(t * 1.3)
			local down = crouch * 0.75 - breath * 0.06
			p.body = T(0, -down - 0.3 - w * 0.25, 0) * A(-2 - crouch * 4 + breath * 0.5 + snarl * 2, 0, s * 1.8)
			p.head = T(0, -crouch * 0.5 - bob * 0.6, 0) * A(crouch * 4 + snarl * 6 - breath * 0.7 + w * 3, sin(t * 0.42) * 14 * calm * (1 - crouch) * (1 - snarl) + snarl * sin(t * 13) * 0.6, crouch * sin(t * 0.9) * 4 - s * 1.8)
			p.jaw = A(-1 - snarl * 15 - math.max(0, breath) * 2 - w * 3, 0, 0)
			-- the shoulder over the leg that carries the weight stands higher
			local lift = w * cos(g) * 0.5
			p.bladeR = T(0, crouch * 0.7 - lift, 0) * A(crouch * 5 - s * 6, 0, snarl * -7 - breath)
			p.bladeL = T(0, crouch * 0.7 + lift, 0) * A(crouch * 5 + s * 6, 0, snarl * 7 + breath)
			local flick = math.max(0, sin(t * 1.1)) ^ 6 * crouch
			p.tail = A(sin(t * 0.8) * 5 - crouch * 4, sin(t * 0.7) * 12 * calm - s * 8, 0)
			p.tailB = A(-snarl * 13 + sin(t * 0.8 - 0.8) * 6, sin(t * 0.7 - 0.9) * 17 * calm - w * sin(g - 0.9) * 12 + flick * sin(t * 7) * 9, 0)
			return bob, 0
		end,
		Siegetail = function(t, w, p, g)
			-- takes aim, loads, waits for an order that never comes, and lets the gun sink again
			crawl("Siegetail", SIX, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.05 % 1
			local aim, kick = hold(round, 0.3, 0.72, 6) * calm, wave(round, 0.6, 0.72) * calm
			local breath = sin(t * 1.1)
			p.body = T(0, breath * 0.12 + w * math.abs(cos(g)) * 0.15 - aim * 0.35, kick * 0.7) * A(kick * 3, sin(t * 0.37) * 5 * calm * (1 - aim), s * 1.6)
			p.tailA = A(breath * 1.6 + kick * 6 - aim * 3 + w * sin(g * 2) * 1.5, sin(t * 0.5) * 7 * calm * (1 - aim) - s * 4, 0)
			p.tailB = A(sin(t * 1.1 - 0.7) * 2.4 + kick * 8 - aim * 4 + w * sin(g * 2 - 0.7) * 2, sin(t * 0.5 - 0.7) * 9 * calm * (1 - aim) - w * sin(g - 0.7) * 5, 0)
			p.gun = A(-breath * 3 - kick * 9 + aim * 5, sin(t * 0.5 - 1.3) * 13 * calm * (1 - aim), aim * sin(t * 0.8) * 9)
			p.core = T(0, sin(t * 6) * 0.05 * aim, aim * -0.9 + kick * 2.2) * A(0, 0, t * 50 % 360)
			local guard = aim * 8
			p.armR, p.armL = A(guard * 0.5 + breath * 1.5, -guard + sin(t * 0.7) * 4 * calm + s * 4, breath * 1.5 + w * 3), A(guard * 0.5 + sin(t * 1.1 + 0.6) * 1.5, guard + sin(t * 0.7 + 1) * 4 * calm + s * 4, -breath * 1.5 - w * 3)
			p.clawR, p.clawL = A(sin(t * 0.9) * 4, guard * 0.8, 0), A(sin(t * 0.9 + 1) * 4, -guard * 0.8, 0)
			local snapR, snapL = math.max(0, sin(t * 0.8)) ^ 4, math.max(0, sin(t * 0.8 + 2.4)) ^ 4
			p.pinchR, p.pinchL = A(-3 - snapR * 13 * calm - w * 4, 0, 0), A(-3 - snapL * 13 * calm - w * 4, 0, 0)
			return 0, 0
		end,
		Grovestrider = function(t, w, p, g)
			-- it puts every foot down as if somebody were asleep on its back
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Grovestrider", PAIRS, w, g, p)
			local round = t * 0.05 % 1
			local look = hold(round, 0.15, 0.5, 7) * calm
			local sway, late = calm * sin(t * 0.7) + w * sin(g * 2), calm * sin(t * 0.7 - 0.9) + w * sin(g * 2 - 0.9)
			p.body = T(sin(t * 0.45) * 0.35 * calm, sway * 0.25 - look * 0.5, 0) * A(sway * 0.8 - look * 3, 0, s * 1.4 + sin(t * 0.45) * 1.2 * calm)
			p.eye = A(look * sin(t * 1.1) * 7, sin(t * 0.52) * 11 * (1 - look) + look * sin(t * 0.8) * 13, 0)
			p.garden = A(-sway * 0.3, 0, -s * 0.5)
			p.treeA, p.treeB = A(late * 2.2, 0, sin(t * 0.9) * 2.4 - s * 1.5), A(late * 2.8, 0, sin(t * 1.1 + 1) * 3 - s * 2)
			p.dropR, p.dropL = A(late * 2.4, 0, -s * 1.4 - sin(t * 0.45) * 1.2 * calm), A(late * 2.4, 0, -s * 1.4 - sin(t * 0.45) * 1.2 * calm)
			p.roots = A(late * 5, 0, sin(t * 0.6 - 0.6) * 4 * calm - s * 3)
			return bob, 0
		end,
		Heartwood = function(t, w, p, g)
			-- looks at the hand that grew. Closes it, opens it. Then it remembers what the other one was made for
			local calm, s = 1 - w, w * sweep(g)
			local bob = legs("Heartwood", TWO, w, g, p)
			local round = t * 0.042 % 1
			local think, roar = hold(round, 0.08, 0.42, 6) * calm, hold(round, 0.58, 0.84, 7) * calm
			local breath, after = sin(t * 0.8), sin(t * 0.8 - 0.9)
			p.pelvis = A(0, s * 4, -s * 1.5)
			p.torso = T(0, breath * 0.25, 0) * A(breath * 0.9 + roar * 5 - w * (3 + sin(g * 2) * 1), -s * 9 + think * 5, s * 2.5 + sin(t * 0.4) * 0.8 * calm)
			local pulse = math.max(0, sin(t * 1.6)) ^ 3 + math.max(0, sin(t * 1.6 - 0.75)) ^ 3 * 0.6
			p.heart = T(0, breath * 0.1, -0.7 * pulse - roar * 0.9) * A(0, 0, t * 14 % 360)
			p.head = A(after * 1.3 - think * 9 + roar * 7 + w * (2 + sin(g * 2 - 0.8) * 1.2), think * 15 + sin(t * 0.36) * 9 * calm * (1 - think) * (1 - roar) + s * 6, -think * 5 + roar * sin(t * 2.3) * 2)
			p.jaw = A(-4 - roar * (12 + sin(t * 8) * 1.5) - math.max(0, breath) * 3, 0, 0)
			p.crown = A(after * 0.9 + roar * 3 + w * sin(g * 2 - 1.2) * 1.2, 0, sin(t * 0.5) * 1.1 * calm - s * 1.5)
			p.crownR, p.crownL = A(sin(t * 0.7) * 1.5, 0, after * 1.7 + roar * 6), A(sin(t * 0.7 + 0.8) * 1.5, 0, -after * 1.7 - roar * 6)
			p.armR = A(roar * 13 + breath * 1.2 - s * 17, 0, roar * 19 + 1 + after * 0.9)
			p.foreR = A(roar * 24 + 2 + breath * 1.4 + w * 8 - s * 5, 0, roar * 7)
			p.handR = A(roar * -12 + after * 2.5, 0, sin(t * 0.7) * 3)
			p.armL = A(think * 31 + roar * 10 + breath * 1.2 + s * 17, think * -9, -roar * 17 - think * 5 - 1 - after * 0.9)
			p.foreL = A(think * 46 + roar * 17 + 2 + breath * 1.6 + w * 8 + s * 5, 0, -roar * 6)
			p.handL = A(think * (8 + sin(t * 1.4) * 13) - roar * 12 + after * 3, think * 13, sin(t * 0.7 + 1) * 4)
			return bob, 0
		end,
		GaleReaper = function(t, w, p, g)
			-- never stands still: it circles in its own whirlwind, crosses its blades, and then it is somewhere else
			local calm = 1 - w
			local round = t * 0.09 % 1
			local cross, spread = hold(round, 0.14, 0.4, 8) * calm, hold(round, 0.6, 0.86, 8) * calm
			local sway, late = sin(t * 1.5), sin(t * 1.5 - 0.8)
			local lunge = calm * sin(t * 1.5) * 0.3 + w * sin(g * 2)
			p.windA, p.windB, p.windC = A(0, t * 176 % 360, 0), A(0, t * 196 % 360, 0), A(0, t * 158 % 360, 0)
			p.body = T(sin(t * 0.75) * 0.8 * calm, sway * 0.35, 0) * A(-w * 13 + lunge * 2, sin(t * 0.75) * 8 * calm, sin(t * 0.75 - 0.6) * 5 * calm + w * sin(g) * 5)
			p.chest = A(late * 2.5 - w * 9 + spread * 7 - cross * 4, sin(t * 0.75 - 0.5) * 8 * calm, sin(t * 0.75 - 1) * 4)
			p.head = A(w * 19 - spread * 8 + cross * 3 - late * 2, sin(t * 0.75 - 0.9) * -12 * calm, sin(t * 1.1) * 5 * calm)
			p.jaw = A(6 - spread * 14 - math.max(0, sin(t * 2.7)) * 4 - w * 6, 0, 0)
			local slash = w * sin(g * 2) * 11
			p.armR, p.armL = A(-spread * 6 + w * 12 + slash, cross * 15 - spread * 9, spread * 13 - cross * 9 + sway * 3), A(-spread * 6 + w * 12 - slash, -cross * 15 + spread * 9, -spread * 13 + cross * 9 - sway * 3)
			p.bladeR, p.bladeL = A(w * 14 + late * 3 + slash, cross * 13, spread * 11 - cross * 7 + late * 4), A(w * 14 + late * 3 - slash, -cross * 13, -spread * 11 + cross * 7 - late * 4)
			p.scarf = A(sin(t * 2.3) * 5 + w * 17, sin(t * 1.7) * 8, 0)
			p.scarfB = A(sin(t * 2.3 - 1) * 8 + w * 5, sin(t * 1.7 - 1) * 12, 0)
			p.tail = A(sin(t * 1.3) * 6 + w * 8, sin(t * 1.9) * 10, 0)
			p.tailB = A(sin(t * 1.3 - 0.9) * 9 - w * 15, sin(t * 1.9 - 0.9) * 14, 0)
			return 0.3 + sway * 0.2, 0
		end,
		Hellwheel = function(t, w, p, g)
			-- the wheel never stops. The guardian on it hasn't blinked in six hundred years, but it does laugh
			local calm = 1 - w
			local round = t * 0.085 % 1
			local laugh, glare = hold(round, 0.58, 0.86, 8) * calm, hold(round, 0.1, 0.4, 7) * calm
			local shake = sin(t * 9) * laugh
			local float = sin(t * 1.4)
			p.body = T(0, float * 0.35 + math.abs(shake) * 0.25, 0) * A(-3 + glare * 8 - laugh * 5 + sin(t * 0.8) * 2, sin(t * 0.5) * 14 * calm + w * 44, sin(t * 0.7) * 4 * calm + w * sin(g) * 3)
			p.wheel = A(0, 0, -(t * 62 + math.deg(g)) % 360)
			p.face = A(glare * 4 - laugh * 6, sin(t * 0.5 - 0.5) * 8 * calm - w * 17, shake * 2 + sin(t * 0.9) * 3)
			p.jaw = A(3 - laugh * (13 + sin(t * 9) * 4) - math.max(0, sin(t * 1.1)) ^ 6 * 9 - w * 9, 0, 0)
			local frown = glare * 7 - laugh * 6 + sin(t * 0.8) * 1.5
			p.browR, p.browL = A(0, 0, frown), A(0, 0, -frown)
			p.beard = A(sin(t * 2.6) * 7 - w * 10, sin(t * 1.9) * 6, sin(t * 2.1) * 5)
			return 0.9, 0
		end,
		StormTengu = function(t, w, p, g)
			-- hangs in the air as if there were a floor. When he sweeps the fan, something falls over on the next mountain
			local calm = 1 - w
			local round = t * 0.07 % 1
			local fan, stand = hold(round, 0.16, 0.44, 8) * calm, hold(round, 0.62, 0.88, 6) * calm
			local beat = calm * sin(t * 1.9) + w * sin(g * 2)
			local late = calm * sin(t * 1.9 - 0.9) + w * sin(g * 2 - 0.9)
			local gust = sin(t * 3.4) * fan
			p.body = T(sin(t * 0.6) * 0.4 * calm, -beat * 0.35, 0) * A(-w * 21 + stand * 3 + late, sin(t * 0.45) * 6 * calm - gust * 4, sin(t * 0.6 - 0.5) * 3 * calm + w * sin(g) * 3)
			p.torso = A(late * 1.5 + stand * 4 - w * 4, -gust * 9, gust * 3)
			p.head = A(w * 21 - stand * 7 + fan * 4 - late, sin(t * 0.55) * 13 * calm * (1 - fan) + gust * 5, sin(t * 0.8) * 4 * calm)
			p.mane = A(sin(t * 1.7) * 5 - w * 9, sin(t * 1.3) * 6, 0)
			p.armR, p.armL = A(stand * 13 - w * 12 + late * 2, 0, stand * 9 + beat * 2), A(fan * 15 - w * 7 + late * 2, 0, -fan * 12 - beat * 2 - stand * 5)
			p.foreR, p.foreL = A(stand * 9 + late * 2, 0, 0), A(fan * 11 + late * 2, gust * 14, 0)
			p.spear = A(-stand * 14 + w * 30 - late * 2, 0, -stand * 9 + w * 8 - beat)
			p.fan = A(-fan * 9 + gust * 10, gust * 19, gust * 8 + sin(t * 1.2) * 4)
			p.wingR, p.wingL = A(late * -3, beat * -5 - w * 13 + stand * 9, beat * 12 + stand * 7 - 3), A(late * -3, beat * 5 + w * 13 - stand * 9, -beat * 12 - stand * 7 + 3)
			p.wingBR, p.wingBL = A(0, w * -7, late * 13 + stand * 7 - 4), A(0, w * 7, -late * 13 - stand * 7 + 4)
			p.thighR, p.thighL = A(-w * 22 + sin(t * 1.2) * 4 + beat, 0, 0), A(-w * 9 + sin(t * 1.2 - 1.2) * 5 + beat, 0, 0)
			p.calfR, p.calfL = A(sin(t * 1.2 - 0.7) * 6 - w * 9, 0, 0), A(sin(t * 1.2 - 1.9) * 7 - w * 15, 0, 0)
			p.coat = A(late * 5 - w * 17, sin(t * 0.9) * 5, 0)
			return 3 + sin(t * 0.8) * 0.5 * calm, 0
		end,
		ThunderNue = function(t, w, p, g)
			-- the face watches you. The snake watches whatever the face has missed
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("ThunderNue", PAIRS, w, g, p)
			local round = t * 0.065 % 1
			local roar, crouch = hold(round, 0.56, 0.82, 7) * calm, hold(round, 0.1, 0.42, 6) * calm
			local breath = sin(t * 1.3)
			p.body = T(0, breath * 0.1 - crouch * 0.6, 0) * A(-crouch * 3 + roar * 2.5 + breath * 0.5 + w * sin(g * 2) * 1.4, s * 2, s * 1.8)
			p.neck = A(roar * 7 - crouch * 4 + breath - w * (3 - sin(g * 2 - 0.5) * 3), sin(t * 0.55) * 8 * calm * (1 - roar), 0)
			p.head = A(roar * 9 + crouch * 5 + breath * 1.2 + w * (2 + sin(g * 2 - 1) * 2), sin(t * 0.55 - 0.5) * 11 * calm * (1 - roar), crouch * sin(t * 1.1) * 11 + sin(t * 0.7) * 3 * calm)
			p.jaw = A(2 - roar * 17 - math.max(0, breath) * 3 - w * 4, 0, roar * sin(t * 11) * 0.8)
			p.mane = A(breath * 1.5 + roar * 4 + w * sin(g * 2 - 1.1) * 3, 0, sin(t * 0.9) * 2 + roar * sin(t * 11) * 0.9)
			p.back = A(breath + roar * 3 + w * sin(g * 2 - 1.5) * 2, 0, -s * 2)
			local strike = hold(t * 0.13 % 1, 0.7, 0.92, 12) * calm
			p.tailA = A(sin(t * 0.8) * 3 - strike * 6 - w * 2, sin(t * 0.7) * 7 - s * 5, sin(t * 0.6) * 4)
			p.tailB = A(sin(t * 0.8 - 0.7) * 4 - strike * 9, sin(t * 0.7 - 0.7) * 11 - w * sin(g - 0.7) * 7, sin(t * 0.6 - 0.7) * 6)
			p.snake = A(sin(t * 0.8 - 1.4) * 7 + strike * 5 - w * 4, sin(t * 0.7 - 1.4) * 19 * (1 - strike), sin(t * 1.5) * 5)
			p.snakeJaw = A(9 - strike * 21 - math.max(0, sin(t * 2.1)) ^ 4 * 8, 0, 0)
			return bob, 0
		end,
		SilkWidow = function(t, w, p, g)
			-- eight legs hurry so that everything above the sash can stand perfectly still
			local calm = 1 - w
			crawl("SilkWidow", EIGHT, w, g, p)
			for i, item in EIGHT do
				local side = if item[1]:sub(-1) == "R" then 1 else -1
				p[item[1]] = (p[item[1]] or CFrame.identity) * A(0, 0, side * math.max(0, sin(t * 0.9 + i * 2.4)) ^ 7 * 7 * calm)
			end
			local round = t * 0.06 % 1
			local cast, listen = hold(round, 0.56, 0.84, 7) * calm, hold(round, 0.1, 0.4, 6) * calm
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.8)
			p.body = T(0, breath * 0.15 - cast * 0.5, 0) * A(-cast * 2, sin(t * 0.4) * 3 * calm, w * sin(g) * 1)
			p.belly = A(late * 3 + cast * 9 + w * sin(g * 2) * 2, sin(t * 0.7) * 4, 0)
			p.torso = A(breath * 1.2 - cast * 9 + listen * 3, sin(t * 0.4 - 0.4) * 6 * calm, listen * 5)
			p.head = A(-cast * 5 + late * 1.5, sin(t * 0.4 - 0.8) * 12 * calm * (1 - cast), listen * 13 + sin(t * 0.7) * 2)
			p.hair = A(late * 2 + cast * 6 - w * 7, 0, -listen * 6 + sin(t * 0.9) * 2)
			p.armR, p.armL = A(cast * 5 + breath, 0, cast * 5 + breath * 1.6), A(cast * 5 + breath, 0, -cast * 5 - breath * 1.6)
			p.foreR, p.foreL = A(-cast * 13 + late * 2, 0, cast * 4 + late * 2), A(-cast * 13 + late * 2, 0, -cast * 4 - late * 2)
			p.web = T(0, breath * 0.12, -cast * 1.8) * A(-cast * 7 + late, 0, sin(t * 0.6) * 5)
			return 0.2, 0
		end,
		BoneShogun = function(t, w, p, g)
			-- pulls himself forward by his hands, and the ground comes with him. He is still looking for whoever gave the order
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("BoneShogun", TWO, w, g, p)
			local round = t * 0.045 % 1
			local roar, search = hold(round, 0.54, 0.82, 7) * calm, hold(round, 0.08, 0.42, 6) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.8)
			p.body = T(0, breath * 0.3 - roar * 0.5, 0) * A(breath * 0.8 + roar * 4 - search * 2 + w * (sin(g * 2) * 1.8 - 1), s * 5, -s * 2.5)
			p.neck = A(late * 1.2 - search * 4 + roar * 5, search * sin(t * 0.7) * 13 - s * 3, s * 1.5)
			p.head = A(late * 1.5 - search * 5 + roar * 9 + w * (sin(g * 2 - 0.8) * 2 + 1), search * sin(t * 0.7 - 0.5) * 13 - s * 2 + sin(t * 0.3) * 4 * calm * (1 - search) * (1 - roar), search * sin(t * 0.7 - 0.9) * 7 + roar * sin(t * 1.9) * 2)
			local clack = math.max(0, sin(t * 7)) * hold(t * 0.11 % 1, 0.3, 0.46, 10) * calm
			p.jaw = A(1 - roar * 21 - clack * 5 - math.max(0, breath) * 3 - w * 4, 0, 0)
			p.eye = T(0, sin(t * 5) * 0.12, 0) * A(0, 0, sin(t * 3.1) * 6 + s * 3)
			p.heart = T(0, breath * 0.4 + roar * 0.8, 0) * A(sin(t * 1.7) * 2, sin(t * 0.9) * 7, sin(t * 1.3) * 2)
			p.flagR, p.flagL = A(sin(t * 1.1) * 3 + roar * 4, sin(t * 1.4) * 5, s * -2 + sin(t * 0.9) * 2), A(sin(t * 1.1 + 1) * 3 + roar * 4, sin(t * 1.4 + 1) * 5, s * -2 + sin(t * 0.9 + 1) * 2)
			p.guardR, p.guardL = A(0, 0, 1 + breath * 1.2 + roar * 5 + s * 2), A(0, 0, -1 - breath * 1.2 - roar * 5 + s * 2)
			p.ground = T(0, -bob * 0.6, 0) * A(0, s * 2, 0)
			return bob, 0
		end,
		Gloomfang = function(t, w, p, g)
			-- hangs in the water like an eel and lets its lure swing. Whoever follows the light sees the jaws come together
			local calm = 1 - w
			local round = t * 0.07 % 1
			local bite, stalk = hold(round, 0.62, 0.76, 13) * calm, hold(round, 0.1, 0.6, 5) * calm
			local function swim(lag: number): number
				return calm * sin(t * 1.5 - lag) + w * sin(g - lag) * 1.35
			end
			local breath = sin(t * 1.1)
			p.body = T(swim(0.6) * 0.35, breath * 0.25, -bite * 1.6) * A(-stalk * 4 + w * sin(g * 2) * 1.5, swim(0) * -5, swim(0.4) * 4)
			p.bodyB = A(sin(t * 0.9 - 0.6) * 3 * calm, swim(1.1) * 10, 0)
			p.bodyC = A(sin(t * 0.9 - 1.3) * 5 * calm, swim(2.0) * 15, 0)
			p.tail = A(sin(t * 0.9 - 2) * 6 * calm, swim(2.9) * 19, 0)
			p.head = A(stalk * 3 - bite * 5 + breath * 1.4 - w * 3, swim(0) * 6 + sin(t * 0.45) * 8 * calm * (1 - bite), swim(0.2) * -3)
			p.jaw = A(bite * 33 + math.max(0, breath) * 5 + w * (7 + sin(g * 2) * 4), 0, 0)
			p.lure = A(sin(t * 1.3 - 0.8) * 6 - w * 12 + bite * 8, swim(-0.4) * 9 + stalk * sin(t * 2.1) * 9, swim(0.6) * 5)
			local row = calm * sin(t * 1.7 - 0.7) + w * sin(g * 2 - 0.7)
			p.finR, p.finL = A(row * 7, w * -20 - row * 6, row * 9 + stalk * 7), A(row * 7, w * 20 + row * 6, -row * 9 - stalk * 7)
			return 1.4 + sin(t * 0.8) * 0.6, 0
		end,
		Emberfist = function(t, w, p, g)
			-- looks at everything with one eye at a time, then boxes the water: left, left, right
			crawl("Emberfist", SIX, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.075 % 1
			local guard = hold(round, 0.44, 0.92, 9) * calm
			local left = (wave(round, 0.5, 0.6) + wave(round, 0.6, 0.7)) * calm
			local right = wave(round, 0.72, 0.85) * calm
			local breath = sin(t * 1.3)
			p.body = T(0, breath * 0.1 + w * math.abs(cos(g)) * 0.15, 0) * A(-guard * 1.5, sin(t * 0.4) * 4 * calm * (1 - guard), s * 1.5)
			p.chest = A(breath * 1.2 + guard * 4 - (left + right) * 5, (left - right) * -7 + sin(t * 0.55) * 7 * calm * (1 - guard) - s * 4, 0)
			p.head = A(-breath * 1.2 - guard * 4, sin(t * 0.55 - 0.6) * 10 * calm * (1 - guard) + s * 4, sin(t * 0.7) * 4 * calm)
			p.eyeR = A(sin(t * 0.63) * 13 * (1 - guard), sin(t * 0.47) * 20 * (1 - guard), sin(t * 0.8) * 7)
			p.eyeL = A(sin(t * 0.52 + 2) * 13 * (1 - guard), sin(t * 0.71 + 1) * 20 * (1 - guard), sin(t * 0.66 + 1) * 7)
			local flick = sin(t * 1.9)
			p.paddleR, p.paddleL = A(flick * 3, -guard * 12 + flick * 5, guard * 9 + s * 4), A(sin(t * 1.9 + 1) * 3, guard * 12 - sin(t * 1.9 + 1) * 5, -guard * 9 + s * 4)
			p.armR = A(guard * 6 - right * 34 + breath * 2 + w * sin(g) * 5, right * 6, 0)
			p.armL = A(guard * 6 - left * 34 + sin(t * 1.3 + 0.5) * 2 - w * sin(g) * 5, -left * 6, 0)
			p.fistR = A(-guard * 9 + right * 54 + sin(t * 1.3 - 0.7) * 3 + w * sin(g - 0.6) * 6, 0, 0)
			p.fistL = A(-guard * 9 + left * 54 + sin(t * 1.3 - 0.2) * 3 - w * sin(g - 0.6) * 6, 0, 0)
			p.belly = A(breath * 2 + guard * 3 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.8) * 5 * calm + s * 5, 0)
			p.tail = A(sin(t * 1.3 - 0.8) * 4 + guard * 9 + w * sin(g * 2 - 1.1) * 4, sin(t * 0.8 - 0.8) * 8 * calm + w * sin(g - 0.8) * 8, 0)
			return 0, 0
		end,
		Nightmantle = function(t, w, p, g)
			-- drifts with slow beats of its cloak. Now and then it wraps itself up until only the lights are left, and throws the cloak open
			local calm = 1 - w
			local round = t * 0.06 % 1
			local wrap, show = hold(round, 0.3, 0.58, 8) * calm, hold(round, 0.6, 0.9, 7) * calm
			local function beat(lag: number): number
				return calm * sin(t * 1.4 - lag) * (1 - wrap) + w * sin(g - lag) * 1.4
			end
			local fold, late = 9 + beat(0) * 9 + wrap * 28 - show * 14 + w * 8, 7 + beat(0.9) * 12 + wrap * 26 - show * 16 + w * 10
			p.body = T(0, -beat(0.5) * 0.5, 0) * A(-w * 13 + show * 6 - wrap * 5 + beat(0.8) * 2, sin(t * 0.4) * 8 * calm * (1 - show), sin(t * 0.5) * 4)
			p.cloakR, p.cloakL = A(0, fold, -wrap * 9), A(0, -fold, wrap * 9)
			p.hemR, p.hemL = A(0, late, sin(t * 1.1) * 3), A(0, -late, sin(t * 1.1 + 1) * 3)
			p.cloakBR, p.cloakBL = A(fold * 0.8, 0, wrap * 5), A(fold * 0.8, 0, -wrap * 5)
			p.hemBR, p.hemBL = A(late * 0.9, 0, sin(t * 1.3) * 4), A(late * 0.9, 0, sin(t * 1.3 + 1.4) * 4)
			p.hood = A(sin(t * 0.7) * 2.5 + w * 6 - show * 4, 0, sin(t * 0.5 - 0.6) * 4)
			p.hoodB = A(sin(t * 0.7 - 0.9) * 5 + w * 8 - show * 7, 0, sin(t * 0.5 - 1.3) * 8)
			local row = calm * sin(t * 2.1) + w * sin(g * 2)
			p.earR, p.earL = A(0, -row * 9, row * 10 + show * 8), A(0, row * 9, -row * 10 - show * 8)
			p.beak = A(0, 0, sin(t * 0.8) * 12)
			return 1.8 + sin(t * 0.6) * 0.8 * calm - beat(0.3) * 0.4, 0
		end,
		Dreadhelm = function(t, w, p, g)
			-- heavy as a gate. It lifts its head, opens its mouth and brings the two blades together
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Dreadhelm", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local gape, clap = hold(round, 0.42, 0.72, 7) * calm, hold(round, 0.7, 0.84, 14) * calm
			local breath = sin(t * 0.95)
			p.body = T(0, breath * 0.12 - clap * 0.3, 0) * A(breath * 0.7 + gape * 3 - clap * 1.5 + w * sin(g * 2) * 1.4, s * 2, s * 2.2)
			p.head = A(breath * 1.4 + gape * 9 - clap * 6 + w * (sin(g * 2 - 0.6) * 3 - 2), sin(t * 0.42) * 11 * calm * (1 - gape) * (1 - clap) - s * 3, gape * sin(t * 2.2) * 2)
			p.jaw = A(3 - gape * 11 + clap * 21 - math.max(0, breath) * 4 - w * 3, 0, 0)
			p.back = A(breath * -1.2, sin(t * 0.7) * 5 * calm - s * 7, 0)
			p.tail = A(sin(t * 0.6) * 3, sin(t * 0.7 - 0.8) * 9 * calm - w * sin(g - 0.7) * 11, 0)
			p.fluke = A(0, sin(t * 0.7 - 1.6) * 13 * calm - w * sin(g - 1.4) * 15, 0)
			return bob, 0
		end,
		Siren = function(t, w, p, g)
			-- holds up her light and looks past it at you. When she sings, every ray stands on end
			local calm = 1 - w
			local round = t * 0.055 % 1
			local sing, call = hold(round, 0.55, 0.86, 7) * calm, hold(round, 0.08, 0.48, 6) * calm
			local function flow(lag: number): number
				return calm * sin(t * 1.15 - lag) + w * sin(g - lag) * 1.4
			end
			local breath = sin(t * 0.9)
			p.body = T(flow(0.8) * 0.3, breath * 0.25, 0) * A(-w * 14 + sing * 3 + flow(0) * 1.5, sin(t * 0.38) * 8 * calm, flow(0.4) * 2.5)
			p.chest = A(breath * 1.6 + sing * 6 + w * 4, flow(0.2) * 3, -flow(0.3) * 2)
			p.head = A(-3 + sing * 8 + call * 3 + w * 8, sin(t * 0.38 - 0.7) * 12 * calm * (1 - sing), call * 8 + sin(t * 0.7) * 3 * (1 - sing))
			p.mane = A(-sing * 9 + sin(t * 1.3) * 3 + w * 8, 0, sin(t * 0.9) * 2 + sing * sin(t * 5) * 1.2)
			p.armR = A(call * 9 + breath * 2, 0, call * 7 + sing * 6)
			p.foreR = A(sin(t * 0.8) * 5 + call * 8, sin(t * 0.6) * 6, 0)
			p.armL = A(sing * 16 + breath * 2 - w * 10, 0, -sing * 14 - flow(0.5) * 3)
			p.foreL = A(call * (12 + sin(t * 2.2) * 9) + sing * 9 - w * 8, sin(t * 0.7 + 1) * 6, 0)
			local open, late = flow(0.9) * 5 + sing * 12 - w * 16, flow(1.6) * 7 + sing * 9 - w * 20
			p.veilR, p.veilL = A(flow(1.2) * 3, -w * 22, open), A(flow(1.2) * 3, w * 22, -open)
			p.veilBR, p.veilBL = A(flow(1.7) * 4, -w * 20, late), A(flow(1.7) * 4, w * 20, -late)
			p.tailA = A(flow(1.2) * 5 + w * 12, flow(0.9) * 4, 0)
			p.tailB = A(flow(1.9) * 6, flow(1.7) * 8, 0)
			p.tailC = A(flow(2.6) * 5, flow(2.4) * 12, 0)
			p.fan = A(flow(3.2) * 10, flow(3.1) * 14, 0)
			return 1.6 + sin(t * 0.7) * 0.8, 0
		end,
		Leviathan = function(t, w, p, g)
			-- the head hardly moves. Behind it, one arch after the other, the rest of him goes on swimming
			local calm = 1 - w
			local round = t * 0.045 % 1
			local roar, stare = hold(round, 0.54, 0.84, 6) * calm, hold(round, 0.08, 0.44, 6) * calm
			local function deep(lag: number): number
				return calm * sin(t * 0.7 - lag) + w * sin(g - lag)
			end
			local breath, after = sin(t * 0.7), sin(t * 0.7 - 0.8)
			p.neck = T(0, roar * 1.5 - stare * 2, 0) * A(after * 1.2 + roar * 5 - stare * 4 + deep(0) * 1, sin(t * 0.31) * 5 * calm * (1 - roar), deep(0.5) * 1.5)
			p.head = A(after * 1.3 + roar * 8 + stare * 2 - w * 2, sin(t * 0.31 - 0.6) * 9 * calm * (1 - roar), sin(t * 0.43) * 3 * calm + roar * sin(t * 1.9) * 2)
			local spread = roar * 13 - stare * 7 + math.max(0, breath) * 3 + w * 4
			p.jawR, p.jawL = A(5 - roar * 12 + stare * 5 - breath * 1.5, spread * 0.5, spread), A(5 - roar * 12 + stare * 5 - breath * 1.5, -spread * 0.5, -spread)
			p.crown = A(-roar * 3 + after, 0, 0)
			p.archA = T(0, deep(1.0) * 4, 0) * A(deep(1.6) * 3, deep(1.2) * 2, deep(1.9) * 2)
			p.archB = T(0, deep(2.4) * 5, 0) * A(deep(3.0) * 3, deep(2.6) * 2, deep(3.3) * 2)
			p.archC = T(0, deep(3.8) * 4.5, 0) * A(deep(4.4) * 3, 0, deep(4.7) * 2)
			p.fluke = T(0, deep(5.2) * 5, 0) * A(deep(5.6) * 6, deep(5.0) * 7, deep(6.2) * 9 + roar * 8)
			return 0, 0
		end,
		Reefjaw = function(t, w, p, g)
			-- it only knows how to wait with its mouth open. On land it has learned to walk while it waits
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Reefjaw", PAIRS, w, g, p)
			local round = t * 0.07 % 1
			local snap, gape = wave(round, 0.52, 0.66) * calm, hold(round, 0.08, 0.46, 6) * calm
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.9)
			p.body = T(0, breath * 0.14, 0) * A(breath * 0.5 + w * sin(g * 2) * 1.2, s * 1.5, s * 2)
			p.head = A(gape * 6 - snap * 5 + late + w * (sin(g * 2 - 0.7) * 2 - 1), sin(t * 0.5) * 9 * calm - s * 2, sin(t * 0.63) * 2 * calm)
			p.upper = A(gape * 9 - snap * 16 + late * 1.5 + w * sin(g * 2 - 1) * 2, 0, 0)
			p.lower = A(-gape * 9 + snap * 14 - late * 2 - w * sin(g * 2 - 1) * 2, 0, 0)
			p.crown = A(late * 1.2 + w * sin(g * 2 - 1.2) * 1.5, 0, sin(t * 0.8) * 1.8 - s * 2)
			p.tail = A(breath * 2 + w * 3, sin(t * 0.9) * 9 * calm - s * 8, 0)
			return bob, 0
		end,
		Faultmaw = function(t, w, p, g)
			-- reads the street with sixteen fingers. Whatever trembles, it finds
			crawl("Faultmaw", SPRAWL, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.06 % 1
			local feel, roar = hold(round, 0.08, 0.46, 6) * calm, hold(round, 0.58, 0.84, 7) * calm
			local breath = sin(t * 1.3)
			local tremble = sin(t * 13) * (0.5 + feel * 1.6)
			p.body = T(0, breath * 0.12 - feel * 0.35 + w * math.abs(cos(g)) * 0.2, 0) * A(-feel * 2 + roar * 2, s * 3, s * 2)
			p.back = A(breath * 0.7, 0, -s * 1.5)
			p.head = A(-feel * 7 + roar * 10 + breath * 1.2 - w * 2, sin(t * 0.7) * (5 + feel * 8) * calm - s * 4, sin(t * 0.55) * 3 * calm)
			p.jaw = A(3 - roar * 17 - math.max(0, breath) * 3 - w * 3, 0, 0)
			local open = feel * 9 - roar * 14 + sin(t * 1.7) * 3
			p.starR, p.starL = A(tremble * 0.6, open + 3 + tremble, sin(t * 1.1) * 3), A(-tremble * 0.6, -open - 3 + tremble, -sin(t * 1.1 + 0.6) * 3)
			p.tail = A(breath * 2, sin(t * 1.1) * 12 * calm - s * 12, 0)
			return 0, 0
		end,
		Venomlash = function(t, w, p, g)
			-- the front of it is always deciding whether to strike; the back is still arriving
			crawl("Venomlash", WAVE, w, g, p)
			local calm = 1 - w
			local round = t * 0.075 % 1
			local rear, strike = hold(round, 0.1, 0.5, 5) * calm, wave(round, 0.52, 0.74) * calm
			local sway, late, last = sin(t * 0.9), sin(t * 0.9 - 0.7), sin(t * 0.9 - 1.4)
			local run = w * sin(g)
			p.body = T(0, w * math.abs(cos(g)) * 0.15, 0) * A(0, run * 1.2, 0)
			p.neckA = A(rear * 3 - strike * 6 + sin(t * 1.3) * 0.8 - w * 3, sway * 3 * calm + run * 3, sway * 2 * calm)
			p.neckB = A(rear * 6 - strike * 11 + sin(t * 1.3 - 0.6) * 1.2 - w * 5, late * 5 * calm + w * sin(g - 0.7) * 5, late * 3 * calm)
			p.head = A(-rear * 9 + strike * 9 + sin(t * 1.3 - 1.2) * 2 + w * 7, last * 8 * calm + w * sin(g - 1.4) * 4, -late * 5 * calm)
			local bite = rear * 11 - strike * 13 + sin(t * 2.1) * 2
			p.fangR, p.fangL = A(0, -bite, bite * 0.4), A(0, bite, -bite * 0.4)
			p.feelR = A(sin(t * 1.6) * 6 + w * 7, sin(t * 1.1) * 9, sin(t * 1.4) * 6)
			p.feelL = A(sin(t * 1.6 + 1.1) * 6 + w * 7, sin(t * 1.1 + 0.8) * 9, sin(t * 1.4 + 1.9) * 6)
			p.mid, p.mid2 = A(0, w * sin(g - 1.5) * 1.6, sin(t * 0.7) * 0.8 * calm), A(0, w * sin(g - 2.4) * 2, sin(t * 0.7 - 0.9) * 1.2 * calm)
			p.tail = A(sin(t * 0.9 - 2) * 2, w * sin(g - 3.2) * 3 + sin(t * 0.6) * 2.5 * calm, 0)
			return 0, 0
		end,
		Stormweaver = function(t, w, p, g)
			-- it swims in the storm as if the sky were deep water, and closes a hand whenever it wants thunder
			local calm = 1 - w
			local round = t * 0.065 % 1
			local cast, gather = hold(round, 0.6, 0.86, 7) * calm, hold(round, 0.1, 0.5, 5) * calm
			local swim = function(lag: number): number
				return calm * sin(t * 1.2 - lag) + w * sin(g * 2 - lag)
			end
			p.body = T(sin(t * 0.5) * 0.6 * calm, swim(0) * 0.4, 0) * A(swim(0.4) * 2 + cast * 4 - w * 7, sin(t * 0.42) * 7 * calm, sin(t * 0.5 - 0.6) * 4 * calm + w * sin(g) * 4)
			p.neck = A(swim(0.9) * -3 - gather * 4 + cast * 5 + w * 3, sin(t * 0.42 - 0.5) * 7 * calm, 0)
			p.head = A(swim(1.4) * -3 - gather * 3 + cast * 7 + w * 5, sin(t * 0.42 - 0.9) * 9 * calm, sin(t * 0.7) * 4 * calm)
			p.jaw = A(5 - cast * 15 - math.max(0, sin(t * 1.4)) * 4 - w * 3, 0, 0)
			p.hornR, p.hornL = A(swim(1.8) * 4 + w * -7, 0, sin(t * 1.3) * 4), A(swim(1.8) * 4 + w * -7, 0, -sin(t * 1.3 + 0.5) * 4)
			local flap, close = swim(0.2) * 8, gather * 14 - cast * 11
			p.armAR, p.armAL = A(0, close * 0.6 - w * 7, flap + cast * 5), A(0, -close * 0.6 + w * 7, -flap - cast * 5)
			p.fanAR, p.fanAL = A(-close * 0.5 + swim(0.8) * 4, close + swim(0.7) * 5, -close * 0.4), A(-close * 0.5 + swim(0.8) * 4, -close - swim(0.7) * 5, close * 0.4)
			p.lowAR, p.lowAL = A(close * 0.5 - swim(0.8) * 4, close + swim(1) * 6, close * 0.5), A(close * 0.5 - swim(0.8) * 4, -close - swim(1) * 6, -close * 0.5)
			p.hind = A(swim(1.2) * -5, sin(t * 0.42 + 0.6) * 5 * calm - w * sin(g - 0.6) * 5, 0)
			p.armBR, p.armBL = A(0, swim(1.6) * 6, swim(1.3) * 10), A(0, -swim(1.6) * 6, -swim(1.3) * 10)
			p.tail = A(swim(1.9) * -7, sin(t * 0.42 + 1.1) * 7 * calm - w * sin(g - 1.2) * 7, 0)
			p.armCR, p.armCL = A(0, swim(2.2) * 7, swim(2) * 11), A(0, -swim(2.2) * 7, -swim(2) * 11)
			p.tip = A(swim(2.6) * -8, sin(t * 0.42 + 1.6) * 8 * calm, 0)
			p.mast = A(swim(2.6) * 9 + w * 11, sin(t * 0.6) * 8, sin(t * 0.8) * 8)
			return 2.4 + sin(t * 0.8) * 0.6 * calm, 0
		end,
		Cindercrag = function(t, w, p, g)
			-- every step is a small earthquake. It doesn't notice; it is one itself
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Cindercrag", SIX, w, g, p)
			local round = t * 0.05 % 1
			local press, burst = hold(round, 0.12, 0.5, 4) * calm, hold(round, 0.54, 0.8, 7) * calm
			local breath = sin(t * 0.9)
			local shake = sin(t * 17) * press * 0.12
			p.hips = T(shake, breath * 0.1, 0) * A(w * sin(g * 2) * 0.8, s * 1.4, s * 1.2)
			p.chest = T(0, breath * 0.18 - press * 0.5 + burst * 0.4, 0) * A(-press * 2.5 + burst * 5 + breath * 0.6, s * -2.5 + sin(t * 0.4) * 2.5 * calm, 0)
			p.face = T(0, 0, shake) * A(press * -3 + burst * 5 + breath * 0.8, sin(t * 0.4 - 0.5) * 6 * calm * (1 - burst), 0)
			p.jaw = A(5 * press - burst * 15 - math.max(0, breath) * 2 - w * 2, 0, shake * 5)
			local flare = burst * 1.5 - press * 1.2
			p.fire = T(sin(t * 5.3) * 0.12, flare + sin(t * 3.7) * 0.3, 0) * A(sin(t * 4.1) * 2.5, sin(t * 0.9) * 10, sin(t * 4.7) * 2.5)
			p.cinder = T(0, sin(t * 1.7) * 0.8 + burst * 3 - press * 2, 0) * A(sin(t * 0.7) * 5, t * 24 % 360, sin(t * 0.9) * 5)
			return bob, 0
		end,
		Harbinger = function(t, w, p, g)
			-- the tide comes in with him. When the jaw drops, everybody in the city can read by it
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.042 % 1
			local roar, search = hold(round, 0.54, 0.82, 6) * calm, hold(round, 0.08, 0.44, 5) * calm
			local breath, late = sin(t * 0.75), sin(t * 0.75 - 0.8)
			local wade = w * sin(g * 2)
			p.body = T(0, breath * 0.35 + wade * 0.5, 0) * A(breath * 0.6 - w * 2, s * 3, s * 2)
			p.chest = T(0, late * 0.25, 0) * A(late * 0.8 + roar * 5 - search * 2 + wade * 1.2, s * -5 + sin(t * 0.32) * 3 * calm, 0)
			p.sac = T(0, 0, -math.max(0, late) * 0.5 - roar * 1.3)
			p.head = A(late * 1.2 + roar * 6 - search * 5 - w * 1, search * sin(t * 0.6) * 11 + sin(t * 0.32 - 0.5) * 4 * calm * (1 - search) + s * 4, search * sin(t * 0.6 - 0.5) * 3 + roar * sin(t * 2.1) * 1.4)
			p.jaw = A(2 - roar * 11 - math.max(0, breath) * 2 + search * 2 + w * sin(g * 2 - 0.6) * 1.5, 0, 0)
			p.crown = A(late * 0.5, 0, sin(t * 23) * 0.35 * roar)
			p.padR, p.padL = T(0, late * 0.2, 0) * A(0, 0, 0.6 + late * 1.2 + roar * 4), T(0, late * 0.2, 0) * A(0, 0, -0.6 - late * 1.2 - roar * 4)
			p.armR = A(roar * 7 + late * 1.5 - s * 17, 0, roar * 11 + late * 1.6)
			p.armL = A(roar * 7 + sin(t * 0.75 - 1.2) * 1.5 + s * 17, 0, -roar * 11 - late * 1.6)
			p.foreR = A(roar * 12 + sin(t * 0.75 - 1.3) * 2 - s * 11 + w * 4, -roar * 7, roar * 5)
			p.foreL = A(roar * 12 + sin(t * 0.75 - 1.7) * 2 + s * 11 + w * 4, roar * 7, -roar * 5)
			p.handR = A(-roar * 13 + sin(t * 1.1) * 4 - w * 5, roar * -5, sin(t * 0.8) * 4)
			p.handL = A(-roar * 13 + sin(t * 1.1 + 1.3) * 4 - w * 5, roar * 5, sin(t * 0.8 + 1) * 4)
			p.bridge = A(sin(t * 0.75 - 1.5) * 1.4 - roar * 2 + w * sin(g * 2 - 1.2) * 2, 0, sin(t * 0.9) * 1.1 - s * 1.5)
			p.anchor = A(sin(t * 0.75 - 1.4) * 1.2 - roar * 2, 0, sin(t * 0.6) * 0.8 - s)
			p.ground = A(0, t * 5 % 360, 0)
			return 0, 0
		end,
		Argus = function(t, w, p, g)
			-- struts like a king who owns the road. When the wheel closes, it has made up its mind about you
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Argus", TWO, w, g, p)
			local round = t * 0.075 % 1
			local threat, peer = hold(round, 0.5, 0.82, 7) * calm, hold(round, 0.08, 0.38, 7) * calm
			local breath, late = sin(t * 1.4), sin(t * 1.4 - 0.9)
			p.body = T(0, breath * 0.08 - threat * 0.5, 0) * A(breath * 0.6 - threat * 4, s * 3, s * 3)
			p.neck = A(-threat * 9 + breath + w * (sin(g * 2) * 7 - 2), sin(t * 0.7) * 8 * calm * (1 - threat), 0)
			p.head = A(threat * 6 + late - w * sin(g * 2 - 0.4) * 6, sin(t * 0.7 - 0.5) * 12 * calm * (1 - threat), peer * sin(t * 1.3) * 15)
			p.jaw = A(4 - threat * 12 - math.max(0, sin(t * 2.3)) ^ 6 * 9 * calm - w * 3, 0, 0)
			local shiver = threat * sin(t * 12) * 1.2
			p.fan = A(-threat * 9 + late * 1.5 + w * (9 + sin(g * 2 - 0.8) * 3), 0, shiver)
			local fold = late * 1.5 + threat * 2 - w * 16
			p.fanR, p.fanL = A(-threat * 9 + late * 1.2 + w * 13, -threat * 7, fold * 0.8 + shiver), A(-threat * 9 + late * 1.2 + w * 13, threat * 7, -fold * 0.8 + shiver)
			local lift = breath * 1.5 + threat * 15 + w * sin(g * 2 - 0.5) * 5
			p.wingR, p.wingL = A(0, threat * 8 - w * 9, lift), A(0, -threat * 8 + w * 9, -lift)
			p.wingBR, p.wingBL = A(0, threat * 9 - w * 14, late * 2 + threat * 9), A(0, -threat * 9 + w * 14, -late * 2 - threat * 9)
			return bob, 0
		end,
		Gorgon = function(t, w, p, g)
			-- glides as if she had never hurried in her life. The snakes hurry for her
			local calm = 1 - w
			local round = t * 0.06 % 1
			local gaze, beckon = hold(round, 0.54, 0.84, 7) * calm, hold(round, 0.08, 0.44, 6) * calm
			local function coil(lag: number): number
				return calm * sin(t * 0.9 - lag) * 0.5 + w * sin(g - lag)
			end
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.8)
			p.body = T(0, breath * 0.12, 0) * A(-w * 5 + gaze * 2, coil(0) * 5, coil(0.4) * 2.5)
			p.torso = A(breath * 1.2 - gaze * 7 - w * 3, sin(t * 0.45) * 7 * calm * (1 - gaze) - coil(0.3) * 4, -coil(0.6) * 4)
			p.head = A(-gaze * 4 + late * 1.5 + w * 7, sin(t * 0.45 - 0.7) * 13 * calm * (1 - gaze), beckon * 11 + sin(t * 0.7) * 3 * (1 - beckon))
			local hiss = gaze * sin(t * 9) * 1.6
			p.hair = A(sin(t * 1.7) * 4 - gaze * 7 + w * 6, 0, sin(t * 1.3) * 5 + hiss)
			p.hairR, p.hairL = A(sin(t * 1.5 + 1) * 5 - gaze * 6 + w * 7, sin(t * 1.1) * 5, sin(t * 1.8) * 6 + gaze * 7 + hiss), A(sin(t * 1.5 + 2.4) * 5 - gaze * 6 + w * 7, sin(t * 1.1 + 2) * 5, -sin(t * 1.8 + 1.7) * 6 - gaze * 7 + hiss)
			p.armR, p.armL = A(gaze * 10 + breath * 2 - w * 8, 0, gaze * 9 + breath * 2), A(gaze * 10 + late * 2 - w * 8 + beckon * 5, 0, -gaze * 9 - breath * 2)
			p.foreR, p.foreL = A(-gaze * 8 + late * 3 - w * 9, sin(t * 0.8) * 5, 0), A(-gaze * 8 + breath * 3 - w * 9 + beckon * 8, sin(t * 0.8 + 2) * 5, 0)
			p.handR, p.handL = A(sin(t * 1.6) * 7 + gaze * 8, sin(t * 0.9) * 7, 0), A(sin(t * 1.6 + 1.5) * 7 + gaze * 8 + beckon * sin(t * 2.7) * 9, sin(t * 0.9 + 1) * 7, 0)
			p.tailA = A(0, coil(0.5) * 7, 0)
			p.tailB = A(0, coil(1.3) * 9, 0)
			p.tailC = A(0, coil(2.1) * 11, 0)
			p.tailD = A(0, coil(2.9) * 14, 0)
			return 0, 0
		end,
		Chimera = function(t, w, p, g)
			-- three tempers on four legs: while the lion burns, the goat has already seen you and the snake has already chosen a place
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Chimera", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local roar, crouch = hold(round, 0.55, 0.82, 7) * calm, hold(round, 0.1, 0.42, 6) * calm
			local breath = sin(t * 1.2)
			p.body = T(0, breath * 0.12 - crouch * 0.5, 0) * A(-crouch * 2.5 + roar * 2.5 + breath * 0.5 + w * sin(g * 2) * 1.4, s * 2, s * 2)
			p.neck = A(roar * 6 - crouch * 4 + breath - w * (3 - sin(g * 2 - 0.5) * 3), sin(t * 0.5) * 7 * calm * (1 - roar), 0)
			p.head = A(roar * 8 + crouch * 5 + breath * 1.2 + w * (2 + sin(g * 2 - 1) * 2), sin(t * 0.5 - 0.5) * 9 * calm * (1 - roar), sin(t * 0.7) * 3 * calm)
			p.jaw = A(4 - roar * 15 - math.max(0, breath) * 3 - w * 3, 0, roar * sin(t * 11) * 0.8)
			p.mane = A(breath * 1.5 + roar * 4 + w * sin(g * 2 - 1.1) * 3, 0, sin(t * 0.9) * 2 + roar * sin(t * 11) * 0.9)
			local look = hold(t * 0.09 % 1, 0.2, 0.6, 6) * calm
			p.goatNeck = A(sin(t * 0.9) * 3 - look * 5 + w * (sin(g * 2 - 1.3) * 4 - 2), sin(t * 0.6 + 1) * 6 * calm, sin(t * 0.7) * 3 - look * 5 - s * 3)
			p.goat = A(sin(t * 0.9 - 0.7) * 4 - look * 7 + w * sin(g * 2 - 1.9) * 4, sin(t * 0.6 + 0.4) * 12 * calm, look * 8 + s * 3)
			p.goatJaw = A(3 - math.max(0, sin(t * 1.9)) ^ 3 * 10 * (1 - w * 0.5), 0, 0)
			local strike = hold(t * 0.13 % 1, 0.68, 0.92, 11) * calm
			p.tailA = A(sin(t * 0.8) * 3 - strike * 6 - w * 2, sin(t * 0.7) * 6 - s * 5, sin(t * 0.6) * 4)
			p.tailB = A(sin(t * 0.8 - 0.7) * 4 - strike * 8, sin(t * 0.7 - 0.7) * 9 - w * sin(g - 0.7) * 7, sin(t * 0.6 - 0.7) * 5)
			p.snake = A(sin(t * 0.8 - 1.4) * 6 + strike * 5 - w * 4, sin(t * 0.7 - 1.4) * 14 * (1 - strike), sin(t * 1.4) * 5)
			p.snakeJaw = A(12 - strike * 18 - math.max(0, sin(t * 2.1)) ^ 4 * 8, 0, 0)
			return bob, 0
		end,
		Hundredhand = function(t, w, p, g)
			-- an engine that was built to keep a gate shut. The body stays level and only turns; the six arms do the walking, like a spider's
			local calm = 1 - w
			crawl("Hundredhand", SIX, w, g, p)
			for i, item in SIX do
				local side = if item[1]:sub(-1) == "R" then 1 else -1
				p[item[1]] = (p[item[1]] or CFrame.identity) * A(0, 0, side * math.max(0, sin(t * 0.8 + i * 2.1)) ^ 9 * 6 * calm)
			end
			local round = t * 0.055 % 1
			local rage, search = hold(round, 0.56, 0.84, 7) * calm, hold(round, 0.08, 0.44, 6) * calm
			local breath, late = sin(t * 1.0), sin(t * 1.0 - 0.8)
			local turn = math.clamp(sin(t * 0.55) * 2.4, -1, 1) -- the helmets turn, stop, and turn back
			p.body = T(0, breath * 0.12 - rage * 0.9 + w * (1 - math.abs(sin(g))) * 0.3, 0) * A(rage * 2.5, sin(t * 0.4) * 5 * calm, 0)
			p.head = A(rage * 5 - search * 3, turn * 15 * calm * (1 - rage) - w * sin(g) * 3, 0)
			p.lookR, p.lookL = A(-search * 4, -turn * 17, 0), A(-search * 4, -turn * 17, 0)
			p.gate = T(0, late * 0.25 + rage * 0.9, 0) * A(late * 1.2 - rage * 4 + w * sin(g * 2 - 0.6) * 1.2, 0, sin(t * 0.7) * 1.6 + w * sin(g - 0.5) * 2 + rage * sin(t * 8) * 0.8)
			p.door = A(0, 12 + sin(t * 0.8) * 14 + rage * 10 + w * sin(g - 1) * 9, -sin(t * 0.7 - 0.6) * 2)
			p.grabR, p.grabL = A(breath * 3 + rage * 9, search * 9 - rage * 6, late * 3), A(late * 3 + rage * 9, -search * 9 + rage * 6, -breath * 3)
			p.clawR, p.clawL = A(sin(t * 1.3) * 7 + rage * 10 - w * 6, sin(t * 0.9) * 8, 0), A(sin(t * 1.3 + 1.7) * 7 + rage * 10 - w * 6, sin(t * 0.9 + 2) * 8, 0)
			p.highR, p.highL = A(late * 3, 0, sin(t * 0.9) * 4 + rage * 8), A(breath * 3, 0, -sin(t * 0.9 + 1) * 4 - rage * 8)
			p.fistR, p.fistL = A(sin(t * 1.1 - 0.6) * 8 - rage * 9, sin(t * 0.7) * 8, sin(t * 1.2) * 5), A(sin(t * 1.1 + 1) * 8 - rage * 9, sin(t * 0.7 + 2) * 8, sin(t * 1.2 + 2) * 5)
			return 0, 0
		end,
		Minotaur = function(t, w, p, g)
			-- walks the way a wall would walk. Every so often he lowers his horns, only to see whether you flinch
			local calm, s = 1 - w, w * sweep(g)
			local bob = legs("Minotaur", TWO, w, g, p)
			local round = t * 0.055 % 1
			local lower, raise = hold(round, 0.1, 0.44, 6) * calm, hold(round, 0.58, 0.84, 7) * calm
			local breath, late = sin(t * 1.2), sin(t * 1.2 - 0.8)
			p.body = T(0, breath * 0.08 - lower * 0.4, 0) * A(-w * 3, s * 4, w * sin(g) * 1.5)
			p.torso = A(breath * 1.4 - lower * 8 + raise * 5 - w * 5, -s * 9 + sin(t * 0.5) * 4 * calm, -w * sin(g) * 1.5)
			p.head = A(late * 2 - lower * 9 + raise * 8 + w * (6 + sin(g * 2) * 2), sin(t * 0.5 - 0.5) * 11 * calm * (1 - lower) + s * 5, lower * sin(t * 1.6) * 7)
			p.jaw = A(5 - raise * 11 - lower * math.max(0, sin(t * 3)) * 5 - math.max(0, breath) * 4, 0, 0)
			p.armR = A(raise * 13 + breath * 2 - s * 11, 0, raise * 7 + breath * 1.5)
			p.foreR = A(raise * 14 + late * 2 + w * 5, 0, 0)
			p.axe = A(-raise * 14 - late * 2 + s * 5, 0, -raise * 8 + sin(t * 0.7) * 2)
			p.armL = A(lower * 7 + late * 2 + s * 9 + raise * 4, 0, -lower * 6 - breath * 1.5)
			p.foreL = A(lower * 9 + late * 2 + w * 5, lower * 8, 0)
			p.shield = A(-lower * 5 + sin(t * 0.8) * 2, sin(t * 0.6) * 4, late * 2)
			p.cape = A(-breath * 1.5 - w * (13 + sin(g * 2 - 1) * 4) - raise * 5, 0, sin(t * 0.8) * 2 - s * 4)
			p.tail = A(-w * 9 + sin(t * 1.1) * 5, sin(t * 1.6) * 13, sin(t * 1.3) * 6)
			return bob, 0
		end,
		LastTitan = function(t, w, p, g)
			-- he will not get up. He pulls the ground towards him instead, a hand's breadth at a time
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.042 % 1
			local strain, look = hold(round, 0.52, 0.84, 6) * calm, hold(round, 0.08, 0.42, 6) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.9)
			local shake = strain * sin(t * 9) * 0.35
			p.body = T(0, breath * 0.12, 0) * A(breath * 0.4 - w * (1.5 + sin(g * 2)), s * 2, s)
			p.torso = T(0, breath * 0.35 + strain * 1.3, 0) * A(breath * 1.1 + strain * 4 - look * 2 - w * (2.5 + sin(g * 2) * 1.5), sin(t * 0.33) * 2.5 * calm + s * 5, shake - s * 1.6)
			p.head = A(late * 1.4 + strain * 5 - look * 3 + w * 3, sin(t * 0.33 - 0.6) * 9 * calm * (1 - strain), sin(t * 0.41) * 3 * calm)
			p.beard = A(late * 1.6 - strain * 7 - math.max(0, breath) * 1.5, 0, sin(t * 0.9) * 1.5)
			p.armR = A(strain * 2 - breath * 0.7, 0, strain * 3 + breath * 0.6)
			p.foreR = A(-strain * 2 - late * 0.6, 0, -strain * 2)
			p.yoke = T(0, late * 0.3 + strain * 1.6, 0) * A(late * 0.7, 0, shake * 1.4 + sin(t * 0.5) * 0.8 + strain * 1.5 + s * 1.2)
			p.armL = A(strain * 5 + breath * 0.7 + s * 11, 0, -strain * 4 - breath * 0.5)
			p.foreL = A(strain * 7 + late + s * 10, look * 4, 0)
			p.chainL = T(0, math.abs(shake) * 0.8, 0) * A(0, sin(t * 0.7) * 1.5 + shake * 2, 0)
			p.chainR = A(sin(t * 0.9) * 6 - strain * 4, 0, sin(t * 0.7) * 7 + s * 11)
			return 0, 0
		end,
		Stonewrath = function(t, w, p, g)
			-- strains against the stone, and a few more pieces of it let go. Then it leaps, one wing beating, the other as heavy as a roof
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.Stonewrath.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.085 % 1
			local strain, roar = hold(round, 0.14, 0.5, 6) * calm, hold(round, 0.56, 0.84, 8) * calm
			local breath, shake = sin(t * 1.2), sin(t * 17) * strain
			local down = w - air
			p.body = T(shake * 0.08, breath * 0.1 * calm - down * 0.2 * w - strain * 0.4, slide) * A(push * 8 * w + roar * 5, 0, shake * 0.6)
			p.chest = A(breath * 1.2 - strain * 7 + roar * 9 + push * 3 * w, sin(t * 0.5) * 5 * calm * (1 - roar), shake * 0.8)
			p.head = A(strain * -5 + roar * 13 - push * 9 * w + breath, sin(t * 0.5 - 0.6) * 13 * calm * (1 - roar) * (1 - strain), roar * sin(t * 2.3) * 4 + shake * 0.8)
			p.jaw = A(3 - roar * 23 - math.max(0, breath) * 4 - air * 9, 0, 0)
			local beat = calm * sin(t * 1.2 - 0.4) * 4 + w * sin(g + 1) * 17
			p.wingR, p.wingL = A(0, -strain * 8 + air * 5, beat + roar * 13 - strain * 7), A(0, strain * 5 - air * 3, -beat * 0.6 - roar * 7 + strain * 6 + shake * 0.7)
			local tip = calm * sin(t * 1.2 - 1.1) * 5 + w * sin(g + 0.2) * 20
			p.wingBR, p.wingBL = A(0, -strain * 12, tip + roar * 9 - strain * 9), A(0, strain * 7, -tip * 0.55 - roar * 5 + strain * 6)
			for i, side in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				p["leg" .. side] = T(0, 0, slide) * A(-air * 34 + push * 4 * w, 0, 0)
				p["arm" .. side] = A(air * 31 - push * 9 * w - roar * 6 + strain * 6 - breath, 0, s * (air * 8 + strain * 5))
				p["fore" .. side] = A(-air * 18 + roar * 4 - strain * 4 + breath * 0.6, 0, -s * strain * 5)
			end
			p.tail = A(breath * 3 - 7 * w - push * 3 * w, sin(t * 0.8) * 13 * calm, 0)
			p.shards = T(-strain * 1.3 - math.abs(shake) * 0.4, sin(t * 0.9) * 0.6 + strain * 1.1 - air * 2, 0) * A(sin(t * 0.7) * 6, sin(t * 0.45) * 9, sin(t * 0.6) * 5)
			return air * 7, 0
		end,
		Umbra = function(t, w, p, g)
			-- walks as if the floor were asleep. When it stands, the shadow goes on moving
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Umbra", PAIRS, w, g, p)
			local round = t * 0.075 % 1
			local stalk, snarl = hold(round, 0.1, 0.52, 5) * calm, hold(round, 0.58, 0.82, 9) * calm
			local breath = sin(t * 1.15)
			p.body = T(0, breath * 0.08 - stalk * 0.5, 0) * A(stalk * -1.5 + w * sin(g * 2) * 1.2, s * -3, s * 1.5)
			p.chest = T(0, w * math.abs(cos(g)) * 0.2 - stalk * 0.3, 0) * A(breath * 0.8 - stalk * 2 + snarl * 3, s * 5, s * -2)
			p.neck = A(-stalk * 7 + snarl * 6 + breath - w * 5 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.42) * 11 * calm * (1 - snarl), 0)
			p.head = A(stalk * 9 + snarl * 7 - breath + w * 5, sin(t * 0.42 - 0.5) * 12 * calm * (1 - snarl) - s * 3, snarl * sin(t * 2) * 3 + stalk * sin(t * 0.8) * 5)
			p.jaw = A(9 - snarl * 21 - math.max(0, breath) * 3 - w * 3, 0, 0)
			local flow = function(lag: number): number
				return calm * sin(t * 1.6 - lag) + w * sin(g - lag)
			end
			p.smoke = A(flow(0.3) * 3 + snarl * 7 + w * 3, flow(0) * 5, flow(0.6) * 4)
			p.smokeB = A(flow(1.1) * 5 + snarl * 6 + w * 4, flow(0.8) * 8, flow(1.4) * 5)
			p.tailA = A(sin(t * 0.8) * 5 - stalk * 7 + w * 6, flow(1) * 9, 0)
			p.tailB = A(sin(t * 0.8 - 0.8) * 7, flow(1.8) * 13, 0)
			p.tailC = A(sin(t * 0.8 - 1.6) * 8, flow(2.5) * 16, flow(3) * 7)
			return bob, 0
		end,
		Dirge = function(t, w, p, g)
			-- plays while it waits: a slow scale up its back and down again. Walking, every step is a chord
			crawl("Dirge", SPRAWL, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.06 % 1
			local crash, hum = hold(round, 0.6, 0.86, 9) * calm, hold(round, 0.06, 0.52, 5) * calm
			local breath = sin(t * 1.05)
			p.body = T(0, breath * 0.14 - crash * 0.4 + w * math.abs(cos(g)) * 0.25, 0) * A(crash * 3, s * 3.5, s * 2)
			p.bellows = T(0, -breath * 0.35 + crash * 0.7 - w * sin(g * 2) * 0.3, 0) * A(breath * 1.5, 0, 0)
			p.neck = A(breath * 1.4 + crash * 8 - hum * 3 + w * 2, sin(t * 0.47) * 8 * calm * (1 - crash) - s * 6, 0)
			p.head = A(hum * -4 + crash * 9 - breath, sin(t * 0.47 - 0.5) * 11 * calm * (1 - crash) - s * 4, sin(t * 0.7) * 4 * calm * (1 - crash))
			local clack = math.max(0, sin(t * 5.5)) * hum
			p.jaw = A(13 - crash * 23 - clack * 6 - math.max(0, breath) * 3 - w * (3 + sin(g * 2) * 4), 0, 0)
			for i, rank in { "A", "B", "C", "D", "E" } do
				local note = math.max(0, calm * sin(t * 1.7 - i * 0.95) + w * sin(g * 2 - i * 0.95))
				p["pipe" .. rank] = T(0, note * (0.7 + hum * 0.5) + crash * (1.1 + sin(t * 13 + i * 2) * 0.25), 0) * A(crash * (3 - i) * 4 + note * (3 - i) * 0.8, 0, w * sin(g - i * 0.6) * 3 + sin(t * 0.9 - i * 0.6) * 1.4 * calm)
			end
			p.tail = A(breath * 2 + crash * 6, sin(t * 0.8) * 9 * calm - s * 10, 0)
			p.tailB = A(sin(t * 1.05 - 0.8) * 4 + crash * 11, sin(t * 0.8 - 0.8) * 12 * calm + w * sin(g - 1) * -13, 0)
			return 0, 0
		end,
		Oathbane = function(t, w, p, g)
			-- the drake cannot stand still. He can. He lifts the helmet until its eyes are level with yours, and waits for the oath
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Oathbane", TWO, w, g, p)
			local round = t * 0.055 % 1
			local oath, shriek = hold(round, 0.08, 0.46, 6) * calm, hold(round, 0.54, 0.78, 9) * calm
			local breath = sin(t * 1.2)
			local jog = w * sin(g * 2)
			p.body = T(0, breath * 0.12 + jog * 0.2, 0) * A(breath * 0.6 + shriek * 6 - w * 4 + jog * 1.6, s * 3, s * -2.5)
			p.neck = A(breath * 1.5 + shriek * 9 - w * 3 - jog * 2.5, sin(t * 0.6) * 9 * calm * (1 - shriek) - s * 4, 0)
			p.head = A(shriek * 5 - breath + w * 5 + jog * 2, sin(t * 0.6 - 0.6) * 14 * calm * (1 - shriek), sin(t * 0.8) * 6 * calm * (1 - shriek) + shriek * sin(t * 2.6) * 3)
			p.jaw = A(11 - shriek * 19 - math.max(0, breath) * 4 - w * 5, 0, 0)
			p.mane = A(sin(t * 3.1) * 4 - w * 9, sin(t * 2.3) * 5, sin(t * 2.7) * 3)
			p.tailA = A(breath * 2 - shriek * 6 - jog * 3, sin(t * 0.7) * 8 * calm - s * 8, 0)
			p.tailB = A(sin(t * 1.2 - 0.8) * 4 - shriek * 7, sin(t * 0.7 - 0.8) * 12 * calm - w * sin(g - 0.8) * 11, 0)
			p.rider = A(-breath * 0.8 - shriek * 5 + w * 4 - jog * 2.4, -s * 3 + oath * 5, s * 2.5)
			p.fire = T(0, sin(t * 6) * 0.15 + oath * 0.4, 0) * A(sin(t * 4.3) * 4 + w * 15, sin(t * 3.1) * 7, sin(t * 3.7) * 4)
			p.cape = A(sin(t * 1.4) * 4 - w * 9 - jog * 3, sin(t * 1.1) * 4 - s * 4, sin(t * 0.9) * 3)
			p.armR = A(breath * 1.5 + shriek * 14 - w * 3 + jog * 2, 0, oath * 4 + shriek * 7)
			p.lance = A(-shriek * 5 + sin(t * 0.9) * 1.5 - w * 9 - jog * 2, 0, sin(t * 0.7) * 1.5)
			p.armL = A(oath * 15 + breath * 1.5 - w * 9 + jog * 2, oath * -9, -w * 4)
			p.helm = T(0, oath * 0.3, 0) * A(oath * -13 + sin(t * 1.2 - 0.7) * 3 + w * 8, sin(t * 0.5) * 13 * calm * (1 - oath), sin(t * 0.8) * 5)
			return bob, 0
		end,
		Vespera = function(t, w, p, g)
			-- dances with somebody nobody else can see. Now and then he turns her once round
			local calm = 1 - w
			local round = t * 0.06 % 1
			local spin = math.clamp((round - 0.62) / 0.26, 0, 1)
			local whirl = wave(round, 0.6, 0.94)
			local bow = hold(round, 0.1, 0.4, 6) * calm
			local function waltz(lag: number): number
				return calm * sin(t * 1.3 - lag) + w * sin(g - lag)
			end
			local later = calm * sin(t * 2.6 - 0.9) + w * sin(g * 2 - 0.9)
			p.body = T(waltz(0) * 0.8 * calm, waltz(0.6) * 0.3, 0) * A(-w * 7 - bow * 3, spin * spin * (3 - 2 * spin) * 360 + sin(t * 0.5) * 9 * calm, waltz(0) * 4)
			p.chest = A(bow * -7 + waltz(0.5) * 1.5 + w * 3, waltz(0.7) * 5, waltz(0.4) * -5)
			p.head = A(bow * -5 + w * 5 + sin(t * 0.8) * 2, sin(t * 0.5 - 0.7) * 10 * calm - waltz(0.9) * 4, waltz(1) * -5 + bow * 6)
			p.earR, p.earL = A(sin(t * 1.9) * 3, 0, sin(t * 1.3) * 3 - w * 5), A(sin(t * 1.9 + 0.8) * 3, 0, -sin(t * 1.3 + 1) * 3 + w * 5)
			local flare = whirl * 13 + math.max(0, waltz(0.3)) * 3
			p.gownFR, p.gownFL = A(flare + later * 2 - w * 6 + bow * 3, 0, flare * 0.8 + waltz(0.8) * 4), A(flare + later * 2 - w * 6 + bow * 3, 0, -flare * 0.8 + waltz(0.8) * 4)
			p.gownBR, p.gownBL = A(-flare - later * 2 - w * 9, 0, flare * 0.8 + waltz(1.1) * 4), A(-flare - later * 2 - w * 9, 0, -flare * 0.8 + waltz(1.1) * 4)
			p.overR, p.overL = A(-w * 5, 0, flare * 0.9 + waltz(1.4) * 5), A(-w * 5, 0, -flare * 0.9 + waltz(1.4) * 5)
			p.armR, p.armL = A(waltz(0.9) * 4 + bow * 7, 0, waltz(1.1) * 5 + whirl * 6 - bow * 9), A(waltz(1.2) * 4 + bow * 12, 0, waltz(1) * 5 - whirl * 8)
			p.foreR, p.foreL = A(waltz(1.6) * 7 - bow * 6, 0, waltz(1.5) * 6 - bow * 13), A(bow * 9 + waltz(1.7) * 5, waltz(1.4) * 6, waltz(1.6) * 6)
			p.bats = T(0, sin(t * 0.9) * 0.9, 0) * A(0, t * 32 % 360, 0)
			return 1.6 + sin(t * 0.9) * 0.6 * calm, 0
		end,
		Evernight = function(t, w, p, g)
			-- he hardly moves: it is the sky inside him that turns. When he closes his hands, it gets dark in the castle
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.042 % 1
			local seize, open = hold(round, 0.54, 0.8, 6) * calm, hold(round, 0.1, 0.46, 5) * calm
			local breath, late, last = sin(t * 0.7), sin(t * 0.7 - 0.8), sin(t * 0.7 - 1.6)
			p.body = T(0, breath * 0.4 + open * 0.6, 0) * A(-w * 3, sin(t * 0.3) * 2 * calm, s * 1.5)
			p.sky = A(0, late * 1.2, 0)
			p.swirl = T(0, late * 0.4, -open * 0.8) * A(sin(t * 0.4) * 5, sin(t * 0.33) * 7, t * 14 % 360)
			p.chest = T(0, late * 0.25, 0) * A(late * 0.8 - seize * 4 + open * 4, s * -3, 0)
			p.head = A(late * 1.2 + seize * -4 + open * 4 - w * 1.5, sin(t * 0.3 - 0.6) * 8 * calm * (1 - seize), open * sin(t * 0.9) * 4 + sin(t * 0.43) * 2 * calm)
			p.crown = T(0, open * 0.35 + math.max(0, last) * 0.15, 0) * A(0, sin(t * 0.3 - 1.2) * 3 * calm, 0)
			p.collar = A(-open * 3 + last, 0, 0)
			p.spiresR, p.spiresL = A(0, 0, -late * 0.9 - open * 3), A(0, 0, late * 0.9 + open * 3)
			local sway, after = calm * late + w * sin(g * 2), calm * last + w * sin(g * 2 - 0.8)
			p.cloakR, p.cloakL = A(sway * 0.9 + open * 2 - w * 3, 0, open * 6 - seize * 4 + after * 1.4), A(sway * 0.9 + open * 2 - w * 3, 0, -open * 6 + seize * 4 - after * 1.4)
			p.cloakB = A(-after * 1.2 - w * 4, s * -2, 0)
			for i, side in { "R", "L" } do
				local q = if i == 1 then 1 else -1
				local own = sin(t * 0.7 - 1.1 - i * 0.7)
				p["arm" .. side] = A(own * 2 + open * 9 + seize * 5 - w * 3, q * (seize * 6 - open * 7), q * (own * 2 + open * 11 + s * q * 3))
				p["fore" .. side] = A(own * 3 + open * 9 + seize * 7, q * (seize * 11 - open * 6), q * open * 5)
				p["hand" .. side] = A(w * sin(g + i * math.pi) * 9 + own * 5 + open * 15 - seize * 12 + sin(t * 0.9 + i) * 3, q * seize * 8, q * sin(t * 0.6 + i) * 6)
				p["claw" .. side] = A(w * sin(g + i * math.pi - 0.8) * 13 + open * 19 - seize * 29 + sin(t * 1.3 + i * 1.7) * 6, 0, q * sin(t * 0.8 + i) * 3)
				p["bats" .. side] = T(q * (1 + sin(t * 0.8 + i) * 1.4), sin(t * 0.6 + i * 2) * 1.8 + seize * 4, 0) * A(sin(t * 0.7 + i) * 5, sin(t * 0.5 + i) * 8, q * sin(t * 0.9 + i) * 5)
			end
			return 0.6 + sin(t * 0.5) * 0.4 * calm, 0
		end,
		Vyrax = function(t, w, p, g)
			-- three legs, one bound: the front one lands, the two behind catch up. When it stands, its jaws open like doors, to smell you
			local calm = 1 - w
			local bob = legs("Vyrax", TRIPOD, w, g, p)
			local round = t * 0.07 % 1
			local gape, listen = hold(round, 0.56, 0.84, 7) * calm, hold(round, 0.1, 0.42, 7) * calm
			local breath, pitch = sin(t * 1.6), w * sin(g)
			p.body = T(0, breath * 0.08 - gape * 0.7, 0) * A(pitch * 4 - gape * 3 + breath * 0.5, 0, sin(t * 0.9) * 1.2 * calm)
			p.rear = A(-pitch * 5 + gape * 4, sin(t * 0.8) * 3 * calm, 0)
			p.neck = A(-pitch * 4 + breath * 1.2 - gape * 5, sin(t * 0.6) * 9 * calm * (1 - gape), 0)
			p.head = A(-pitch * 3 + gape * 7 + sin(t * 1.6 - 0.8) * 1.5, sin(t * 0.6 - 0.5) * 13 * calm * (1 - gape), listen * sin(t * 1.2) * 14)
			local open = gape * 17 - 9 * (1 - gape) + breath * 2 + w * (5 + pitch * 5) + gape * sin(t * 9) * 1.5
			p.jawR, p.jawL = A(0, -open, 0), A(0, open, 0)
			p.tailR = A(sin(t * 1.3) * 6 + pitch * 8 - gape * 8, sin(t * 1.0) * 9, sin(t * 1.1) * 5 + gape * 6)
			p.tailL = A(sin(t * 1.3 + 1.6) * 6 + pitch * 8 - gape * 8, sin(t * 1.0 + 1.1) * 9, -sin(t * 1.1 + 0.8) * 5 - gape * 6)
			return bob, 0
		end,
		Dawnbearer = function(t, w, p, g)
			-- winds itself up, lets go, lands without a sound. The lights swing after it, and it counts them while it stands
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local low = if flying then 0 else sin((step - HOP) / (1 - HOP) * math.pi) * w
			local push = (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local slide = (1 - HOP) / 2 * (gait.Dawnbearer.stride or 0) * push
			local breath, late = sin(t * 1.3), sin(t * 1.3 - 0.8)
			local round = t * 0.065 % 1
			local count, rise = hold(round, 0.1, 0.46, 6) * calm, hold(round, 0.58, 0.86, 7) * calm
			local coil = air * 0.8 - low * 0.75 + calm * breath * 0.12 + rise * 0.7
			p.coilA = T(0, 0, slide) * A(0, sin(t * 0.5) * 6 * calm, 0)
			p.coilB = T(0, coil, slide) * A(push * 2, -coil * 9, 0)
			p.coilC = T(0, coil * 2.1, slide) * A(push * 4, -coil * 18, 0)
			p.body = T(0, coil * 3.2, slide) * A(push * 6 - 2 * w + breath * 0.8, sin(t * 0.55) * 7 * calm, sin(t * 0.8) * 2 * calm)
			p.head = A(-push * 5 + count * 6 - rise * 6 + late * 1.5, count * sin(t * 1.0) * 17, sin(t * 0.7) * 4 * calm)
			p.hornR, p.hornL = A(-push * 4 + late, 0, late * 1.5 + rise * 7 - low * 6 + air * 4), A(-push * 4 + late, 0, -late * 1.5 - rise * 7 + low * 6 - air * 4)
			p.lampAR, p.lampAL = A(push * 12 + sin(t * 1.5) * 6, 0, sin(t * 1.2) * 6), A(push * 12 + sin(t * 1.5 + 1) * 6, 0, sin(t * 1.2 + 1.4) * 6)
			p.lampBR, p.lampBL = A(push * 15 + sin(t * 1.5 - 0.7) * 7, 0, sin(t * 1.2 - 0.6) * 7), A(push * 15 + sin(t * 1.5 + 0.4) * 7, 0, sin(t * 1.2 + 0.8) * 7)
			p.child = T(0, late * 0.25 + rise * 1.1 - air * 0.3, 0) * A(sin(t * 1.1) * 5, sin(t * 0.8) * 14, sin(t * 0.9) * 6)
			p.armR, p.armL = A(rise * 7 + breath * 1.5, 0, late * 1.2), A(rise * 7 + breath * 1.5, 0, -late * 1.2)
			return air * 7.5, 0
		end,
		Gyrath = function(t, w, p, g)
			-- the rings never stop and never touch. The eye stays on you, whatever turns round it; its lids close like a bite
			local calm, s = 1 - w, sin(g)
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.8)
			local round = t * 0.06 % 1
			local stare, turn = hold(round, 0.56, 0.86, 7) * calm, hold(round, 0.1, 0.44, 5) * calm
			local float = T(0, breath * 0.9 + w * sin(g * 2) * 0.8, 0)
			p.body = float * A(-w * 9 + late * 2, sin(t * 0.5) * 12 * calm * (1 - stare), w * s * 9)
			p.eye = A(sin(t * 0.9) * 5 * (1 - stare), (sin(t * 0.7) * 9 + turn * sin(t * 1.7) * 6) * calm, 0)
			local blink = math.max(0, sin(t * 0.8)) ^ 40 * 22 - stare * 11 + sin(t * 1.4) * 2 + w * 5
			p.lidU, p.lidD = A(-blink, 0, 0), A(blink * 0.8, 0, 0)
			local function spin(name: string, tilt: CFrame, angle: number, swayX: number, swayY: number)
				p[name] = float * A(swayX, swayY, 0) * tilt * A(0, angle % 360, 0) * tilt:Inverse()
			end
			spin("ringA", A(-27, 0, 12), t * 46, sin(t * 0.6) * 9 - w * 6 + stare * 7, sin(t * 0.4) * 12)
			spin("ringB", A(70, 0, 0) * A(0, 0, 30), -t * 64, late * 8 + w * s * 8, sin(t * 0.7) * 22 + turn * 14)
			spin("ringC", A(76, 0, 0) * A(0, 0, -38), t * 82, breath * 9, -sin(t * 0.8 + 1) * 26 - turn * 16)
			return 0, 0
		end,
		Mercurial = function(t, w, p, g)
			-- opens and folds like a screen, and for a moment the whole planet is in it, in eight pieces
			local calm = 1 - w
			local beat = calm * sin(t * 1.5) * 0.6 + w * sin(g * 2)
			local lag = calm * sin(t * 1.5 - 0.7) * 0.6 + w * sin(g * 2 - 0.7)
			local tail = calm * sin(t * 1.5 - 1.5) * 0.6 + w * sin(g * 2 - 1.5)
			local round = t * 0.06 % 1
			local shut, show = hold(round, 0.1, 0.42, 6) * calm, hold(round, 0.56, 0.86, 7) * calm
			p.body = T(0, -lag * 1.1, 0) * A(-w * 13 + show * 4 + lag * 2, sin(t * 0.5) * 9 * calm, w * sin(g) * 9 + sin(t * 0.7) * 3 * calm)
			p.head = A(w * 11 - show * 7 - lag * 2 + shut * 6, sin(t * 0.5 - 0.6) * 13 * calm, sin(t * 0.8) * 5 * calm - w * sin(g) * 6)
			local fold, lift = 7 + shut * 27 - show * 8 + beat * 9, -beat * 12 + show * 7 - shut * 5
			p.wingR, p.wingL = A(0, -fold, lift), A(0, fold, -lift)
			local second = 1.7 * (fold - 7) + lag * 5
			p.foldR, p.foldL = A(0, second, -lag * 6), A(0, -second, lag * 6)
			local third = 1.5 * (fold - 7) + tail * 7
			p.tipR, p.tipL = A(0, -third, -tail * 6), A(0, third, tail * 6)
			p.lowR, p.lowL = A(0, -fold * 0.7, -lag * 8 + show * 5), A(0, fold * 0.7, lag * 8 - show * 5)
			p.lowBR, p.lowBL = A(0, second * 0.7, -tail * 6), A(0, -second * 0.7, tail * 6)
			p.armR = A(sin(t * 1.2) * 6 + show * 11 - w * 16, 0, sin(t * 0.9) * 5 + show * 9)
			p.armL = A(sin(t * 1.2 + 1.3) * 6 + show * 11 - w * 16, 0, -sin(t * 0.9 + 1) * 5 - show * 9)
			p.tailA = A(-w * 15 + tail * 6, sin(t * 0.9) * 6, sin(t * 0.8) * 6 + w * sin(g - 0.8) * 7)
			p.tailB = A(-w * 13 + sin(t * 1.5 - 2.2) * 7, sin(t * 0.9 - 0.7) * 8, sin(t * 0.8 - 0.8) * 9 + w * sin(g - 1.6) * 9)
			return 0, 0
		end,
		Paragon = function(t, w, p, g)
			-- before every duel it bows. It has bowed eleven thousand times
			local calm, s = 1 - w, w * sweep(g)
			local bob = legs("Paragon", TWO, w, g, p)
			local round = t * 0.055 % 1
			local bow, guard = hold(round, 0.1, 0.4, 6) * calm, hold(round, 0.54, 0.86, 6) * calm
			local breath, late = sin(t * 1.3), sin(t * 1.3 - 0.8)
			p.body = T(0, breath * 0.08 - bow * 0.3, 0) * A(-w * 4 - bow * 4, s * 5, w * sin(g) * 1.5)
			p.chest = A(breath * 1.3 - bow * 11 + guard * 3 - w * 5, -s * 10 + guard * sin(t * 0.8) * 8, 0)
			p.core = T(0, late * 0.25, 0) * A(0, t * 60 % 360, 0)
			p.head = A(-bow * 8 + w * 7 + late * 1.5, sin(t * 0.5) * 12 * calm * (1 - bow) * (1 - guard) + s * 5, guard * sin(t * 0.8 - 0.4) * 5)
			p.armUR = A(-s * 9 + bow * 9 + breath * 2, guard * 9, breath * 2 + guard * 9 - bow * 13)
			p.armUL = A(s * 9 + bow * 9 + breath * 2, -guard * 9, -breath * 2 - guard * 9 + bow * 13)
			p.armDR = A(s * 13 - late * 2 + guard * 10, -guard * 8 + bow * 9, late * 2 + guard * 6)
			p.armDL = A(-s * 13 - late * 2 + guard * 10, guard * 8 - bow * 9, -late * 2 - guard * 6)
			p.bladeUR, p.bladeUL = A(guard * sin(t * 1.5) * 15 - w * 9 + late * 2, 0, bow * 17 + guard * 7), A(-guard * sin(t * 1.5) * 15 - w * 9 + late * 2, 0, -bow * 17 - guard * 7)
			p.bladeDR, p.bladeDL = A(guard * 13 + sin(t * 0.9) * 4 + w * 9, guard * sin(t * 1.5 + 1) * 14, bow * 11), A(guard * 13 + sin(t * 0.9 + 1) * 4 + w * 9, guard * sin(t * 1.5 + 1) * 14, -bow * 11)
			p.tailA = A(sin(t * 0.9) * 3 + w * 6 - bow * 5, sin(t * 0.8) * 9 - s * 9, 0)
			p.tailB = A(sin(t * 0.9 - 0.8) * 5 + w * 4, sin(t * 0.8 - 0.8) * 13 - w * sin(g - 0.8) * 10, 0)
			return bob, 0
		end,
		Axiom = function(t, w, p, g)
			-- it doesn't come nearer. It thinks that it is nearer, and then it is
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.042 % 1
			local think, lean = hold(round, 0.52, 0.86, 6) * calm, hold(round, 0.08, 0.42, 5) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.9)
			local float = T(0, 1.2 + breath * 1.0 + think * 1.6, 0)
			p.body = float * A(-w * 5 - lean * 4 + late * 0.6, sin(t * 0.33) * 3 * calm + s * 3, s * 3)
			p.head = A(late * 1.4 - lean * 5 + think * 5 + w * 4, sin(t * 0.33 - 0.6) * 9 * calm * (1 - think), sin(t * 0.41) * 3 * calm)
			p.spire = T(0, think * 1.2, 0) * A(late - think * 2, 0, 0)
			local open = 2 + late * 2 + think * 13 + w * 3
			p.cheekR, p.cheekL = T(think * 0.8, 0, 0) * A(0, -open, open * 0.35), T(-think * 0.8, 0, 0) * A(0, open, -open * 0.35)
			p.hornR, p.hornL = A(late * 1.3 - lean * 5, 0, late * 1.6 - think * 5 + lean * 4 - w * 3), A(late * 1.3 - lean * 5, 0, -late * 1.6 + think * 5 - lean * 4 + w * 3)
			p.handR = T(think * 2 + sin(t * 0.7) * 0.8, breath * 1.4 + think * 9 + lean * 2 + s * 2, -lean * 4 - s * 3) * A(lean * 14 - think * 9 + sin(t * 1.0) * 5 - w * 7, sin(t * 0.6) * 7 + think * 11, sin(t * 0.8) * 5 - think * 8)
			p.handL = T(-think * 2 - sin(t * 0.7 + 1) * 0.8, sin(t * 0.8 + 1.2) * 1.4 + think * 9 + lean * 2 - s * 2, -lean * 4 + s * 3) * A(lean * 14 - think * 9 + sin(t * 1.0 + 1.4) * 5 - w * 7, sin(t * 0.6 + 2) * 7 - think * 11, -sin(t * 0.8 + 1) * 5 + think * 8)
			p.root = A(sin(t * 0.7 - 1.2) * 3 + w * 9, sin(t * 0.33 - 1.4) * 5, sin(t * 0.6) * 3 - s * 5)
			p.orbit = T(0, late * 0.7 + think * 1.5, 0) * A(0, t * 7 % 360, 0)
			return 0, 0
		end,
		Smokehowl = function(t, w, p, g)
			-- walks on its axes. The ground is worse for it than the axes are. When it stands it lifts one, lets it fall, and howls
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Smokehowl", TWO, w, g, p)
			local round = t * 0.065 % 1
			local howl, chop = hold(round, 0.55, 0.86, 7) * calm, wave(round, 0.12, 0.36) * calm
			local breath, late = sin(t * 1.3), sin(t * 1.3 - 0.8)
			p.body = T(0, breath * 0.14 - howl * 0.4, 0) * A(w * (sin(g * 2) * 3 - 5) + howl * 6 + breath * 0.8, -s * 9, s * 5 + chop * 4)
			p.head = A(howl * 5 - breath * 1.2 + w * (5 - sin(g * 2) * 3), sin(t * 0.55) * 14 * calm * (1 - howl) + s * 8, howl * sin(t * 9) * 1.6 - s * 4)
			p.jaw = A(3 - howl * 13 + (1 - howl) * (5 + breath * 2) + howl * sin(t * 11) * 1.6 - w * sin(g * 2) * 3, 0, 0)
			p.mane = A(late * 2 - howl * 9 + w * 7, 0, sin(t * 0.8) * 2)
			p.legR *= A(chop * 26, 0, chop * 7)
			p.shinR = (p.shinR or CFrame.identity) * A(chop * 17, 0, 0)
			p.smokeA = A(sin(t * 1.0) * 4 - w * 5, sin(t * 0.8) * 8 * calm + s * 9, 0)
			p.smokeB = A(sin(t * 1.0 - 0.8) * 6, sin(t * 0.8 - 0.8) * 11 * calm + w * sin(g - 0.8) * 11, 0)
			p.smokeC = A(sin(t * 1.0 - 1.6) * 8, sin(t * 0.8 - 1.6) * 14, sin(t * 1.0 - 1.4) * 7 + w * sin(g - 1.6) * 9)
			return bob, 0
		end,
		HollowKing = function(t, w, p, g)
			-- six roots that have learned from spiders. The face looks past you: it is waiting for somebody of higher rank
			crawl("HollowKing", SIX, w, g, p)
			local calm = 1 - w
			for i, item in SIX do
				local side = if item[1]:sub(-1) == "R" then 1 else -1
				p[item[1]] = (p[item[1]] or CFrame.identity) * A(0, 0, side * math.max(0, sin(t * 0.8 + i * 2.1)) ^ 7 * 7 * calm)
			end
			local round = t * 0.055 % 1
			local judge, speak = hold(round, 0.1, 0.44, 6) * calm, hold(round, 0.56, 0.86, 7) * calm
			local breath, late = sin(t * 1.0), sin(t * 1.0 - 0.8)
			p.body = T(0, breath * 0.35 - judge * 1.6 + w * math.abs(cos(g)) * 0.4, 0) * A(breath * 0.8, w * sin(g) * 2, w * sin(g) * 1.6)
			p.head = T(0, late * 0.15, -speak * 0.8) * A(late * 1.4 - judge * 6 + speak * 3 - w * 2, sin(t * 0.45) * 13 * calm * (1 - speak), judge * 11 + w * sin(g - 0.5) * 3)
			p.jaw = T(0, speak * (-0.6 - math.abs(sin(t * 5)) * 0.9), 0) * A(-1.5 - late - speak * math.abs(sin(t * 5)) * 7 - w * math.abs(sin(g)) * 4, 0, 0)
			p.crown = A(late * 0.6, 0, -judge * 2)
			p.earR, p.earL = A(sin(t * 1.7) * 4 + w * sin(g * 2) * 6, 0, -judge * 7), A(sin(t * 1.7 + 0.7) * 4 + w * sin(g * 2) * 6, 0, -judge * 7)
			return 0.2, 0
		end,
		Razorveil = function(t, w, p, g)
			-- it beats its wings slowly, one can hear every single blade. Closed they are a door, open they are the last thing one sees
			local calm = 1 - w
			local beat, lag = calm * sin(t * 1.9) * 0.7 + w * sin(g * 2), calm * sin(t * 1.9 - 0.6) * 0.7 + w * sin(g * 2 - 0.6)
			local round = t * 0.06 % 1
			local shut, show = hold(round, 0.1, 0.4, 5) * calm, hold(round, 0.54, 0.86, 6) * calm
			local breath = sin(t * 1.3)
			p.body = T(0, 1.6 - lag * 1.2, 0) * A(-w * 15 + show * 5 + lag * 2, sin(t * 0.5) * 11 * calm * (1 - show), w * sin(g) * 9 + sin(t * 0.7) * 3 * calm)
			local fold = 13 + beat * 16 * (1 - shut) + shut * 38 - show * 13
			p.wingUR, p.wingUL = A(0, fold, show * 5 - lag * 4), A(0, -fold, -show * 5 + lag * 4)
			p.wingDR, p.wingDL = A(0, fold * 0.8 + lag * 5, -show * 4 + lag * 5), A(0, -fold * 0.8 - lag * 5, show * 4 - lag * 5)
			p.head = A(w * 12 - show * 4 + breath * 1.5, sin(t * 0.5 - 0.6) * 15 * calm, sin(t * 0.8) * 6 * calm)
			p.antR, p.antL = A(sin(t * 1.4) * 5 - w * 9, 0, sin(t * 1.1) * 4 - show * 7), A(sin(t * 1.4 + 0.8) * 5 - w * 9, 0, -sin(t * 1.1 + 0.6) * 4 + show * 7)
			p.abA = A(-w * 13 + lag * 4 + shut * 7, sin(t * 0.8) * 3, 0)
			p.abB = A(-w * 14 + sin(t * 1.9 - 1.4) * 5 + shut * 13, sin(t * 0.8 - 0.8) * 5, 0)
			p.armR, p.armL = A(shut * 13 + breath * 4 - w * 12, 0, -shut * 6 + show * 9), A(shut * 13 + sin(t * 1.3 + 1) * 4 - w * 12, 0, shut * 6 - show * 9)
			return 0, 0
		end,
		Drowngrasp = function(t, w, p, g)
			-- runs like a wave. The hand stays where it is, calm and friendly. While it stands it waves to you: come closer
			local calm = 1 - w
			local bob = legs("Drowngrasp", BOUND, w, g, p)
			local round = t * 0.07 % 1
			local lure, snap = hold(round, 0.08, 0.56, 6) * calm, hold(round, 0.68, 0.88, 9) * calm
			local breath, pitch = sin(t * 1.5), w * sin(g - 0.3)
			p.body = T(0, breath * 0.1 - lure * 0.9, 0) * A(pitch * 7 + breath * 0.5 - snap * 2, sin(t * 0.6) * 2 * calm, 0)
			p.neck = A(-pitch * 5 - lure * 5 + snap * 6, sin(t * 0.6) * 8 * calm, 0)
			p.head = A(-pitch * 4 + breath * 1.2 + lure * 3, sin(t * 0.6 - 0.5) * 12 * calm * (1 - snap), sin(t * 0.9) * 4 * calm)
			p.jaw = A(9 - snap * 19 - lure * math.max(0, breath) * 5 - w * 5 - pitch * 3, 0, 0)
			local swing = sin(t * 0.9)
			p.tailA = A(-pitch * 6 + breath * 2 - w * 7, swing * 7 * calm + w * sin(g * 0.5) * 6, swing * 5)
			p.tailB = A(-pitch * 5 + sin(t * 1.5 - 0.7) * 3 + snap * 9, 0, sin(t * 0.9 - 0.7) * 8)
			p.tailC = A(pitch * 5 + sin(t * 1.5 - 1.3) * 4 + snap * 9, 0, sin(t * 0.9 - 1.3) * 9)
			p.hand = A(pitch * 5 + lure * sin(t * 2.6) * 13 + snap * 12 - w * 4, sin(t * 0.9 - 1.6) * 9, -sin(t * 0.9 - 1) * 13)
			p.lure = T(sin(t * 1.3) * 0.5, sin(t * 1.7) * 0.7 + lure * 0.8, cos(t * 1.3) * 0.5) * A(0, t * 40 % 360, 0)
			return bob, 0
		end,
		Emberglass = function(t, w, p, g)
			-- it could run. It has never had to
			local calm, s = 1 - w, w * sweep(g)
			local bob = legs("Emberglass", TWO, w, g, p)
			local round = t * 0.05 % 1
			local salute, roar = hold(round, 0.08, 0.42, 6) * calm, hold(round, 0.54, 0.84, 7) * calm
			local breath, late = sin(t * 1.2), sin(t * 1.2 - 0.8)
			p.body = T(0, breath * 0.08 - roar * 0.3, 0) * A(-w * 5, s * 6, w * sin(g) * 2.5)
			p.chest = A(breath * 1.4 + roar * 7 - salute * 3 - w * 3, -s * 13 + salute * 9, sin(t * 0.6) * 1.5 * calm)
			p.head = A(w * 6 - roar * 4 + late * 1.4, sin(t * 0.5) * 13 * calm * (1 - roar) * (1 - salute) + s * 8 - salute * 8, roar * sin(t * 8) * 1.3)
			p.jaw = A(7 - roar * 17 - breath * 1.6 + roar * sin(t * 10) * 1.4 - w * (2 + sin(g * 2) * 2), 0, 0)
			p.crest = A(late * 1.3 + w * (5 + sin(g * 2) * 2) - roar * 8, 0, 0)
			p.armR = A(-s * 15 + salute * 21 + breath * 1.5, salute * 6, breath * 1.6 + roar * 7)
			p.foreR = A(math.max(0, -s) * 9 + salute * 14 + late * 1.5, 0, 0)
			p.club = A(sin(t * 1.0) * 4 * calm - salute * 15 + s * 7, 0, -roar * 9 + salute * sin(t * 1.6) * 5)
			p.armL = A(s * 15 + roar * 13 + breath * 1.5, -roar * 7, -breath * 1.6 - roar * 9)
			p.foreL = A(math.max(0, s) * 9 + roar * 12 + sin(t * 0.9) * 4 * calm, sin(t * 0.7) * 6 * calm, 0)
			p.kilt = A(sin(t * 1.3) * 2 + w * (6 + sin(g * 2) * 7), 0, -s * 3)
			p.tailA = A(sin(t * 0.9) * 4 + w * 6, sin(t * 0.8) * 12 * calm - s * 10, 0)
			p.tailB = A(sin(t * 0.9 - 0.8) * 7, sin(t * 0.8 - 0.8) * 17 * calm - w * sin(g - 0.9) * 13, sin(t * 1.1) * 6)
			return bob, 0
		end,
		Worldbearer = function(t, w, p, g)
			-- a city has slept on him for a thousand years. He still walks carefully; the fires in the bowls do not even flicker
			crawl("Worldbearer", SPRAWL, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.042 % 1
			local roar, look = hold(round, 0.54, 0.84, 6) * calm, hold(round, 0.08, 0.44, 5) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.8)
			p.body = T(0, breath * 0.35 + roar * 0.5, 0) * A(roar * 1.6 + breath * 0.4, s * 2, s * 1.2)
			p.head = T(0, roar * 1.2, 0) * A(roar * 6 + late * 0.8 + w * 1.5, sin(t * 0.36) * 9 * calm * (1 - roar) - s * 4, look * 5 + sin(t * 0.5) * 1.5 * calm)
			p.jaw = A(5 - roar * 11 - late * 2 + roar * sin(t * 7) * 1.1 - w * (1 + sin(g * 2) * 2), 0, 0)
			local squint = look * 9 + math.max(0, sin(t * 0.9)) ^ 40 * 16 - roar * 5
			p.lidR, p.lidL = A(-squint, 0, 0), A(-squint, 0, 0)
			p.temple = T(0, late * 0.12, 0)
			p.treeR = A(sin(t * 0.9) * 2 + roar * sin(t * 6) * 1.5, 0, sin(t * 0.7) * 2.5 + s * 2)
			p.treeL = A(sin(t * 0.9 + 1) * 2 + roar * sin(t * 6 + 1) * 1.5, 0, sin(t * 0.7 + 1.3) * 2.5 + s * 2)
			p.tailA = A(0, sin(t * 0.55) * 4 * calm - s * 5, sin(t * 0.5) * 1.5)
			p.tailB = A(sin(t * 0.55 - 0.8) * 5 - roar * 7, 0, sin(t * 0.62 - 0.8) * 6 + w * sin(g - 1) * 7 + roar * 6)
			return 0, 0
		end,
		Vitriol = function(t, w, p, g)
			-- lies flat and looks bored. Then the fan flies open, and everything behind it is green light
			local calm, s = 1 - w, w * sin(g)
			crawl("Vitriol", SPRAWL, w, g, p)
			local round = t * 0.075 % 1
			local show, creep = hold(round, 0.54, 0.84, 12) * calm, hold(round, 0.08, 0.42, 6) * calm
			local breath, late = sin(t * 1.4), sin(t * 1.4 - 0.8)
			p.body = T(0, breath * 0.07 - creep * 0.9 + show * 0.5, 0) * A(show * 3 - creep * 1.5, s * 7, -s * 2)
			p.hips = A(-show * 2, -s * 12 + sin(t * 0.7) * 3 * calm, 0)
			p.neck = A(show * 4 - creep * 4 + breath, sin(t * 0.6) * 10 * calm * (1 - show) - s * 6, 0)
			p.head = A(-show * 3 + creep * 5 + late * 1.2, sin(t * 0.6 - 0.6) * 14 * calm * (1 - show) - s * 6, creep * sin(t * 1.1) * 9)
			p.jaw = A(3 - math.max(0, breath) * 2 - show * 13 - show * sin(t * 11) * 1.4 - w * 4, 0, 0)
			local fold = w * 0.55 + calm * (0.92 + 0.05 * late) * (1 - hold(round, 0.54, 0.84, 12))
			p.tailA = A(-show * 5 + late * 1.6 + w * 3, sin(t * 0.8) * 7 * calm + s * 9, 0)
			p.tailB = A(-show * 6 + sin(t * 1.4 - 1.4) * 2.2 + w * 4, sin(t * 0.8 - 0.8) * 9 * calm + w * sin(g - 0.8) * 11, show * sin(t * 2.2) * 5)
			p.fan = A(0, 0, sin(t * 1.7) * 1.5)
			local shake = show * sin(t * 9) * 1.2
			p.fanAR, p.fanAL = A(0, 0, fold * 17 + shake), A(0, 0, -fold * 17 - shake)
			p.fanBR, p.fanBL = A(0, 0, fold * 36 - shake), A(0, 0, -fold * 36 + shake)
			p.fanCR, p.fanCL = A(0, 0, fold * 54 + shake), A(0, 0, -fold * 54 - shake)
			return 0, 0
		end,
		Deepthorn = function(t, w, p, g)
			-- swims through the ground with both arms. When it rests, the rose round its neck opens as wide as it can
			local calm, s, c = 1 - w, w * sin(g), w * cos(g)
			local round = t * 0.055 % 1
			local bloom, doze = hold(round, 0.52, 0.86, 5) * calm, hold(round, 0.06, 0.42, 4) * calm
			local breath, late = sin(t * 1.0), sin(t * 1.0 - 0.8)
			p.body = T(0, breath * 0.2 - doze * 0.8 + bloom * 0.7 + w * sin(g * 2) * 0.5, 0) * A(breath * 0.7 - w * 4 + bloom * 2, s * 5, s * 3)
			p.neck = A(late * 1.3 + bloom * 5 - doze * 5 + w * (3 + sin(g * 2 - 0.6) * 2), sin(t * 0.45) * 8 * calm * (1 - bloom) - s * 6, 0)
			p.neckB = A(late * 1.4 + bloom * 3 - doze * 4, sin(t * 0.45 - 0.4) * 7 * calm * (1 - bloom) - s * 4, 0)
			p.head = A(late * 1.2 + bloom * 3 - doze * 3, sin(t * 0.45 - 0.8) * 9 * calm * (1 - bloom) - s * 4, sin(t * 0.6) * 4 * calm * (1 - doze))
			p.jaw = A(6 - math.max(0, late) * 4 - bloom * 11 + doze * 5, 0, 0)
			local shut = 9 + late * 3 + doze * 17 + w * 9 - bloom * 14
			p.petT = A(-shut, 0, 0)
			p.petAR, p.petAL = A(-shut * 0.7, shut * 0.7, 0), A(-shut * 0.7, -shut * 0.7, 0)
			p.petBR, p.petBL = A(0, shut, 0), A(0, -shut, 0)
			p.petCR, p.petCL = A(shut * 0.5, shut * 0.6, 0), A(shut * 0.5, -shut * 0.6, 0)
			p.armR = A(s * 9 - doze * 3 + breath, s * 17, math.max(0, c) * 15 + bloom * 3)
			p.armL = A(-s * 9 - doze * 3 + breath, s * 17, -math.max(0, -c) * 15 - bloom * 3)
			p.foreR, p.foreL = A(math.max(0, c) * 16 + bloom * 4, s * 8, 0), A(math.max(0, -c) * 16 + bloom * 4, s * 8, 0)
			p.arch = T(0, sin(t * 0.9) * 0.6 * calm + w * sin(g * 2 - 1.4) * 2.2, 0) * A(0, sin(t * 0.5) * 3 * calm, w * sin(g - 1) * 5)
			p.tail = T(0, sin(t * 0.9 - 1.2) * 0.5 * calm + w * sin(g * 2 - 2.6) * 1.8, 0) * A(late * 3, sin(t * 0.7) * 12 * calm + w * sin(g - 1.6) * 14, sin(t * 0.8) * 6)
			return 0, 0
		end,
		Moonveil = function(t, w, p, g)
			-- rocks like a cradle and makes no sound. Now and then it bites its own tail, and for a moment the moon is full
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.05 % 1
			local full = hold(round, 0.5, 0.86, 4) * calm
			local function drift(late: number): number
				return calm * sin(t * 0.9 - late) + w * sin(g - late)
			end
			p.body = T(0, drift(0) * 1.3 + 0.6, 0) * A(-w * 7 + drift(0.6) * 2, sin(t * 0.4) * 10 * calm * (1 - full) + w * 13 + s * 5, drift(0.4) * 6 - w * 5)
			p.neckA = A(drift(0.8) * 3, drift(1.0) * 5, drift(0.9) * 4 - full * 9)
			p.neckB = A(drift(1.4) * 3 - full * 3, drift(1.6) * 6, drift(1.5) * 4 - full * 11)
			p.head = A(drift(2.0) * 4 - full * 2, sin(t * 0.4 - 0.8) * 13 * calm * (1 - full) - w * 9, sin(t * 0.55) * 11 * calm * (1 - full) + full * 15 + s * 5)
			p.tailA = A(-drift(0.8) * 3, -drift(1.0) * 6, -drift(0.9) * 5 + full * 8)
			p.tailB = A(-drift(1.5) * 4, -drift(1.7) * 9, -drift(1.6) * 7 + full * 10)
			p.tailC = A(-drift(2.2) * 6, -drift(2.4) * 13, -drift(2.3) * 10 + full * 12)
			return 0, 0
		end,
		Fourwind = function(t, w, p, g)
			-- two pairs of wings, one up while the other is down. It hangs in the wind like a kite, folds up, falls, and catches itself
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 2.6 - late) + w * sin(g * 2 - late)
			end
			local round = t * 0.07 % 1
			local fall, catch = hold(round, 0.5, 0.64, 10) * calm, hold(round, 0.66, 0.82, 9) * calm
			local look = sin(t * 0.7)
			p.body = T(0, 4 - beat(0.9) * 1.2 - fall * 3.4 + catch * 1.6, -fall * 1.5) * A(-w * 15 - fall * 13 + catch * 9 + beat(1.2) * 1.5, look * 5 * calm, w * sin(g) * 9 + sin(t * 0.9) * 3 * calm)
			p.neck = A(-w * 7 - fall * 9 + catch * 5 - beat(1.4) * 1.6, look * 8 * calm * (1 - fall), 0)
			p.neckB = A(-w * 5 - fall * 4 + catch * 6 - beat(2.0) * 1.8, sin(t * 0.7 - 0.4) * 9 * calm * (1 - fall) - w * sin(g) * 4, 0)
			p.head = A(w * 20 + fall * 19 - catch * 12 + sin(t * 1.1) * 2, sin(t * 0.7 - 0.8) * 12 * calm * (1 - fall), sin(t * 0.8) * 7 * calm - w * sin(g) * 6)
			p.jaw = A(9 - catch * 13 - math.max(0, sin(t * 0.9)) * 5, 0, 0)
			local up, lag = beat(0) * 13 - 3, beat(0.9) * 12
			local tuck = fall * 13
			p.upR, p.upL = A(0, beat(1.5) * 7 - tuck, up + tuck * 0.6 + catch * 6), A(0, -beat(1.5) * 7 + tuck, -up - tuck * 0.6 - catch * 6)
			p.upBR, p.upBL = A(0, lag * 0.6 - tuck, lag + tuck), A(0, -lag * 0.6 + tuck, -lag - tuck)
			local low, slow = beat(math.pi) * 11 + 2, beat(math.pi + 0.9) * 11
			p.lowR, p.lowL = A(0, beat(math.pi + 1.5) * 6 - tuck * 0.8, low - tuck * 0.6 - catch * 5), A(0, -beat(math.pi + 1.5) * 6 + tuck * 0.8, -low + tuck * 0.6 + catch * 5)
			p.lowBR, p.lowBL = A(0, slow * 0.5, slow - tuck), A(0, -slow * 0.5, -slow + tuck)
			local grab = catch * 17 - fall * 9 - w * 13
			p.clawR, p.clawL = A(grab + sin(t * 1.3) * 4, 0, 3 + catch * 6), A(grab + sin(t * 1.3 + 1.2) * 4, 0, -3 - catch * 6)
			p.tailA = A(beat(1.8) * 5 + w * 8 + fall * 9, sin(t * 0.9) * 7 * calm + w * sin(g - 0.6) * 9, 0)
			p.tailB = A(beat(2.6) * 7 + catch * 10, sin(t * 0.9 - 0.9) * 10 * calm + w * sin(g - 1.4) * 12, w * sin(g) * 8)
			return 0, 0
		end,
		Anvilhorn = function(t, w, p, g)
			-- lowers its head, lifts the hammer, and strikes itself on the brow. It isn't finished yet, and it never will be
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Anvilhorn", PAIRS, w, g, p)
			local round = t * 0.07 % 1
			local ready = hold(round, 0.44, 0.66, 9)
			local blow = hold(round, 0.622, 0.70, 38)
			local spray = hold(round, 0.636, 0.668, 70) * calm
			local ring = math.clamp((round - 0.64) * 12, 0, 1) * math.clamp((0.8 - round) * 7, 0, 1) * calm
			local cock = (ready * (1 - blow)) * calm
			local hit = blow * calm
			local breath, late = sin(t * 1.2), sin(t * 1.2 - 0.8)
			p.body = T(0, breath * 0.08 - hit * 0.5, 0) * A(breath * 0.4 - cock * 1.5 - hit * 1.2 + w * sin(g * 2) * 1.6, s * 2, s * 2.4)
			p.neck = A(cock * 3 - hit * 1 - w * 5 + late, sin(t * 0.5) * 7 * calm * (1 - ready), 0)
			p.neckB = A(cock * 1 - hit * 1 - w * 3 + late * 1.2, sin(t * 0.5 - 0.4) * 8 * calm * (1 - ready) - s * 3, 0)
			p.head = A(cock * 1 - hit * 2 + late * 1.4 + w * (4 + sin(g * 2 - 0.6) * 3), sin(t * 0.5 - 0.8) * 8 * calm * (1 - ready) - s * 3, ring * sin(t * 23) * 1.2 + sin(t * 0.7) * 3 * calm * (1 - ready))
			p.jaw = A(5 - math.max(0, breath) * 5 - w * 5 + cock * 6 - ring * 11, 0, 0)
			p.spark = T(0, spray * 2.6, -spray * 1.1)
			local rattle = ring * sin(t * 27) * 1.8
			p.wingR = A(breath * 1.5, -cock * 6 + s * 3, late * 2 - cock * 5 + ring * 5 - w * 5)
			p.wingL = A(breath * 1.5, cock * 6 + s * 3, -late * 2 + cock * 5 - ring * 5 + w * 5)
			p.bladesR = A(0, late * 3 - cock * 9 + ring * 6, late * 3 - cock * 12 + ring * 8 + rattle + s * 4)
			p.bladesL = A(0, -late * 3 + cock * 9 - ring * 6, -late * 3 + cock * 12 - ring * 8 - rattle + s * 4)
			p.tailA = A(cock * 4 - hit * 2 + sin(t * 0.9) * 1.5 + w * sin(g * 2 - 0.8) * 2, sin(t * 0.6) * 5 * calm * (1 - ready) - s * 5, 0)
			p.tailB = A(cock * 12 - hit * 3 + sin(t * 0.9 - 0.7) * 2 + w * (5 + sin(g * 2 - 1.4) * 3), sin(t * 0.6 - 0.7) * 7 * calm * (1 - ready) - w * sin(g - 0.7) * 7, 0)
			p.hammer = A(-cock * 7 + hit * 2, 0, w * sin(g - 1.2) * 6 + sin(t * 0.8) * 3 * calm * (1 - ready))
			return bob, 0
		end,
		Aurumbra = function(t, w, p, g)
			-- counts her eggs. Then she remembers that you are there, draws herself up, and looks down at you along her nose
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Aurumbra", PAIRS, w, g, p)
			local round = t * 0.042 % 1
			local count, rear = hold(round, 0.06, 0.4, 5) * calm, hold(round, 0.52, 0.84, 6) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.8)
			p.body = T(0, breath * 0.2 + rear * 0.6, 0) * A(rear * 1.5 + breath * 0.4 + w * sin(g * 2) * 0.9, s * 1.5, s * 1.4)
			p.chest = A(breath * 0.9 + rear * 2.5 - count * 1.5, -s * 1.5, 0)
			p.neckA = A(late * 1.2 + rear * 4 - count * 4 - w * 2, sin(t * 0.32) * 4 * calm * (1 - rear) + count * sin(t * 0.9) * 3 - s * 2, 0)
			p.neckB = A(late * 1.4 + rear * 2 - count * 3 + w * sin(g * 2 - 0.6) * 1.5, sin(t * 0.32 - 0.4) * 5 * calm * (1 - rear) + count * sin(t * 0.9 - 0.4) * 5 - s * 2, 0)
			p.head = A(late * 1.2 - rear * 11 - count * 5 + w * 2, sin(t * 0.32 - 0.8) * 6 * calm * (1 - rear) + count * sin(t * 0.9 - 0.8) * 7 - s * 2, count * sin(t * 0.9 - 1.2) * 4 + sin(t * 0.45) * 2 * calm)
			p.jaw = A(6 - math.max(0, late) * 4 - rear * 9 - rear * sin(t * 8) * 0.8 + count * 4 - w * 3, 0, 0)
			local spread, air = rear * 8 + late * 1.8 - count * 3, sin(t * 0.8 - 1.5) * 2 + w * sin(g * 2 - 0.9) * 2.5
			p.wingR, p.wingL = A(late * 1.2, rear * 7 - 2 + air, spread * 0.6 + w * 2), A(late * 1.2, -rear * 7 + 2 - air, -spread * 0.6 - w * 2)
			p.fanR, p.fanL = A(0, air * 1.4 + rear * 4, spread * 0.7 + air), A(0, -air * 1.4 - rear * 4, -spread * 0.7 - air)
			p.tailA = A(0, sin(t * 0.5) * 3 * calm - s * 3, 0)
			p.tailB = A(0, sin(t * 0.5 - 0.8) * 5 * calm - w * sin(g - 0.8) * 5, 0)
			p.tailC = A(sin(t * 0.7) * 2 + rear * 6, sin(t * 0.5 - 1.6) * 7 * calm - w * sin(g - 1.6) * 7, sin(t * 0.6) * 3)
			-- the eggs stay where they are; they sink into the ground when she leaves
			p.nest = T(0, -w * 11, 0)
			return bob, 0
		end,
		Bifang = function(t, w, p, g)
			-- one leg is enough if you only ever land once in the same place. It hops, with its wings held up like a fire somebody carries
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local low = if flying then 0 else sin((step - HOP) / (1 - HOP) * math.pi) * w
			local push = (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			-- in the air the knee folds up, on the ground it gives way and the body sinks by just as much
			local slide, fold, sink = (1 - HOP) / 2 * (gait.Bifang.stride or 0) * push, air * 1.1 + low, low * 1.88
			p.leg, p.shin = T(0, -sink, slide) * A(-12 * fold, 0, 0), A(19.4 * fold, 0, 0)
			local round = t * 0.06 % 1
			local flare, peck = hold(round, 0.1, 0.42, 6) * calm, hold(round, 0.58, 0.82, 6) * calm
			local breath, late = sin(t * 1.4), sin(t * 1.4 - 0.8)
			local beat, lag = calm * breath * 0.5 + push, calm * late * 0.5 + push * 0.8
			p.body = T(0, breath * 0.2 - sink, slide) * A(-w * 9 + flare * 5 - peck * 6 + push * 5, sin(t * 0.6) * 5 * calm, sin(t * 0.7) * 1.6 * calm)
			p.neckA = A(-peck * 13 + flare * 6 - w * 5 - push * 6, sin(t * 0.6 - 0.4) * 6 * calm, 0)
			p.neckB = A(-peck * 10 + flare * 4 + late * 1.5 + w * 4, sin(t * 0.6 - 0.8) * 7 * calm, 0)
			p.head = A(peck * 9 - flare * 9 + w * 6 + push * 5, sin(t * 0.6 - 1.2) * 11 * calm, sin(t * 0.9) * 5 * calm * (1 - peck))
			p.jaw = A(-3 - flare * 13 - peck * math.abs(sin(t * 4)) * 8 - air * 5, 0, 0)
			p.crest = A(late * 3 + flare * 12 - w * 9, 0, sin(t * 1.1) * 3)
			local open = 8 - beat * 13 - flare * 9
			p.wingR, p.wingL = A(0, open, beat * 9 + flare * 7), A(0, -open, -beat * 9 - flare * 7)
			p.handR, p.handL = A(0, open * 0.7, lag * 11 + flare * 5), A(0, -open * 0.7, -lag * 11 - flare * 5)
			p.tail = A(late * 4 + w * 8 + push * 7 + flare * 7, sin(t * 0.9) * 7 * calm, 0)
			return air * 5.4, 0
		end,
		Bashe = function(t, w, p, g)
			-- it does not hurry. What it has swallowed is still travelling, and it always carries the crown level
			local calm = 1 - w
			local round = t * 0.05 % 1
			local rise, strike = hold(round, 0.08, 0.4, 5) * calm, hold(round, 0.6, 0.82, 7) * calm
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.8)
			local s1, s2 = calm * sin(t * 0.7) * 0.35 + w * sin(g), calm * sin(t * 0.7 - 0.9) * 0.35 + w * sin(g - 0.9)
			local s3, s4 = calm * sin(t * 0.7 - 1.8) * 0.4 + w * sin(g - 1.8), calm * sin(t * 0.7 - 2.7) * 0.6 + w * sin(g - 2.7)
			p.base = A(0, -s1 * 7, 0)
			p.neckA = A(breath * 1.2 + rise * 7 - strike * 13 + w * 4, s1 * 9, -s1 * 5)
			p.neckB = A(late * 1.5 - rise * 4 - strike * 9 + w * 4, s1 * 6 + sin(t * 0.5) * 6 * calm, s1 * 4)
			p.head = A(-rise * 5 + strike * 20 - late * 1.6 - w * 7, -s1 * 8 + sin(t * 0.5 - 0.5) * 9 * calm, s1 * 3 + sin(t * 0.8) * 3 * calm)
			p.jaw = A(5 - strike * 12 - rise * 6 + breath * 2 + w * sin(g * 2) * 2, 0, 0)
			local flick = math.max(0, sin(t * 0.9)) ^ 6
			p.tongue = T(0, 0, 2.6 - flick * 4.4) * A(sin(t * 7) * 8 * flick, 0, 0)
			p.sA, p.sB = A(0, s2 * 9, 0), A(0, s3 * 10, 0)
			p.sC, p.sD = A(0, s4 * 11, 0), A(0, calm * sin(t * 1.3) * 7 + w * sin(g - 3.6) * 14, 0)
			return 0, 0
		end,
		Taowu = function(t, w, p, g)
			-- a stroll with a pillar over one shoulder. It could put it down. Nobody has ever been able to talk it into that
			local calm, s = 1 - w, w * sweep(g)
			local bob = legs("Taowu", TWO, w, g, p)
			local round = t * 0.05 % 1
			local shake, roar = hold(round, 0.1, 0.4, 5) * calm, hold(round, 0.56, 0.86, 6) * calm
			local breath, late = sin(t * 1.2), sin(t * 1.2 - 0.8)
			p.body = T(0, breath * 0.12 - roar * 0.3, 0) * A(-w * 4, s * 6, w * sin(g) * 3)
			p.chest = A(breath * 1.3 + roar * 7 - w * 4, -s * 12 + sin(t * 0.5) * 3 * calm, -w * sin(g) * 2)
			p.head = A(-roar * 3 + late * 1.6 + w * 5, sin(t * 0.55) * 9 * calm * (1 - roar) + s * 7, shake * sin(t * 1.4) * 8 + roar * sin(t * 8) * 1.4)
			p.jaw = A(2 - roar * 15 + breath * 1.6 + roar * sin(t * 10) * 1.3 - w * sin(g * 2) * 2, 0, 0)
			p.armR = A(-s * 7 + breath * 1.6 + shake * 5, 0, late * 1.5 + roar * 6)
			p.foreR = A(late * 1.4 + shake * math.abs(sin(t * 1.4)) * 6, 0, 0)
			p.club = A(sin(t * 0.9) * 2 * calm + s * 4, 0, -roar * 5 - w * sin(g * 2) * 2)
			p.armL = A(s * 19 + breath * 1.6 + roar * 13, 0, -breath * 1.4 - roar * 12)
			p.foreL = A(math.max(0, s) * 11 + roar * 14 + sin(t * 0.9) * 4 * calm, 0, 0)
			local sway = sin(t * 0.8)
			p.tailA = A(0, sway * 6 * calm - s * 7, sin(t * 1.1) * 1.5)
			p.tailB = A(sin(t * 0.8 - 0.7) * 5, 0, sin(t * 0.8 - 0.7) * 7 + w * sin(g - 0.8) * 7)
			p.tailC = A(sin(t * 0.8 - 1.4) * 7, 0, sin(t * 0.8 - 1.4) * 12 + w * sin(g - 1.6) * 11 + roar * 8)
			return bob, 0
		end,
		Hundun = function(t, w, p, g)
			-- a storm on six legs. It turns towards you, and you would swear it looked at you; there is nothing there it could do that with
			local calm = 1 - w
			local bob = legs("Hundun", SIX, w, g, p)
			local round = t * 0.055 % 1
			local gaze, burst = hold(round, 0.08, 0.44, 5) * calm, hold(round, 0.58, 0.84, 6) * calm
			local breath, late = sin(t * 1.1), sin(t * 1.1 - 0.8)
			p.body = T(0, breath * 0.3 + burst * 0.6, 0) * A(burst * 6 - w * 3 + sin(g * 2) * w * 1.6, sin(t * 0.5) * 6 * calm * (1 - gaze), w * sin(g) * 2.4 + sin(t * 0.7) * 2 * calm)
			p.whirl = T(0, 0, -burst * 0.7) * A(0, 0, sin(t * 0.8) * 13 + burst * 14 + w * sin(g) * 7)
			p.face = T(0, 0, -gaze * 0.8 - burst * 0.5) * A(late * 2 + gaze * 5, sin(t * 0.5 - 0.6) * 9 * calm * (1 - gaze), -gaze * 13 - sin(t * 0.8) * 3)
			p.tail = A(late * 5 + w * 6, sin(t * 0.8) * 9 * calm + w * sin(g - 1) * 9, sin(t * 0.8 - 0.7) * 6)
			local beat, lag = calm * breath * 0.6 + w * sin(g * 2), calm * late * 0.6 + w * sin(g * 2 - 0.7)
			local open = 10 - beat * 9 - burst * 11
			p.wingUR, p.wingUL = A(0, open, beat * 8 + burst * 9), A(0, -open, -beat * 8 - burst * 9)
			p.tipUR, p.tipUL = A(0, open * 0.6, lag * 10 + burst * 4), A(0, -open * 0.6, -lag * 10 - burst * 4)
			p.wingDR, p.wingDL = A(0, open * 0.8, -lag * 9 - burst * 5), A(0, -open * 0.8, lag * 9 + burst * 5)
			return bob, 0
		end,
		Qiongqi = function(t, w, p, g)
			-- a cat going for a walk, and everybody is in its way. It lowers its horns before it opens its wings, that is all the warning there is
			local calm = 1 - w
			local bob = legs("Qiongqi", PAIRS, w, g, p)
			local round = t * 0.05 % 1
			local threat, roar = hold(round, 0.08, 0.42, 5) * calm, hold(round, 0.56, 0.86, 6) * calm
			local breath, late = sin(t * 1.3), sin(t * 1.3 - 0.8)
			p.body = T(0, breath * 0.12 - threat * 0.9, 0) * A(-threat * 3 + roar * 3, w * sin(g) * 3, w * sin(g) * 2)
			p.head = A(-threat * 11 + roar * 7 + late * 1.4 + w * (sin(g * 2) * 2 - 3), sin(t * 0.55) * 14 * calm * (1 - threat) * (1 - roar), sin(t * 0.8) * 3 * calm + roar * sin(t * 8) * 1.3)
			p.jaw = A(6 - roar * 15 - breath * 1.6 + roar * sin(t * 10) * 1.3 + threat * 5 - w * sin(g * 2) * 2, 0, 0)
			p.earR, p.earL = A(-threat * 9 + math.max(0, sin(t * 1.7)) ^ 9 * 12, 0, -threat * 6), A(-threat * 9 + math.max(0, sin(t * 1.7 + 2)) ^ 9 * 12, 0, threat * 6)
			local open = 13 + breath * 3 * calm + w * (9 + sin(g * 2) * 5) - roar * 16 - threat * 6
			p.wingR, p.wingL = A(0, open, -w * 7 + roar * 8 + breath * 2), A(0, -open, w * 7 - roar * 8 - breath * 2)
			p.handR, p.handL = A(0, open * 0.6, late * 3 + roar * 7 - w * 6 + w * sin(g * 2 - 0.7) * 5), A(0, -open * 0.6, -late * 3 - roar * 7 + w * 6 - w * sin(g * 2 - 0.7) * 5)
			p.tailA = A(sin(t * 0.9) * 4 + w * 5, sin(t * 0.8) * 12 * calm + w * sin(g) * 9, 0)
			p.tailB = A(sin(t * 0.9 - 0.8) * 7, sin(t * 0.8 - 0.8) * 14 * calm + w * sin(g - 0.9) * 12, sin(t * 1.1) * 6 + threat * sin(t * 3) * 6)
			return bob, 0
		end,
		Taotie = function(t, w, p, g)
			-- the mouth goes first, everything else has to see how it keeps up. When it breathes in, the bells on its horns ring by themselves
			crawl("Taotie", SPRAWL, w, g, p)
			local calm, s = 1 - w, w * sin(g)
			local round = t * 0.04 % 1
			local devour, glare = hold(round, 0.52, 0.86, 6) * calm, hold(round, 0.08, 0.42, 5) * calm
			local breath, late = sin(t * 0.8), sin(t * 0.8 - 0.8)
			p.body = T(0, breath * 0.4 + devour * 0.7, 0) * A(breath * 0.4 - glare * 1.2, s * 2, s * 1.4)
			p.head = T(0, late * 0.2 + devour * 1.0, -devour * 1.4) * A(devour * 6 + late * 0.7 - glare * 1.5 + w * 1.5, sin(t * 0.34) * 7 * calm * (1 - devour) - s * 3, glare * sin(t * 0.7) * 5 + s * 1.5)
			p.jaw = T(0, 0, 0) * A(4 - devour * 7 - late * 1.5 + devour * sin(t * 6) * 0.9 - w * (1 + sin(g * 2) * 2.5), 0, 0)
			p.browR, p.browL = T(0, -glare * 1.1 + devour * 0.9, 0) * A(0, 0, glare * 3 - devour * 3), T(0, -glare * 1.1 + devour * 0.9, 0) * A(0, 0, -glare * 3 + devour * 3)
			p.earR, p.earL = A(0, sin(t * 1.3) * 5 - devour * 11, late * 3 + s * 4), A(0, -sin(t * 1.3 + 0.6) * 5 + devour * 11, -late * 3 + s * 4)
			local swing = sin(t * 1.1) * 5 * calm + w * sin(g - 0.8) * 11 + devour * sin(t * 3) * 9
			p.bellR, p.bellL = A(swing - devour * 7, 0, sin(t * 0.9) * 4), A(sin(t * 1.1 + 0.9) * 5 * calm + w * sin(g - 1.3) * 11 + devour * sin(t * 3 + 1) * 9 - devour * 7, 0, sin(t * 0.9 + 1) * 4)
			p.fire = T(sin(t * 5) * 0.12, math.abs(sin(t * 4.3)) * 0.8 + devour * 1.4, -devour * 1.6) * A(0, 0, sin(t * 6.1) * 3)
			p.tail = A(sin(t * 0.7) * 6 + devour * 7, sin(t * 0.6) * 10 * calm + s * 8, 0)
			return 0, 0
		end,
	}
end
