-- The finishing scenes of the Underwater Palace: the Tide Trident brings the sea to dry land, the Abyss Anchor fishes in
-- the sky. fx/Strikes hands over what every scene shares and plays these like its own.
local fx = script.Parent.Parent
local Clock = require(fx.Clock)
local Snd = require(fx.Snd)
local Stage = require(fx.Stage)
local Vfx = require(fx.Vfx)
local Weapons = require(fx.Weapons)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))

local Ease, rnd = Clock.Ease, Vfx.rnd
local V, UP, WHITE = Vector3.new, Vector3.yAxis, Color3.new(1, 1, 1)
local AQUA = Weapons.color.TideTrident or Color3.fromRGB(40, 226, 235)
local ABYSS = Weapons.color.AbyssAnchor or Color3.fromRGB(60, 200, 255)
local PEARL, FOAM = Color3.fromRGB(255, 196, 214), Color3.fromRGB(214, 246, 255)
local GOLD = Color3.fromRGB(255, 206, 96)
local SEA = { asset = "SeaFx" }
local HELD = 0.72 -- a weapon's size in the hand
local FLIP = CFrame.Angles(math.pi, 0, 0)

-- Puts a weapon at `at` with its long axis along `up` and its edge leading along `edge`, which must be square to it.
local function aim(at: Vector3, up: Vector3, edge: Vector3): CFrame
	return CFrame.fromMatrix(at, up:Cross(-edge), up, -edge)
end

local function pulse(a: number, first: number, last: number): number
	return math.min(1, a / first) * math.min(1, (1 - a) / last)
end

-- A crown of water with foam under it.
local function splash(at: Vector3, radius: number, height: number, seconds: number, down: boolean?)
	local cf = CFrame.new(at) * CFrame.Angles(0, rnd:NextNumber(0, 6), 0) * (if down then FLIP else CFrame.identity)
	Vfx.play("splash", seconds, SEA, function(a)
		local r = radius * (0.55 + 0.6 * Ease.out5(a))
		return cf, V(r, height * math.sin(math.min(1, 0.12 + a) * math.pi) ^ 0.7 + 0.01, r)
	end)
	Vfx.burst(at + UP, "dust", 14, FOAM, 0.5 + radius * 0.07)
end

local function drops(at: Vector3, count: number, speed: number, up: number, size: number, floor: number, spread: number)
	if count >= 1 then
		Vfx.shards(at, { asset = "SeaFx", shape = "drop", count = math.floor(count), color = WHITE, color2 = FOAM, speed = speed, up = up, gravity = 70, size = size, life = 1.4, floor = floor + 0.2, spread = spread })
	end
end

-- Where a camera on the line to `eye` clears the rings of the impact, which reach further than a small creature is filmed from.
local function clearOf(ctx, eye: Vector3): Vector3
	return ctx.G + (eye - ctx.G).Unit * math.max(38, ctx.h * 1.35) * 0.95
end

-- One of the two pieces a great wave or a pillar is made of, moved together.
local function pair(a: string, b: string)
	local parts = { Vfx.shape(a, CFrame.identity, 0.01, SEA), Vfx.shape(b, CFrame.identity, 0.01, SEA) }
	return function(cf: CFrame, size: Vector3, trans: number?)
		for _, p in parts do
			Vfx.set(p, cf, size, trans)
		end
	end, function()
		for _, p in parts do
			p:Destroy()
		end
	end
end

-- A column of the sea shooting out of the ground. `seconds` is its whole life.
local function pillar(at: CFrame, radius: number, height: number, seconds: number)
	local set, stop = pair("pillar", "pillarFoam")
	local rise, fall = math.min(0.13, seconds * 0.3), math.min(0.4, seconds * 0.5)
	Clock.go(seconds, function(a)
		local t, left = a * seconds, seconds * (1 - a)
		local y = if t < rise then Ease.out(t / rise) else 1 + 0.05 * math.sin((t - rise) * 16)
		local thin = if left < fall then left / fall else 1
		set(at * CFrame.Angles(0, -t * 7, 0), V(radius * (0.35 + 0.65 * thin), height * y * (1 - 0.35 * (1 - thin)) + 0.05, radius * (0.35 + 0.65 * thin)), if left < fall then (1 - thin) ^ 1.5 else 0)
	end, stop)
	splash(at.Position, radius * 1.9, height * 0.3, 0.6)
end

-- ============================================================ TIDE TRIDENT: "The Sea Stands Up"
local SURF = { Root = { 0, 62, 0, 0, -0.7, 0 }, Waist = { -14, 14, 6 }, Neck = { 8, -66, 0 }, RightShoulder = { 58, 0, 34 }, RightElbow = { 8 }, LeftShoulder = { 30, 0, -72 }, LeftElbow = { 18 }, RightHip = { 46, 0, 30 }, RightKnee = { -62 }, LeftHip = { 34, 0, -34 }, LeftKnee = { -48 } }
local PLANT = { Waist = { -4, 10, 0 }, Neck = { 14, -8, 0 }, RightShoulder = { 82, 0, 14 }, RightElbow = { 6 }, LeftShoulder = { -14, 0, -20 }, LeftElbow = { 26 }, RightHip = { -10, 0, 8 }, LeftHip = { 14, 0, -8 }, LeftKnee = { -16 } }

