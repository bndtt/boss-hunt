-- The finishing scenes of the Heavenly Palace's weapons. Strikes hands over its own building blocks and calls these.
local fx = script.Parent.Parent
local Clock = require(fx.Clock)
local Snd = require(fx.Snd)
local Stage = require(fx.Stage)
local Vfx = require(fx.Vfx)
local Weapons = require(fx.Weapons)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Tune = require(shared:WaitForChild("Tune"))

local Ease, V = Clock.Ease, Vector3.new
local UP, WHITE = Vector3.yAxis, Color3.new(1, 1, 1)
local rnd = Vfx.rnd
local GOLD, VIOLET = Color3.fromRGB(255, 208, 96), Color3.fromRGB(176, 140, 255)
local PALE = Color3.fromRGB(205, 232, 255)

Weapons.color.CloudFan = Weapons.color.CloudFan or Color3.fromRGB(120, 190, 255)
Weapons.color.StarBow = Weapons.color.StarBow or Color3.fromRGB(150, 160, 255)

local POSE = {
	fanLow = { Root = { 0, 26, 0, 0, -0.7, 0 }, Waist = { -26, 38, 0 }, Neck = { 22, -44, 0 }, RightShoulder = { 20, 0, 40 }, RightElbow = { 18 }, LeftShoulder = { 60, 0, 20 }, LeftElbow = { 70 }, RightHip = { -28, 0, 10 }, RightKnee = { -56 }, LeftHip = { 66, 0, -8 }, LeftKnee = { -82 } },
	fanUp = { Root = { 8, -16, 0 }, Waist = { 22, -30, 0 }, Neck = { 16, 30, 0 }, RightShoulder = { 176, 0, 22 }, RightElbow = { 4 }, LeftShoulder = { -34, 0, -40 }, LeftElbow = { 24 }, RightHip = { -26, 0, 8 }, RightKnee = { -10 }, LeftHip = { 24, 0, -8 }, LeftKnee = { -12 } },
	fanHigh = { Root = { 14, 20, 0 }, Waist = { 30, 26, 0 }, Neck = { -34, -30, 0 }, RightShoulder = { 200, 0, 34 }, RightElbow = { 30 }, LeftShoulder = { 84, 0, -20 }, LeftElbow = { 10 }, RightHip = { -30, 0, 8 }, RightKnee = { -70 }, LeftHip = { 40, 0, -8 }, LeftKnee = { -86 } },
	fanDown = { Root = { -22, -14, 0, 0, -0.6, 0 }, Waist = { -40, -24, 0 }, Neck = { 30, 24, 0 }, RightShoulder = { 34, 0, -16 }, RightElbow = { 4 }, LeftShoulder = { -56, 0, -34 }, LeftElbow = { 18 }, RightHip = { 74, 0, 8 }, RightKnee = { -86 }, LeftHip = { -26, 0, -10 }, LeftKnee = { -34 } },
	-- the arrow leaves along the right arm, and the left hand holds the string
	aim = { Root = { 0, -36, 0, 0, -0.75, 0 }, Waist = { 14, -24, 0 }, Neck = { 22, 50, 0 }, RightShoulder = { 136, 0, 12 }, RightElbow = { 0 }, LeftShoulder = { 112, 0, 30 }, LeftElbow = { 60 }, RightHip = { 74, 0, 6 }, RightKnee = { -86 }, LeftHip = { -20, 0, -10 }, LeftKnee = { -62 } },
	drawn = { Root = { 4, -42, 0, 0, -0.85, 0 }, Waist = { 22, -34, 0 }, Neck = { 18, 66, 0 }, RightShoulder = { 140, 0, 14 }, RightElbow = { 0 }, LeftShoulder = { 96, 0, -34 }, LeftElbow = { 128 }, RightHip = { 78, 0, 6 }, RightKnee = { -90 }, LeftHip = { -24, 0, -12 }, LeftKnee = { -64 } },
	loosed = { Root = { 0, -36, 0, 0, -0.75, 0 }, Waist = { 12, -30, 0 }, Neck = { 22, 56, 0 }, RightShoulder = { 134, 0, 16 }, RightElbow = { 4 }, LeftShoulder = { 40, 0, -80 }, LeftElbow = { 20 }, RightHip = { 74, 0, 6 }, RightKnee = { -86 }, LeftHip = { -20, 0, -10 }, LeftKnee = { -62 } },
}

local function ball(at: Vector3, size: number, color: Color3, neon: boolean?): Part
	local p = Instance.new("Part")
	p.Shape = Enum.PartType.Ball
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Material = if neon then Enum.Material.Neon else Enum.Material.Plaster
	p.Color = if neon then Vfx.tone(color) else color
	p.Size = Vector3.one * math.max(size, 0.05)
	p.CFrame = CFrame.new(at)
	p.Parent = Vfx.bin
	return p
end

