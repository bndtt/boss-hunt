-- The soul opening. A sealed soul with the rarity colour burning underneath. Every tap either climbs one rarity or,
-- once it has reached the real result, breaks it open: silhouette, creature, and size as the last surprise.
local Clock = require(script.Parent.Clock)
local Creatures = require(script.Parent.Creatures)
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local Rig = require(script.Parent.Rig)
local Snd = require(script.Parent.Snd)
local Stage = require(script.Parent.Stage)
local Vfx = require(script.Parent.Vfx)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local Weapons = require(script.Parent.Weapons)

local RunService = game:GetService("RunService")
local SoulOpening = {}
local Ease = Clock.Ease
local V, UP, WHITE, BLACK = Vector3.new, Vector3.yAxis, Color3.new(1, 1, 1), Color3.new(0, 0, 0)
local VOID = V(0, 4000, 0)
local opening = false
local taps = 0
-- the opening that is playing and that nobody else holds yet
local current: any = nil
local rnd = Vfx.rnd

-- Called for every tap during the show. Early taps are remembered, so fast tappers can race through it.
function SoulOpening.skip()
	if opening then
		taps += 1
	end
end

local function label(text: string, y: number, height: number, color: Color3, order: number): TextLabel
	local t = Instance.new("TextLabel")
	t.Name = "Reveal"
	t.BackgroundTransparency = 1
	t.AnchorPoint = Vector2.new(0.5, 0.5)
	t.Position = UDim2.fromScale(0.5, y)
	t.Size = UDim2.fromScale(0.9, height)
	t.Font = Enum.Font.Bangers
	t.TextScaled = true
	t.Text = text
	t.TextColor3 = WHITE
	t.ZIndex = 14 + order
	t.Rotation = -4
	local s = Instance.new("UIStroke")
	s.Thickness = 6
	s.Color = Color3.fromRGB(14, 8, 30)
	s.Parent = t
	local g = Instance.new("UIGradient")
	g.Rotation = 90
	g.Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, WHITE), ColorSequenceKeypoint.new(0.45, color:Lerp(WHITE, 0.25)), ColorSequenceKeypoint.new(1, color) })
	g.Parent = t
	local scale = Instance.new("UIScale")
	scale.Parent = t
	t.Parent = Stage.gui
	Clock.go(0.22, function(a)
		scale.Scale = 2.6 - 1.6 * Ease.out5(a)
		t.TextTransparency = 1 - math.min(1, a * 3)
	end)
	return t
end

-- A small pulsing word, shown only while the soul is waiting.
local function prompt(): (TextLabel, UIScale)
	local l = label("TAP!", 0.83, 0.085, Color3.fromRGB(190, 200, 255), 0)
	l.Rotation = 0
	l.Visible = false
	return l, l:FindFirstChildOfClass("UIScale") :: UIScale
end

local function clearText()
	for _, g in Stage.gui:GetChildren() do
		if g.Name == "Reveal" then
			g:Destroy()
		end
	end
end

local function removeLooseSoul(): Vector3?
	local at = nil
	for _, d in Vfx.bin:GetChildren() do
		if d.Name == "LooseSoul" then
			at = d.Position
			d:Destroy()
		end
	end
	return at
end

local Reveal = {}
Reveal.__index = Reveal

-- Takes down the soul's own place, after which the world is there again.
function Reveal:clear()
	if self.gone then
		return
	end
	self.gone = true
	self.alive = false
	clearText()
	Stage.exposure(nil)
	if self.creature then
		self.creature:destroy()
	end
	for _, p in self.props do
		p:Destroy()
	end
end

-- For a show nobody will finish: also whatever the ending had brought out by then.
function Reveal:destroy()
	self:clear()
	Vfx.clear()
	if self.pet then
		self.pet:destroy()
		self.pet = nil
	end
	if self.rig then
		Weapons.hide(self.character, false)
		self.rig:release()
		self.rig = nil
	end
end

-- For an opening cut off before anyone was given its reveal.
function SoulOpening.abort()
	opening = false
	local reveal = current
	current = nil
	if reveal then
		reveal:destroy()
	end
end

-- The creature folds back into light; the screen fills with its colour, and the world is there behind it.
function Reveal:fold()
	clearText()
	local c, color = self.creature, self.color
	c:flood(WHITE, 0.1)
	Snd.at("soul_fold", "whoosh", 0.7, 0.7)
	local g0 = c.grow
	local orb = Vfx.shape("core", CFrame.new(self.at), 0.1, { asset = self.soul, color = color })
	Clock.run(0.24, function(a)
		c.grow = g0 * (1 - Ease.inn(a)) + 0.001
		c.cf = c.cf.Rotation + self.at - UP * (c.height * c.grow * 0.5 / c.scale)
		Vfx.set(orb, CFrame.new(self.at) * CFrame.Angles(0, a * 8, 0), 1.5 * Ease.back(a))
	end)
	Stage.cover(color:Lerp(WHITE, 0.5), 0.1)
	orb:Destroy()
	self:clear()