-- the wrist keeps the trident upright over the raised arm
local CALL = { Waist = { 12, 0, 0 }, Neck = { 12, 0, 0 }, RightShoulder = { 168, 0, 10 }, RightElbow = { 4 }, RightWrist = { -84 }, LeftShoulder = { -20, 0, -40 }, LeftElbow = { 18 }, RightHip = { -10, 0, 9 }, LeftHip = { 10, 0, -9 } }

-- A globe of water round the giant, which hangs in it.
local function globe(at: Vector3, radius: number): Part
	local ball = Instance.new("Part")
	ball.Shape = Enum.PartType.Ball
	ball.Anchored, ball.CanCollide, ball.CanQuery, ball.CanTouch, ball.CastShadow = true, false, false, false, false
	ball.Material = Enum.Material.SmoothPlastic
	ball.Color = Color3.fromRGB(64, 176, 226)
	ball.Reflectance = 0.12
	ball.Transparency = 0.5
	ball.Size = Vector3.one * radius * 2
	ball.CFrame = CFrame.new(at)
	ball.Parent = Vfx.bin
	return ball
end

local function tideTrident(kit, ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local POSE, face, full = kit.POSE, kit.face, ctx.full
	local function time(id: string): number
		return Tune.get(id) * (if full then 1 else Tune.get("tideShort"))
	end
	local count = Tune.get("tideDrops") * (if full then 1 else 0.5)
	local ground = G + F * ctx.ahead
	local far = math.max(31, h * 1.35)
	local high = math.max(15, h * Tune.get("tideWave")) * (if full then 1 else 0.62)
	-- the wave rolls past this place
	local side = G + R * far * 0.92 + F * (ctx.ahead * 0.5) + UP * math.max(4, high * 0.42)
	local wp = Weapons.held(ctx.char)
	rig:place(face(ground, G))
	Stage.grade({ b = -0.03, c = 0.2, s = 0.05, tint = Color3.fromRGB(176, 226, 255) }, 0.25)

	-- Quiet: he sets the trident down, and the dry road under him turns into the shore of a sea.
	rig:pose(PLANT, if full then 0.3 else 0.1)
	local quiet = time("tideQuiet")
	local shore = ctx.ahead - r - 2
	if full then
		wp.rush = 4
		Stage.dolly(ground - F * 9.5 + R * 5 + UP * 0.9, ground - F * 9 + R * 2.4 + UP * 1.1, ground + UP * 5, ground + UP * 5.6, quiet, 66, 72, Ease.out, -6)
		Vfx.play("beam", quiet + time("tideRise") + time("tideRide"), { color = Color3.fromRGB(30, 130, 200), trans = 0.35 }, function(a)
			local s = shore * Ease.out(math.min(1, a * 2.4))
			return CFrame.new(ground + UP * 0.06), V(s, 0.1, s), 0.35 + 0.65 * math.max(0, a - 0.85) / 0.15
		end)
		for i = 1, 3 do
			Clock.later(quiet * (0.1 + 0.27 * (i - 1)), function()
				Vfx.ring(CFrame.new(ground + UP * 0.25), 1, math.min(shore, 7 + 3 * i), 0.7, if i == 2 then FOAM else AQUA, "ring", 3)
				Snd.play("tick", 0.5 + 0.12 * i, 0.5)
			end)
		end
		-- rain that falls upwards
		for i = 1, math.floor(count * 0.6) do
			local at = ground + V(rnd:NextNumber(-9, 9), 0, rnd:NextNumber(-9, 9))
			local size, climb = rnd:NextNumber(0.25, 0.6), rnd:NextNumber(5, 14)
			Vfx.play("drop", quiet + 0.35, SEA, function(a)
				return CFrame.new(at + UP * climb * a * a), size * pulse(a, 0.3, 0.2)
			end)
		end
		Clock.wait(quiet)
	else
		Stage.look(side, G + F * (r + 5) + UP * h * 0.4, 76, 4)
		Clock.wait(0.1)
	end

	-- Behind him the sea stands up, higher than the giant.
	local wide = math.clamp(h * 0.85, 15, 46) * (if full then 1 else 0.75)
	local deep = high * 0.9
	local from = ground + F * (7 + high * 0.32)
	local to = G + F * (r * 0.4 + high * 0.3)
	local set, stopWave = pair("tsunami", "tsunamiFoam")
	local waveAt, up, spread = from, 0, 1
	local function wave(trans: number?)
		set(CFrame.lookAt(waveAt - UP * high * 1.05 * (1 - up), waveAt - UP * high * 1.05 * (1 - up) - F), V(wide * spread, high, deep), trans)
	end
	rig:pose(CALL, if full then 0.35 else 0.12, Ease.back)
	Snd.play("rush", 0.5, 0.8, 2)
	if full then
		local eye = ground - F * 9 + R * 2.4 + UP * 1.1
		Stage.dolly(eye, eye - F * 1.5 + UP * 0.4, ground + UP * 5.6, from + UP * high * 0.42, time("tideRise") * 0.8, 72, 84, Ease.both, -4)
	end
	local rise = time("tideRise")
	Clock.run(rise, function(a)
		up = Ease.both(a)
		wave()
		Stage.shake(0.12 + 0.3 * a)
	end)

	-- He rides it. The lip carries him over the shore straight at the giant.
	Snd.play("whoosh", 0.5, 1)
	rig:pose(SURF, 0.16)
	local ride = time("tideRide")
	if full then
		-- starts beside the rider and lets him go, so that he stays the hero of a very big picture
		Stage.shot(function(t)
			local a = math.clamp(t / ride, 0, 1)
			local k = Ease.both(math.clamp((a - 0.2) / 0.55, 0, 1))
			local crest = waveAt + UP * high * 0.99
			local near = crest + R * 11 - F * 9 + UP * 3
			return CFrame.lookAt(near:Lerp(side, k), (crest + UP * 2):Lerp(waveAt - F * high * 0.25 + UP * high * 0.55, k)) * CFrame.Angles(0, 0, math.rad(8 - 12 * a)), 70 + 6 * a
		end)
	end
	Stage.lines(0.7, FOAM)
	local spray, stopSpray = Vfx.stream(CFrame.new(from + UP * high), "dust", if full then 60 else 26, FOAM, 0.35 + high * 0.02, V(wide * 1.2, 1, 1))
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(24), 0, 0)
	end
	local lip = Vector3.zero
	Clock.run(ride, function(a)
		waveAt = from:Lerp(to, Ease.both(a))
		wave()
		lip = waveAt + UP * high * 0.99 - F * high * 0.02
		local foot = ground:Lerp(lip, Ease.out(math.min(1, a * 3.5)))
		rig:place(face(foot + R * math.sin(a * 5) * high * 0.06, G))
		spray.CFrame = CFrame.lookAt(lip, lip - F)
		Stage.shake(0.22)
	end)
	stopSpray()
	Stage.lines(0)

	-- The wave shuts round the giant and lifts it. Nothing falls; every drop hangs where it is.
	local lift = h * 0.1
	local heart = M + UP * lift
	local size = math.max(r + 3, h * 0.58)
	local ball = globe(heart, 1)
	c.still, c.lift = true, lift
	local air = G + F * r * 0.5 + UP * (h + math.max(12, h * 0.3))
	rig:pose(POSE.overhead, 0.14)
	Weapons.hide(ctx.char, true)
	local trident = Weapons.prop("TideTrident")
	local grown = math.clamp((r + 3) / 3, 1.6, 5.2)
	local tip = G + UP * (h * 1.12 + size * 0.2 + 5)
	trident.scale, trident.rush = HELD, 10
	Snd.play("boom", 1.3, 0.6)
	Stage.shake(0.6)
	Stage.grade({ b = -0.06, c = 0.3, s = -0.45, tint = Color3.fromRGB(170, 224, 255) }, 0.07)
	local hang = time("tideHang")
	-- nearly from the front: the three pillars have to read as one trident
	local wideEye = G + F * far * 0.88 + R * far * 0.3 + UP * math.max(2, h * 0.09)
	Stage.shot(function(t)
		local a = math.min(1, t / hang)
		local turn = CFrame.Angles(0, math.rad(9 * (1 - a)), 0)
		return CFrame.lookAt(G + turn:VectorToWorldSpace(wideEye - G), G + UP * h * (0.68 + 0.12 * a)), 82 - 6 * a
	end)
	if full then
		for i = 1, math.floor(count) do
			local a0 = i * 2.4
			local at = G + (F * math.cos(a0) + R * math.sin(a0)) * (size + rnd:NextNumber(1, 9)) + UP * rnd:NextNumber(1, h * 1.3)
			local s = rnd:NextNumber(0.3, 1) * math.clamp(h * 0.05, 0.6, 1.7)
			Vfx.play("drop", hang + 0.35, SEA, function(a)
				return CFrame.new(at + UP * a * 0.8) * CFrame.Angles(a0, a * 2, a0), s * pulse(a, 0.12, 0.15)
			end)
		end
	end
	local rung = 0
	Clock.run(hang, function(a)
		local e = Ease.out(math.min(1, a * 2.6))
		waveAt = to - F * high * 0.25 * e
		up, spread = 1 - 0.95 * e, 1 - 0.3 * e
		wave(e)
		ball.Size = Vector3.one * size * 2 * math.max(0.05, Ease.back(math.min(1, a * 2.6)))
		rig:place(face(lip:Lerp(air, Ease.out(math.min(1, a * 1.8))), G))
		trident.scale = HELD + (grown - HELD) * Ease.back(math.min(1, a * 1.8))
		-- point down, prongs spread across the picture
		trident.cf = aim(air:Lerp(tip + UP * 14.1 * trident.scale, math.min(1, a * 2.4)), -UP, R)
		-- its three points light up one after the other
		local want = if full then math.floor(math.max(0, a - 0.4) / 0.6 * 3.2) else 0
		while rung < math.min(3, want) do
			rung += 1
			local prong = ({ V(0, 12.3, -2.35), V(0, 12.3, 2.35), V(0, 14.1, 0) })[rung]
			Vfx.star((trident.cf * CFrame.new(prong * trident.scale)).Position, 3.4 * trident.scale ^ 0.8 + 3, 0.3, if rung == 3 then WHITE else FOAM, 8)
			Snd.play("tick", 0.7 + 0.25 * rung, 0.8)
		end
	end)
	stopWave()

	-- Three beats, three pillars, and together they are the trident itself: one, two, and he comes down with the third.
	local beat = time("tideBeat")
	local thick = Tune.get("tidePillar")
	local after = time("tideAfter")
	local tilt = math.rad(Tune.get("tideTilt"))
	Snd.play("whoosh", 0.5, 1)
	for i, way in { -1, 1 } do
		-- Angles turns about the pillar's own z, which looks away from the giant's front
		local foot = CFrame.fromMatrix(G + R * way * (r * 1.05 + 3), R, UP, R:Cross(UP)) * CFrame.Angles(0, 0, -tilt * way)
		pillar(foot, math.clamp(r * 0.42 + 0.9, 1.8, 8) * thick, h * 1.15 + 5, beat * (3 - i) + after * 0.9)
		c.lift = lift + h * 0.03 * i
		Snd.play("boom", 1.15 + 0.2 * i, 0.7)
		Stage.shake(0.45 + 0.15 * i)
		Stage.punch(5)
		Clock.freeze(0.03)
		Clock.wait(beat)
	end
	Stage.lines(1, FOAM)
	local top = trident.cf
	local bottom = aim(G + UP * (14.1 * grown - math.min(3, 1.4 * grown)), -UP, R)
	rig:pose(POSE.slam, 0.08)
	Clock.run(if full then 0.13 else 0.08, function(a)
		trident.cf = top:Lerp(bottom, Ease.inn(a))
	end)
	Stage.lines(0)
	ball:Destroy()
	pillar(CFrame.new(G), (r * 0.8 + 2) * thick, h * 1.5 + 8, after * 0.95)
	kit.impact(ctx, AQUA, PEARL)
	Stage.grade({ b = 0.02, c = 0.14, s = 0.2, tint = Color3.fromRGB(214, 244, 255) }, 0.18)
	local last = clearOf(ctx, wideEye)
	Stage.dolly(last, last + (last - G).Unit * 5, G + UP * h * 0.6, G + UP * h * 0.78, 0.9, 88, 70, Ease.out5)
	splash(G, r + 6, h * 0.45 + 2, 0.75)
	drops(heart, count, 42 + h * 0.5, 34 + h * 0.4, math.clamp(h * 0.06, 0.7, 2), G.Y, size)
	for i = 1, if full then 3 else 1 do
		Clock.later((i - 1) * 0.09, function()
			if not ctx.cutOff then
				Vfx.ring(CFrame.new(G + UP * 0.3), r, far * (0.36 + 0.1 * i), 0.7, if i == 2 then FOAM else AQUA, "wave", 4 + h * 0.06)
			end
		end)
	end
	Clock.wait(after * 0.45)

	-- The sea goes back where it came from, and the trident comes home.
	rig:pose(POSE.hero, 0.25)
	local s0, p0 = trident.scale, trident.cf.Position
	Clock.run(after * 0.55, function(a)
		rig:place(face(air:Lerp(ground, Ease.inn(a)), G))
		local hand = Weapons.handCFrame(ctx.char) or CFrame.new(ground)
		local e = Ease.both(a)
		trident.scale = s0 + (HELD - s0) * Ease.out(a)
		trident.cf = CFrame.new(p0:Lerp(hand.Position, e) + UP * math.sin(a * math.pi) * 6) * (CFrame.Angles(a * 19, 0, 0):Lerp(hand.Rotation, a ^ 3))
	end)
	splash(ground, 3.4, 2.4, 0.45)
	Weapons.drop(trident)
	Weapons.hide(ctx.char, false)
	wp.rush = 1
	Clock.wait(0.08)
	ctx.stay = ground
