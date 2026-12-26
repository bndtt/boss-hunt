-- How the creatures of the regions from Simmerwater on move: as MOVES in fx/Creatures, which explains the arguments and hands
-- over its helpers. The third such file: a test hands every file over as one argument, 128 KB at most.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }
local TWO = { { "legL", 0 }, { "legR", math.pi } }
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }
local SPRAWL = { { "legFR", 0 }, { "legBL", 0 }, { "legFL", math.pi }, { "legBR", math.pi } }

-- 0 outside from..to, a soft hill between them.
local function wave(x: number, from: number, to: number): number
	return if x > from and x < to then sin((x - from) / (to - from) * math.pi) ^ 2 else 0
end

return function(kit: any): { [string]: Move }
	local A, T, legs, crawl, sweep, raised = kit.A, kit.T, kit.legs, kit.crawl, kit.sweep, kit.raised
	local gait, HOP = kit.gait, kit.HOP
	-- lifts a piece that points away from the middle at this angle (0 = forward, clockwise from above)
	local function outward(angle: number, lift: number): CFrame
		return A(0, -angle, 0) * A(lift, 0, 0) * A(0, angle, 0)
	end
	-- turns a lid round an eye that looks to the side: yaw as in the model, x opens and shuts it
	local function turned(yaw: number, x: number, z: number): CFrame
		return A(0, yaw, 0) * A(x, 0, z) * A(0, -yaw, 0)
	end
	return {
		Potsnapper = function(t, w, p, g)
			-- opens, thinks, snaps. On the way every snap is a jump
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.Potsnapper.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.12 % 1
			local snap = (wave(round, 0.1, 0.2) + wave(round, 0.21, 0.31) + wave(round, 0.7, 0.8)) * calm
			local shut = math.clamp(snap + air * 0.95, 0, 1)
			p.body = T(0, sin(t * 1.4) * 0.06 * calm, slide) * A(push * 13 * air + sin(t * 0.9) * 2 * calm, sin(t * 0.5) * 9 * calm, sin(t * 0.7) * 3 * calm)
			p.top = A(-shut * 24 + sin(t * 1.4) * 4 * (1 - shut) + (w - air) * 7)
			p.low = A(shut * 2 + sin(t * 1.4 + 0.8) * 1.5)
			p.fill = T(0, -shut * 0.35 + sin(t * 2.3) * 0.06, shut * 0.3)
			p.tongue = T(0, -shut * 0.7, shut * 2.7) * A(sin(t * 1.9) * 7 * (1 - shut) + shut * 8, sin(t * 1.2) * 15 * (1 - shut), sin(t * 1.5) * 6 * (1 - shut))
			p.steam = T(0, air * 0.8 + sin(t * 1.1) * 0.3 + snap * 1.2, slide - air * 0.4 + 0.3) * A(w * 9, sin(t * 0.8) * 20, sin(t * 1.3) * 5)
			return air * 3, 0
		end,
		ChopstickInsect = function(t, w, p, g)
			-- a waiter's walk: the legs do what they like, the plate stays level
			crawl("ChopstickInsect", SIX, w, g, p)
			local calm = 1 - w
			local dip, roll = sin(t * 0.9) * 2 * calm + w * sin(g * 2) * 1.5, sin(t * 0.7) * 2 * calm + w * sin(g) * 4
			p.body = T(sin(t * 0.7) * 0.2 * calm, sin(t * 1.3) * 0.22 * calm + w * sin(g * 2) * 0.12, sin(t * 0.9) * 0.3 * calm) * A(dip, w * sin(g) * 3, roll)
			p.order = T(0, w * raised(g * 2) * 0.25, 0) * A(-dip * 0.8, sin(t * 0.8) * 2, -roll * 0.8 + sin(t * 2.1) * 1.5)
			p.head = A(sin(t * 1.1) * 5, sin(t * 0.6) * 17 * calm - w * sin(g) * 4, sin(t * 0.8) * 9 * calm)
			-- click, click: are you going to eat that?
			local click = math.abs(sin(t * 3.4)) * math.max(0, sin(t * 0.7)) ^ 2
			p.jawR, p.jawL = A(sin(t * 1.3) * 5, -4 - click * 14, 0), A(sin(t * 1.3 + 0.4) * 5, 4 + click * 14, 0)
			p.feelR, p.feelL = A(sin(t * 1.5) * 10 - w * 4, sin(t * 1.1) * 12, sin(t * 0.9) * 7), A(sin(t * 1.5 + 1.4) * 10 - w * 4, sin(t * 1.1 + 2) * 12, sin(t * 0.9 + 1) * 7)
			p.tail = A(sin(t * 1.2) * 6 + w * sin(g * 2 - 0.8) * 4, sin(t * 0.8) * 8 - w * sin(g - 0.6) * 7, 0)
			return 0, 0
		end,
		SunnySideUp = function(t, w, p, g)
			-- closes its edge and glides, opens it and hangs there; everything below arrives a moment later
			local calm = 1 - w
			local beat = calm * t * 1.25 + w * (g * 2 + math.pi / 2)
			local beatNow = calm * sin(t * 1.25) + w * sin(g * 2)
			local late = calm * sin(t * 1.25 - 0.9) + w * sin(g * 2 - 0.9)
			local later = calm * sin(t * 1.25 - 1.8) + w * sin(g * 2 - 1.8)
			local last = calm * sin(t * 1.25 - 2.7) + w * sin(g * 2 - 2.7)
			p.bell = A(-w * 13 + sin(t * 0.6) * 4 * calm + beatNow * w * 2, sin(t * 0.3) * 12 * calm, sin(t * 0.5) * 5 * calm + w * sin(g) * 5)
			p.yolk = T(0, beatNow * 0.12, 0) * A(-late * 2.5, 0, sin(t * 0.9) * 2.5)
			for i, name in { "A", "B", "C", "D", "E", "F", "G" } do
				p["rim" .. name] = outward((i - 1) / 7 * 360, -5 + beatNow * 15 + sin(t * 0.8 + i * 2.2) * 2.5)
			end
			for i, name in { "A", "B", "C", "D", "E", "F" } do
				local angle = (i - 0.5) / 6 * 360
				p["thr" .. name .. "1"] = A(-w * 9, 0, 0) * outward(angle, late * 7 + 2 + sin(t * 0.7 + i) * 3)
				p["thr" .. name .. "2"] = A(-w * 7, 0, 0) * outward(angle, later * 11 + sin(t * 0.7 + i - 0.8) * 5)
			end
			for i, name in { "A", "B", "C" } do
				local sway = sin(t * 0.8 + i * 2)
				p["bac" .. name .. "1"] = A(-w * 8 + late * 5, sin(t * 0.5 + i) * 9, sway * 4)
				p["bac" .. name .. "2"] = A(-w * 6 + later * 8, 0, sin(t * 0.8 + i * 2 - 0.8) * 7)
				p["bac" .. name .. "3"] = A(-w * 5 + last * 11, 0, sin(t * 0.8 + i * 2 - 1.6) * 10)
			end
			p.sparks = T(0, sin(t * 0.7) * 1.2, 0) * A(0, t * 15 % 360, 0)
			return 1 + sin(beat - 1.2) * 0.9 * calm - late * 0.7 * w, 0
		end,
		DimSumo = function(t, w, p, g)
			-- lifts a leg, waits until everybody is looking, puts it down again. Walking it shoves whatever may be coming
			local calm = 1 - w
			local bob = legs("DimSumo", TWO, w, g, p)
			local round = t * 0.055 % 1
			local right, left = wave(round, 0.08, 0.4), wave(round, 0.56, 0.88)
			local lift = (right - left) * calm
			local thump = (math.max(0, 1 - math.abs(round - 0.415) * 34) + math.max(0, 1 - math.abs(round - 0.895) * 34)) * calm
			p.legR = (p.legR or CFrame.identity) * T(0, right * 0.5 * calm, 0) * A(0, 0, right * 40 * calm)
			p.legL = (p.legL or CFrame.identity) * T(0, left * 0.5 * calm, 0) * A(0, 0, -left * 40 * calm)
			p.body = T(-lift * 0.7, -thump * 0.45 + sin(t * 1.2) * 0.08 * calm, 0) * A(-w * 5 + thump * 2, w * sweep(g) * 5, lift * 9 + w * sin(g) * 8)
			p.chest = T(0, sin(t * 1.2) * 0.1, 0) * A(sin(t * 1.2) * 1.5 * calm - w * 3 - thump * 3, w * sweep(g - 0.3) * 6, lift * 4 - w * sin(g - 0.4) * 3)
			p.head = A(thump * 5 - w * 2 + sin(t * 1.2 - 0.6) * 2, sin(t * 0.5) * 8 * calm - w * sweep(g - 0.3) * 8, -lift * 9 - w * sin(g - 0.3) * 4)
			p.knot = A(sin(t * 1.6) * 5 + thump * 9 + w * sin(g * 2 - 0.8) * 7, 0, sin(t * 1.3) * 5 - lift * 7 - w * sin(g - 0.8) * 8)
			local shove, other = math.max(0, sin(g)) * w, math.max(0, -sin(g)) * w
			local open = (right + left) * calm
			p.armR = T(0, 0, -shove * 1.2) * A(shove * 9 - open * 5 + sin(t * 1.0) * 2, shove * 12, open * 9 + sin(t * 1.2) * 1.5)
			p.armL = T(0, 0, -other * 1.2) * A(other * 9 - open * 5 + sin(t * 1.0 + 0.6) * 2, -other * 12, -open * 9 - sin(t * 1.2) * 1.5)
			p.foreR = T(0, 0, -shove * 1.4) * A(shove * 10 - open * 16 + sin(t * 1.1) * 3, 0, 0)
			p.foreL = T(0, 0, -other * 1.4) * A(other * 10 - open * 16 + sin(t * 1.1 + 0.7) * 3, 0, 0)
			p.apron = A(sin(t * 1.5) * 3 + math.abs(lift) * 6 + w * (6 + sin(g * 2) * 7), 0, -lift * 8 - w * sin(g - 0.5) * 6)
			p.steam = T(0, sin(t * 0.9) * 0.3 + thump * 0.9, w * 0.4) * A(w * 9, sin(t * 0.6) * 22, sin(t * 1.1) * 5)
			return bob, 0
		end,
		Yakitori = function(t, w, p, g)
			-- plods along with breakfast on its back and brushes itself with glaze
			local calm = 1 - w
			local bob = legs("Yakitori", PAIRS, w, g, p)
			local round = t * 0.05 % 1
			local brush = wave(round, 0.12, 0.62) * calm
			local dab = brush * sin(t * 3.2)
			local toss = wave(round, 0.72, 0.94) * calm
			p.body = T(0, sin(t * 0.9) * 0.1 * calm, 0) * A(sin(t * 0.9) * 0.7 * calm + w * sin(g * 2) * 1.4, w * sin(g) * 2.5, w * sin(g) * 3 + sin(t * 0.5) * 1 * calm)
			p.neck = A(-w * 4 + sin(t * 0.8) * 2.5 + toss * 8 + w * sin(g * 2 - 0.5) * 3, sin(t * 0.4) * 9 * calm * (1 - toss), 0)
			p.head = A(sin(t * 0.8 - 0.6) * 3 + toss * 13 - w * sin(g * 2 - 0.8) * 3, sin(t * 0.4 - 0.5) * 9 * calm * (1 - toss), sin(t * 0.6) * 4 + toss * sin(t * 4) * 5)
			local chew = 0.5 + 0.5 * sin(t * 2.4)
			p.jaw = T(chew * 0.16, 0, 0) * A(-chew * 6 - 1, chew * 5, 0)
			p.fringe = A(sin(t * 1.2) * 4 + toss * 9 + w * sin(g * 2 - 1.1) * 6, 0, sin(t * 0.9) * 3)
			p.hornR, p.hornL = A(sin(t * 0.8 - 1.2) * 1.5, 0, sin(t * 1.0) * 1.5), A(sin(t * 0.8 - 1.2) * 1.5, 0, -sin(t * 1.0 + 0.5) * 1.5)
			for i, name in { "coatA", "coatB" } do
				local lag = i * 0.6
				local swing = sin(t * 1.0 - lag) * 2.5 * calm - w * sin(g - 0.3 - lag) * 7
				p[name .. "R"] = A(sin(t * 0.8 - lag) * 1.5 - w * (3 + sin(g * 2 - lag) * 4), 0, 1.5 + swing)
				p[name .. "L"] = A(sin(t * 0.8 - lag + 1) * 1.5 - w * (3 + sin(g * 2 - lag) * 4), 0, -1.5 + swing)
			end
			p.tailA = A(-brush * 56 + dab * 5 + sin(t * 0.9) * 4, sin(t * 0.7) * 11 * (1 - brush) + dab * 9 + w * sin(g) * 6, 0)
			p.tailB = A(-brush * 58 - dab * 14 + sin(t * 0.9 - 0.7) * 6, sin(t * 0.7 - 0.7) * 13 * (1 - brush), sin(t * 1.1) * 7)
			p.grill = T(0, w * raised(g * 2 - 0.4) * 0.2, 0) * A(w * sin(g * 2 - 0.6) * 1, 0, -w * sin(g - 0.4) * 1.5 + sin(t * 0.7) * 0.8)
			p.smoke = T(0, sin(t * 0.8) * 0.4, w * 0.8) * A(w * 10, sin(t * 0.5) * 24, sin(t * 0.9) * 4)
			return bob, 0
		end,
		NoodleDoo = function(t, w, p, g)
			-- struts. Now and then it draws itself up, gets the sun out of bed, and the soup slops over
			local calm = 1 - w
			local bob = legs("NoodleDoo", TWO, w, g, p)
			local round = t * 0.05 % 1
			local draw, crow = wave(round, 0.3, 0.6), if round > 0.44 and round < 0.86 then math.clamp(math.min(round - 0.44, 0.86 - round) * 12, 0, 1) else 0
			crow = crow * crow * (3 - 2 * crow) * calm
			draw = draw * (1 - crow) * calm
			local trill = crow * sin(t * 9)
			local roll, pitch = w * sin(g) * 5 + sin(t * 0.5) * 1 * calm, w * sin(g * 2) * 1.5 + crow * 5 - draw * 4 - w * 2
			p.body = T(0, sin(t * 0.8) * 0.25 * calm - draw * 0.8 + crow * 0.5, 0) * A(pitch, w * sweep(g) * 5, roll)
			-- the broth stays level and a little late
			p.soup = T(0, sin(t * 1.3) * 0.12, 0) * A(-pitch * 0.7 + sin(t * 1.3) * 0.9, sin(t * 0.4) * 2, -roll * 0.7 + sin(t * 1.1) * 0.9)
			p.chest = A(crow * 6 - draw * 3 + sin(t * 0.8) * 1, 0, 0)
			-- on the way the head waits, then catches up, as a rooster's does
			local nod = w * sin(g * 2 + 0.6)
			p.neck = T(0, crow * 1.2 - draw * 0.9, nod * 0.9) * A(crow * 9 - draw * 9 + nod * 5 + sin(t * 0.7) * 2 * calm, sin(t * 0.45) * 13 * calm * (1 - crow) - w * sweep(g) * 4, -roll * 0.5)
			p.head = A(crow * 27 - draw * 8 - nod * 5 + trill * 1.5, sin(t * 0.45 - 0.5) * 21 * calm * (1 - crow), sin(t * 0.6) * 7 * calm * (1 - crow))
			p.jaw = A(-crow * 19 - trill * 3 - math.max(0, sin(t * 1.1)) ^ 8 * 6)
			p.comb = A(sin(t * 1.6) * 3 - crow * 7 + trill * 2 + nod * 4, 0, sin(t * 1.3) * 3)
			p.wattleR, p.wattleL = A(sin(t * 1.7) * 7 - crow * 25 + nod * 11, 0, 2 + sin(t * 1.4) * 5 + trill * 4), A(sin(t * 1.7 + 0.7) * 7 - crow * 25 + nod * 11, 0, -2 - sin(t * 1.4 + 0.6) * 5 - trill * 4)
			for i, name in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				local flap = crow * (17 + sin(t * 5) * 11)
				p["wingA" .. name] = A(sin(t * 0.8) * 1.5 + crow * 7, side * crow * 6, side * (1.5 + sin(t * 0.9 + i) * 1.5 + flap + w * (3 + sin(g * 2) * 3)))
				p["wingB" .. name] = A(sin(t * 0.8 - 0.6) * 2 + crow * 11, side * (crow * 13 + w * 3), side * (crow * (8 + sin(t * 5 - 0.8) * 9) + sin(t * 0.9 - 0.7) * 2))
			end
			-- somebody keeps lifting the noodles
			local pull = sin(t * 0.7)
			p.tailA = T(0, pull * 0.6 + crow * 0.9, 0) * A(sin(t * 0.7 - 0.3) * 2 - crow * 5 - w * sin(g * 2 - 0.5) * 2, w * sin(g - 0.4) * 3 + sin(t * 0.5) * 2, -roll * 0.4)
			p.tailB = A(sin(t * 0.7 - 1.0) * 3 - w * (3 + sin(g * 2 - 1.1) * 3) - crow * 4, w * sin(g - 0.9) * 4 + sin(t * 0.5 - 0.6) * 3, 0)
			p.tailC = A(sin(t * 0.7 - 1.8) * 6 - w * (4 + sin(g * 2 - 1.8) * 5), w * sin(g - 1.4) * 5, sin(t * 0.8) * 3)
			p.sticks = T(0, pull * 0.3, 0) * A(0, sin(t * 0.7) * 2, sin(t * 0.7 + 0.5) * 2)
			p.steam = T(0, sin(t * 0.6) * 0.8 + crow * 1.5, w * 1.5) * A(w * 7, sin(t * 0.45) * 14, sin(t * 0.8) * 3)
			p.drops = T(0, sin(t * 1.4) * 0.8 + crow * (4 + sin(t * 2.4) * 2.5), 0) * A(0, t * 9 % 360, 0)
			return bob, 0
		end,
		Skipstone = function(t, w, p, g)
			-- three hops and a rest, as a flat stone does. The rings stay where it touched the water
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local stride = gait.Skipstone.stride or 0
			local slide = (1 - HOP) / 2 * stride * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local low = w - air
			local rise = air * 3.3
			local round = t * 0.11 % 1
			local look = wave(round, 0.42, 0.85) * calm
			p.body = T(0, sin(t * 1.7) * 0.08 * calm - low * 0.35, slide) * A(push * 15 * air - low * 4 + sin(t * 1.7) * 1.5 * calm + look * 9, look * sin(t * 1.3) * 20, 0)
			for i, sg in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				local twitch = math.max(0, sin(t * (1.9 + i * 0.3) + i)) ^ 10 * calm
				p["leg" .. sg] = T(0, 0, slide) * A(-(push + 0.2) * 24 * air, 0, 0)
				p["shin" .. sg] = A(air * (20 + push * 15), 0, 0)
				p["foot" .. sg] = A(-air * (25 + push * 21), 0, 0)
				p["ear" .. sg] = A(-push * 17 * air - w * 8 + sin(t * 1.4 + i) * 4 * calm, 0, side * (twitch * 15 - air * 5))
				p["arm" .. sg] = A(sin(t * 3.1 + i * 2) * 8 * calm * (1 - look) + air * 16, 0, 0)
			end
			p.tailA = A(push * 14 * air + sin(t * 1.1) * 4 * calm, sin(t * 0.8) * 9 * calm, 0)
			p.tailB = A(push * 11 * air + low * 5 + sin(t * 1.1 - 0.7) * 5 * calm, sin(t * 0.8 - 0.7) * 8 * calm, 0)
			p.tailC = A(push * 9 * air + low * 8 + sin(t * 1.1 - 1.4) * 7 * calm, sin(t * 0.8 - 1.4) * 9 * calm, 0)
			local landed = (step - HOP) % 1
			local drop = t * 0.19 % 1
			for i, name in { "ripA", "ripB", "ripC" } do
				local from = (i - 1) * 0.13
				local up = wave(landed, from - 0.02, from + 0.3) * w + wave(drop, from, from + 0.34) * calm
				p[name] = T(0, (math.min(1, up * 1.6) - 1) * 0.36 - rise, landed * stride * w)
			end
			return rise, 0
		end,
		EarlyRiser = function(t, w, p, g)
			-- a slow animal with a very punctual sun
			crawl("EarlyRiser", SPRAWL, w, g, p)
			local calm = 1 - w
			local day = 0.5 - 0.5 * cos(t * 0.42)
			p.body = T(0, sin(t * 0.9) * 0.12 * calm, 0) * A(sin(t * 0.9) * 0.7 * calm, w * sweep(g) * 5, w * sin(g) * 2.5)
			p.sun = T(0, -2.1 + day * 4.7, 0) * A(0, t * 7 % 360, 0)
			p.glow = T(0, sin(t * 1.3) * 0.05, 0)
			-- it looks up when the light touches its neck
			p.neck = A(2 + day * 7 * calm + sin(t * 0.8) * 2, -w * sweep(g) * 7 + sin(t * 0.4) * 8 * calm, 0)
			p.head = A(day * 9 * calm - 2 + w * sin(g * 2) * 2, -w * sweep(g) * 5 + sin(t * 0.4 - 0.5) * 13 * calm, sin(t * 0.5) * 4)
			p.jaw = A(-1 - wave(t * 0.067 % 1, 0.55, 0.78) * 19 * calm, 0, 0)
			local blink = math.max(0, sin(t * 0.8)) ^ 26
			p.lidR, p.lidL = turned(-50, 22 + day * 24 - blink * 60, 0), turned(50, 22 + day * 24 - blink * 60, 0)
			p.tailA = A(sin(t * 0.7) * 2, w * sin(g - 0.7) * 11 + sin(t * 0.6) * 7 * calm, 0)
			p.tailB = A(sin(t * 0.7 - 0.8) * 3, w * sin(g - 1.5) * 14 + sin(t * 0.6 - 0.8) * 9 * calm, 0)
			p.tailC = A(3 + sin(t * 0.7 - 1.6) * 4, w * sin(g - 2.3) * 17 + sin(t * 0.6 - 1.6) * 12 * calm, 0)
			return 0, 0
		end,
		SwanAnother = function(t, w, p, g)
			-- glides, and every nine seconds the lake turns over
			local calm = 1 - w
			local x = t * 0.105
			local over = math.clamp((x % 1 - 0.56) / 0.42, 0, 1)
			local turn = math.floor(x) * 180 + 180 * (over * over * (3 - 2 * over))
			local open = sin(over * math.pi)
			p.pane = T(0, open * 0.8, 0) * A(0, sin(t * 0.36) * 24 * calm + w * sin(g) * 7, 0) * A(turn % 360, 0, 0) * A(0, 0, sin(t * 0.7) * 2 * (1 - open))
			for i, sg in { "A", "B" } do
				-- the two of them never do the same thing at the same time
				local s, u = if i == 1 then 1 else -1, t * 0.62 + i * 2.1
				local bow = math.max(0, sin(u)) ^ 3 * (1 - open)
				p["body" .. sg] = A(sin(t * 0.9 + i) * 1.6, s * sin(t * 0.5 + i) * 5, 0)
				p["neckA" .. sg] = A(-bow * 17 + open * 9 + sin(t * 0.8 + i) * 2 + w * (sin(g * 2 + i * 1.5) * 8 - 3), s * sin(u * 0.7) * 11 * (1 - open), 0)
				p["neckB" .. sg] = A(-bow * 25 + open * 7 + sin(t * 0.8 + i - 0.6) * 3 - w * (sin(g * 2 + i * 1.5 - 0.5) * 9 + 4), s * sin(u * 0.7 - 0.5) * 12 * (1 - open), 0)
				p["head" .. sg] = A(bow * 27 - open * 8 + sin(t * 0.8 + i - 1.2) * 4 + w * 5, s * sin(u * 0.7 - 1) * 17 * (1 - open), 0)
				local lift = sin(t * 1.0 + i * 1.7) * 4 - open * 24 + bow * 6 + w * sin(g * 2 + i * 1.5 - 1) * 8
				p["wingR" .. sg], p["wingL" .. sg] = A(open * -9, 0, s * lift), A(open * -9, 0, -s * lift)
			end
			return 0.3 + sin(t * 0.8) * 0.35, 0
		end,
		NobodysReflection = function(t, w, p, g)
			-- hangs on its own feet and walks; the boots above do as they are told. While it stands and looks, they get bored
			local calm = 1 - w
			local round = t * 0.068 % 1
			local seek, greet = wave(round, 0.12, 0.5) * calm, wave(round, 0.6, 0.86) * calm
			local tap = wave(round, 0.05, 0.58) * calm
			p.pane = T(0, sin(t * 0.8) * 0.2, 0) * A(sin(t * 0.6) * 1.2 + w * 2, sin(t * 0.33) * 10 * calm, sin(t * 0.7) * 1.4)
			for i, sg in { "R", "L" } do
				local at = g + (i - 1) * math.pi
				local far, lift = sweep(at) * 2.3 * w, raised(at) * w
				p["leg" .. sg] = T(0, -lift * 0.5, 0) * A(math.deg(math.asin(far / 8.6)) - lift * 13, 0, 0)
				p["shin" .. sg] = A(lift * 27, 0, 0)
				local beat = if i == 2 then tap * math.max(0, sin(t * 4.2)) else 0
				p["boot" .. sg] = T(0, lift * 0.9, far) * A(-lift * 11 + beat * 17, 0, 0)
			end
			p.torso = A(sin(t * 0.8) * 1.5 * calm + w * 4 + greet * 11, -seek * sin(t * 0.9) * 12 + w * sweep(g) * 6, sin(t * 0.6) * 1.5)
			p.coat = A(sin(t * 0.9 - 0.5) * 2 + w * (5 + sin(g * 2) * 3), 0, sin(t * 0.7) * 2 + w * sin(g) * 3)
			p.head = A(sin(t * 0.8 - 0.5) * 2 + greet * 13, -seek * sin(t * 0.9 - 0.4) * 27, sin(t * 0.5) * 4)
			p.hat = T(0, -greet * 0.7, 0) * A(greet * 9, 0, sin(t * 0.8 - 0.9) * 2)
			p.armR = A(-seek * 15 + sin(t * 0.7) * 3 + w * sin(g + math.pi) * 5, seek * 8, seek * 6)
			p.lamp = A(sin(t * 1.5) * 9 + w * sin(g * 2) * 10 + seek * 8, 0, sin(t * 1.2) * 8)
			p.armL = A(sin(t * 0.8) * 4 - w * sweep(g) * 15 + greet * 38, 0, -sin(t * 0.7) * 3 - 3)
			p.scarfA = A(sin(t * 1.3) * 7, sin(t * 0.9) * 11, sin(t * 1.0) * 4)
			p.scarfB = A(sin(t * 1.3 - 0.9) * 11, sin(t * 0.9 - 0.8) * 14, 0)
			p.scarfC = A(sin(t * 1.3 - 1.8) * 14, sin(t * 0.9 - 1.6) * 17, 0)
			return 0, 0
		end,
		MolaMola = function(t, w, p, g)
			-- it swims half sideways, so that one eye can watch you. Both fins lean the same way, by day and by night
			local calm = 1 - w
			local function stroke(late: number): number
				return calm * sin(t * 1.05 - late) + w * sin(g * 2 - late)
			end
			local roll = stroke(0.9) * 4 + sin(t * 0.5) * 2
			p.body = A(sin(t * 0.6) * 2, 40 + sin(t * 0.42) * 13 * calm + stroke(0.4) * 3, roll)
			p.water = T(0, sin(t * 0.8) * 0.1, 0) * A(0, 0, -roll * 0.75 + sin(t * 1.1) * 0.8)
			local lean = stroke(0)
			p.finA, p.finB = A(0, lean * 12, lean * 17), A(0, lean * 12, -lean * 17)
			p.clavA, p.clavB = A(0, stroke(1.1) * 13, 0), A(0, stroke(1.1) * 13, 0)
			p.sideRA, p.sideRB = A(0, 12 + sin(t * 2.3) * 13, 0), A(0, 12 + sin(t * 2.3 + 0.9) * 13, 0)
			p.sideLA, p.sideLB = A(0, -12 - sin(t * 2.3 + 0.4) * 13, 0), A(0, -12 - sin(t * 2.3 + 1.3) * 13, 0)
			local blink = wave(t * 0.13 % 1, 0.4, 0.62)
			local lid = 13 + sin(t * 0.5) * 9 - blink * 58
			p.lidR, p.lidL = turned(-76, lid, 0), turned(76, lid, 0)
			return sin(t * 0.7) * 0.45 + 0.4, 0
		end,
		FataMorgana = function(t, w, p, g)
			-- very high, very slow, and never in a hurry. The mountain breathes; so does the one below it
			local calm = 1 - w
			local bob = legs("FataMorgana", PAIRS, w, g, p)
			local round = t * 0.05 % 1
			local bow, call = wave(round, 0.18, 0.5) * calm, wave(round, 0.62, 0.86) * calm
			local pitch, roll = sin(t * 0.6) * 0.7 * calm + w * sin(g * 2) * 1.1, sin(t * 0.45) * 0.7 * calm + w * sin(g) * 1.7
			p.body = T(0, sin(t * 0.7) * 0.3 * calm - bow * 0.9, 0) * A(pitch - bow * 2.5, w * sweep(g) * 2, roll)
			local air = sin(t * 0.7) * 0.6 - 0.6
			p.peaks, p.city = T(0, air + call * 0.6, 0) * A(-pitch * 0.4, 0, -roll * 0.4), T(0, -air - call * 0.6, 0) * A(pitch * 0.9 + sin(t * 0.7 - 1) * 1.2, 0, roll * 0.9 + sin(t * 0.55) * 1.3)
			p.water = A(-pitch * 0.6 + sin(t * 0.9) * 0.4, 0, -roll * 0.6)
			p.neck = A(sin(t * 0.6 - 0.4) * 2 * calm - bow * 21 + call * 8 + w * sin(g * 2 - 0.6) * 3, sin(t * 0.33) * 9 * calm * (1 - bow), 0)
			p.head = A(sin(t * 0.6 - 0.9) * 2 + bow * 8 + call * 11 - w * sin(g * 2 - 1.1) * 3, sin(t * 0.33 - 0.5) * 13 * calm * (1 - bow), sin(t * 0.4) * 3)
			p.jaw = A(-1 - call * 15 - math.max(0, sin(t * 0.9)) ^ 8 * 5, 0, 0)
			p.beard = A(sin(t * 0.9) * 6 - pitch * 3 + bow * 12, 0, sin(t * 0.7) * 7 - roll * 2)
			local flick = math.max(0, sin(t * 0.8)) ^ 14
			p.earR, p.earL = A(0, sin(t * 0.7) * 8 + call * 12, -flick * 17 - 3), A(0, -sin(t * 0.7 + 0.5) * 8 - call * 12, math.max(0, sin(t * 0.66 + 2)) ^ 14 * 17 + 3)
			local blink = math.max(0, sin(t * 0.7)) ^ 30
			p.lidR, p.lidL = turned(-44, 19 - blink * 58 - bow * 14, 0), turned(44, 19 - blink * 58 - bow * 14, 0)
			p.clouds = T(0, sin(t * 0.4) * 0.9, 0) * A(0, t * 6 % 360, 0)
			p.moon = A(sin(t * 0.8) * 6 - pitch * 2, t * 11 % 360, sin(t * 0.63) * 6 - roll * 2)
			return bob, 0
		end,
	} :: any
end