end

function Reveal:absorb()
	self:fold()
	local char, color, big = self.character, self.color, Palette.scale[self.catch.size]
	local root = char:FindFirstChild("HumanoidRootPart") :: BasePart
	local rig = Rig.new(char)
	self.rig = rig
	local feet = CFrame.new(root.Position - UP * rig.hip) * root.CFrame.Rotation
	local look = feet.LookVector
	rig:place(feet)
	Weapons.hide(char, true)
	local chest = feet.Position + UP * 3.3
	local reach = (9 + 3.2 * big) * Tune.get("absorbDistance")
	Stage.bars(true)
	Stage.night(feet.Position, 0.05, color:Lerp(Color3.fromRGB(150, 150, 190), 0.7))
	Stage.grade({ c = 0.12 }, 0.1)
	Stage.dolly(chest + look * reach - UP * 1.2 + feet.RightVector * 3, chest + look * (reach * 0.72) + UP * 0.4 - feet.RightVector * 1.5, chest + UP * (1.6 + big), chest + UP * 0.8, Tune.get("absorbSeconds") + 0.35, 64, 54, Ease.both)
	Stage.flash(color:Lerp(WHITE, 0.5), 0.02, 0.25)
	rig:pose({ Waist = { 16, 0, 0 }, Neck = { 22, 0, 0 }, RightShoulder = { 26, 0, 74 }, RightElbow = { 22 }, LeftShoulder = { 26, 0, -74 }, LeftElbow = { 22 }, RightHip = { -14, 0, 5 }, RightKnee = { -26 }, LeftHip = { 6, 0, -5 }, LeftKnee = { -38 } }, 0.35, Ease.both)
	Snd.at("absorb_pour", "rush", 0.8, 0.35, 1.5)

	-- However big the soul is, it pours in as one smooth ribbon.
	local r0 = 0.45 + 0.42 * big
	local above = chest + UP * (3.6 + r0 * 3)
	local core = Vfx.shape("core", CFrame.new(above), r0, { asset = self.soul, color = color:Lerp(WHITE, 0.45) })
	local shell = Vfx.shape("core", CFrame.new(above), r0 * 1.2, { asset = self.soul, color = color, trans = 0.45 })
	local ribbons = {}
	for i = 1, 3 do
		local p = Vfx.stick(above, above + UP * 0.01, 0.05, color)
		p.Transparency = 1
		Vfx.trail(p, V(0, 0.28 + 0.1 * big, 0), V(0, -0.28 - 0.1 * big, 0), if i == 2 then WHITE else color, 0.42)
		ribbons[i] = p
	end
	Vfx.play("circle", Tune.get("absorbSeconds") + 0.3, { color = color }, function(a)
		local s = 6.5 * Ease.out5(math.min(1, a * 2.5))
		return CFrame.new(feet.Position + UP * 0.12) * CFrame.Angles(0, a * 5, 0), s, math.max(0.1, (a - 0.8) * 5)
	end)
	local poured = 0
	Clock.run(Tune.get("absorbSeconds"), function(a)
		local lift = math.sin(math.min(1, a * 1.25) * math.pi * 0.5) * 1.6
		rig:place(feet * CFrame.new(0, lift, 0))
		local heart = chest + UP * lift
		local from = above:Lerp(heart + UP * 1.2, Ease.both(math.min(1, a * 1.1)))
		local s = r0 * (1 - Ease.both(math.clamp((a - 0.18) / 0.8, 0, 1))) + 0.001
		Vfx.set(core, CFrame.new(from) * CFrame.Angles(0, a * 12, 0), s)
		Vfx.set(shell, CFrame.new(from) * CFrame.Angles(0, -a * 9, 0), s * 1.25)
		for i, p in ribbons do
			local u = (a * 2.2 + i / 3) % 1
			local ang = u * 9 + i * 2.1
			local rad = (1 - u) * (1.6 + 0.55 * big) + 0.25
			local at = from:Lerp(heart, u) + V(math.cos(ang) * rad, 0, math.sin(ang) * rad)
			p.CFrame = CFrame.new(at) * CFrame.Angles(0, -ang, 0)
		end
		if a - poured > 0.1 then
			poured = a
			Vfx.shards(from, { count = 4, color = color, color2 = WHITE, speed = 9 + 3 * big, gravity = 0, size = 0.28 + 0.07 * big, life = 0.5, home = function() return heart end })
			Snd.at("absorb_drop", "tick", 0.8 + a * 1.4, 0.35, 1, 0.9 + a * 0.4)
		end
	end)
	core:Destroy()
	shell:Destroy()
	for _, p in ribbons do
		task.delay(0.5, p.Destroy, p)
	end

	local heart = root.Position + UP * 0.6
	rig:pose({ Waist = { -14, 0, 0 }, Neck = { 10, 0, 0 }, RightShoulder = { -22, 0, 34 }, RightElbow = { 68 }, LeftShoulder = { -22, 0, -34 }, LeftElbow = { 68 }, RightHip = { 14, 0, 10 }, RightKnee = { -22 }, LeftHip = { 14, 0, -10 }, LeftKnee = { -22 } }, 0.08)
	Snd.at("absorb_done", "boom", 1.25, 0.5)
	Stage.flash(color:Lerp(WHITE, 0.6), 0.02, 0.3)
	Stage.shake(0.45 + 0.1 * big)
	Stage.punch(14)
	Vfx.star(heart, 7 + big * 2, 0.35, WHITE, 8)
	-- Kept well inside the camera distance: a ring that reaches the camera fills the picture with its colour.
	for i = 1, 3 do
		Vfx.ring(CFrame.new(feet.Position + UP * 0.3), 1, reach * 0.72 * (0.28 + 0.12 * i), 0.4 + i * 0.1, if i == 2 then WHITE else color, "wave", 0.7 + 0.25 * big)
	end
	Vfx.play("beam", 0.55, { color = color }, function(a)
		local s = (2.4 + 0.5 * big) * (1 - a) ^ 1.5
		return CFrame.new(feet.Position), V(s, 60, s), 0.35 + 0.6 * a
	end)
	Vfx.shards(heart, { shape = "spark", count = 26, color = color, color2 = WHITE, speed = 46, gravity = 0, drag = 4, size = 1.2, life = 0.5 })
	Stage.grade({}, 0.4)
	Clock.run(0.3, function(a)
		rig:place(feet * CFrame.new(0, 1.6 * (1 - Ease.inn(a)), 0))
	end)
	Clock.wait(0.16)
	Weapons.hide(char, false)
	rig:release()
	self.rig = nil
	Stage.finish()
