-- Building blocks for hits: shapes of light, shards, lightning, rings, particles.
local Clock = require(script.Parent.Clock)
local Mesh = require(script.Parent.Mesh)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local Ease = Clock.Ease

local Vfx = {}
local rnd = Random.new()
Vfx.rnd = rnd

local bin = Instance.new("Folder")
bin.Name = "BossHuntFx"
bin.Parent = workspace
Vfx.bin = bin
-- For light that belongs to the world and not to a scene: clear() leaves it alone.
local lasting = Instance.new("Folder")
lasting.Name = "BossHuntFxLasting"
lasting.Parent = workspace
Vfx.lasting = lasting

local UP = Vector3.yAxis
local WHITE = Color3.new(1, 1, 1)

-- Neon shows a colour brighter than it is and burns towards white. See-through neon does not, so it gets its own depth.
function Vfx.tone(c: Color3, seeThrough: boolean?): Color3
	if seeThrough then
		local d = Tune.get("rayDepth")
		return Color3.new(c.R ^ d, c.G ^ d, c.B ^ d)
	end
	local d, k = Tune.get("glowDepth"), Tune.get("glowPower")
	return Color3.new(math.min(1, c.R ^ d * k), math.min(1, c.G ^ d * k), math.min(1, c.B ^ d * k))
end

-- Everything the running scenes have made. For a scene that was cut off; pieces that move on their own go with it.
function Vfx.clear()
	bin:ClearAllChildren()
end

function Vfx.dir(): Vector3
	return rnd:NextUnitVector()
end

type Opts = { color: Color3?, material: Enum.Material?, trans: number?, asset: string? }
-- A shape from the Fx sheet; `size` multiplies its modelled size.
function Vfx.shape(name: string, cf: CFrame, size: Vector3 | number, o: Opts?): MeshPart
	local opts: Opts = o or {}
	local p = Mesh.piece(opts.asset or "Fx", name)
	local base = p:GetAttribute("Base") :: Vector3
	local s = if typeof(size) == "number" then Vector3.one * size else size :: Vector3
	p.Size = (base * s):Max(Vector3.one * 0.002)
	p.CFrame = cf * CFrame.new((p:GetAttribute("Center") :: Vector3) * s)
	if opts.material then
		p.Material = opts.material
	end
	local tint = opts.color or WHITE
	p.Color = if p.Material == Enum.Material.Neon then Vfx.tone(tint, (opts.trans or 0) > 0) else tint
	p.Transparency = opts.trans or 0
	p.CastShadow = false
	p.Parent = bin
	return p
end

function Vfx.set(p: MeshPart, cf: CFrame, size: Vector3 | number, trans: number?)
	local base = p:GetAttribute("Base") :: Vector3
	local s = if typeof(size) == "number" then Vector3.one * size else size :: Vector3
	p.Size = (base * s):Max(Vector3.one * 0.002)
	p.CFrame = cf * CFrame.new((p:GetAttribute("Center") :: Vector3) * s)
	if trans then
		p.Transparency = trans
	end
end

-- Animates a shape and removes it. step(alpha) returns cframe, size, transparency.
function Vfx.play(name: string, seconds: number, o: Opts?, step: (number) -> (CFrame, Vector3 | number, number?))
	local cf, size, trans = step(0)
	local p = Vfx.shape(name, cf, size, o)
	if trans then
		p.Transparency = trans
	end
	Clock.go(seconds, function(a)
		local c, s, t = step(a)
		Vfx.set(p, c, s, t)
	end, function()
		p:Destroy()
	end)
	return p
end

function Vfx.ring(at: CFrame, r0: number, r1: number, seconds: number, color: Color3, kind: string?, height: number?)
	-- the wave is see-through, which takes a different colour depth: without this, orange turns blood red
	return Vfx.play(kind or "ring", seconds, { color = color, trans = if kind == "wave" then 0.4 else nil }, function(a)
		local r = r0 + (r1 - r0) * Ease.out5(a)
		return at, Vector3.new(r, (height or r) * (1 - 0.7 * a), r), if kind == "wave" then 0.58 + 0.42 * a ^ 1.5 else a ^ 2.2
	end)
end

