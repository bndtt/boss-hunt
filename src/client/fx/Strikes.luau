-- One choreographed attack per weapon. Every scene is: quiet -> wind-up -> a move too fast to see -> silence -> impact -> release.
-- Perfect hits, bosses and a weapon's first kill play the full scene; ordinary kills play a tighter cut of the same idea.
local Clock = require(script.Parent.Clock)
local Creatures = require(script.Parent.Creatures)
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local Rig = require(script.Parent.Rig)
local Snd = require(script.Parent.Snd)
local Stage = require(script.Parent.Stage)
local Vfx = require(script.Parent.Vfx)
local Weapons = require(script.Parent.Weapons)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Config = require(shared:WaitForChild("Config")) :: any
local Tune = require(shared:WaitForChild("Tune"))

local Ease = Clock.Ease
local Strikes = {}
local UP, WHITE, BLACK = Vector3.yAxis, Color3.new(1, 1, 1), Color3.new(0, 0, 0)
local rnd = Vfx.rnd
local seenFull: { [string]: boolean } = {}
local isBoss: { [string]: boolean } = {}
for _, region in Config.regions do
	isBoss[region.boss] = true
end

local V = Vector3.new
local function flat(v: Vector3): Vector3
	return (v * V(1, 0, 1)).Unit
end
local function face(at: Vector3, to: Vector3): CFrame
	return CFrame.lookAt(at, V(to.X, at.Y, to.Z))
end

local POSE = {
	ready = { Waist = { -8, 12, 0 }, RightShoulder = { 30, 0, 18 }, RightElbow = { 45 }, LeftShoulder = { 25, 0, -14 }, LeftElbow = { 50 }, RightHip = { -16, 0, 6 }, RightKnee = { -14 }, LeftHip = { 24, 0, -6 }, LeftKnee = { -30 } },
	iai = { Root = { 0, 30, 0, 0, -0.85, 0 }, Waist = { -30, 34, 0 }, Neck = { 20, -52, 0 }, RightShoulder = { 48, 0, -62 }, RightElbow = { 62 }, LeftShoulder = { 18, 0, 26 }, LeftElbow = { 78 }, RightHip = { 66, 0, 10 }, RightKnee = { -84 }, LeftHip = { -30, 0, -10 }, LeftKnee = { -42 } },
	cutThrough = { Root = { -14, -20, 0, 0, -0.95, 0 }, Waist = { -18, -46, 0 }, Neck = { 6, 40, 0 }, RightShoulder = { 78, 0, 84 }, RightElbow = { 4 }, LeftShoulder = { -52, 0, -34 }, LeftElbow = { 30 }, RightHip = { 82, 0, 4 }, RightKnee = { -88 }, LeftHip = { -44, 0, -6 }, LeftKnee = { -22 } },
	sheathe = { Root = { 0, 0, 0, 0, -0.1, 0 }, Waist = { -6, 24, 0 }, Neck = { 14, -14, 0 }, RightShoulder = { 34, 0, -48 }, RightElbow = { 74 }, LeftShoulder = { 16, 0, 20 }, LeftElbow = { 84 }, LeftHip = { 10, 0, -4 }, LeftKnee = { -10 } },
	raise = { Waist = { 14, 0, 0 }, Neck = { 12, 0, 0 }, RightShoulder = { 172, 0, 8 }, RightElbow = { 6 }, LeftShoulder = { -18, 0, -34 }, LeftElbow = { 20 }, RightHip = { -8, 0, 8 }, LeftHip = { 8, 0, -8 } },
	throwBack = { Root = { 10, -34, 0 }, Waist = { 18, -48, 0 }, Neck = { -8, 72, 0 }, RightShoulder = { 118, 0, 62 }, RightElbow = { 84 }, LeftShoulder = { 88, 0, -18 }, LeftElbow = { 6 }, RightHip = { -36, 0, 6 }, RightKnee = { -62 }, LeftHip = { 58, 0, -4 }, LeftKnee = { -78 } },
	throwOut = { Root = { -26, 24, 0 }, Waist = { -34, 44, 0 }, Neck = { 40, -50, 0 }, RightShoulder = { 96, 0, -14 }, RightElbow = { 4 }, LeftShoulder = { -48, 0, -26 }, LeftElbow = { 26 }, RightHip = { -52, 0, 4 }, RightKnee = { -18 }, LeftHip = { 48, 0, -4 }, LeftKnee = { -66 } },
	crouch = { Root = { -12, 0, 0, 0, -1.15, 0 }, Waist = { -36, 0, 0 }, Neck = { 38, 0, 0 }, RightShoulder = { -42, 0, 30 }, RightElbow = { 28 }, LeftShoulder = { -42, 0, -30 }, LeftElbow = { 28 }, RightHip = { 92, 0, 14 }, RightKnee = { -118 }, LeftHip = { 92, 0, -14 }, LeftKnee = { -118 } },
	overhead = { Root = { 16, 0, 0 }, Waist = { 34, 0, 0 }, Neck = { -30, 0, 0 }, RightShoulder = { 196, 0, -10 }, RightElbow = { 34 }, LeftShoulder = { 192, 0, 12 }, LeftElbow = { 38 }, RightHip = { -36, 0, 8 }, RightKnee = { -74 }, LeftHip = { -22, 0, -8 }, LeftKnee = { -88 } },
	slam = { Root = { -34, 0, 0, 0, -1.1, 0 }, Waist = { -52, 0, 0 }, Neck = { 44, 0, 0 }, RightShoulder = { 62, 0, -10 }, RightElbow = { 6 }, LeftShoulder = { 60, 0, 12 }, LeftElbow = { 10 }, RightHip = { 96, 0, 12 }, RightKnee = { -104 }, LeftHip = { 30, 0, -12 }, LeftKnee = { -96 } },
	spinA = { Waist = { -4, 24, 0 }, RightShoulder = { 88, 0, 10 }, RightElbow = { 34 }, LeftShoulder = { 62, 0, -12 }, LeftElbow = { 70 }, RightHip = { -14, 0, 10 }, LeftHip = { 22, 0, -10 }, LeftKnee = { -26 } },
	command = { Root = { 0, -14, 0 }, Waist = { 8, -26, 0 }, Neck = { 12, 34, 0 }, RightShoulder = { 176, 0, 12 }, RightElbow = { 2 }, LeftShoulder = { -8, 0, -30 }, LeftElbow = { 66 }, LeftHip = { 12, 0, -8 }, LeftKnee = { -14 } },
	commandDown = { Root = { -8, 12, 0, 0, -0.4, 0 }, Waist = { -26, 22, 0 }, Neck = { 22, -22, 0 }, RightShoulder = { 46, 0, 4 }, RightElbow = { 0 }, LeftShoulder = { -44, 0, -28 }, LeftElbow = { 40 }, RightHip = { 40, 0, 8 }, RightKnee = { -58 }, LeftHip = { -24, 0, -8 }, LeftKnee = { -20 } },
	hero = { Waist = { 4, -10, 0 }, Neck = { 4, 10, 0 }, RightShoulder = { 12, 0, 30 }, RightElbow = { 14 }, LeftShoulder = { -6, 0, -14 }, LeftElbow = { 22 }, RightHip = { 0, 0, 9 }, LeftHip = { 0, 0, -9 } },
	bounce = { Root = { 20, 0, 0 }, Waist = { 24, 0, 0 }, RightShoulder = { 150, 0, 60 }, LeftShoulder = { 120, 0, -60 }, RightHip = { 30 }, LeftHip = { 44 }, LeftKnee = { -30 } },
}
Strikes.POSE = POSE

-- Level ground each scene uses, measured from the creature's middle: where the hunter stands in front of it, and how far
-- behind it they come out. h and r are its height and radius.
local AFTER = 12
local NEAR = { StormRing = true, DragonScythe = true, ScarabSickle = true, Dragonmaw = true }
function Strikes.room(weapon: string, win: boolean, h: number, r: number): (number, number)
	if not win then
		return r + 17, 0
	elseif weapon == "JadeSaber" then
		return r + 13, r + 11
	elseif weapon == "SunSpear" then
		return r + math.max(20, h * 0.9), 0
	elseif weapon == "JinguBang" or NEAR[weapon] then
		return r + math.max(16, h * 0.55), 0
	end
	return r + AFTER, 0
end

local function comma(n: number): string
	local s = tostring(math.floor(n + 0.5))
	local out = s:reverse():gsub("(%d%d%d)", "%1,"):reverse()
	return (out:gsub("^,", ""))
end

local function number(ctx, text: string, color: Color3, size: number, rise: number)
	local spot = ctx.M + UP * (ctx.h * 0.15 + rise)
	local anchor = Vfx.stick(spot, spot + UP * 0.01, 0.01, WHITE)
	anchor.Transparency = 1
	local b = Instance.new("BillboardGui")
	b.AlwaysOnTop = true
	b.Size = UDim2.fromScale(0, 0)
	b.LightInfluence = 0
	b.Adornee = anchor
	b.Parent = Stage.gui
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.AnchorPoint = Vector2.new(0.5, 0.5)
	t.Position = UDim2.fromScale(0.5, 0.5)
	t.Size = UDim2.fromScale(1, 1)
	t.Font = Enum.Font.Bangers
	t.TextScaled = true
	t.Text = text
	t.TextColor3 = WHITE
	t.Rotation = -7
	t.Parent = b
	local s = Instance.new("UIStroke")
	s.Thickness = 5
	s.Color = Color3.fromRGB(16, 10, 32)
	s.Parent = t
	local g = Instance.new("UIGradient")
	g.Rotation = 90
	g.Color = ColorSequence.new(WHITE, color)
	g.Parent = t
	Clock.go(0.95, function(a)
		local k = if a < 0.16 then Ease.back(a / 0.16) * 1.25 elseif a < 0.26 then 1.25 - 0.25 * (a - 0.16) / 0.1 else 1
		b.Size = UDim2.fromScale(size * 3.4 * k, size * k)
		t.TextTransparency = math.max(0, (a - 0.75) / 0.25)
		s.Transparency = t.TextTransparency
	end, function()
		b:Destroy()
		anchor:Destroy()
	end)
end