end

-- ============================================================ CHAIN
-- Links of light along a curve. The first link sits at the curve's end, so the chain runs out of the hand and not off the anchor.
local LINK = 1.5 -- from one link to the next, at size 1
local SMALL = 0.62 -- a link beside the hunter
local function chain(count: number, size: number, color: Color3)
	local parts, cfs, shown = {}, {}, {}
	for i = 1, count do
		parts[i] = Vfx.shape("link", CFrame.identity, size, { asset = "SeaFx", material = Enum.Material.Neon, color = if i % 2 == 0 then color else FOAM })
		parts[i].Transparency, shown[i], cfs[i] = 1, false, CFrame.identity
	end
	return {
		-- curve(u): u = 0 at the hand, 1 at the anchor
		set = function(curve: (number) -> Vector3, length: number)
			for i, p in parts do
				local u = 1 - (i - 0.5) * LINK * size / math.max(length, 0.1)
				local on = u > 0
				if on then
					local at, ahead = curve(u), curve(math.max(0, u - 0.01))
					if (ahead - at).Magnitude > 1e-4 then
						cfs[i] = CFrame.lookAt(at, ahead) * CFrame.Angles(0, 0, if i % 2 == 0 then math.pi / 2 else 0)
					end
				end
				if on ~= shown[i] then
					shown[i] = on
					p.Transparency = if on then 0 else 1
				end
			end
			workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
		end,
		stop = function()
			for _, p in parts do
				p:Destroy()
			end
		end,
	}