function Vfx.star(at: Vector3, size: number, seconds: number, color: Color3, spikes: number?)
	local spin = rnd:NextNumber(0, 6)
	return Vfx.play(if spikes == 8 then "star8" else "star4", seconds, { color = color }, function(a)
		local cam = workspace.CurrentCamera.CFrame
		local k = math.sin(math.min(1, a * 1.15) * math.pi) ^ 0.6
		return CFrame.lookAt(at, at - cam.LookVector, cam.UpVector) * CFrame.Angles(0, 0, spin * 0.12 + a * 0.6), Vector3.new(size * k, size * k, 1), a ^ 3
	end)
end

-- One curved slash through `at`. `tilt` turns the cut in the plane facing `cf`.
function Vfx.slash(cf: CFrame, radius: number, seconds: number, color: Color3, kind: string?, spin: number?)
	local turn = spin or 1.4
	local core = Vfx.play(kind or "slash", seconds, { color = WHITE }, function(a)
		local e = Ease.out5(a)
		return cf * CFrame.Angles(0, turn * (0.5 - e), 0), Vector3.new(radius * (0.86 + 0.16 * e), radius * 0.35 * (1 - a), radius * (0.86 + 0.16 * e) * (1 - 0.25 * a)), a ^ 1.6
	end)
	Vfx.play(kind or "slash", seconds * 1.25, { color = color }, function(a)
		local e = Ease.out5(a)
		return cf * CFrame.new(0, -0.05, 0) * CFrame.Angles(0, turn * (0.5 - e) + 0.09, 0), Vector3.new(radius * (0.92 + 0.22 * e), radius * 0.6 * (1 - a), radius * (0.92 + 0.22 * e)), 0.15 + 0.85 * a ^ 1.3
	end)
	return core
end

-- Fewer of everything that comes in dozens where the device is weak, but never none.
local function share(count: number): number
	return math.max(1, math.floor(count * Tune.get("powerSparks") + 0.5))
end

-- Pieces thrown out with their own weight. Handles hundreds of pieces in one job.
type ShardOpts = { shape: string?, count: number, color: Color3, color2: Color3?, speed: number, up: number?, gravity: number?, size: number, life: number, drag: number?, material: Enum.Material?, flat: boolean?, floor: number?, home: (() -> Vector3)?, spread: number?, asset: string? }
function Vfx.shards(at: Vector3, o: ShardOpts)
	local list, parts, cfs = {}, {}, {}
	for i = 1, share(o.count) do
		local d = rnd:NextUnitVector()
		if o.flat then
			d = (d * Vector3.new(1, 0.15, 1)).Unit
		end
		local v = d * o.speed * rnd:NextNumber(0.35, 1) + UP * (o.up or 0) * rnd:NextNumber(0.5, 1)
		local size = o.size * rnd:NextNumber(0.45, 1.25)
		local p = Vfx.shape(o.shape or "shard", CFrame.new(at), size, { color = if o.color2 and i % 2 == 0 then o.color2 else o.color, material = o.material, asset = o.asset })
		list[i] = { p = at + d * (o.spread or 0) * rnd:NextNumber(), v = v, r = CFrame.Angles(rnd:NextNumber(0, 6), rnd:NextNumber(0, 6), 0), w = rnd:NextUnitVector() * rnd:NextNumber(3, 14), s = size, life = o.life * rnd:NextNumber(0.6, 1), base = p:GetAttribute("Base") }
		parts[i] = p
		cfs[i] = p.CFrame
	end
	local t = 0
	Clock.each(function(dt)
		t += dt
		local alive = false
		for i, s in list do
			local a = t / s.life
			if a < 1 then
				alive = true
				s.v = s.v * math.exp(-(o.drag or 1.2) * dt) - UP * (o.gravity or 60) * dt
				if o.home and a > 0.35 then
					s.v = s.v:Lerp((o.home() - s.p) * 7, math.min(1, dt * 9))
				end
				s.p += s.v * dt
				if o.floor and s.p.Y < o.floor then
					s.p = Vector3.new(s.p.X, o.floor, s.p.Z)
					s.v *= Vector3.new(0.6, -0.35, 0.6)
				end
				s.r *= CFrame.fromAxisAngle(s.w.Unit, s.w.Magnitude * dt)
				cfs[i] = CFrame.new(s.p) * s.r
				if a > 0.6 and dt > 0 then
					parts[i].Size = s.base * s.s * (1 - (a - 0.6) / 0.4)
				end
			elseif parts[i].Transparency < 1 then
				parts[i].Transparency = 1
			end
		end
		workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
		if not alive then
			for _, p in parts do
				p:Destroy()
			end
			return true
		end
		return
	end)