-- Everything that happens on the killing frame, in the weapon's colours.
local function impact(ctx, color: Color3, color2: Color3, o: { silent: boolean?, flatten: boolean? }?)
	local c = ctx.creature
	local k = ctx.h / 12
	if ctx.onImpact then
		task.spawn(ctx.onImpact)
	end
	if ctx.full then
		local twoTone = { { WHITE, BLACK, 0.05 }, { BLACK, color, 0.05 }, { WHITE, BLACK, 0.045 }, { color, BLACK, 0.05 } }
		Stage.impactFrame({ c.model, ctx.char, Vfx.bin }, twoTone :: any)
	else
		Stage.impactFrame({ c.model, ctx.char }, { { WHITE, BLACK, 0.045 }, { BLACK, color, 0.045 } } :: any)
	end
	Stage.flash(WHITE, 0.02, 0.22)
	Stage.shake(if ctx.full then 1.15 else 0.8)
	Stage.punch(if ctx.full then 26 else 16)
	c:flood(WHITE)
	c.still = true
	local M, G = ctx.M, ctx.G
	Clock.later(0.05, function()
		if not ctx.cutOff then
			c:play("hidden")
		end
	end)
	Vfx.shards(M, { count = if ctx.full then 46 else 26, color = c.burst, color2 = WHITE, speed = 58 * k ^ 0.5, up = 26 * k ^ 0.5, gravity = 62, size = 1.15 * k ^ 0.55, life = 1.1, floor = 0.2, spread = ctx.r * 0.7 })
	Vfx.shards(M, { shape = "petal", count = if ctx.full then 40 else 18, color = color, color2 = color2, speed = 30 * k ^ 0.5, up = 10, gravity = 7, drag = 2, size = 0.9 * k ^ 0.4, life = 1.9, spread = ctx.r })
	Vfx.shards(M, { shape = "spark", count = if ctx.full then 40 else 20, color = WHITE, color2 = color, speed = 120 * k ^ 0.4, gravity = 0, drag = 4.5, size = 2.2 * k ^ 0.4, life = 0.45 })
	Vfx.burst(M, "spark", if ctx.full then 60 else 30, color, 1.4 * k ^ 0.5)
	Vfx.burst(G + UP, "dust", 26, Color3.fromRGB(190, 190, 215), 0.8 * k ^ 0.5)
	Vfx.star(M, 13 * k ^ 0.75, 0.4, WHITE, 8)
	-- never as far as the camera stands: a ring that passes it fills the whole picture with its colour
	Vfx.ring(CFrame.new(G + UP * 0.4), 2, math.min(26 * k ^ 0.7, math.max(38, ctx.h * 1.35) * 0.68), 0.55, color, "wave", 6 * k ^ 0.6)
	Vfx.ring(CFrame.new(M) * CFrame.Angles(rnd:NextNumber(0.6, 1.2), 0, rnd:NextNumber(-0.6, 0.6)), 1, 22 * k ^ 0.7, 0.45, WHITE)
	Vfx.light(M, color, 60, 2.2, 0.5)
	number(ctx, comma(ctx.result.damage), color, math.clamp(ctx.h * 0.22, 2.4, 9), 0)
	if ctx.result.quality == "perfect" then
		number(ctx, "PERFECT!", color2, math.clamp(ctx.h * 0.13, 1.6, 5.5), math.clamp(ctx.h * 0.24, 2.6, 10))
	end
	Clock.freeze(if ctx.full then 0.1 else 0.06)
	-- The soul: a small light left hanging where the body was. SoulOpening picks it up from here.
	local soul = Vfx.shape("core", CFrame.new(M), 0.05, { asset = Palette.soul[ctx.creature.species].asset, color = WHITE })
	soul.Name = "LooseSoul"
	Clock.go(0.7, function(a)
		if soul.Parent then
			Vfx.set(soul, CFrame.new(M + UP * a * 1.2) * CFrame.Angles(0, a * 5, 0), 0.3 * Ease.elastic(math.min(1, a * 1.2)) + 0.01)
		end
	end)
end

local function afterimage(ctx, cf: CFrame, color: Color3, life: number)
	ctx.char.Archivable = true
	local ghost = ctx.char:Clone()
	for _, d in ghost:GetDescendants() do
		if d:IsA("BasePart") then
			d.Anchored, d.CanCollide, d.CanQuery, d.CanTouch, d.CastShadow = true, false, false, false, false
			d.LocalTransparencyModifier = 0
			if d.Name == "HumanoidRootPart" then
				d.Transparency = 1
			else
				d.Material, d.Color, d.Transparency = Enum.Material.ForceField, color, 0
			end
		elseif d:IsA("Decal") or d:IsA("LuaSourceContainer") or d:IsA("Humanoid") or d:IsA("SurfaceAppearance") then
			d:Destroy()
		end
	end
	ghost:PivotTo(cf * CFrame.new(0, ctx.rig.hip, 0))
	ghost.Parent = Vfx.bin
	Clock.go(life, function(a)
		for _, d in ghost:GetChildren() do
			if d:IsA("BasePart") and d.Name ~= "HumanoidRootPart" then
				d.Transparency = a
			end
		end
	end, function()
		ghost:Destroy()
	end)
end