type Spot = { at: Vector3, size: number }
-- A bank of soft clouds in one job. `move` gives each cloud's place; the balls are only resized while they swell or shrink.
-- Returns a function that lets the bank dissolve early.
local function clouds(spots: { Spot }, seconds: number, tint: Color3, move: (number, Vector3, number) -> Vector3): () -> ()
	local white = Tune.get("cloudWhite")
	local bright, shade = WHITE:Lerp(tint, 0.18), WHITE:Lerp(tint, 0.6)
	local parts, cfs, balls = {}, {}, {}
	for i, s in spots do
		for j = 1, 4 do
			local a = j * 1.7 + i
			local off = if j == 1 then Vector3.zero else V(math.cos(a) * 0.72, -0.16 + 0.1 * j * (j % 2), math.sin(a) * 0.72)
			local c = if j % 2 == 1 then bright else shade
			local size = s.size * (if j == 1 then 1.25 else rnd:NextNumber(0.75, 1))
			local p = ball(s.at, 0.05, Color3.new(c.R * white, c.G * white, c.B * white))
			table.insert(parts, p)
			table.insert(cfs, p.CFrame)
			table.insert(balls, { i = i, off = off * s.size, size = size })
		end
	end
	local t, k, leaving = 0, 0, nil :: number?
	Clock.each(function(dt)
		t += dt
		if #parts == 0 or not parts[1].Parent then
			return true
		end
		local left = (leaving or seconds) - t
		local grown = Ease.out(math.clamp(t / 0.35, 0, 1)) * math.clamp(left / 0.4, 0, 1)
		for n, b in balls do
			cfs[n] = CFrame.new(move(b.i, spots[b.i].at, t) + b.off * grown)
			if grown ~= k then
				parts[n].Size = Vector3.one * math.max(b.size * grown, 0.05)
			end
		end
		k = grown
		workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
		if left <= 0 then
			for _, p in parts do
				p:Destroy()
			end
			return true
		end
		return
	end)
	return function()
		leaving = math.min(leaving or seconds, t + 0.4)
	end
end

local function around(n: number, radius: number, size: number, centre: Vector3): { Spot }
	local spots = {}
	for i = 1, n do
		local a = i / n * math.pi * 2 + rnd:NextNumber(-0.15, 0.15)
		spots[i] = { at = centre + V(math.cos(a), 0, math.sin(a)) * radius * rnd:NextNumber(0.85, 1.15), size = size * rnd:NextNumber(0.7, 1.2) }
	end
	return spots
end

local function face(at: Vector3, to: Vector3): CFrame
	return CFrame.lookAt(at, V(to.X, at.Y, to.Z))
end

-- How far each leaf of the fan stands from the middle one, in degrees (assets/blender/weapons_heaven.py, `base`).
local LEAVES = { -70, -35, 0, 35, 70 }
-- shut: 0 = open, 1 = folded. The leaves open one after another from the middle.
local function fold(fan, shut: number)
	for i, deg in LEAVES do
		local late = math.abs(i - 3) * 0.15
		fan.pose["w" .. i] = CFrame.Angles(math.rad(deg * math.clamp((shut - late) / (1 - late), 0, 1)), 0, 0)
	end
end

-- Draws the bow: the limbs bend, both halves of the string turn about their tips and meet at the nock. Numbers are the
-- model's own pivots (y, z).
local LIMB_Y, LIMB_Z, TIP_Y, TIP_Z, NOCK_Y = 0.86, -0.172, 5.977, 1.634, 0.688
local function draw(bow, pull: number)
	local bend, back = math.rad(9) * pull, 2.6 * pull
	for name, side in { U = 1, L = -1 } do
		local y, z = TIP_Y - LIMB_Y, TIP_Z - LIMB_Z
		local tipY = side * (LIMB_Y + y * math.cos(bend) - z * math.sin(bend))
		local tipZ = LIMB_Z + y * math.sin(bend) + z * math.cos(bend)
		local dy, dz = NOCK_Y - tipY, TIP_Z + back - tipZ
		bow.pose["limb" .. name] = CFrame.Angles(side * bend, 0, 0)
		bow.pose["str" .. name] = CFrame.Angles(math.atan2(-side * dz, -side * dy) - side * bend, 0, 0)
	end
	bow.pose.arrow = CFrame.new(0, 0, back)
end
-- Shows only the pieces `keep` says yes to.
local function only(p, keep: (string) -> boolean)
	for i, piece in p.asset.pieces do
		p.parts[i].Transparency = if keep(piece.seg) then p.base[i] else 1
	end
end
local function all(_: string): boolean
	return true
end
local function noArrow(seg: string): boolean
	return seg ~= "arrow"
end
local function onlyArrow(seg: string): boolean
	return seg == "arrow"
end