end

function Reveal:toFarm(cf: CFrame)
	self:fold()
	local catch, color = self.catch, self.color
	local pet = Creatures.build(catch.species, { rarity = catch.rarity, size = catch.size, limit = true })
	self.pet = pet
	pet:setCFrame(cf)
	pet:play("hidden")
	local h, r = pet.height, pet.radius
	local G = cf.Position
	local d = math.max(16, h * 1.5)
	Stage.bars(true)
	local eye = (cf * CFrame.new(d * 0.45, h * 0.3 + 2, -d)).Position
	Stage.dolly(eye + UP * h * 0.35, eye, G + UP * h * 1.1, G + UP * h * 0.5, 0.6, 72, 62, Ease.inn)
	Stage.flash(color:Lerp(WHITE, 0.5), 0.02, 0.2)
	Snd.at("farm_fall", "rush", 1.2, 0.35, 0.6)
	local start = G + UP * (h + 46) + cf.RightVector * 22
	local orb = Vfx.shape("core", CFrame.new(start), 1, { asset = self.soul, color = color })
	local tail, stop = Vfx.stream(CFrame.new(start), "fire", 160, color, 1 + r * 0.12)
	Clock.run(0.42, function(a)
		local p = start:Lerp(G + UP * 1.5, Ease.inn(a))
		Vfx.set(orb, CFrame.new(p) * CFrame.Angles(a * 9, 0, a * 6), 0.7 + r * 0.12)
		tail.CFrame = CFrame.new(p)
	end)
	stop()
	orb:Destroy()

	Snd.at("farm_land", "boom", 1 - 0.12 * catch.size, 0.7, nil, 1.1 - 0.08 * catch.size)
	Stage.flash(WHITE, 0.02, 0.2)
	Stage.shake(0.4 + 0.2 * catch.size)
	Stage.punch(12)
	Vfx.play("beam", 0.6, { color = color }, function(a)
		local s = (r + 1) * (1 - a) ^ 2
		return CFrame.new(G), V(s, 120, s), 0.3 + 0.7 * a
	end)
	Vfx.ring(CFrame.new(G + UP * 0.3), 1, r * 2 + 10, 0.55, color, "wave", 3 + h * 0.12)
	Vfx.burst(G + UP, "dust", 20, Color3.fromRGB(225, 225, 240), 0.5 + r * 0.12)
	Vfx.burst(G + UP * h * 0.5, "spark", 36, color, 1 + r * 0.08)
	pet:play("idle")
	pet:flood(WHITE)
	Clock.run(0.42, function(a)
		pet.grow = math.max(0.02, Ease.elastic(a))
		pet:flood(WHITE, math.min(1, a * 3))
	end)
	pet.grow = 1
	pet:flood(nil)
	Clock.wait(0.3 + 0.1 * catch.size)
	pet:destroy()
	self.pet = nil
	Stage.finish()
end

