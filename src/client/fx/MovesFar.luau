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
		LuckyToken = function(t, w, p, g)
			-- every five seconds he tosses himself. Heads: happy. Tails: he takes it badly, until the next toss
			local bob = legs("LuckyToken", TWO, w, g, p)
			local round = t * 0.1 % 1
			local half = round * 2 % 1
			local toss = math.clamp(half / 0.32, 0, 1)
			local turned = toss * toss * (3 - 2 * toss)
			local air = sin(toss * math.pi)
			p.root = A(0, sin(t * 0.7) * 6 * (1 - w), w * sin(g) * 8 + sin(t * 1.3) * 2 * (1 - w))
			p.coin = T(0, air * 3.4 + math.abs(sin(t * 2.1)) * 0.12, 0) * A((if round < 0.5 then 0 else 180) + turned * 180, 0, 0)
			local sad = if round < 0.5 then turned else 1 - turned
			p.handR = T(0, air * 1.4 - sad * 0.8, 0) * A(sin(t * 2) * 8 + w * sin(g) * 18, 0, 12 * (1 - sad) + air * 22 + sin(t * 2.4) * 6)
			p.handL = T(0, air * 1.4 - sad * 0.8, 0) * A(sin(t * 2 + 1) * 8 - w * sin(g) * 18, 0, -12 * (1 - sad) - air * 22 - sin(t * 2.4 + 1) * 6)
			p.stars = T(0, sin(t * 0.9) * 0.4 - sad * 0.8, 0) * A(0, t * 32 % 360, 0)
			return bob, 0
		end,
		BitHound = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("BitHound", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 2, s * 2, s * 3)
			p.head = A(sin(t * 1.3) * 4 * calm + w * (sin(g * 2) * 4 - 3), sin(t * 0.6) * 20 * calm, math.max(0, sin(t * 0.47)) ^ 8 * 22 * calm)
			p.jaw = T(0, -math.abs(sin(t * 5)) * 0.16, 0)
			local flick = math.max(0, sin(t * 1.1)) ^ 10
			p.earR, p.earL = A(-flick * 14, 0, -flick * 10), A(0, 0, math.max(0, sin(t * 0.9 + 2)) ^ 10 * 14)
			p.tail = A(0, sin(t * 7) * 20, 0)
			-- what is left of the tail follows a little late, and jumps from pixel to pixel
			local frame = math.floor(t * 8)
			p.lost = T(math.round(sin(frame / 8 * 7 - 0.8) * 3) * 0.32, math.round(sin(frame * 1.7) * 1) * 0.12, 0)
			p.glitch = T(sin(frame * 12.9) * 0.5, sin(frame * 37.7) * 0.5, sin(frame * 78.2) * 0.5)
			return bob, 0
		end,
		PrizeCrane = function(t, w, p, g)
			local calm = 1 - w
			local bob = legs("PrizeCrane", TWO, w, g, p)
			p.body = A(sin(t * 0.8) * 1 * calm - w * 2, w * sweep(g) * 4, w * sin(g) * 4)
			-- lines it up, reaches down, closes on nothing, comes up and looks at what it hasn't got
			local round = t * 0.09 % 1
			local dip = math.clamp(sin((round - 0.25) * 2 * math.pi) * 2, 0, 1) * calm
			dip = dip * dip * (3 - 2 * dip)
			local aim = sin(t * 0.8) * (1 - dip)
			p.neckA = A(dip * 9 + sin(t * 0.6) * 2 + w * sin(g * 2) * 4, aim * 12 * calm, 0)
			p.neckB = A(-dip * 14 - sin(t * 0.6) * 2 - w * sin(g * 2) * 5, aim * 10 * calm, 0)
			p.head = A(dip * 6 + w * sin(g * 2) * 2, sin(t * 0.8 + 0.6) * 16 * calm * (1 - dip), sin(t * 0.9) * 4)
			local shut = math.clamp((round - 0.5) * 9, 0, 1) - math.clamp((round - 0.85) * 7, 0, 1)
			local open = 6 + dip * 22 - shut * 20 * calm
			p.prongA = A(open, 0, 0)
			p.prongB = A(-open * 0.6, 0, open * 0.7)
			p.prongC = A(-open * 0.6, 0, -open * 0.7)
			-- somebody else is at the controls. Or nobody
			p.stick = A(sin(t * 2.3) * 13, 0, sin(t * 1.9) * 13)
			p.toys = T(0, math.abs(sin(t * 1.5)) * 0.06 + w * math.abs(sin(g)) * 0.16, 0) * A(0, sin(t * 0.5) * 3, 0)
			p.lights = CFrame.identity
			p.tail = A(sin(t * 1.4) * 5 - w * 8, sin(t * 1.1) * 13, 0)
			return bob, 0
		end,
		BassGorilla = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("BassGorilla", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.5 + sin(t * 0.9) * 0.8 * calm, 0, s * 3)
			-- the beat: always in the cones, sometimes in the fists
			local pump = math.max(0, sin(t * 6)) ^ 3
			p.cones = T(0, 0, -pump * 0.34)
			local drum = math.clamp(sin(t * 0.55) * 3 - 1.6, 0, 1) * calm
			p.chest = A(sin(t * 0.9) * 1.5 + drum * 7 + pump * 0.6, sin(t * 0.5) * 4 * calm, -s * 2)
			p.legFR *= A(drum * (30 + sin(t * 7) * 4), 0, drum * -4)
			p.legFL *= A(drum * (30 + sin(t * 7 + math.pi) * 4), 0, drum * 4)
			p.shinFR = (if w > 0 then p.shinFR else CFrame.identity) * A(drum * (24 + sin(t * 7) * 5), 0, 0)
			p.shinFL = (if w > 0 then p.shinFL else CFrame.identity) * A(drum * (24 + sin(t * 7 + math.pi) * 5), 0, 0)
			p.head = A(sin(t * 3) * 4 + drum * 9 - w * 2, sin(t * 0.6) * 15 * calm, sin(t * 1.5) * 4)
			p.jaw = A(-2 - drum * 12 - math.abs(sin(t * 1.5)) * 3)
			p.bars = T(0, sin(math.floor(t * 9) * 2.3) * 0.08, 0)
			p.deck = T(0, pump * 0.06, 0)
			p.reels = CFrame.identity
			p.waves = T(0, 0, 1.3 - t * 2.6 % 1.3)
			p.notes = T(0, sin(t * 1.6) * 0.8, 0) * A(0, sin(t * 0.6) * 24, sin(t * 1.9) * 5)
			return bob, 0
		end,
		VendingGolem = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("VendingGolem", TWO, w, g, p)
			p.body = A(sin(t * 0.8) * 1 * calm - w * 3, w * s * 5, w * sin(g) * 5 + sin(t * 0.6) * 1.2 * calm)
			-- clunk: he shakes himself, and out it rolls
			local round = t * 0.12 % 1
			local out = math.clamp((round - 0.3) * 6, 0, 1) - math.clamp((round - 0.86) * 9, 0, 1)
			local shake = math.max(0, 1 - math.abs(round - 0.26) * 16) * calm
			p.cans = T(sin(t * 20) * shake * 0.07, 0, 0)
			p.flap = A(-out * 34, 0, 0)
			p.drink = T(0, 0.1, (1 - out) * 2.1) * A(0, 0, out * 70)
			p.face = T(0, sin(t * 1.4) * 0.05, 0)
			p.mouth = T(0, out * 0.12 - shake * 0.12, 0)
			p.sign = A(sin(t * 1.3) * 3 - w * 4, sin(t * 0.8) * 24, sin(t * 1.0) * 5 + w * sin(g - 0.6) * 6)
			p.armR, p.foreR = A(sin(t * 0.9) * 3 + w * s * 16, 0, 3 + sin(t * 0.8) * 2 + shake * 8), A(14 * calm + sin(t * 0.9 + 0.7) * 8, 0, 0)
			p.gift = A(sin(t * 1.2) * 5, 0, sin(t * 1.5) * 5)
			p.armL, p.foreL = A(sin(t * 0.9 + 1.2) * 3 - w * s * 16, 0, -3 - sin(t * 0.8 + 1) * 2 - shake * 8), A(sin(t * 1.1) * 7, 0, 0)
			p.bubbles = T(0, t * 1.1 % 1.6, 0) * A(0, t * 22 % 360, 0)
			return bob, 0
		end,
		FinalBoss = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("FinalBoss", TWO, w, g, p)
			p.body = A(sin(t * 0.7) * 1 * calm - w * 2, w * s * 4, w * sin(g) * 3 + sin(t * 0.5) * 0.8 * calm)
			p.screen = T(sin(math.floor(t * 5) * 12.9) * 0.05, 0, 0)
			-- pixels don't glide: the eyes look left, right, and at you
			local look = math.round(sin(t * 0.8) * 1.4) * 0.72
			local blink = if t * 0.23 % 1 > 0.97 then 0.5 else 0
			p.eyeR, p.eyeL = T(look, -blink, blink), T(look, -blink, blink)
			local laugh = math.max(0, sin(t * 0.45)) ^ 5 * calm
			p.jaw = T(0, -math.abs(sin(t * 9)) * laugh * 0.8, 0)
			p.panel = CFrame.identity
			p.stickR, p.stickL = A(sin(t * 2.1) * 12, 0, sin(t * 1.7) * 12), A(sin(t * 1.9 + 1) * 12, 0, sin(t * 2.3 + 1) * 12)
			p.marquee = T(0, laugh * math.abs(sin(t * 9)) * 0.2, 0)
			p.slots = CFrame.identity
			-- raises the mallet, lets everybody look at it, puts it down again
			local raise = math.clamp(sin(t * 0.4 + 2) * 2.2 - 0.6, 0, 1) * calm
			raise = raise * raise * (3 - 2 * raise)
			p.armR = A(raise * 24 + sin(t * 0.8) * 2 + w * s * 12, 0, 3 + raise * 9)
			p.foreR = A(raise * 28 + sin(t * 0.8 + 0.6) * 3, 0, 0)
			p.mallet = A(-raise * 30 - sin(t * 0.8) * 2 - w * s * 6, 0, raise * 6)
			p.armL, p.foreL = A(sin(t * 0.8 + 1.4) * 3 - w * s * 14, 0, -4 - sin(t * 0.7) * 3 - laugh * 8), A(laugh * 20 + sin(t * 0.9) * 4, 0, 0)
			p.tickets = A(sin(t * 1.2) * 6 - w * 5, sin(t * 0.8) * 10, sin(t * 1.0) * 7)
			p.bar = T(0, sin(t * 0.9) * 0.6 + bob * 0.5, 0)
			p.tail = A(sin(t * 0.7) * 2 - w * 3, sin(t * 0.6) * 6 - w * s * 5, 0)
			p.bits = T(0, sin(t * 0.6) * 1.8, 0) * A(0, t * 13 % 360, 0)
			return bob, 0
		end,
		BunnySlippers = function(t, w, p, g)
			-- a foot each: one stands and is carried back by the ground, the other hops past it
			local calm, stride = 1 - w, gait.BunnySlippers.stride
			local function foot(off: number): (number, number, number)
				local at = (g / (2 * math.pi) + off) % 1
				if at < 0.5 then
					return stride * (at - 0.25), 0, 0
				end
				local up = (at - 0.5) * 2
				return stride * (0.25 - up * 0.5), sin(up * math.pi), cos(up * math.pi)
			end
			-- standing still the left one creeps forward for a look; the right one shakes
			local dare = math.max(0, sin(t * 0.6)) ^ 3 * calm
			local zl, upl, tiltl = foot(0)
			local zr, upr, tiltr = foot(0.5)
			p.slipL = T(0, upl * 1.7 * w, zl * w - dare * 1.8) * A(tiltl * upl * 14 * w + dare * 5, sin(t * 0.7) * 8 * calm, 0)
			p.slipR = T(sin(t * 19) * 0.05 * dare, upr * 1.7 * w, zr * w + dare * 0.5) * A(tiltr * upr * 14 * w, -6 * dare + sin(t * 0.5) * 6 * calm, 0)
			p.faceL = A(sin(t * 1.3) * 4 + dare * 7, sin(t * 0.9) * 13 * calm, sin(t * 1.1) * 5)
			p.faceR = A(sin(t * 1.1 + 1) * 4 - dare * 9, sin(t * 0.8 + 2) * 15 * calm + dare * 10, sin(t * 1.4) * 4)
			local flopL, flopR = upl * w * 18, upr * w * 18
			p.earAL, p.earBL = A(sin(t * 1.7) * 4 - flopL + dare * 6, 0, sin(t * 1.2) * 5), A(sin(t * 1.7 + 0.8) * 4 - flopL + dare * 6, 0, -sin(t * 1.2 + 0.8) * 5)
			p.earAR, p.earBR = A(sin(t * 1.5) * 4 - flopR - dare * 24, 0, sin(t * 1.3) * 5), A(sin(t * 1.5 + 0.8) * 4 - flopR - dare * 20, 0, -sin(t * 1.3 + 0.8) * 5)
			p.tailL, p.tailR = A(0, sin(t * 5) * 14 * (0.3 + dare), 0), A(0, sin(t * 3) * 6, 0)
			return 0, 0
		end,
		OddSock = function(t, w, p, g)
			-- looks left, looks right, looks into its own end. Not there either
			local calm = 1 - w
			local round = t * 0.09 % 1
			local back = math.clamp(sin((round - 0.55) * 2 * math.pi) * 2.2 - 0.6, 0, 1) * calm
			back = back * back * (3 - 2 * back)
			local seek = sin(t * 0.75) * calm * (1 - back)
			p.coil = T(sin(g) * w * 0.7, 0, 0) * A(0, w * cos(g) * 18 + sin(t * 0.5) * 5, 0)
			p.tip = A(back * 12, sin(t * 0.8) * 9 - w * cos(g - 0.8) * 14, 0)
			p.neckA = A(sin(t * 0.9) * 3 - w * 5, seek * 15 - w * cos(g - 0.5) * 13 - back * 26, w * sin(g - 0.9) * 8)
			p.neckB = A(sin(t * 0.9 - 0.7) * 5 - back * 8, seek * 17 - w * cos(g - 1) * 10 - back * 28, w * sin(g - 1.4) * 7)
			p.head = A(sin(t * 0.9 - 1.4) * 5 - back * 20 + w * 5, seek * 17 - back * 24, math.max(0, sin(t * 0.43)) ^ 6 * 16 * calm)
			p.jaw = A(-2 - math.max(0, sin(t * 1.3)) ^ 3 * 14)
			p.tongue = T(0, 0, 0.7 - math.max(0, sin(t * 2.6)) ^ 2 * 0.9) * A(sin(t * 9) * 6, 0, 0)
			p.tag = A(0, sin(t * 1.4) * 14, sin(t * 1.1) * 8 - w * 7)
			p.moths = T(0, sin(t * 1.5) * 0.7, 0) * A(0, t * 38 % 360, 0)
			return 0, 0
		end,
		SheetGhost = function(t, w, p, g)
			-- floats, and moves its shoes so that nobody notices
			local calm = 1 - w
			p.top = A(-w * 8 + sin(t * 0.9) * 3 * calm, sin(t * 0.5) * 10 * calm, sin(t * 0.8) * 4 + w * sin(g) * 4)
			p.skirt = A(w * 7 + sin(t * 0.9 - 0.7) * 4, sin(t * 0.6) * 7, sin(t * 0.8 - 0.7) * 4 - w * sin(g - 0.6) * 4)
			p.hem = A(w * 8 + sin(t * 0.9 - 1.4) * 5, sin(t * 0.6 - 0.7) * 9, sin(t * 0.8 - 1.4) * 5)
			local blink = if t * 0.27 % 1 > 0.96 then -0.18 else 0
			p.eyes = T(sin(t * 0.8) * 0.16, sin(t * 1.1) * 0.1 + blink, 0)
			-- "wooooh". The torch goes up under the chin
			local boo = math.max(0, sin(t * 0.55)) ^ 4 * calm
			p.armR = A(sin(t * 1.1) * 5 + boo * 26, 0, 4 + sin(t * 0.9) * 4 + boo * 7)
			p.armL = A(sin(t * 1.1 + 1) * 5 + boo * 24, 0, -4 - sin(t * 0.9 + 1) * 4 - boo * 9)
			p.torch = A(boo * 26 + sin(t * 1.3) * 5, 0, 0)
			p.bear = A(sin(t * 1.2 - 0.6) * 9 - w * 14, sin(t * 0.9) * 10, sin(t * 1.4) * 9)
			p.shoeR, p.shoeL = A(sin(t * 1.6) * 8 * calm + w * sin(g) * 26, 0, 0), A(sin(t * 1.6 + 1.7) * 8 * calm - w * sin(g) * 26, 0, 0)
			p.crown = A(sin(t * 0.9 + 0.6) * 3, 0, sin(t * 0.8 + 0.6) * 5)
			return 0.9 + sin(t * 1.2) * 0.5, 0
		end,
		QuiltHippo = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("QuiltHippo", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.4 + sin(t * 0.7) * 0.8 * calm, 0, s * 3.4)
			-- the yawn: slow, enormous, catching
			local round = t * 0.085 % 1
			local yawn = if round > 0.3 and round < 0.75 then sin((round - 0.3) / 0.45 * math.pi) ^ 2 * calm else 0
			p.neck = A(sin(t * 0.6) * 3 + yawn * 12 - w * 3, sin(t * 0.35) * 8 * calm * (1 - yawn), 0)
			p.head = A(sin(t * 0.6 + 0.7) * 3 + yawn * 17, sin(t * 0.35 + 0.4) * 9 * calm * (1 - yawn), sin(t * 0.5) * 3)
			p.jaw = A(-2 - yawn * 38 - math.abs(sin(t * 0.8)) * 3)
			local flick = math.max(0, sin(t * 1.2)) ^ 10
			p.earR, p.earL = A(0, 0, -flick * 26 - yawn * 16), A(0, 0, math.max(0, sin(t * 1.1 + 1)) ^ 10 * 26 + yawn * 16)
			p.cap = A(-yawn * 7 + sin(t * 0.8) * 2, 0, sin(t * 0.9) * 3 + s * 3)
			p.bob = A(sin(t * 1.4) * 9 - w * 7, 0, sin(t * 1.1) * 12 + s * 8)
			p.tail = A(sin(t * 1.3) * 8, sin(t * 2.6) * 22, 0)
			p.load = A(w * sin(g * 2 - 0.7) * 2, 0, -s * 3 + sin(t * 0.7) * 1)
			p.zzz = T(sin(t * 0.8) * 0.5, t * 0.8 % 2 - 1 + yawn * 1.5, 0) * A(0, sin(t * 0.7) * 9, sin(t * 0.9) * 7)
			return bob, 0
		end,
		TeddyKnight = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("TeddyKnight", TWO, w, g, p)
			-- nine years without sleep: he nods, he starts, he stands to attention
			local round = t * 0.075 % 1
			local nod = math.clamp((round - 0.35) * 3.2, 0, 1) - math.clamp((round - 0.8) * 14, 0, 1)
			nod = math.max(0, nod) * calm
			p.hips = A(0, w * s * 5, w * sin(g) * 3)
			p.torso = A(sin(t * 0.8) * 1.5 - w * 4 - nod * 7, w * s * 3, w * sin(g) * 3 + nod * 4)
			p.head = A(sin(t * 0.8 + 0.6) * 2 - nod * 20 + w * 3, sin(t * 0.45) * 16 * calm * (1 - nod), nod * 11 + sin(t * 0.6) * 2)
			p.helm = T(0, w * math.abs(sin(g)) * 0.2, 0) * A(-nod * 7, sin(t * 0.7) * 4, sin(t * 0.9) * 2)
			p.jaw = T(0, sin(t * 0.9) * 0.05, 0)
			p.armR, p.foreR = A(sin(t * 0.7) * 2 + w * s * 11, 0, 2 + sin(t * 0.6) * 1.5), A(-w * s * 4, 0, 0)
			p.lance = A(-w * s * 7 - sin(t * 0.7) * 2 + nod * 6, 0, -2 - sin(t * 0.6) * 1.5 - nod * 6)
			p.armL, p.foreL = A(-w * s * 15 + sin(t * 0.8 + 1) * 3 - nod * 5, 0, -3 - sin(t * 0.7 + 1) * 2), A(sin(t * 0.8) * 4 - nod * 8, 0, 0)
			p.shield = A(sin(t * 0.9) * 3, 0, sin(t * 0.7) * 5)
			p.cape = A(-w * 13 - sin(t * 0.9) * 3 - 2, sin(t * 0.7) * 3, w * sin(g - 0.8) * 4)
			p.fluff = T(0, sin(t * 0.7) * 0.8, 0) * A(0, t * 16 % 360, 0)
			return bob, 0
		end,
		UnderBed = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("UnderBed", PAIRS, w, g, p)
			-- was that a child? He ducks, peers out, breathes again
			local round = t * 0.07 % 1
			local duck = math.clamp(sin((round - 0.2) * 2 * math.pi) * 2.4 - 0.7, 0, 1) * calm
			duck = duck * duck * (3 - 2 * duck)
			p.body = T(0, -duck * 1.6 + sin(t * 0.8) * 0.3 * calm, 0) * A(w * sin(g * 2) * 1.2 + sin(t * 0.8) * 0.5 * calm, 0, s * 2.4)
			p.belly = T(0, sin(t * 0.8 + 0.5) * 0.3, 0)
			p.head = T(0, -duck * 1.4, duck * 2.2) * A(sin(t * 0.7) * 3 - duck * 9 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.4) * 12 * calm * (1 - duck), sin(t * 0.5) * 4)
			p.jaw = A(-1 - math.max(0, sin(t * 0.9)) ^ 3 * 9 * (1 - duck) - duck * (2 + math.abs(sin(t * 11)) * 3))
			-- the big eyes look one way, the small ones the other
			p.eyesA = T(sin(t * 0.6) * 0.35, sin(t * 0.9) * 0.2 + duck * 0.5, 0)
			p.eyesB = T(-sin(t * 0.8 + 1) * 0.3, sin(t * 1.1) * 0.25 + duck * 0.3, 0)
			p.bed = A(w * sin(g * 2 - 0.6) * 1.2 + sin(t * 0.8 - 0.4) * 0.5 * calm, 0, -s * 1.4 + sin(t * 0.6) * 0.5 * calm)
			p.duvet = T(0, sin(t * 0.7) * 0.18, 0)
			p.drape = A(sin(t * 1.1) * 3 + w * 4 - duck * 6, 0, sin(t * 0.8) * 1)
			-- still asleep, whatever happens
			p.sleeper = T(0, sin(t * 0.9) * 0.22, 0) * A(0, 0, sin(t * 0.45) * 5)
			p.mobile = A(0, t * 15 % 360, 0)
			p.tailA, p.tailB = A(sin(t * 0.7) * 5 - duck * 9, sin(t * 0.8) * 10 * calm - s * 6, 0), A(sin(t * 0.7 - 0.7) * 8 - duck * 12, sin(t * 0.8 - 0.7) * 15 * calm - w * sin(g - 0.7) * 9, 0)
			p.lampy = CFrame.identity
			p.toys = T(0, sin(t * 0.5) * 1.6, 0) * A(0, t * 9 % 360, 0)
			return bob, 0
		end,
		MaracaMeerkat = function(t, w, p, g)
			-- keeps watch, sees something, sounds the alarm. It was nothing
			local calm = 1 - w
			local alarm = math.max(0, sin(t * 0.62)) ^ 4 * calm
			local look = sin(t * 0.8) * calm * (1 - alarm)
			p.body = A(sin(t * 1.2) * 1.5 - w * 6 + alarm * 4, w * sweep(g) * 8 + look * 6, w * sin(g) * 6)
			p.head = A(sin(t * 1.2 + 0.5) * 2 + w * 5 + alarm * 8, look * 34, sin(t * 0.9) * 4 * calm)
			p.jaw = A(-alarm * 24 * (0.6 + 0.4 * sin(t * 9)))
			p.earR, p.earL = A(0, -alarm * 12, sin(t * 1.6) * 5), A(0, alarm * 12, -sin(t * 1.6) * 5)
			p.collar = A(sin(t * 2.2) * 3, sin(t * 1.4) * 8, w * sin(g - 0.6) * 5 + alarm * sin(t * 12) * 4)
			p.armR, p.armL = A(w * sin(g) * 22 + alarm * 30 + sin(t * 1.4) * 4, 0, 3 + sin(t * 1.1) * 3), A(-w * sin(g) * 22 + alarm * 26 + sin(t * 1.4 + 1) * 4, 0, -3 - sin(t * 1.1 + 1) * 3)
			local rattle = 0.18 + alarm * 0.82
			p.maracaR, p.maracaL = A(sin(t * 12) * 17 * rattle + w * sin(g * 2) * 12, 0, sin(t * 12) * 9 * rattle), A(-sin(t * 12) * 17 * rattle - w * sin(g * 2) * 12, 0, sin(t * 12) * 9 * rattle)
			p.tailA, p.tailB = A(sin(t * 1.0) * 5, sin(t * 1.3) * 14 - w * sin(g) * 8, 0), A(sin(t * 1.0 - 0.7) * 7, sin(t * 1.3 - 0.7) * 18 - w * sin(g - 0.7) * 10, 0)
			p.beat = T(0, sin(t * 2.4) * 0.35 + alarm * 0.8, 0) * A(0, sin(t * 0.8) * 16, 0)
			return legs("MaracaMeerkat", TWO, w, g, p), 0
		end,
		SqueezeCroc = function(t, w, p, g)
			-- breathes in: the bellows open. Breathes out: a chord
			local calm = 1 - w
			local air = calm * sin(t * 0.95) + w * sin(g * 2) * 0.7
			local bend = w * sin(g) * 5 + sin(t * 0.5) * 3 * calm
			p.front, p.back = T(0, 0, -air * 0.55) * A(0, bend, 0), T(0, 0, air * 0.55) * A(0, -bend, 0)
			p.foldA, p.foldB, p.foldC = T(-bend * 0.03, 0, -air * 0.34) * A(0, bend * 0.6, 0), T(-bend * 0.05, 0, 0), T(-bend * 0.03, 0, air * 0.34) * A(0, -bend * 0.6, 0)
			crawl("SqueezeCroc", PAIRS, w, g, p)
			local grin = math.max(0, sin(t * 0.7)) ^ 3 * calm
			p.head = A(sin(t * 0.95 + 0.4) * 3 + grin * 9, bend * 0.8 + sin(t * 0.5 - 0.5) * 11 * calm, sin(t * 0.8) * 3)
			p.jaw = A(-3 - grin * 20 - math.max(0, -air) * 7)
			p.lids = T(0, math.max(0, sin(t * 0.6)) ^ 8 * -0.32, 0)
			p.tailA, p.tailB = A(sin(t * 0.8) * 2, sin(t * 0.9) * 9 * calm - w * sin(g - 0.5) * 13, 0), A(sin(t * 0.8 - 0.7) * 3, sin(t * 0.9 - 0.8) * 14 * calm - w * sin(g - 1.2) * 19, 0)
			p.tune = T(0, air * 0.6 + sin(t * 1.3) * 0.3, 0) * A(0, sin(t * 0.5) * 14, sin(t * 1.1) * 4)
			return 0, 0
		end,
		HarpGazelle = function(t, w, p, g)
			local calm = 1 - w
			local bob = legs("HarpGazelle", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.6, 0, sin(t * 0.9) * 0.6 * calm)
			-- tilts its head until the wind finds the strings, then stands quite still
			local listen = math.max(0, sin(t * 0.48)) ^ 4 * calm
			p.neck = A(sin(t * 0.8) * 2.5 + w * (sin(g * 2) * 4 - 6) + listen * 5, sin(t * 0.42) * 11 * calm * (1 - listen), 0)
			p.head = A(sin(t * 0.8 + 0.6) * 3 - w * sin(g * 2) * 3 + w * 4, sin(t * 0.42 + 0.4) * 18 * calm * (1 - listen), listen * 15 + sin(t * 0.6) * 2)
			local flick = math.max(0, sin(t * 1.9)) ^ 10
			p.earR, p.earL = A(0, -flick * 26, sin(t * 1.0) * 6 + listen * 14), A(0, flick * 26, -sin(t * 1.0) * 6 - listen * 14)
			p.harp = CFrame.identity
			local hum = 0.025 + 0.06 * math.max(listen, w * raised(g * 2))
			p.strings = T(sin(t * 41) * hum, 0, sin(t * 33) * hum)
			p.tail = A(sin(t * 2.2) * 8, sin(t * 5) * 18 * (0.4 + 0.6 * flick), 0)
			p.song = T(0, sin(t * 1.1) * 0.5 + listen * 0.9, 0) * A(0, sin(t * 0.6) * 20, 0)
			return bob, 0
		end,
		TimpaniRhino = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("TimpaniRhino", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 1.4 + sin(t * 0.7) * 0.6 * calm, 0, s * 3)
			-- one solemn stroke of the mallet, then he waits a few bars
			local round = t * 0.16 % 1
			local lift = if round < 0.3 then sin(round / 0.3 * math.pi) ^ 2 * calm else 0
			local hit = if round > 0.24 and round < 0.5 then sin((round - 0.24) / 0.26 * math.pi) ^ 2 * calm else 0
			p.neck = A(sin(t * 0.7) * 1.5 + lift * 10 - hit * 9 + w * sin(g * 2) * 2.5 - w * 3, sin(t * 0.4) * 7 * calm * (1 - lift), 0)
			p.head = A(sin(t * 0.7 + 0.6) * 2 + lift * 13 - hit * 15 + w * sin(g * 2 - 0.5) * 3, sin(t * 0.4 + 0.4) * 9 * calm * (1 - lift), sin(t * 0.5) * 3)
			p.jaw = A(-1 - math.abs(sin(t * 1.1)) * 6)
			local flick = math.max(0, sin(t * 1.4)) ^ 10
			p.earR, p.earL = A(flick * 14, 0, sin(t * 0.9) * 6 - flick * 16), A(0, 0, -sin(t * 0.9 + 1) * 6)
			p.tail = A(sin(t * 1.3) * 6, 0, sin(t * 2.2) * 24)
			p.drums = A(0, 0, -s * 1.4)
			-- the birds hop in turn, in time with his feet when he walks
			local a, b = calm * math.abs(sin(t * 2.7)) + w * math.abs(sin(g)), calm * math.abs(cos(t * 2.7)) + w * math.abs(cos(g))
			p.birdA = T(0, a * 0.75, 0) * A(-8 + a * 20, sin(t * 0.7) * 25, 0)
			p.birdB = T(0, b * 0.75, 0) * A(-8 + b * 20, sin(t * 0.7 + 2) * 25, 0)
			p.boom = T(0, 0.1 + 0.18 * math.max(1 - a, 1 - b), 0)
			return bob, 0
		end,
		CelloGiraffe = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("CelloGiraffe", PAIRS, w, g, p)
			-- one long note, down bow, up bow
			local bow = sin(t * 0.85)
			p.body = A(w * sin(g * 2) * 1.2 + sin(t * 0.6) * 0.5 * calm, 0, s * 2.2 + bow * 0.7 * calm)
			-- the strings run from his chest to his chin: the neck hardly bends, the head does the feeling
			p.neck = A(sin(t * 0.5) * 1 + w * sin(g * 2 - 0.4) * 1.4, 0, -s * 1.4 + bow * 0.8 * calm)
			p.head = A(sin(t * 0.85 + 0.6) * 5 - 2 + w * sin(g * 2 - 0.9) * 3, sin(t * 0.38) * 19 * calm, bow * 8 * calm + sin(t * 0.6) * 2)
			p.jaw = A(-1 - math.max(0, sin(t * 0.85 + 0.9)) * 7, sin(t * 1.7) * 3, 0)
			local flick = math.max(0, sin(t * 1.5)) ^ 10
			p.earR, p.earL = A(0, -flick * 22, sin(t * 1.0) * 6), A(0, flick * 22, -sin(t * 1.0 + 0.7) * 6)
			local hum = 0.02 + 0.045 * math.abs(cos(t * 0.85)) * (0.4 + 0.6 * calm)
			p.strings = T(sin(t * 37) * hum, 0, 0)
			p.tail = A(sin(t * 0.85 + 0.4) * 5 + w * 5, bow * 14 - s * 5, 0)
			p.bow = A(0, bow * 9, cos(t * 0.85) * 12 + s * 6)
			p.song = T(0, sin(t * 0.85) * 0.7, 0) * A(0, sin(t * 0.45) * 17, 0)
			return bob, 0
		end,
		GrandMaestro = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("GrandMaestro", PAIRS, w, g, p)
			-- silence, a breath, and then all of it at once
			local round = t * 0.065 % 1
			local breath = if round > 0.3 and round < 0.52 then sin((round - 0.3) / 0.22 * math.pi) ^ 2 * calm else 0
			local sing = if round > 0.46 and round < 0.86 then math.min(1, sin((round - 0.46) / 0.4 * math.pi) * 1.5) * calm else 0
			sing = sing * sing * (3 - 2 * sing)
			local shake = sing * sin(t * 13)
			p.body = T(0, breath * 0.5, 0) * A(w * sin(g * 2) * 1.2 + sin(t * 0.7) * 0.5 * calm + breath * 1.5, 0, s * 2.2)
			p.coat = T(0, breath * 0.25, 0) * A(0, 0, -s * 0.8)
			p.tailsR, p.tailsL = A(-3 - w * 9 + sin(t * 0.9) * 3 + s * 5, sin(t * 0.7) * 3, 0), A(-3 - w * 9 + sin(t * 0.9 + 0.8) * 3 - s * 5, sin(t * 0.7 + 0.8) * 3, 0)
			p.organ = A(w * sin(g * 2 - 0.5) * 0.9 + shake * 0.35, 0, -s * 1 + shake * 0.3)
			p.steam = T(0, sin(t * 1.3) * 0.5 + sing * 3.2, 0) * A(0, sin(t * 0.6) * 5, 0)
			p.head = A(sin(t * 0.7) * 2.5 - breath * 7 + sing * 13 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.38) * 13 * calm * (1 - sing), sin(t * 0.5) * 3 + shake * 0.6)
			p.mane = A(sin(t * 0.9) * 1.2, 0, sin(t * 0.8) * 1.6 + shake * 0.7)
			p.brows = T(0, breath * 0.9 + sing * 0.7 + math.max(0, sin(t * 0.9)) ^ 6 * 0.5, 0)
			p.jaw = A(-sing * (17 + sin(t * 9) * 3))
			p.bowtie = A(0, 0, sin(t * 1.1) * 4 + s * 3)
			-- the tail beats four in a bar and is the only thing here that nobody argues with
			local beat = t * 1.4
			p.tailA = A(sin(beat * 2) * 4 + sin(t * 0.6) * 2, sin(beat) * 8 - s * 4, 0)
			p.tailB = A(sin(beat * 2 - 0.5) * 9 - 3, sin(beat - 0.5) * 11, sin(beat - 0.5) * 9)
			p.baton = A(sin(beat * 2 - 0.9) * 14 - 4, 0, sin(beat - 0.9) * 20)
			p.score = T(0, sin(t * 0.8) * 1.4 + sing * 2, 0) * A(0, t * 11 % 360, 0)
			return bob, 0
		end,
		TrickBucket = function(t, w, p, g)
			-- two quick bites at nothing, to stay in practice
			local calm = 1 - w
			local bite = math.max(0, sin(t * 0.55)) ^ 3 * calm
			local snap = bite * (0.5 - 0.5 * cos(t * 7))
			p.base = A(sin(t * 1.2) * 2 * calm - w * 4 + bite * 6, w * sweep(g) * 9 + sin(t * 0.7) * 8 * calm, w * sin(g) * 11)
			p.lid = A(-3 + sin(t * 1.6) * 3 - snap * 17 - w * math.abs(sin(g)) * 9)
			p.handle = A(sin(t * 1.4) * 5 - w * 16 + snap * 14, 0, 0)
			p.tongue = A(sin(t * 1.8) * 4 + snap * 9, sin(t * 1.3) * 15 * (1 - snap) + w * sin(g - 0.7) * 14, 0)
			p.sweets = T(0, w * math.abs(sin(g)) * 0.35 + snap * 0.3, 0) * A(0, sin(t * 0.8) * 6, 0)
			p.spill = T(0, sin(t * 1.5) * 0.45 + snap * 0.8, 0) * A(0, t * 20 % 360, 0)
			local bob = legs("TrickBucket", TWO, w, g, p)
			return bob, 0
		end,
		BroomBandit = function(t, w, p, g)
			-- steers with its hips. Now and then a look back: still nobody
			local calm = 1 - w
			local round = t * 0.1 % 1
			local back = math.clamp(sin((round - 0.55) * 2 * math.pi) * 2 - 0.5, 0, 1) * calm
			back = back * back * (3 - 2 * back)
			p.broom = A(-w * 7 + sin(t * 1.1) * 3 * calm + sin(t * 9) * 0.6 * w, sin(t * 0.6) * 9 * calm, sin(t * 0.9) * 5 + w * sin(g) * 9)
			p.straw = A(sin(t * 6) * 3 * (0.4 + w), sin(t * 4.3) * 5 * (0.4 + w), 0)
			p.body = A(w * 6 - sin(t * 1.1) * 2 * calm, 0, -sin(t * 0.9) * 4 - w * sin(g) * 7)
			p.head = A(sin(t * 1.0) * 3 - w * 2, back * 44 + sin(t * 0.7) * 12 * calm * (1 - back), sin(t * 0.8) * 4 - back * 6)
			local flick = math.max(0, sin(t * 1.6)) ^ 10
			p.earR, p.earL = A(0, 0, -flick * 18), A(0, 0, math.max(0, sin(t * 1.3 + 2)) ^ 10 * 18)
			p.hat = A(sin(t * 1.0 - 0.6) * 3 + w * 5, 0, sin(t * 0.8 - 0.6) * 4)
			p.scarf = A(sin(t * 5) * 6 * (0.4 + 0.6 * w), sin(t * 3.7) * 9, 0)
			p.tailA, p.tailB = A(sin(t * 1.4) * 6 + w * 8, sin(t * 1.1) * 14, 0), A(sin(t * 1.4 - 0.7) * 9, sin(t * 1.1 - 0.7) * 16, 0)
			p.lantern = A(sin(t * 2.3) * 12 + w * 14, 0, sin(t * 1.9) * 12)
			local frame = math.floor(t * 8)
			p.dust = T(sin(frame * 12.9) * 0.25, sin(frame * 37.7) * 0.25, sin(frame * 78.2) * 0.4 + w * 0.6)
			return sin(t * 1.3) * 0.7, 0
		end,
		TwoPlyMummy = function(t, w, p, g)
			-- the walk of the ancient dead, until he steps on himself
			local calm, s = 1 - w, sweep(g)
			local bob = legs("TwoPlyMummy", TWO, w, g, p)
			local sway = sin(t * 0.7)
			p.hips = A(0, w * s * 6, w * sin(g) * 6 + sway * 2 * calm)
			p.torso = A(sin(t * 0.9) * 2 * calm - w * 5, -w * s * 5, -w * sin(g) * 4 + sway * 2 * calm)
			-- his head sinks to one side; he notices, and puts it back
			local round = t * 0.09 % 1
			local drop = (math.clamp(round * 1.7, 0, 1) - math.clamp((round - 0.7) * 9, 0, 1)) * calm
			drop = math.max(0, drop) ^ 2
			p.head = A(sin(t * 0.8) * 3 - drop * 6, sin(t * 0.45) * 12 * calm, drop * 24 + w * sin(g + 0.4) * 6)
			p.eyes = T(sin(t * 0.8) * 0.1, sin(t * 1.3) * 0.06, 0)
			p.roll = A(sin(t * 0.8 - 0.5) * 3, sin(t * 0.6) * 16, -drop * 5)
			p.flag = A(sin(t * 1.5) * 9 + w * 14, sin(t * 1.1) * 12, 0)
			p.armR, p.armL = A(sin(t * 1.0) * 6 + w * sin(g) * 9, sin(t * 0.7) * 6, sin(t * 0.9) * 3), A(sin(t * 1.0 + 1.6) * 6 - w * sin(g) * 9, sin(t * 0.7 + 1) * 6, sin(t * 0.9 + 1) * 3)
			p.dripR, p.dripL = A(sin(t * 1.6) * 9 - w * sin(g) * 8, 0, sin(t * 1.2) * 8), A(sin(t * 1.6 + 1) * 9 + w * sin(g) * 8, 0, sin(t * 1.2 + 1) * 8)
			p.trail = A(-w * 5 + sin(t * 1.1) * 2, sin(t * 0.8) * 5 - w * sin(g - 0.6) * 11, 0)
			p.bits = T(0, sin(t * 0.7) * 0.9, 0) * A(0, t * 17 % 360, 0)
			return bob, 0
		end,
		RunawayCoach = function(t, w, p, g)
			local calm = 1 - w
			local roll = -math.deg(g) % 360
			p.wheelBR, p.wheelBL = A(roll), A(roll)
			p.wheelFR, p.wheelFL = A(roll * 2 % 360), A(roll * 2 % 360)
			-- it cannot stand still: rocks on its springs and looks for the next hill
			local rock = sin(t * 1.5) * calm
			local bump = w * math.abs(sin(g * 3)) * 0.28
			p.body = T(0, bump, rock * 0.35) * A(rock * 2.6 + w * sin(g * 3) * 1.8, 0, sin(t * 1.1) * 1.6 * calm + w * sin(g * 2 + 1) * 2.4)
			local laugh = math.max(0, sin(t * 0.6)) ^ 4 * calm
			p.jaw = A(-2 - math.abs(sin(t * 2.1)) * 5 - laugh * (9 + 5 * sin(t * 10)) - w * math.abs(sin(g * 3 - 0.5)) * 8)
			p.lampR, p.lampL = A(-rock * 7 + w * sin(g * 3 - 0.7) * 9, 0, sin(t * 1.7) * 6), A(-rock * 7 + w * sin(g * 3 - 0.9) * 9, 0, -sin(t * 1.7 + 0.8) * 6)
			-- sleeps through all of it
			p.driver = T(0, bump * 0.7 + sin(t * 1.0) * 0.08, 0) * A(-5 + sin(t * 1.0) * 4 + w * sin(g * 3 - 0.8) * 4, 0, sin(t * 0.6) * 7)
			p.whip = A(sin(t * 1.0 - 0.6) * 6, 0, sin(t * 1.3) * 5)
			p.trunk = T(0, bump * 0.6, 0) * A(-w * math.abs(sin(g * 3 - 0.4)) * 5, 0, 0)
			p.vines = A(sin(t * 1.2) * 2, sin(t * 0.7) * 5, 0)
			p.reins = A(sin(t * 1.8) * 4 + w * (9 + sin(g * 3) * 5), sin(t * 1.3) * 5, 0)
			return 0, 0
		end,
		WillowWitch = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("WillowWitch", TWO, w, g, p)
			-- a chuckle that starts in the roots
			local laugh = math.max(0, sin(t * 0.5)) ^ 4 * calm
			local shake = laugh * sin(t * 11)
			p.trunk = A(sin(t * 0.7) * 1.6 * calm - w * 5 + laugh * 5, w * s * 5, w * sin(g) * 4 + sin(t * 0.5) * 1.5 * calm)
			p.head = A(sin(t * 0.7 + 0.6) * 2.5 + laugh * 9 + shake * 1.4 + w * 4, sin(t * 0.42) * 17 * calm * (1 - laugh), sin(t * 0.55) * 5)
			p.jaw = A(-2 - laugh * 15 + shake * 3.5)
			p.brows = T(0, laugh * 0.35 + math.max(0, sin(t * 0.9 + 1)) ^ 8 * 0.3, 0)
			p.hat = A(sin(t * 0.7 - 0.2) * 2, 0, sin(t * 0.55 - 0.7) * 3 + shake * 0.8)
			local peck = math.max(0, sin(t * 1.1)) ^ 8
			p.crow = T(0, math.max(0, sin(t * 0.8 + 2)) ^ 12 * 0.5, 0) * A(-peck * 22, sin(t * 0.6) * 34, 0)
			local drag = w * sin(g - 0.8) * 5
			p.hairR, p.hairL = A(sin(t * 1.0) * 3 - w * 6, 0, sin(t * 0.8) * 3 + drag), A(sin(t * 1.0 + 0.9) * 3 - w * 6, 0, sin(t * 0.8 + 0.7) * 3 + drag)
			p.back = A(sin(t * 0.9 + 1.6) * 3 - w * 7, 0, sin(t * 0.7) * 3 + drag)
			p.armR, p.armL = A(sin(t * 0.8) * 5 + w * s * 13, 0, sin(t * 0.7) * 4), A(sin(t * 0.8 + 1.3) * 5 - w * s * 13, 0, sin(t * 0.7 + 1) * 4)
			p.foreR, p.foreL = A(sin(t * 0.8 - 0.6) * 6 + laugh * 9, 0, 0), A(sin(t * 0.8 + 0.7) * 6 + laugh * 9, 0, 0)
			p.lamp = A(sin(t * 1.7) * 10 - w * s * 8, sin(t * 0.8) * 18, sin(t * 1.4) * 9)
			p.brew = A(sin(t * 1.5 + 1) * 6 + w * s * 7, 0, sin(t * 1.2) * 6)
			p.wisps = T(0, sin(t * 0.8) * 0.9, 0) * A(0, t * 19 % 360, 0)
			return bob, 0
		end,
		CrookedManor = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("CrookedManor", PAIRS, w, g, p)
			-- nobody home? Then the whole house laughs, and everything in it falls off its shelf
			local round = t * 0.06 % 1
			local laugh = if round > 0.4 and round < 0.8 then sin((round - 0.4) / 0.4 * math.pi) ^ 2 * calm else 0
			local shake = laugh * sin(t * 12)
			p.house = T(0, shake * 0.16, 0) * A(w * sin(g * 2) * 1.2 + sin(t * 0.6) * 0.7 * calm + laugh * 3, sin(t * 0.33) * 3 * calm, s * 3 + sin(t * 0.5) * 1.2 * calm)
			p.jaw = A(-2 - math.max(0, sin(t * 0.9)) ^ 3 * 5 - laugh * 15 + shake * 2.4)
			p.tongue = T(0, 0, laugh * 0.8) * A(sin(t * 1.2) * 4 + laugh * 9 + w * sin(g * 2 - 0.6) * 5, sin(t * 0.8) * 7 - s * 6, 0)
			-- one window looks at you, the other at whoever is behind you
			p.eyes = T(sin(t * 0.55) * 0.95 * (1 - laugh), sin(t * 0.8) * 0.35 + laugh * 0.5, 0)
			local blink = math.max(0, sin(t * 0.83)) ^ 24
			p.lidR, p.lidL = T(0, -blink * 2.6 + laugh * 0.7 + sin(t * 0.7) * 0.2, -blink * 0.3), T(0, -blink * 2.6 + laugh * 0.4 + math.max(0, sin(t * 0.6)) ^ 6 * 1.1, -blink * 0.3)
			p.shutR, p.shutL = A(0, sin(t * 1.1) * 6 - 5 + shake * 6 - w * 5, 0), A(0, -sin(t * 1.1 + 0.9) * 6 + 5 + shake * 6 + w * 5, 0)
			p.roof = T(0, laugh * 0.45 + shake * 0.18, 0) * A(w * sin(g * 2 - 0.6) * 0.8, 0, -s * 1.3 + sin(t * 0.5 - 0.6) * 0.6 * calm)
			p.tower = A(sin(t * 0.7) * 1, 0, sin(t * 0.6) * 1.6 - s * 1.6 + shake * 0.8)
			p.cap = A(sin(t * 0.7 - 0.8) * 2, 0, sin(t * 0.6 - 0.8) * 3 - s * 2)
			p.turret = A(sin(t * 0.8 + 1) * 1.2, 0, sin(t * 0.55 + 1) * 1.6 + s * 1.4)
			p.smoke = T(sin(t * 0.7) * 0.5, sin(t * 0.9) * 0.6 + laugh * 1.6, 0) * A(0, sin(t * 0.5) * 14, 0)
			-- the two who live here take turns at the window
			local outA, outB = math.clamp(sin(t * 0.5) * 2, 0, 1), math.clamp(-sin(t * 0.5) * 2, 0, 1)
			p.ghostA = T(0, -3.6 + outA * 4 + sin(t * 1.6) * 0.2, 1.8 - outA * 2) * A(0, sin(t * 0.9) * 16, sin(t * 1.2) * 8)
			p.ghostB = T(0, -4.4 + outB * 4.8 + sin(t * 1.4) * 0.2, 0) * A(0, sin(t * 0.8) * 16, sin(t * 1.1) * 8)
			p.sign = A(sin(t * 1.3) * 7 + w * sin(g * 2) * 6 + shake * 5, 0, 0)
			p.bats = T(0, sin(t * 0.8) * 1.8, 0) * A(0, -t * 17 % 360, 0)
			p.tail = A(sin(t * 0.9) * 4 + w * sin(g * 2 - 0.8) * 4, sin(t * 0.7) * 7 - s * 6, 0)
			return bob, 0
		end,
		RainyPig = function(t, w, p, g)
			-- every step rattles. It stops to count, and starts again
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("RainyPig", PAIRS, w, g, p)
			p.body = A(w * sin(g * 2) * 2.4 + sin(t * 1.2) * 1 * calm, 0, s * 4)
			local count = math.max(0, sin(t * 0.65)) ^ 3 * calm
			p.head = A(sin(t * 1.1) * 3 * calm - w * sin(g * 2) * 3 - count * 7, sin(t * 0.6) * 16 * calm * (1 - count), count * 9 + sin(t * 0.8) * 3)
			p.jaw = T(0, -math.max(0, sin(t * 1.7)) * 0.06, 0)
			local flap = math.max(0, sin(t * 1.5)) ^ 8
			p.earR, p.earL = A(w * sin(g * 2) * 9 - flap * 16, 0, 0), A(w * sin(g * 2 + 0.4) * 9, 0, 0)
			local hop = math.max(0, sin(t * 2.6)) ^ 2 * (0.3 + 0.7 * count) + w * math.abs(sin(g)) * 0.5
			p.coin = T(0, hop * 0.75, 0) * A(sin(t * 1.9) * 7, 0, 0)
			p.tail = A(sin(t * 2.4) * 12, 0, sin(t * 3.1) * 22)
			p.change = T(0, sin(t * 1.6) * 0.4 + hop * 0.4, 0) * A(0, t * 33 % 360, 0)
			return bob, 0
		end,
		NestingPanda = function(t, w, p, g)
			-- the lid comes off, another panda looks out, his lid comes off as well
			local calm = 1 - w
			local round = t * 0.085 % 1
			local function step(from: number): number
				local up = math.clamp((round - from) * 7, 0, 1) - math.clamp((round - 0.8) * 7, 0, 1)
				up = math.max(0, up) * calm
				return up * up * (3 - 2 * up)
			end
			local one, two = step(0.2), step(0.42)
			-- walks like a wardrobe being moved: from edge to edge
			local lean = w * sin(g)
			p.root = T(lean * 0.3, math.abs(lean) * 0.55, 0) * A(sin(t * 0.9) * 1.6 * calm - w * 3, w * cos(g) * 15 + sin(t * 0.5) * 7 * calm, lean * 10 + sin(t * 0.7) * 2.4 * calm)
			p.top = T(sin(t * 1.3) * 0.12 * one, one * 6.4 + w * raised(g * 2) * 0.35, 0) * A(-one * 9, sin(t * 0.8) * 12 * one, sin(t * 1.1) * 5 * one)
			p.midtop = T(0, two * 3.6, 0) * A(-two * 7, sin(t * 0.7 + 1) * 13 * one, sin(t * 1.2 + 1) * 5 * two)
			p.tiny = T(0, two * 0.5 + two * math.abs(sin(t * 3.2)) * 0.45, 0) * A(0, sin(t * 0.9) * 24 * two, 0)
			p.petals = T(0, sin(t * 0.7) * 0.8, 0) * A(0, t * 15 % 360, 0)
			return 0, 0
		end,
		ChinaBull = function(t, w, p, g)
			-- holds his breath. Everything on him leans one way, he leans the other
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("ChinaBull", PAIRS, w, g, p)
			local wob = sin(t * 0.9) * calm + s
			p.body = A(w * sin(g * 2) * 0.8, 0, -wob * 1.4)
			p.plates = A(sin(t * 1.1) * 1.4, sin(t * 0.7) * 5, wob * 3.4)
			p.pot = T(wob * -0.16, 0, 0) * A(sin(t * 1.1 - 0.6) * 2, sin(t * 0.6) * 9, wob * 4.4 + sin(t * 1.7) * 1.2)
			p.steam = T(0, sin(t * 1.3) * 0.25, 0) * A(0, sin(t * 0.8) * 14, 0)
			-- one careful look at each cup
			local look = sin(t * 0.55)
			p.neck = A(sin(t * 0.8) * 1.6 + w * 2, look * 7 * calm, 0)
			p.head = A(sin(t * 0.8 + 0.5) * 1.8, look * 11 * calm, look * 3 * calm + s * -1.5)
			p.brows = T(0, 0.12 + math.abs(look) * 0.18 + math.max(0, sin(t * 1.3)) ^ 6 * 0.2, 0)
			p.jaw = A(-2 - math.max(0, sin(t * 0.5)) ^ 6 * 9)
			p.cupR, p.cupL = A(sin(t * 1.6) * 4, 0, -look * 4 * calm + sin(t * 2.1) * 3 + s * 5), A(sin(t * 1.6 + 1) * 4, 0, -look * 4 * calm + sin(t * 2.1 + 1.4) * 3 + s * 5)
			local flick = math.max(0, sin(t * 1.4)) ^ 10
			p.earR, p.earL = A(0, 0, -flick * 20 + sin(t) * 4), A(0, 0, sin(t + 1) * 4)
			p.tail = A(4 + sin(t * 1.2) * 5, sin(t * 1.5) * 12, 0)
			return bob, 0
		end,
		BlossomJar = function(t, w, p, g)
			local calm, s = 1 - w, sweep(g)
			local bob = legs("BlossomJar", TWO, w, g, p)
			-- it is a warm day; he waters himself
			local round = t * 0.07 % 1
			local pour = if round > 0.35 and round < 0.85 then math.min(1, sin((round - 0.35) / 0.5 * math.pi) * 1.6) * calm else 0
			pour = pour * pour * (3 - 2 * pour)
			p.body = A(sin(t * 0.8) * 1.4 * calm - w * 3, w * s * 6, w * sin(g) * 5 + sin(t * 0.6) * 1.6 * calm - pour * 4)
			p.face = T(0, sin(t * 0.9) * 0.06 + pour * 0.12, 0)
			p.treeA = A(sin(t * 0.9) * 2 - w * 4, sin(t * 0.5) * 4, sin(t * 0.7) * 2.6 - w * sin(g - 0.6) * 4)
			p.treeB, p.treeC = A(sin(t * 1.1 - 0.6) * 3, 0, sin(t * 0.9 - 0.7) * 4), A(sin(t * 1.0 + 0.8) * 3, 0, sin(t * 0.8 + 0.6) * 4 - w * sin(g - 1) * 3)
			local peck = math.max(0, sin(t * 1.2)) ^ 8
			p.bird = T(0, math.max(0, sin(t * 0.7 + 2)) ^ 12 * 0.5, 0) * A(-peck * 24, sin(t * 0.55) * 36, 0)
			p.armR, p.armL = A(sin(t * 0.8) * 4 + w * s * 14 + pour * 34, 0, 3 + sin(t * 0.7) * 2 + pour * 12), A(sin(t * 0.8 + 1) * 4 - w * s * 14 + pour * 12, 0, -3 - sin(t * 0.7 + 1) * 2 - pour * 8)
			p.foreR, p.foreL = A(sin(t * 0.8 - 0.6) * 5 + pour * 34, 0, 0), A(sin(t * 0.8 + 0.4) * 6 + pour * 16 + sin(t * 2.4) * 8 * pour, 0, 0)
			p.can = A(sin(t * 1.5) * 6 - pour * 34 - w * s * 9, 0, sin(t * 1.2) * 6)
			p.petals = T(0, sin(t * 0.6) * 1.2, 0) * A(0, t * 14 % 360, 0)
			return bob, 0
		end,
		TeeterTower = function(t, w, p, g)
			-- every cup hears late what the one below it is doing. Now and then the news is very bad
			local calm = 1 - w
			local fright = math.max(0, sin(t * 0.42)) ^ 5 * calm
			local size = 1.5 + fright * 1.9
			local bob = legs("TeeterTower", TWO, w, g, p)
			local function sway(late: number): number
				return calm * sin(t * 1.25 - late) + w * sin(g - late)
			end
			p.base = A(sin(t * 0.9) * 0.8, w * sweep(g) * 7, sway(0) * 2.4)
			for i = 1, 7 do
				p["c" .. i] = A(sin(t * 0.95 - i * 0.5) * (0.7 + fright), sin(t * 0.7 - i * 0.6) * 5, sway(i * 0.55) * size)
			end
			p.lid = T(0, 0.04 + fright * math.abs(sin(t * 9)) * 0.16, 0) * A(0, 0, sway(4.4) * 3)
			p.bird = T(0, fright * 0.9 + math.abs(sin(t * 1.4)) * 0.1, 0) * A(0, sin(t * 0.6) * 30, -sway(4.4) * 6)
			p.eyes = T(-sway(1.4) * 0.13, 0.03 + fright * 0.09, 0)
			-- the pole tilts against the lean
			p.pole = A(sin(t * 1.0) * 1.2, sin(t * 0.8) * 2, -sway(0.7) * (4 + fright * 6))
			p.armR, p.armL = A(0, sin(t * 0.8) * 2, -sway(0.7) * 2.4), A(0, sin(t * 0.8) * 2, -sway(0.7) * 2.4)
			p.drops = T(0, sin(t * 1.3) * 0.5 + fright * 0.9, 0) * A(0, -t * 21 % 360, 0)
			return bob, 0
		end,
		DragonTeapot = function(t, w, p, g)
			local calm, s = 1 - w, w * sin(g)
			local bob = legs("DragonTeapot", PAIRS, w, g, p)
			-- it comes to the boil about every fifteen seconds
			local round = t * 0.062 % 1
			local boil = if round > 0.5 and round < 0.88 then sin((round - 0.5) / 0.38 * math.pi) ^ 2 * calm else 0
			p.body = T(0, boil * 0.3 * math.abs(sin(t * 7)), 0) * A(w * sin(g * 2) * 1 + sin(t * 0.7) * 0.6 * calm, 0, s * 2 + boil * sin(t * 8) * 0.8)
			p.lid = T(0, 0.1 + boil * (1.2 + 0.9 * math.abs(sin(t * 7.5))) + w * math.abs(s) * 0.3, 0) * A(boil * sin(t * 6) * 4, sin(t * 0.4) * 5, boil * sin(t * 7) * 5 - s * 1.4)
			p.knob = A(0, sin(t * 0.5) * 8, 0)
			p.steam = T(0, sin(t * 1.1) * 0.6 + boil * 3.6, 0) * A(0, t * 24 % 360, 0)
			-- the middle one pours and will not be hurried; the tea hangs straight whatever he does
			local nod, turn = sin(t * 0.6) * 1.6 + w * sin(g * 2 - 0.5) * 1.2, sin(t * 0.38) * 4 * calm
			p.neckCA, p.neckCB = A(nod, turn, 0), A(nod * 0.8, turn * 0.7, 0)
			p.headC = A(sin(t * 0.7) * 1.6 - 1, 0, sin(t * 0.5) * 2)
			p.jawC = A(-9 - math.abs(sin(t * 0.9)) * 2)
			p.tea = A(-nod * 1.8 - sin(t * 0.7) * 1.6 + 1, 0, -sin(t * 0.5) * 2)
			-- the outer two discuss it
			local talk, reply = math.max(0, sin(t * 0.8)) ^ 2, math.max(0, -sin(t * 0.8)) ^ 2
			p.neckRA, p.neckRB = A(sin(t * 0.75) * 4 + boil * 7, sin(t * 0.5) * 8, sin(t * 0.6) * 3 - s * 2), A(sin(t * 0.75 - 0.7) * 6 + boil * 6, sin(t * 0.5 - 0.6) * 10, 0)
			p.headR = A(sin(t * 0.9) * 4 + talk * 6, 16 * talk + sin(t * 0.6) * 7, talk * 6)
			p.jawR = A(-5 - talk * (12 + 7 * sin(t * 9)) - boil * 12)
			p.neckLA, p.neckLB = A(sin(t * 0.75 + 1.7) * 4 + boil * 7, sin(t * 0.5 + 1.4) * 8, sin(t * 0.6 + 1.2) * 3 - s * 2), A(sin(t * 0.75 + 1) * 6 + boil * 6, sin(t * 0.5 + 0.8) * 10, 0)
			p.headL = A(sin(t * 0.9 + 1.6) * 4 + reply * 6, -16 * reply + sin(t * 0.6 + 1) * 7, -reply * 6)
			p.jawL = A(-5 - reply * (12 + 7 * sin(t * 10)) - boil * 12)
			p.handleA, p.handleB = A(sin(t * 0.6) * 2, sin(t * 0.7) * 4 - s * 3, 0), A(sin(t * 0.6 - 0.7) * 4, sin(t * 0.7 - 0.7) * 8 - w * sin(g - 0.7) * 5, 0)
			p.cups = T(0, sin(t * 0.7) * 1, 0) * A(0, t * 13 % 360, 0)
			return bob, 0
		end,
		Geodehog = function(t, w, p, g)
			-- sniffs, hears something, is a stone. Waits. Is a hedgehog again
			local calm = 1 - w
			local round = t * 0.09 % 1
			local tuck = (math.clamp((round - 0.55) * 9, 0, 1) - math.clamp((round - 0.86) * 9, 0, 1)) * calm
			tuck = math.max(0, tuck)
			tuck = tuck * tuck * (3 - 2 * tuck)
			local bob = legs("Geodehog", PAIRS, w, g, p)
			local shiver = tuck * sin(t * 21) * 0.05
			p.body = T(shiver, -tuck * 0.75, 0) * A(w * sin(g * 2) * 2.4 + tuck * 5, 0, w * sin(g) * 5)
			p.head = T(0, -tuck * 0.5, tuck * 1.9) * A(sin(t * 1.5) * 4 * (1 - tuck) - tuck * 24 - w * 4, sin(t * 0.8) * 21 * calm * (1 - tuck), sin(t * 1.0) * 4)
			p.nose = T(0, sin(t * 7) * 0.06 * (1 - tuck), 0) * A(sin(t * 7) * 7 * (1 - tuck), 0, 0)
			p.earR, p.earL = A(0, 0, -tuck * 30 + sin(t * 1.3) * 5), A(0, 0, tuck * 30 - sin(t * 1.3 + 1) * 5)
			local up = 0.05 + tuck * 0.42 + w * raised(g * 2) * 0.12
			p.spA = T(0, up, up * 0.3) * A(0, 0, sin(t * 1.1) * 1.5 + w * sin(g - 0.6) * 3)
			p.spB = T(0, up * 0.6 + sin(t * 1.2) * 0.04, up * 0.3) * A(0, 0, -sin(t * 1.1) * 1.5 - w * sin(g - 0.6) * 3)
			p.dust = T(0, sin(t * 1.4) * 0.4 + tuck * 0.8, 0) * A(0, t * 26 % 360, 0)
			return bob, 0
		end,
		MinecartMole = function(t, w, p, g)
			local calm = 1 - w
			local roll = -math.deg(g) % 360
			p.wheelFR, p.wheelFL, p.wheelBR, p.wheelBL = A(roll), A(roll), A(roll), A(roll)
			local bump = w * math.abs(sin(g * 1.5)) * 0.16
			p.cart = T(0, bump, 0) * A(sin(t * 1.2) * 1 * calm + w * sin(g * 1.5) * 2.4, 0, w * sin(g) * 2.6)
			-- the canary leans, he turns
			local lean = sin(t * 0.8)
			p.mole = A(-w * 9 + sin(t * 1.1) * 2 * calm, lean * 13, -lean * 4)
			p.head = A(sin(t * 1.3) * 4 + w * 6, sin(t * 0.8 - 0.5) * 20, lean * 6)
			p.snout = A(sin(t * 5) * 6, 0, sin(t * 3.4) * 24)
			local dig = math.max(0, sin(t * 0.55)) ^ 4 * calm
			p.armR = A(dig * (14 + 18 * sin(t * 6)) + w * sin(g * 1.5) * 6, 0, sin(t * 1.0) * 3)
			p.pick = A(dig * 10 * sin(t * 6 - 0.6) + sin(t * 1.2) * 3, 0, 0)
			p.armL = A(sin(t * 1.0 + 1) * 5, 0, -3 - sin(t * 0.9) * 3)
			p.load = T(0, bump * 1.6, 0) * A(0, 0, w * sin(g * 1.5 - 0.5) * 2)
			p.cage = A(sin(t * 1.9) * 8 - w * 9, 0, sin(t * 1.5) * 9 - lean * 6)
			p.bird = T(0, math.max(0, sin(t * 2.3)) ^ 6 * 0.18, 0) * A(0, -lean * 48, 0)
			return 0, 0
		end,
		GlassBat = function(t, w, p, g)
			-- slow beats, so that the light has time to come through
			local calm = 1 - w
			local beat = calm * sin(t * 2.0) + w * sin(g * 2)
			local late = calm * sin(t * 2.0 - 0.8) + w * sin(g * 2 - 0.8)
			p.body = A(-w * 13 + sin(t * 0.9) * 3 * calm, sin(t * 0.5) * 9 * calm, sin(t * 0.8) * 4 + w * sin(g) * 5)
			p.head = A(sin(t * 1.0) * 4 + w * 9, sin(t * 0.6) * 20 * calm, sin(t * 0.7) * 6)
			p.jaw = A(-2 - math.max(0, sin(t * 1.1)) ^ 6 * 18)
			local flick = math.max(0, sin(t * 1.7)) ^ 10
			p.earR, p.earL = A(0, 0, -flick * 18 + sin(t * 1.2) * 4), A(0, 0, math.max(0, sin(t * 1.4 + 2)) ^ 10 * 18 - sin(t * 1.2) * 4)
			p.wingAR, p.wingAL = A(0, 9 + beat * 9, beat * 23 + 3), A(0, -9 - beat * 9, -beat * 23 - 3)
			p.wingBR, p.wingBL = A(0, 5 + late * 9, late * 24), A(0, -5 - late * 9, -late * 24)
			p.tail = A(sin(t * 1.3) * 10 + w * 12, sin(t * 0.9) * 12, 0)
			p.lamp = A(sin(t * 1.7) * 9 + w * 17, 0, sin(t * 1.4) * 10)
			p.motes = T(0, sin(t * 0.8) * 0.7, 0) * A(0, t * 17 % 360, 0)
			return -beat * 0.6 + sin(t * 0.9) * 0.3, 0
		end,
		DrillBeetle = function(t, w, p, g)
			-- the drill never quite stops
			local calm = 1 - w
			crawl("DrillBeetle", SIX, w, g, p)
			local rev = math.max(0, sin(t * 0.6)) ^ 3 * calm
			local shake = (rev * 0.09 + w * 0.02) * sin(t * 23)
			p.body = T(shake, sin(t * 0.9) * 0.14 * calm + w * raised(g * 2) * 0.2, 0) * A(sin(t * 0.9) * 1 * calm + w * sin(g * 2) * 1.4 + rev * 3, w * sin(g) * 3, w * sin(g) * 2)
			p.head = A(sin(t * 0.9 + 0.5) * 2 - rev * 5, sin(t * 0.55) * 11 * calm * (1 - rev) - w * sin(g - 0.4) * 4, sin(t * 0.7) * 2)
			local axis = A(-68)
			p.drill = axis * A(0, t * 118 % 360, 0) * axis:Inverse()
			p.jawR, p.jawL = A(0, 5 + sin(t * 1.6) * 9 + rev * 8, 0), A(0, -5 - sin(t * 1.6) * 9 - rev * 8, 0)
			-- lifts its emerald to let the heat out
			local open = rev * 15 + math.max(0, sin(t * 1.3)) * 2
			p.wingR, p.wingL = A(open * 0.6, open, open * 0.7), A(open * 0.6, -open, -open * 0.7)
			p.engine = T(0, shake * 0.8 + rev * 0.12, 0)
			p.exhaust = T(shake, 0, 0) * A(sin(t * 1.4) * 2, 0, 0)
			p.feelR, p.feelL = A(sin(t * 1.8) * 9, sin(t * 1.3) * 11, 0), A(sin(t * 1.8 + 1.3) * 9, sin(t * 1.3 + 1.6) * 11, 0)
			local frame = math.floor(t * 9)
			p.sparks = T(sin(frame * 12.9) * 0.5, sin(frame * 37.7) * 0.4, sin(frame * 78.2) * 0.4)
			return 0, 0
		end,
		OpalAxolotl = function(t, w, p, g)
			-- "Is it warm? Is it round? Does it hurt?"
			local calm = 1 - w
			crawl("OpalAxolotl", PAIRS, w, g, p)
			local bend = w * sin(g) * 8 + sin(t * 0.5) * 4 * calm
			p.body = T(0, sin(t * 1.0) * 0.16, 0) * A(0, bend * 0.4, w * sin(g) * 2.4)
			local round = t * 0.08 % 1
			local ask = if round > 0.3 and round < 0.8 then sin((round - 0.3) / 0.5 * math.pi) ^ 2 * calm else 0
			p.head = A(sin(t * 0.9) * 2.5 + ask * 11, -bend * 0.7 + sin(t * 0.6) * 9 * calm * (1 - ask), ask * 13 * sin(t * 0.9) + sin(t * 0.7) * 2)
			p.jaw = A(-1 - ask * (9 + 5 * sin(t * 6)) - math.max(0, sin(t * 0.8)) ^ 4 * 4)
			local blink = math.max(0, sin(t * 0.77)) ^ 30
			p.eyes = T(0, ask * 0.12, blink * 0.5)
			local fan = sin(t * 1.4) * 6 + ask * 9
			p.gillR, p.gillL = A(sin(t * 1.1) * 4 - w * 6, -4 - fan, fan * 0.7), A(sin(t * 1.1 + 0.8) * 4 - w * 6, 4 + fan, -fan * 0.7)
			p.hat = T(0, ask * 0.1, 0) * A(sin(t * 0.9 - 0.7) * 3, 0, sin(t * 0.7 - 0.6) * 4 - ask * 6)
			p.crest = A(0, 0, sin(t * 1.0 - 0.6) * 2 - w * sin(g - 0.5) * 3)
			p.tailA, p.tailB = A(sin(t * 0.7) * 3, sin(t * 0.8) * 12 * calm - w * sin(g - 0.6) * 16, 0), A(sin(t * 0.7 - 0.7) * 4, sin(t * 0.8 - 0.8) * 18 * calm - w * sin(g - 1.3) * 22, 0)
			p.orbs = T(0, sin(t * 0.7) * 1.1, 0) * A(0, t * 14 % 360, 0)
			return 0, 0
		end,
		Motherlode = function(t, w, p, g)
			-- walks upright with its hands together, like somebody who has come to give something back
			local calm, s = 1 - w, sweep(g)
			local bob = legs("Motherlode", TWO, w, g, p)
			local round = t * 0.065 % 1
			local offer = if round > 0.25 and round < 0.6 then sin((round - 0.25) / 0.35 * math.pi) ^ 2 * calm else 0
			local bristle = if round > 0.68 and round < 0.94 then sin((round - 0.68) / 0.26 * math.pi) ^ 2 * calm else 0
			p.hips = A(sin(t * 0.7) * 0.8 * calm - w * 1.5, w * s * 5, w * sin(g) * 3)
			p.chest = T(0, bristle * 0.5, 0) * A(sin(t * 0.7 - 0.4) * 1.4 * calm - offer * 6 + bristle * 6 - w * 2, -w * s * 3 + sin(t * 0.4) * 3 * calm, -w * sin(g) * 2)
			p.neck = A(sin(t * 0.7 - 0.8) * 2.4 - offer * 6 + bristle * 7, sin(t * 0.45) * 9 * calm * (1 - offer), 0)
			p.head = A(sin(t * 0.7 - 1.2) * 3 - offer * 8 + bristle * 9 + w * 3, sin(t * 0.45 - 0.5) * 14 * calm * (1 - offer), offer * 9 + sin(t * 0.6) * 2)
			p.jaw = A(-1 - bristle * 13 - math.max(0, sin(t * 0.9)) ^ 4 * 5)
			-- the tongue tastes the air for iron
			local lick = math.max(0, sin(t * 1.3)) ^ 3
			p.tongue = T(0, 0, 1.6 - lick * 2.4) * A(sin(t * 5) * 5 * lick, sin(t * 3.1) * 11 * lick, 0)
			p.crown = A(sin(t * 0.8) * 1.6, 0, sin(t * 0.7 - 0.6) * 2.2 + offer * 4)
			local give = offer * 11 - bristle * 7
			p.armR, p.armL = A(sin(t * 0.8) * 2 + give, 0, sin(t * 0.6) * 1.5 + bristle * 6), A(sin(t * 0.8) * 2 + give, 0, -sin(t * 0.6) * 1.5 - bristle * 6)
			p.foreR, p.foreL = A(sin(t * 0.8 - 0.5) * 2 + give * 0.6, 0, 0), A(sin(t * 0.8 - 0.5) * 2 + give * 0.6, 0, 0)
			p.cart = T(0, offer * 3.4 + sin(t * 0.8 - 0.3) * 0.4 - bristle * 1.2, -offer * 3 + bristle * 1.4) * A(sin(t * 0.9) * 2, 0, sin(t * 0.7) * 2 + w * sin(g) * 3)
			p.tailA, p.tailB, p.tailC = A(sin(t * 0.6) * 2, sin(t * 0.55) * 7 * calm - w * sin(g) * 6, 0), A(sin(t * 0.6 - 0.6) * 3 - bristle * 5, sin(t * 0.55 - 0.7) * 10 * calm - w * sin(g - 0.6) * 9, 0), A(sin(t * 0.6 - 1.2) * 4 - bristle * 9, sin(t * 0.55 - 1.4) * 14 * calm - w * sin(g - 1.2) * 12, 0)
			p.motes = T(0, sin(t * 0.6) * 1.6 + bristle * 2, 0) * A(0, t * 11 % 360, 0)
			return bob, 0
		end,
		Chatterfrog = function(t, w, p, g)
			-- up and down, left and right, up and down: eeny, meeny
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.Chatterfrog.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local low = w - air
			p.body = T(0, -low * 0.25 + sin(t * 1.6) * 0.08 * calm, slide) * A(push * 13 * air + sin(t * 1.1) * 1.5 * calm, sin(t * 0.6) * 7 * calm, 0)
			local wide = 0.5 + 0.5 * sin(t * 4.2)
			local up, side = -19 + 25 * wide, 15 * (1 - wide)
			p.mouthUR, p.mouthUL = A(up, -side, 0), A(up, side, 0)
			p.mouthDR, p.mouthDL = A(-up, -side, 0), A(-up, side, 0)
			p.tongue = T(0, 0, (1 - wide) * 1.5) * A(sin(t * 2.9) * 5 * wide, sin(t * 1.7) * 7 * wide, 0)
			p.hopR, p.hopL = A(-(push + 0.5) * 24 * air, 0, 0), A(-(push + 0.5) * 24 * air, 0, 0)
			p.frontR, p.frontL = A((0.4 - push) * 22 * air, 0, air * 12), A((0.4 - push) * 22 * air, 0, -air * 12)
			p.hearts = T(0, sin(t * 1.2) * 0.35 + air * 0.8, slide) * A(0, t * 30 % 360, 0)
			return air * 3, 0
		end,
		Chainipede = function(t, w, p, g)
			local calm = 1 - w
			-- every link hands the step on to the next
			local list = {}
			for i, name in { "A", "B", "C", "D", "E", "F" } do
				table.insert(list, { "leg" .. name .. "R", (i - 1) * 2.2 })
				table.insert(list, { "leg" .. name .. "L", (i - 1) * 2.2 + math.pi })
				local late = (i - 1) * 0.75
				p["ring" .. name] = T(sin(t * 0.9 - late) * 0.3 * calm + w * sin(g - late) * 0.3, math.max(0, sin(t * 1.5 - late)) * 0.35 * calm + w * raised(g * 2 - late * 2) * 0.4, 0) * A(0, sin(t * 0.9 - late) * 5 * calm + w * sin(g - late) * 6, sin(t * 1.1 - late) * 6)
			end
			crawl("Chainipede", list, w, g, p)
			local party = math.max(0, sin(t * 0.75)) ^ 6 * calm
			p.neckA = T(0, sin(t * 1.5 + 0.6) * 0.12, 0) * A(sin(t * 1.2) * 3 - party * 7 - w * 4, sin(t * 0.7) * 9 * calm + w * sin(g + 0.5) * 6, sin(t * 0.9) * 5)
			p.neckB = A(sin(t * 1.2 - 0.6) * 4 + party * 9, sin(t * 0.7 - 0.5) * 9 * calm, sin(t * 0.9 - 0.6) * 6)
			p.head = A(sin(t * 1.2 - 1.1) * 4 + party * 7, sin(t * 0.7 - 1) * 14 * calm, sin(t * 1.8) * 7)
			-- the blower goes off, and comes back to ask for more
			p.blow = T(0, party * 0.2, 1.1 - party * 3.4) * A(party * sin(t * 15) * 3, 0, 0)
			p.hat = A(sin(t * 1.8 - 0.6) * 4 - party * 8, 0, sin(t * 1.6) * 5)
			p.curlR, p.curlL = A(sin(t * 2.0) * 8 - w * 8, sin(t * 1.4) * 8, -4 - party * 14), A(sin(t * 2.0 + 0.8) * 8 - w * 8, sin(t * 1.4 + 1) * 8, 4 + party * 14)
			p.tail = A(sin(t * 2.4) * 9, sin(t * 3.1) * 16, 0)
			p.bits = T(0, sin(t * 0.9) * 0.6 + party * 1.6, 0) * A(0, t * 24 % 360, 0)
			return 0, 0
		end,
		HomeworkHawk = function(t, w, p, g)
			-- three quick strokes, then it remembers that it is an aeroplane and just sails
			local calm = 1 - w
			local flap = math.clamp(sin(t * 0.7) * 2.2, 0, 1)
			local beat, late = sin(t * 5.4) * flap, sin(t * 5.4 - 0.9) * flap
			local sail = 1 - flap
			p.body = A(-w * 7 + sin(t * 0.7 + 0.6) * 9 - beat * 2, sin(t * 0.5) * 8 * calm, sin(t * 0.9) * 13 * sail + w * sin(g) * 6)
			p.head = A(sin(t * 0.7) * -5 + w * 5, sin(t * 0.6) * 24 * calm, -sin(t * 0.9) * 9 * sail)
			p.beak = A(-math.max(0, sin(t * 1.6)) ^ 8 * 7, 0, 0)
			p.wingAR, p.wingAL = A(0, 0, beat * 21 + sail * 3), A(0, 0, -beat * 21 - sail * 3)
			p.wingBR, p.wingBL = A(0, 0, late * 24 - sail * (2 - sin(t * 9) * 1.5)), A(0, 0, -late * 24 + sail * (2 - sin(t * 9) * 1.5))
			p.tail = A(-beat * 7 + sin(t * 1.1) * 6, 0, -sin(t * 0.9) * 14)
			p.legs = A(sin(t * 1.3) * 7 + w * 12, sin(t * 0.8) * 6, sin(t * 1.1) * 5)
			p.sums = T(0, sin(t * 0.8) * 0.8, 0) * A(0, t * 21 % 360, 0)
			return -beat * 0.5 + sin(t * 0.7) * 0.9, 0
		end,
		Boxadillo = function(t, w, p, g)
			-- somebody knocks: in goes the head, shut go the flaps, and nobody is at home. It walks on like that, if it has to:
			-- opening up at the first step would throw the flaps about
			local calm = 1 - w
			local round = t * 0.075 % 1
			local function ramp(from: number, to: number): number
				local x = math.clamp((round - from) * 9, 0, 1) - math.clamp((round - to) * 9, 0, 1)
				return x * x * (3 - 2 * x)
			end
			local gone, shut, lid = ramp(0.5, 0.86), ramp(0.57, 0.79), ramp(0.62, 0.74)
			local bob = legs("Boxadillo", PAIRS, w, g, p)
			local peek = math.max(0, sin(t * 0.9)) ^ 6 * (1 - gone)
			p.body = T(0, -gone * 1.7 * calm + sin(t * 1.3) * 0.08, 0) * A(w * sin(g * 2) * 2, w * sin(g) * 3, w * sin(g) * 3.5)
			p.head = T(0, -gone * 0.3, gone * 8.6) * A(sin(t * 1.4) * 4 * (1 - gone) + peek * 9 - w * 3, sin(t * 0.7) * 17 * calm * (1 - gone), sin(t * 1.0) * 4 * (1 - gone))
			p.jaw = A(-1 - math.max(0, sin(t * 1.7)) ^ 4 * 8 * (1 - gone))
			p.earR, p.earL = A(gone * 64 + sin(t * 2.1) * 4, 0, -math.max(0, sin(t * 1.3)) ^ 12 * 14), A(gone * 64 + sin(t * 2.1 + 1) * 4, 0, math.max(0, sin(t * 1.1 + 2)) ^ 12 * 14)
			local loose = (1 - shut) * (3 + w * 3)
			p.flapR, p.flapL = A(0, shut * 133 + loose * sin(t * 1.8), 0), A(0, -shut * 133 - loose * sin(t * 1.8 + 0.7), 0)
			p.flapT = T(0, 0, -lid * 0.6) * A(-lid * 121 + (1 - lid) * (sin(t * 1.5) * 3 + w * sin(g * 2) * 5), 0, 0)
			p.flapB = T(0, 0, -lid * 0.6) * A(lid * 121 + (1 - lid) * (sin(t * 1.5 + 1) * 3 - w * sin(g * 2) * 5), 0, 0)
			for i = 0, 3 do
				p["band" .. i] = T(0, math.max(0, sin(t * 1.2 - i * 0.7)) * 0.16 * (1 - gone) + w * raised(g * 2 - i * 0.6) * 0.2, 0) * A(sin(t * 1.2 - i * 0.7) * 1.2 * (1 - gone), 0, 0)
			end
			p.tailA, p.tailB = A(gone * 9 + sin(t * 1.0) * 4, sin(t * 1.2) * 11 * (1 - gone) + w * sin(g - 0.5) * 9, 0), A(sin(t * 1.0 - 0.6) * 5, sin(t * 1.2 - 0.8) * 15 * (1 - gone) + w * sin(g - 1.1) * 12, 0)
			p.stamps = T(0, sin(t * 0.9) * 0.5, 0) * A(0, t * 18 % 360, 0)
			return bob, 0
		end,
		Flockephant = function(t, w, p, g)
			-- they breathe out of step; it takes a moment before the news from the front has reached the tail
			local calm = 1 - w
			local bob = legs("Flockephant", PAIRS, w, g, p)
			local round = t * 0.07 % 1
			local call = if round > 0.55 and round < 0.85 then sin((round - 0.55) / 0.3 * math.pi) ^ 2 * calm else 0
			p.body = A(sin(t * 0.8) * 1.2 * calm + w * sin(g * 2) * 1.2 - call * 2, w * sin(g) * 2, w * sin(g) * 2.6)
			p.coat = T(0, sin(t * 3.3) * 0.12 + call * 0.5, 0) * A(sin(t * 2.1) * 1.3, sin(t * 0.9) * 2.4, sin(t * 2.7) * 1.4)
			p.head = A(sin(t * 0.8 - 0.5) * 3 + call * 13 + w * sin(g * 2 - 0.5) * 2, sin(t * 0.5) * 11 * calm * (1 - call), sin(t * 0.6) * 3)
			local swing = sin(t * 1.0) * 6 + w * sin(g) * 5
			p.trunkA = A(call * 34 + sin(t * 0.9) * 6, swing, 0)
			p.trunkB = A(call * 38 + sin(t * 0.9 - 0.7) * 9, swing, 0)
			p.trunkC = A(call * 30 + sin(t * 0.9 - 1.4) * 13, swing, 0)
			local flap = sin(t * 2.4) * (9 + call * 9)
			p.earR, p.earL = A(0, flap + call * 7, sin(t * 2.4 - 0.5) * 4), A(0, -flap - call * 7, -sin(t * 2.4 - 0.5) * 4)
			p.tail = A(sin(t * 1.6) * 7, 0, sin(t * 2.0) * 15 + w * sin(g) * 8)
			p.loose = T(0, sin(t * 0.8) * 1.3 + call * 2, 0) * A(0, -t * 27 % 360, 0)
			-- the one that wanted a giraffe keeps pulling upwards
			local tug = math.max(0, sin(t * 0.9)) ^ 4
			p.giraffe = T(0, 0.3 + tug * 1.7 + sin(t * 5) * 0.12, 0) * A(-tug * 14, sin(t * 0.6) * 38, sin(t * 5) * 4)
			return bob, 0
		end,
		OnceDragon = function(t, w, p, g)
			-- hauls his book along by the elbows. The knight goes flat whenever he is looked at
			local calm = 1 - w
			local bob = legs("OnceDragon", TWO, w, g, p)
			local round = t * 0.06 % 1
			local function wave(from: number, to: number): number
				return if round > from and round < to then sin((round - from) / (to - from) * math.pi) ^ 2 * calm else 0
			end
			local read, roar = wave(0.12, 0.45), wave(0.55, 0.9)
			p.book = T(0, w * raised(g * 2) * 0.25, 0) * A(w * sin(g * 2) * 0.5, w * sin(g) * 1.6, 0)
			local page = math.max(0, sin(t * 0.8)) ^ 3 * 2 + roar * 2.5
			p.leafR, p.leafL = A(0, 0, page), A(0, 0, -math.max(0, sin(t * 0.8 + 1.4)) ^ 3 * 2 - roar * 2.5)
			-- the scenery folds away and pops up again
			local pop = roar * 38
			p.castle, p.woods = A(pop + sin(t * 1.1) * 1.4, 0, sin(t * 0.9) * 1.2), A(pop * 0.8 + sin(t * 1.1 + 1) * 1.8, 0, sin(t * 0.9 + 0.7) * 1.6)
			p.knight = A(read * 74 + sin(t * 9) * 1.6 * (1 - read), 0, sin(t * 1.3) * 4 * (1 - read))
			p.roses = A(sin(t * 1.4) * 3 + pop * 0.4, 0, sin(t * 1.2) * 4)
			p.mark = A(sin(t * 1.2) * 3 - w * 5, w * sin(g - 0.5) * 7, 0)
			p.chest = T(0, roar * 1.2 - read * 0.6, 0) * A(sin(t * 0.8) * 1.2 - w * 2 + roar * 3 - read * 3, w * sin(g) * 2.4, w * sin(g) * 1.6)
			p.neckA = A(sin(t * 0.8 - 0.5) * 2.5 + roar * 9 - read * 13, sin(t * 0.45) * 7 * calm * (1 - read) + read * 9 - w * sin(g) * 2, 0)
			p.neckB = A(sin(t * 0.8 - 1) * 3 + roar * 8 - read * 15, sin(t * 0.45 - 0.5) * 9 * calm * (1 - read) + read * 9, 0)
			p.head = A(sin(t * 0.8 - 1.5) * 3 - roar * 13 - read * 7 + w * 2, sin(t * 0.45 - 0.9) * 11 * calm * (1 - read) + read * sin(t * 1.7) * 7, read * 5 + sin(t * 0.6) * 2)
			p.jaw = A(-2 - roar * 19 - math.max(0, sin(t * 0.9)) ^ 4 * 4)
			p.fire = T(0, -roar * 1.4, 1.2 - roar * 10.5) * A(0, 0, sin(t * 8) * 7 * roar)
			p.specs = T(0, -read * 0.35, -read * 1.3) * A(-read * 5, 0, sin(t * 0.7) * 1.5)
			p.curlR, p.curlL = A(sin(t * 1.3) * 5, sin(t * 1.0) * 9, sin(t * 1.5) * 5), A(sin(t * 1.3 + 0.7) * 5, -sin(t * 1.0 + 0.7) * 9, -sin(t * 1.5 + 0.7) * 5)
			p.earR, p.earL = A(0, sin(t * 1.2) * 7 - roar * 16, roar * 6), A(0, -sin(t * 1.2 + 0.8) * 7 + roar * 16, -roar * 6)
			local beat, late = sin(t * 0.9), sin(t * 0.9 - 0.8)
			p.wingAR, p.wingAL = A(0, beat * 5 - roar * 10 + w * 5, beat * 4 + roar * 5), A(0, -beat * 5 + roar * 10 - w * 5, -beat * 4 - roar * 5)
			p.wingBR, p.wingBL = A(0, late * 6 - roar * 9 + w * 6, late * 3), A(0, -late * 6 + roar * 9 - w * 6, -late * 3)
			p.tailA, p.tailB, p.tailC = A(sin(t * 0.7) * 1.5, sin(t * 0.6) * 4 - w * sin(g) * 3, 0), A(sin(t * 0.7 - 0.7) * 3, sin(t * 0.6 - 0.7) * 7, 0), A(sin(t * 0.7 - 1.4) * 5 + roar * 9, sin(t * 0.6 - 1.4) * 10, 0)
			p.dust = T(0, sin(t * 0.6) * 1.5 + roar * 2, 0) * A(0, t * 12 % 360, 0)
			return bob, 0
		end,
		Baggage = function(t, w, p, g)
			-- it is fine. It is fine. It is not fine
			local calm = 1 - w
			local bob = legs("Baggage", TWO, w, g, p)
			local round = t * 0.09 % 1
			local sob = if round > 0.45 and round < 0.9 then sin((round - 0.45) / 0.45 * math.pi) ^ 2 else 0
			local heave = sob * math.abs(sin(t * 5.2))
			p.body = T(0, -heave * 0.18 * calm + sin(t * 1.4) * 0.05, 0) * A(sin(t * 1.4) * 2 * calm - w * 5 + sob * 5, w * sweep(g) * 8, w * sin(g) * 9)
			p.lid = A(-11 + sin(t * 1.4) * 4 + heave * 21 + w * sin(g * 2) * 9, 0, sin(t * 0.9) * 2)
			p.grip = A(sin(t * 1.4 - 0.5) * 7 + w * sin(g * 2 - 0.6) * 14, 0, 0)
			p.browR, p.browL = T(0, sob * 0.25, 0) * A(0, 0, -sob * 9), T(0, sob * 0.25, 0) * A(0, 0, sob * 9)
			p.sock = A(sin(t * 1.9) * 7 - heave * 9 + w * sin(g * 2) * 13, 0, sin(t * 1.5) * 8 + w * sin(g) * 14)
			p.tag = A(sin(t * 2.1) * 9 + w * sin(g * 2) * 18, 0, sin(t * 1.7) * 6)
			-- a tear runs down, and waits behind the lock for the next one
			local fall = t * 0.42 % 1
			p.tear = if fall < 0.7 then T(0, 0.4 - (fall / 0.7) ^ 2 * 5.4, -fall * 0.5) else T(0, 0.9, 1.4)
			return bob, 0
		end,
		Punchpecker = function(t, w, p, g)
			-- hovers, bows, click-click-click
			local calm = 1 - w
			local beat, late = sin(t * 6), sin(t * 6 - 0.9)
			local round = t * 0.16 % 1
			local busy = if round > 0.5 and round < 0.92 then sin((round - 0.5) / 0.42 * math.pi) ^ 2 else 0
			local click = busy * math.max(0, sin(t * 11)) ^ 2
			p.body = A(-w * 12 - busy * 13 + sin(t * 1.1) * 3 * calm, sin(t * 0.6) * 10 * calm * (1 - busy), sin(t * 0.8) * 4 + w * sin(g) * 5)
			p.head = A(sin(t * 1.2) * 4 + w * 9 - busy * 7, sin(t * 0.7) * 22 * calm * (1 - busy), sin(t * 0.9) * 7)
			p.beakU, p.beakD = A(12 - click * 15 + sin(t * 1.3) * 2, 0, 0), A(-9 + click * 12, 0, 0)
			p.crest = T(0, click * 0.16, 0) * A(sin(t * 1.2 - 0.6) * 4, 0, sin(t * 0.9 - 0.6) * 5)
			p.wingAR, p.wingAL = A(0, 5 + beat * 7, beat * 21 + 4), A(0, -5 - beat * 7, -beat * 21 - 4)
			p.wingBR, p.wingBL = A(0, late * 7, late * 25), A(0, -late * 7, -late * 25)
			p.tail = A(-beat * 5 + sin(t * 1.4) * 7 + w * 9, sin(t * 0.9) * 9, 0)
			p.roll = A(sin(t * 1.8) * 7 + w * 13, 0, sin(t * 1.5) * 9)
			p.feet = A(sin(t * 1.6) * 8 + w * 16, 0, 0)
			p.holes = T(0, sin(t * 0.9) * 0.5 - click * 0.3, 0) * A(0, t * 26 % 360, 0)
			return -beat * 0.35 + sin(t * 0.9) * 0.4, 0
		end,
		PorterCamel = function(t, w, p, g)
			-- a camel moves both legs of one side together, and everything on top of it regrets the trip
			local calm = 1 - w
			local bob = legs("PorterCamel", { { "legFR", 0.4 }, { "legBR", 0 }, { "legFL", math.pi + 0.4 }, { "legBL", math.pi } }, w, g, p)
			local round = t * 0.07 % 1
			local wait = if round > 0.5 and round < 0.85 then sin((round - 0.5) / 0.35 * math.pi) ^ 2 * calm else 0
			p.body = A(sin(t * 1.0) * 1 * calm + w * sin(g * 2) * 2.4, w * sin(g) * 2, w * sin(g) * 5)
			p.neckA = A(sin(t * 0.9) * 2 - wait * 9 + w * sin(g * 2 - 0.4) * 5, sin(t * 0.5) * 8 * calm, 0)
			p.neckB = A(sin(t * 0.9 - 0.6) * 3 + wait * 6 - w * sin(g * 2 - 0.7) * 7, sin(t * 0.5 - 0.5) * 12 * calm + wait * 15, -w * sin(g - 0.4) * 3)
			p.head = A(sin(t * 0.9 - 1) * 3 + wait * 8 + w * sin(g * 2 - 1) * 4, sin(t * 0.5 - 0.9) * 14 * calm * (1 - wait) + wait * 9, sin(t * 0.7) * 3)
			p.jaw = A(-2 - math.max(0, sin(t * 2.2)) ^ 2 * 6, sin(t * 2.2) * 5, sin(t * 2.2) * 5)
			p.cap = A(sin(t * 0.9 - 1.3) * 3, 0, sin(t * 0.7 - 0.6) * 4 - w * sin(g - 0.8) * 4)
			p.front = T(0, w * raised(g * 2 - 0.3) * 0.16, 0) * A(sin(t * 1.0 - 0.5) * 1.5, 0, sin(t * 0.8) * 1.5 - w * sin(g - 0.5) * 5)
			p.rear = T(0, w * raised(g * 2) * 0.14, 0) * A(-sin(t * 1.0 - 0.5) * 1.2, 0, -sin(t * 0.8) * 1.2 - w * sin(g - 0.7) * 6)
			p.top = T(0, w * raised(g * 2 - 0.4) * 0.2, 0) * A(sin(t * 1.0 - 1) * 2, sin(t * 0.6) * 3, -sin(t * 0.8 - 0.6) * 2.5 - w * sin(g - 1.1) * 8)
			p.tail = A(sin(t * 1.6) * 7 - w * 5, 0, sin(t * 2.0) * 15 + w * sin(g) * 9)
			p.bell = A(sin(t * 1.7) * 7 + w * sin(g * 2 - 0.8) * 15, 0, sin(t * 1.3) * 6)
			return bob, 0
		end,
		LevelCroc = function(t, w, p, g)
			-- the lights, the bell, the barrier; and then it lets you through, unless you were on it
			local calm = 1 - w
			crawl("LevelCroc", PAIRS, w, g, p)
			local round = t * 0.075 % 1
			local function ramp(from: number, to: number, speed: number): number
				local x = math.clamp((round - from) * speed, 0, 1) - math.clamp((round - to) * speed, 0, 1)
				return x * x * (3 - 2 * x)
			end
			local ring, down = ramp(0.36, 0.82, 14), ramp(0.48, 0.74, 7)
			local bend = w * sin(g) * 7 + sin(t * 0.6) * 3 * calm
			p.body = T(0, sin(t * 1.1) * 0.1 * calm + w * raised(g * 2) * 0.12, 0) * A(0, bend * 0.5, w * sin(g) * 2)
			p.head = A(sin(t * 1.1) * 1.4 - down * 2, -bend * 0.7 + sin(t * 0.5) * 9 * calm * (1 - ring), 0)
			p.gate = A(-down * 43 + (1 - down) * (sin(t * 1.3) * 2.5 + w * sin(g * 2) * 3), 0, 0)
			local turn = sin(t * 6.5) * ring
			p.lightR, p.lightL = T(0, math.max(0, turn) * 0.5, 0) * A(0, 0, -turn * 3), T(0, math.max(0, -turn) * 0.5, 0) * A(0, 0, -turn * 3)
			p.plates = T(0, w * raised(g * 2 - 0.6) * 0.08, 0)
			p.tailA, p.tailB = A(sin(t * 0.8) * 2, sin(t * 0.9) * 10 * calm - w * sin(g - 0.6) * 14, 0), A(sin(t * 0.8 - 0.7) * 3 + ring * 7, sin(t * 0.9 - 0.8) * 15 * calm - w * sin(g - 1.3) * 19, 0)
			p.bell = A(sin(t * 1.6) * 6 * (1 - ring), 0, sin(t * 7) * 21 * ring + sin(t * 1.3) * 7 * (1 - ring))
			return 0, 0
		end,
		RushHour = function(t, w, p, g)
			-- late on both hands
			local calm = 1 - w
			local bob = legs("RushHour", TWO, w, g, p)
			local tick = sin(t * 3.1)
			p.body = T(0, sin(t * 1.5) * 0.18 * calm - 0.1, 0) * A(sin(t * 0.9) * 2 * calm - w * 5, w * sweep(g) * 9 + sin(t * 0.6) * 9 * calm, w * sin(g) * 6 + tick * 1.6)
			local round = t * 0.06 % 1
			local x = math.clamp((round - 0.6) * 6, 0, 1)
			local spin = x * x * (3 - 2 * x) * 360
			p.hourH = A(0, 0, -spin + sin(t * 1.4) * 4)
			p.minH = A(0, 0, -spin - sin(t * 1.4 + 0.5) * 6)
			local blink = math.max(0, sin(t * 0.8)) ^ 30
			p.eyes = T(math.sin(t * 0.7) * 0.16, sin(t * 1.1) * 0.05, blink * 0.45)
			p.kneeR, p.kneeL = A(sin(t * 2.6) * 13 + w * sin(g) * 14, 0, 4 + sin(t * 1.9) * 7), A(-sin(t * 2.6) * 13 - w * sin(g) * 14, 0, -4 - sin(t * 1.9 + 1) * 7)
			p.shoeR, p.shoeL = A(sin(t * 2.6 - 0.8) * 17, 0, sin(t * 2.0) * 7), A(-sin(t * 2.6 - 0.8) * 17, 0, sin(t * 2.0 + 1) * 7)
			p.chain = A(sin(t * 1.7) * 6 - w * 7, 0, sin(t * 2.2) * 12 - w * sin(g - 0.5) * 8)
			p.ticks = T(0, sin(t * 0.8) * 0.7, 0) * A(0, t * 24 % 360, 0)
			return bob, 0
		end,
		IronHorse = function(t, w, p, g)
			-- its wheels turn with its steps; standing, it scrapes a hoof and looks down the line it has eaten
			local calm = 1 - w
			local bob = legs("IronHorse", PAIRS, w, g, p)
			local round = t * 0.055 % 1
			local function wave(from: number, to: number): number
				return if round > from and round < to then sin((round - from) / (to - from) * math.pi) ^ 2 * calm else 0
			end
			local paw, call = wave(0.1, 0.42), wave(0.55, 0.9)
			local scrape = paw * (0.55 + 0.45 * sin(t * 3))
			p.legFR = (p.legFR or CFrame.identity) * A(scrape * 17, 0, 0)
			p.shinFR = (p.shinFR or CFrame.identity) * A(-scrape * 38, 0, 0)
			p.body = A(sin(t * 0.7) * 0.6 * calm + w * sin(g * 2) * 1 + call * 1.5, w * sin(g) * 1.6, w * sin(g) * 1.6)
			local roll = -math.deg(g) * 0.46 % 360
			p.driveFR, p.driveFL, p.driveBR, p.driveBL = A(roll, 0, 0), A(roll, 0, 0), A(roll, 0, 0), A(roll, 0, 0)
			p.cab = T(0, w * raised(g * 2 - 0.4) * 0.3, 0) * A(sin(t * 0.8) * 0.6, 0, sin(t * 0.7) * 0.8 - w * sin(g - 0.5) * 2)
			p.neckA = A(sin(t * 0.7 - 0.4) * 2 - paw * 8 + call * 7 + w * sin(g * 2 - 0.4) * 3, sin(t * 0.4) * 6 * calm * (1 - paw), 0)
			p.neckB = A(sin(t * 0.7 - 0.9) * 2.5 - paw * 9 + call * 9 - w * sin(g * 2 - 0.7) * 3, sin(t * 0.4 - 0.5) * 8 * calm * (1 - paw), 0)
			p.head = A(sin(t * 0.7 - 1.3) * 3 - paw * 7 + call * 11 + w * sin(g * 2 - 1) * 2, sin(t * 0.4 - 0.9) * 9 * calm, sin(t * 0.6) * 3)
			local chew = 0.5 + 0.5 * sin(t * 2.6)
			p.jaw = A(-chew * 4 - call * 13, chew * 3, 0)
			p.stalk = A(sin(t * 2.6 - 0.6) * 4 - call * 8, sin(t * 1.3) * 6, sin(t * 2.6 - 0.4) * 5)
			local flick = math.max(0, sin(t * 1.4)) ^ 10
			p.earR, p.earL = A(-call * 12 + sin(t * 1.1) * 4, 0, -flick * 12), A(-call * 12 + sin(t * 1.1 + 0.8) * 4, 0, math.max(0, sin(t * 1.2 + 2)) ^ 10 * 12)
			p.maneA = T(0, sin(t * 1.0) * 0.25 + call * 0.8, 0.3 + w * 0.8) * A(sin(t * 0.9) * 3 + w * 4, sin(t * 0.7) * 3, sin(t * 0.8) * 3)
			p.maneB = T(0, sin(t * 1.0 - 0.7) * 0.35 + call * 1.2, 0.3 + w * 1.2) * A(sin(t * 0.9 - 0.7) * 4 + w * 6, sin(t * 0.7 - 0.6) * 4, sin(t * 0.8 - 0.6) * 4)
			p.puff = T(0, sin(t * 1.3) * 0.5 + call * 3 + w * raised(g * 2) * 1, w * 1.4) * A(sin(t * 0.8) * 3 + w * 6, sin(t * 0.5) * 6, 0)
			p.tailA = A(sin(t * 0.6) * 1.5, sin(t * 0.7) * 6 * calm - w * sin(g) * 5, 0)
			p.tailB = A(sin(t * 0.6 - 0.6) * 2, sin(t * 0.7 - 0.8) * 7 * calm - w * sin(g - 0.7) * 6, 0)
			p.chest = T(0, 0, sin(t * 0.8) * 0.12)
			p.sparks = T(0, sin(t * 0.6) * 1.4, 0) * A(0, t * 13 % 360, 0)
			return bob, 0
		end,
		Tarsier = function(t, w, p, g)
			-- nods off, jerks awake, looks everywhere at once; on the way it hops
			local calm = 1 - w
			local step = g / (2 * math.pi) % 1
			local flying = step < HOP
			local air = if flying then sin(step / HOP * math.pi) * w else 0
			local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
			local slide = (1 - HOP) / 2 * (gait.Tarsier.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
			local low = w - air
			local round = t * 0.09 % 1
			local x = math.clamp((round - 0.25) * 3, 0, 1) * (1 - math.clamp((round - 0.62) * 16, 0, 1))
			local nod = x * x * calm
			local wake = math.clamp(1 - math.abs(round - 0.72) * 9, 0, 1) * calm
			p.body = T(0, -low * 0.25 + sin(t * 1.6) * 0.05 * calm, slide) * A(push * 14 * air - nod * 5 + wake * 3, 0, sin(t * 0.8) * 2 * calm)
			p.head = A(-push * 8 * air - nod * 22 + wake * 7, sin(t * 0.7) * 10 * calm * (1 - nod), nod * 9 + sin(t * 0.8 + 1) * 2)
			local glance = math.floor(t * 1.3)
			local lookX, lookY = sin(glance * 12.9) * 0.3 * (1 - nod), sin(glance * 37.7) * 0.18 - nod * 0.3
			p.pupilR = T(lookX + sin(t * 31) * 0.02, lookY, math.abs(lookX) * 0.2)
			p.pupilL = T(lookX * 0.8, lookY + sin(t * 29) * 0.02, math.abs(lookX) * 0.2)
			p.mask = A(-push * 3 * air + wake * 5, 0, sin(t * 0.9) * 1.5)
			local flick = math.max(0, sin(t * 1.7)) ^ 12
			p.earR, p.earL = A(-push * 12 * air, wake * 14, -flick * 10 - nod * 16 + wake * 9), A(-push * 12 * air, -wake * 14, flick * 6 + nod * 16 - wake * 9)
			p.hopR, p.hopL = A(-(push + 0.5) * 27 * air, 0, 0), A(-(push + 0.5) * 27 * air, 0, 0)
			p.hands = T(0, sin(t * 1.6) * 0.05 - nod * 0.2, 0) * A(air * 8, 0, 0)
			p.tailA = A(-push * 14 * air + sin(t * 1.0) * 3, sin(t * 0.7) * 9, 0)
			p.tailB = A(-push * 16 * air + sin(t * 1.0 - 0.9) * 6 - nod * 9, sin(t * 0.7 - 0.8) * 13, sin(t * 0.9) * 5)
			p.drops = T(0, sin(t * 1.1) * 0.2, slide) * A(0, t * 38 % 360, 0)
			return air * 2.6, 0
		end,
		Toucant = function(t, w, p, g)
			-- every now and then the beak wins, and he hangs there on the end of it, kicking
			local calm = 1 - w
			local bob = legs("Toucant", TWO, w, g, p)
			local round = t * 0.07 % 1
			local x = math.clamp((round - 0.3) * 13, 0, 1) - math.clamp((round - 0.7) * 9, 0, 1)
			local tip = x * x * (3 - 2 * x) * calm
			local knock = math.max(0, 1 - math.abs(round - 0.39) * 40) * calm
			p.body = T(0, tip * 0.7 + knock * 0.3, 0) * A(-tip * 31 + knock * 3 + sin(t * 1.1) * 2 * calm * (1 - tip) - w * 5 + w * sin(g * 2) * 3, w * sweep(g) * 8, w * sin(g) * 11)
			p.head = A(sin(t * 1.1 - 0.5) * 3 * calm * (1 - tip) - w * sin(g * 2 - 0.5) * 4, sin(t * 0.6) * 15 * calm * (1 - tip) - w * sweep(g - 0.4) * 12, -w * sin(g - 0.4) * 6 + sin(t * 0.9) * 3 * calm)
			p.jaw = A(-math.max(0, sin(t * 2.2)) ^ 4 * 5 * (1 - tip) + tip * 2)
			for i, name in { "R", "L" } do
				local side = if i == 1 then 1 else -1
				local kick = sin(t * 6.4 + i * math.pi)
				p["leg" .. name] = (p["leg" .. name] or CFrame.identity) * T(0, tip * 0.9, -tip * 1.1) * A(tip * (kick * 21 + 8), 0, 0)
				local beat = sin(t * 6.8) * tip
				p["wing" .. name] = A(tip * 6 + w * 3, 0, side * (6 + tip * 36 + beat * 20 + sin(t * 1.3) * 3 * calm + w * (8 + sin(g * 2) * 7)))
				p["lid" .. name] = A(0, 0, side * (sin(t * 0.9) * 4 - tip * 12))
			end
			p.tail = A(tip * 18 + sin(t * 1.4) * 4 + w * sin(g * 2) * 7, w * sin(g) * 9, 0)
			p.crest = A(sin(t * 1.2) * 4 - w * 9 + tip * 12 + knock * 8, 0, sin(t * 1.0) * 3)
			return bob, 0
		end,
		Seedcopter = function(t, w, p, g)
			-- the seed turns, the tamarin steers with his legs
			local calm = 1 - w
			p.rotor = A(sin(t * 0.9) * 2, t * 165 % 360, 0)
			p.body = A(-w * 9 + sin(t * 0.8) * 3 * calm, sin(t * 0.5) * 16 * calm, sin(t * 0.7) * 5 * calm + w * sin(g) * 6)
			p.monkey = A(-w * 13 + sin(t * 1.6) * 7 * calm + w * sin(g * 2) * 3, sin(t * 0.9) * 6, sin(t * 1.2) * 6 * calm + w * sin(g - 0.6) * 8)
			p.head = A(w * 15 - sin(t * 1.6) * 5 * calm, sin(t * 0.7) * 26 * calm, sin(t * 0.9) * 6)
			p.mane = A(sin(t * 5) * 1.5, 0, sin(t * 4.1) * 2)
			local kick = sin(t * 2.7)
			p.legR, p.legL = A(kick * 21 - w * 18, 0, 3), A(-kick * 21 - w * 18, 0, -3)
			p.shinR, p.shinL = A(-14 + sin(t * 2.7 - 0.9) * 18 - w * 12, 0, 0), A(-14 - sin(t * 2.7 - 0.9) * 18 - w * 12, 0, 0)
			p.tailA = A(sin(t * 1.3) * 6 - w * 9, sin(t * 0.9) * 13, 0)
			p.tailB = A(sin(t * 1.3 - 0.8) * 9, sin(t * 0.9 - 0.7) * 11, sin(t * 1.1) * 7)
			p.scarfA = A(sin(t * 3.4) * 7 + w * 9, sin(t * 2.3) * 9, 0)
			p.leafs = T(0, sin(t * 0.7) * 0.8, 0) * A(0, -t * 34 % 360, 0)
			return sin(t * 1.7) * 0.7 + w * sin(g * 2) * 0.4, 0
		end,
		TouchUp = function(t, w, p, g)
			-- dips, dabs, checks with one eye; every step takes two attempts
			local calm = 1 - w
			crawl("TouchUp", PAIRS, w, g, p)
			local round = t * 0.085 % 1
			local dip = if round < 0.3 then sin(round / 0.3 * math.pi) ^ 2 else 0
			local dab = (1 - dip) * math.clamp(math.min(round - 0.3, 1 - round) * 9, 0, 1)
			local sway = sin(t * 1.9) * calm + sin(g * 2) * w
			p.body = T(0, w * raised(g * 2) * 0.16 + sin(t * 0.95) * 0.08, sway * 0.42) * A(sway * 1.6, w * sin(g) * 5, w * sin(g) * 2.5 + sin(t * 0.8) * 1.5 * calm)
			p.head = A(-sway * 2 + sin(t * 0.7) * 3, sin(t * 0.45) * 9 * calm - w * sin(g) * 5, sin(t * 0.6) * 3)
			-- one looks where it is going, the other at the work
			p.eyeR = A(sin(t * 1.1) * 17, -10 + sin(t * 0.8) * 24, 0)
			p.eyeL = A(9 + sin(t * 1.7 + 2) * 14, 24 + sin(t * 1.3 + 1) * 21, 0)
			p.tongue = T(0, 0, 0) * A(sin(t * 2.1) * 6, 0, sin(t * 1.6) * 9)
			p.tailA = A(sin(t * 0.9) * 1.5 + dip * 3, sin(t * 0.7) * 2 - w * sin(g - 0.5) * 3, 0)
			p.tailB = A(dip * 17 + sin(t * 2.4) * 2 * dab, sin(t * 1.2) * 6 * dab, sin(t * 1.2) * 3 * dab)
			p.tailC = A(-dip * 46 + (sin(t * 2.4 - 0.5) * 8 + 2) * dab, sin(t * 1.2 - 0.4) * 9 * dab, 0)
			p.pot = A(sway * -1.4, 0, w * sin(g - 0.4) * -3 + dip * sin(t * 4) * 1.5)
			p.drips = T(0, -(t * 0.7 % 1) * 1.1, 0)
			return 0, 0
		end,
		Rosette = function(t, w, p, g)
			-- prowls; standing she goes flat, and her hips give her away
			local calm = 1 - w
			local bob = legs("Rosette", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local low = if round > 0.45 and round < 0.9 then sin((round - 0.45) / 0.45 * math.pi) ^ 2 * calm else 0
			local wiggle = sin(t * 5.2) * low
			p.body = T(wiggle * 0.12, -low * 1.5 - w * 0.4, 0) * A(-low * 4 + sin(t * 0.9) * 0.8 * calm + w * sin(g * 2) * 1.6, wiggle * 3 + w * sin(g) * 3.5, w * sin(g) * 3 + wiggle * 1.2)
			p.neck = A(-low * 7 - w * 6 + sin(t * 0.9 - 0.4) * 2 - w * sin(g * 2 - 0.4) * 2, -wiggle * 3 + sin(t * 0.4) * 11 * calm * (1 - low) - w * sin(g) * 3, 0)
			p.head = A(low * 11 + w * 6 + sin(t * 0.9 - 0.8) * 2 + w * sin(g * 2 - 0.8) * 2, sin(t * 0.4 - 0.5) * 15 * calm * (1 - low), sin(t * 0.6) * 4 * (1 - low))
			p.jaw = A(-math.max(0, sin(t * 0.7)) ^ 6 * 11 - 1)
			local flick = math.max(0, sin(t * 1.5)) ^ 12
			p.earR, p.earL = A(-low * 12, 0, -flick * 16), A(-low * 12, 0, math.max(0, sin(t * 1.3 + 2)) ^ 12 * 16)
			p.tailA = A(sin(t * 0.8) * 4 + low * 6, sin(t * 0.9) * 11 + w * sin(g) * 5, 0)
			p.tailB = A(sin(t * 0.8 - 0.8) * 7, sin(t * 0.9 - 0.8) * 16 + wiggle * 6, 0)
			p.tailC = A(sin(t * 0.8 - 1.6) * 9 - low * 6, sin(t * 0.9 - 1.6) * 19 + wiggle * 9, sin(t * 0.9 - 1.9) * 9)
			p.wings = T(0, sin(t * 2.1) * 0.5, 0) * A(0, -t * 27 % 360, sin(t * 1.4) * 4)
			p.petals = T(0, sin(t * 0.7) * 0.7, 0) * A(0, t * 16 % 360, 0)
			return bob, 0
		end,
		LongNap = function(t, w, p, g)
			-- walks in his sleep. Once in a while one eye opens, thinks about it, and closes again
			local calm = 1 - w
			local bob = legs("LongNap", TWO, w, g, p)
			local round = t * 0.045 % 1
			local function wave(from: number, to: number): number
				return if round > from and round < to then sin((round - from) / (to - from) * math.pi) ^ 2 else 0
			end
			local peek, yawn = wave(0.12, 0.36), wave(0.55, 0.92)
			local breath = sin(t * 0.8)
			p.body = T(0, breath * 0.25 * calm, 0) * A(breath * 0.9 * calm + yawn * 3 - w * 3, w * sweep(g) * 4, w * sin(g) * 4 + sin(t * 0.4) * 1.2 * calm)
			p.head = A(breath * 1.6 - 3 * calm + yawn * 12 - peek * 2, sin(t * 0.3) * 6 * calm + peek * 9 - w * sweep(g) * 3, sin(t * 0.4 + 0.8) * 5 * (1 - yawn) - w * sin(g - 0.5) * 4)
			p.lidR = T(0, peek * 1.7, peek * 0.9) * A(peek * 24, 0, 0)
			p.lidL = T(0, 0, 0) * A(-breath * 1.5, 0, 0)
			p.jaw = T(0, -yawn * 1.2, 0) * A(-yawn * 15 - math.max(0, breath) * 2, 0, 0)
			-- the bubble grows with his breath and is gone when he yawns
			p.bubble = T(breath * 0.25, breath * 0.3 - yawn * 0.6, -breath * 0.45 + yawn * 6)
			p.armAR, p.armAL = A(-w * sweep(g) * 9 + yawn * 12 + breath * 1, 0, yawn * 9 + breath * 0.8), A(w * sweep(g) * 9 + yawn * 12 + breath * 1, 0, -yawn * 9 - breath * 0.8)
			p.armBR, p.armBL = A(yawn * 9 + w * (3 - sin(g - 0.6) * 5), 0, 0), A(yawn * 9 + w * (3 + sin(g - 0.6) * 5), 0, 0)
			p.clawR, p.clawL = A(yawn * 11 + sin(t * 0.8 - 0.7) * 3 * calm - w * sin(g - 1) * 6, 0, 0), A(yawn * 11 + sin(t * 0.8 - 0.7) * 3 * calm + w * sin(g - 1) * 6, 0, 0)
			p.groveR, p.groveL = A(sin(t * 0.6) * 1, 0, sin(t * 0.5) * 1.2 - w * sin(g - 0.7) * 1.6), A(sin(t * 0.6 + 1) * 1, 0, sin(t * 0.5 + 0.8) * 1.2 - w * sin(g - 0.7) * 1.6)
			p.bridge = T(0, sin(t * 0.9) * 0.12, 0) * A(sin(t * 0.9) * 2.4, 0, sin(t * 0.5 + 0.4) * 1)
			p.fall = A(sin(t * 0.7) * 1 + w * 2, sin(t * 0.5) * 1, sin(t * 1.1) * 0.8 - w * sin(g - 0.8) * 2)
			p.crown = A(sin(t * 1.0) * 2 + yawn * 3, 0, sin(t * 0.8) * 2)
			p.flock = T(0, sin(t * 0.7) * 1 + yawn * 2.5, 0) * A(0, -t * 17 % 360, sin(t * 0.5) * 3)
			p.rain = T(0, -(t * 0.4 % 1) * 5, 0)
			return bob, 0
		end,
		PopcornPoodle = function(t, w, p, g)
			-- first prize, and it knows. Now and then it sits up and waits for the applause
			local calm = 1 - w
			local bob = legs("PopcornPoodle", PAIRS, w, g, p)
			local round = t * 0.075 % 1
			local beg = if round > 0.45 and round < 0.9 then sin((round - 0.45) / 0.45 * math.pi) ^ 2 * calm else 0
			local up = A(beg * 52, 0, 0)
			p.body = up * A(sin(t * 1.6) * 1.2 * calm + w * sin(g * 2) * 3, w * sin(g) * 3, w * sin(g) * 3)
			for _, name in { "legFL", "legFR" } do
				-- the front paws are lifted by the body
				local to = Vector3.new(0, 0.4, 3.4)
				local side = if name == "legFR" then 1 else 0
				p[name] = CFrame.new(to) * up * CFrame.new(-to) * (p[name] or CFrame.identity) * A(-beg * 46 + beg * sin(t * 5 + side * 2) * 9, 0, 0)
			end
			p.neck = A(-beg * 22 + sin(t * 1.1) * 3 * calm - w * sin(g * 2 - 0.5) * 5, sin(t * 0.6) * 12 * calm * (1 - beg), 0)
			p.head = A(6 - beg * 20 + sin(t * 1.1 - 0.6) * 4, sin(t * 0.6 - 0.5) * 20 * calm * (1 - beg), sin(t * 0.8) * 6 + beg * sin(t * 2) * 8)
			p.hat = A(sin(t * 1.1 - 1) * 3, 0, sin(t * 0.8 - 0.7) * 5 - w * sin(g - 0.6) * 6)
			local flop = w * raised(g * 2)
			p.earR, p.earL = A(sin(t * 1.4) * 4, 0, 5 + sin(t * 1.7) * 4 + flop * 16), A(sin(t * 1.4 + 1) * 4, 0, -5 - sin(t * 1.7 + 0.8) * 4 - flop * 16)
			p.tail = A(sin(t * 1.3) * 6, 0, sin(t * 5.5) * (13 + beg * 8))
			p.pops = T(0, math.abs(sin(t * 3.4)) * 0.9, 0) * A(0, t * 34 % 360, 0)
			return bob, 0
		end,
		LooseCannon = function(t, w, p, g)
			-- plays fetch with itself: throws the ball out, and catches it
			local calm = 1 - w
			local round = t * 0.085 % 1
			local flight = math.clamp((round - 0.5) / 0.26, 0, 1)
			local kick = if round > 0.5 and round < 0.72 then sin((round - 0.5) / 0.22 * math.pi) ^ 2 * calm else 0
			local crouch = if round > 0.36 and round < 0.52 then sin((round - 0.36) / 0.16 * math.pi) ^ 2 * calm else 0
			local back = kick * 1.5
			local happy = sin(t * 5) * calm
			p.wheels = T(0, 0, back) * A((-math.deg(g) + back * 13) % 360, 0, 0)
			p.body = T(0, w * math.abs(sin(g * 2)) * 0.22, back) * A(-w * math.abs(sin(g * 2)) * 2, happy * 2.4 + w * sin(g) * 4, 0)
			p.barrel = A(sin(t * 1.3) * 5 * calm - crouch * 13 + kick * 12 + w * sin(g * 2) * 5, sin(t * 0.7) * 5 * calm, sin(t * 0.9) * 4 + w * sin(g) * 4)
			local out = 4 * flight * (1 - flight)
			p.ball = T(0, out * 7.5, -out * 6.5) * A(flight * 360 + sin(t * 1.9) * 6, 0, sin(t * 1.5) * 9 * (1 - out))
			local puffs = math.clamp((round - 0.5) / 0.12, 0, 1) * (1 - math.clamp((round - 0.72) / 0.16, 0, 1))
			p.smoke = T(0, puffs * 2.9, -puffs * 3.2) * A(0, 0, puffs * 30)
			local blink = math.max(0, sin(t * 0.9)) ^ 24
			p.eyeR, p.eyeL = T(0, crouch * -0.3 + out * 0.35 - blink * 0.2, 0) * A(out * 16, sin(t * 0.8) * 9, 0), T(0, crouch * -0.3 + out * 0.35, 0) * A(out * 16, sin(t * 0.8) * 9, 0)
			p.fuseA = A(sin(t * 1.4) * 5 + crouch * 8, 0, sin(t * 7) * (11 + crouch * 6) + w * sin(g * 2) * 6)
			p.fuseB = A(sin(t * 1.4 - 0.7) * 7, 0, sin(t * 7 - 0.8) * 15 + w * sin(g * 2 - 0.6) * 8)
			local frame = math.floor(t * 10)
			p.spark = T(sin(frame * 12.9) * 0.16, math.abs(sin(frame * 37.7)) * 0.22, 0) * A(0, t * 90 % 360, 0)
			p.chain = A(0, sin(t * 5 - 0.6) * 6 * calm - w * sin(g - 0.5) * 12, 0)
			return 0, 0
		end,
		TrapezeLemur = function(t, w, p, g)
			-- the stars hold still, and everything under them is one long swing
			local calm = 1 - w
			local swing, late, later = calm * sin(t * 1.25) * 11 + w * sin(g) * 25, calm * sin(t * 1.25 - 0.7) * 11 + w * sin(g - 0.6) * 25, calm * sin(t * 1.25 - 1.3) * 11 + w * sin(g - 1.1) * 25
			local round = t * 0.07 % 1
			local wave = if round > 0.5 and round < 0.88 then sin((round - 0.5) / 0.38 * math.pi) ^ 2 * calm else 0
			p.stars = T(0, sin(t * 0.9) * 0.18, 0) * A(0, 0, sin(t * 0.7) * 3)
			p.swing = A(swing, 0, 0)
			p.body = A(-late * 0.5, sin(t * 0.5) * 8 * calm + wave * 10, wave * 11)
			p.head = A(-late * 0.35 + 3, sin(t * 0.6) * 24 * calm * (1 - wave), -wave * 9 + sin(t * 0.8) * 5)
			p.armR = A(0, 0, -wave * (56 + sin(t * 5) * 6))
			p.armL = A(0, 0, -wave * 9)
			p.hips = A(-later * 0.6 - w * 6, 0, sin(t * 0.9) * 4 + wave * 7)
			p.legR, p.legL = A(-later * 0.5 + 10 + sin(t * 1.3) * 6, 0, 4 + wave * 13), A(-later * 0.5 + 5 - sin(t * 1.3) * 6, 0, -4 + wave * 5)
			p.shinR, p.shinL = A(-14 + sin(t * 1.3 - 0.6) * 8, 0, 0), A(-9 - sin(t * 1.3 - 0.6) * 8, 0, 0)
			p.tailA = A(sin(t * 1.25 - 1.5) * 6 - w * sin(g - 1.5) * 9, sin(t * 0.8) * 7, sin(t * 1.0) * 5)
			p.tailB = A(sin(t * 1.25 - 2) * 7 - w * sin(g - 2) * 9, 0, sin(t * 1.0 - 0.7) * 8)
			p.tailC = A(sin(t * 1.25 - 2.5) * 8 - w * sin(g - 2.5) * 9, 0, sin(t * 1.0 - 1.4) * 12)
			p.dust = T(0, sin(t * 0.8) * 0.6, 0) * A(0, t * 14 % 360, 0)
			return 0.3 + sin(t * 0.9) * 0.2, 0
		end,
		CarouselHare = function(t, w, p, g)
			-- up and down, up and down. Only its head is not made of wood any more
			local calm = 1 - w
			local rise, tilt = calm * sin(t * 1.1) + w * sin(g * 2), calm * cos(t * 1.1) + w * cos(g * 2)
			local round = t * 0.06 % 1
			local look = if round > 0.4 and round < 0.86 then sin((round - 0.4) / 0.46 * math.pi) ^ 2 * calm else 0
			p.pole = A(0, -t * 40 % 360, 0)
			p.base = A(0, t * 16 % 360, 0)
			p.hare = T(0, rise * 1.8, 0) * A(tilt * (5 + w * 4), sin(t * 0.35) * 14 * calm, 0)
			p.head = A(-tilt * 3 - look * 5 + 2, look * 46, look * 7)
			p.earR, p.earL = A(-rise * 6 - w * 8 + look * 12, 0, sin(t * 1.3) * 3), A(-rise * 6 - w * 8 + math.max(0, sin(t * 1.7)) ^ 12 * 14, 0, -sin(t * 1.3) * 3)
			p.ribA = A(sin(t * 1.4) * 5, sin(t * 1.1) * 13, sin(t * 1.8) * 6)
			p.ribB = A(sin(t * 1.4 + 1.6) * 6, sin(t * 1.1 + 1.2) * 15, sin(t * 1.8 + 1) * 6)
			p.bells = A(-tilt * 9 + sin(t * 4) * 3, 0, sin(t * 3.1) * 5)
			p.glints = T(0, sin(t * 0.7) * 0.8, 0) * A(0, -t * 17 % 360, 0)
			return 0, 0
		end,
		FirehoopLion = function(t, w, p, g)
			-- slow and heavy, and the fire always a little faster than the lion
			local calm = 1 - w
			local bob = legs("FirehoopLion", PAIRS, w, g, p)
			local round = t * 0.06 % 1
			local function wave(from: number, to: number): number
				return if round > from and round < to then sin((round - from) / (to - from) * math.pi) ^ 2 * calm else 0
			end
			local roar, paw = wave(0.5, 0.84), wave(0.08, 0.4)
			p.legFR = (p.legFR or CFrame.identity) * A(paw * 34, 0, 0)
			p.shinFR = (p.shinFR or CFrame.identity) * A(-paw * (44 + sin(t * 2.4) * 8), 0, 0)
			p.body = A(sin(t * 0.9) * 0.8 * calm + w * sin(g * 2) * 1.5, w * sin(g) * 2, w * sin(g) * 2)
			p.neck = A(sin(t * 0.8) * 2 * calm + roar * 9 - paw * 5 - w * sin(g * 2 - 0.4) * 3, sin(t * 0.45) * 9 * calm, 0)
			p.head = A(sin(t * 0.8 - 0.6) * 3 + roar * 11 - paw * 6 + w * 3, sin(t * 0.45 - 0.5) * 15 * calm * (1 - roar), sin(t * 0.6) * 4)
			p.jaw = A(-2 - roar * (24 + sin(t * 9) * 3) - math.max(0, sin(t * 1.9)) * 3, 0, 0)
			local flick = math.max(0, sin(t * 1.3)) ^ 12
			p.earR, p.earL = A(-roar * 14, 0, -flick * 14), A(-roar * 14, 0, math.max(0, sin(t * 1.1 + 2)) ^ 12 * 14)
			p.hoop = T(0, sin(t * 1.1) * 0.14, -roar * 0.7) * A(sin(t * 0.8 - 0.4) * 2 - w * sin(g * 2 - 0.8) * 3, sin(t * 0.7) * 4, 0)
			p.fireA, p.fireB, p.fireC = A(0, 0, t * 26 % 360), A(0, 0, t * 41 % 360), A(0, 0, t * 58 % 360)
			p.tailA = A(sin(t * 0.9) * 7, sin(t * 1.2) * 12 + w * sin(g) * 8, 0)
			p.tailB = A(sin(t * 0.9 - 0.8) * 9 - w * 8, sin(t * 1.2 - 0.9) * 13 + w * sin(g - 0.8) * 9, 0)
			p.torch = A(sin(t * 5) * 4 - w * 9, t * 50 % 360, sin(t * 4.1) * 5)
			p.sparks = T(0, sin(t * 1.7) * 0.7 + roar * 1.2, 0) * A(0, 0, t * 33 % 360)
			return bob, 0
		end,
		BigTop = function(t, w, p, g)
			-- it swims like a jellyfish: closes with a push, opens slowly, and everything that hangs from it answers later
			local calm = 1 - w
			local function beat(late: number): number
				local x = calm * sin(t * 1.15 - late) + w * sin(g * 2 - late)
				local y = calm * cos(t * 1.15 - late) + w * cos(g * 2 - late)
				return x + 0.35 * x * y
			end
			local function hinge(at: number, x: number, y: number): CFrame
				return A(0, -at, 0) * A(x, 0, y) * A(0, at, 0)
			end
			local open = beat(0)
			p.crown = A(sin(t * 0.5) * 1.4 * calm - w * 5, sin(t * 0.3) * 7 * calm, sin(t * 0.6) * 1.6)
			for i = 1, 12 do
				p["lobe" .. i] = hinge((i - 1) * 30, 1.5 + open * 5 + sin(t * 0.9 + i * 1.3) * 0.7, 0)
			end
			local round = t * 0.045 % 1
			-- one long, slow blink
			local x = 1 - math.clamp((round - 0.4) * 11, 0, 1) + math.clamp((round - 0.56) * 11, 0, 1)
			local awake = x * x * (3 - 2 * x)
			p.lidR, p.lidL = hinge(30, awake * 122 + sin(t * 1.1) * 4, 0), hinge(-30, awake * 118 + sin(t * 1.1 + 0.4) * 4, 0)
			p.light = T(0, beat(0.7) * 0.5, 0) * A(sin(t * 0.7) * 4 - w * 5, sin(t * 0.4) * 8, sin(t * 0.8 + 1) * 4)
			p.bar = A(sin(t * 1.3) * 15, 0, sin(t * 0.9) * 4)
			for i = 1, 8 do
				local at = 54 + (i - 1) * 36
				p["silkA" .. i] = hinge(at, 3 + beat(0.8 + i * 0.25) * 6 + sin(t * 0.8 + i * 2) * 3, sin(t * 0.9 + i * 1.7) * 5)
				p["silkB" .. i] = hinge(at, 4 + beat(1.7 + i * 0.25) * 9 + sin(t * 0.8 + i * 2 - 0.9) * 5, sin(t * 0.9 + i * 1.7 - 1) * 8)
			end
			for i = 1, 6 do
				p["rope" .. i] = hinge((i - 0.5) * 60, 4 - open * 3 + beat(1.2) * 4, sin(t * 0.9 + i * 1.9) * 6)
			end
			p.flag = A(sin(t * 1.6) * 5, sin(t * 1.3) * 12, sin(t * 2.3) * 6)
			p.motes = T(0, sin(t * 0.5) * 1.6, 0) * A(0, t * 10 % 360, 0)
			return 1.6 - beat(0.5) * 1.3, 0
		end,
	} :: any
end
