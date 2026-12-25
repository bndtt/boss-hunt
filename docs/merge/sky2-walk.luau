-- Not game code. After branch walk is merged, these lines go into GAIT ...
	LionDog = { leg = 7.4, swing = 22 },
	HeavenGuard = { leg = 7.9, swing = 24 },
	StarEmperor = { stride = 12 },

-- ... and these three replace the ones in MOVES, so that the feet follow the ground.
	LionDog = function(t, w, p, g)
		local bob = legs("LionDog", PAIRS, w, g, p)
		-- at rest one paw lies on the ball and rocks it; walking, he pushes it along in front of that paw
		local rock = sin(t * 1.1) * 4
		p.legFR *= A((1 - w) * (82 + rock))
		p.shinFR = (p.shinFR or CFrame.identity) * A(-(1 - w) * (74 + rock))
		p.ball = T(0, 0, -w * (2.6 + sin(g) * 0.3)) * A(-math.deg(g * 1.2) - (1 - w) * rock * 3)
		p.body = A(w * sin(g * 2) * 1.5, 0, w * sin(g) * 2)
		p.head = A(sin(t * 1.1) * 3 + w * sin(g * 2) * 2, sin(t * 0.5) * 16 * (1 - w), sin(t * 0.7) * 5 * (1 - w))
		p.jaw = A(-4 - 7 * math.max(0, sin(t * 1.6)) ^ 2)
		p.tail = A(sin(t * 1.7) * 5, sin(t * 2.4) * 16, 0)
		return bob, 0
	end,
	HeavenGuard = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.1) * 1.5 - w * 3, w * s * 6, 0)
		p.head = A(sin(t * 1.1 + 1) * 2 + w * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.plume = A(sin(t * 1.5) * 5 + w * 6, 0, sin(t * 1.1) * 5)
		-- the forearms turn back what the arms do, so that the halberd and the gate stay upright
		local lift = math.max(0, sin(t * 0.8)) ^ 10 * (1 - w)
		p.armR, p.armL = T(0, lift * 0.9 + w * 0.5, 0) * A(w * s * 10, 0, 3), A(sin(t * 1.1) * 2 - w * s * 6, 0, -3)
		p.foreR, p.foreL = A(-w * s * 10, 0, -3), A(-sin(t * 1.1) * 2 + w * s * 6, 0, 3)
		p.gate = A(0, sin(t * 0.7) * 3, w * s * 2)
		p.ribbonR, p.ribbonL = A(sin(t * 1.4) * 6 - w * 10, sin(t * 0.9) * 8, 0), A(sin(t * 1.4 + 1) * 6 - w * 10, -sin(t * 0.9 + 1) * 8, 0)
		return legs("HeavenGuard", TWO, w, g, p), 0
	end,
	StarEmperor = function(t, w, p, g)
		-- the sky in his robe turns, the near stars faster than the far ones
		p.starsA, p.starsB = A(0, t * 9 % 360, 0), A(0, -t * 5 % 360, 0)
		p.ringA, p.ringB = A(0, 0, t * 12 % 360), A(0, sin(t * 0.5) * 14, 0) * A(0, 24, 0) * A(0, 0, -t * 20 % 360) * A(0, -24, 0)
		p.crownStar = T(0, sin(t * 1.4) * 0.5, 0) * A(0, t * 40 % 360, 0)
		p.galaxy = T(0, sin(t * 1.2) * 0.5, 0) * A(-50) * A(0, -t * 50 % 360, 0) * A(50)
		p.moons = T(0, sin(t * 1.2 + 1.5) * 0.5, 0) * A(0, t * 34 % 360, 0)
		local s = sweep(g)
		-- the feet slide under the hem: legs that swing would come through the robe
		local up = cos(g)
		p.legL, p.legR = T(0, w * math.max(0, -up) * 0.9, w * s * 3), T(0, w * math.max(0, up) * 0.9, -w * s * 3)
		p.robe = A(-w * 0.6, w * s * 3, sin(t * 0.7) * 0.8 + w * s * 1.2)
		p.tabard = A(sin(t * 0.9) * 1 + w * (1 + math.abs(s) * 2), 0, sin(t * 0.7) * 1.5 - w * s * 2)
		p.torso = A(sin(t * 0.8) * 1.2, sin(t * 0.4) * 5 - w * s * 5, 0)
		p.head = A(-4 + sin(t * 0.8 + 1) * 3, sin(t * 0.45) * 12 * (1 - w * 0.6), sin(t * 0.6) * 2)
		p.beard = A(sin(t * 1.1) * 3 + 2 - w * 5, 0, sin(t * 0.9) * 4)
		-- one hand rises while the other sinks, as if weighing two skies
		local weigh = sin(t * 0.65)
		p.armR, p.armL = A(4 + weigh * 7 - w * s * 5, 0, 3 + weigh * 5), A(4 - weigh * 7 + w * s * 5, 0, -3 + weigh * 5)
		p.handR, p.handL = A(-4 - weigh * 7), A(-4 + weigh * 7)
		p.sashR, p.sashL = A(sin(t * 1.3) * 5 - w * 8, sin(t * 0.9) * 8, 0), A(sin(t * 1.3 + 1) * 5 - w * 8, -sin(t * 0.9 + 1) * 8, 0)
		return w * math.abs(s) * 0.4, 0
	end,