type Request = { character: Model, from: Vector3, catch: any, onReveal: (() -> ())? }
function SoulOpening.play(q: Request)
	local catch = q.catch
	local rarity, size = catch.rarity, catch.size
	opening = true
	-- normally there since the fight. After rejoining with a soul from a far region it is not, and the wait must come
	-- before the camera is taken
	Mesh.get(Palette.soul[catch.species].asset)
	Mesh.get(catch.species)
	Clock.scale = 1
	Stage.begin()
	Stage.bars(true)
	Stage.lines(0)
	clearText()
	local props: { Instance } = {}
	local self = setmetatable({ character = q.character, catch = catch, props = props, at = VOID, color = Palette.of(rarity), alive = true, soul = Palette.soul[catch.species].asset }, Reveal)
	current = self

	local ok, err = xpcall(function()
		-- Dive into the loose soul; when it fills the frame we are somewhere else.
		local soulAt = removeLooseSoul() or q.from + UP * 4
		local orb = Vfx.shape("core", CFrame.new(soulAt), 0.3, { asset = self.soul, color = WHITE })
		local cam0, fov0 = workspace.CurrentCamera.CFrame, workspace.CurrentCamera.FieldOfView
		local dirIn = (cam0.Position - soulAt).Unit
		Snd.at("soul_dive", "whoosh", 0.55, 0.8)
		Stage.lines(0.7)
		Stage.shot(function(t)
			local a = Ease.inn(math.clamp(t / 0.34, 0, 1))
			local p = cam0.Position:Lerp(soulAt + dirIn * 1.6, a)
			return cam0.Rotation:Lerp(CFrame.lookAt(p, soulAt).Rotation, math.min(1, t * 7)) + p, fov0 + (96 - fov0) * a
		end)
		Clock.run(0.34, function(a)
			Vfx.set(orb, CFrame.new(soulAt) * CFrame.Angles(0, a * 14, 0), 0.3 + 0.25 * a)
		end)
		orb:Destroy()
		Stage.lines(0)
		Stage.flash(WHITE, 0.03, 0.2)
		Stage.grade({ c = 0.1, s = 0.1 }, 0)

		-- The void.
		local tierColor = Palette.of(1)
		local shown = tierColor
		local dome = Vfx.shape("dome", CFrame.new(VOID), 150, { material = Enum.Material.Neon })
		local rays = Vfx.shape("rays", CFrame.new(VOID + V(0, 0, 22)), V(60, 60, 1), { color = tierColor, trans = 0.86 })
		local halo = Vfx.shape("circle", CFrame.new(VOID + V(0, 0, 12)) * CFrame.Angles(math.rad(90), 0, 0), 9, { color = tierColor, trans = 0.55 })
		local floor = Vfx.shape("circle", CFrame.new(VOID - UP * 4.4), 8, { color = tierColor, trans = 0.35 })
		local kind = Palette.soul[catch.species]
		local crystal = Mesh.puppet(kind.asset, Vfx.bin)
		local dust, stopDust = Vfx.stream(CFrame.new(VOID - UP * 3), "mote", 26, tierColor, 1, V(26, 4, 18))
		for _, p in { dome, rays, halo, floor, dust, crystal.model } do
			table.insert(props, p)
		end
		local lamp = Instance.new("PointLight")
		lamp.Range = 26
		lamp.Parent = halo
		local tapLabel, tapScale = prompt()

		local gap, open, spin, speed, tremble, pulse, energy = 0, 0, 0, 1.2, 0, 1, 0
		local pieces: { [string]: { how: string, dir: Vector3, rate: number, off: number?, order: number?, set: number?, turn: number?, push: number? } } = {}
		local attached: { string } = {}
		-- rings: how many there are and how many are in line; starGrown and starGoal run from 0 to 1
		local ringCount, ringsSet, starGrown, starGoal = 0, 0, 0, 0
		for name, s in crystal.asset.segs do
			local how = name:sub(1, 1)
			if how == "s" then
				pieces[name] = { how = how, dir = s.pivot.Unit, rate = rnd:NextNumber(0.7, 1.3) }
				table.insert(attached, name)
			elseif how == "p" then
				-- Petals fold about their base; the outer layer leads.
				local layer = tonumber(name:sub(2, 2)) or 0
				pieces[name] = { how = how, dir = UP:Cross((s.pivot * V(1, 0, 1)).Unit), rate = ({ 1.5, 1.05, 0.7 })[layer + 1] }
			elseif name == "maskL" or name == "maskR" then
				pieces[name] = { how = "mask", dir = V(math.sign(s.pivot.X + (if name == "maskR" then 0.01 else -0.01)), 0, 0), rate = 1 }
			elseif name:match("^c%d$") then
				-- the Sea Dragon King's fist: talon n lets go at rarity n + 1
				local pivot = s.pivot * V(1, 0, 1)
				pieces[name] = { how = "claw", dir = UP:Cross(pivot.Unit), rate = tonumber(name:sub(2)) :: number, turn = 0, push = 0 }
			elseif name == "orb" then
				pieces[name] = { how = "pearl", dir = UP, rate = 1 }
			elseif name:match("^r%d$") then
				-- the astrolabe: every ring tumbles about its own axis until its turn comes to fall into line
				local n = tonumber(name:sub(2)) :: number
				pieces[name] = { how = "ring", dir = V(math.sin(n * 2.1), math.cos(n * 1.3), 0.4).Unit, rate = if n % 2 == 0 then -1 else 1, order = n, set = 0, turn = n * 1.1 }
				ringCount += 1
			elseif name:match("^y%d$") then
				pieces[name] = { how = "ray", dir = s.pivot.Unit, rate = 1 }
			elseif name == "d2" then
				pieces[name] = { how = "orbit", dir = UP, rate = 1 }
			end
		end
		-- a world boss' soul may bring a trick of its own: worldbosses/<asset>, with wind, beat and step
		local tricks = script.Parent:FindFirstChild("worldbosses")
		local trickModule = tricks and tricks:FindFirstChild(kind.asset)
		local trick: any = trickModule and (require(trickModule) :: any).new(crystal)
		-- lights f1, f2... come on as the rarity climbs, such as the nine tails of the fox lantern
		local tails: { { index: number, order: number } } = {}
		local tailsLit, tailCount = 0, 0
		for i, piece in crystal.asset.pieces do
			local n = tonumber(piece.seg:match("^f(%d)$"))
			if n then
				table.insert(tails, { index = i, order = n })
				tailCount = math.max(tailCount, n)
			end
		end
		local lights: { BasePart } = {}
		for i, piece in crystal.asset.pieces do
			if piece.mat == "g" then
				table.insert(lights, crystal.parts[i])
			end
		end
		local apart = 0
		local talonsOpen, freed = 0, 0
		local shellCount = #attached
		-- Each new rarity costs the shell some pieces for good, so more of the light shows every time.
		local function breakOff(tier: number)
			local keep = math.floor(shellCount * (1 - 0.1 * (tier - 1)))
			while #attached > keep do
				local name = table.remove(attached, rnd:NextInteger(1, #attached)) :: string
				pieces[name].off = 0
			end
		end
		local crystalAlive = true
		local stopLoop = Clock.each(function(dt)
			if not self.alive then
				return true
			end
			local target = if self.locked and rarity == 7 then Palette.of(7, Clock.t) else tierColor
			shown = shown:Lerp(target, math.min(1, dt * 16))
			rays.CFrame = CFrame.new(VOID + V(0, 0, 22)) * CFrame.Angles(0, 0, Clock.t * (0.12 + energy * 0.35))
			rays.Transparency = 1 - (0.12 + 0.5 * energy) * Tune.get("soulRays")
			halo.CFrame = CFrame.new(VOID + V(0, 0, 12)) * CFrame.Angles(math.rad(90), 0, 0) * CFrame.Angles(0, Clock.t * (0.5 + energy * 2), 0)
			floor.CFrame = CFrame.new(VOID - UP * 4.4) * CFrame.Angles(0, -Clock.t * (0.4 + energy), 0)
			for _, p in { rays, halo, floor } do
				p.Color = Vfx.tone(shown, true)
			end
			lamp.Color, lamp.Brightness = shown, Tune.get("soulLamp")
			Stage.exposure(Tune.get("soulExposure"))
			if crystalAlive then
				spin += dt * speed * Tune.get("soulSpin")
				gap += (open - gap) * math.min(1, dt * 22)
				local wob = tremble * 0.09
				starGrown += (starGoal - starGrown) * math.min(1, dt * 14)
				for name, s in pieces do
					local jitter = V(rnd:NextNumber(-wob, wob), rnd:NextNumber(-wob, wob), rnd:NextNumber(-wob, wob))
					if s.how == "s" then
						local fly = apart
						if s.off then
							s.off = math.min(1, s.off + dt * 1.7)
							fly = Ease.out(s.off)
						end
						crystal.pose[name] = CFrame.new(s.dir * (gap * s.rate + fly * 15 * s.rate) + jitter) * CFrame.Angles(fly * 7 * s.rate, fly * 5, 0)
					elseif s.how == "p" then
						local out = s.dir:Cross(UP)
						crystal.pose[name] = CFrame.new(out * apart * 11 + UP * apart * 3 * s.rate + jitter) * CFrame.fromAxisAngle(s.dir, math.min(1.55, gap * 1.7 * s.rate) + apart * 2)
					elseif s.how == "ring" then
						local inLine = (s.order :: number) <= ringsSet
						s.set = (s.set :: number) + ((if inLine then 1 else 0) - s.set :: number) * math.min(1, dt * Tune.get("soulRingSnap"))
						if not inLine then
							s.turn = (s.turn :: number) + dt * (0.5 + speed * 0.35) * s.rate
						end
						crystal.pose[name] = CFrame.new(jitter + V(0, 0, -apart * (3 + 2.5 * (s.order :: number))))
							* CFrame.fromAxisAngle(s.dir, s.turn :: number):Lerp(CFrame.Angles(0, 0, Clock.t * 0.5 * s.rate), s.set :: number)
							* CFrame.Angles(apart * 1.2 * s.rate, 0, 0)
					elseif s.how == "ray" then
						crystal.pose[name] = CFrame.new(s.dir * (Tune.get("soulStarRays") * starGrown - 0.45 + apart * 5))
					elseif s.how == "mask" then
						-- a crack that widens with each tap, and the halves fly off at the end
						crystal.pose[name] = CFrame.new(s.dir * (gap * 0.55 + apart * 7) + V(0, apart * 2, -apart * 4) + jitter)
							* CFrame.Angles(0, -s.dir.X * apart * 1.6, -s.dir.X * (gap * 0.14 + apart * 0.8))
					elseif s.how == "claw" then
						-- a spring, so a talon snaps open, overshoots and settles; one that still holds only strains
						local loose = s.rate <= talonsOpen or self.locked
						local goal = if loose then math.rad(Tune.get("talonOpen")) else gap * 0.12
						local step = math.min(dt, 1 / 30)
						s.push = (s.push :: number) + ((goal - (s.turn :: number)) * 260 - (s.push :: number) * 15) * step
						s.turn = (s.turn :: number) + (s.push :: number) * step
						crystal.pose[name] = CFrame.new(jitter * (if loose then 0.3 else 1)) * CFrame.fromAxisAngle(s.dir, s.turn :: number)
					elseif s.how == "pearl" then
						freed += ((if self.locked then 1 else 0) - freed) * math.min(1, dt * 9)
						local rise = CFrame.new(0, freed * 1.5 + apart * 5, 0)
						crystal.pose.core = rise
						crystal.pose[name] = rise * CFrame.new(jitter * 0.4) * CFrame.Angles(0, spin * 0.8, 0)
					else
						crystal.pose[name] = CFrame.Angles(0, -spin * 1.7, 0) * CFrame.new(0, math.sin(Clock.t * 2) * 0.2, 0)
					end
				end
				crystal.scale = pulse * kind.scale * (1 + apart * 0.5)
				for i, piece in crystal.asset.pieces do
					local s = pieces[piece.seg]
					if s and s.off then
						crystal.base[i] = s.off ^ 3
						crystal.parts[i].Transparency = crystal.base[i]
					end
				end
				for _, tail in tails do
					local on = tail.order <= tailsLit
					crystal.base[tail.index] += ((if on then 0 else 0.86) - crystal.base[tail.index]) * math.min(1, dt * 10)
					crystal.parts[tail.index].Transparency = crystal.base[tail.index]
				end
				if trick then
					trick.step(dt, apart)
				end
				if apart > 0 then
					crystal:fade(apart ^ 2)
				end
				local j = tremble * 0.13
				crystal.cf = CFrame.new(VOID + V(rnd:NextNumber(-j, j), math.sin(Clock.t * 2.4) * 0.16 + rnd:NextNumber(-j, j), 0)) * CFrame.Angles(0, if kind.sway then math.sin(spin * 0.5) * 0.55 else spin, 0)
				crystal:apply()
				for _, p in lights do
					p.Color = Vfx.tone(shown):Lerp(WHITE, 0.1)
				end
			end
			return
		end)
		self.stopLoop = stopLoop

		Stage.shot(function(t)
			local back = 14.5 - 2.2 * energy
			return CFrame.lookAt(VOID + V(math.sin(t * 0.5) * 1.3, 0.7, -back), VOID + UP * 0.35) * CFrame.Angles(0, 0, math.sin(t * 0.8) * 0.02), 52
		end)
		pulse = 0.01
		Clock.run(0.16, function(a)
			pulse = Ease.back(a)
		end)

		-- The soul sits there restless until it is tapped. Higher colours shake harder, so it always looks ready to go.
		local function waitForTap(tier: number)
			local base = 1 + 0.05 * tier
			local t0 = Clock.t
			if taps == 0 then
				tapLabel.Visible = true
			end
			while taps == 0 and Clock.t - t0 < Tune.get("soulAutoTap") do
				local t = Clock.t - t0
				local thud = math.max(0, math.sin(t * 7)) ^ 6
				pulse = base * (1 + (0.035 + 0.008 * tier) * thud)
				tremble = 0.05 * tier * thud
				tapScale.Scale = 1 + 0.14 * thud
				RunService.RenderStepped:Wait()
			end
			tapLabel.Visible = false
			taps = math.clamp(taps - 1, 0, 2)
			Clock.scale = (if taps > 0 then 1.9 else 1) * Tune.get("soulClimb")
		end

		-- The climb. Each beat: squeeze, shake, POP. The colour under the shell is always the truth so far.
		taps = 0
		for tier = 1, rarity do
			if tier > 1 then
				waitForTap(tier - 1)
			end
			local k = tier / 7
			local wind = 0.17 + 0.045 * tier
			local cracked = open
			Snd.at("soul_squeeze", "tick", 0.6 + tier * 0.16, 0.5, 1, 0.9 + tier * 0.05)
			if trick then
				trick.wind(tier, wind)
			end
			Clock.run(wind, function(a)
				pulse = 1 + 0.05 * (tier - 1) - 0.16 * Ease.out(a)
				speed = 1.2 + (6 + tier * 3) * a
				tremble = (0.25 + k) * a
				open = cracked * (1 - 0.35 * a)
			end)
			tierColor = Palette.of(tier)
			shown = WHITE
			tailsLit = math.ceil(tier * tailCount / 7)
			if trick then
				trick.beat(tier, tierColor)
			end
			breakOff(tier)
			talonsOpen = tier - 1
			ringsSet = math.ceil((tier - 1) * ringCount / 6)
			starGoal = (tier - 1) / 6 * 0.7
			open = 0.12 + 0.075 * tier
			energy = k
			local ours = Snd.at(`tap_{tier}`, "thump", 0.55 + tier * 0.11, 0.9)
			if tier >= 4 and not ours then
				Snd.play("boom", 1.9 - tier * 0.13, 0.25 + 0.06 * tier)
			end
			Stage.shake(0.28 + 0.1 * tier)
			Stage.punch(-(4 + tier * 1.7))
			Vfx.ring(CFrame.new(VOID + V(0, 0, 1)) * CFrame.Angles(math.rad(90), 0, 0), 1.5, 8 + tier * 2.2, 0.42, tierColor)
			Vfx.ring(CFrame.new(VOID - UP * 4.2), 2, 9 + tier * 0.5, 0.45, tierColor, "ringFat", 1)
			Vfx.star(VOID + V(0, 0, 3.5), 8 + tier * 2, 0.32, WHITE, if tier >= 5 then 8 else 4)
			Vfx.shards(VOID, { count = 5 + tier * 4, color = tierColor, color2 = WHITE, speed = 24 + tier * 5, gravity = 20, size = 0.34 + 0.05 * tier, life = 0.65, spread = 1.5 })
			if tier >= 2 then
				Stage.flash(tierColor, 0.01, 0.16 + 0.03 * tier)
			end
			if tier == 5 or tier == 6 then
				Stage.impactFrame({ crystal.model }, { { tierColor, BLACK, 0.05 }, { BLACK, tierColor, 0.05 }, { WHITE, BLACK, 0.05 } } :: any)
			elseif tier == 7 then
				Stage.impactFrame({ crystal.model }, { { WHITE, BLACK, 0.06 }, { BLACK, WHITE, 0.06 }, { Palette.rarity[7], BLACK, 0.06 }, { BLACK, Palette.rarity[7], 0.06 }, { WHITE, BLACK, 0.06 } } :: any)
			end
			if tier >= 6 then
				for i = 1, tier do
					Vfx.bolt(VOID + Vfx.dir() * 2, VOID + Vfx.dir() * rnd:NextNumber(9, 16), 0.16, tierColor, 0.3, 3)
				end
			end
			tremble = 0
			Clock.run(0.11 + 0.022 * tier, function(a)
				pulse = 1 + 0.05 * tier + (0.2 + 0.03 * tier) * (1 - Ease.out5(a))
				speed = 1.2 + (4 + tier * 2) * (1 - a)
			end)
		end

		waitForTap(rarity)
		-- That was the last one. A breath of quiet while light forces its way through the cracks.
		self.locked = true
		-- whatever the rarity, the last rings snap in now and the star is born
		if ringCount > 0 then
			ringsSet, starGoal = ringCount, 1
			Snd.play("thump", 1.5, 0.8)
			Stage.punch(8)
		end
		local leak = 0.2 + 0.075 * rarity
		local beams = {}
		for i = 1, 5 + rarity * 2 do
			local d = Vfx.dir()
			beams[i] = Vfx.play("cone", leak + 0.05, { color = tierColor }, function(a)
				local len = (5 + rarity * 1.4) * Ease.out5(a)
				local w = 0.16 + 0.55 * a
				return CFrame.lookAt(VOID + d * (1 + len), VOID) * CFrame.Angles(math.rad(-90), 0, 0) * CFrame.new(0, 0, 0), V(w, len + 0.01, w), 0.35 + 0.35 * a
			end)
		end
		local rush = Snd.at("soul_leak", "rush", 1.1 + rarity * 0.1, 0.3, leak)
		Clock.run(leak, function(a)
			tremble = 0.6 + a * 0.9
			open = 0.2 + 0.075 * rarity + 0.22 * a
			pulse = 1 + 0.05 * rarity - 0.12 * Ease.inn(a)
			speed = 2 + 22 * a * a
			energy = rarity / 7 * (1 - 0.6 * a)
		end)

		-- Burst.
		Clock.go(0.6, function(a)
			apart = Ease.out(a)
		end, function()
			crystalAlive = false
			crystal.model.Parent = nil
		end)
		if rush then
			rush:Destroy()
		end
		Snd.at(if rarity >= 5 then "soul_open_rare" else "soul_open", "boom", 1.15 - 0.07 * rarity, 0.85)
		Stage.shake(0.55 + 0.09 * rarity)
		Stage.punch(12 + rarity * 2)
		energy = 1
		Vfx.shards(VOID, { count = 22 + rarity * 5, color = Color3.fromRGB(72, 74, 128), color2 = tierColor, speed = 44 + rarity * 5, gravity = 26, size = 0.85, life = 1.1, spread = 1.6, material = Enum.Material.Glass })
		Vfx.shards(VOID, { shape = "spark", count = 22 + rarity * 5, color = tierColor, color2 = WHITE, speed = 90, gravity = 0, drag = 4, size = 1.9, life = 0.5 })
		Vfx.ring(CFrame.new(VOID + V(0, 0, 1)) * CFrame.Angles(math.rad(90), 0, 0), 1, 24 + rarity * 2, 0.5, WHITE, "ringFat", 0.4)
		-- a trick may cover the screen; the silhouette comes out from behind it
		if trick and trick.burst then
			Clock.wait(trick.burst(tierColor))
		end

		local pet = Creatures.build(catch.species, { rarity = rarity, size = 1 })
		self.creature = pet
		local unit = 7.2 / pet.height
		pet.grow = 0.01
		local ground = VOID - UP * 3.7
		local turned = CFrame.new(ground) * CFrame.Angles(0, math.rad(14), 0)
		pet:setCFrame(turned)

		-- Who is it? A black shape on blazing colour, held just long enough to guess.
		local wall = Vfx.shape("sheet", CFrame.new(VOID + V(0, 0, 11)) * CFrame.Angles(math.rad(90), 0, 0), V(90, 1, 60), { color = tierColor })
		table.insert(props, wall)
		pet:flood(BLACK)
		Stage.lines(0.7, WHITE)
		-- a sway, not a drift: this shot stays for as long as the player thinks about absorb or farm
		Stage.shot(function(t)
			return CFrame.lookAt(VOID + V(-1.4 + math.sin(t * 0.37) * 1.9, -0.6, (-15 + math.min(1, t) * 1.2) * Tune.get("revealDistance")), VOID), 50
		end)
		local who = 0.3 + 0.045 * rarity
		Clock.run(who, function(a)
			pet.grow = unit * (if a < 0.4 then Ease.back(a / 0.4) else 1)
			if rarity == 7 then
				wall.Color = Vfx.tone(Palette.of(7, Clock.t * 3))
			end
		end)
		pet.grow = unit
		Stage.lines(0)
		Stage.flash(WHITE, 0.03, 0.3)
		wall:Destroy()
		pet:flood(nil)
		Snd.at("soul_reveal", "thump", 1.3, 0.8)
		Vfx.star(VOID + V(0, 1, 3), 15 + rarity, 0.5, tierColor, 8)
		Vfx.shards(VOID, { shape = "petal", count = 14 + rarity * 5, color = tierColor, color2 = WHITE, speed = 20, up = 9, gravity = 5, drag = 1.6, size = 0.55, life = 2.2 })
		label(Palette.names[rarity], 0.15, 0.085, tierColor, 0)
		if q.onReveal then
			task.spawn(q.onReveal)
		end
		Clock.wait(0.34)

		-- The last surprise: it keeps growing.
		local zoom = { 1, 1.25, 1.55, 1.95 }
		for step = 2, size do
			local from, to = unit * zoom[step - 1], unit * zoom[step]
			Clock.run(0.13, function(a)
				pet.squash = V(1 + 0.16 * a, 1 - 0.2 * a, 1 + 0.16 * a)
				pet.shake = 0.05 * a
			end)
			pet.shake = 0
			Snd.at("soul_grow", "boom", 1.15 - 0.17 * step, 0.55 + 0.1 * step, nil, 1.3 - 0.15 * step)
			Stage.shake(0.35 + 0.2 * step)
			Stage.punch(8 + step * 3)
			Vfx.ring(CFrame.new(ground + UP * 0.1), 2, 8 + step, 0.5, tierColor, "ringFat", 1)
			Vfx.burst(ground, "dust", 16, tierColor:Lerp(WHITE, 0.6), 0.6 + 0.2 * step)
			local dist, rise = 14.6 + (zoom[step] - 1) * 8, (zoom[step] - 1) * 4.6
			Stage.shot(function(t)
				local e = Ease.out(math.min(1, t * 2.6))
				return CFrame.lookAt(VOID + V(-0.9 + math.sin(t * 0.2) * 0.6, -0.8 - 0.75 * step * e, -dist * Tune.get("revealDistance")), VOID + UP * rise * e), 50
			end)
			Clock.run(0.26, function(a)
				pet.grow = from + (to - from) * Ease.elastic(a)
				pet.squash = Vector3.one
			end)
			pet.grow = to
		end
		if size > 1 then
			label(Palette.sizes[size] .. "!", 0.835, 0.08 + 0.01 * size, Color3.fromRGB(255, 214, 70), 1)
			Clock.wait(0.2)
		end
		stopDust()
	end, debug.traceback)

	Clock.scale = 1
	if not ok then
		SoulOpening.abort()
		Stage.reset()
		error(err)
	end
	opening = false
	current = nil
	return self
end

return SoulOpening
