-- How the creatures of the regions from Simmerwater on move: as MOVES in fx/Creatures, which explains the arguments and hands
-- over its helpers. The third such file: a test hands every file over as one argument, 128 KB at most.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }
local TWO = { { "legL", 0 }, { "legR", math.pi } }
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }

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
	} :: any
end
