-- How the creatures of the regions from the Storm Isles on move: as MOVES in fx/Creatures, which explains the arguments and
-- hands over its helpers.
local sin, cos = math.sin, math.cos
type Pose = { [string]: CFrame }
type Move = (number, number, Pose, number) -> (number, number)
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }
local TWO = { { "legL", 0 }, { "legR", math.pi } }
local FOUR = { { "legAR", 0 }, { "legBL", 0 }, { "legAL", math.pi }, { "legBR", math.pi } }
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }
local EIGHT = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legDL", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi }, { "legDR", math.pi } }

return function(kit: any): { [string]: Move }
	local A, T, legs, crawl, sweep, raised = kit.A, kit.T, kit.legs, kit.crawl, kit.sweep, kit.raised
	local gait, HOP = kit.gait, kit.HOP
	return {
		BottleImp = function(t, w, p, g)
			-- the glass tips over, the water in it stays level
			local calm = 1 - w
			local shake = math.max(0, sin(t * 0.5)) ^ 10 * calm
			local tilt = A(sin(t * 1.3) * 3 * calm - w * 4, w * sweep(g) * 9, sin(t * 1.0) * 5 * calm + w * sin(g) * 9 + shake * sin(t * 12) * 7)
			p.body = tilt
			p.sea = A(-sin(t * 1.3) * 3 * calm + w * 4 + sin(t * 2.6) * 3, t * 20 % 360, 0) * A(0, 0, sin(t * 2.1) * 4)
			p.ship = T(0, sin(t * 2.6) * 0.14, 0) * A(sin(t * 2.6 + 1) * 7, 0, sin(t * 2.1 + 0.6) * 10 + shake * sin(t * 12) * 9)
			local frame = math.floor(t * 9)
			p.flash = T(sin(frame * 12.9) * 0.35, sin(frame * 37.7) * 0.2, sin(frame * 78.2) * 0.3)
			p.cork = T(0, shake * 0.45 * math.abs(sin(t * 12)), 0) * A(0, 0, sin(t * 1.0 + 0.5) * 3)
			p.eyeR, p.eyeL = T(0, sin(t * 1.7) * 0.05, 0) * A(sin(t * 0.9) * 6, sin(t * 0.7) * 11, 0), T(0, sin(t * 1.7 + 1) * 0.05, 0) * A(sin(t * 0.9 + 1) * 6, sin(t * 0.7) * 11, 0)
			p.jaw = T(0, -shake * 0.15, 0) * A(0, 0, sin(t * 1.1) * 4)
			p.armR, p.armL = A(sin(t * 2.2) * 9 + w * sin(g) * 20, 0, 6 + sin(t * 1.8) * 8 + shake * 16), A(sin(t * 2.2 + 1.3) * 9 - w * sin(g) * 20, 0, -6 - sin(t * 1.8 + 1) * 8 - shake * 16)
			p.tag = A(sin(t * 2.4) * 7 - w * 7, 0, sin(t * 1.9) * 9)
			local bob = legs("BottleImp", TWO, w, g, p)
			p.legL, p.legR = T(0, raised(g) * 0.4 * w, 0) * p.legL, T(0, raised(g + math.pi) * 0.4 * w, 0) * p.legR
			return bob, 0
		end,
		CaptainGull = function(t, w, p, g)
			-- the walk of someone who has never been told no, with one leg shorter than the other
			local calm = 1 - w
			p.body = A(sin(t * 1.0) * 1.5 - w * 3, w * sweep(g) * 7, w * sin(g) * 9 + sin(t * 0.8) * 1.5 * calm)
			local crow = math.max(0, sin(t * 0.6)) ^ 8 * calm
			p.neck = A(sin(t * 0.9) * 3 + w * sin(g * 2) * 7 + crow * 14, sin(t * 0.5) * 12 * calm, 0)
			p.head = A(-sin(t * 0.9) * 2 - w * sin(g * 2) * 6 + crow * 12, sin(t * 0.5 + 0.5) * 24 * calm * (1 - crow), sin(t * 0.7) * 6)
			p.beak = A(-math.abs(sin(t * 1.4)) * 2, 0, crow * sin(t * 13) * 4)
			p.hat = A(sin(t * 0.9 + 0.8) * 3 - crow * 6, 0, sin(t * 0.7 - 0.6) * 5 - w * sin(g - 0.6) * 6)
			p.fish = A(0, sin(t * 6) * 7, sin(t * 2.7) * 9)
			p.wingR, p.wingL = A(-w * 4, 0, 4 + sin(t * 1.0) * 3 + crow * 26), A(-w * 4, 0, -4 - sin(t * 1.0) * 3 - crow * 26)
			p.coat = A(sin(t * 1.3) * 3 - w * 6, -w * sweep(g) * 5, 0)
			p.tail = A(sin(t * 1.5) * 6 + w * sin(g * 2) * 6, sin(t * 1.1) * 5, 0)
			return legs("CaptainGull", TWO, w, g, p), 0
		end,
		ThunderRay = function(t, w, p, g)
			-- slow wings; the flash runs under it eight times a second
			local calm = 1 - w
			local beat = calm * sin(t * 1.3) + w * sin(g * 2)
			local late = calm * sin(t * 1.3 - 0.8) + w * sin(g * 2 - 0.8)
			p.body = A(-w * 5 + sin(t * 0.8) * 3 - beat * 2, sin(t * 0.5) * 8 * calm, sin(t * 0.7) * 5 + w * sin(g) * 5)
			p.wingAR, p.wingAL = A(0, 0, beat * 15 + 2), A(0, 0, -beat * 15 - 2)
			p.wingBR, p.wingBL = A(0, 0, late * 20 + 3), A(0, 0, -late * 20 - 3)
			p.tailA, p.tailB = A(sin(t * 1.1) * 6, sin(t * 0.9) * 12 + w * sin(g - 0.7) * 8, 0), A(sin(t * 1.1 - 0.8) * 9, sin(t * 0.9 - 0.8) * 17 + w * sin(g - 1.4) * 10, 0)
			p.puffs = T(0, sin(t * 1.0) * 0.14, sin(t * 0.7) * 0.2) * A(0, sin(t * 0.4) * 5, 0)
			p.hornR, p.hornL = A(sin(t * 1.6) * 6, sin(t * 1.2) * 6, 0), A(sin(t * 1.6 + 0.6) * 6, -sin(t * 1.2 + 0.6) * 6, 0)
			local frame = math.floor(t * 8)
			p.spark = T(sin(frame * 12.9) * 1.1, math.abs(sin(frame * 37.7)) * 0.9, sin(frame * 78.2) * 1.3)
			p.rain = T(0, 0.65 - t * 7 % 1.3, 0)
			return 0.8 + sin(t * 1.0) * 0.5 - beat * 0.5, 0
		end,
		HollowDiver = function(t, w, p, g)
			local s, calm = sweep(g), 1 - w
			-- walks as if the whole sea were still on top of him
			p.torso = A(sin(t * 0.8) * 1.5 - w * 6, w * s * 7, w * sin(g) * 4 + sin(t * 0.6) * 1 * calm)
			p.head = A(sin(t * 0.8 + 0.7) * 2 + w * 4, sin(t * 0.35) * 22 * calm, sin(t * 0.5) * 3)
			-- the tenant looks out: left, right, straight at you
			p.eye = T(math.clamp(sin(t * 0.9) * 1.5, -1, 1) * 0.36, sin(t * 0.7) * 0.16, 0)
			p.hose = A(sin(t * 1.2) * 3 - w * 3, 0, sin(t * 1.0) * 3)
			p.armR, p.foreR = A(w * s * 11 + sin(t * 0.8) * 2, 0, 3), A(-w * s * 6 + sin(t * 0.8 + 0.6) * 3, 0, 0)
			p.anchor = A(sin(t * 1.0) * 3 - w * s * 6, 0, sin(t * 0.8) * 3)
			p.armL = A(-w * s * 15 + sin(t * 0.9) * 5, 0, -5 - sin(t * 0.7) * 5)
			p.tentA = A(sin(t * 1.4) * 9, 0, sin(t * 1.1) * 11)
			p.tentB = A(sin(t * 1.4 - 0.9) * 14, sin(t * 0.9) * 10, sin(t * 1.1 - 0.9) * 14)
			p.tentC = A(sin(t * 1.4 - 1.8) * 19, sin(t * 1.2 - 1) * 15, 0)
			p.coil = A(sin(t * 1.7) * 7, sin(t * 1.3) * 11, sin(t * 1.5) * 7)
			p.bubbles = T(0, t * 1.5 % 1.7, 0) * A(0, t * 26 % 360, 0)
			return legs("HollowDiver", TWO, w, g, p), 0
		end,
		LighthouseCrab = function(t, w, p, g)
			crawl("LighthouseCrab", SIX, w, g, p)
			local calm = 1 - w
			p.body = T(0, sin(t * 1.1) * 0.15 * calm, 0) * A(sin(t * 0.9) * 1 * calm + w * sin(g * 2) * 1.5, 0, w * sin(g) * 3 + sin(t * 0.7) * 1 * calm)
			p.rock = A(w * sin(g * 2 - 0.7) * 1.5, 0, w * sin(g - 0.6) * 3)
			p.beam = A(0, t * 34 % 360, 0)
			p.eyeR, p.eyeL = A(sin(t * 1.3) * 7, sin(t * 0.8) * 16, -sin(t * 1.0) * 6), A(sin(t * 1.3 + 1.2) * 7, sin(t * 0.8 + 0.7) * 16, sin(t * 1.0 + 1) * 6)
			-- the big claw waves passers-by along
			local wave = math.max(0, sin(t * 0.6)) ^ 4 * calm
			p.armR, p.clawR = A(wave * 16, wave * 10, wave * 12 + sin(t * 1.0) * 3), A(sin(t * 1.0 + 0.5) * 4 + wave * 16, wave * sin(t * 4) * 13, 0)
			p.armL, p.clawL = A(sin(t * 0.9 + 1) * 6 + w * sin(g * 2) * 5, 0, -sin(t * 1.0 + 1) * 4), A(sin(t * 0.9 + 1.6) * 6, 0, 0)
			p.jawR, p.jawL = A(4 + math.abs(sin(t * 1.6)) * 15), A(4 + math.abs(sin(t * 2.1 + 1)) * 17)
			p.gulls = T(0, sin(t * 0.8) * 1, 0) * A(0, -t * 30 % 360, 0)
			return 0, 0
		end,
		DrownedJunk = function(t, w, p, g)
			crawl("DrownedJunk", EIGHT, w, g, p)
			-- still at sea, as far as it knows
			local calm = 1 - w
			p.hull = T(0, sin(t * 0.9) * 0.5 + w * math.abs(sin(g)) * 0.4, 0) * A(sin(t * 0.9 + 0.8) * 1.5 + w * cos(g * 2) * 1.2, 0, sin(t * 0.7) * 2.2 + w * sin(g) * 1.6)
			local bite = math.max(0, sin(t * 0.55)) ^ 4
			p.jaw = A(-2 - bite * 15 - math.abs(sin(t * 1.1)) * 2)
			p.sailA, p.sailB, p.sailC = A(0, sin(t * 0.7) * 7, 0), A(0, sin(t * 0.7 - 0.5) * 7, 0), A(0, sin(t * 0.7 - 1) * 8, 0)
			p.flagA, p.flagB = A(sin(t * 2.1) * 6, sin(t * 1.7) * 16, 0), A(sin(t * 2.1 - 0.7) * 6, sin(t * 1.7 - 0.7) * 16, 0)
			p.captain = A(sin(t * 1.2) * 2, sin(t * 0.5) * 9, sin(t * 0.9) * 4)
			p.wave = A(sin(t * 2.2) * 5, 0, sin(t * 4.4) * 15)
			p.lamps = A(sin(t * 1.1) * 1, 0, sin(t * 0.8) * 1)
			p.anchor = A(sin(t * 1.0) * 8 - w * 5, 0, -sin(t * 0.7) * 2)
			p.weed = A(sin(t * 1.0 - 0.6) * 3 - w * 3, 0, 0)
			p.mist = T(0, sin(t * 0.8) * 0.5, 0) * A(0, t * 7 % 360, 0)
			p.crew = T(0, sin(t * 0.9) * 2, 0) * A(0, -t * 22 % 360, 0)
			return 0, 0
		end,
		DangoTrio = function(t, w, p, g)
			-- one stick, so they have to hop together; where to look each of them decides alone
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.DangoTrio.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			p.stick = T(0, air * 2, slide) * A(-push * air * 9 + sin(t * 1.1) * 2 * calm, 0, sin(t * 0.9) * 3 * calm)
			p.low = T(0, air * 0.12, 0) * A(push * 3, sin(t * 0.7) * 26 * calm, sin(t * 1.3) * 3 * calm)
			p.mid = T(0, air * 0.16, 0) * A(-push * 3 + sin(t * 0.5) * 4, -sin(t * 0.7) * 26 * calm + sin(t * 0.3) * 12 * calm, sin(t * 0.5) * 7)
			p.top = T(0, air * 0.2, 0) * A(push * 4 - 2, sin(t * 0.9 + 1) * 34 * calm, sin(t * 1.7) * 5)
			p.mouthT = T(0, math.abs(sin(t * 3.1)) * 0.12, 0)
			p.mouthL = T(0, sin(t * 0.8) * 0.05, 0) * A(0, 0, sin(t * 0.6) * 6)
			p.bubble = T(sin(t * 0.8) * 0.08, sin(t * 1.4) * 0.16, -math.abs(sin(t * 1.4)) * 0.2)
			p.leafs = A(sin(t * 1.9) * 6 - push * 9, sin(t * 0.8) * 12, sin(t * 1.5) * 6)
			return 0, 0
		end,
		BurntTaiyaki = function(t, w, p, g)
			-- standing still he turns his golden side towards you, as if by chance
			local calm = 1 - w
			local beat, late, last = calm * sin(t * 1.6) * 0.5 + w * sin(g * 2), calm * sin(t * 1.6 - 0.8) * 0.5 + w * sin(g * 2 - 0.8), calm * sin(t * 1.6 - 1.6) * 0.5 + w * sin(g * 2 - 1.6)
			p.body = A(sin(t * 1.0) * 3 - w * 3, calm * (34 + sin(t * 0.5) * 9) - beat * 8, sin(t * 0.8) * 5 + beat * 4)
			p.tailA, p.tailB = A(0, late * 21, 0), A(0, last * 28, 0)
			p.finR, p.finL = A(sin(t * 2.0) * 8, sin(t * 2.4) * 12 + w * 10, 0), A(sin(t * 2.0 + 1) * 8, -sin(t * 2.4 + 1) * 12 - w * 10, 0)
			p.back = A(0, late * 5, sin(t * 1.4) * 3)
			p.jaw = A(-3 - math.abs(sin(t * 1.3)) * 9)
			p.custard = T(0, sin(t * 1.3 - 0.5) * 0.12, 0) * A(sin(t * 1.5) * 5 - w * 9, 0, sin(t * 1.2) * 7)
			p.smoke, p.steam = T(0, sin(t * 1.1) * 0.3, 0) * A(-w * 16, sin(t * 0.9) * 28, sin(t * 1.3) * 4), T(0, sin(t * 1.2 + 1) * 0.3, 0) * A(-w * 16, sin(t * 0.8) * 28, sin(t * 1.4) * 4)
			p.crumbs = T(0, sin(t * 0.7) * 0.4, 0) * A(0, t * 24 % 360, 0)
			return 0.7 + sin(t * 1.5) * 0.5, 0
		end,
		BobaTortoise = function(t, w, p, g)
			-- carries a full cup across the room; the pearls roll to wherever he has just been
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("BobaTortoise", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.5 + sin(t * 0.8) * 0.7 * calm, s * 2, s * 3)
			p.cup = A(-w * sin(g * 2 - 0.6) * 2, 0, -s * 4 + sin(t * 0.7) * 1.2 * calm)
			p.pearls = T(0, math.abs(sin(t * 1.1)) * 0.12, 0) * A(0, sin(t * 0.45) * 26 + w * sin(g - 0.8) * 12, 0)
			p.lid = T(0, sin(t * 1.3) * 0.05, 0) * A(-w * sin(g * 2 - 1) * 1.5, 0, -w * sin(g - 0.7) * 2)
			p.straw = A(sin(t * 0.9) * 2, t * 11 % 360, 0)
			p.neck = A(sin(t * 0.7) * 4 + w * (sin(g * 2) * 3 - 3), sin(t * 0.4) * 14 * calm, 0)
			p.head = A(sin(t * 0.7 + 0.8) * 4 - w * sin(g * 2 - 0.5) * 3, sin(t * 0.4 + 0.5) * 16 * calm, sin(t * 0.5) * 6)
			p.jaw = A(-math.abs(sin(t * 0.9)) * 7)
			p.tail = A(sin(t * 1.3) * 6, sin(t * 1.7) * 18, 0)
			p.tag = A(0, 0, sin(t * 1.1) * 2)
			p.drops = T(0, -(t * 0.5 % 1.2), 0)
			return bob, 0
		end,
		CaneFlamingo = function(t, w, p, g)
			local calm = 1 - w
			local bob = legs("CaneFlamingo", TWO, w, g, p)
			-- stands on one leg until somebody comes
			local up = math.clamp(sin(t * 0.32) * 2.4, 0, 1)
			up = up * up * (3 - 2 * up) * calm
			p.legR *= A(-14 * up, 0, 0)
			-- legs() leaves the shins alone while standing
			p.shinR = (if w > 0 then p.shinR else CFrame.identity) * A(66 * up, 0, 0)
			p.body = A(sin(t * 0.8) * 1.5 * calm - w * 2, w * sweep(g) * 4, up * 3 + w * sin(g) * 4)
			p.floss = T(0, sin(t * 1.2) * 0.06, 0) * A(0, 0, sin(t * 1.0) * 1.5)
			p.neckA = A(sin(t * 0.7) * 5 + w * sin(g * 2) * 7, sin(t * 0.45) * 8 * calm, sin(t * 0.6) * 4)
			p.neckB = A(-sin(t * 0.7 - 0.5) * 7 - w * sin(g * 2) * 9, sin(t * 0.45 + 0.4) * 9 * calm, -sin(t * 0.6 - 0.5) * 6)
			p.head = A(sin(t * 0.7 - 1) * 5 + w * sin(g * 2) * 3, sin(t * 0.45 + 0.8) * 26 * calm, sin(t * 0.9) * 5)
			p.jaw = A(-math.max(0, sin(t * 1.1)) ^ 3 * 13)
			p.hat = A(sin(t * 0.9) * 3 - w * 3, 0, sin(t * 0.7) * 5)
			-- the tail opens like a fan when she is pleased with herself
			p.tail = A(-math.max(0, sin(t * 0.6)) ^ 4 * 12 + sin(t * 1.3) * 3 + w * sin(g * 2) * 4, sin(t * 0.8) * 7, 0)
			p.wingR, p.wingL = A(-w * 3, 3 + sin(t * 1.1) * 3, 0), A(-w * 3, -3 - sin(t * 1.1) * 3, 0)
			return bob, 0
		end,
		CookieShogun = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			p.body = A(sin(t * 0.8) * 1.2 - w * 3, w * s * 7, w * sin(g) * 5 + sin(t * 0.6) * 1.2 * calm)
			-- a frown that rises when he remembers who took the bite
			local think = math.max(0, sin(t * 0.55)) ^ 4 * calm
			p.brow = T(0, think * 0.35 + sin(t * 0.9) * 0.05, 0) * A(0, 0, sin(t * 0.7) * 2)
			p.jaw = T(0, sin(t * 3) * 0.04, 0) * A(0, 0, sin(t * 1.7) * 3 + w * sin(g * 2) * 2)
			p.helm = T(0, w * math.abs(sin(g)) * 0.15, 0) * A(sin(t * 0.8 + 0.6) * 1.5, 0, -w * sin(g) * 3)
			p.crest = A(sin(t * 1.0) * 1, 0, 0)
			p.armR, p.foreR = A(sin(t * 0.8) * 2 + w * s * 12, 0, 2 + sin(t * 0.7) * 1.5), A(-w * s * 5, 0, 0)
			p.pole = A(-w * s * 7 - sin(t * 0.8) * 2, 0, -2 - sin(t * 0.7) * 1.5)
			p.armL, p.foreL = A(-w * s * 20 + sin(t * 0.8 + 1) * 3, 0, -3 - sin(t * 0.7 + 1) * 2), A(think * 34 + sin(t * 0.9) * 4, 0, 0)
			p.skirt = A(-w * 2 + sin(t * 1.0) * 1, 0, w * sin(g - 0.6) * 4)
			p.cape = A(-w * 13 - sin(t * 0.9) * 3 - 2, sin(t * 0.7) * 3, w * sin(g - 0.8) * 4)
			p.crumbs = T(0, sin(t * 0.8) * 0.5, 0) * A(0, -t * 19 % 360, 0)
			return legs("CookieShogun", TWO, w, g, p), 0
		end,
		BirthdayBehemoth = function(t, w, p, g)
			crawl("BirthdayBehemoth", SIX, w, g, p)
			-- sponge: every tier answers a moment after the one below
			local calm = 1 - w
			local function sway(late: number): (number, number)
				return sin(t * 0.9 - late) * 1.3 * calm + w * sin(g * 2 - late) * 1.8, sin(t * 0.7 - late) * 1.6 * calm + w * sin(g - late) * 3
			end
			local x0, z0 = sway(0)
			local x1, z1 = sway(0.6)
			local x2, z2 = sway(1.2)
			local x3, z3 = sway(1.9)
			p.stand = T(0, w * math.abs(sin(g)) * 0.5, 0) * A(x0 * 0.4, 0, z0 * 0.4)
			p.cakeA = A(x0 * 0.7, 0, z0 * 0.8)
			p.cakeB = A(x1, sin(t * 0.4) * 4 * calm, z1)
			-- "who wants a piece?"
			local bite = math.max(0, sin(t * 0.6)) ^ 3
			local chew = math.max(0, sin(t * 0.6 + 1.9)) ^ 4 * math.abs(sin(t * 4))
			p.head = A(2 + bite * 13 + chew * 5 + x2 * 0.6, 0, z2)
			p.tongue = A(-bite * 5 + sin(t * 1.4) * 3, sin(t * 0.9) * 7, 0)
			p.top = A(x3, sin(t * 0.5) * 5, z3)
			p.candles = A(x3 * 0.8 - bite * 3, 0, z3 * 0.9)
			p.flames = T(sin(t * 5.1) * 0.07, math.abs(sin(t * 6.3)) * 0.22, 0) * A(-w * 2 + sin(t * 3.1) * 1, 0, sin(t * 3.7) * 1)
			p.eyeL = A(0, 0, -t * 38 % 360)
			p.eyeR = T(sin(t * 0.8) * 0.3, sin(t * 1.1) * 0.15, 0)
			-- knife and fork, ready
			local bang = math.max(0, sin(t * 0.6 + 3)) ^ 6 * calm
			p.armR, p.armL = A(sin(t * 0.9) * 4 + bang * sin(t * 7) * 5, w * sin(g) * 6, 2 + sin(t * 0.8) * 3), A(sin(t * 0.9 + 1.3) * 4 + bang * sin(t * 7 + math.pi) * 5, w * sin(g) * 6, -2 - sin(t * 0.8 + 1) * 3)
			p.foreR, p.foreL = A(sin(t * 1.0 + 0.6) * 4, 0, 0), A(sin(t * 1.0 + 1.9) * 4, 0, 0)
			p.fork, p.knife = A(sin(t * 0.8) * 5 - 3, 0, -sin(t * 0.7) * 5), A(sin(t * 0.8 + 1) * 5 - 3, sin(t * 0.5) * 9, sin(t * 0.7 + 1) * 5)
			p.balloons = T(0, sin(t * 0.8) * 0.4, 0) * A(-w * 9 + sin(t * 0.7) * 4, sin(t * 0.4) * 8, sin(t * 0.9) * 5)
			p.flags = A(0, 0, sin(t * 1.2) * 0.5)
			p.gifts = T(0, math.abs(sin(g * 2)) * 0.25 * w, 0)
			p.spark = T(0, -(t * 1.6 % 3) + 1.5, 0) * A(0, t * 14 % 360, 0)
			return 0, 0
		end,
		EggRaptor = function(t, w, p, g)
			-- creeps up, forgets why, remembers
			local calm, s = 1 - w, sweep(g)
			local bob = legs("EggRaptor", TWO, w, g, p)
			local hunt = math.max(0, sin(t * 0.7)) ^ 4 * calm
			p.body = A(w * -5 + sin(t * 1.4) * 1.5 * calm - hunt * 7, w * s * 5 + sin(t * 0.6) * 6 * calm, w * sin(g) * 4)
			p.neck = A(w * sin(g * 2) * 5 + sin(t * 1.4 + 0.5) * 3 - hunt * 6, sin(t * 0.6 + 0.3) * 10 * calm, 0)
			p.head = A(-w * sin(g * 2) * 4 + hunt * 11 + sin(t * 1.1) * 3, sin(t * 0.9) * 22 * calm, math.max(0, sin(t * 0.53)) ^ 8 * 20 * calm)
			p.jaw = A(-3 - math.max(0, sin(t * 2.3)) ^ 3 * 15)
			p.cap = T(0, w * math.abs(sin(g)) * 0.2, 0) * A(sin(t * 1.3) * 2, sin(t * 0.7) * 8, sin(t * 1.1) * 4 + w * sin(g - 0.5) * 6)
			p.pants = A(sin(t * 1.2) * 1, 0, w * sin(g - 0.4) * 5)
			p.tailA, p.tailB = A(sin(t * 1.1) * 4 + w * 3, sin(t * 0.9) * 10 - w * s * 9, 0), A(sin(t * 1.1 - 0.7) * 6, sin(t * 0.9 - 0.7) * 15 - w * sin(g - 0.7) * 12, 0)
			p.armR, p.armL = A(sin(t * 1.6) * 4 + w * sin(g * 2) * 4, 0, 0), A(sin(t * 1.6 + 0.3) * 4 + w * sin(g * 2) * 4, 0, 0)
			p.loot = T(0, sin(t * 1.6) * 0.06 + w * math.abs(sin(g)) * 0.15, 0) * A(0, 0, sin(t * 1.3) * 5)
			p.chips = T(0, sin(t * 0.8) * 0.3, 0) * A(0, t * 17 % 360, 0)
			return bob, 0
		end,
		MossAnkylo = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("MossAnkylo", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.2 + sin(t * 0.7) * 0.6 * calm, s * 3, s * 3)
			p.shell = T(0, sin(t * 0.7) * 0.06, 0) * A(0, 0, -s * 1.5)
			p.neck = A(sin(t * 0.6) * 4, sin(t * 0.4) * 13 * calm, 0)
			p.head = A(sin(t * 0.6 + 0.6) * 5 - w * 3, sin(t * 0.4 + 0.5) * 14 * calm, sin(t * 0.5) * 5)
			p.jaw = A(-1 - math.abs(sin(t * 2.4)) * 7, 0, sin(t * 2.4) * 3)
			-- the club swings low and slow; now and then it is lifted as a reminder
			local lift = math.max(0, sin(t * 0.5)) ^ 6 * calm
			p.tailA = A(lift * 14 + sin(t * 0.8) * 2, sin(t * 0.7) * 14 * calm - s * 8, 0)
			p.tailB = A(lift * 12 + sin(t * 0.8 - 0.5) * 2, sin(t * 0.7 - 0.6) * 17 * calm - w * sin(g - 0.7) * 10, 0)
			p.club = A(-lift * 8, sin(t * 0.7 - 1.2) * 11 * calm, sin(t * 0.6) * 6)
			p.garden = A(sin(t * 1.2) * 2, 0, sin(t * 0.9) * 2 - s * 2)
			p.flies = T(0, sin(t * 0.8) * 0.9, 0) * A(0, t * 21 % 360, 0)
			return bob, 0
		end,
		AmberPtero = function(t, w, p, g)
			-- wings high, so that the light falls through the amber
			local calm = 1 - w
			local beat, late = calm * sin(t * 1.7) + w * sin(g * 2), calm * sin(t * 1.7 - 0.8) + w * sin(g * 2 - 0.8)
			p.body = A(-w * 9 + sin(t * 0.9) * 4, sin(t * 0.5) * 9 * calm, sin(t * 0.7) * 6 + w * sin(g) * 6)
			p.wingAR, p.wingAL = A(0, 0, 20 + beat * 17), A(0, 0, -20 - beat * 17)
			p.wingBR, p.wingBL = A(0, 0, 8 + late * 21), A(0, 0, -8 - late * 21)
			p.neck = A(sin(t * 0.9 + 0.5) * 6 + w * 9 - beat * 3, sin(t * 0.55) * 12 * calm, 0)
			p.head = A(-sin(t * 0.9 + 0.5) * 5 + beat * 3, sin(t * 0.55 + 0.6) * 20 * calm, sin(t * 0.8) * 8)
			p.jaw = A(-2 - math.max(0, sin(t * 1.2)) ^ 4 * 16)
			p.tail = A(sin(t * 1.3) * 9 + w * 6, sin(t * 1.0) * 12, 0)
			p.footR, p.footL = A(sin(t * 1.1) * 4 - w * 9, 0, 0), A(sin(t * 1.1) * 4 - w * 9, 0, 0)
			p.lamp = A(sin(t * 1.1 - 0.4) * 9 - w * 16, sin(t * 0.7) * 20, sin(t * 0.9) * 8)
			return 1.2 + sin(t * 1.7 - 1.4) * 0.6 * calm - beat * 0.7 * w, 0
		end,
		BloomTops = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("BloomTops", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.3 + sin(t * 0.8) * 0.8 * calm, 0, s * 2.6)
			-- shakes his head at the bees, and the petals ripple
			local no = math.max(0, sin(t * 0.5)) ^ 5 * calm
			p.neck = A(sin(t * 0.6) * 3 - w * 3, sin(t * 0.4) * 9 * calm + no * sin(t * 5) * 7, 0)
			p.head = A(sin(t * 0.6 + 0.7) * 4 + w * sin(g * 2 - 0.5) * 3, sin(t * 0.4 + 0.4) * 11 * calm + no * sin(t * 5 - 0.5) * 6, sin(t * 0.5) * 4)
			p.frill = A(sin(t * 0.9) * 3 - no * 4 - w * 3, 0, no * sin(t * 5 - 1.2) * 5)
			p.jaw = A(-1 - math.abs(sin(t * 1.9)) * 6, 0, sin(t * 1.9) * 2)
			p.tailA, p.tailB = A(sin(t * 0.9) * 4, sin(t * 0.8) * 12 - s * 6, 0), A(sin(t * 0.9 - 0.7) * 6, sin(t * 0.8 - 0.7) * 17 - w * sin(g - 0.7) * 9, 0)
			p.garland = A(sin(t * 1.0) * 1.5, 0, s * 2)
			p.bees = T(0, sin(t * 1.9) * 0.7, 0) * A(0, sin(t * 0.7) * 24, sin(t * 1.3) * 4)
			return bob, 0
		end,
		Cloudneck = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("Cloudneck", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.2 + sin(t * 0.7) * 0.7 * calm, 0, s * 2.4)
			p.neckA = A(sin(t * 0.5) * 3 + w * sin(g * 2 - 0.5) * 2 - w * 3, sin(t * 0.35) * 7 * calm, -s * 2 + sin(t * 0.4) * 2)
			p.neckB = A(sin(t * 0.5 - 0.6) * 4 + w * sin(g * 2 - 1) * 2, sin(t * 0.35 - 0.4) * 9 * calm, sin(t * 0.4 - 0.6) * 3)
			-- looks up every so often. Yes, still raining
			local up = math.max(0, sin(t * 0.42)) ^ 6 * calm
			p.head = A(up * 21 - sin(t * 0.5 - 1.1) * 4, sin(t * 0.35 - 0.8) * 15 * calm * (1 - up), sin(t * 0.6) * 4)
			p.jaw = A(-1 - math.abs(sin(t * 1.7)) * 8, 0, sin(t * 1.7) * 3)
			p.hat = T(0, up * 0.05, 0) * A(sin(t * 0.9) * 1.5 - up * 5, 0, sin(t * 0.7) * 2)
			p.scarf = A(sin(t * 1.2) * 4 - w * 6, sin(t * 0.8) * 8, sin(t * 1.0) * 4)
			p.tailA, p.tailB = A(sin(t * 0.7) * 4, sin(t * 0.6) * 12 - s * 5, 0), A(sin(t * 0.7 - 0.7) * 6, sin(t * 0.6 - 0.7) * 17 - w * sin(g - 0.7) * 8, 0)
			p.woods = A(sin(t * 0.9) * 1, 0, sin(t * 0.7) * 1 - s)
			p.cloud = T(sin(t * 0.35) * 0.9 * calm, sin(t * 0.6) * 0.3, 0)
			p.rain = T(sin(t * 0.35) * 0.9 * calm, 0.6 - t * 6 % 1.3, 0)
			return bob, 0
		end,
		FossilTyrant = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("FossilTyrant", TWO, w, g, p)
			p.hips = A(sin(t * 0.6) * 0.8 * calm + w * sin(g * 2) * 1.2 - w * 1.5, w * s * 3, w * sin(g) * 2.6)
			p.ribs = A(sin(t * 0.8) * 1.2, sin(t * 0.35) * 3 * calm - w * s * 2, -w * sin(g) * 1.4)
			-- it still beats
			local pulse = math.max(0, sin(t * 2.2)) ^ 8
			p.heart = T(0, pulse * 0.35 + sin(t * 0.8) * 0.2, -pulse * 0.3) * A(0, sin(t * 0.5) * 9, 0)
			local roar = math.max(0, sin(t * 0.4)) ^ 7 * calm
			p.neck = A(sin(t * 0.8 + 0.5) * 2 + roar * 12 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.35 + 0.3) * 8 * calm, 0)
			p.skull = A(-sin(t * 0.8 + 0.5) * 2 + roar * 7 - w * sin(g * 2 - 0.5) * 2, sin(t * 0.35 + 0.7) * 12 * calm * (1 - roar), sin(t * 0.5) * 3 + roar * sin(t * 8) * 1.5)
			p.jaw = A(-2 - roar * 24 - math.max(0, sin(t * 1.1)) ^ 3 * 5)
			p.bird = T(0, math.max(0, sin(t * 0.9)) ^ 6 * 0.9 + roar * 2.2, 0) * A(0, sin(t * 0.8) * 30, 0)
			p.tailA = A(sin(t * 0.6) * 2 - roar * 5, sin(t * 0.5) * 6 * calm - w * s * 4, 0)
			p.tailB = A(sin(t * 0.6 - 0.6) * 3, sin(t * 0.5 - 0.6) * 9 * calm - w * sin(g - 0.6) * 5, 0)
			p.tailC = A(sin(t * 0.6 - 1.2) * 4, sin(t * 0.5 - 1.2) * 13 * calm - w * sin(g - 1.2) * 7, 0)
			-- if only he could reach
			local scratch = math.max(0, sin(t * 0.5 + 2)) ^ 3 * calm
			p.armR, p.clawR = A(scratch * 16 + sin(t * 1.0) * 3, 0, 0), A(scratch * (10 + sin(t * 7) * 8), 0, 0)
			p.armL, p.clawL = A(sin(t * 1.0 + 1.4) * 5, 0, 0), A(sin(t * 1.3) * 9, 0, 0)
			p.dust = T(0, sin(t * 0.5) * 1.5, 0) * A(0, t * 9 % 360, 0)
			return bob, 0
		end,
	} :: any
end
