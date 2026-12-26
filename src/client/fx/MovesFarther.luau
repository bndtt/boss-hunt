-- How the creatures of the regions from Simmerwater on move: as MOVES in fx/Creatures, which explains the arguments and hands
-- over its helpers. The third such file: a test hands every file over as one argument, 128 KB at most.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }
local TWO = { { "legL", 0 }, { "legR", math.pi } }
local AMBLE = { { "legFL", 0 }, { "legBL", 0 }, { "legFR", math.pi }, { "legBR", math.pi } }
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }
local EIGHT = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legDL", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi }, { "legDR", math.pi } }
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
		UsualSuspects = function(t, w, p, g)
			-- cups down, three quick swaps, cups up: well, where is it? They cannot stop, not even on the way
			local calm = 1 - w
			local beats = t * 0.62
			local beat, part = math.floor(beats), beats % 1
			local turn, moving = math.floor(beat / 6) * 3 + math.min(beat % 6, 3), beat % 6 < 3
			local at = (turn + (if moving then part * part * (3 - 2 * part) else 0)) * math.pi / 3
			local down = (if moving then math.min(1, (beat % 6 + part) * 5, (3 - beat % 6 - part) * 5) else 0) * calm
			local wide = math.min(1, math.abs(sin(at * 3)) * 2)
			local shown = math.floor(beat / 6) % 3 + 1
			for i, name in { "B", "C", "A" } do
				local place = at + (i - 1) * 2 * math.pi / 3
				local x, z = sin(place) * 7.27 - (i == 3 and -1 or i - 1) * 6.3, sin(place * 2) * 3.8 * wide
				local step = g + i * 2.1
				p["sus" .. name] = T(x, math.abs(sin(step)) * w * 1.1, z) * A(-w * 5, sin(t * 0.7 + i) * 6 * calm, w * sin(step) * 7 - cos(place) * wide * calm * 5)
				local peek = if i == shown and not moving then sin((beat % 6 - 3 + part) / 3 * math.pi) ^ 2 * calm else 0
				p["cup" .. name] = T(0, -2.7 * down + w * math.abs(sin(step - 0.6)) * 0.5 + sin(t * 1.3 + i) * 0.08, 0) * A(-8 * down + peek * 17 + sin(t * 1.1 + i) * 1.5, 0, sin(t * 0.9 + i * 2) * 2 * (1 - down) + w * sin(step - 0.7) * 6)
				p["eyes" .. name] = T(sin(t * 0.8 + i * 1.7) * 0.32 * calm * (1 - down), peek * 0.3 - down * 0.7, down * 1.1)
				p[`shoe{name}R`], p[`shoe{name}L`] = T(0, 0, -sin(step) * w * 0.8) * A(-sin(step) * w * 24, 0, 0), T(0, 0, sin(step) * w * 0.8) * A(sin(step) * w * 24, 0, 0)
			end
			return 0, 0
		end,
		DominoEffect = function(t, w, p, g)
			-- the first one loses its balance, and that is that. Then they get up again, the last one first
			local calm = 1 - w
			local round = t * 0.08 % 1
			local totter = if round > 0.26 and round < 0.4 then sin((round - 0.26) / 0.14 * math.pi * 3) * (round - 0.26) / 0.14 * 9 else 0
			local function smooth(x: number): number
				x = math.clamp(x, 0, 1)
				return x * x * (3 - 2 * x)
			end
			for i, name in { "A", "B", "C", "D", "E", "F", "G", "H", "I" } do
				local fall = smooth((round - 0.39 - i * 0.014) / 0.08) * (1 - smooth((round - 0.66 - (9 - i) * 0.02) / 0.11))
				local step = g - i * 0.8
				local hop = math.max(0, sin(step))
				p["tile" .. name] = T(0, hop * w * 1.2, -cos(step) * w * 0.7)
					* A(fall * 44 * calm + (if i == 1 then totter * calm else 0) - w * 4 + cos(step) * w * 11, sin(t * 0.8 - i * 0.55) * 3 * calm * (1 - fall) + sin(step * 0.5) * w * 7, sin(t * 0.7 - i * 0.7) * 1.2 * calm + sin(step * 0.5 + 0.6) * w * 5)
			end
			local alarm = (if round > 0.26 and round < 0.72 then math.min(1, (round - 0.26) * 14, (0.72 - round) * 14) else 0) * calm
			local frown = math.max(0, sin(t * 0.9)) ^ 6
			p.browR, p.browL = T(0, alarm * 0.55 - frown * 0.12, 0) * A(0, 0, -alarm * 17 + frown * 6), T(0, alarm * 0.55 - frown * 0.12, 0) * A(0, 0, alarm * 17 - frown * 6)
			p.mouth = T(sin(t * 0.6) * 0.16, -alarm * 0.3, 0) * A(0, 0, sin(t * 1.4) * 8)
			return 0, 0
		end,
		CardShark = function(t, w, p, g)
			-- hangs in the air like a shark hangs in the sea, folds its hand, has a look at it and spreads it out again
			local calm = 1 - w
			local function sway(late: number): number
				return calm * sin(t * 1.1 - late) * 0.5 + w * sin(g - late)
			end
			p.body = T(sway(0.4) * 0.5, sin(t * 0.7) * 0.35, 0) * A(sin(t * 0.6) * 3 * calm, sin(t * 0.35) * 36 * calm - sway(0.2) * 6, sway(1.2) * 6 + sin(t * 0.35 - 0.8) * 8 * calm)
			p.head = A(sin(t * 0.9) * 3, sway(-0.5) * 9, 0)
			local round = t * 0.07 % 1
			local snap = (wave(round, 0.2, 0.26) + wave(round, 0.27, 0.33)) * calm
			p.jaw = A(-3 - math.max(0, sin(t * 0.8)) * 5 - snap * 15)
			p.tailA = A(0, sway(1.0) * 15, 0)
			p.tailB = A(0, sway(1.8) * 21, 0)
			p.fin = A(0, sway(2.5) * 24, 0)
			local fold = if round > 0.45 and round < 0.95 then math.clamp(math.min((round - 0.45) * 9, (0.95 - round) * 16), 0, 1) else 0
			fold = fold * fold * (3 - 2 * fold) * calm * 0.86
			for i = 1, 5 do
				p["back" .. i] = A((i - 3) * 23 * fold + sin(t * 1.2 - i * 0.5) * 2.5 - w * 5, sway(0.9 + i * 0.16) * 6, 0)
			end
			for i = 1, 3 do
				local flap = sin(t * 0.9 - i * 0.5) * 5 * calm + w * sin(g * 0.5 - i * 0.4) * 7
				p[`pec{i}R`], p[`pec{i}L`] = A(0, w * 5 * i, flap - sway(1.2) * 7), A(0, -w * 5 * i, -flap - sway(1.2) * 7)
			end
			return sin(t * 0.7) * 0.4, 0
		end,
		Knightmare = function(t, w, p, g)
			-- a piece is moved in one go: a silent slide, a stop, a turn. Only that nobody is holding it
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local go = step < HOP
			local slide = (1 - HOP) / 2 * (gait.Knightmare.stride or 0) * (if go then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local rush = (if go then sin(step / HOP * math.pi) else 0) * w
			local sideways = sin(g * 0.5)
			local turned = math.tanh(sin(t * 0.42) * 5) * calm
			p.base = T(sideways * w * 1.9, rush * 0.5 + (0.12 + sin(t * 1.3) * 0.12) * calm, slide) * A(-rush * 9, turned * 24 - w * cos(g * 0.5) * 13, -w * cos(g * 0.5) * 5)
			local toss = wave(t * 0.06 % 1, 0.3, 0.42) * calm
			p.neck = A(rush * 9 + toss * 11 + sin(t * 0.8) * 2, turned * 7, 0)
			p.head = A(sin(t * 0.8 - 0.6) * 4 - rush * 6 + toss * 9, turned * 16 + sin(t * 0.5) * 7 * calm, sin(t * 0.6) * 4 * calm + toss * sin(t * 5) * 6)
			p.jaw = A(-toss * 16 - math.max(0, sin(t * 0.9)) ^ 4 * 5 - rush * 5)
			local flick = math.max(0, sin(t * 1.7)) ^ 12
			p.earR, p.earL = A(-rush * 18 - toss * 14, 0, -flick * 18), A(-rush * 18 - toss * 14, 0, math.max(0, sin(t * 1.3 + 2)) ^ 12 * 18)
			for i, name in { "maneA", "maneB", "maneC" } do
				local late = i * 0.8
				p[name] = A(sin(t * 1.5 - late) * 6 * calm + w * (10 + sin(t * 1.5 - late) * 5) + rush * 8, sin(t * 1.1 - late) * 7, sin(t * 1.3 - late) * 5 - sideways * w * 6)
			end
			p.fog = T(sideways * w * 1.6, sin(t * 0.9) * 0.14, slide + rush * 0.8) * A(0, -t * 17 % 360, 0)
			return 0, 0
		end,
		Kangaroll = function(t, w, p, g)
			-- shakes the cup, has a look, tries again. On the way everything in it goes up one moment later and comes down two later
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.Kangaroll.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local crouch = w - air
			local round = t * 0.09 % 1
			local shake = (if round > 0.15 and round < 0.4 then math.min(1, (round - 0.15) * 14, (0.4 - round) * 14) else 0) * calm
			local rattle = shake * sin(t * 8)
			local throw = wave(round, 0.4, 0.5) * calm
			local breath = sin(t * 1.3) * calm
			p.hips = T(0, -crouch * 0.7 + breath * 0.08, slide) * A(-push * 13 * air - crouch * 3 + shake * 3, 0, sin(t * 0.7) * 1.5 * calm)
			p.chest = A(-air * 6 + push * 4 * air + breath * 1.2 + throw * 6, sin(t * 0.5) * 6 * calm + rattle * 1.5, 0)
			p.head = A(push * 9 * air + air * 4 - shake * 14 + throw * 15 + breath, sin(t * 0.45) * 21 * calm * (1 - shake), sin(t * 0.8) * 4 * calm)
			local twitch, other = math.max(0, sin(t * 2.1)) ^ 10 * calm, math.max(0, sin(t * 1.7 + 2)) ^ 10 * calm
			p.earR, p.earL = A(-air * 9 - push * 15 + throw * 8 + breath * 2, 0, -twitch * 15), A(-air * 9 - push * 15 + throw * 8 + breath * 2, 0, other * 15)
			for i, name in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				p["arm" .. name] = A(-shake * 13 + rattle * 5 + air * 13 + sin(t * 1.1 + i) * 3 + throw * 10, side * -shake * 7, side * (air * 7 + throw * 9))
				p["paw" .. name] = A(-shake * 9 + rattle * 6 - air * 9 + sin(t * 1.1 + i - 0.6) * 4, 0, side * -shake * 6)
				-- at the push the legs stretch out behind, for the landing they come forward
				p["thigh" .. name] = T(0, -crouch * 0.35, slide) * A(-(push + 0.25) * 24 * air + crouch * 4, 0, 0)
				p["shin" .. name] = A(-air * 15 + push * 6 * air - crouch * 3, 0, 0)
				p["foot" .. name] = A(-(push + 0.3) * 17 * air + air * 12 - crouch * 1, 0, 0)
			end
			p.pouch = A(rattle * 7 + push * 4 * air, rattle * 4, rattle * 6)
			local duck = if round > 0.62 and round < 0.86 then math.min(1, (round - 0.62) * 12, (0.86 - round) * 12) * calm else 0
			local fling = if flying then sin(math.clamp(step / HOP * 1.15 - 0.15, 0, 1) * math.pi) * w else 0
			p.joey = T(0, fling * 0.9 - duck * 3 + math.abs(rattle) * 0.5 - shake * 0.8, 0) * A(rattle * 7 + sin(t * 1.4) * 3, sin(t * 0.8) * 18 * calm * (1 - shake), rattle * 6)
			p.luck = T(0, fling * 2 + throw * 4.4 + math.abs(rattle) * 0.7, -throw * 0.7) * A(fling * 24 + throw * 38, throw * 30 - rattle * 9, fling * 13)
			local thump = wave(round, 0.88, 0.98) * calm
			p.tailA = A(air * 9 + push * 12 * air - thump * 7 - crouch * 2, sin(t * 0.8) * 9 * calm, 0)
			p.tailB = A(air * 8 + push * 9 * air - thump * 9, sin(t * 0.8 - 0.7) * 11 * calm, 0)
			p.tailC = A(air * 7 + push * 12 * air - thump * 11 + sin(t * 1.2) * 3 * calm, sin(t * 0.8 - 1.4) * 14 * calm, 0)
			return air * 4.6, 0
		end,
		Nobody = function(t, w, p, g)
			-- drums with its fingers, moves the queen nearly all the way, thinks again. When the chair sets off, the slippers swing
			local calm = 1 - w
			local bob = legs("Nobody", PAIRS, w, g, p)
			local round = t * 0.042 % 1
			local offer = if round > 0.3 and round < 0.72 then math.clamp(math.min(round - 0.3, 0.72 - round) * 11, 0, 1) else 0
			offer = offer * offer * (3 - 2 * offer) * calm
			local doubt = offer * sin(t * 2.1)
			-- the fingers calm down while the hand is out, and only little by little
			local drum = (1 - 0.75 * math.clamp(math.min(round - 0.24, 0.76 - round) * 11, 0, 1)) * calm
			p.chair = T(0, sin(t * 0.7) * 0.12 * calm, 0) * A(w * sin(g * 2) * 1.6 + sin(t * 0.7) * 0.5 * calm, w * sin(g) * 3, w * sin(g) * 3.4)
			p.coat = T(0, sin(t * 0.9) * 0.18, 0) * A(-offer * 5 + sin(t * 0.9) * 0.9 - w * (3 + sin(g * 2 - 0.6) * 2), offer * -6 + sin(t * 0.4) * 3 * calm, -w * sin(g - 0.4) * 3)
			p.collar = T(0, 0, -offer * 0.7) * A(-offer * 9 + sin(t * 0.9 - 0.5) * 1.6 + w * sin(g * 2 - 0.9) * 2, offer * -9 + sin(t * 0.33) * 13 * calm * (1 - offer), sin(t * 0.5) * 5 * calm + doubt * 2 - w * sin(g - 0.7) * 3)
			-- the glasses slip down, somebody pushes them up again
			local slip = t * 0.11 % 1
			local down = if slip < 0.86 then slip / 0.86 else (1 - slip) / 0.14
			p.specs = T(0, 0.25 - down * 0.75, -down * 0.5) * A(-down * 5 + sin(t * 1.1), 0, sin(t * 0.7) * 2)
			local wonder = math.max(0, sin(t * 0.6)) ^ 2
			p.browR = T(0, wonder * 1.3 + offer * 0.7 + sin(t * 1.2) * 0.12, 0) * A(0, 0, -wonder * 9 + offer * 9 + doubt * 5)
			p.browL = T(0, offer * 0.4 + sin(t * 1.2 + 1) * 0.12, 0) * A(0, 0, -offer * 13 - doubt * 5 + sin(t * 0.8) * 3)
			local onward = w * (8 + sin(g * 2 - 0.5) * 3)
			p.armR = A(-offer * 7 + onward * 0.5 + sin(t * 0.8) * 1.5, offer * 9, sin(t * 0.7) * 1.5)
			p.foreR = T(0, 0, -offer * 2) * A(-offer * 25 + onward + sin(t * 0.8 - 0.6) * 3 * (1 - offer), offer * 13, 0)
			p.handR = A(offer * 21 + doubt * 4 - onward * 0.6 + sin(t * 1.0) * 3, sin(t * 0.6) * 7 * (1 - offer), sin(t * 0.7) * 5 * (1 - offer))
			p.queen = A(offer * 7 + sin(t * 0.9) * 2, sin(t * 0.8) * 24 * (1 - offer) * calm, -doubt * 4)
			p.armL = A(sin(t * 0.8 + 1) * 1.2 + w * sin(g * 2) * 1.5, 0, 0)
			p.foreL = A(1 + sin(t * 0.8 + 0.5) * 1.2 + w * 2, 0, 0)
			p.handL = A(sin(t * 0.9) * 2 * calm - w * 5, sin(t * 0.5) * 4 * calm, 0)
			for i = 1, 4 do
				p["tap" .. i] = A(math.max(0, sin(t * 3.4 + i * 0.75)) ^ 2 * 25 * drum - w * 9 + sin(t * 0.7 + i) * 2, 0, 0)
			end
			p.kneeR, p.kneeL = A(sin(t * 1.0) * 6 * calm + w * (7 + sin(g * 2) * 15), 0, sin(t * 0.7) * 2), A(sin(t * 1.0 + 1.9) * 6 * calm + w * (7 + sin(g * 2 + 2.2) * 15), 0, -sin(t * 0.7 + 1) * 2)
			p.lamp = A(sin(t * 0.6) * 0.8 - w * sin(g * 2 - 0.5) * 1.6, sin(t * 0.4) * 2, -w * sin(g - 0.5) * 2)
			p.shade = A(sin(t * 0.9) * 4 - w * sin(g * 2 - 1) * 7, 0, sin(t * 0.7) * 4 + w * sin(g - 0.9) * 7)
			return bob, 0
		end,
		WateringGander = function(t, w, p, g)
			-- waddles, pours, and has something to say about it
			local calm = 1 - w
			local bob = legs("WateringGander", TWO, w, g, p)
			local round = t * 0.07 % 1
			local hiss, look = wave(round, 0.1, 0.4) * calm, wave(round, 0.5, 0.95) * calm
			local roll = w * sin(g) * 9 + sin(t * 0.8) * 1.2 * calm
			p.body = T(0, sin(t * 1.5) * 0.06 * calm, 0) * A(hiss * -5 + sin(t * 1.1) * 1.2 * calm - w * 2, w * sweep(g) * 8, roll)
			p.water = T(0, sin(t * 2.2) * 0.05, 0) * A(hiss * 4 + sin(t * 1.9) * 2, 0, -roll * 0.7 + sin(t * 1.6) * 2)
			-- a goose keeps its head where it is and brings the rest along
			p.neckA = A(-hiss * 21 + sin(t * 1.1 - 0.4) * 2 + w * sin(g * 2) * 4, look * sin(t * 1.2) * 12 - w * sweep(g) * 4, -roll * 0.4)
			p.neckB = A(-hiss * 17 + sin(t * 1.1 - 0.8) * 3 + w * sin(g * 2 - 0.6) * 5, look * sin(t * 1.2 - 0.4) * 17 - w * sweep(g) * 4, -roll * 0.4)
			p.head = A(hiss * 34 - look * 6 + sin(t * 1.1 - 1.2) * 3 - w * sin(g * 2 - 0.9) * 5, look * sin(t * 1.2 - 0.8) * 22, look * sin(t * 1.5) * 9)
			p.jaw = A(-hiss * (13 + sin(t * 8) * 4) - math.max(0, sin(t * 1.3)) ^ 6 * 9, 0, 0)
			p.rain = T(0, -(t * 1.5 % 1) * 2.1, 0) * A(-w * 7, 0, 0)
			p.tail = A(hiss * 11 + sin(t * 1.7) * 3, math.max(0, sin(t * 0.7)) ^ 4 * sin(t * 9) * 11 + w * sin(g) * 9, 0)
			for i, sg in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				p["wing" .. sg] = A(hiss * 9, side * (hiss * 26 + 2 + sin(t * 1.3 + i) * 2 + w * raised(g * 2) * 7), side * (hiss * (24 + sin(t * 7) * 6) + w * 4))
			end
			return bob, 0
		end,
		LightningBug = function(t, w, p, g)
			-- hangs in the air, is suddenly somewhere else. On the way it takes every corner a flash would take
			local calm = 1 - w
			local side = t * 0.16 % 1
			local dart = (math.clamp((side - 0.3) / 0.035, 0, 1) - math.clamp((side - 0.78) / 0.035, 0, 1)) * calm
			local corner = math.asin(0.97 * sin(g)) / 1.326
			local turn = math.clamp(cos(g) * 3, -1, 1) * w
			p.body = T(dart * 3.4 - 1.7 * calm + corner * 3.2 * w, sin(t * 2.1) * 0.35 + math.abs(corner) * 0.9 * w, 0) * A(-w * 15 + sin(t * 1.3) * 3, -turn * 17 + sin(t * 0.7) * 9 * calm, -turn * 13 + sin(t * 1.7) * 3)
			p.head = A(w * 11 + sin(t * 1.4) * 4, sin(t * 0.9) * 19 * calm + turn * 9, sin(t * 1.1) * 6)
			-- the bulb is heavy and always comes last
			p.bulb = A(-w * 13 + sin(t * 1.3 - 1) * 5, 0, turn * 11 + sin(t * 1.7 - 1) * 6)
			p.spark = T(sin(t * 23) * 0.12, sin(t * 19) * 0.12, sin(t * 27) * 0.12) * A(-26, 0, 0) * A(0, sin(t * 8) * 4, 0) * A(26, 0, 0)
			local beat, late = sin(t * 13), sin(t * 13 - 1.1)
			local crackle = math.max(0, sin(t * 1.9)) ^ 3 * sin(t * 15) * 7
			for i, sg in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				p["wing" .. sg] = A(0, s * (4 + beat * 5), s * (beat * 15 - 4))
				p["hind" .. sg] = A(0, s * (4 + late * 5), s * (late * 15 + 3))
				p["feel" .. sg] = A(sin(t * 1.6 + i) * 7 - w * 9, 0, s * (sin(t * 1.2 + i * 2) * 6 + crackle))
				p["armA" .. sg] = A(sin(t * 1.5 + i * 1.7) * 9 - w * 18, s * 4, 0)
				p["armB" .. sg] = A(sin(t * 1.5 + i * 1.7 + 0.9) * 10 - w * 23, 0, 0)
			end
			return sin(t * 1.6) * 0.5 + 0.3, 0
		end,
		Windbag = function(t, w, p, g)
			-- drifts like a balloon that is nearly out of the door. Every now and then some of the wind gets out
			local calm = 1 - w
			local round = t * 0.075 % 1
			local fill, blow = wave(round, 0.12, 0.5), if round > 0.4 and round < 0.82 then math.clamp(math.min(round - 0.4, 0.82 - round) * 11, 0, 1) else 0
			blow = blow * blow * (3 - 2 * blow)
			fill *= 1 - blow
			local stroke = calm * sin(t * 0.9) + w * sin(g * 2)
			local late = calm * sin(t * 0.9 - 0.9) + w * sin(g * 2 - 0.9)
			local pitch = stroke * 3 + fill * 6 - blow * 5
			local roll = sin(t * 0.7) * 3 + w * sin(g) * 3
			p.body = T(0, 0, blow * 0.9) * A(pitch, sin(t * 0.35) * 14 * calm + w * sin(g) * 4, roll)
			p.head = A(fill * 9 - blow * 8 + late * 2, sin(t * 0.5) * 15 * calm, sin(t * 0.6) * 4)
			p.puff = T(0, 0.3 - blow * 0.3, 5.6 - blow * 5.6 - math.sin(t * 3) * 0.12 * blow) * A(sin(t * 2.1) * 3 * blow, 0, 0)
			p.tail = A(-stroke * 11, sin(t * 0.8) * 5, 0)
			p.fluke = A(-late * 19, sin(t * 0.8 - 0.8) * 7, 0)
			p.finR = A(stroke * 11 - w * 6, -late * 14 - 4, -7 - stroke * 9)
			p.finL = A(stroke * 11 - w * 6, late * 14 + 4, 7 + stroke * 9)
			for i, name in { "sandFR", "sandFL", "sandBR", "sandBL" } do
				-- they hang straight down whatever the body does
				p[name] = A(-pitch * 0.9 - w * 17 + sin(t * 1.3 + i * 1.6) * 6, 0, -roll * 0.9 + sin(t * 1.1 + i * 2.1) * 5)
			end
			return 0.7 + sin(t * 0.9 - 0.4) * 0.6 * calm + fill * 0.9 - blow * 0.6 - late * 0.5 * w, 0
		end,
		RainbowsEnd = function(t, w, p, g)
			-- has it all, trusts nobody. Runs bent over the pot, stands still only to look round
			local calm = 1 - w
			local bob = legs("RainbowsEnd", TWO, w, g, p)
			local round = t * 0.085 % 1
			local right, left, count = wave(round, 0.06, 0.32) * calm, wave(round, 0.3, 0.56) * calm, wave(round, 0.62, 0.95) * calm
			local look = right - left
			p.body = T(0, sin(t * 1.6) * 0.07 * calm - count * 0.3, 0) * A(-w * 11 + sin(t * 1.6) * 1, -look * 9 + w * sweep(g) * 9, w * sin(g) * 5)
			p.chest = A(-w * 5 - count * 4 + sin(t * 1.6 - 0.4) * 1.5, -look * 13 - w * sweep(g) * 12, -w * sin(g) * 4)
			p.head = A(w * 13 - count * 19 + sin(t * 1.6 - 0.8) * 2, -look * 31 + w * sin(g * 0.5) * 12, look * 5 + count * sin(t * 3) * 6)
			for i, sg in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				local twitch = math.max(0, sin(t * (2.1 + i * 0.4) + i)) ^ 12 * calm
				p["ear" .. sg] = A(-w * 14 + sin(t * 1.4 + i) * 4 - w * sin(g * 2 - 0.7) * 5, 0, s * (twitch * 17 - w * 5))
				p["arm" .. sg] = A(sin(t * 1.6 - 0.5) * 1.5 + count * 3, s * (count * 3), 0)
			end
			p.pot = T(0, w * raised(g * 2) * 0.22, 0) * A(count * 5 + sin(t * 1.6 - 0.6) * 1.5, 0, w * sin(g - 0.4) * 4)
			p.coins = T(0, w * raised(g * 2 - 0.5) * 0.34 + count * math.abs(sin(t * 4)) * 0.2, 0) * A(0, count * sin(t * 2) * 20 + sin(t * 0.8) * 5, 0)
			local wag = sin(t * 0.9) * 3 * calm + w * sin(g - 0.6) * 4
			p.tailA = A(sin(t * 0.8) * 2.5 - w * 5, sin(t * 0.6) * 5 + w * sin(g - 0.5) * 5, wag)
			p.tailB = turned(18, sin(t * 0.8 - 0.7) * 1.2, wag * 0.35)
			p.tailC = turned(18, sin(t * 0.8 - 1.4) * 1.6, wag * 0.5)
			return bob, 0
		end,
		ColdDraft = function(t, w, p, g)
			-- a heavy horse with a light mane. The wind it is made of blows even while it stands
			local calm = 1 - w
			local bob = legs("ColdDraft", PAIRS, w, g, p)
			local round = t * 0.055 % 1
			local toss, snort = wave(round, 0.12, 0.4) * calm, wave(round, 0.55, 0.9)
			local sway = w * sin(g) * 2.4 + sin(t * 0.5) * 0.8 * calm
			p.body = T(0, sin(t * 0.9) * 0.1 * calm, 0) * A(w * sin(g * 2) * 1.4 + sin(t * 0.9) * 0.5 * calm, w * sweep(g) * 3, sway)
			-- it nods with every step, as heavy horses do
			local nod = w * sin(g * 2 + 0.5)
			p.neck = A(nod * 5 + toss * 14 - w * 3 + sin(t * 0.8) * 2 * calm, sin(t * 0.4) * 8 * calm - w * sweep(g) * 2, -sway * 0.5)
			p.head = A(-nod * 4 - toss * 9 - snort * 7 * calm + sin(t * 0.8 - 0.5) * 2, sin(t * 0.4 - 0.5) * 10 * calm + toss * sin(t * 3.2) * 7, sin(t * 0.6) * 3)
			p.jaw = A(-1 - snort * 7, 0, 0)
			local out = snort * snort * (3 - 2 * snort)
			p.breath = T(0, 1.5 - out * 1.5, 3.4 - out * 3.4) * A(sin(t * 1.7) * 4, 0, 0)
			local flick = math.max(0, sin(t * 0.9)) ^ 12
			p.earR, p.earL = A(-w * 6, 0, -flick * 15 - 2), A(-w * 6, 0, math.max(0, sin(t * 0.77 + 2)) ^ 12 * 15 + 2)
			p.fore = A(sin(t * 1.9) * 7 + nod * 5 - toss * 9, sin(t * 1.3) * 6, 0)
			for i, k in { "A", "B", "C", "D" } do
				local lag = i * 0.75
				p["mane" .. k] = A(sin(t * 1.5 - lag) * 6 + sin(t * 2.7 - lag * 2) * 2 + w * (nod * 3 - 4) - toss * 6, sin(t * 1.1 - lag) * 8 + w * sin(g - lag) * 5, sin(t * 1.3 - lag) * 3)
			end
			p.collar = A(-nod * 1.2, 0, w * sin(g - 0.4) * 1.6)
			p.bell = A(sin(t * 1.4) * 4 * calm + w * sin(g * 2 - 0.7) * 17, 0, sin(t * 1.1) * 4 + w * sin(g - 0.6) * 12)
			p.tailA = A(sin(t * 1.2) * 5 + w * (5 + nod * 3), sin(t * 0.9) * 8 + w * sin(g - 0.6) * 8, 0)
			p.tailB = A(sin(t * 1.2 - 0.9) * 8 + w * 6, sin(t * 0.9 - 0.9) * 10 + w * sin(g - 1.3) * 9, 0)
			p.flakes = T(0, sin(t * 0.7) * 1.1, 0) * A(0, t * 21 % 360, 0)
			return bob, 0
		end,
		Thunderhead = function(t, w, p, g)
			-- swims in the air on four flashes. Each of them strikes, stands for a moment and is gone again; on the way they take turns, as legs do
			local calm = 1 - w
			local swim = calm * t * 0.75 + w * g
			local yaw = calm * sin(t * 0.75) * 7 + w * sin(g) * 6
			local late, later = calm * sin(t * 0.75 - 0.9) + w * sin(g - 0.9), calm * sin(t * 0.75 - 1.8) + w * sin(g - 1.8)
			local round = t * 0.05 % 1
			local roar = if round > 0.5 and round < 0.84 then math.clamp(math.min(round - 0.5, 0.84 - round) * 9, 0, 1) else 0
			roar = roar * roar * (3 - 2 * roar) * calm
			local pitch = sin(t * 0.6) * 1.6 + roar * 4 - w * 2
			p.body = T(0, sin(t * 0.7) * 0.6, 0) * A(pitch, yaw, -late * 3)
			-- the hammer swings against the tail: it is looking for you with one eye at a time
			p.head = A(roar * 9 + sin(t * 0.6 - 0.5) * 1.5, -yaw * 1.5 + calm * sin(t * 0.43) * 5, late * 4)
			p.jaw = A(-1 - roar * (21 + sin(t * 7) * 2) - math.max(0, sin(t * 0.9)) ^ 6 * 5, 0, 0)
			p.tower = T(0, sin(t * 0.9) * 0.4, 0) * A(sin(t * 0.5) * 1.3 + w * 2, sin(t * 0.4) * 2, late * 2)
			p.tailA = A(sin(t * 0.6 - 0.8) * 2, late * 9, 0)
			p.tailB = A(sin(t * 0.6 - 1.4) * 3, later * 15, later * 4)
			p.finR, p.finL = A(sin(t * 0.8) * 3 - roar * 5, 0, sin(t * 0.8) * 5 + roar * 9 + late * 5), A(sin(t * 0.8) * 3 - roar * 5, 0, -sin(t * 0.8) * 5 - roar * 9 + late * 5)
			p.tipR, p.tipL = A(0, 0, sin(t * 0.8 - 0.9) * 8 + roar * 6 + later * 5), A(0, 0, -sin(t * 0.8 - 0.9) * 8 - roar * 6 + later * 5)
			p.gauge = A(sin(t * 1.3) * 7 - roar * 9 - w * 9, sin(t * 0.7) * 10, sin(t * 1.1) * 7 - yaw * 0.8)
			local fall = t * 1.1 % 1
			p.rainA, p.rainB = T(0, -(if fall < 0.85 then fall / 0.85 else (1 - fall) / 0.15) * 3.4, 0), T(0, -(1 - (if fall < 0.85 then fall / 0.85 else (1 - fall) / 0.15)) * 3.4, 0)
			for i, k in { "A", "B", "C", "D" } do
				-- 0 = it touches the ground, 1 = drawn up into the cloud
				local own = (t * (0.31 + i * 0.045) + i * 0.37) % 1
				local stand = math.clamp((own - 0.48) / 0.05, 0, 1) - math.clamp((own - 0.95) / 0.04, 0, 1)
				local pace = (g / (2 * math.pi) + (if i == 1 or i == 4 then 0 else 0.5)) % 1
				local step = math.clamp((pace - 0.55) / 0.05, 0, 1) - math.clamp((pace - 0.95) / 0.05, 0, 1)
				local hidden = stand * calm + step * w
				-- while it stands on the ground it stays behind, as a foot does
				local back = math.clamp(pace / 0.6, 0, 1) * 2 - 1
				p["bolt" .. k] = T(sin(t * 27 + i) * 0.12, hidden * 21, back * 9 * w * (1 - hidden)) * A(sin(t * 1.7 + i) * 1.5, 0, sin(t * 1.4 + i * 2) * 2)
			end
			return 0.5 + sin(swim * 2) * 0.5, 0
		end,
		SnailMail = function(t, w, p, g)
			-- first the head goes, then the rest of it follows, then one more stamp comes off the roll
			local calm = 1 - w
			local reach = w * sin(g)
			p.foot = T(0, 0, -w * sin(g - 0.7) * 0.4) * A(sin(t * 0.8) * 0.6 * calm + w * sin(g - 0.9) * 1.6, w * sin(g * 0.5) * 3, 0)
			local round = t * 0.07 % 1
			local shy = wave(round, 0.34, 0.5) * calm
			p.neck = A(-reach * 9 + sin(t * 0.8) * 3 * calm + shy * 9, sin(t * 0.45) * 11 * calm + w * sin(g * 0.5) * 6, 0)
			p.head = A(reach * 8 - sin(t * 0.8 - 0.6) * 3 * calm - shy * 5, sin(t * 0.45 - 0.5) * 12 * calm, sin(t * 0.6) * 4)
			p.stalkR = T(-shy * 0.5, -shy * 2.2, shy * 0.5) * A(sin(t * 1.1) * 7 + reach * 6, 0, sin(t * 0.7) * 7 - 2)
			p.stalkL = T(shy * 0.5, -shy * 2.2, shy * 0.5) * A(sin(t * 0.9 + 1.4) * 7 + reach * 6, 0, sin(t * 0.8 + 2) * 7 + 2)
			p.roll = T(0, math.abs(sin(g)) * w * 0.12, 0) * A(w * sin(g - 0.5) * 3 + sin(t * 0.7) * 0.8 * calm, 0, w * sin(g * 0.5) * 2)
			p.trailA = A(0, sin(t * 0.5) * 3 * calm - w * sin(g * 0.5 - 0.8) * 8, 0)
			p.trailB = A(1 + sin(t * 0.9) * 2, sin(t * 0.5 - 0.8) * 5 * calm - w * sin(g * 0.5 - 1.7) * 13, 0)
			return 0, 0
		end,
		PostScript = function(t, w, p, g)
			-- the big one takes one step, the small one takes two. Now and then the lantern goes up: is this the street?
			local calm = 1 - w
			local bob = legs("PostScript", TWO, w, g, p)
			local round = t * 0.075 % 1
			local search, happy = wave(round, 0.12, 0.42) * calm, wave(round, 0.55, 0.85) * calm
			p.dear = T(0, sin(t * 1.1) * 0.06 * calm, 0) * A(w * sin(g * 2) * 1.6 - search * 2, w * sin(g) * 6 + search * 7 - happy * 5, w * sin(g) * 4 + sin(t * 0.8) * 1.2 * calm - happy * 3)
			p.eyes = T(-search * 0.4 + happy * 0.42 + sin(t * 0.5) * 0.12 * calm, search * 0.12 - happy * 0.3, 0)
			p.armR = A(w * sin(g * 2) * 3, 0, w * sin(g) * -3 + happy * 4)
			local up = search * 24 + w * 4
			p.armL = A(w * sin(g) * 7, 0, -up)
			p.lamp = A(sin(t * 1.3) * 4 * calm - w * sin(g - 0.7) * 13, sin(t * 0.7) * 8, up + sin(t * 0.9) * 4 * calm + w * sin(g * 2 - 0.8) * 8)
			local double = g * 2
			local jump = math.abs(sin(t * 3.2)) * happy
			p.toeR = T(0, raised(double) * 0.55 * w + jump * 0.9, 0) * A(sweep(double) * 26 * w, 0, 0)
			p.toeL = T(0, raised(double + math.pi) * 0.55 * w + jump * 0.9, 0) * A(sweep(double + math.pi) * 26 * w, 0, 0)
			p.tiny = T(0, jump * 1.2 + math.abs(sin(double)) * w * 0.3, 0) * A(-happy * 5, w * sin(double) * 5 - search * 8, sin(t * 1.0 + 1) * 2 * calm + w * sin(double) * 6)
			p.look = T(-happy * 0.26 - search * 0.1, happy * 0.16, 0)
			p.hand = A(0, 0, -jump * 8 - w * sin(double) * 4)
			p.wave = A(w * sin(double) * 20, 0, happy * (50 + sin(t * 4.4) * 12) + sin(t * 1.1) * 4)
			return bob, 0
		end,
		SealApproval = function(t, w, p, g)
			-- the letter is a sledge: reach, pull, slide. Standing it throws the hand stamp up, catches it, nods. Approved
			local calm = 1 - w
			local pull = sweep(g)
			local reach = raised(g)
			local surge = -w * sin(g - 0.6) * 0.9
			local round = t * 0.085 % 1
			local toss = wave(round, 0.2, 0.4) * calm
			local nod = (wave(round, 0.5, 0.6) + wave(round, 0.61, 0.71)) * calm
			p.pool = T(0, 0.05 + w * 0.12, surge) * A(w * sin(g) * 0.8, w * sin(g * 0.5) * 4, 0)
			p.body = T(0, w * reach * 0.12, surge) * A(w * sin(g) * 2, w * sin(g * 0.5) * 4, 0)
			local lean = w * sin(g - 0.4) * 8 + sin(t * 0.9) * 2 * calm - toss * 5
			p.chest = A(lean, sin(t * 0.5) * 9 * calm, sin(t * 0.7) * 2.5 * calm + w * sin(g * 0.5) * 5)
			p.head = A(-lean * 0.8 - nod * 15 + toss * 11, sin(t * 0.5 - 0.5) * 12 * calm * (1 - toss), sin(t * 1.1) * 5 * calm - w * sin(g * 0.5) * 5)
			p.sig = T(0, toss * 6.4, 0) * A(nod * 7 + sin(t * 1.4) * 4 - w * sin(g - 0.9) * 5, toss * 40, sin(t * 1.1 - 0.7) * -8 * calm + toss * 26 + w * sin(g * 0.5 - 0.7) * 7)
			local brow = math.max(0, sin(t * 0.8)) ^ 3
			p.browR, p.browL = T(0, brow * 0.25 + nod * 0.2, 0) * A(0, 0, brow * 7), T(0, nod * 0.3, 0) * A(0, 0, -nod * 8)
			-- the tips point forward, so on the way back they would go through the letter
			local lift = (reach * 1.1 + math.max(0, -pull)) * w
			p.flipR = T(0, lift, surge) * A(pull * 21 * w - sin(t * 0.9) * 1.5 * calm, w * reach * 9, w * reach * 6)
			p.flipL = T(0, lift, surge) * A(pull * 21 * w - sin(t * 0.9) * 1.5 * calm, -w * reach * 9, -w * reach * 6)
			p.tailA = A(-w * reach * 5 + sin(t * 0.8) * 2 * calm, sin(t * 0.7) * 7 * calm + w * sin(g * 0.5 - 0.9) * 9, 0)
			p.tailB = A(6 + sin(t * 0.8 - 0.7) * 4 - w * reach * 8, sin(t * 0.7 - 0.7) * 10 * calm + w * sin(g * 0.5 - 1.6) * 12, 0)
			local clap = (toss + nod) * sin(t * 4) * 16
			p.finR, p.finL = A(0, clap + 6 + sin(t * 1.2) * 6, 0), A(0, -clap - 6 - sin(t * 1.2) * 6, 0)
			return 0, 0
		end,
		OverdueBill = function(t, w, p, g)
			-- too much mail for one bird: every beat of the wings lifts it, and the bag follows a moment later
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 2.4 - late) + w * sin(g * 2 - late)
			end
			local stroke, tip = beat(0), beat(0.9)
			local round = t * 0.08 % 1
			local gulp = (wave(round, 0.3, 0.4) + wave(round, 0.41, 0.51)) * calm
			local turn = sin(t * 0.36) * 33 * calm
			p.body = A(-w * 9 + beat(1.6) * 2, turn, sin(t * 0.36 - 0.6) * 6 * calm)
			p.neck = A(beat(2.0) * 4 + w * 7 - gulp * 9, -turn * 0.25, 0)
			p.head = A(-beat(2.4) * 3 + gulp * 15 + sin(t * 0.6) * 3, -turn * 0.2 + sin(t * 0.5) * 6 * calm, sin(t * 0.7) * 5 * calm)
			p.bag = A(beat(2.9) * 4 + 1 + gulp * 7, 0, beat(3.2) * 2)
			p.mailA = T(0, gulp * 0.7, 0) * A(beat(3.3) * 4, 0, sin(t * 1.9) * 4)
			p.mailB = T(0, gulp * 0.5, 0) * A(beat(3.6) * 4, 0, sin(t * 1.6 + 1) * 4)
			p.mailC = T(0, gulp * 0.4, 0) * A(beat(3.9) * 4, 0, sin(t * 1.7 + 2) * 4)
			p.wingR, p.wingL = A(stroke * 7, stroke * -8, 2 + stroke * 21), A(stroke * 7, stroke * 8, -2 - stroke * 21)
			p.tipR, p.tipL = A(tip * 5, tip * -8, tip * 23 - 2), A(tip * 5, tip * 8, 2 - tip * 23)
			p.tail = A(beat(1.2) * 8, 0, sin(t * 0.8) * 5)
			p.footR, p.footL = A(beat(2.2) * 8 + w * 16, 0, 0), A(beat(2.7) * 8 + w * 16, 0, 0)
			return -beat(0.9) * 0.9 + 0.3, 0
		end,
		GuessWho = function(t, w, p, g)
			-- stands perfectly still, as a parcel does. Then it has to chew after all
			local calm = 1 - w
			local bob = legs("GuessWho", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			-- how much it forgets to be a parcel
			local slip = math.clamp(math.min(round - 0.3, 0.94 - round) * 9, 0, 1) * calm
			local peek = math.tanh(sin(t * 0.7) * 3) * slip
			p.body = T(0, sin(t * 0.8) * 0.07 * calm, 0) * A(w * sin(g * 2) * 1.1, w * sin(g) * 1.6, w * sin(g) * 2)
			p.neck = A(w * (sin(g * 2 - 0.5) * 3 - 3) + sin(t * 0.8) * 0.8 * calm, peek * 13, 0)
			p.head = A(w * sin(g * 2 - 1.1) * 4 - slip * 4 + sin(t * 0.8 - 0.5), peek * 15 + w * sin(g) * 3, peek * 4 - w * sin(g - 0.5) * 2)
			local chew = t * 3.4
			local munch = math.max(slip, w * 0.6)
			p.lip = T(cos(chew) * 0.2 * munch, 0, 0) * A(-(1 + sin(chew)) * 7 * munch, cos(chew) * 5 * munch, 0)
			local flick = math.max(0, sin(t * 1.9)) ^ 10
			p.earR, p.earL = A(0, 0, flick * 18 * math.max(slip, w)), A(0, 0, -(math.max(0, sin(t * 1.5 + 2)) ^ 10) * 18 * math.max(slip, w))
			p.antR, p.antL = A(0, 0, w * sin(g * 2 - 1.4) * 1.5), A(0, 0, -w * sin(g * 2 - 1.4) * 1.5)
			p.label = A(sin(t * 1.2) * 5 - w * sin(g * 2 - 1.8) * 12, sin(t * 0.8) * 14, -peek * 6 + sin(t * 0.9) * 4)
			p.bow = A(w * sin(g * 2 - 0.8) * 8 + sin(t * 0.9) * 1.5, 0, w * sin(g - 0.6) * 5)
			p.tail = A(0, sin(t * 5) * 20 * slip * math.max(0, sin(t * 0.9)) + w * sin(g * 2) * 12, 0)
			return bob, 0
		end,
		ReturnSender = function(t, w, p, g)
			-- hangs in the air like something written on it. Now and then it folds both wings round you, as one folds a letter
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 1.25 - late) + w * sin(g * 2 - late)
			end
			local round = t * 0.045 % 1
			local close = math.clamp(math.min(round - 0.3, 0.58 - round) * 9, 0, 1) * calm
			close = close * close * (3 - 2 * close)
			local seek = wave(round, 0.66, 0.92) * calm
			p.thorax = T(0, 0, w * -1.5) * A(-w * 9 + sin(t * 0.6) * 1.6 - close * 4 + seek * 3, sin(t * 0.3) * 8 * calm * (1 - close), sin(t * 0.45) * 2.2 * calm + w * sin(g) * 3)
			local fore, hind = beat(0) * 11 * (1 - close * 0.6) + close * 25 + 2, beat(0.7) * 9 * (1 - close * 0.6) + close * 20 + 1
			p.foreR, p.foreL = A(beat(0.4) * 2, fore, beat(0.2) * 3 + close * 3), A(beat(0.4) * 2, -fore, -beat(0.2) * 3 - close * 3)
			p.hindR, p.hindL = A(0, hind, beat(1.0) * 3 - close * 3), A(0, -hind, -beat(1.0) * 3 + close * 3)
			for i, name in { "trainA", "trainB" } do
				local late = 0.9 + i * 0.8
				p[name .. "R"] = A(beat(late) * 6 + w * 13, sin(t * 0.7 - i) * 8, sin(t * 0.9 - late) * 6)
				p[name .. "L"] = A(beat(late + 0.3) * 6 + w * 13, sin(t * 0.7 - i + 2) * 8, sin(t * 0.9 - late + 1.4) * 6)
			end
			p.head = A(sin(t * 0.6 - 0.5) * 3 - close * 9 + seek * 6 + w * 6, sin(t * 0.37) * 13 * calm * (1 - close), sin(t * 0.5) * 5 * calm + seek * 6)
			p.quillR = A(sin(t * 1.1) * 4 - close * 7 + beat(1.4) * 3 + w * 8, 0, sin(t * 0.8) * 4 + close * 4)
			p.quillL = A(sin(t * 1.0 + 1) * 4 - close * 7 + beat(1.7) * 3 + w * 8, 0, -sin(t * 0.7 + 1) * 4 - close * 4)
			p.abdA = A(sin(t * 0.7) * 3 + beat(0.6) * 2 + w * 6, sin(t * 0.5) * 3, 0)
			p.abdB = A(sin(t * 0.7 - 0.7) * 4 + beat(1.1) * 3 + w * 7, sin(t * 0.5 - 0.6) * 4, 0)
			p.abdC = A(sin(t * 0.7 - 1.4) * 5 + beat(1.6) * 4 + w * 6, sin(t * 0.5 - 1.2) * 5, 0)
			-- the light goes first
			p.lamp = T(0, seek * 1.6, -seek * 1.4) * A(sin(t * 0.8) * 4 - beat(1.8) * 3 + w * 9, sin(t * 0.4) * 14, sin(t * 0.65) * 5 * calm - w * sin(g - 0.8) * 5)
			p.gripAR, p.gripAL = A(sin(t * 0.8) * 1.5 + seek * 4, 0, 0), A(sin(t * 0.8) * 1.5 + seek * 4, 0, 0)
			p.gripBR, p.gripBL = A(sin(t * 0.8 - 0.4) * 2 + seek * 4, sin(t * 0.65) * 3, 0), A(sin(t * 0.8 - 0.4) * 2 + seek * 4, sin(t * 0.65) * 3, 0)
			return -beat(0.8) * 1.3 + sin(t * 0.5) * 0.6 + 1.2, 0
		end,
		WildHaggis = function(t, w, p, g)
			-- trots round a hill that isn't there. Standing on the flat it has to think about which way is up
			local calm = 1 - w
			local bob = legs("WildHaggis", PAIRS, w, g, p)
			local round = t * 0.08 % 1
			local shake, sniff = wave(round, 0.08, 0.32) * calm, wave(round, 0.45, 0.85) * calm
			local roll = sin(t * 0.8) * 3 * calm + w * (sin(g) * 4 - 4)
			p.body = T(0, sin(t * 1.7) * 0.07 * calm + w * raised(g * 2) * 0.2, 0) * A(w * sin(g * 2) * 3, shake * sin(t * 8) * 7 + w * sweep(g) * 4, roll)
			p.face = A(sniff * (sin(t * 5) * 3 - 6) + sin(t * 1.4) * 3 - w * 3, sin(t * 0.6) * 15 * calm * (1 - shake) - shake * sin(t * 8 - 0.7) * 8, -roll * 0.6 + sin(t * 0.9) * 4 * calm)
			p.tuft = A(sin(t * 1.8) * 6 - w * (9 + sin(g * 2 - 0.8) * 9), 0, shake * sin(t * 8 - 1) * 16 + w * sin(g - 0.7) * 8)
			p.tail = A(sin(t * 1.5) * 5 + w * sin(g * 2 - 0.9) * 8, sin(t * 2.6) * 9 * calm + shake * sin(t * 8 - 1.4) * 12 + w * sin(g - 0.8) * 9, 0)
			local flick = math.max(0, sin(t * 1.3)) ^ 12 * 24
			p.earR = A(0, w * 8, sin(t * 1.1) * 5 + flick + w * sin(g * 2 - 0.6) * 12 + shake * sin(t * 8 - 1) * 12)
			p.earL = A(0, -w * 8, -sin(t * 1.1 + 1) * 5 - w * sin(g * 2 - 0.6) * 12 + shake * sin(t * 8 - 1) * 12)
			return bob, 0
		end,
		WoollyJumper = function(t, w, p, g)
			-- all four feet at once, straight up, and not a word about it. Now and then also without going anywhere
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.WoollyJumper.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local round = t * 0.1 % 1
			local jump = (wave(round, 0.16, 0.3) + wave(round, 0.3, 0.44) + wave(round, 0.74, 0.88)) * calm
			local up = air + jump
			local chew = calm * (1 - jump)
			p.body = T(0, 0, slide) * A(push * 13 * air, jump * sin(t * 2.2) * 13, jump * sin(t * 1.7) * 5)
			p.neck = A(-push * 7 * w + sin(t * 1.2) * 2 * calm, 0, 0)
			p.head = A(-push * 6 * air + up * 5 + sin(t * 1.2 - 0.5) * 3 * calm, sin(t * 0.55) * 24 * chew, sin(t * 0.8) * 5 * chew)
			p.fleece = T(0, push * 0.14 - jump * 0.1, 0) * A(push * 5 + sin(t * 1.3) * 1.5, 0, sin(t * 1.0) * 2)
			p.tail = A(up * 26, sin(t * 6) * 9 * calm, 0)
			for i, sg in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				p["ear" .. sg] = A(0, 0, s * (up * 25 - push * 9 + sin(t * 1.1 + i) * 4 + math.max(0, sin(t * 1.7 + i * 2)) ^ 10 * 18 * calm))
				p["legF" .. sg], p["shinF" .. sg] = A(up * 34, 0, 0), A(-up * 62, 0, 0)
				p["legB" .. sg], p["shinB" .. sg] = A(up * 26, 0, 0), A(-up * 48, 0, 0)
			end
			return air * 5 + jump * 3.4, 0
		end,
		ItsyPiper = function(t, w, p, g)
			-- plays while it walks. Eight legs leave two hands free
			crawl("ItsyPiper", EIGHT, w, g, p)
			local calm = 1 - w
			local beat = sin(t * 3.2)
			local round = t * 0.06 % 1
			local lift = if round < 0.62 then math.clamp(math.min(round, 0.62 - round) * 9, 0, 1) else 0
			local play = math.max(w * 0.8, lift)
			p.body = T(0, sin(t * 1.1) * 0.2 * calm + w * sin(g * 2) * 0.16, 0) * A(sin(t * 0.8) * 2 * calm + w * sin(g * 2) * 1.6, w * sin(g) * 3, sin(t * 0.7) * 2 * calm + w * sin(g) * 2.6)
			p.head = A(play * (4 + math.max(0, beat) * 3) - 3, sin(t * 0.5) * 14 * calm * (1 - play * 0.7), sin(t * 0.8) * 5 * play)
			-- the elbow squeezes the bag, the drones answer
			p.bag = T(0, sin(t * 1.6) * 0.12, 0) * A(play * sin(t * 1.6) * 4 + w * sin(g * 2 - 0.6) * 2.5 + sin(t * 0.9) * 1.5, sin(t * 0.6) * 4 * calm - w * sin(g - 0.5) * 4, sin(t * 0.8 - 0.6) * 3 + w * sin(g - 0.5) * 3)
			p.chanter = A(play * sin(t * 1.6 - 0.5) * 4, sin(t * 0.8) * 3, 0)
			p.palpR = A(play * math.max(0, sin(t * 6.1)) * 8 + sin(t * 1.3) * 2, play * sin(t * 4.3) * 4, 0)
			p.palpL = A(play * math.max(0, sin(t * 5.3 + 2)) * 8 + sin(t * 1.3 + 1) * 2, -play * sin(t * 4.7 + 1) * 4, 0)
			local gnash = math.max(0, sin(t * 0.9)) ^ 6 * 9
			p.fangR, p.fangL = A(-gnash, 0, gnash), A(-gnash, 0, -gnash)
			-- one foot keeps the time
			p.legAR = p.legAR * A(0, 0, math.max(0, beat) ^ 2 * 7 * lift * calm)
			return 0, 0
		end,
		Moohair = function(t, w, p, g)
			-- a hill that has decided to move. The wool arrives a little later than the cow
			local calm = 1 - w
			local bob = legs("Moohair", PAIRS, w, g, p)
			local round = t * 0.045 % 1
			local graze, toss = wave(round, 0.08, 0.5) * calm, wave(round, 0.6, 0.8) * calm
			local sway = w * sin(g) * 3.5 + sin(t * 0.6) * 0.7 * calm
			p.body = T(0, sin(t * 0.9) * 0.1 * calm, 0) * A(w * sin(g * 2) * 1.2, w * sweep(g) * 3, sway)
			p.head = A(-graze * 17 + toss * 13 + w * (sin(g * 2) * 3 - 3) + sin(t * 0.7) * 1.5, sin(t * 0.38) * 9 * calm - w * sweep(g) * 3, -sway * 0.7 + toss * sin(t * 2.6) * 7)
			local chew = 1 - toss
			p.jaw = A(-3 - (0.5 + 0.5 * sin(t * 2.8)) * 5 * chew - toss * 11, sin(t * 1.4) * 7 * chew, 0)
			p.fringe = A(sin(t * 1.3) * 3 + toss * 13 - graze * 4 + w * sin(g * 2 - 0.8) * 6, 0, toss * sin(t * 2.6 - 0.8) * 9 - w * sin(g - 0.7) * 4 + sin(t * 0.9) * 2)
			p.pomR, p.pomL = A(sin(t * 1.9) * 7, 0, sin(t * 1.5) * 8 + w * sin(g - 1) * 14), A(sin(t * 1.9 + 1) * 7, 0, sin(t * 1.5 + 0.7) * 8 + w * sin(g - 1) * 14)
			for i, sg in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				p["ear" .. sg] = A(0, 0, s * (sin(t * 1.0 + i) * 5 + math.max(0, sin(t * 0.83 + i * 2)) ^ 12 * 22) - w * sin(g - 0.5) * 5)
				for k, name in { "A", "B", "C" } do
					local lag = 0.5 + k * 0.55
					-- never inwards by much: under the wool there is a cow
					p["hair" .. name .. sg] = A(w * sin(g * 2 - lag) * (1.5 + k) + sin(t * 0.9 - lag) * (0.7 + k * 0.5), 0, s * (1 + k * 0.9) + w * -sin(g - lag) * (1.2 + k * 1.5) + sin(t * 1.1 - lag + i) * (0.6 + k * 0.5))
				end
			end
			p.bib = A(sin(t * 1.0) * 1.6 + w * (3 + sin(g * 2 - 0.9) * 5), 0, -w * sin(g - 0.8) * 5 + sin(t * 0.8) * 1.5)
			p.rump = A(sin(t * 1.0 + 1) * 1.6 + w * (sin(g * 2 - 0.9) * 4 - 2), 0, -w * sin(g - 0.8) * 5 + sin(t * 0.8 + 1) * 1.5)
			p.tail = A(sin(t * 0.9) * 5 - 3, 0, sin(t * 1.6) * 17 * calm + w * sin(g - 0.6) * 11)
			return bob, 0
		end,
		PlaidEagle = function(t, w, p, g)
			-- stands on the wind. When it gets cold up there it pulls its plaid round itself
			local calm = 1 - w
			local round = t * 0.05 % 1
			local wrap = if round > 0.5 and round < 0.86 then math.clamp(math.min(round - 0.5, 0.86 - round) * 7, 0, 1) else 0
			wrap = wrap * wrap * (3 - 2 * wrap) * calm
			local open = 1 - wrap
			local beat, late, last = sin(t * 2.3), sin(t * 2.3 - 0.8), sin(t * 2.3 - 1.6)
			local bank = sin(t * 0.6) * 5 * calm + w * sin(g) * 6
			p.body = T(sin(t * 0.6) * 0.8 * calm, 0, 0) * A(-w * 17 - beat * 1.5 * open - wrap * 5, sin(t * 0.4) * 7 * calm, -bank)
			p.head = A(w * 14 + beat * 1.5 * open + sin(t * 0.7) * 3 - wrap * 6, sin(t * 0.47) * 21 * calm, bank * 0.8 + sin(t * 0.9) * 3)
			p.jaw = A(-1 - math.max(0, sin(t * 0.8)) ^ 8 * 17, 0, 0)
			for i, sg in { "R", "L" } do
				local s = if i == 1 then 1 else -1
				p["wing" .. sg] = A(late * 3, s * (wrap * 27 - w * 6 - beat * 3 * open), s * (beat * (11 + w * 4) * open - wrap * 15 + 2))
				p["tip" .. sg] = A(last * 4, s * (wrap * 47 - w * 8), s * (late * (13 + w * 4) * open - wrap * 9 + sin(t * 5.1 + i) * 1.2))
				p["talon" .. sg] = A(-w * 31 + sin(t * 1.1 + i) * 5, 0, s * 2)
				p["claw" .. sg] = A(-w * 19 + sin(t * 1.1 + i - 0.7) * 7 - beat * 2, 0, 0)
			end
			p.kilt = A(w * 11 - late * 5 + sin(t * 1.4) * 3, 0, -bank * 1.5 + sin(t * 0.9) * 4)
			return -beat * 0.8 * open + sin(t * 0.5) * 0.7 + 0.8, 0
		end,
		LochMess = function(t, w, p, g)
			-- waves. Nobody is quite sure whether it means hello. On the way the humps go under and come up again, one after the other
			local calm = 1 - w
			local round = t * 0.045 % 1
			local roar = if round > 0.52 and round < 0.84 then math.clamp(math.min(round - 0.52, 0.84 - round) * 8, 0, 1) else 0
			roar = roar * roar * (3 - 2 * roar) * calm
			local hello = if round < 0.44 then math.clamp(math.min(round, 0.44 - round) * 8, 0, 1) else 0
			hello = hello * hello * (3 - 2 * hello) * calm
			-- a wave that runs back along it: how far along, in radians
			local function swim(lag: number): number
				return calm * sin(t * 0.8 - lag) + w * sin(g - lag)
			end
			local sway, late, later = calm * sin(t * 0.55) + w * sin(g), calm * sin(t * 0.55 - 0.8) + w * sin(g - 0.8), calm * sin(t * 0.55 - 1.6) + w * sin(g - 1.6)
			p.pool = T(0, sin(t * 0.9) * 0.18, 0) * A(0, sin(t * 0.3) * 5, 0)
			p.body = T(0, sin(t * 0.7) * 0.4, 0) * A(roar * 2 + sin(t * 0.7) * 0.6, sway * 2, sway * 1.2)
			p.neckA = A(sin(t * 0.6) * 1.5 + roar * 5 - w * 3, sway * 5, -sway * 4)
			p.neckB = A(sin(t * 0.6 - 0.6) * 2 + roar * 5 - w * 3, late * 6, late * 4)
			p.neckC = A(sin(t * 0.6 - 1.2) * 2.5 - roar * 7 + w * 2, late * 5 - sway * 2, later * 4)
			p.head = A(sin(t * 0.6 - 1.8) * 2 - roar * 7 + w * 4 - hello * 3, -late * 6 + sin(t * 0.37) * 8 * calm * (1 - roar), hello * sin(t * 1.3) * 7 - later * 3)
			p.jaw = A(-1 - roar * (19 + sin(t * 6) * 2) - math.max(0, sin(t * 0.8)) ^ 6 * 5 - hello * 5, 0, 0)
			-- the needles rattle when it is cross
			local rattle = roar * sin(t * 13) * 2.2
			p.crestA = A(roar * 5 + sin(t * 0.9) * 1.5, 0, rattle)
			p.crestB = A(roar * 6 + sin(t * 0.9 - 0.5) * 1.5, 0, -rattle)
			p.crestC = A(roar * 7 + sin(t * 0.9 - 1) * 1.5, 0, rattle)
			p.horns = A(sin(t * 1.4) * 4 - w * sin(g * 2) * 4, 0, sin(t * 1.1) * 4 + later * 3)
			local wag = sin(t * 2.4)
			p.flipR = A(sin(t * 0.8) * 2 - roar * 12, roar * 9, hello * 7 + sin(t * 0.7) * 2 - roar * 11 + w * sin(g) * 5)
			p.mittR = A(sin(t * 0.8 - 0.7) * 3 - roar * 17 + w * sin(g - 0.6) * 6, 0, hello * wag * 15 - roar * 7 + sin(t * 0.7 - 0.7) * 3)
			local pull = w * raised(g)
			p.flipL = T(0, pull * 3.5, -w * sweep(g) * 5) * A(pull * 5, sin(t * 0.5) * 1.5 * calm, -pull * 4)
			p.mittL = A(math.max(0, sin(t * 1.1)) ^ 3 * 5 * calm + pull * 13, 0, 0)
			p.humpR = T(0, swim(0) * (0.7 + w * 2.6) - w * 2.6 - 0.7, 0) * A(0, 0, swim(0.6) * 1.5)
			p.humpL = T(0, swim(1.9) * (0.7 + w * 2.6) - w * 2.6 - 0.7, 0) * A(0, 0, swim(2.5) * 1.5)
			p.tail = A(sin(t * 0.6) * 2, 0, swim(2.8) * (4 + w * 2))
			p.tuft = A(sin(t * 1.2) * 7, sin(t * 0.9) * 6, swim(3.8) * (8 + w * 2) + sin(t * 1.7) * 4)
			return 0, 0
		end,
		HareDryer = function(t, w, p, g)
			-- one hop, one rest, and the ears arrive later. Standing it switches itself on and has to hold itself down
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local low = (w - air) * 5
			-- while the feet are down it is carried back with the ground, in the air it catches up
			local slide = (1 - HOP) / 2 * (gait.HareDryer.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP))
			local round = t * 0.1 % 1
			local blow = math.clamp(math.min(round - 0.34, 0.8 - round) * 14, 0, 1) * calm
			local gust = math.max(blow, air * 0.8)
			local shiver = sin(t * 17) * blow
			p.body = T(0, 0, slide * w + shiver * 0.05) * A(push * 8 * air - low + blow * 5 + sin(t * 1.3) * 1.2 * calm)
			p.head = A(-push * 6 * air + low * 0.8 - blow * 3 + shiver * 0.5, sin(t * 0.55) * 20 * calm * (1 - blow), sin(t * 0.8) * 3 * calm)
			p.gust = T(shiver * 0.1, sin(t * 11) * 0.08 * gust, 5.4 * (1 - gust) - sin(t * 7) * 0.35 * blow)
			local twitchR, twitchL = math.max(0, sin(t * 2.1)) ^ 10 * calm, math.max(0, sin(t * 1.7 + 2)) ^ 10 * calm
			-- up is negative: the ears point backwards
			local ears = -push * 13 - w * 4 - blow * 15 + sin(t * 1.4) * 3 * calm
			p.earAR, p.earAL = A(ears, 0, -twitchR * 12 - blow * 3), A(ears + sin(t * 1.4 + 0.6) * 2 * calm, 0, twitchL * 12 + blow * 3)
			p.earBR, p.earBL = A(-push * 17 - w * 5 - blow * 11 + shiver * 3 + sin(t * 1.4 - 0.7) * 4 * calm), A(-push * 17 - w * 5 - blow * 11 - shiver * 3 + sin(t * 1.4 - 0.3) * 4 * calm)
			p.armR, p.armL = A(push * 10 + blow * 16 + sin(t * 1.6) * 5 * calm), A(push * 10 + blow * 16 - sin(t * 1.6) * 5 * calm)
			local leg, foot = -(push + 0.35) * 15 * air, -(push + 0.4) * 13 * air
			p.legR, p.legL = A(leg + low - blow * 5), A(leg + low - blow * 5)
			p.footR, p.footL = A(foot), A(foot)
			p.cordA = A(-push * 7 + sin(t * 1.1) * 4 * calm, sin(t * 0.9) * 7 * calm, 0)
			p.cordB = A(-push * 14 + w * 5 + sin(t * 1.1 - 0.8) * 7 * calm + shiver * 2, sin(t * 0.9 - 0.7) * 9 * calm, sin(t * 0.7) * 5)
			return air * 2.3, 0
		end,
		TapDancer = function(t, w, p, g)
			-- toe, heel, toe, heel. The drip keeps time, and at the end of the number both arms go up
			local calm = 1 - w
			local bob = legs("TapDancer", TWO, w, g, p)
			local beat = t * 4.4
			local round = t * 0.07 % 1
			local finale = wave(round, 0.62, 0.9) * calm
			local dance = calm * (1 - finale)
			local right, left = math.max(0, sin(beat)) ^ 2 * dance, math.max(0, -sin(beat)) ^ 2 * dance
			p.legR = (p.legR or CFrame.identity) * T(0, right * 0.3, 0) * A(right * 24, 0, 0)
			p.shinR = (p.shinR or CFrame.identity) * A(-right * 27, 0, 0)
			p.legL = (p.legL or CFrame.identity) * T(0, left * 0.3, 0) * A(left * 24, 0, 0)
			p.shinL = (p.shinL or CFrame.identity) * A(-left * 27, 0, 0)
			p.body = T(sin(beat) * -0.22 * dance, math.abs(cos(beat)) * -0.12 * dance, 0) * A(w * -4 + finale * 6, w * sin(g) * 7 + sin(t * 0.6) * 12 * calm, sin(beat) * 4 * dance + w * sin(g) * 3)
			p.neck = A(-finale * 4 + w * 3, 0, -sin(beat - 0.5) * 5 * dance - w * sin(g - 0.4) * 4)
			p.head = A(sin(beat * 2 - 0.6) * 3 * dance + finale * 14 - w * sin(g * 2) * 3, sin(t * 0.6 - 0.5) * 14 * calm, -sin(beat - 1) * 5 * dance)
			-- the drop gathers in the spout, lets go and has reached the ground before the next one shows
			local fall = t * 0.7 % 1
			p.drip = if fall < 0.5 then T(0, 1.25 * (1 - math.min(1, fall * 2.6)), 0) else T(0, -((fall - 0.5) * 2) ^ 2 * 10.6, 0)
			local swing = sin(beat - 0.4) * dance
			p.armR = A(w * sin(g) * -20, 0, swing * 11 + finale * 26 + sin(t * 1.2) * 2)
			p.armL = A(w * sin(g) * 20, 0, swing * 11 - finale * 26 - sin(t * 1.2) * 2)
			p.handR = A(swing * 8 - w * sin(g - 0.5) * 12, 0, swing * 14 + finale * 16)
			p.handL = A(-swing * 8 + w * sin(g - 0.5) * 12, 0, swing * 14 - finale * 16)
			return bob, 0
		end,
		CombJelly = function(t, w, p, g)
			-- draws all its combs together, lets go, and that is one stroke. Between two strokes it only hangs there and is beautiful
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 1.5 - late) + w * sin(g * 2 - late)
			end
			p.cap = A(-w * 11 + sin(t * 0.7) * 3 * calm, sin(t * 0.3) * 24 * calm, sin(t * 0.55) * 4 * calm + w * sin(g) * 3)
			p.frill = T(0, beat(0.5) * 0.28, 0) * A(sin(t * 0.9) * 1.5, beat(0.2) * 3, 0)
			for i, name in { "A", "B", "C", "D", "E", "F" } do
				local angle = 60 * i - 30
				local late = 0.5 + i % 2 * 0.35
				-- behind they trail, in front they keep out of its way
				local trail = -cos(math.rad(angle)) * w * 11
				p["comb" .. name] = outward(angle, 7 + beat(late) * 10 + trail) * A(0, sin(t * 0.8 + i * 1.3) * 14, 0)
				p["tine" .. name] = outward(angle, beat(late + 0.9) * 14 - 3 + trail * 0.8) * A(0, sin(t * 0.8 + i * 1.3 - 0.8) * 17, 0)
			end
			for i, name in { "curlA", "curlB", "curlC" } do
				p[name] = A(sin(t * 1.0 + i * 2) * 5 - w * 13, sin(t * 0.7 + i) * 30, sin(t * 0.9 + i * 1.6) * 5)
			end
			p.bow = A(beat(0.7) * 5, 0, sin(t * 0.9) * 3)
			return -beat(1.1) * 0.75 + sin(t * 0.45) * 0.4 + 0.5, 0
		end,
		TerryDactyl = function(t, w, p, g)
			-- slow wings, as heavy as wet towels are. Its head is a peg: clack, clack
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 2.0 - late) + w * sin(g * 2 - late)
			end
			local round = t * 0.09 % 1
			local clack = (wave(round, 0.2, 0.3) + wave(round, 0.31, 0.41) + wave(round, 0.7, 0.86) * 1.3) * calm
			local stroke, tip = beat(0), beat(0.9)
			local bank = sin(t * 0.4) * calm
			p.body = A(-w * 8 + beat(1.6) * 2.5, bank * 26, bank * 8 + w * sin(g) * 3)
			p.neck = A(beat(2.0) * 5 + w * 6 - clack * 3, bank * 9, 0)
			p.head = A(-beat(2.4) * 4 + clack * 7 - w * 2, bank * 12 + sin(t * 0.7) * 5 * calm, sin(t * 0.6) * 7 * calm)
			p.jaw = A(-clack * 17 - w * (1 + sin(g * 2)) * 2, 0, 0)
			p.wingR, p.wingL = A(stroke * 5, stroke * -6, stroke * 18 - 1), A(stroke * 5, stroke * 6, -stroke * 18 + 1)
			p.tipR, p.tipL = A(tip * 6, tip * -5, tip * 20 - 3), A(tip * 6, tip * 5, -tip * 20 + 3)
			p.tail = A(beat(1.3) * 11 - w * 5, bank * -12, sin(t * 1.1) * 5)
			p.footR, p.footL = A(beat(2.2) * 9 - w * 22, 0, 0), A(beat(2.7) * 9 - w * 22, 0, 0)
			return -beat(0.9) * 1.1 + 0.6, 0
		end,
		MolarBear = function(t, w, p, g)
			-- every step is felt by the whole bathroom. Standing it does its duty: left, right, and once behind the gold one
			local calm = 1 - w
			local bob = legs("MolarBear", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local clean = math.clamp(math.min(round - 0.16, 0.66 - round) * 10, 0, 1) * calm
			local proud = wave(round, 0.72, 0.96) * calm
			local scrub = sin(t * 6.2) * clean
			p.body = T(0, sin(t * 0.8) * 0.09 * calm, 0) * A(w * sin(g * 2) * 1.2, w * sin(g) * 1.8, w * sin(g) * 2.4 + scrub * 0.4)
			p.neck = A(sin(t * 0.8) * 1.2 * calm + w * (sin(g * 2 - 0.5) * 3 - 5) + proud * 7, sin(t * 0.4) * 9 * calm * (1 - clean), 0)
			p.head = A(sin(t * 0.8 - 0.5) * 1.5 * calm + w * sin(g * 2 - 1) * 4 + proud * 9, sin(t * 0.4 - 0.4) * 13 * calm * (1 - clean) + w * sin(g) * 3 - scrub * 2, clean * sin(t * 0.9) * 8 - w * sin(g - 0.5) * 3)
			p.jaw = A(-clean * 4 - proud * 5 - math.abs(scrub) * 1.5, 0, 0)
			p.brush = T(scrub * 1.7, clean * 0.25, -clean * 0.2) * A(sin(t * 6.2 + 1) * clean * 3, 0, w * sin(g * 2 - 0.8) * 2.5 + sin(t * 0.7) * 1.5 * calm)
			p.paste = T(0, math.abs(sin(g)) * 0.12 * w, 0) * A(0, 0, w * sin(g - 0.7) * 1.2)
			local flick = math.max(0, sin(t * 1.7)) ^ 10
			p.earR, p.earL = A(0, 0, -flick * 18 + scrub * 3), A(0, 0, (math.max(0, sin(t * 1.4 + 2)) ^ 10) * 18 + scrub * 3)
			p.tail = A(0, sin(t * 4.2) * 14 * proud + w * sin(g * 2) * 9, 0)
			return bob, 0
		end,
		RubberDuchess = function(t, w, p, g)
			-- rubber does not walk, it is moved, and rocks a little on the way. The hair follows, then the ship. She fans herself: you may begin
			local calm = 1 - w
			local swell = calm * sin(t * 0.8) + w * sin(g * 2)
			local after = calm * sin(t * 0.8 - 0.8) + w * sin(g * 2 - 0.8)
			local late = calm * sin(t * 0.8 - 1.6) + w * sin(g * 2 - 1.6)
			local side, sideLate = calm * sin(t * 0.55) + w * sin(g), calm * sin(t * 0.55 - 1) + w * sin(g - 1)
			local round = t * 0.045 % 1
			local curtsy, stare = wave(round, 0.12, 0.34) * calm, math.clamp(math.min(round - 0.46, 0.86 - round) * 9, 0, 1) * calm
			p.skirt = T(0, swell * 0.12, 0) * A(0, side * 2.5, 0)
			p.body = T(0, swell * 0.5 + 0.3, 0) * A(swell * 1.8 - curtsy * 8 - w * 2, side * 3 * calm, side * 2.2)
			p.head = A(-swell * 1.5 - curtsy * 6 - stare * 5 + sin(t * 0.5) * 1.5, sin(t * 0.32) * 12 * calm * (1 - stare) + side * 2, sideLate * -2.6 + stare * 6)
			p.jaw = A(-(wave(round, 0.5, 0.57) + wave(round, 0.58, 0.65)) * calm * 9 - 0.5 - w * (1 + sin(g * 2)) * 1.5, 0, 0)
			p.wig = A(after * 1.6 - curtsy * 4, 0, sideLate * 2.4)
			p.ship = T(0, late * 0.3, 0) * A(late * 5 - curtsy * 9, sin(t * 0.4) * 9, sin(t * 0.7 - 1.4) * 5 + w * sin(g - 1.6) * 6)
			-- 0 = as drawn, half shut: she has seen better
			local blink = math.max(0, sin(t * 0.9)) ^ 16
			local lid = -blink * 34 + 6 - curtsy * 26 + stare * 5
			p.lidR, p.lidL = turned(-33, lid, 0), turned(33, lid - stare * 9, 0)
			p.curlR, p.curlL = A(after * 2 - curtsy * 5, 0, sideLate * 3), A(after * 2 - curtsy * 5, 0, sideLate * 3)
			p.pearls = A(after * 1.6 + curtsy * 4, 0, sideLate * 1.6)
			p.tail = A(late * 3, sin(t * 2.6) * 5 * curtsy + sideLate * 4, 0)
			local flutter = sin(t * 4.6) * (0.25 + stare * 0.75) * calm
			p.wingR = A(after * 2 + curtsy * 6, flutter * 3, side * 2 + stare * 5)
			p.wingL = A(after * 3 + curtsy * 8, -curtsy * 9, -side * 3 - w * 4 - curtsy * 8)
			p.fan = A(flutter * 4, flutter * 13 + w * sin(g * 2 - 1.2) * 7, sin(t * 0.7) * 4)
			for i, name in { "duckA", "duckB", "duckC" } do
				local bob = t * 1.5 + i * 2.1
				p[name] = T(0, sin(bob) * 0.55 + w * math.abs(sin(g * 2 + i)) * 0.8, 0) * A(sin(bob - 0.6) * 6, sin(t * 0.6 + i * 1.7) * 26, cos(bob) * 5)
			end
			for i, name in { "bubA", "bubB", "bubC", "bubD" } do
				p[name] = T(sin(t * 0.4 + i * 1.9) * 2.4, sin(t * 0.55 + i * 2.3) * 3, cos(t * 0.35 + i) * 2.2) * A(0, sin(t * 0.3 + i) * 12, sin(t * 0.5 + i) * 9)
			end
			return 0, 0
		end,
		Topogopher = function(t, w, p, g)
			-- goes down with its hill and comes up with it again, a step at a time. Somebody has to put the mountains where they belong
			local calm = 1 - w
			local round = t * 0.07 % 1
			local dive = wave(round, 0.12, 0.36) * calm
			for i, name in { "A", "B", "C", "D", "E", "F" } do
				local lag = i * 0.6
				p["ring" .. name] = T(calm * sin(t * 0.7 - lag) * 0.05, calm * sin(t * 1.4 - lag) * 0.07 * (if i == 1 then 0 else 1) - dive * (i - 1) * 0.62 + (if i == 1 then 0 else w * raised(g - lag) * 0.45), -w * sin(g - lag) * 0.42)
			end
			local up = raised(g - 3.9)
			p.body = T(0, -dive * 5.6 + w * (up * 1.5 - 1.2) + sin(t * 1.5) * 0.07, -w * sin(g - 3.9) * 0.42) * A(-w * 5 + dive * 6, sin(t * 0.55) * 14 * calm * (1 - dive), sin(t * 0.8) * 2 * calm + w * sin(g - 3.9) * 3)
			p.head = A(sin(t * 1.4 - 0.5) * 3 + w * (3 - up * 6), sin(t * 0.55 - 0.5) * 20 * calm * (1 - dive), sin(t * 0.9) * 5 * calm)
			p.jaw = A(-math.max(0, sin(t * 7)) * 5 * math.max(0, sin(t * 0.9)), 0, 0)
			local flick = math.max(0, sin(t * 1.7)) ^ 12 * 20
			p.earR, p.earL = A(0, 0, sin(t * 1.2) * 4 - flick), A(0, 0, -sin(t * 1.2 + 1) * 4 + flick)
			p.pawR, p.pawL = A(sin(t * 1.3) * 3 + w * up * 12 + dive * 24, 0, sin(t * 1.1) * 2), A(sin(t * 1.3 + 1.2) * 3 + w * up * 12 + dive * 24, 0, -sin(t * 1.1 + 1) * 2)
			p.flag = A(w * sin(g - 2.4) * 7, sin(t * 1.9) * 12, sin(t * 1.6) * 5)
			return 0, 0
		end,
		Globetrotter = function(t, w, p, g)
			-- the world goes forward, so its feet go backward. It has seen everything once already
			crawl("Globetrotter", SIX, w, -g, p)
			local calm = 1 - w
			local round = t * 0.06 % 1
			local scout = wave(round, 0.15, 0.6) * calm
			p.globe = A(-g / (2 * math.pi) * (gait.Globetrotter.stride or 0) / 5.2 * 57.296 + sin(t * 0.7) * 5 * calm, 0, 0)
			local tip = calm * sin(t * 0.7 - 0.7)
			p.body = T(0, sin(t * 1.4) * 0.08 * calm + w * raised(g * 2) * 0.16, tip * 0.25) * A(-tip * 2.5 + scout * 11 + w * sin(g * 2) * 2, sin(t * 0.45) * 12 * calm + w * sin(g) * 3, sin(t * 0.8) * 2 * calm + w * sin(g) * 4)
			p.head = A(sin(t * 1.1) * 5 - scout * 4, sin(t * 0.6) * 15 * calm - w * sin(g) * 3, sin(t * 0.9) * 5 * calm)
			p.feelR = A(sin(t * 2.3) * 9 - w * 9, sin(t * 1.7) * 9, sin(t * 1.9) * 9 - scout * 6)
			p.feelL = A(sin(t * 2.3 + 1.4) * 9 - w * 9, sin(t * 1.7 + 2) * 9, sin(t * 1.9 + 1) * 9 + scout * 6)
			-- the covers lift for a moment: it could fly. It would rather go on foot
			local open = wave(round, 0.68, 0.84) * calm
			p.shellR, p.shellL = A(open * 15, open * 19, open * 21 + sin(t * 1.4) * 0.8), A(open * 15, -open * 19, -open * 21 - sin(t * 1.4) * 0.8)
			return 0, 0
		end,
		Frillseeker = function(t, w, p, g)
			-- stands about with a folded compass. Opens it, screams, runs. North is wherever it is going
			local calm = 1 - w
			local bob = legs("Frillseeker", TWO, w, g, p)
			local round = t * 0.07 % 1
			local flare = if round > 0.45 and round < 0.8 then math.clamp(math.min(round - 0.45, 0.8 - round) * 13, 0, 1) else 0
			flare = flare * flare * (3 - 2 * flare) * calm
			local s = sweep(g)
			p.body = T(0, sin(t * 1.5) * 0.08 * calm, 0) * A(-w * 13 + flare * 5 + sin(t * 1.5) * 1.2 * calm + w * sin(g * 2) * 2.5, w * s * 9 + sin(t * 0.5) * 7 * calm * (1 - flare), -w * s * 4)
			p.head = A(w * 11 + flare * 4 + sin(t * 1.5 - 0.6) * 2 * calm, -w * s * 9 + sin(t * 0.62) * 22 * calm * (1 - flare), sin(t * 0.8) * 7 * calm * (1 - flare) + flare * sin(t * 9) * 1.5)
			p.jaw = A(-2 - flare * 24 - w * (9 + sin(g * 2) * 4) - math.max(0, sin(t * 2.1)) ^ 8 * 6 * calm, 0, 0)
			for i, name in { "A", "B", "C", "D", "E", "F", "G", "H" } do
				local angle = (i - 1) * 45
				local fold = 43 * (calm - flare) + w * (10 + sin(g * 2 - i * 0.8) * 7) + sin(t * 1.1 + i * 0.8) * 2.5 + flare * sin(t * 11 + i * 2) * 1.5
				p["fr" .. name] = A(0, 0, -angle) * A(fold, 0, 0) * A(0, 0, angle)
			end
			for i, sg in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				p["arm" .. sg] = A(sin(t * 1.2 + i) * 4 * calm - flare * 8 + side * w * s * 20, 0, side * (flare * 32 + w * (30 + sin(g * 2 + i) * 12)))
				p["hand" .. sg] = A(sin(t * 1.7 + i) * 7 * calm + flare * 14 + w * sin(g * 2 + i * 2) * 20, 0, side * w * 10)
			end
			p.tailA = A(sin(t * 0.9) * 3 + w * (8 + sin(g * 2 - 0.5) * 4) - flare * 6, sin(t * 0.8) * 8 * calm - w * s * 12, 0)
			p.tailB = A(sin(t * 0.9 - 0.7) * 4 - w * 5, sin(t * 0.8 - 0.8) * 10 * calm - w * sin(g - 0.7) * 13, 0)
			p.tailC = A(sin(t * 0.9 - 1.4) * 6 - w * 9, sin(t * 0.8 - 1.6) * 13 * calm - w * sin(g - 1.4) * 15, 0)
			return bob, 0
		end,
		Narwhere = function(t, w, p, g)
			-- leaps out of a sea that is only drawn, and goes back in without a splash. Only the needle knows where it wants to be
			local calm = 1 - w
			local function swim(lag: number): number
				return calm * sin(t * 0.9 - lag) + w * sin(g - lag)
			end
			local beat, late, later, last = swim(0), swim(0.8), swim(1.6), swim(2.4)
			local yaw = 34 * calm + 17 * w + sin(t * 0.35) * 7 * calm
			p.body = T(0, beat * (0.7 + w * 1.0) + 0.5, 0) * A(-late * (5 + w * 7), yaw, sin(t * 0.6) * 4 * calm + w * sin(g * 0.5) * 5)
			p.tusk = A(late * (3 + w * 4), -yaw * 0.4 + sin(t * 0.5) * 3, 0)
			p.rear = A(later * (6 + w * 5), -yaw * 0.25, 0)
			p.fluke = A(last * (13 + w * 7), 0, 0)
			p.spout = T(0, sin(t * 2.6) * 0.3, 0) * A(-late * 4, sin(t * 0.7) * 10, sin(t * 1.7) * 4)
			p.flipR = A(late * 9, 0, sin(t * 0.9 - 0.4) * 8 * calm - w * later * 14)
			p.flipL = A(late * 9, 0, -sin(t * 0.9 - 0.9) * 8 * calm + w * later * 14)
			for i, name in { "A", "B", "C" } do
				local side = if i == 2 then -1 else 1
				p["sea" .. name] = T(0, sin(t * 1.1 + i * 2.1) * 0.35 - 0.3 + w * sin(g + i * 2.1) * 0.8 - w * 0.5, 0) * A(0, side * (sin(t * 0.4 + i) * 12 + w * sin(g + i) * 5), 0)
			end
			return 0, 0
		end,
		Cartogiraffe = function(t, w, p, g)
			-- ambles: both points on one side, then both on the other. Now and then it bows and measures the same step again
			local calm = 1 - w
			local bob = legs("Cartogiraffe", AMBLE, w, g, p)
			local round = t * 0.05 % 1
			local bow = if round > 0.1 and round < 0.56 then math.clamp(math.min(round - 0.1, 0.56 - round) * 7, 0, 1) else 0
			bow = bow * bow * (3 - 2 * bow) * calm
			local s = sweep(g)
			p.body = T(0, sin(t * 1.0) * 0.07 * calm, 0) * A(sin(t * 0.8) * 0.6 * calm + w * sin(g * 2) * 0.8 - bow * 2, w * s * 2.5, w * s * 2.2)
			p.neckA = A(sin(t * 0.8 - 0.4) * 1.5 - bow * 31 + w * (sin(g * 2 - 0.6) * 3 - 4), sin(t * 0.4) * 5 * calm * (1 - bow) - w * s * 2, -w * s * 1.5)
			p.neckB = A(sin(t * 0.8 - 0.9) * 2 - bow * 21 + w * (sin(g * 2 - 1.2) * 3 - 1), sin(t * 0.4 - 0.5) * 9 * calm * (1 - bow), sin(t * 0.55) * 3 * calm)
			p.head = A(sin(t * 0.8 - 1.4) * 3 + bow * 19 + w * (4 - sin(g * 2 - 1.8) * 3), sin(t * 0.4 - 1) * 15 * calm * (1 - bow) + bow * sin(t * 1.2) * 11, sin(t * 0.55 - 0.6) * 5 * calm)
			p.jaw = A(-1 - (0.5 + 0.5 * sin(t * 2.4)) * 4 * (1 - bow), sin(t * 1.2) * 6 * (1 - bow), 0)
			for i, sg in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				p["ear" .. sg] = A(0, side * sin(t * 1.3 + i) * 6, side * (sin(t * 1.1 + i) * 5 - math.max(0, sin(t * 0.9 + i * 2)) ^ 12 * 24))
				p["legF" .. sg] *= A(bow * math.max(0, side * sin(t * 1.5)) * 9, 0, 0)
			end
			p.tail = A(sin(t * 0.9) * 5 + w * 6, 0, sin(t * 1.1) * 13 * calm + w * sin(g - 0.7) * 10)
			p.brush = A(sin(t * 1.1 - 0.8) * 10, 0, sin(t * 1.1 - 0.9) * 15 * calm + w * sin(g - 1.4) * 14)
			return bob, 0
		end,
		Anonymoose = function(t, w, p, g)
			-- chews. Looks up. Goes on chewing. Every now and then it lowers its antlers and bellows, and a sea or two runs over
			local calm = 1 - w
			local bob = legs("Anonymoose", PAIRS, w, g, p)
			local round = t * 0.042 % 1
			local graze = if round > 0.06 and round < 0.42 then math.clamp(math.min(round - 0.06, 0.42 - round) * 8, 0, 1) else 0
			graze = graze * graze * (3 - 2 * graze) * calm
			local roar = if round > 0.6 and round < 0.86 then math.clamp(math.min(round - 0.6, 0.86 - round) * 9, 0, 1) else 0
			roar = roar * roar * (3 - 2 * roar) * calm
			local s = sweep(g)
			local breath = sin(t * 0.8)
			p.body = T(0, breath * 0.16 * calm, 0) * A(roar * 1.5 + w * sin(g * 2) * 0.8, w * s * 2, w * s * 1.8)
			local dip, turn = -graze * 14 - roar * 5 + breath * 0.8 + w * (sin(g * 2 - 0.6) * 1.6 - 2), sin(t * 0.33) * 6 * calm * (1 - roar) - w * s * 2
			p.neck = A(dip, turn, 0)
			local nod, roll = -graze * 7 - roar * 4 + sin(t * 0.8 - 0.7) * 1.2 + w * sin(g * 2 - 1.2) * 1.8, sin(t * 0.5) * 2.5 * calm + roar * sin(t * 3.1) * 2.2 - w * s * 1.5
			p.head = A(nod, sin(t * 0.33 - 0.5) * 7 * calm * (1 - roar) + graze * sin(t * 0.9) * 4, roll)
			local chew = (1 - roar) * (0.5 + 0.5 * sin(t * 2.2))
			p.jaw = A(-1 - chew * 5 - roar * (17 + sin(t * 7) * 1.5), sin(t * 1.1) * 4 * (1 - roar), 0)
			p.sheet = A(sin(t * 1.4) * 5 + chew * 4 + roar * 9 - w * 7 - (dip + nod) * 0.6, sin(t * 0.9) * 7, sin(t * 1.1) * 4 - roll)
			p.bell = A(-(dip) * 0.7 + sin(t * 1.3) * 6 * calm + w * sin(g * 2 - 1) * 7, 0, sin(t * 1.7) * (6 * calm + roar * 8) + w * sin(g - 0.9) * 12)
			for i, sg in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				p["ear" .. sg] = A(0, side * sin(t * 0.9 + i) * 7, side * (sin(t * 1.0 + i) * 5 - math.max(0, sin(t * 0.7 + i * 2)) ^ 12 * 22 - roar * 12))
				p["ant" .. sg] = A(sin(t * 0.8 - 1) * 0.6, 0, side * (breath * 0.6 + roar * 2.5))
				-- water falls straight down, whatever the head does
				p["fallA" .. sg] = A(-(dip + nod) * 0.8 + sin(t * 2.1 + i) * 2, 0, -roll * 0.9 + sin(t * 1.6 + i) * 2.5)
				p["fallB" .. sg] = A(-(dip + nod) * 0.8 + sin(t * 2.1 + i + 1) * 2.5, 0, -roll * 0.9 + sin(t * 1.6 + i + 1) * 3)
			end
			p.tail = A(sin(t * 1.0) * 6, 0, sin(t * 2.0) * 16 * calm + w * sin(g - 0.5) * 12)
			p.gulls = T(0, sin(t * 0.6) * 1.2 + roar * 3, 0) * A(sin(t * 0.4) * 4, -t * 17, 0)
			return bob, 0
		end,
		Gerbital = function(t, w, p, g)
			-- the ball rolls because it runs, or the other way about. The planets go round whatever it does
			local calm = 1 - w
			local look = wave(t * 0.08 % 1, 0.3, 0.7) * calm
			p.wheel = A(-math.deg(g) + sin(t * 0.8) * 5 * calm, 0, 0)
			local tilt = A(-19 + sin(t * 0.6) * 2, 0, -14 + sin(t * 0.45) * 2)
			p.orbit = tilt * A(0, t * 34, 0) * A(-19, 0, -14):Inverse()
			local run = g * 4
			p.body = T(0, w * math.abs(sin(run)) * 0.22 + look * 0.35, w * 0.15) * A(sin(t * 2.6) * 1.2 * calm + w * sin(run * 2) * 2 + look * 20, 0, w * sin(run) * 2)
			p.head = A(look * -12 + sin(t * 2.6 - 0.5) * 2 * calm - w * 5, sin(t * 0.9) * 22 * calm, sin(t * 0.7) * 5 * calm)
			p.tail = A(-w * 5 + sin(t * 1.3) * 4, sin(t * 1.1) * 7, 0)
			local flick = math.max(0, sin(t * 2.3)) ^ 10 * 13 * calm
			p.earR, p.earL = A(-w * 13, 0, -flick), A(-w * 13, 0, flick * 0.7)
			local nibble = sin(t * 5) * 9 * look
			p.pawFR, p.pawFL = A(w * sin(run) * 27 + look * 26 + nibble, 0, 0), A(w * sin(run + math.pi) * 27 + look * 26 - nibble, 0, 0)
			p.pawBR, p.pawBL = A(w * sin(run + math.pi) * 24 - look * 9, 0, 0), A(w * sin(run) * 24 - look * 9, 0, 0)
			return 0, 0
		end,
		Earwitness = function(t, w, p, g)
			-- one ear listens to the left, the other to the right. When both agree it lifts a paw and does not breathe. Bounds along as foxes do in deep snow
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local low = (w - air) * 4
			-- while the paws are down it is carried back with the ground, in the air it catches up
			local slide = (1 - HOP) / 2 * (gait.Earwitness.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP))
			local round = t * 0.075 % 1
			local hears = math.clamp(math.min(round - 0.36, 0.78 - round) * 14, 0, 1) * calm
			local breath = sin(t * 1.7) * calm * (1 - hears)
			p.body = T(0, breath * 0.07, slide * w) * A(push * 13 * air + hears * 2 + breath * 0.8, 0, 0)
			p.head = A(-push * 10 * air + low * 0.6 + hears * 5 + breath * 1.5, sin(t * 0.5) * 21 * calm * (1 - hears) + hears * 11, hears * 16 + sin(t * 0.7) * 3 * calm * (1 - hears))
			p.jaw = A(-air * 9 - math.max(0, sin(t * 3.1)) * 3 * calm * (1 - hears), 0, 0)
			local seek = calm * (1 - hears)
			local tremble = sin(t * 13) * hears * 1.1
			p.dishR = A(sin(t * 0.9) * 5 * seek + push * 9 + w * 9, sin(t * 0.8) * 27 * seek - hears * 13 + tremble - w * 10, hears * -4)
			p.dishL = A(sin(t * 0.9 + 2) * 5 * seek + push * 9 + w * 9, sin(t * 0.67 + 1.6) * 27 * seek - hears * 13 - tremble + w * 10, hears * 4)
			-- in front they reach out, behind they push off, and all four are gathered when it lands
			local reach = push * 24 * air
			p.foreAR, p.foreAL = A(reach + low * 0.8 + hears * 30 + 7 * air, 0, 0), A(reach + low * 0.8 + 3 * air, 0, 0)
			p.foreBR, p.foreBL = A(-air * 25 - low - hears * 42, 0, 0), A(-air * 29 - low, 0, 0)
			p.hindAR, p.hindAL = A(-reach * 1.1 - low * 0.8 - 5 * air, 0, 0), A(-reach * 1.1 - low * 0.8, 0, 0)
			p.hindBR, p.hindBL = A(air * 21 + low, 0, 0), A(air * 17 + low, 0, 0)
			p.tailA = A(-push * 11 + sin(t * 1.2) * 3 * calm + w * 7, sin(t * 0.9) * 13 * calm, 0)
			p.tailB = A(-push * 17 + sin(t * 1.2 - 0.8) * 5 * calm + w * 11, sin(t * 0.9 - 0.8) * 16 * calm, sin(t * 0.7) * 4 * calm)
			return air * 3.4, 0
		end,
		Weldebeest = function(t, w, p, g)
			-- first the mask comes down, then it welds. In between it has a look at what it has done
			local calm = 1 - w
			local bob = legs("Weldebeest", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local rest = math.clamp(math.min(round - 0.06, 0.4 - round) * 14, 0, 1) * calm
			local weld = math.clamp(math.min(round - 0.5, 0.94 - round) * 12, 0, 1) * calm
			p.body = T(0, sin(t * 1.2) * 0.07 * calm, 0) * A(w * sin(g * 2) * 1.6, 0, w * sin(g) * 1.6)
			p.neck = A(sin(t * 1.2) * 1.3 * calm - weld * 6 + rest * 6 - w * (5 + sin(g * 2 - 0.4) * 3), sin(t * 0.5) * 13 * rest, 0)
			p.head = A(rest * 5 - weld * 5 - w * sin(g * 2 - 0.9) * 4, sin(t * 0.5 - 0.4) * 13 * rest, sin(t * 0.8) * 3 * calm)
			p.mask = A(rest * 52 + w * sin(g * 2 - 1.3) * 2, 0, 0)
			local flick = math.max(0, sin(t * 1.9)) ^ 10 * calm
			p.earR, p.earL = A(w * sin(g * 2 - 1) * 6, 0, flick * 20), A(w * sin(g * 2 - 1) * 6, 0, -(math.max(0, sin(t * 1.5 + 2)) ^ 10) * 20 * calm)
			p.beard = A(sin(t * 1.2 - 0.8) * 3 * calm + w * (sin(g * 2 - 1.2) * 6 - 5), 0, w * sin(g - 0.6) * 4)
			p.apron = A(sin(t * 1.2 - 0.6) * 1.2 * calm + w * (5 + sin(g * 2) * 5), 0, w * sin(g - 0.4) * 3)
			local steady = sin(t * 2.1) * weld
			p.tailA = A(-weld * 19 + sin(t * 0.9) * 4 * calm + w * (7 + sin(g * 2 - 0.6) * 4), steady * 5 + sin(t * 0.7) * 6 * calm, w * sin(g - 0.5) * 6)
			p.tailB = A(-weld * 34 + sin(t * 0.9 - 0.8) * 6 * calm + w * (6 + sin(g * 2 - 1.3) * 6), steady * 8, w * sin(g - 1.1) * 8)
			local burn = math.max(weld, w * 0.75)
			p.spark = T(sin(t * 23) * 0.07 * burn, (1 - burn) * -2.6 + sin(t * 17) * 0.14 * burn, (1 - burn) * 1.6) * A(0, sin(t * 3) * 40, 0)
			return bob, 0
		end,
		Lladder = function(t, w, p, g)
			-- goes up to have a better look down on you. The star stays where it is told
			local calm = 1 - w
			local bob = legs("Lladder", PAIRS, w, g, p)
			local round = t * 0.055 % 1
			local up = math.clamp(math.min(round - 0.26, 0.82 - round) * 7, 0, 1) * calm
			up = up * up * (3 - 2 * up)
			local peek = sin(t * 0.45)
			p.body = T(0, sin(t * 1.1) * 0.07 * calm, 0) * A(w * sin(g * 2) * 1.3, 0, w * sin(g) * 1.6)
			p.neckA = A(sin(t * 1.1 - 0.4) * 0.9 * calm - w * (3 + sin(g * 2 - 0.5) * 3) + up * 2, peek * 5 * calm, -w * sin(g - 0.4) * 2)
			local climb = up * 4.4 + math.abs(sin(g)) * 0.35 * w
			p.neckB = T(0, climb * 0.98, climb * -0.196)
			p.head = A(5 * calm - up * 13 + sin(t * 1.1 - 0.9) * 1.5 * calm + w * (sin(g * 2 - 1) * 4 + 3), peek * 26 * calm, sin(t * 0.6) * 4 * calm)
			-- chewing goes sideways, as it does in llamas
			p.jaw = T(sin(t * 4.6) * 0.16 * calm, -0.06 - math.abs(cos(t * 4.6)) * 0.12 * calm, 0)
			p.star = A(sin(t * 1.3) * 7 * calm + w * sin(g * 2 - 1.6) * 11, sin(t * 0.8) * 30, sin(t * 1.0) * 6)
			local flick = math.max(0, sin(t * 1.6)) ^ 10 * calm
			p.earR, p.earL = A(-w * 9 - up * 5, 0, -flick * 18 - w * sin(g * 2) * 3), A(-w * 9 - up * 5, 0, (math.max(0, sin(t * 1.3 + 1)) ^ 10) * 18 * calm + w * sin(g * 2) * 3)
			local tired = 6 + up * 12 + math.max(0, sin(t * 1.2)) ^ 14 * 26 * calm
			p.lidR, p.lidL = turned(-56, -tired, 0), turned(56, -tired, 0)
			p.bagR, p.bagL = A(w * sin(g * 2 - 0.9) * 6, 0, w * sin(g - 0.5) * 5 + sin(t * 0.9) * 1.5), A(w * sin(g * 2 - 0.9) * 6, 0, w * sin(g - 0.5) * 5 + sin(t * 0.9 + 1) * 1.5)
			p.tail = A(sin(t * 1.4) * 4 + w * sin(g * 2) * 5, sin(t * 2.4) * 10, 0)
			return bob, 0
		end,
		Nightjar = function(t, w, p, g)
			-- beats twice and glides. The stars in the jar never stop. Sometimes it opens its mouth, which is most of its head, and sometimes it pulls the lid shut
			local calm = 1 - w
			local function beat(late: number): number
				return calm * sin(t * 1.9 - late) + w * sin(g * 2 - late)
			end
			local round = t * 0.07 % 1
			local gape = math.clamp(math.min(round - 0.2, 0.46 - round) * 14, 0, 1) * calm
			local hide = math.clamp(math.min(round - 0.6, 0.86 - round) * 12, 0, 1) * calm
			local stroke, tip = beat(0), beat(0.9)
			local bank = sin(t * 0.45) * calm
			p.body = A(-w * 9 + beat(1.6) * 2, bank * 17, bank * 5 + w * sin(g) * 3)
			p.stars = A(0, t * 15 + sin(t * 0.5) * 9, 0)
			p.head = T(0, gape * 0.7 - hide * 1.25, gape * -0.2) * A(gape * 10 + w * 7 - beat(2.0) * 2, bank * 15 + sin(t * 0.8) * 11 * calm * (1 - hide), sin(t * 0.6) * 5 * calm * (1 - hide))
			p.jaw = T(0, -gape * 0.5, 0) * A(-gape * 27 - math.max(0, beat(0.6)) * 2, 0, 0)
			p.lidj = T(0, gape * 0.7 + math.max(0, beat(1.2)) * 0.2 - hide * 0.15, 0) * A(gape * 12 - w * 5, sin(t * 0.4) * 24, hide * 7 + sin(t * 1.1) * 2)
			p.label = A(beat(1.4) * 4 - w * 9, sin(t * 0.9) * 5, sin(t * 1.2) * 6)
			p.wingR, p.wingL = A(stroke * 4, stroke * -5, stroke * 19 + 2), A(stroke * 4, stroke * 5, -stroke * 19 - 2)
			p.tipR, p.tipL = A(tip * 5, tip * -5, tip * 21 - 3), A(tip * 5, tip * 5, -tip * 21 + 3)
			p.tail = A(beat(1.2) * 8 - w * 9, bank * -13, bank * -7)
			p.foot = A(beat(2.1) * 4 - w * 11, 0, bank * -4)
			p.star = A(beat(2.7) * 6 - w * 8, sin(t * 0.7) * 34, sin(t * 0.9) * 6)
			return -beat(0.9) * 1.2 + 0.8, 0
		end,
		Telescopine = function(t, w, p, g)
			-- fifty telescopes search the sky, each in its own time. Then something moves down here, and all of them turn to look
			local calm = 1 - w
			local bob = legs("Telescopine", PAIRS, w, g, p)
			local round = t * 0.05 % 1
			local stare = math.clamp(math.min(round - 0.42, 0.84 - round) * 7, 0, 1) * calm
			stare = stare * stare * (3 - 2 * stare)
			local breath = sin(t * 0.8)
			p.body = T(0, breath * 0.16 * calm, 0) * A(w * sin(g * 2) * 1.1, w * sin(g) * 1.6, w * sin(g) * 2.2)
			p.head = A(breath * 1.2 * calm - stare * 4 + w * (sin(g * 2 - 0.7) * 2.5 - 2), sin(t * 0.36) * 11 * calm * (1 - stare) - w * sin(g) * 3, sin(t * 0.5) * 3 * calm * (1 - stare) - w * sin(g - 0.4) * 2)
			p.jaw = A(-(wave(round, 0.06, 0.14) + wave(round, 0.15, 0.24) + wave(round, 0.27, 0.34)) * calm * 9 - 1 - w * (1 + sin(g * 2)) * 1.5, 0, 0)
			p.browR = A(stare * 9 + sin(t * 0.7) * 3 * calm, 0, stare * 9 + sin(t * 0.5) * 3 * calm)
			p.browL = A(sin(t * 0.7 + 1) * 3 * calm - stare * 5, 0, stare * 8 - sin(t * 0.5) * 3 * calm)
			p.tashR, p.tashL = A(breath * 1.5, 0, breath * 3 + stare * 5 + w * sin(g * 2 - 1) * 4), A(breath * 1.5, 0, -breath * 3 - stare * 5 - w * sin(g * 2 - 1) * 4)
			local flick = math.max(0, sin(t * 1.3)) ^ 12 * calm
			p.earbR, p.earbL = A(stare * 7, 0, -flick * 15), A(stare * 7, 0, (math.max(0, sin(t * 1.1 + 2)) ^ 12) * 15 * calm)
			-- the loupe is screwed out as far as it goes
			local out = stare * 1.6 + sin(t * 0.6) * 0.35
			p.loupe = T(out * 0.24, out * 0.03, -out)
			p.lids = turned(20, -(math.max(0, sin(t * 0.9)) ^ 16) * 38 - 7 + stare * 5, 0)
			for i, name in { "qA", "qB", "qC", "qD", "qE" } do
				local angle = (i - 3) * 34
				-- a shiver runs through them just before they settle
				local rattle = sin(t * 9 + i * 2.2) * 1.1 * math.min(stare, 1 - stare) * 4
				local drift = calm * sin(t * 0.55 + i * 1.2) * 3 + w * sin(g * 2 - 0.5 - i * 0.4) * 2.4
				p[name] = A(0, 0, -angle) * A(-stare * 15 + drift + rattle, 0, calm * sin(t * 0.42 + i) * 2.5) * A(0, 0, angle)
				p[name .. "b"] = A(0, 0, -angle) * A(-stare * 8 + calm * sin(t * 0.55 + i * 1.2 - 0.9) * 3.4 - rattle + w * sin(g * 2 - 1.1 - i * 0.4) * 2.8, 0, calm * sin(t * 0.42 + i - 0.7) * 3) * A(0, 0, angle)
			end
			for i, name in { "spyA", "spyB", "spyC", "spyD", "spyE" } do
				local angle = ({ -64, -33, 0, 33, 64 })[i]
				local seek = calm * (1 - stare) * sin(t * (0.3 + i * 0.05) + i * 2)
				p[name] = A(0, 0, -angle) * A(-stare * 44 - (1 - stare) * 5 + seek * 13 + w * sin(g * 2 - i * 0.7) * 2.5, 0, calm * (1 - stare) * sin(t * (0.37 - i * 0.03) + i) * 12) * A(0, 0, angle)
			end
			p.ladder = A(0, 0, breath * 0.6 + w * sin(g - 0.6) * 2)
			p.string = A(sin(t * 0.9) * 4 * calm + w * sin(g * 2 - 1.2) * 6, 0, sin(t * 0.7) * 1.2)
			return bob, 0
		end,
	} :: any
end