end

local function stick(a: Vector3, b: Vector3, w: number, color: Color3): Part
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Material = Enum.Material.Neon
	p.Color = Vfx.tone(color)
	p.Size = Vector3.new(w, w, (b - a).Magnitude + w * 0.5)
	p.CFrame = CFrame.lookAt((a + b) / 2, b)
	p.Parent = bin
	return p
end
Vfx.stick = stick

-- Lightning: redrawn a few times over its life so it crackles instead of sliding.
function Vfx.bolt(a: Vector3, b: Vector3, width: number, color: Color3, life: number?, forks: number?)
	local parts: { Part } = {}
	local function draw(k: number)
		for _, p in parts do
			p:Destroy()
		end
		table.clear(parts)
		local n = math.clamp(math.floor((b - a).Magnitude / 5), 4, 16)
		local axis = CFrame.lookAt(a, b + Vector3.new(0.001, 0, 0))
		local last = a
		for i = 1, n do
			local jag = if i == n then 0 else (b - a).Magnitude * 0.055
			local p = a:Lerp(b, i / n) + axis.RightVector * rnd:NextNumber(-jag, jag) + axis.UpVector * rnd:NextNumber(-jag, jag)
			table.insert(parts, stick(last, p, width * k, WHITE))
			local glow = stick(last, p, width * k * 2.6, color)
			glow.Transparency = 0.55
			table.insert(parts, glow)
			if forks and forks > 0 and rnd:NextNumber() < forks / n then
				local q = p + (b - a).Unit * rnd:NextNumber(3, 9) + Vfx.dir() * rnd:NextNumber(3, 9)
				local mid = p:Lerp(q, 0.5) + Vfx.dir() * 1.5
				table.insert(parts, stick(p, mid, width * k * 0.5, WHITE))
				table.insert(parts, stick(mid, q, width * k * 0.3, WHITE))
			end
			last = p
		end
	end
	task.spawn(function()
		local redraws = math.max(2, math.floor((life or 0.22) / 0.045))
		for i = 1, redraws do
			draw(1 - 0.75 * (i - 1) / redraws)
			task.wait(0.045 / math.max(1, Clock.scale))
		end
		for _, p in parts do
			p:Destroy()
		end
	end)
end

function Vfx.light(at: Vector3, color: Color3, range: number, brightness: number, seconds: number)
	local a = Instance.new("Attachment")
	local anchor = stick(at, at + UP * 0.01, 0.01, color)
	anchor.Transparency = 1
	a.Parent = anchor
	local l = Instance.new("PointLight")
	l.Color, l.Range, l.Brightness, l.Shadows = color, math.min(60, range), brightness, false
	l.Parent = a
	Clock.go(seconds, function(k)
		l.Brightness = brightness * (1 - k)
	end, function()
		anchor:Destroy()
	end)
end

local PRESET = {
	spark = { Texture = "rbxasset://textures/particles/sparkles_main.dds", LightEmission = 1, LightInfluence = 0, Speed = NumberRange.new(18, 46), Drag = 4, Lifetime = NumberRange.new(0.25, 0.7), Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.4), NumberSequenceKeypoint.new(1, 0) }), SpreadAngle = Vector2.new(180, 180), Rotation = NumberRange.new(0, 360) },
	dust = { Texture = "rbxasset://textures/particles/smoke_main.dds", LightEmission = 0.1, LightInfluence = 0.6, Speed = NumberRange.new(24, 60), Drag = 5, Lifetime = NumberRange.new(0.6, 1.3), Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 3), NumberSequenceKeypoint.new(1, 11) }), Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.35), NumberSequenceKeypoint.new(1, 1) }), SpreadAngle = Vector2.new(180, 6), Rotation = NumberRange.new(0, 360), RotSpeed = NumberRange.new(-60, 60) },
	fire = { Texture = "rbxasset://textures/particles/fire_main.dds", FlipbookLayout = Enum.ParticleFlipbookLayout.None, LightEmission = 1, LightInfluence = 0, Speed = NumberRange.new(6, 16), Acceleration = Vector3.new(0, 18, 0), Drag = 2, Lifetime = NumberRange.new(0.35, 0.8), Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 2.6), NumberSequenceKeypoint.new(1, 0) }), SpreadAngle = Vector2.new(180, 180), Rotation = NumberRange.new(0, 360) },
	mote = { Texture = "rbxasset://textures/particles/sparkles_main.dds", LightEmission = 1, LightInfluence = 0, Speed = NumberRange.new(1, 5), Acceleration = Vector3.new(0, 5, 0), Drag = 1, Lifetime = NumberRange.new(0.8, 1.7), Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.2, 0.7), NumberSequenceKeypoint.new(1, 0) }), SpreadAngle = Vector2.new(180, 180) },
}