end

-- A hanging line from a to b; `sag` is how far its middle drops.
local function hanging(a: Vector3, b: Vector3, sag: number, sway: Vector3?): (number) -> Vector3
	return function(u)
		local k = 4 * u * (1 - u)
		return a:Lerp(b, u) - UP * sag * k + (sway or Vector3.zero) * k
	end
end

-- ============================================================ ABYSS ANCHOR: "Fishing in the Sky"
local HAUL = { Root = { 24, 0, 0, 0, -0.7, 0 }, Waist = { 22, 12, 0 }, Neck = { -34, -8, 0 }, RightShoulder = { 92, 0, -16 }, RightElbow = { 62 }, LeftShoulder = { 104, 0, 18 }, LeftElbow = { 34 }, RightHip = { 6, 0, 10 }, RightKnee = { -34 }, LeftHip = { 78, 0, -10 }, LeftKnee = { -44 } }
local REACH = { Root = { -16, 0, 0, 0, -0.6, 0 }, Waist = { -20, 8, 0 }, Neck = { 40, -6, 0 }, RightShoulder = { 122, 0, -8 }, RightElbow = { 8 }, LeftShoulder = { 128, 0, 10 }, LeftElbow = { 10 }, RightHip = { 58, 0, 10 }, RightKnee = { -66 }, LeftHip = { -16, 0, -10 }, LeftKnee = { -30 } }