-- ============================================================ JADE SABER: "Dragon Severs the Sky"
local function jadeSaber(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local jade, mint = Weapons.color.JadeSaber, Color3.fromRGB(200, 255, 230)
	local from = G + F * ctx.ahead
	local to = G - F * ctx.behind
	local wp = Weapons.held(ctx.char)
	rig:place(face(from, G))
	rig:pose(POSE.iai, if ctx.full then 0.28 else 0.12)
	Stage.grade({ b = 0, c = 0.15, s = -0.2, tint = Color3.fromRGB(196, 255, 226) }, 0.25)

	local hand = from + UP * 2.6
	if ctx.full then
		-- Quiet: low and close, the blade breathing light while petals hang in the air.
		Stage.dolly(from + F * -5 + R * 6.4 + UP * 1.3, from + F * -7.5 + R * 4.6 + UP * 1.9, hand, hand + UP * 0.5, 0.95, 40, 33, Ease.out, 6)
		local petals, stop = Vfx.stream(CFrame.new(from + UP * 5), "mote", 40, jade, 0.8, V(26, 9, 26))
		Vfx.play("circle", 1.0, { color = jade }, function(a)
			return CFrame.new(from + UP * 0.12) * CFrame.Angles(0, a * 1.4, 0), 7.5 * Ease.out5(math.min(1, a * 2)), math.max(0.1, (a - 0.7) / 0.3)
		end)
		wp.rush = 4
		Clock.wait(0.62)
		local tip = Weapons.handCFrame(ctx.char)
		Vfx.star((if tip then tip.Position else hand) + UP * 1.5 - F, 2.4, 0.3, WHITE)
		Stage.shake(0.2)
		Clock.wait(0.3)
		stop()
		petals.Name = "done"
	else
		Stage.look(from + F * 8 + R * 7 + UP * 3.4, M, 58)
		Clock.wait(0.14)
	end

	-- The cut itself takes three frames. All the eye gets is the line it leaves.
	local side = R * math.max(24, h * 1.5) + UP * math.max(4, h * 0.42)
	Stage.look(G + side, G + UP * h * 0.42, 62, -5)
	Stage.lines(0.9, mint)
	Snd.at("jade_swing", "whoosh", 0.6, 0.9)
	local height = math.clamp(h * 0.42, 2.4, 14)
	Vfx.play("beam", 0.34, { color = WHITE }, function(a)
		local len = (to - from).Magnitude * 1.25
		local w = 0.24 * (1 - a) ^ 2 + 0.01
		return CFrame.lookAt(from + UP * 2.6, to + UP * 2.6) * CFrame.new(0, 0, len * 0.1) * CFrame.Angles(math.rad(-90), 0, 0), V(w, len, w), a ^ 3
	end)
	for i = 1, 4 do
		local at = from:Lerp(to, i / 5)
		if (at - G).Magnitude > r * 0.6 then
			afterimage(ctx, face(at, to), jade, 0.22 + i * 0.05)
		end
	end
	rig:pose(POSE.cutThrough, 0.05)
	rig:place(face(to, to - F))
	Vfx.burst(from + UP, "dust", 14, Color3.fromRGB(200, 235, 220), 0.6)
	Vfx.slash(CFrame.lookAt(M, M - F) * CFrame.Angles(0, 0, math.rad(28)), r + 5, 0.3, jade, "slashThin", 2.6)
	Clock.wait(0.09)
	Stage.lines(0)
	c.still = true

	-- Silence. Nothing has happened yet, except a hair-thin line of light.
	Stage.grade({ b = -0.04, c = 0.28, s = -0.7, tint = Color3.fromRGB(200, 240, 232) }, 0.06)
	local cut = CFrame.lookAt(M, M + F) * CFrame.Angles(0, 0, math.rad(-24))
	local front = to - F * 9 + R * 4.6 + UP * 1.6
	Stage.dolly(front, front + F * 0.8, to + UP * 2.9, to + UP * 2.9 + R * 0.6, 1.1, 46, 42, Ease.linear, -4)
	Vfx.play("beam", if ctx.full then 1.5 else 0.42, { color = mint }, function(a)
		local grow = Ease.out5(math.min(1, a * 5))
		return cut * CFrame.Angles(0, 0, math.rad(90)) * CFrame.new(0, -(r + 4) * grow, -r * 0.4), V(0.07, (r + 4) * 2 * grow, 0.07), 0
	end)
	Clock.wait(if ctx.full then 0.48 else 0.2)

	if ctx.full then
		-- The dragon answers the cut: it erupts from the ground and coils up around the prey.
		local far = math.max(30, h * 1.45)
		local eye0 = G - F * far * 0.55 + R * far * 0.9 + UP * h * 0.2
		local eye1 = G + F * far * 0.75 + R * far * 0.75 + UP * h * 0.62
		Stage.dolly(eye0, eye1, M, M + UP * h * 0.14, 1.05, 72, 62, Ease.both)
		Stage.grade({ b = -0.03, c = 0.3, s = 0.15, tint = Color3.fromRGB(205, 255, 232) }, 0.15)
		Stage.shake(0.55)
		Vfx.burst(G + UP, "dust", 30, Color3.fromRGB(170, 230, 205), 1.2)
		Vfx.ring(CFrame.new(G + UP * 0.3), 1, r + 14, 0.6, jade, "wave", 5)
		local size = math.clamp(h / 10.5, 0.8, 3.4)
		local links, n = {}, 26
		for i = 1, n do
			links[i] = Mesh.puppet("DragonSpirit", Vfx.bin)
			links[i]:light(jade:Lerp(mint, i / n * 0.6), Enum.Material.Neon)
			for j, piece in links[i].asset.pieces do
				local keep = if i == 1 then piece.seg == "head" elseif i == n then piece.seg == "tail" elseif i == 5 or i == 14 then piece.seg ~= "head" and piece.seg ~= "tail" else piece.seg == "body"
				links[i].parts[j].Transparency = if not keep then 1 elseif piece.mat == "g" then 0 else 0.12
				links[i].base[j] = links[i].parts[j].Transparency
			end
		end
		local coil = r + 3.2 * size
		local function path(u: number): Vector3
			local a = u * math.pi * 3.7
			local rad = coil * (1 - 0.35 * math.clamp(u - 0.75, 0, 1))
			return G + F * math.cos(a) * rad + R * math.sin(a) * rad + UP * (u * (h + 11 * size) - 6 * size)
		end
		local cutsMade = 0
		Clock.run(1.05, function(a)
			local lead = Ease.both(a) * 1.28
			for i, l in links do
				local u = lead - (i - 1) * 0.021
				local p, q = path(u), path(u + 0.012)
				l.cf = CFrame.lookAt(p, q)
				l.scale = size * (if i == 1 then 0.95 elseif i == n then 1 else 1 - (i / n) ^ 3 * 0.55)
				l:apply()
			end
			c.shake = 0.12 * a
			-- Cuts begin to show before anyone could have made them.
			local want = math.floor(math.max(0, a - 0.35) / 0.65 * 13)
			while cutsMade < want do
				cutsMade += 1
				local d = CFrame.new(M + Vfx.dir() * r * 0.4) * CFrame.Angles(rnd:NextNumber(0, 6.28), rnd:NextNumber(0, 6.28), rnd:NextNumber(0, 6.28))
				Vfx.slash(d, rnd:NextNumber(0.8, 1.35) * (r + h * 0.25), 0.26, jade, if cutsMade % 3 == 0 then "slash" else "slashThin", 1.7)
				Stage.shake(0.35)
			end
		end)
		for _, l in links do
			Clock.go(0.3, function(k)
				l:fade(k)
			end, function()
				l:destroy()
			end)
		end
	end

	-- Sheathe. Only now does the world catch up.
	rig:pose(POSE.sheathe, 0.1)
	local wide = math.max(24, h * 1.65)
	Stage.look(to - F * 10 + R * 5.5 + UP * 2.2, G + UP * math.min(h * 0.45, 12), 58, 3)
	Clock.wait(0.12)
	impact(ctx, jade, mint)
	Stage.grade({ c = 0.12, s = 0.15, tint = Color3.fromRGB(226, 255, 240) }, 0.12)
	for i = 1, if ctx.full then 5 else 2 do
		Vfx.slash(cut * CFrame.Angles(0, 0, (i - 3) * 0.5) * CFrame.Angles(math.rad(90), 0, 0), (r + h * 0.4) * (1 + i * 0.12), 0.4, jade, "slash", 1.1)
	end
	Stage.dolly(to - F * 10 + R * 5.5 + UP * 2.2, to - F * 13 + R * 7 + UP * 3, G + UP * math.min(h * 0.45, 12), M, 0.8, 74, 60, Ease.out5)
	Clock.wait(if ctx.full then 0.62 else 0.34)
	wp.rush = 1
	ctx.stay = to
	local _ = wide
end

-- ============================================================ SUN SPEAR: "The Tenth Sun Falls"
local function sunSpear(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local sun, gold = Weapons.color.SunSpear, Color3.fromRGB(255, 240, 170)
	local ground = G + F * ctx.ahead
	local air = ground + UP * math.max(9, h * 0.62)
	rig:place(face(ground, G))
	local back = CFrame.lookAt(ground, ground + F)
	local extras = {}

	if ctx.full then
		-- A second sun rises behind the hunter.
		rig:pose(POSE.raise, 0.35, Ease.back)
		Stage.grade({ b = 0, c = 0.15, s = 0, tint = Color3.fromRGB(255, 196, 140) }, 0.35)
		Stage.dolly(ground - F * 7 + UP * 0.9 + R * 1.5, ground - F * 13 + UP * 1.4, ground + UP * 3.4, ground + UP * 6, 1.0, 58, 66, Ease.out)
		local disc = back * CFrame.new(0, 7, -9)
		Vfx.play("rays", 1.0, { color = sun, trans = 0.35 }, function(a)
			return disc * CFrame.Angles(0, 0, a * 0.9), V(30, 30, 1) * Ease.out5(math.min(1, a * 1.5)), 0.45 + 0.55 * math.max(0, a - 0.75) * 4
		end)
		Vfx.play("beam", 1.0, { color = gold }, function(a)
			local s = 7.5 * Ease.back(math.min(1, a * 2.2))
			return disc * CFrame.new(0, 0, -0.6) * CFrame.Angles(math.rad(90), 0, 0), V(s, 0.12, s), math.max(0, a - 0.8) * 5
		end)
		for i = 1, 2 do
			Vfx.play("circle", 1.0, { color = if i == 1 then sun else gold }, function(a)
				local s = (9 + i * 4) * Ease.out5(math.min(1, a * 2))
				return disc * CFrame.new(0, 0, 0.3 * i) * CFrame.Angles(math.rad(90), 0, 0) * CFrame.Angles(0, a * (if i == 1 then 2 else -1.4), 0), V(s, s, s), math.max(0.1, a - 0.75) * 3.6
			end)
		end
		Vfx.burst(ground + UP, "fire", 30, sun, 1.3)
		local w = Weapons.held(ctx.char)
		w.rush = 7
		Clock.wait(0.95)
		w.rush = 1
	else
		Stage.grade({ b = -0.05, c = 0.2, tint = Color3.fromRGB(255, 214, 170) }, 0.2)
	end

	-- Leap and coil, seen from over the shoulder.
	rig:pose(POSE.throwBack, 0.22)
	local eye = air + F * 8.5 + R * 4.5 + UP * 2.6
	Stage.shot(function(t)
		return CFrame.lookAt(eye + F * 1.5 * math.min(1, t * 2), M:Lerp(air, 0.35)), 64 - 10 * math.min(1, t * 2.4)
	end)
	Vfx.burst(ground + UP * 0.5, "dust", 16, Color3.fromRGB(255, 220, 170), 0.8)
	local leap = if ctx.full then 0.42 else 0.2
	Clock.run(leap, function(a)
		rig:place(face(ground:Lerp(air, Ease.out(a)), G))
	end)

	-- The throw: the spear becomes a phoenix, and the camera flies with it.
	rig:pose(POSE.throwOut, 0.07)
	Weapons.hide(ctx.char, true)
	local spear = Weapons.prop("SunSpear")
	table.insert(extras, spear)
	spear.scale = 0.72 * math.clamp(h / 12, 1, 2.4)
	spear.rush = 12
	local start, goal = air + UP * 2.6 - F * 2, M + F * r * 0.35
	local aim = CFrame.lookAt(start, goal)
	local bird = Mesh.puppet("SunBird", Vfx.bin)
	bird:light(sun, Enum.Material.Neon)
	for j in bird.parts do
		bird.base[j] = 0.15
	end
	local size = math.clamp(h / 11, 0.8, 2.4)
	Vfx.ring(aim * CFrame.new(0, 0, -2) * CFrame.Angles(math.rad(90), 0, 0), 1, 13, 0.35, gold)
	Stage.lines(1, gold)
	Snd.at("spear_swing", "whoosh", 0.6, 0.9)
	Stage.shake(0.4)
	local tail, stopTail = Vfx.stream(aim, "fire", 220, sun, 1.5 * size)
	local flight = if ctx.full then 0.5 else 0.24
	Stage.shot(function(t)
		local a = Ease.inn(math.clamp(t / flight, 0, 1))
		local p = start:Lerp(goal, a)
		local swing = aim * CFrame.new(5.5 * size - 2 * a, 2.4 * size, 9 * size)
		return CFrame.lookAt(p + swing.Position - aim.Position, p + aim.LookVector * 9), 92 + 16 * a
	end)
	Clock.run(flight, function(a)
		local p = start:Lerp(goal, Ease.inn(a))
		local cf = CFrame.lookAt(p, p + aim.LookVector)
		spear.cf = cf * CFrame.Angles(math.rad(-90), 0, 0) * CFrame.new(0, -4, 0) * CFrame.Angles(0, a * 16, 0)
		bird.cf = cf * CFrame.new(0, -0.2, 1)
		bird.scale = size * Ease.out5(math.min(1, a * 3))
		local flap = math.sin(a * 13) * 38
		bird.pose.wingL, bird.pose.wingR = CFrame.Angles(0, 0, math.rad(-flap)), CFrame.Angles(0, 0, math.rad(flap))
		bird:apply()
		tail.CFrame = cf
	end)
	stopTail()
	bird:destroy()
	Stage.lines(0)

	-- Pinned. One held breath with the spear buried in it.
	local far = math.max(24, h * 1.35)
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(26), 0, 0)
	end
	c.lift = h * 0.05
	Vfx.star(goal, 9 * size, 0.25, WHITE, 8)
	Stage.shake(0.75)
	Clock.freeze(0.07)
	local low = G + F * far * 0.62 + R * far * 0.62 + UP * 1.6
	Stage.dolly(low, low - (low - M).Unit * far * 0.1, M, M + UP * h * 0.2, 0.7, 60, 54, Ease.linear, 5)
	Stage.grade({ b = -0.05, c = 0.25, s = -0.25, tint = Color3.fromRGB(255, 190, 130) }, 0.08)
	Vfx.play("circle", 0.8, { color = sun }, function(a)
		local s = (r + 7) * Ease.back(math.min(1, a * 3))
		return CFrame.new(G + UP * 0.15) * CFrame.Angles(0, a * 3, 0), V(s, s, s), math.max(0, a - 0.8) * 5
	end)
	Vfx.play("beam", if ctx.full then 0.5 else 0.2, { color = WHITE }, function(a)
		return CFrame.new(G), V(0.16 + a * 0.3, 300, 0.16 + a * 0.3), 0.1
	end)
	c.shake = 0.14
	Clock.wait(if ctx.full then 0.46 else 0.18)

	-- The sun comes down.
	spear.model.Parent = nil
	local wide = G + F * far * 0.95 + R * far * 0.8 + UP * h * 0.35
	Stage.dolly(wide, wide + (wide - G).Unit * 5, M + UP * h * 0.25, M + UP * h * 0.5, 0.9, 78, 66, Ease.out5)
	for i, w in { 1, 0.62 } do
		Vfx.play("beam", 0.85, { color = if i == 1 then sun else WHITE }, function(a)
			local s = (r + 3) * w * (if a < 0.12 then Ease.out(a / 0.12) else 1 - Ease.inn((a - 0.12) / 0.88))
			return CFrame.new(G - UP * 4), V(s, 420, s), if i == 1 then 0.35 + 0.4 * a else 0
		end)
	end
	impact(ctx, sun, gold)
	Stage.grade({ b = 0.05, c = 0.15, s = 0.2, tint = Color3.fromRGB(255, 232, 200) }, 0.15)
	for i = 1, if ctx.full then 4 else 2 do
		Clock.later(i * 0.07, function()
			Vfx.ring(CFrame.new(G + UP * h * 0.28 * i), r + 2, r + 12 + h * 0.3, 0.5, if i % 2 == 0 then gold else sun)
		end)
	end
	local embers, stop = Vfx.stream(CFrame.new(M), "fire", 120, sun, 1.2 * size ^ 0.5, V(r * 2, h, r * 2))
	Clock.wait(if ctx.full then 0.75 else 0.4)
	stop()
	embers.Name = "done"

	-- It spins home, and he lands.
	spear.model.Parent = workspace
	local p0 = M + UP * h * 0.5
	rig:pose(POSE.hero, 0.25)
	Clock.run(if ctx.full then 0.34 else 0.2, function(a)
		rig:place(face(air:Lerp(ground, Ease.inn(a)), G))
		local handCf = Weapons.handCFrame(ctx.char) or CFrame.new(ground)
		spear.cf = CFrame.new(p0:Lerp(handCf.Position, Ease.both(a)) + UP * math.sin(a * math.pi) * 6) * CFrame.Angles(a * 22, 0, 0)
		spear.scale = spear.scale + (0.72 - spear.scale) * a
	end)
	Vfx.burst(ground + UP * 0.4, "dust", 14, Color3.fromRGB(255, 226, 190), 0.6)
	for _, e in extras do
		Weapons.drop(e)
	end
	Weapons.hide(ctx.char, false)
	ctx.stay = ground
end

-- ============================================================ THUNDER HAMMER: "Heaven's Drum"
local function thunderHammer(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local bolt, pale = Weapons.color.ThunderHammer, Color3.fromRGB(214, 244, 255)
	local ground = G + F * ctx.ahead
	local top = G + F * (r * 0.5) + UP * (h + math.max(34, h * 0.9))
	local land = G + F * (r * 0.35 + 3)
	rig:place(face(ground, G))
	rig:pose(POSE.crouch, 0.16)
	Stage.grade({ b = -0.02, c = 0.2, s = -0.1, tint = Color3.fromRGB(176, 200, 255) }, 0.2)
	local wp = Weapons.held(ctx.char)

	if ctx.full then
		-- The drums start to turn and the ground lets go of its stones.
		wp.rush = 10
		Stage.dolly(ground - F * 6 + R * 3 + UP * 0.8, ground - F * 8.5 + R * 1.5 + UP * 1.1, ground + UP * 2.2, ground + UP * 3, 0.8, 48, 58, Ease.out, -7)
		for i = 1, 9 do
			local a = i / 9 * 6.28
			local at = ground + V(math.cos(a), 0, math.sin(a)) * rnd:NextNumber(3, 8)
			local s, sp = rnd:NextNumber(0.4, 1.1), rnd:NextNumber(3, 9)
			Vfx.play(if i % 2 == 0 then "rockA" else "rockB", 0.95, nil, function(k)
				return CFrame.new(at + UP * sp * k ^ 1.6) * CFrame.Angles(k * sp * 0.4, k * 3, 0), s
			end)
		end
		for i = 1, 6 do
			Clock.later(i * 0.11, function()
				local p = ground + UP * rnd:NextNumber(1, 5) + Vfx.dir() * 1.5
				Vfx.bolt(p, p + Vfx.dir() * rnd:NextNumber(4, 9), 0.12, bolt, 0.12, 1)
				Stage.shake(0.22)
			end)
		end
		Clock.wait(0.74)
	else
		Stage.look(ground - F * 5 + R * 7 + UP * 1.4, ground + UP * 4, 62)
		Clock.wait(0.16)
	end

	-- Gone: the camera can barely keep up with the jump.
	rig:pose(POSE.overhead, 0.2)
	Vfx.burst(ground + UP * 0.5, "dust", 30, Color3.fromRGB(180, 190, 225), 1)
	Vfx.ring(CFrame.new(ground + UP * 0.3), 1, 17, 0.4, pale, "wave", 4)
	Stage.shake(0.6)
	Stage.lines(0.9, pale)
	Snd.at("hammer_swing", "whoosh", 0.6, 0.9)
	local up = if ctx.full then 0.34 else 0.2
	local base = ground - F * 7 + R * 9 + UP * 2
	Stage.shot(function(t)
		local a = Ease.out(math.clamp(t / up, 0, 1))
		return CFrame.lookAt(base:Lerp(top + F * 9 + R * 7 - UP * 3, a), ground:Lerp(top, a) + UP * 2), 84
	end)
	Clock.run(up, function(a)
		rig:place(face(ground:Lerp(top, Ease.out(a)), G - F * 0.01))
	end)
	Stage.lines(0)

	-- Hanging in the storm. The hammer drinks the lightning and swells.
	Weapons.hide(ctx.char, true)
	local ham = Weapons.prop("ThunderHammer")
	ham.scale = 0.72
	local big = math.max(2.6, (r * 2 + 4) / 4.6)
	local function hold(tilt: number): CFrame
		return CFrame.lookAt(top + UP * 4.6, top + UP * 4.6 - F) * CFrame.Angles(math.rad(tilt), 0, 0)
	end
	local hang = if ctx.full then 0.95 else 0.26
	if ctx.full then
		for i = 1, 14 do
			local a = i / 14 * 6.28
			local rad = rnd:NextNumber(20, 34)
			local at = top + V(math.cos(a) * rad, rnd:NextNumber(4, 15), math.sin(a) * rad)
			local s = rnd:NextNumber(7, 13)
			Vfx.play("cloud", 2.1, nil, function(k)
				return CFrame.new(at) * CFrame.Angles(0, a + k * 0.5, 0), s * math.min(1, k * 7) * math.min(1, (1 - k) * 6)
			end)
		end
		Stage.shot(function(t)
			local a = -0.7 + t * 0.75
			return CFrame.lookAt(top + V(math.cos(a), 0, 0) * 0 + (R * math.cos(a) - F * math.sin(a) * 0.8) * 15 - UP * 4.5, top + UP * 5), 74
		end)
	end
	local lastHit = 0
	Clock.run(hang, function(a)
		ham.rush = 6 + 26 * a
		ham.scale = 0.72 + (big - 0.72) * Ease.both(a)
		ham.cf = hold(26 + 34 * a)
		if ctx.full and a - lastHit > 0.16 then
			lastHit = a
			local head = (ham.cf * CFrame.new(0, 5 * ham.scale, 0)).Position
			Vfx.bolt(head + V(rnd:NextNumber(-22, 22), 34, rnd:NextNumber(-22, 22)), head, 0.4, bolt, 0.18, 4)
			Vfx.star(head, 9 * ham.scale ^ 0.6, 0.2, WHITE, 8)
			Vfx.light(head, bolt, 60, 5, 0.2)
			Stage.shake(0.5)
		end
	end)

	-- The fall: straight down behind the hammer, then one cut to the ground, looking up at what is coming.
	rig:pose(POSE.slam, 0.12, Ease.inn)
	Stage.lines(1, pale)
	Snd.at("hammer_fall", "whoosh", 0.6, 0.9)
	local fall = if ctx.full then 0.4 else 0.2
	Stage.shot(function(t)
		local a = Ease.inn(math.clamp(t / fall, 0, 1))
		if ctx.full and t > fall * 0.62 then
			return CFrame.lookAt(G - F * (r + 9) + R * (r + 5) + UP * 1.2, G + UP * (h + 14)) * CFrame.Angles(0, 0, math.rad(8)), 98
		end
		local p = top:Lerp(land, a)
		return CFrame.lookAt(p + UP * 17 * big ^ 0.5 + F * 9, G), 92
	end)
	local strikeAt = land + UP * math.min(h * 0.15, 3)
	Clock.run(fall, function(a)
		local e = Ease.inn(a)
		local p = top:Lerp(land, e)
		rig:place(face(p, G))
		local pivot = CFrame.lookAt(p + UP * (4 * (1 - e) + 2.4), p + UP * (4 * (1 - e) + 2.4) - F)
		ham.cf = pivot * CFrame.Angles(math.rad(60 - 150 * e), 0, 0)
	end)
	Stage.lines(0)
	c.squash = V(1.5, 0.14, 1.5)

	local far = math.max(26, h * 1.35)
	local eye = G + F * far * 0.8 + R * far * 0.8 + UP * math.max(6, h * 0.3)
	Stage.dolly(eye, eye + (eye - G).Unit * 5, G + UP * h * 0.25, G + UP * h * 0.3, 0.9, 80, 64, Ease.out5)
	for i = 1, if ctx.full then 7 else 3 do
		local a = i / 7 * 6.28
		local foot = G + V(math.cos(a), 0, math.sin(a)) * rnd:NextNumber(r, r + 13)
		Vfx.bolt(foot + V(rnd:NextNumber(-12, 12), 90, rnd:NextNumber(-12, 12)), foot, if i == 1 then 0.9 else 0.45, bolt, 0.42, 5)
	end
	impact(ctx, bolt, pale)
	Stage.grade({ c = 0.18, s = 0.05, tint = Color3.fromRGB(216, 230, 255) }, 0.2)
	Vfx.fangs(G, r + 4, if ctx.full then 16 else 9, math.clamp(h * 0.28, 2.6, 9), 1.15)
	if ctx.full then
		Vfx.fangs(G, r + 11, 20, math.clamp(h * 0.18, 1.8, 6), 1.0)
		Clock.later(0.09, function()
			Vfx.ring(CFrame.new(G + UP * 0.3), 4, far * 1.3, 0.7, pale, "ringFat", 1)
		end)
	end
	Vfx.shards(G + UP, { shape = "rockA", count = if ctx.full then 26 else 12, color = WHITE, speed = 44, up = 46, gravity = 95, size = math.clamp(h * 0.06, 0.6, 1.8), life = 1.3, material = Enum.Material.Slate, floor = 0.2 })
	Clock.wait(if ctx.full then 0.6 else 0.3)

	-- Hammer back on the shoulder, still smoking.
	rig:pose(POSE.hero, 0.25)
	local s0, cf0 = ham.scale, ham.cf
	Clock.run(0.22, function(a)
		ham.scale = s0 + (0.72 - s0) * Ease.both(a)
		ham.cf = cf0:Lerp(Weapons.handCFrame(ctx.char) or cf0, Ease.both(a))
	end)
	Weapons.drop(ham)
	Weapons.hide(ctx.char, false)
	wp.rush = 1
	ctx.stay = land + F * 5
	local _ = strikeAt
end

-- ============================================================ RUYI JINGU BANG: "Pillar That Pins the Sea"
local function jinguBang(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local gold, cream = Weapons.color.JinguBang, Color3.fromRGB(255, 246, 205)
	local red = Color3.fromRGB(255, 70, 50)
	local ground = G + F * ctx.ahead
	rig:place(face(ground, G))
	Weapons.hide(ctx.char, true)
	local staff = Weapons.prop("JinguBang")
	staff.scale = 0.72
	local hub = ground + UP * 3.1 - F * 2.1
	local tA = Vfx.trail(staff.parts[1], V(0, 3.1, 0), V(0, 4.4, 0), gold, 0.16)
	local tB = Vfx.trail(staff.parts[1], V(0, -3.1, 0), V(0, -4.4, 0), red, 0.16)
	Stage.grade({ b = -0.05, c = 0.22, s = 0.1, tint = Color3.fromRGB(255, 230, 190) }, 0.25)

	-- The flourish: staff spinning so fast it draws gold wheels in the air.
	rig:pose(POSE.spinA, 0.12)
	local spin = if ctx.full then 0.95 else 0.22
	if ctx.full then
		Stage.shot(function(t)
			local a = 0.55 - t * 0.85
			return CFrame.lookAt(ground + UP * (1.2 + t * 1.4) + (-F * math.cos(a) + R * math.sin(a)) * (9.5 - t * 1.2), hub + UP * 0.3), 60
		end)
		for i = 0, 2 do
			Clock.later(0.1 + i * 0.27, function()
				Vfx.ring(CFrame.lookAt(hub, hub - F) * CFrame.Angles(math.rad(90), 0, 0), 2, 7 + i * 2.4, 0.4, if i == 1 then red else gold)
				Vfx.ring(CFrame.new(ground + UP * 0.2), 1, 9 + i * 4, 0.45, cream, "wave", 2)
				Vfx.burst(ground + UP * 0.3, "dust", 8, Color3.fromRGB(255, 232, 196), 0.6)
				Stage.shake(0.3 + i * 0.1)
			end)
		end
	else
		Stage.look(ground + F * 9 + R * 6 + UP * 3, M, 62)
	end
	Clock.run(spin, function(a)
		local turn = a * a * 9 + a * 13
		staff.cf = CFrame.lookAt(hub, hub - F) * CFrame.Angles(0, math.sin(a * 7) * 0.5, turn)
	end)

	-- Thrown to heaven. "Grow." Three beats, each one bigger than the frame can hold.
	rig:pose(POSE.command, 0.12, Ease.back)
	tA.Enabled, tB.Enabled = false, false
	local need = math.max(h * 2.3, 40)
	local full = need / 12.6
	local hover = G + UP * (h + need * 0.5 + math.max(9, h * 0.3))
	local toss = if ctx.full then 0.32 else 0.16
	Stage.shot(function(t)
		local a = Ease.out(math.clamp(t / toss, 0, 1))
		return CFrame.lookAt(ground + F * 5 + R * 4 + UP * 1.1, hub:Lerp(hover, a)), 66 + 14 * a
	end)
	Clock.run(toss, function(a)
		staff.cf = CFrame.new(hub:Lerp(hover, Ease.out(a))) * CFrame.Angles(a * 14, 0, 0)
	end)
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(42), 0, 0)
	end
	local far = math.max(34, h * 1.45)
	local beats = if ctx.full then 3 else 1
	for i = 1, beats do
		local s0, s1 = staff.scale, 0.72 + (full - 0.72) * (i / beats) ^ 1.5
		local k = i / beats
		if ctx.full then
			local eye = G + F * far * (0.42 + 0.17 * i) + R * far * (0.2 * i) + UP * (1.5 + i)
			Stage.look(eye, G + UP * (h + need * 0.5) * (0.62 + 0.1 * i), 62 + i * 7, (if i % 2 == 0 then 6 else -6))
		else
			Stage.look(G + F * far * 0.8 + R * far * 0.7 + UP * 3, G + UP * (h * 0.9), 82, -5)
		end
		Stage.shake(0.35 + 0.25 * k)
		Stage.punch(-10)
		Vfx.ring(CFrame.new(hover), need * 0.1, need * (0.35 + 0.3 * k), 0.4, if i == 2 then red else gold, "ringFat", 2)
		Vfx.star(hover, need * 0.35 * k, 0.3, cream, 8)
		if ctx.full then
			for j = 1, 4 do
				local at = hover + V(rnd:NextNumber(-1, 1), rnd:NextNumber(-0.5, 0.5), rnd:NextNumber(-1, 1)) * need * 0.55
				Vfx.play("cloud", 1.8, { color = Color3.fromRGB(255, 226, 150) }, function(a)
					return CFrame.new(at) * CFrame.Angles(0, j + a * 0.3, 0), need * 0.13 * math.min(1, a * 6) * math.min(1, (1 - a) * 6)
				end)
			end
		end
		Clock.run(if ctx.full then 0.3 else 0.22, function(a)
			staff.scale = s0 + (s1 - s0) * Ease.elastic(a)
			local girth = 1 + 1.3 * (i - 1 + Ease.out(a)) / beats
			staff.stretch = V(girth, 1, girth)
			staff.cf = CFrame.new(hover) * CFrame.lookAt(Vector3.zero, -F).Rotation * CFrame.Angles(0, 0, math.rad(58 - 10 * i)) * CFrame.Angles(0, a * 1.2 + i, 0)
		end)
	end

	-- One look between hunter and prey, then a single finger points down.
	if ctx.full then
		Stage.look(ground - F * 5.6 - R * 5.2 + UP * 1.9, ground + UP * 3.6 - F * 0.8, 46, 5)
		Stage.grade({ b = -0.02, c = 0.22, s = -0.15, tint = Color3.fromRGB(255, 226, 180) }, 0.05)
		Clock.wait(0.24)
	end
	rig:pose(POSE.commandDown, 0.07)
	Clock.wait(if ctx.full then 0.16 else 0.06)
	local low = G + F * far * 0.72 + R * far * 0.55 + UP * 1.6
	Stage.look(low, G + UP * h * 0.75, 84, -4)
	Stage.lines(1, cream)
	Snd.at("staff_swing", "whoosh", 0.6, 0.9)
	local rest = G + UP * (need * 0.5 - 0.5)
	Clock.run(if ctx.full then 0.17 else 0.12, function(a)
		local e = Ease.inn(a)
		staff.cf = CFrame.new(hover:Lerp(rest, e)) * CFrame.Angles(0, 3 + a, 0)
		local gap = hover:Lerp(rest, e).Y - need * 0.5 - G.Y
		c.squash = V(1 + 0.9 * math.clamp(1 - gap / h, 0, 1), math.clamp(gap / h, 0.05, 1), 1 + 0.9 * math.clamp(1 - gap / h, 0, 1))
	end)
	Stage.lines(0)
	impact(ctx, gold, red)
	Stage.grade({ c = 0.14, s = 0.2, tint = Color3.fromRGB(255, 242, 214) }, 0.2)
	local eye = G + F * far * 0.95 + R * far * 0.8 + UP * h * 0.5
	Stage.dolly(low, eye, G + UP * h * 0.6, G + UP * need * 0.42, 0.9, 88, 66, Ease.out5)
	for i = 1, if ctx.full then 4 else 2 do
		Clock.later((i - 1) * 0.08, function()
			Vfx.ring(CFrame.new(G + UP * 0.3), r, far * (0.6 + 0.35 * i), 0.7, if i % 2 == 0 then red else gold, if i % 2 == 0 then "ringFat" else "wave", if i % 2 == 0 then 1 else 7)
		end)
	end
	Vfx.fangs(G, r + 5, if ctx.full then 14 else 8, math.clamp(h * 0.2, 2, 7), 1.1)
	Vfx.shards(G + UP, { shape = "rockB", count = if ctx.full then 24 else 10, color = WHITE, speed = 52, up = 34, gravity = 90, size = math.clamp(h * 0.06, 0.6, 1.8), life = 1.2, material = Enum.Material.Slate, floor = 0.2 })
	Vfx.burst(G + UP, "dust", 40, Color3.fromRGB(255, 234, 200), 1.7)
	Clock.wait(if ctx.full then 0.7 else 0.32)

	-- As you wish: tower back to staff.
	rig:pose(POSE.hero, 0.22)
	local s0, p0 = staff.scale, staff.cf
	Clock.run(0.3, function(a)
		local e = Ease.both(a)
		local target = Weapons.handCFrame(ctx.char) or p0
		staff.scale = s0 + (0.72 - s0) * Ease.out(a)
		staff.stretch = Vector3.one:Lerp(V(2.3, 1, 2.3), 1 - Ease.out(a))
		staff.cf = CFrame.new(p0.Position:Lerp(target.Position, e) + UP * math.sin(a * math.pi) * 5) * (CFrame.Angles(e * 18.85, 0, 0):Lerp(target.Rotation, a))
	end)
	Weapons.drop(staff)
	Weapons.hide(ctx.char, false)
	Vfx.star(ground + UP * 3, 4, 0.25, cream)
	ctx.stay = ground
end

-- ============================================================ STORM RING: "Eye of the Storm"
-- Puts the middle of the ring at `at`; turn says how its axis (x) lies.
local function ringAt(ring, at: Vector3, turn: CFrame)
	ring.cf = CFrame.new(at) * turn * CFrame.new(0, -4.6 * ring.scale, 0)
end
local FLAT = CFrame.Angles(0, 0, math.rad(90))

local function stormRing(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local turq, sand = Weapons.color.StormRing, Color3.fromRGB(255, 214, 140)
	local ground = G + F * ctx.ahead
	rig:place(face(ground, G))
	Weapons.hide(ctx.char, true)
	local ring = Weapons.prop("StormRing")
	ring.scale, ring.rush = 0.72, 8
	local over = ground + UP * 9.5
	Stage.grade({ b = -0.02, c = 0.2, s = 0, tint = Color3.fromRGB(255, 226, 180) }, 0.25)

	-- It lifts out of the hand and the sand begins to follow it round.
	rig:pose(POSE.raise, 0.2, Ease.back)
	local rise = if ctx.full then 0.85 else 0.2
	if ctx.full then
		Stage.dolly(ground - F * 6 + R * 5 + UP * 0.9, ground - F * 9 + R * 3 + UP * 1.4, ground + UP * 4, over - UP * 1.5, rise, 52, 64, Ease.out, 6)
		for i = 1, 3 do
			Clock.later(i * 0.2, function()
				Vfx.ring(CFrame.new(ground + UP * 0.3), 9 + i * 2, 2, 0.5, if i == 2 then turq else sand, "wave", 3)
				Vfx.burst(ground + UP * 0.4, "dust", 10, sand, 0.7)
				Stage.shake(0.2 + 0.08 * i)
			end)
		end
	else
		Stage.look(ground + F * 8 + R * 7 + UP * 3, M:Lerp(over, 0.4), 62)
	end
	Clock.run(rise, function(a)
		local e = Ease.both(a)
		ring.scale = 0.72 + 0.5 * e
		ring.rush = 8 + 26 * a
		ringAt(ring, (ground + UP * 3.4):Lerp(over, e), CFrame.lookAt(Vector3.zero, -F) * CFrame.identity:Lerp(FLAT, e))
	end)

	-- Thrown flat, it circles the prey and drags a sandstorm up around it.
	rig:pose(POSE.throwOut, 0.08)
	Snd.at("ring_swing", "whoosh", 0.6, 0.9)
	Stage.shake(0.45)
	local far = math.max(38, h * 1.35)
	local size = math.clamp((r + 6) / 6, 1.4, 5)
	local reach = r + 3.4 * size
	local turns = if ctx.full then 2.6 else 0.9
	local storm = if ctx.full then 1.35 else 0.4
	local base = math.atan2((ground - G):Dot(R), (ground - G):Dot(F))
	Stage.shot(function(t)
		local a = 0.85 - t * 0.55
		return CFrame.lookAt(G + (F * math.cos(a) + R * math.sin(a)) * far + UP * (h * 0.25 + 2 + t * h * 0.18), G + UP * h * (0.42 + 0.1 * t)), 72
	end)
	local trail = Vfx.trail(ring.parts[1], V(0, 0, -1.4), V(0, 0, 1.4), turq, 0.28)
	local dust, stopDust = Vfx.stream(CFrame.new(G + UP * 2), "dust", if ctx.full then 70 else 30, sand, 1 + r * 0.08, V(r * 2.4, 2, r * 2.4))
	local wallsMade = 0
	Clock.run(storm, function(a)
		local e = Ease.both(a)
		local angle = base + turns * math.pi * 2 * e
		local at = G + (F * math.cos(angle) + R * math.sin(angle)) * reach + UP * (h * 0.12 + h * 0.75 * e + 2)
		if a < 0.18 then
			at = over:Lerp(at, Ease.both(a / 0.18))
		end
		ring.scale = 1.2 + (size - 1.2) * math.min(1, a * 3)
		ring.rush = 40
		ringAt(ring, at, CFrame.lookAt(Vector3.zero, G * V(1, 0, 1) - at * V(1, 0, 1)) * CFrame.Angles(math.rad(18), 0, 0) * FLAT)
		c.lift = h * 0.1 * e
		c.shake = 0.1 * a
		local want = math.floor(a * (if ctx.full then 9 else 3))
		while wallsMade < want do
			wallsMade += 1
			local y = h * (0.1 + 0.95 * (wallsMade / (if ctx.full then 9 else 3)))
			Vfx.play("wave", 0.8, { color = if wallsMade % 3 == 0 then turq else sand }, function(k)
				local s = (r + 5) * (1.25 - 0.3 * k) + y * 0.12
				return CFrame.new(G + UP * y) * CFrame.Angles(0, k * 6 + wallsMade, 0), V(s, 3 + h * 0.06, s), 0.72 + 0.28 * k ^ 1.5
			end)
			Stage.shake(0.3)
		end
	end)
	trail.Enabled = false

	-- The eye: every sound stops. Far above, the ring lies flat, wide enough to swallow the whole creature.
	Stage.grade({ b = -0.04, c = 0.3, s = -0.6, tint = Color3.fromRGB(200, 250, 240) }, 0.06)
	stopDust()
	dust.Name = "done"
	c.still = true
	local wide = (r + 5) / 2.4
	local high = G + UP * (h * 1.35 + 14)
	ring.scale = wide
	ring.rush = 2
	ringAt(ring, high, FLAT)
	if ctx.full then
		Stage.look(G + F * (r + 9) + R * (r + 4) + UP * 1.4, high - UP * h * 0.35, 84, -5)
		Vfx.play("beam", 0.62, { color = turq }, function(a)
			local s = 0.3 + 1.6 * Ease.out5(a)
			return CFrame.new(G), V(s, h * 1.35 + 14, s), 0.25 + 0.5 * a
		end)
		Vfx.play("circle", 0.62, { color = turq }, function(a)
			local s = (r + 6) * Ease.back(math.min(1, a * 2.4))
			return CFrame.new(G + UP * 0.15) * CFrame.Angles(0, a * 2, 0), V(s, s, s), math.max(0.05, a - 0.75) * 4
		end)
		local eye = high - UP * 1.2
		Clock.later(0.2, function()
			Vfx.star(eye, 14 + r, 0.35, WHITE, 8)
		end)
	end
	Clock.run(if ctx.full then 0.6 else 0.18, function(a)
		ringAt(ring, high + UP * 1.5 * a, FLAT * CFrame.Angles(a * 1.2, 0, 0))
	end)

	-- It drops, and closes.
	Stage.lines(0.9, turq)
	Snd.at("ring_close", "whoosh", 0.5, 1)
	local waist = G + UP * h * 0.42
	local eye = G + F * far * 0.78 + R * far * 0.7 + UP * math.max(3, h * 0.24)
	Stage.look(eye, G + UP * h * 0.5, 80, 4)
	ring.rush = 60
	Clock.run(if ctx.full then 0.15 else 0.1, function(a)
		ringAt(ring, high:Lerp(waist, Ease.inn(a)), FLAT)
	end)
	Clock.run(0.07, function(a)
		ring.scale = wide * (1 - 0.72 * a)
		ringAt(ring, waist, FLAT)
	end)
	Stage.lines(0)
	impact(ctx, turq, sand)
	Stage.grade({ c = 0.14, s = 0.15, tint = Color3.fromRGB(255, 240, 210) }, 0.2)
	Stage.dolly(eye, eye + (eye - G).Unit * 6, waist, M + UP * h * 0.1, 0.8, 84, 64, Ease.out5)
	for i = 1, if ctx.full then 4 else 2 do
		Clock.later((i - 1) * 0.06, function()
			Vfx.ring(CFrame.new(waist) * CFrame.Angles(math.rad(6 * (i - 2)), 0, 0), 2, far * (0.3 + 0.13 * i), 0.55, if i % 2 == 0 then sand else turq, if i % 2 == 0 then "ringFat" else "ring", 1)
		end)
	end
	Vfx.shards(waist, { shape = "rockA", count = if ctx.full then 26 else 10, color = sand, speed = 60, up = 20, gravity = 70, size = math.clamp(h * 0.05, 0.5, 1.7), life = 1.2, material = Enum.Material.Sandstone, floor = 0.2 })
	Vfx.burst(G + UP, "dust", 40, sand, 1.8)
	Clock.wait(if ctx.full then 0.6 else 0.3)

	-- It comes home like a boomerang.
	rig:pose(POSE.raise, 0.18)
	local s0 = ring.scale
	Clock.run(if ctx.full then 0.36 else 0.22, function(a)
		local e = Ease.both(a)
		local hand = Weapons.handCFrame(ctx.char) or CFrame.new(ground)
		ring.scale = s0 + (0.72 - s0) * Ease.out(a)
		ring.rush = 60 - 55 * a
		local home = hand * CFrame.new(0, 4.6 * ring.scale, 0)
		ringAt(ring, waist:Lerp(home.Position, e) + R * math.sin(a * math.pi) * 9 + UP * math.sin(a * math.pi) * 3, FLAT:Lerp(hand.Rotation, e))
	end)
	Weapons.drop(ring)
	Weapons.hide(ctx.char, false)
	rig:pose(POSE.hero, 0.2)
	Vfx.star(ground + UP * 4, 4, 0.25, turq)
	ctx.stay = ground
end

-- ============================================================ DRAGON SCYTHE: "Harvest of the Crater"
local function dragonScythe(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local lava, hot = Weapons.color.DragonScythe, Color3.fromRGB(255, 226, 120)
	local ground = G + F * ctx.ahead
	local wp = Weapons.held(ctx.char)
	rig:place(face(ground, G))
	Stage.grade({ b = -0.04, c = 0.22, s = 0.05, tint = Color3.fromRGB(255, 190, 160) }, 0.25)

	-- Quiet: low, the blade behind him, the ground under it starting to glow.
	rig:pose(POSE.iai, if ctx.full then 0.3 else 0.12)
	if ctx.full then
		wp.rush = 5
		Stage.dolly(ground - F * 7.5 + R * 4 + UP * 0.8, ground - F * 6 + R * 6 + UP * 1.6, ground + UP * 2.4, ground + UP * 3.2, 0.9, 50, 42, Ease.out, -7)
		local embers, stop = Vfx.stream(CFrame.new(ground + UP * 0.6), "fire", 70, lava, 0.7, V(22, 1, 22))
		Vfx.play("circle", 0.95, { color = lava }, function(a)
			return CFrame.new(ground + UP * 0.12) * CFrame.Angles(0, -a * 1.8, 0), 8.5 * Ease.out5(math.min(1, a * 2)), math.max(0.05, (a - 0.75) * 4)
		end)
		Clock.wait(0.78)
		stop()
		embers.Name = "done"
	else
		Stage.look(ground + F * 7 + R * 8 + UP * 2.6, M, 60)
		Clock.wait(0.12)
	end

	-- Gone in a gust of embers, and up in front of a burning moon.
	local up = ground - F * 2 + UP * math.max(h * 0.75, 11)
	afterimage(ctx, face(ground, G), lava, 0.3)
	Vfx.burst(ground + UP * 2, "fire", 34, lava, 1.3)
	Snd.at("scythe_swing", "whoosh", 0.6, 0.9)
	rig:pose(POSE.throwBack, 0.1)
	rig:place(face(up, G))
	Weapons.hide(ctx.char, true)
	local scythe = Weapons.prop("DragonScythe")
	local grown = math.clamp((up - M).Magnitude / 7.4, 1.5, 6)
	scythe.scale = 0.72
	-- the shaft points along `out`, the cutting edge leads along `way`
	local function swing(hub: Vector3, out: Vector3, way: Vector3)
		scythe.cf = CFrame.fromMatrix(hub, out:Cross(-way), out, -way)
	end
	local line = (M - up).Unit
	local across = line:Cross(UP).Unit
	if across:Dot(R) < 0 then
		across = -across
	end
	-- degrees round from the line to the prey; the sweep runs from one side to the other
	local function sweep(deg: number)
		local a = math.rad(deg)
		local out = line * math.cos(a) + across * math.sin(a)
		swing(up, out, line * -math.sin(a) + across * math.cos(a))
	end
	if ctx.full then
		local moon = CFrame.lookAt(up + F * 26 + UP * 10, up)
		-- between hunter and prey, so it must not back into the prey
		local from = up - F * 9 - UP * 3 + R * 2
		Stage.dolly(from, from - F * 3, up + UP * 3, up + UP * 4.5, 1.0, 82, 92, Ease.out, 5)
		Vfx.play("beam", 1.0, { color = lava }, function(a)
			local s = 15 * Ease.back(math.min(1, a * 2.4))
			return moon * CFrame.Angles(math.rad(90), 0, 0), V(s, 0.15, s), math.max(0, a - 0.85) * 6
		end)
		Vfx.play("rays", 1.0, { color = hot, trans = 0.4 }, function(a)
			return moon * CFrame.new(0, 0, 1.2) * CFrame.Angles(0, 0, a * 0.7), V(44, 44, 1) * Ease.out5(math.min(1, a * 1.6)), 0.5 + 0.5 * math.max(0, a - 0.8) * 5
		end)
		Clock.run(0.92, function(a)
			-- flat across the moon, so its outline is the whole picture
			scythe.scale = 0.72 + 0.4 * Ease.elastic(math.max(0, a - 0.2) / 0.8)
			scythe.cf = CFrame.lookAt(up + UP * 0.5, up + UP * 0.5 + across) * CFrame.Angles(math.rad(24 - 16 * Ease.out(a)), 0, 0)
			rig:place(face(up + UP * math.sin(a * 3) * 0.6, G))
			if a > 0.3 and a < 0.34 then
				Stage.shake(0.5)
			end
		end)
	else
		Stage.look(up + F * 9 + R * 8 + UP * 2, M:Lerp(up, 0.4), 68)
		Clock.run(0.18, function(a)
			scythe.scale = 0.72 + (grown - 0.72) * Ease.out(a)
			sweep(-140)
		end)
	end

	-- One harvest. The eye keeps only the crescent.
	rig:pose(POSE.cutThrough, 0.07)
	Snd.at("scythe_harvest", "whoosh", 0.45, 1)
	local far = math.max(38, h * 1.35)
	local side = G + R * far * 0.8 + F * far * 0.4 + UP * h * 0.5
	Stage.look(side, M, 74, 7)
	Stage.lines(1, hot)
	local tip = Vfx.trail(scythe.parts[1], V(0, 0, -3), V(0, 0, 3), lava, 0.2)
	Clock.run(if ctx.full then 0.2 else 0.1, function(a)
		scythe.scale = grown
		sweep(-130 + 250 * Ease.inn(a))
	end)
	tip.Enabled = false
	local plane = CFrame.fromMatrix(up, across, line:Cross(across) * -1, -line)
	for i = 1, if ctx.full then 3 else 1 do
		Vfx.slash(plane * CFrame.new(0, (i - 2) * 1.4, 0), (up - M).Magnitude * (1.05 + i * 0.14), 0.2 + i * 0.05, if i == 2 then hot else lava, "slash", 2.4)
	end
	Stage.shake(0.6)
	Stage.lines(0)
	c.still = true

	-- Silence. He lands with his back to it; a red line opens slowly.
	Stage.grade({ b = -0.06, c = 0.32, s = -0.7, tint = Color3.fromRGB(255, 206, 190) }, 0.05)
	scythe.model.Parent = nil
	Weapons.hide(ctx.char, false)
	wp = Weapons.held(ctx.char)
	rig:place(CFrame.lookAt(ground, ground + F))
	rig:pose(POSE.sheathe, 0.08)
	local near = ground + F * 9 + R * 4.4 + UP * 1.7
	Stage.dolly(near, near + F * 0.8, ground + UP * 3, ground + UP * 3.4 - F * 2, 1, 44, 40, Ease.linear, -4)
	Vfx.play("beam", if ctx.full then 1.1 else 0.3, { color = hot }, function(a)
		local grow = Ease.out5(math.min(1, a * 4))
		return CFrame.lookAt(M, M + F) * CFrame.Angles(0, 0, math.rad(72)) * CFrame.new(0, -(r + 4) * grow, -r * 0.5), V(0.09, (r + 4) * 2 * grow, 0.09), 0
	end)
	Clock.wait(if ctx.full then 0.55 else 0.16)

	-- The crater bites: teeth of hot rock close over it, and the lava comes up through them.
	local eye = G + F * far * 0.8 + R * far * 0.7 + UP * math.max(2, h * 0.12)
	Stage.look(eye, G + UP * h * 0.42, 78, -4)
	Vfx.fangs(G, r + 3, if ctx.full then 14 else 8, math.clamp(h * 0.5, 4, 22), if ctx.full then 1.1 else 0.7, Color3.fromRGB(70, 40, 60))
	Vfx.fangs(G, r + 7, if ctx.full then 18 else 0, math.clamp(h * 0.26, 3, 12), 1.0, Color3.fromRGB(196, 70, 30))
	Stage.shake(0.7)
	Snd.at("scythe_bite", "boom", 0.8, 0.7)
	Clock.wait(if ctx.full then 0.17 else 0.08)
	impact(ctx, lava, hot)
	Stage.grade({ b = 0.02, c = 0.16, s = 0.2, tint = Color3.fromRGB(255, 226, 200) }, 0.15)
	for i, w in { 1, 0.55 } do
		Vfx.play("beam", 0.8, { color = if i == 1 then lava else hot }, function(a)
			local s = (r + 2) * w * (if a < 0.15 then Ease.out(a / 0.15) else 1 - Ease.inn((a - 0.15) / 0.85))
			return CFrame.new(G - UP * 3), V(s, h * 2.2 * Ease.out5(math.min(1, a * 2)) + 0.1, s), if i == 1 then 0.3 + 0.5 * a else 0.05
		end)
	end
	Stage.dolly(eye, eye + (eye - G).Unit * 5, G + UP * h * 0.5, G + UP * h * 0.75, 0.85, 82, 64, Ease.out5)
	Vfx.shards(G + UP * 2, { shape = "rockB", count = if ctx.full then 30 else 12, color = Color3.fromRGB(255, 120, 50), color2 = Color3.fromRGB(60, 40, 60), speed = 46, up = 62, gravity = 95, size = math.clamp(h * 0.055, 0.6, 1.8), life = 1.5, material = Enum.Material.Slate, floor = 0.2 })
	Vfx.burst(G + UP * 2, "fire", 50, lava, 2)
	local embers, stop = Vfx.stream(CFrame.new(M), "fire", 90, lava, 1.3, V(r * 2, h, r * 2))
	Clock.wait(if ctx.full then 0.72 else 0.34)
	stop()
	embers.Name = "done"
	Weapons.drop(scythe)
	rig:pose(POSE.hero, 0.22)
	wp.rush = 1
	ctx.stay = ground
end

-- ============================================================ SCARAB SICKLE: "Hook Down the Sun"
local function scarabSickle(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local sun, lapis = Weapons.color.ScarabSickle, Color3.fromRGB(70, 130, 255)
	local ground = G + F * ctx.ahead
	local far = math.max(36, h * 1.35)
	rig:place(face(ground, G))
	rig:pose(POSE.ready, 0.15)
	Stage.grade({ b = -0.02, c = 0.2, s = 0.05, tint = Color3.fromRGB(255, 214, 160) }, 0.25)
	local extras = {}

	-- The hook flies up on a thread of light and catches the setting sun.
	local size = math.max(8, r * 1.15 + h * 0.12)
	local sky = G - F * (r + 26) + UP * (h * 1.5 + 34)
	local ball = Instance.new("Part")
	ball.Shape = Enum.PartType.Ball
	ball.Anchored, ball.CanCollide, ball.CanQuery, ball.CanTouch, ball.CastShadow = true, false, false, false, false
	ball.Material = Enum.Material.Neon
	ball.Color = Vfx.tone(sun)
	ball.Size = Vector3.one * size * 2
	ball.CFrame = CFrame.new(sky)
	ball.Parent = Vfx.bin
	if ctx.full then
		Stage.dolly(ground + F * 12 + R * 5 + UP * 2, ground + F * 15 + R * 6 + UP * 1.4, ground + UP * 5, ground:Lerp(sky, 0.35), 0.9, 66, 78, Ease.both, 4)
		Vfx.play("rays", 1.7, { color = sun, trans = 0.5 }, function(a)
			return CFrame.lookAt(sky - F * 2, ground) * CFrame.Angles(0, 0, a * 0.6), V(size * 4, size * 4, 1) * Ease.out5(math.min(1, a * 2)), 0.5 + 0.5 * a ^ 3
		end)
		-- scarabs pour out of the sand towards the prey
		for i = 1, 10 do
			local beetle = Mesh.puppet("Scarab", Vfx.bin)
			table.insert(extras, beetle)
			local a0 = i / 10 * math.pi * 2
			beetle.scale = 0.34 * math.clamp(h / 14, 0.9, 2.4)
			local born = i * 0.05
			Clock.go(1.9, function(a)
				local k = math.clamp((a * 1.9 - born) / 1.2, 0, 1)
				local turn = a0 + k * 5
				local rad = (r + 16) * (1 - k) + (r * 0.75 + 1) * k
				local at = G + (F * math.cos(turn) + R * math.sin(turn)) * rad + UP * (k * k * h * (0.15 + 0.07 * i) - 1.4 * (1 - math.min(1, k * 6)))
				beetle.cf = CFrame.lookAt(at, at + (R * math.cos(turn) - F * math.sin(turn)))
				beetle:apply()
			end, function()
				beetle:destroy()
			end)
		end
	else
		Stage.look(ground + F * 9 + R * 7 + UP * 1.6, M:Lerp(sky, 0.25), 74)
	end
	rig:pose(POSE.throwBack, 0.2)
	Clock.wait(if ctx.full then 0.5 else 0.1)
	rig:pose(POSE.command, 0.08, Ease.back)
	Snd.at("sickle_swing", "whoosh", 0.7, 0.9)
	Weapons.hide(ctx.char, true)
	local hook = Weapons.prop("ScarabSickle")
	hook.scale = 0.72
	local start = ground + UP * 5
	local catch = sky + (ground - sky).Unit * size * 0.8
	local rope = Vfx.stick(start, start + UP * 0.1, 0.18, sun)
	local function tie(from: Vector3, to: Vector3)
		rope.Size = V(0.18, 0.18, (to - from).Magnitude)
		rope.CFrame = CFrame.lookAt((from + to) / 2, to)
	end
	Clock.run(if ctx.full then 0.32 else 0.14, function(a)
		local p = start:Lerp(catch, Ease.out(a))
		hook.scale = 0.72 + (size / 7) * a
		hook.cf = CFrame.lookAt(p, p + R) * CFrame.Angles(a * 16, 0, 0)
		tie(start, p)
	end)
	Vfx.star(catch, size * 2.4, 0.35, WHITE, 8)
	Snd.at("sickle_catch", "tick", 0.5, 0.8)
	Stage.shake(0.6)
	Clock.freeze(0.06)
	hook.cf = CFrame.lookAt(catch, catch + R) * CFrame.Angles(math.rad(200), 0, 0)

	-- It does not want to come. Then it does.
	if ctx.full then
		Stage.look(ground - F * 4.5 - R * 4 + UP * 1.6, ground + UP * 4.4, 52, -6)
		rig:pose(POSE.overhead, 0.3, Ease.both)
		Clock.run(0.42, function(a)
			ball.CFrame = CFrame.new(sky + Vfx.dir() * 0.5 * a)
			Stage.shake(0.12 + 0.2 * a)
			tie(start, catch)
		end)
	end
	rig:pose(POSE.commandDown, 0.08)
	Snd.at("sickle_pull", "rush", 0.8, 0.6, 1)
	local eye = G + F * far * 0.78 + R * far * 0.78 + UP * math.max(3, h * 0.16)
	Stage.look(eye, M + UP * h * 0.35, 80, 5)
	Stage.lines(0.9, sun)
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(34), 0, 0)
	end
	local tail, stopTail = Vfx.stream(CFrame.new(sky), "fire", 200, sun, size * 0.35)
	Clock.run(if ctx.full then 0.42 else 0.2, function(a)
		local p = sky:Lerp(M, Ease.inn(a))
		ball.CFrame = CFrame.new(p)
		hook.cf = CFrame.lookAt(p + UP * size * 0.7, p + UP * size * 0.7 + R) * CFrame.Angles(math.rad(200) - a * 1.5, 0, 0)
		tail.CFrame = CFrame.new(p)
		tie(start, p + UP * size * 0.5)
	end)
	stopTail()
	Stage.lines(0)
	rope:Destroy()
	c.squash = V(1.4, 0.25, 1.4)
	-- deeper than the sun itself, whose yellow floods the ground
	impact(ctx, Color3.fromRGB(255, 120, 20), lapis)
	Stage.grade({ b = 0.06, c = 0.14, s = 0.2, tint = Color3.fromRGB(255, 236, 190) }, 0.15)
	Stage.dolly(eye, eye + (eye - G).Unit * 5, G + UP * h * 0.35, G + UP * h * 0.45, 0.85, 84, 64, Ease.out5)
	Clock.go(0.5, function(a)
		ball.Size = Vector3.one * size * 2 * (1 + 0.7 * Ease.out5(a))
		ball.Transparency = Ease.out(a)
	end, function()
		ball:Destroy()
	end)
	for i = 1, if ctx.full then 4 else 2 do
		Clock.later((i - 1) * 0.07, function()
			Vfx.ring(CFrame.new(G + UP * (0.4 + i)), r, far * (0.3 + 0.13 * i), 0.6, if i % 2 == 0 then lapis else sun, "ringFat", 1)
		end)
	end
	Vfx.shards(G + UP * 2, { shape = "rockA", count = if ctx.full then 24 else 10, color = Color3.fromRGB(240, 200, 130), speed = 50, up = 40, gravity = 90, size = math.clamp(h * 0.05, 0.5, 1.7), life = 1.3, material = Enum.Material.Sandstone, floor = 0.2 })
	Vfx.burst(G + UP * 2, "fire", 50, sun, 2)
	Clock.wait(if ctx.full then 0.66 else 0.32)

	rig:pose(POSE.hero, 0.2)
	local s0, cf0 = hook.scale, hook.cf
	Clock.run(0.26, function(a)
		local e = Ease.both(a)
		hook.scale = s0 + (0.72 - s0) * Ease.out(a)
		hook.cf = CFrame.new(cf0.Position:Lerp((Weapons.handCFrame(ctx.char) or cf0).Position, e) + UP * math.sin(a * math.pi) * 5) * CFrame.Angles(a * 18, 0, 0)
	end)
	Weapons.drop(hook)
	Weapons.hide(ctx.char, false)
	ctx.stay = ground
end

-- ============================================================ DRAGONMAW: "Jaws of the Volcano"
local function dragonmaw(ctx)
	local rig, c, G, M, F, R, h, r = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.h, ctx.r
	local fire, violet = Weapons.color.Dragonmaw, Color3.fromRGB(150, 90, 255)
	local ground = G + F * ctx.ahead
	local far = math.max(38, h * 1.35)
	local wp = Weapons.held(ctx.char)
	rig:place(face(ground, G))
	Stage.grade({ b = -0.05, c = 0.24, s = 0, tint = Color3.fromRGB(255, 200, 176) }, 0.25)

	-- The sword is raised point down, and driven into the road.
	rig:pose(POSE.overhead, if ctx.full then 0.35 else 0.14, Ease.back)
	if ctx.full then
		wp.rush = 6
		Stage.dolly(ground + F * -7 + R * 3 + UP * 0.8, ground + F * -8.5 + R * 1.5 + UP * 1, ground + UP * 4, ground + UP * 5.5, 0.6, 54, 60, Ease.out, 6)
		Clock.wait(0.55)
	else
		Stage.look(ground + F * 8 + R * 7 + UP * 2.4, G + UP * h * 0.4, 62)
		Clock.wait(0.12)
	end
	rig:pose(POSE.slam, 0.06)
	Clock.wait(0.07)
	Snd.at("maw_swing", "boom", 1.1, 0.7)
	Stage.shake(0.7)
	Vfx.burst(ground + UP * 0.4 - F * 2, "fire", 26, fire, 1.3)
	Vfx.ring(CFrame.new(ground - F * 2 + UP * 0.3), 1, 12, 0.4, fire, "ringFat", 1)

	-- A burning crack runs along the ground to the prey and opens round it.
	local mouth = ground - F * 2.5
	local crack = if ctx.full then 0.5 else 0.2
	Stage.shot(function(t)
		local a = math.clamp(t / crack, 0, 1)
		local p = mouth:Lerp(G + F * r, a)
		return CFrame.lookAt(p + F * 9 + R * 6 + UP * 3.4, p - F * 6 + UP * 1.5), 76
	end)
	local steps = if ctx.full then 12 else 6
	local last = mouth
	for i = 1, steps do
		local at = mouth:Lerp(G + F * (r * 0.8), i / steps) + R * (if i == steps then 0 else rnd:NextNumber(-1.6, 1.6)) + UP * 0.22
		local from = last
		Clock.later(crack * (i - 1) / steps, function()
			local line = Vfx.stick(from, at, 0.9, fire)
			line.Size = V(1.1, 0.12, line.Size.Z)
			Vfx.burst(at, "fire", 7, fire, 1)
			Vfx.play("fang", 0.9, { material = Enum.Material.Slate, color = Color3.fromRGB(80, 52, 70) }, function(k)
				return CFrame.new(at + R * (if i % 2 == 0 then 1.4 else -1.4) - UP * 1.2) * CFrame.Angles(0, i, math.rad(if i % 2 == 0 then -24 else 24)), V(1, 1.3, 1) * math.min(1, k * 8) * math.min(1, (1 - k) * 5) + V(0.01, 0.01, 0.01)
			end)
			task.delay(1.6, line.Destroy, line)
		end)
		last = at
	end
	Clock.wait(crack)
	Vfx.play("circle", if ctx.full then 1.0 else 0.4, { color = fire }, function(a)
		local s = (r + 7) * Ease.back(math.min(1, a * 3))
		return CFrame.new(G + UP * 0.2) * CFrame.Angles(0, -a * 2, 0), V(s, s, s), math.max(0.05, a - 0.8) * 5
	end)
	c.shake = 0.12
	c.still = true
	Stage.grade({ b = -0.07, c = 0.3, s = -0.5, tint = Color3.fromRGB(255, 190, 170) }, 0.06)
	local low = G + F * far * 0.8 + R * far * 0.75 + UP * 2
	Stage.look(low, G + UP * h * 0.6, 80, -5)
	Clock.wait(if ctx.full then 0.34 else 0.08)

	-- The volcano answers: a dragon of lava comes up from below with its mouth open, and shuts it.
	local size = (r * 1.5 + h * 0.22) / 2.2
	local links, n = {}, 9
	for i = 1, n do
		links[i] = Mesh.puppet("DragonSpirit", Vfx.bin)
		links[i]:light(Color3.fromRGB(255, 84, 30):Lerp(Color3.fromRGB(255, 130, 40), (i - 1) / n), Enum.Material.Neon)
		for j, piece in links[i].asset.pieces do
			local keep = if i == 1 then piece.seg == "head" else piece.seg == "body"
			links[i].base[j] = if keep then 0.08 else 1
			links[i].parts[j].Transparency = links[i].base[j]
		end
	end
	local top = h * 1.15 + size * 3
	local function rise(height: number)
		for i, l in links do
			local at = G + UP * (height - (i - 1) * size * 2.7) + R * math.sin(height * 0.12 + i * 0.7) * size * 0.35 * (i - 1) / n
			l.scale = size * (if i == 1 then 1 else 1.05)
			l.cf = CFrame.lookAt(at, at + UP, F)
			l:apply()
		end
	end
	Snd.at("maw_rise", "rush", 0.6, 0.7, 1.2)
	Stage.lines(0.8, fire)
	Vfx.fangs(G, r + 5, if ctx.full then 14 else 8, math.clamp(h * 0.25, 3, 11), 1.2, Color3.fromRGB(90, 50, 60))
	local bitten = false
	Clock.run(if ctx.full then 0.34 else 0.2, function(a)
		rise(-size * 5 + (top + size * 5) * Ease.out(a))
		Stage.shake(0.35)
		if a > 0.45 and not bitten then
			bitten = true
			c:play("hidden")
		end
	end)
	Stage.lines(0)
	impact(ctx, fire, violet)
	Stage.grade({ b = 0.02, c = 0.16, s = 0.2, tint = Color3.fromRGB(255, 224, 200) }, 0.15)
	Stage.dolly(low, low + (low - G).Unit * 5, G + UP * h * 0.7, G + UP * h * 0.9, 0.9, 84, 68, Ease.out5)
	Vfx.shards(G + UP * h, { shape = "rockB", count = if ctx.full then 28 else 12, color = Color3.fromRGB(255, 130, 50), color2 = Color3.fromRGB(70, 44, 66), speed = 50, up = 30, gravity = 85, size = math.clamp(h * 0.05, 0.5, 1.7), life = 1.5, material = Enum.Material.Slate, floor = 0.2 })
	Vfx.burst(G + UP * h, "fire", 60, fire, 2.2)
	Clock.wait(if ctx.full then 0.3 else 0.12)
	Clock.run(if ctx.full then 0.5 else 0.24, function(a)
		rise(top + size * 2 * math.sin(a * 2) - (top + size * 8) * Ease.inn(a))
	end)
	for _, l in links do
		l:destroy()
	end
	Vfx.burst(G + UP, "dust", 30, Color3.fromRGB(230, 190, 180), 1.5)

	wp.rush = 1
	rig:pose(POSE.hero, 0.22)
	Clock.wait(0.12)
	ctx.stay = ground
end

-- Too weak: the weapon rings off it like a bell, and it barely notices.
local function bounceOff(ctx)
	local rig, c, G, M, F, R, r, h = ctx.rig, ctx.creature, ctx.G, ctx.M, ctx.F, ctx.R, ctx.r, ctx.h
	local color = Weapons.color[ctx.result.weapon]
	local from, hit = G + F * (ctx.ahead - 3), G + F * (r + 2.5)
	rig:place(face(from, G))
	rig:pose(POSE.overhead, 0.12)
	Stage.look(G + F * (r + 12) + R * math.max(16, h * 0.7) + UP * math.max(4, h * 0.22), G + F * r + UP * math.min(h * 0.35, 9), 62, -3)
	Clock.run(0.2, function(a)
		rig:place(face(from:Lerp(hit, Ease.inn(a)) + UP * math.sin(a * math.pi) * 5, G))
	end)
	rig:pose(POSE.slam, 0.05)
	Clock.wait(0.05)
	local spot = hit - F * 1.5 + UP * math.min(h * 0.3, 4)
	Vfx.star(spot, 6, 0.25, WHITE)
	Vfx.burst(spot, "spark", 24, color, 0.9)
	Vfx.ring(CFrame.lookAt(spot, spot + F) * CFrame.Angles(math.rad(90), 0, 0), 0.5, 7, 0.3, WHITE)
	Snd.at("too_weak")
	Stage.shake(0.5)
	Clock.freeze(0.08)
	c:play("shrug")
	rig:pose(POSE.bounce, 0.08)
	Clock.run(0.34, function(a)
		rig:place(face(hit:Lerp(from + F * 3, Ease.out(a)) + UP * math.sin(a * math.pi) * 4, G))
	end)
	rig:pose(POSE.hero, 0.14)
	Clock.wait(0.16)
	ctx.stay = from + F * 3
	local _ = M
end

local NIGHT = {
	JadeSaber = Color3.fromRGB(150, 235, 235), SunSpear = Color3.fromRGB(255, 176, 170),
	ThunderHammer = Color3.fromRGB(176, 200, 255), JinguBang = Color3.fromRGB(255, 190, 205),
	StormRing = Color3.fromRGB(255, 214, 160), DragonScythe = Color3.fromRGB(255, 130, 120),
	ScarabSickle = Color3.fromRGB(255, 180, 150), Dragonmaw = Color3.fromRGB(220, 130, 200),
}
local SCENE = { JadeSaber = jadeSaber, SunSpear = sunSpear, ThunderHammer = thunderHammer, JinguBang = jinguBang, StormRing = stormRing, DragonScythe = dragonScythe, ScarabSickle = scarabSickle, Dragonmaw = dragonmaw }

-- A model only the full scene uses: a first kill made before it has loaded gets the short cut and keeps the full one for later.
local NEEDS = { JadeSaber = "DragonSpirit", ScarabSickle = "Scarab", Dragonmaw = "DragonSpirit" }

local Heaven = require(script.Parent:WaitForChild("strikes"):WaitForChild("Heaven"))({ impact = impact, afterimage = afterimage, POSE = POSE })
for id, scene in Heaven.scene do
	SCENE[id], NIGHT[id], NEAR[id] = scene, Heaven.night[id], true
end

-- Newer weapons keep their scenes in fx/strikes, one file per region: weapon -> { scene, night, needs, charge }.
local CHARGE: { [string]: (Model) -> any } = {}
for _, file in { "Underwater" } do
	local scenes = require(script.Parent:WaitForChild("strikes"):WaitForChild(file)) :: any
	for weapon, w in scenes({ POSE = POSE, face = face, impact = impact, afterimage = afterimage }) do
		SCENE[weapon], NIGHT[weapon], NEEDS[weapon], CHARGE[weapon] = w.scene, w.night, w.needs, w.charge
		NEAR[weapon] = true
	end
end

-- For the weapon the player holds. Does not yield.
function Strikes.prepare(weapon: string)
	local model = NEEDS[weapon]
	if model and not Mesh.ready(model) then
		task.spawn(pcall, Mesh.get, model)
	end
end

-- The scene that is playing. Everyone back to normal, with the hunter standing at `at`.
local active: any = nil
-- Lanterns, bowls and bushes vanish while the camera stands right behind them. Cliffs and buildings are too big for that:
-- Layout.fightFacing keeps the camera away from those. Returns the function that brings everything back.
local function clearView(centre: Vector3): () -> ()
	local scenery = workspace:FindFirstChild("Scenery")
	local small: { BasePart } = {}
	for _, p in if scenery then scenery:GetChildren() else {} do
		if p:IsA("BasePart") and math.max(p.Size.X, p.Size.Y, p.Size.Z) < 30 and (p.Position - centre).Magnitude < 130 then
			table.insert(small, p)
		end
	end
	local hidden: { [BasePart]: boolean } = {}
	local stop = Clock.each(function()
		local eye, reach = workspace.CurrentCamera.CFrame.Position, Tune.get("cameraClears")
		for _, p in small do
			local near = ((p.Position - eye) * V(1, 0, 1)).Magnitude < reach
			if near ~= (hidden[p] == true) then
				hidden[p] = near or nil
				p.LocalTransparencyModifier = if near then 1 else 0
			end
		end
		return
	end)
	return function()
		stop()
		for p in hidden do
			p.LocalTransparencyModifier = 0
		end
	end
end

local function leave(ctx, at: Vector3)
	active = nil
	ctx.restoreView()
	if ctx.undo then
		ctx.undo()
	end
	local c = ctx.creature
	c.squash, c.shake, c.lift, c.extra, c.still = Vector3.one, 0, 0, nil, false
	c:flood(nil)
	Stage.subject = nil
	Creatures.solo(nil)
	Weapons.hide(ctx.char, false)
	ctx.rig:place(face(at, ctx.G))
	ctx.rig:release()
end

-- For a scene that was cut off or failed: nothing it brought may stay behind.
function Strikes.abort()
	local ctx = active
	if not ctx then
		return
	end
	ctx.cutOff = true
	Weapons.dropLoose()
	Vfx.clear()
	local held = Weapons.held(ctx.char)
	if held then
		held.rush = 1
	end
	leave(ctx, ctx.G + ctx.F * ctx.ahead)
end

type Request = { character: Model, creature: any, result: any, onImpact: (() -> ())?, full: boolean? }
function Strikes.play(q: Request)
	local c, result = q.creature, q.result
	local weapon = result.weapon
	Weapons.equip(q.character, weapon)
	local full = q.full
	if full == nil then
		full = result.quality == "perfect" or isBoss[c.species] or result.firstKing or not seenFull[weapon]
	end
	if full and NEEDS[weapon] and not Mesh.ready(NEEDS[weapon]) then
		full = false
	end
	if result.win and full then
		seenFull[weapon] = true
	end
	local ahead, behind = Strikes.room(weapon, result.win, c.height, c.radius)
	local cf: CFrame = c.cf
	-- wide shots stand about this far out, both in front of the creature and to its R side
	local facing, side = Layout.fightFacing(cf.Position, flat(cf.LookVector), ahead, behind, math.max(26, c.height * 1.35) * 0.8)
	cf = CFrame.lookAt(cf.Position, cf.Position + facing)
	c:setCFrame(cf)
	local ctx = {
		char = q.character, creature = c, result = result, onImpact = q.onImpact, full = full,
		G = cf.Position, M = c:center(), F = flat(cf.LookVector), R = flat(cf.RightVector) * side, h = c.height, r = c.radius, ahead = ahead, behind = behind,
		undo = nil :: (() -> ())?, stay = nil :: Vector3?, rig = nil :: any, restoreView = nil :: any, cutOff = false,
	}
	Stage.begin()
	Stage.subject = ctx.M
	Stage.bars(true)
	ctx.rig = Rig.new(q.character)
	ctx.restoreView = clearView(ctx.G)
	active = ctx
	Creatures.solo(c)
	if result.win and full then
		Stage.night(ctx.G, 0.35, NIGHT[weapon])
		Snd.strike(weapon, "windup")
	end
	local ok, err = xpcall(function()
		if result.win then
			SCENE[weapon](ctx)
		else
			bounceOff(ctx)
		end
	end, debug.traceback)
	if not ok then
		Strikes.abort()
		Stage.reset()
		error(err)
	end
	local G, F = ctx.G, ctx.F
	leave(ctx, if result.win then G + F * (c.radius + AFTER) else ctx.stay or G + F * ahead)
	-- After a kill the soul opening takes the camera straight over.
	Stage.finish(if result.win then 0.5 else 0)
end

-- Wind-up while the button is held: the weapon gathers its own element.
function Strikes.charge(character: Model, weapon: string)
	Weapons.equip(character, weapon)
	if CHARGE[weapon] then
		return CHARGE[weapon](character)
	end
	local color = Weapons.color[weapon] or WHITE
	local p = Weapons.held(character)
	local root = character:FindFirstChild("HumanoidRootPart") :: BasePart
	local motes, stopMotes = Vfx.stream(root.CFrame, "mote", 10, color, 0.7, V(6, 5, 6))
	local value, alive, peaked = 0, true, false
	local ring = Vfx.shape("circle", root.CFrame, 0.1, { color = color, trans = 0.2 })
	local wind = Heaven.wind[weapon]
	local gather, scatter
	if wind then
		gather, scatter = wind(root, p)
	end
	Clock.each(function()
		if not alive or not root.Parent then
			return true
		end
		motes.CFrame = root.CFrame
		p.rush = 1 + value * 14
		local s = 2 + 3.4 * math.min(1, value * 1.6)
		Vfx.set(ring, root.CFrame * CFrame.new(0, -2.85, 0) * CFrame.Angles(0, Clock.t * (1 + value * 6), 0), V(s, s, s), 0.75 - 0.6 * value)
		return
	end)
	return {
		set = function(_, a: number)
			value = math.clamp(a, 0, 1)
			if gather then
				gather(value)
			end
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
			p.rush = 1
			stopMotes()
			ring:Destroy()
			if scatter then
				scatter()
			end
		end,
	}
end

return Strikes