local function emitter(at: CFrame, kind: string, color: Color3, scale: number, box: Vector3?): (Part, ParticleEmitter)
	local p = stick(at.Position, at.Position + UP * 0.01, 0.05, color)
	p.CFrame = at
	p.Size = box or Vector3.new(1, 1, 1)
	p.Transparency = 1
	local e = Instance.new("ParticleEmitter")
	for k, v in PRESET[kind] do
		(e :: any)[k] = v
	end
	e.Color = ColorSequence.new(if kind == "dust" then color else color:Lerp(WHITE, 0.45), color)
	local keys = {}
	for _, key in e.Size.Keypoints do
		table.insert(keys, NumberSequenceKeypoint.new(key.Time, key.Value * scale))
	end
	e.Size = NumberSequence.new(keys)
	e.Speed = NumberRange.new(e.Speed.Min * scale ^ 0.6, e.Speed.Max * scale ^ 0.6)
	e.Enabled = false
	e.Parent = p
	return p, e
end

function Vfx.burst(at: Vector3, kind: string, count: number, color: Color3, scale: number?)
	local p, e = emitter(CFrame.new(at), kind, color, scale or 1)
	e:Emit(share(count))
	task.delay(2.4, p.Destroy, p)
end

-- A running emitter; move it through .CFrame and call stop().
function Vfx.stream(at: CFrame, kind: string, rate: number, color: Color3, scale: number?, box: Vector3?)
	local p, e = emitter(at, kind, color, scale or 1, box)
	e.Rate = rate * Tune.get("powerSparks")
	e.Enabled = true
	return p, function()
		e.Enabled = false
		task.delay(2, p.Destroy, p)
	end
end

-- Ribbon behind a moving part, between two offsets on it.
function Vfx.trail(part: BasePart, a: Vector3, b: Vector3, color: Color3, life: number): Trail
	local a0, a1 = Instance.new("Attachment"), Instance.new("Attachment")
	a0.Position, a1.Position = a, b
	a0.Parent, a1.Parent = part, part
	local t = Instance.new("Trail")
	t.Attachment0, t.Attachment1 = a0, a1
	t.Color = ColorSequence.new(WHITE, color)
	t.LightEmission, t.LightInfluence = 1, 0
	t.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.1), NumberSequenceKeypoint.new(1, 1) })
	t.WidthScale = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(1, 0.2) })
	t.Lifetime = life
	t.FaceCamera = false
	t.Parent = part
	return t
end

-- Stone teeth bursting out of the ground in a circle.
function Vfx.fangs(at: Vector3, radius: number, count: number, height: number, life: number, color: Color3?)
	for i = 1, count do
		local a = i / count * math.pi * 2 + rnd:NextNumber(-0.12, 0.12)
		local d = Vector3.new(math.cos(a), 0, math.sin(a))
		local r, h = radius * rnd:NextNumber(0.85, 1.2), height * rnd:NextNumber(0.6, 1.25)
		local cf = CFrame.lookAt(at + d * r, at + d * (r + 1)) * CFrame.Angles(math.rad(-38), 0, 0)
		Vfx.play("fang", life, { material = Enum.Material.Slate, color = color }, function(k)
			local up = if k < 0.16 then Ease.back(k / 0.16) elseif k > 0.75 then 1 - (k - 0.75) / 0.25 else 1
			return cf * CFrame.new(0, h * 1.7 * (up - 1), 0), Vector3.new(h * 0.62, h, h * 0.62), 0
		end)
	end
end

return Vfx