local function abyssAnchor(kit, ctx)
	local rig, c, G, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.F, ctx.R, ctx.h, ctx.r
	local POSE, face, full = kit.POSE, kit.face, ctx.full
	local function time(id: string): number
		return Tune.get(id) * (if full then 1 else Tune.get("anchorShort"))
	end
	local count = Tune.get("anchorDrops") * (if full then 1 else 0.5)
	local ground = G + F * ctx.ahead
	local far = math.max(31, h * 1.35)
	rig:place(face(ground, G))
	Weapons.hide(ctx.char, true)
	local anchor = Weapons.prop("AbyssAnchor")
	anchor.scale, anchor.rush = HELD, 6
	-- its own short chain gives way to the long one
	for j, piece in anchor.asset.pieces do
		if piece.seg == "chain" then
			anchor.base[j] = 1
			anchor.parts[j].Transparency = 1
		end
	end
	local function ringOf(): Vector3
		return (anchor.cf * CFrame.new(0, -2.3 * anchor.scale, 0)).Position
	end
	local function hands(): Vector3
		local hand = Weapons.handCFrame(ctx.char)
		return if hand then hand.Position else ground + UP * 4
	end
	Stage.grade({ b = -0.05, c = 0.24, s = 0, tint = Color3.fromRGB(168, 196, 255) }, 0.25)

	-- Whirled round on its chain, lower and faster each time, until the ground under him turns with it.
	local whirl = time("anchorWhirl")
	local hub = ground + UP * 7.6
	local turns = if full then 2.6 else 1
	local ceiling = G + F * (r * 0.4 + 2) + UP * (h * 1.3 + math.max(26, h * 0.5))
	local links = math.floor(Tune.get("anchorLinks"))
	-- enough links to cover `length`, each as small as that allows
	local function chainFor(length: number, least: number)
		local size = math.max(least, length / (links * LINK))
		return chain(math.ceil(length / (size * LINK)), size, ABYSS)
	end
	local short = chain(10, SMALL, ABYSS)
	rig:pose(POSE.raise, 0.18, Ease.back)
	if full then
		Stage.shot(function(t)
			local a = math.min(1, t / whirl)
			return CFrame.lookAt(ground - F * (11 + 2 * a) + R * (6 - 3 * a) + UP * 1.2, ground + UP * (5.2 + 1.2 * a)) * CFrame.Angles(0, 0, math.rad(-8 + 8 * a)), 70 + 14 * a
		end)
		local pool = Clock.t
		Vfx.play("whirl", whirl + time("anchorFly"), SEA, function(a)
			local s = math.min(6.5, ctx.ahead - r - 3) * Ease.out(math.min(1, a * 1.8)) * math.min(1, (1 - a) * 6)
			return CFrame.new(ground + UP * 0.05) * CFrame.Angles(0, (Clock.t - pool) * 7, 0), V(s, s * 0.35, s)
		end)
	else
		Stage.look(ground + F * 10 + R * 8 + UP * 2, G + UP * h * 0.6, 68, -4)
	end
	local out, way = -F, R
	local trail = Vfx.trail(anchor.parts[1], V(0, -3, 0), V(0, 4, 0), ABYSS, 0.22)
	local passed = 0
	Clock.run(whirl, function(a)
		local angle = turns * math.pi * 2 * (0.35 * a + 0.65 * a * a)
		out = -F * math.cos(angle) + R * math.sin(angle)
		way = F * math.sin(angle) + R * math.cos(angle)
		local reach = 2.4 + 3 * a
		anchor.cf = aim(hub + out * (reach + 2.3 * HELD) + UP * math.sin(angle) * 0.8 * (1 - a), out, way)
		short.set(hanging(hands(), ringOf(), 0), (ringOf() - hands()).Magnitude)
		if math.floor(angle / math.pi) > passed then
			passed += 1
			Snd.play("whoosh", 0.5 + 0.06 * passed, 0.7)
			Stage.shake(0.18 + 0.07 * passed)
			Vfx.ring(CFrame.new(hub), 3, 10 + passed, 0.35, if passed % 2 == 0 then FOAM else ABYSS)
		end
	end)

	short.stop()
	local line = chainFor((ceiling - ground).Magnitude * 1.12, SMALL)

	-- Let go: up, and up, and through the sky, which turns out to be the bottom of a sea.
	rig:pose(POSE.throwOut, 0.08)
	Snd.play("whoosh", 0.4, 1)
	Stage.lines(0.9, ABYSS)
	Stage.shake(0.5)
	local fly = time("anchorFly")
	local start, turn0 = anchor.cf.Position, anchor.cf
	local upright = CFrame.lookAt(Vector3.zero, -F)
	local pool = math.clamp(r + 12, 15, 30)
	local eyeUp = if full then ground + F * 6 + R * 5 + UP * 1.2 else G + F * far * 0.85 + R * far * 0.7 + UP * 2
	Stage.shot(function(t)
		local a = Ease.out(math.clamp(t / fly, 0, 1))
		return CFrame.lookAt(eyeUp, start:Lerp(ceiling, 0.15 + 0.75 * a)), 76 + 14 * a
	end)
	Clock.run(fly, function(a)
		local e = Ease.out(a)
		local at = start:Lerp(ceiling, e)
		anchor.cf = CFrame.new(at) * (turn0.Rotation:Lerp(upright, math.min(1, a * 2)) * CFrame.Angles(0, a * 14, 0))
		line.set(hanging(hands(), ringOf(), 2 * (1 - a)), (ringOf() - hands()).Magnitude)
	end)
	trail.Enabled = false
	Stage.lines(0)
	anchor.model.Parent = nil
	local skySpin = 0
	local sky = Vfx.shape("whirl", CFrame.new(ceiling), 0.01, SEA)
	local open, wound = 0, 3.4
	-- turns by itself through the next shots; gone with the rest of the bin if the scene is cut off
	Clock.each(function(dt)
		if not sky.Parent then
			return true
		end
		skySpin += dt * wound
		local s = pool * open
		Vfx.set(sky, CFrame.new(ceiling) * FLIP * CFrame.Angles(0, skySpin, 0), V(s, s * 0.8, s))
		return
	end)
	local function openSky(seconds: number)
		Clock.go(seconds, function(a)
			open = math.max(open, Ease.back(a))
		end)
	end
	openSky(0.3)
	splash(ceiling, pool * 0.6, pool * 0.7, 0.7, true)
	Vfx.star(ceiling - UP * 2, pool, 0.3, WHITE, 8)
	Vfx.ring(CFrame.new(ceiling - UP), 2, pool * 1.25, 0.6, FOAM, "ringFat", 1)
	Snd.play("boom", 1.5, 0.6)
	drops(ceiling - UP * 2, count * 0.6, 24, 0, math.clamp(h * 0.05, 0.6, 1.6), G.Y, pool * 0.5)

	-- Slack. Seen from up there: a very small fisherman, and a giant that has no idea.
	Stage.grade({ b = -0.05, c = 0.28, s = -0.5, tint = Color3.fromRGB(176, 214, 255) }, 0.08)
	rig:pose(REACH, 0.25, Ease.both)
	local slack = time("anchorSlack")
	local length = (ceiling - hands()).Magnitude
	if full then
		-- off to the side of the line, so that the chain runs away from the camera without crossing it
		local eye = ceiling + F * 7 + R * 9 - UP * 7
		Stage.dolly(eye, eye - UP * 2.5, G:Lerp(ground, 0.55), G:Lerp(ground, 0.45), slack, 66, 58, Ease.linear, 5)
	end
	Clock.run(slack, function(a)
		local sag = h * 0.1 + 4 - 2 * a
		line.set(hanging(hands(), ceiling, sag, R * math.sin(a * 5) * (3 + h * 0.05)), length)
	end)

	-- Something bites: the chain snaps straight and sings.
	Snd.play("tick", 0.4, 1)
	Snd.play("boom", 1.9, 0.5)
	Vfx.star(hands(), 5, 0.25, WHITE, 8)
	Stage.shake(0.8)
	Clock.freeze(0.05)
	rig:pose(HAUL, 0.09)
	local tight = time("anchorTight")
	if full then
		-- from behind and below: his back, the chain, and the hole in the sky it goes into
		Stage.dolly(ground + F * 7 - R * 4.5 + UP * 1.1, ground + F * 8 - R * 5 + UP * 1, ground + UP * 6, ground + UP * 8 - F * 3, tight, 66, 74, Ease.out, -7)
	end
	Clock.run(tight, function(a)
		local ring = math.sin(a * 60) * (1 - a) ^ 2 * 1.6
		local from = hands()
		line.set(function(u)
			return from:Lerp(ceiling, u) + R * math.sin(u * math.pi * 5) * ring
		end, (ceiling - from).Magnitude)
		wound = 3.4 + 16 * a
		Stage.shake(0.15 + 0.25 * a)
	end)

	-- He pulls the sky down. It comes back as big as the giant itself.
	local big = math.clamp((r + 2) / 5, 0.9, 4.2) * Tune.get("anchorSize")
	local hook = G + F * (r * 0.45 + 1) + UP * math.max(-1.5, h - 8.6 * big)
	local low = G + F * far * 0.72 + R * far * 0.6 + UP * math.max(2, h * 0.1)
	Stage.look(low, G + UP * h * 0.82, 88, 5)
	Stage.lines(0.9, ABYSS)
	Snd.play("rush", 0.6, 0.8, 1)
	rig:pose(POSE.slam, 0.12)
	anchor.model.Parent = workspace
	anchor.scale = big
	splash(ceiling, pool * 0.8, pool, 0.6, true)
	local fall = time("anchorFall")
	Clock.run(fall, function(a)
		-- comes out of the hole ring first
		anchor.cf = CFrame.new((ceiling + UP * 2):Lerp(hook, Ease.inn(a))) * upright
		line.set(hanging(hands(), ringOf(), 0), (ringOf() - hands()).Magnitude)
	end)
	Stage.lines(0)
	open = 0
	sky:Destroy()

	-- Hooked. The chain throws itself round the giant, and the ground opens into a whirlpool.
	Snd.play("boom", 0.9, 0.9)
	Stage.shake(0.9)
	Stage.punch(12)
	Vfx.star(G + F * r + UP * h * 0.9, 8 + r, 0.3, WHITE, 8)
	Vfx.burst(G + F * r + UP * h * 0.85, "spark", 30, ABYSS, 1.2)
	c.squash = V(1.1, 0.86, 1.1)
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(-24), 0, 0)
	end
	Clock.freeze(0.07)
	local loops = if full then 2.2 else 1.2
	local girth = r * 1.2 + 1.5
	local coil = chainFor(loops * math.pi * 2 * girth, math.max(SMALL, r * 0.2))
	local maw = math.min((r * 1.7 + 8) * Tune.get("anchorPool"), far * 0.72)
	local floor = Vfx.shape("whirl", CFrame.new(G), 0.01, SEA)
	local depth = h * Tune.get("anchorSink")
	local heaves = if full then math.floor(Tune.get("anchorHeaves")) else 1
	local heave = time("anchorHeave") * (if full then 1 else 1.5)
	local mist, stopMist = Vfx.stream(CFrame.new(G + UP), "dust", if full then 46 else 20, FOAM, 0.7 + r * 0.06, V(maw * 1.5, 1, maw * 1.5))
	local eyeTop = G + F * far * 0.66 + R * far * 0.56 + UP * math.max(14, h * 0.72)
	Stage.dolly(low, eyeTop, G + UP * h * 0.6, G + UP * h * 0.22, heaves * heave, 82, 70, Ease.both, 5)
	Stage.grade({ b = -0.05, c = 0.28, s = 0.05, tint = Color3.fromRGB(176, 208, 255) }, 0.15)
	local down, spin, wrap = 0, 0, 0
	for i = 1, heaves do
		rig:pose(if i % 2 == 1 then HAUL else REACH, heave * 0.35, Ease.out)
		Snd.play("whoosh", 0.45 + 0.08 * i, 0.9)
		Stage.shake(0.4 + 0.15 * i)
		splash(G, maw * 0.55, 3 + h * 0.12, heave * 1.6)
		local from, goal = down, depth * (i / heaves) ^ 1.15
		Clock.run(heave, function(a)
			down = from + (goal - from) * Ease.both(a)
			local whole = (i - 1 + a) / heaves
			spin += Clock.dt * (5 + 13 * whole)
			wrap = math.min(1, whole * 1.6)
			local s = maw * Ease.back(math.min(1, whole * 2.4))
			Vfx.set(floor, CFrame.new(G + UP * 0.05) * CFrame.Angles(0, spin, 0), V(s, s * 0.55 + r * 0.2, s))
			c.lift = -down
			c.shake = 0.06 + 0.08 * whole
			c.squash = V(1.1, 0.86, 1.1):Lerp(V(0.9, 1.06, 0.9), whole)
			anchor.cf = CFrame.new(hook - UP * down) * upright
			line.set(hanging(hands(), ringOf(), 0), (ringOf() - hands()).Magnitude)
			-- the loops close from the feet up and sink with it
			local tightness = girth + (1 - Ease.out(wrap)) * 9
			coil.set(function(u)
				local angle = u * loops * math.pi * 2 + spin * 0.25
				return G + (F * math.cos(angle) + R * math.sin(angle)) * tightness + UP * (h * (0.3 + 0.5 * u) - down)
			end, loops * math.pi * 2 * girth * wrap)
		end)
	end
	stopMist()
	mist.Name = "done"

	-- One gulp, and the water is flat again.
	c.still = true
	Snd.play("tick", 0.35, 1)
	Stage.grade({ b = -0.07, c = 0.32, s = -0.6, tint = Color3.fromRGB(180, 216, 255) }, 0.05)
	Clock.run(if full then 0.2 else 0.07, function(a)
		local s = maw * (1 - Ease.inn(a)) + 0.01
		spin += Clock.dt * 26
		Vfx.set(floor, CFrame.new(G + UP * 0.05) * CFrame.Angles(0, spin, 0), V(s, s * 0.6, s))
		c.lift = -down - h * 0.12 * a
	end)
	floor:Destroy()
	coil.stop()

	-- The abyss gives back what it can't use: a geyser with the anchor on top.
	local after = time("anchorAfter")
	local tall = h * 1.5 + 10
	pillar(CFrame.new(G), r * 0.85 + 2.5, tall, after * 0.95)
	Snd.play("boom", 0.7, 1)
	kit.impact(ctx, ABYSS, GOLD)
	Stage.grade({ b = 0.02, c = 0.14, s = 0.2, tint = Color3.fromRGB(216, 236, 255) }, 0.18)
	local last = clearOf(ctx, low)
	Stage.dolly(last, last + (last - G).Unit * 5, G + UP * h * 0.6, G + UP * h * 0.85, 0.9, 88, 70, Ease.out5)
	splash(G, r + 7, h * 0.4 + 3, 0.8)
	drops(G + UP * h * 0.8, count, 40 + h * 0.4, 44 + h * 0.5, math.clamp(h * 0.06, 0.7, 2), G.Y, r)
	for i = 1, if full then 3 else 1 do
		Clock.later((i - 1) * 0.09, function()
			if not ctx.cutOff then
				Vfx.ring(CFrame.new(G + UP * 0.3), r, far * (0.36 + 0.1 * i), 0.7, if i == 2 then FOAM else ABYSS, "wave", 4 + h * 0.06)
			end
		end)
	end
	local s0 = big
	local peak = G + UP * tall
	local function tow()
		line.set(hanging(hands(), ringOf(), 3), (ringOf() - hands()).Magnitude)
	end
	Clock.run(after * 0.5, function(a)
		local e = Ease.out5(a)
		anchor.scale = s0 + (math.min(s0, 1.4) - s0) * e
		anchor.cf = CFrame.new((hook - UP * down):Lerp(peak, e)) * upright * CFrame.Angles(a * 5, 0, 0)
		tow()
	end)

	-- Reeled in.
	rig:pose(POSE.raise, 0.15)
	local s1, back = anchor.scale, anchor.cf
	Clock.run(after * 0.5, function(a)
		local hand = Weapons.handCFrame(ctx.char) or CFrame.new(ground)
		local e = Ease.both(a)
		anchor.scale = s1 + (HELD - s1) * Ease.out(a)
		anchor.cf = CFrame.new(back.Position:Lerp(hand.Position, e) + UP * math.sin(a * math.pi) * 4) * (back.Rotation * CFrame.Angles(a * 12, 0, 0)):Lerp(hand.Rotation, a ^ 3)
		tow()
	end)
	line.stop()
	Weapons.drop(anchor)
	Weapons.hide(ctx.char, false)
	rig:pose(POSE.hero, 0.2)
	Vfx.star(ground + UP * 4, 4, 0.25, ABYSS)
	Clock.wait(0.1)
	ctx.stay = ground