return function(kit: { impact: (any, Color3, Color3) -> (), afterimage: (any, CFrame, Color3, number) -> (), POSE: any })
	-- ======================================================== CLOUD FAN: "Two Sweeps of Heaven"
	-- The first sweep takes the giant up through the clouds, the second brings the sky down with it.
	local function cloudFan(ctx)
		local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
		local sky, full = Weapons.color.CloudFan, ctx.full
		local ground = G + F * ctx.ahead
		local far = math.max(38, h * 1.35)
		local home: CFrame = c.cf
		local many = Tune.get("cloudCount")
		ctx.undo = function()
			c:setCFrame(home)
		end
		-- the prey with its middle at `at`, turned about it
		local function carry(at: Vector3, turn: CFrame)
			c:setCFrame(CFrame.new(at) * home.Rotation * turn * CFrame.new(0, -h / 2, 0))
		end

		rig:place(face(ground, G))
		rig:pose(POSE.fanLow, if full then 0.35 else 0.12)
		Stage.grade({ b = -0.02, c = 0.16, s = 0, tint = Color3.fromRGB(206, 226, 255) }, 0.25)
		Weapons.hide(ctx.char, true)
		local fan = Weapons.prop("CloudFan")
		fan.scale = 0.72
		fold(fan, 0)
		-- the leaf's flat side leads, as it would to push the air
		local function hold(hub: Vector3, out: Vector3, way: Vector3)
			-- a grown fan is held by the end of its handle, or the handle would hide the hunter
			fan.cf = CFrame.fromMatrix(hub + out * 1.7 * math.max(0, fan.scale - 1), way, out)
		end
		-- degrees up from pointing at the prey, in the plane between hunter and prey
		local function sweep(hub: Vector3, deg: number)
			local a = math.rad(deg)
			hold(hub, -F * math.cos(a) + UP * math.sin(a), F * math.sin(a) + UP * math.cos(a))
		end
		local grip = ground + UP * 2.6 - F * 1.2

		if full then
			-- Quiet: the whole arena breathes in towards the fan.
			Stage.dolly(ground - F * 11 + R * 6 + UP * 1, ground - F * 10 + R * 8 + UP * 1.8, ground + UP * 4, ground + UP * 5, 0.95, 60, 54, Ease.out, -6)
			clouds(around(math.ceil(many * 0.6), 9, 1.2, ground + UP * 0.6), 1.15, sky, function(_, at, t)
				local k = Ease.inn(math.min(1, t / 0.95))
				local d = at - ground
				return ground + CFrame.Angles(0, k * 1.6, 0) * (d * V(1 - k * 0.8, 1, 1 - k * 0.8)) + UP * k * 1.5
			end)
			for i = 0, 2 do
				Clock.later(i * 0.26, function()
					Vfx.ring(CFrame.new(ground + UP * 0.25), 7 - i, 1.5, 0.45, if i == 1 then PALE else sky, "wave", 2)
				end)
			end
			fold(fan, 1)
			Clock.run(0.62, function(a)
				fan.scale = 0.72 + 0.2 * a
				sweep(grip, 66 + 10 * Ease.out(a))
			end)
			-- one flick, and it is open
			Snd.play("tick", 0.8, 0.8)
			Vfx.star(grip + UP * 5, 6, 0.3, WHITE)
			Vfx.ring(CFrame.lookAt(grip + UP * 2, grip + UP * 2 + F) * CFrame.Angles(math.rad(90), 0, 0), 1, 9, 0.35, PALE)
			Stage.shake(0.3)
			Clock.run(0.36, function(a)
				fold(fan, 1 - Ease.back(math.min(1, a * 1.8)))
				fan.scale = 0.92 + 0.15 * a
				-- open for everyone to see, then down for the swing
				sweep(grip, 76 - 108 * Ease.inn(math.max(0, a - 0.55) / 0.45))
			end)
		else
			Stage.look(ground + F * 8 + R * 7 + UP * 2.6, M, 62)
			sweep(grip, -40)
			Clock.wait(0.12)
		end

		-- First sweep. The wind is only visible in what it picks up.
		rig:pose(POSE.fanUp, 0.07)
		Snd.play("whoosh", 0.45, 1)
		Stage.lines(0.9, PALE)
		Stage.shake(0.6)
		local size = math.clamp(h / 9, 1.4, Tune.get("fanSize"))
		local low = G + F * far * 0.8 + R * far * 0.5 + UP * 1.6
		Stage.look(low, G + UP * h * 0.7, 80, 5)
		Clock.run(if full then 0.13 else 0.08, function(a)
			fan.scale = 1.07 + (size - 1.07) * a
			sweep(grip, -32 + 130 * Ease.out(a))
		end)
		for i = 1, if full then 3 else 1 do
			local blade = CFrame.lookAt(ground:Lerp(G, i * 0.25) + UP * h * 0.12 * i, G + UP * h * 0.12 * i) * CFrame.Angles(0, 0, math.rad(90))
			Vfx.slash(blade, (r + h * 0.3) * (0.7 + 0.2 * i), 0.26 + 0.05 * i, if i == 2 then PALE else sky, "slash", 2)
		end
		Vfx.burst(G + UP, "dust", 34, Color3.fromRGB(214, 226, 255), math.clamp(h / 14, 1, 2.6))
		Vfx.ring(CFrame.new(G + UP * 0.4), 2, math.min(r + 12, far * 0.6), 0.5, PALE, "wave", 6)

		local deck = G + UP * (h * 1.1 + Tune.get("fanHeight"))
		local rise = if full then Tune.get("fanLiftSeconds") else 0.32
		local peak = if full then deck + UP * (h * 0.42 + 1.5) else M + UP * (h * 0.5 + 8)
		local spin = Tune.get("fanTumble")
		c.shake = 0.05
		c.still = true
		if full then
			for i = 1, 12 do
				local a = i / 12 * math.pi * 2
				local foot = G + V(math.cos(a), 0, math.sin(a)) * (r + rnd:NextNumber(0, 5))
				local len = rnd:NextNumber(0.3, 0.6) * h + 4
				Clock.later(i * 0.035, function()
					Vfx.play("beam", 0.55, { color = if i % 3 == 0 then GOLD else sky, trans = 0.4 }, function(k)
						return CFrame.new(foot + UP * (deck.Y - G.Y) * k), V(0.35, len, 0.35), 0.4 + 0.6 * k ^ 2
					end)
				end)
			end
		end
		Stage.shot(function(t)
			local k = Ease.both(math.clamp(t / rise, 0, 1))
			return CFrame.lookAt(low, M:Lerp(peak, k)) * CFrame.Angles(0, 0, math.rad(5 * (1 - k))), 80 - 8 * k
		end)
		local stopBank: (() -> ())?
		local parting = { t = nil :: number? }
		if full then
			-- wide enough to fill the view beside the giant, low enough to leave it standing clear
			local bank = around(many, r + math.max(9, h * 0.42), math.max(3.4, h * 0.17), deck - UP)
			for _, s in around(math.ceil(many / 2), r + 4, math.max(3, h * 0.12), deck - UP * 3) do
				table.insert(bank, s)
			end
			stopBank = clouds(bank, 7, sky, function(i, at, t)
				local out = if parting.t then Ease.out(math.min(1, (t - parting.t) / 0.7)) else 0
				if parting.t == -1 then
					parting.t = t
				end
				return at + (at - deck) * V(1, 0, 1) * out * 0.7 + UP * math.sin(t * 1.4 + i) * 0.8
			end)
		end
		Clock.run(rise, function(a)
			local k = Ease.out(a)
			carry(M:Lerp(peak, k), CFrame.Angles(math.rad(-26 * spin * k), math.rad(80 * spin * k), math.rad(14 * spin * math.sin(a * 3))))
			-- small again and leaning back, or it would hide what it threw
			fan.scale = size + (1.2 - size) * Ease.both(math.min(1, a * 2.2))
			sweep(grip, 98 + 24 * k)
		end)
		Stage.lines(0)

		local top = peak
		if full then
			-- Above the clouds. No wind, no weight, a moon. This is the breath before the fall.
			local near = math.max(25, h * 1.35)
			local side = deck + F * (near * 0.78) + R * near * 0.62
			Stage.grade({ b = -0.02, c = 0.14, s = -0.15, tint = Color3.fromRGB(196, 214, 255) }, 0.08)
			local moon = deck - F * (r + 60) - R * (r + 30) + UP * (h * 0.75 + 12)
			local disc = CFrame.lookAt(moon, side)
			local wide = math.max(17, h * 0.42)
			local hang = Tune.get("fanHang")
			Vfx.play("beam", hang + 0.4, { color = Color3.fromRGB(150, 176, 235) }, function(a)
				return disc * CFrame.Angles(math.rad(90), 0, 0), V(wide, 0.2, wide), math.max(0, a - 0.85) * 6
			end)
			Vfx.ring(CFrame.new(deck + UP), r, math.min(near * 0.6, r + 24), 0.8, PALE, "wave", 5)
			Stage.dolly(side + UP * (h * 0.22 + 3), side - F * 3 + UP * (h * 0.36 + 5), peak, peak + UP * h * 0.06, hang, 66, 60, Ease.linear, -4)
			local motes, stopMotes = Vfx.stream(CFrame.new(peak), "mote", 40, PALE, 1.2, V(r * 3, h, r * 3))
			Clock.run(hang * 0.62, function(a)
				local float = math.sin(a * math.pi * 0.5) * h * 0.08
				top = peak + UP * float
				carry(top, CFrame.Angles(math.rad(-26 * spin - 16 * spin * a), math.rad((80 + 34 * a) * spin), 0))
			end)

			-- The hunter is already above it.
			local high = peak + UP * (h * 0.62 + 9) + F * (r * 0.4 + 5)
			rig:place(face(high, G))
			rig:pose(POSE.fanHigh, 0.12, Ease.back)
			clouds({ { at = high - UP * 1.6, size = 2.6 }, { at = high - UP * 1.9 + R * 2.4, size = 1.7 }, { at = high - UP * 1.9 - R * 2.4, size = 1.8 } }, hang * 0.6 + 0.3, sky, function(_, at)
				return at
			end)
			-- far enough for the whole fan, from below, so it stands against the sky
			local back, aimUp = (F * 9 + R * 5) * (0.6 + 0.58 * size), UP * (2 + 3.4 * size)
			Stage.dolly(high + back * 1.1 - UP * 2.4, high + back - UP * 2.8, high + aimUp * 0.9, high + aimUp, hang * 0.5, 66, 60, Ease.out, 8)
			grip = high + UP * 4.2
			Stage.shake(0.25)
			Clock.run(hang * 0.5, function(a)
				fan.rush = 6 + 20 * a
				fan.scale = size * (0.7 + 0.3 * Ease.elastic(a))
				sweep(grip, 96 + 40 * Ease.out(a))
			end)
			stopMotes()
			motes.Name = "done"
			for i = 1, 2 do
				local p = high + V(rnd:NextNumber(-14, 14), 26, rnd:NextNumber(-14, 14))
				Vfx.bolt(p + UP * size * 6, grip + UP * size * 6, 0.35, if i == 1 then GOLD else VIOLET, 0.16, 3)
			end
		else
			grip = ground + UP * 2.6 - F * 1.2
		end

		-- Second sweep: everything the first one lifted comes back at once.
		rig:pose(POSE.fanDown, 0.06, Ease.inn)
		Snd.play("whoosh", 0.4, 1)
		Snd.play("rush", 0.7, 0.7, 1)
		Clock.run(if full then 0.11 else 0.08, function(a)
			if not full then
				fan.scale = size + (1 - size) * a
			end
			sweep(grip, 136 - (if full then 190 else 150) * Ease.inn(a))
		end)
		Vfx.slash(CFrame.new(top + UP * h * 0.55) * CFrame.Angles(0, math.atan2(F.X, F.Z), 0), r + h * 0.35, 0.3, sky, "slash", 2.4)
		Stage.shake(0.7)
		Stage.lines(1, PALE)
		parting.t = -1
		local eye = G + F * far * 0.8 + R * far * 0.74 + UP * math.max(2, h * 0.08)
		local fall = if full then Tune.get("fanSlamSeconds") else 0.16
		local gate = G + UP * (deck.Y - G.Y)
		if full then
			Stage.look(eye, G + UP * (h * 0.9 + 6), 88, -6)
			Vfx.play("beam", fall + 0.7, { color = PALE, trans = 0.5 }, function(a)
				local s = (r + 3) * Ease.out5(math.min(1, a * 3))
				return CFrame.new(G), V(s, deck.Y - G.Y, s), 0.72 + 0.28 * a ^ 2
			end)
			Vfx.ring(CFrame.new(gate), r, math.min(far * 0.62, r + 26), 0.6, sky, "ringFat", 1)
		end
		local struck = 0
		Clock.run(fall, function(a)
			local k = Ease.inn(a)
			local at = top:Lerp(M, k)
			carry(at, CFrame.Angles(math.rad(-42 * spin * (1 - k)), math.rad(114 * spin * (1 - k)), 0))
			if full and a > struck * 0.28 then
				struck += 1
				local foot = G + V(rnd:NextNumber(-1, 1), 0, rnd:NextNumber(-1, 1)) * (r + 8)
				Vfx.bolt(gate + V(rnd:NextNumber(-r, r), 0, rnd:NextNumber(-r, r)), foot, 0.55, if struck % 2 == 0 then GOLD else VIOLET, 0.2, 4)
			end
		end)
		Stage.lines(0)
		c.shake = 0
		c:setCFrame(home)
		c.squash = V(1.5, 0.2, 1.5)
		if full then
			rig:place(face(ground, G))
			grip = ground + UP * 2.6 - F * 1.2
			fan.scale = 1
			sweep(grip, -14)
		end
		kit.impact(ctx, sky, GOLD)
		Stage.grade({ b = -0.02, c = 0.14, s = 0.15, tint = Color3.fromRGB(222, 234, 255) }, 0.2)
		Stage.dolly(eye, eye + (eye - G).Unit * 5 + UP * h * 0.1, G + UP * h * 0.35, G + UP * h * 0.5, 0.95, 86, 66, Ease.out5)
		-- the cloud it fell through rolls out over the ground, always short of the camera
		local reach = math.min(r + 16, far * 0.62)
		clouds(around(math.ceil(many * (if full then 0.9 else 0.5)), 1, math.clamp(h * 0.09, 1.6, 4.5), G + UP * 1.2), if full then 1.5 else 0.8, sky, function(i, at, t)
			local d = (at - G) * V(1, 0, 1)
			local k = Ease.out5(math.min(1, t / 0.9))
			return G + (if d.Magnitude > 0 then d.Unit else F) * (r * 0.5 + (reach - r * 0.5) * k) + UP * (1.2 + math.sin(math.min(1, t / 0.7) * math.pi) * (1 + i % 3))
		end)
		if full then
			for i = 1, 5 do
				local a = i / 5 * math.pi * 2 + 0.4
				Clock.later((i - 1) * 0.07, function()
					local foot = G + V(math.cos(a), 0, math.sin(a)) * (r + 7)
					Vfx.bolt(foot + V(rnd:NextNumber(-8, 8), deck.Y - G.Y, rnd:NextNumber(-8, 8)), foot, 0.6, if i % 2 == 0 then GOLD else VIOLET, 0.24, 4)
					Vfx.ring(CFrame.new(foot + UP * 0.3), 0.5, 7, 0.35, if i % 2 == 0 then GOLD else VIOLET, "ringFat", 1)
					Stage.shake(0.5)
				end)
			end
		end
		Clock.wait(if full then 0.8 else 0.32)
		if stopBank then
			stopBank()
		end

		-- The fan folds back into the hand.
		rig:pose(kit.POSE.hero, 0.22)
		local s0, cf0 = fan.scale, fan.cf
		Clock.run(0.24, function(a)
			fan.scale = s0 + (0.72 - s0) * Ease.both(a)
			fan.rush = 1
			fan.cf = cf0:Lerp(Weapons.handCFrame(ctx.char) or cf0, Ease.both(a))
		end)
		Weapons.drop(fan)
		Weapons.hide(ctx.char, false)
		ctx.stay = ground
	end

	-- ======================================================== STAR BOW: "The Bow That Heaven Draws"
	-- His arrow lights a constellation shaped like his own bow. When he pulls the string, the sky pulls too.
	-- x runs along the limbs, y towards the prey; the string's middle (8) and the arrowhead (9) come last.
	local STARS = { { -1.12, -0.46 }, { -0.86, -0.1 }, { -0.46, 0.2 }, { 0, 0.34 }, { 0.46, 0.2 }, { 0.86, -0.1 }, { 1.12, -0.46 }, { 0, -0.46 }, { 0, 0.8 } }
	local LINES = { { 1, 2 }, { 2, 3 }, { 3, 4 }, { 4, 5 }, { 5, 6 }, { 6, 7 }, { 1, 8 }, { 7, 8 }, { 8, 9 } }

	local function constellation(at: Vector3, across: Vector3, down: Vector3, wide: number, color: Color3)
		local s = { lit = 0, pull = 0, gone = 0, over = false }
		local stars, bars = {}, {}
		local since: { number } = {}
		for i in STARS do
			stars[i] = Vfx.shape("star4", CFrame.new(at), 0.01, { color = if i >= 8 then GOLD else PALE })
		end
		for i, l in LINES do
			bars[i] = Vfx.stick(at, at + UP * 0.01, 0.05, if l[2] == 9 then GOLD else color)
			bars[i].Transparency = 1
		end
		function s.place(i: number): Vector3
			local p = STARS[i]
			local y = p[2] - (if i == 8 then 0.55 * s.pull elseif i == 9 then 0.35 * s.pull else 0) - math.abs(p[1]) * 0.12 * s.pull
			local x = p[1] * (1 - 0.1 * s.pull)
			return at + across * x * wide + down * y * wide
		end
		Clock.each(function()
			if s.over or not stars[1].Parent then
				for _, p in stars do
					p:Destroy()
				end
				for _, p in bars do
					p:Destroy()
				end
				return true
			end
			local cam = workspace.CurrentCamera.CFrame
			for i, p in stars do
				if i <= s.lit then
					since[i] = since[i] or Clock.t
					local age = Clock.t - since[i]
					local k = Ease.back(math.min(1, age / 0.22)) * (0.85 + 0.15 * math.sin(Clock.t * 7 + i * 2)) * (1 - s.gone)
					local spot = s.place(i)
					local big = wide * Tune.get("starSize") * 0.7 * (if i == 9 or i == 4 then 1.5 else 1) * math.max(k, 0.01)
					Vfx.set(p, CFrame.lookAt(spot, spot - cam.LookVector, cam.UpVector), V(big, big, 1), s.gone)
				end
			end
			for i, l in LINES do
				local late = math.max(l[1], l[2])
				if late <= s.lit and since[late] then
					local k = Ease.out(math.min(1, (Clock.t - since[late]) / 0.16))
					local a, b = s.place(l[1]), s.place(l[2])
					b = a:Lerp(b, k)
					local w = wide * 0.013 * (1 - 0.8 * s.gone)
					bars[i].Size = V(w, w, math.max((b - a).Magnitude, 0.05))
					bars[i].CFrame = CFrame.lookAt((a + b) / 2, b + UP * 0.001)
					bars[i].Transparency = 0.1 + 0.9 * s.gone
				end
			end
			return
		end)
		return s
	end

	-- An arrow of light: a white core, a coloured glow and a star at its head.
	local function lightArrow(length: number, width: number, color: Color3)
		local core = Vfx.stick(Vector3.zero, UP, width, WHITE)
		local glow = Vfx.stick(Vector3.zero, UP, width * 2.6, color)
		glow.Transparency = 0.55
		local head = Vfx.shape("star4", CFrame.identity, 0.01, { color = GOLD })
		local a = {}
		function a.set(tip: Vector3, dir: Vector3, k: number)
			local len = math.max(length * k, 0.05)
			local mid = tip - dir * len / 2
			core.Size, glow.Size = V(width, width, len), V(width * 2.6, width * 2.6, len * 0.9)
			core.CFrame = CFrame.lookAt(mid, mid + dir)
			glow.CFrame = core.CFrame
			local cam = workspace.CurrentCamera.CFrame
			local s = width * 9 * (0.85 + 0.15 * math.sin(Clock.t * 40))
			Vfx.set(head, CFrame.lookAt(tip, tip - cam.LookVector, cam.UpVector), V(s, s, 1))
		end
		function a.stop()
			core:Destroy()
			glow:Destroy()
			head:Destroy()
		end
		return a
	end

	local function starBow(ctx)
		local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
		local blue, full = Weapons.color.StarBow, ctx.full
		local ground = G + F * ctx.ahead
		local far = math.max(38, h * 1.35)
		local wp = Weapons.held(ctx.char)
		ctx.undo = function()
			draw(wp, 0)
			only(wp, all)
		end
		rig:place(face(ground, G))
		rig:pose(POSE.aim, if full then 0.35 else 0.1)
		Stage.grade({ b = -0.04, c = 0.18, s = 0, tint = Color3.fromRGB(196, 200, 255) }, 0.25)

		local wide = math.max(40, h * 1.3)
		local sky = G - F * (r + 16) + UP * (h * 1.25 + 34 + wide * 0.5)
		local down = (M - sky).Unit
		local aim = (sky - ground).Unit
		-- drawn in the plane that faces the hunter, or it would be seen from below as a thin line
		local view = (sky - ground - F * 8).Unit
		local flatDown = (down - view * down:Dot(view)).Unit
		local bow = ground + UP * 4 - F * 1.6

		if full then
			-- Quiet: one knee down, one light on the string.
			Stage.dolly(ground - F * 11 - R * 8 + UP * 1, ground - F * 8.5 - R * 10 + UP * 1.6, ground + UP * 4, ground + UP * 4.6, 0.9, 60, 52, Ease.out, 6)
			local motes, stop = Vfx.stream(CFrame.new(ground + UP * 2), "mote", 46, blue, 0.8, V(20, 6, 20))
			wp.rush = 4
			for i = 0, 2 do
				Clock.later(i * 0.24, function()
					Vfx.ring(CFrame.lookAt(bow, bow + aim) * CFrame.Angles(math.rad(90), 0, 0), 3.4 - i * 0.7, 0.4, 0.3, if i == 2 then GOLD else blue)
				end)
			end
			Clock.run(0.85, function(a)
				draw(wp, Ease.out(a))
			end)
			stop()
			motes.Name = "done"
		else
			Stage.look(ground + F * 8 + R * 6 + UP * 1.8, ground:Lerp(sky, 0.2), 74, 4)
			Clock.run(0.14, function(a)
				draw(wp, a)
			end)
		end

		-- The first arrow is not meant for the prey.
		rig:pose(POSE.loosed, 0.06)
		draw(wp, 0)
		only(wp, noArrow)
		local shaft = lightArrow(4.4, 0.16, blue)
		Snd.play("whoosh", 1.1, 0.9)
		Stage.shake(0.35)
		Vfx.ring(CFrame.lookAt(bow, bow + aim) * CFrame.Angles(math.rad(90), 0, 0), 0.5, 6, 0.3, PALE)
		local flight = if full then 0.36 else 0.14
		local under = ground + F * 7 + R * 3 + UP * 1.3
		Stage.shot(function(t)
			local k = Ease.both(math.clamp(t / flight, 0, 1))
			return CFrame.lookAt(under, bow:Lerp(sky, k)), 78 - 12 * k
		end)
		Clock.run(flight, function(a)
			shaft.set(bow:Lerp(sky, Ease.out(a)) + aim * 2, aim, 1 + 2 * a)
		end)
		shaft.stop()
		Vfx.star(sky, wide * 0.45, 0.35, WHITE, 8)
		Vfx.burst(sky, "spark", if full then 40 else 16, blue, 1.6)

		local stars = constellation(sky, R, flatDown, wide, blue)
		local every = if full then Tune.get("bowStarEvery") else 0.012
		if full then
			-- Star by star, each a little higher in tone, until the shape can only be one thing.
			local eye = G + F * far * 0.8 + R * far * 0.34 + UP * 2
			Stage.dolly(eye, eye + F * 4, sky - UP * wide * 0.1, sky - UP * wide * 0.2, every * 9 + 0.35, 74, 64, Ease.both, -5)
			c.extra = function(p)
				p.head = CFrame.Angles(math.rad(30), 0, 0)
			end
		end
		for i = 1, 9 do
			stars.lit = i
			if full or i == 9 then
				Snd.play("tick", 0.7 + i * 0.09, 0.6)
			end
			if full then
				Vfx.star(stars.place(i), wide * (if i == 9 then 0.4 else 0.18), 0.25, if i >= 8 then GOLD else WHITE)
				Stage.shake(0.1 + i * 0.02)
			end
			Clock.wait(every)
		end
		if full then
			Clock.wait(0.24)
		end

		-- He draws, and so does heaven.
		rig:pose(POSE.drawn, if full then 0.4 else 0.1, Ease.both)
		local pull = if full then Tune.get("bowDrawSeconds") else 0.14
		if full then
			Stage.grade({ b = -0.05, c = 0.26, s = -0.35, tint = Color3.fromRGB(190, 196, 255) }, pull)
			local behind = ground + F * 8.5 + R * 3.4 + UP * 1.1
			Stage.dolly(behind, behind + F * 1.5 - UP * 0.2, ground:Lerp(sky, 0.5) + UP * 2, ground:Lerp(sky, 0.56) + UP * 2, pull, 86, 78, Ease.out, 3)
			wp.rush = 9
			Snd.play("rush", 1.3, 0.35, pull)
		end
		only(wp, all)
		Clock.run(pull, function(a)
			stars.pull = Ease.out(a)
			draw(wp, stars.pull)
			if full then
				Stage.shake(0.08 + 0.22 * a)
			end
		end)
		c.still = true
		if full then
			local tip = stars.place(9)
			Vfx.star(tip, wide * 0.45, 0.3, WHITE, 8)
			Clock.wait(Tune.get("bowHush"))
		end

		-- Loosed. The star falls along the line everybody has already seen.
		rig:pose(POSE.loosed, 0.05)
		wp.rush = 1
		draw(wp, 0)
		only(wp, noArrow)
		Snd.play("whoosh", 0.45, 1)
		Snd.play("rush", 0.8, 0.7, 1)
		Stage.shake(0.6)
		Stage.lines(0.9, PALE)
		local from = stars.place(9)
		local girth = math.clamp(h * 0.035, 0.5, 1.7)
		local comet = lightArrow(math.max(12, h * 0.6), girth * 0.6, blue)
		-- his own arrow, grown to the size of the sky's bow
		local star = Weapons.prop("StarBow")
		star.scale = math.clamp(h / 13, 1, Tune.get("bowStarScale"))
		star.cf = CFrame.new(from)
		only(star, onlyArrow)
		local fall = if full then Tune.get("bowFallSeconds") else 0.2
		local tail, stopTail = Vfx.stream(CFrame.new(from), "spark", 160, blue, 1.2 * girth ^ 0.5)
		local eye = G + F * far * 0.8 + R * far * 0.74 + UP * math.max(2, h * 0.1)
		Stage.shot(function(t)
			local a = math.clamp(t / fall, 0, 1)
			if full and a < 0.55 then
				local p = from:Lerp(M, Ease.inn(a))
				return CFrame.lookAt(p - down * 15 * girth ^ 0.5 + (F + R * 0.6) * 7 * girth, p + down * 12), 88 + 14 * a
			end
			return CFrame.lookAt(eye, M:Lerp(from, 0.22 * (1 - a))) * CFrame.Angles(0, 0, math.rad(-5)), 82
		end)
		Clock.go(0.12, function(a)
			stars.pull = 1 - 1.25 * Ease.out(a)
		end)
		local crown = 0
		Clock.run(fall, function(a)
			local p = from:Lerp(M, Ease.inn(a))
			comet.set(p - down * 4 * star.scale, down, math.min(1, a * 4))
			star.cf = CFrame.lookAt(p, p + down) * CFrame.Angles(0, 0, a * 9) * CFrame.new(0, -NOCK_Y * star.scale, 7.7 * star.scale)
			tail.CFrame = CFrame.new(p)
			if full and a > crown * 0.22 then
				crown += 1
				Vfx.ring(CFrame.lookAt(p, p + down) * CFrame.Angles(math.rad(90), 0, 0), girth, girth * 9, 0.35, if crown % 2 == 0 then GOLD else blue)
			end
		end)
		stopTail()
		comet.stop()
		Weapons.drop(star)
		Stage.lines(0)
		c.squash = V(1.3, 0.35, 1.3)
		kit.impact(ctx, blue, GOLD)
		Stage.grade({ b = 0, c = 0.15, s = 0.2, tint = Color3.fromRGB(224, 226, 255) }, 0.2)
		Stage.dolly(eye, eye + (eye - G).Unit * 5 + UP * h * 0.12, G + UP * h * 0.4, G + UP * h * 0.55, 0.95, 84, 66, Ease.out5)

		-- The star it was is drawn once more on the ground, in lines of light.
		local reach = math.min(r + 14, far * 0.6)
		local points = {}
		for i = 0, 4 do
			local a = i / 5 * math.pi * 2
			points[i + 1] = G + (F * math.cos(a) + R * math.sin(a)) * reach + UP * 0.35
		end
		for i = 1, if full then 5 else 0 do
			local a, b = points[i], points[(i + 1) % 5 + 1]
			Clock.later((i - 1) * 0.05, function()
				local bar = Vfx.stick(a, b, 0.6, if i % 2 == 0 then GOLD else blue)
				Clock.go(0.8, function(k)
					local grow = Ease.out5(math.min(1, k * 3))
					local w = 0.6 * (1 - k ^ 2) + 0.02
					bar.Size = V(w, 0.14, math.max((b - a).Magnitude * grow, 0.05))
					bar.CFrame = CFrame.lookAt(a:Lerp(b, grow / 2), b)
				end, function()
					bar:Destroy()
				end)
				Vfx.star(a + UP * 1.5, 6 + h * 0.08, 0.4, if i % 2 == 0 then GOLD else PALE)
			end)
		end
		Vfx.play("beam", if full then 0.8 else 0.4, { color = blue }, function(a)
			local s = r * 0.7 * (if a < 0.12 then Ease.out(a / 0.12) else 1 - Ease.inn((a - 0.12) / 0.88)) + 0.02
			return CFrame.lookAt(G, G + down) * CFrame.Angles(math.rad(90), 0, 0), V(s, (sky - G).Magnitude * 1.1, s), 0.4 + 0.5 * a
		end)
		-- the constellation lets go and rains down as gold
		Clock.go(0.5, function(a)
			stars.gone = a
		end, function()
			stars.over = true
		end)
		Vfx.shards(G + UP * h * 1.2, { shape = "star4", count = if full then 34 else 10, color = GOLD, color2 = PALE, speed = 24 + h * 0.4, up = 16, gravity = 26, drag = 1.4, size = math.clamp(h * 0.03, 0.5, 1.4), life = 1.8, floor = 0.4, spread = r })
		for i = 1, if full then 3 else 1 do
			Clock.later((i - 1) * 0.08, function()
				Vfx.ring(CFrame.new(G + UP * (0.4 + i)), r, far * (0.3 + 0.1 * i), 0.6, if i % 2 == 0 then GOLD else blue, "ringFat", 1)
			end)
		end
		Clock.wait(if full then 0.78 else 0.52)

		rig:pose(kit.POSE.hero, 0.22)
		only(wp, all)
		Clock.wait(0.16)
		stars.over = true
		ctx.stay = ground
	end

	-- What gathers round the hunter while the button is held, on top of the glow every weapon has. It is whole at `ready`.
	local READY = 0.55
	local WIND = {}
	function WIND.CloudFan(root: BasePart, fan: any)
		local value, on = 0, true
		local sky = Weapons.color.CloudFan
		local n = 6
		local parts, cfs = {}, {}
		for i = 1, n * 2 do
			local w = Tune.get("cloudWhite")
			local c = WHITE:Lerp(sky, if i % 2 == 0 then 0.55 else 0.15)
			parts[i] = ball(root.Position, 0.05, Color3.new(c.R * w, c.G * w, c.B * w))
			cfs[i] = parts[i].CFrame
		end
		local turn = 0
		Clock.each(function(dt)
			if not on or not root.Parent or not parts[1].Parent then
				for _, p in parts do
					p:Destroy()
				end
				return true
			end
			turn += dt * (1.2 + 5 * value)
			local k = math.min(1, value / READY)
			-- folded at first, and wide open at the moment to let go
			fold(fan, 1 - Ease.both(k))
			for i, p in parts do
				local a = turn + (i // 2) / n * math.pi * 2 + (i % 2) * 0.24
				local rad = 5.4 - 1.6 * k
				cfs[i] = root.CFrame * CFrame.new(math.cos(a) * rad, -2.6 + 1.5 * k * (0.5 + 0.5 * math.sin(a * 2)), math.sin(a) * rad)
				p.Size = Vector3.one * ((if i % 2 == 0 then 0.9 else 1.25) * k + 0.05)
			end
			workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
			return
		end)
		return function(a: number)
			value = a
		end, function()
			on = false
			fold(fan, 0)
		end
	end
	function WIND.StarBow(root: BasePart, bow: any)
		-- his own constellation, over his head, one star after another
		local value, on = 0, true
		local stars, bars = {}, {}
		for i = 1, 7 do
			stars[i] = Vfx.shape("star4", root.CFrame, 0.01, { color = if i == 4 then GOLD else PALE })
			if i > 1 then
				bars[i] = Vfx.stick(root.Position, root.Position + UP * 0.01, 0.05, Weapons.color.StarBow)
				bars[i].Transparency = 1
			end
		end
		Clock.each(function()
			if not on or not root.Parent or not stars[1].Parent then
				for _, p in stars do
					p:Destroy()
				end
				for _, p in bars do
					p:Destroy()
				end
				return true
			end
			draw(bow, math.min(1, value / READY))
			local cam = workspace.CurrentCamera.CFrame
			local function spot(i: number): Vector3
				local p = STARS[i]
				return (root.CFrame * CFrame.new(p[1] * 3.6, 5.6 + p[2] * 3.6, 1)).Position
			end
			for i, p in stars do
				local k = math.clamp(value / READY * 7 - (i - 1), 0, 1)
				local s = (if i == 4 then 1.5 else 1) * Ease.back(k) * (0.85 + 0.15 * math.sin(Clock.t * 9 + i)) + 0.01
				local at = spot(i)
				Vfx.set(p, CFrame.lookAt(at, at - cam.LookVector, cam.UpVector), V(s, s, 1))
				local bar = bars[i]
				if bar then
					local a = spot(i - 1)
					local b = a:Lerp(at, k)
					bar.Transparency = if k > 0 then 0.15 else 1
					bar.Size = V(0.07, 0.07, math.max((b - a).Magnitude, 0.05))
					bar.CFrame = CFrame.lookAt((a + b) / 2, at)
				end
			end
			return
		end)
		return function(a: number)
			value = a
		end, function()
			on = false
			draw(bow, 0)
		end
	end

	return {
		scene = { CloudFan = cloudFan, StarBow = starBow } :: { [string]: (any) -> () },
		night = { CloudFan = Color3.fromRGB(160, 190, 255), StarBow = Color3.fromRGB(150, 140, 235) },
		wind = WIND :: { [string]: (BasePart, any) -> ((number) -> (), () -> ()) },
	}
end