end

-- ============================================================ WIND-UPS
-- The shared handle: set(0..1) while the button is held, stop() when it is let go.
local function windUp(character: Model, step: (CFrame, number, number) -> (), stop: () -> (), color: Color3)
	local held = Weapons.held(character)
	local root = character:FindFirstChild("HumanoidRootPart") :: BasePart
	local value, alive, peaked, spin = 0, true, false, 0
	Clock.each(function(dt)
		if not alive or not root.Parent then
			return true
		end
		held.rush = 1 + value * 14
		spin += dt * (1.2 + value * 7) * Tune.get("windSpin")
		-- the soles, whichever way the hunter is turned
		step(root.CFrame * CFrame.new(0, -2.85, 0), value, spin)
		return
	end)
	return {
		set = function(_, a: number)
			value = math.clamp(a, 0, 1)
			if value >= 0.55 and not peaked then
				peaked = true
				local cf = Weapons.handCFrame(character)
				if cf then
					Vfx.star((cf * CFrame.new(0, 3, 0)).Position, 4.5, 0.25, color)
				end
			end
		end,
		stop = function()
			alive = false
			held.rush = 1
			stop()
		end,
	}
end

-- A tide pool that grows a crown, with drops climbing round the hunter.
local function tideCharge(character: Model)
	local pool = Vfx.shape("whirl", CFrame.identity, 0.01, SEA)
	local crown = Vfx.shape("splash", CFrame.identity, 0.01, SEA)
	local rain = {}
	for i = 1, math.floor(Tune.get("windDrops")) do
		rain[i] = Vfx.shape("drop", CFrame.identity, 0.01, SEA)
	end
	return windUp(character, function(feet, value, spin)
		local s = (2.2 + 2.6 * math.min(1, value * 1.5)) * Tune.get("windWater")
		Vfx.set(pool, feet * CFrame.Angles(0, spin, 0), V(s, s * 0.5, s))
		Vfx.set(crown, feet * CFrame.Angles(0, -spin * 0.6, 0), V(s * 0.72, 0.4 + 3 * value + 0.25 * math.sin(spin * 5), s * 0.72))
		for i, p in rain do
			local k = (i / #rain + spin * 0.16) % 1
			local angle = i * 2.4 + spin * 1.3
			Vfx.set(p, feet * CFrame.new(math.cos(angle) * s * (0.9 - 0.35 * k), k * (2 + 6 * value), math.sin(angle) * s * (0.9 - 0.35 * k)), (0.2 + 0.4 * value) * pulse(k, 0.2, 0.3))
		end
	end, function()
		pool:Destroy()
		crown:Destroy()
		for _, p in rain do
			p:Destroy()
		end
	end, AQUA)
end

-- The chain wakes up: it leaves the ground and circles him, faster and tighter.
local function anchorCharge(character: Model)
	local pool = Vfx.shape("whirl", CFrame.identity, 0.01, SEA)
	local count = math.floor(Tune.get("windLinks"))
	local loop = chain(count, SMALL, ABYSS)
	return windUp(character, function(feet, value, spin)
		local s = (2.4 + 2.8 * math.min(1, value * 1.5)) * Tune.get("windWater")
		Vfx.set(pool, feet * CFrame.Angles(0, spin, 0), V(s, s * 0.5, s))
		local radius = 4.4 - 0.9 * value
		local arc = count * LINK * SMALL / radius
		loop.set(function(u)
			local angle = spin * 1.4 + u * arc
			return (feet * CFrame.new(math.cos(angle) * radius, 0.5 + 3.4 * math.min(1, value * 1.8) + math.sin(angle * 2 + spin) * 0.5, math.sin(angle) * radius)).Position
		end, count * LINK * SMALL)
	end, function()
		pool:Destroy()
		loop.stop()
	end, ABYSS)
end

return function(kit)
	return {
		TideTrident = {
			scene = function(ctx)
				tideTrident(kit, ctx)
			end,
			night = Color3.fromRGB(120, 200, 255), needs = "SeaFx", charge = tideCharge,
		},
		AbyssAnchor = {
			scene = function(ctx)
				abyssAnchor(kit, ctx)
			end,
			night = Color3.fromRGB(120, 150, 255), needs = "SeaFx", charge = anchorCharge,
		},
	}
end
