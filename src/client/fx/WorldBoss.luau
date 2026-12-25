-- The world boss everyone fights together: it is announced, rises out of blue fire, loses a tail flame for every ninth
-- of its health, and falls or walks off. The rest of the client only calls the functions in docs/CONTRACT.md.
local Lighting = game:GetService("Lighting")
local TweenService = game:GetService("TweenService")
local Clock = require(script.Parent.Clock)
local Creatures = require(script.Parent.Creatures)
local Rig = require(script.Parent.Rig)
local Snd = require(script.Parent.Snd)
local Stage = require(script.Parent.Stage)
local Strikes = require(script.Parent.Strikes)
local Vfx = require(script.Parent.Vfx)
local Village = require(script.Parent.Village)
local Weapons = require(script.Parent.Weapons)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Tune = require(shared:WaitForChild("Tune"))

local Ease = Clock.Ease
local WorldBoss = {}
local V, UP, WHITE = Vector3.new, Vector3.yAxis, Color3.new(1, 1, 1)
local FIRE, PALE, RED = Color3.fromRGB(60, 190, 255), Color3.fromRGB(190, 240, 255), Color3.fromRGB(255, 80, 60)
local rnd = Vfx.rnd
local FLAMES = 9

-- The sky over the whole road darkens, with a colour effect of its own: the fight scenes use others.
local sky: ColorCorrectionEffect? = nil
local moodToken = 0
local function mood(on: boolean, seconds: number, tint: Color3?): number
	moodToken += 1
	local s = sky
	if not s then
		if not on then
			return moodToken
		end
		s = Instance.new("ColorCorrectionEffect")
		s.Name = "BossHuntWorldBoss"
		s.Parent = Lighting
		sky = s
	end
	assert(s)
	local dark = Tune.get("worldDark")
	TweenService:Create(s, TweenInfo.new(seconds, Enum.EasingStyle.Sine), {
		Brightness = if on then -0.1 * dark else 0,
		Contrast = if on then 0.12 * dark else 0,
		TintColor = if on then WHITE:Lerp(tint or Color3.fromRGB(150, 140, 235), 0.75 * dark) else WHITE,
	}):Play()
	return moodToken
end

-- This file is the fox. Every other boss has a module of its own, worldbosses/<id>, with warn(base, seconds) and
-- show(base); base is what they borrow from here.
local base = { mood = mood, token = function(): number return moodToken end, strike = nil :: any }
local function own(id: string): any
	local folder = script.Parent:FindFirstChild("worldbosses")
	local module = folder and folder:FindFirstChild(id)
	return module and require(module)
end

local function feet(): Vector3
	return Layout.WORLD_BOSS.Position
end

function WorldBoss.warn(id: string, seconds: number)
	local other = own(id)
	if other then
		return other.warn(base, seconds)
	end
	mood(true, 2)
	local mine = moodToken
	-- the bell in the plaza, three slow strokes
	for i = 0, 2 do
		task.delay(i * 1.3, function()
			Snd.at("boss_bell", "boom", 2.1, 0.5)
			Village.ring()
			Vfx.ring(Layout.BELL * CFrame.new(0, Layout.BELL_HEIGHT, 0) * CFrame.Angles(math.rad(90), 0, 0), 2, 22, 1, PALE)
		end)
	end
	-- foxfire gathers where it will stand
	local at = feet()
	local started = Clock.t
	local nextAt = 0
	Clock.each(function()
		local age = Clock.t - started
		if age > seconds or moodToken ~= mine then
			return true
		end
		if age > nextAt then
			local near = age / seconds
			nextAt = age + 0.4 - 0.33 * near
			-- from all round the ground towards the middle, faster and higher the closer it comes
			local a, r = rnd:NextNumber(0, 6.28), rnd:NextNumber(0.75, 1.1) * (46 - 34 * near)
			local spot = at + V(math.cos(a) * r, 0, math.sin(a) * r)
			local high = rnd:NextNumber(14, 30) * (1 + 1.6 * near)
			Vfx.play("beam", 0.9, { color = FIRE, trans = 0.4 }, function(k)
				local w = (1.8 + 2.2 * near) * math.sin(k * math.pi)
				return CFrame.new(spot), V(w, high * Ease.out5(k), w), 0.35 + 0.6 * k
			end)
			Vfx.burst(spot + UP * 2, "fire", 10, FIRE, 1.6 + 1.6 * near)
			if near > 0.6 then
				Stage.shake(0.12 * near)
			end
		end
		return
	end)
	-- it may never come, for example when the server has emptied
	task.delay(seconds + 6, function()
		if moodToken == mine then
			mood(false, 2)
		end
	end)
end

local Boss = {}
Boss.__index = Boss

function WorldBoss.show(id: string)
	local other = own(id)
	if other then
		return other.show(base)
	end
	local c = Creatures.build(id, {})
	local at = feet()
	c:setCFrame(Layout.WORLD_BOSS)
	local self = setmetatable({
		creature = c, model = c.model, position = at, height = c.height, radius = c.radius, health = 1, lit = FLAMES, gone = false,
		flames = {} :: { [number]: { number } },
	}, Boss)
	for i, piece in c.puppet.asset.pieces do
		local n = tonumber(piece.seg:match("^flame(%d)$"))
		if n then
			self.flames[n] = self.flames[n] or {}
			table.insert(self.flames[n], i)
		end
	end
	mood(true, 1.2)
	local h, r = c.height, c.radius
	c.lift = -h
	Snd.at("boss_rise", "rush", 0.55, 0.7, 2)
	Vfx.ring(CFrame.new(at + UP * 0.4), 4, Layout.WORLD_ARENA, 1.1, FIRE, "ringFat", 1)
	Vfx.fangs(at, r + 12, 18, 7, 1.6)
	Clock.go(1.5, function(a)
		if self.gone then
			return
		end
		c.lift = -h * (1 - Ease.out5(a))
		c.shake = 0.12 * (1 - a)
	end, function()
		if self.gone then
			return
		end
		c.lift, c.shake = 0, 0
		Snd.at("boss_land", "boom", 0.55, 0.9)
		Vfx.burst(at + UP * 3, "dust", 50, Color3.fromRGB(200, 210, 240), 3)
		for i = 1, 3 do
			Vfx.ring(CFrame.new(at + UP * (h * 0.2 * i)), r, r + 30, 0.6 + i * 0.12, if i == 2 then PALE else FIRE)
		end
		for n = 1, FLAMES do
			Vfx.star(self:flame(n), 9, 0.4, PALE, 8)
		end
	end)
	local fire, stopFire = Vfx.stream(CFrame.new(at + UP * 2), "fire", 60, FIRE, 2.4, V(r * 4, 2, r * 3))
	fire.Name = "WorldFire"
	self.stopFire = stopFire
	return self
end

function Boss:flame(n: number): Vector3
	local list = self.flames[n]
	return if list then self.creature.puppet.parts[list[1]].Position else self.creature:center()
end

-- Nine flames are the health: they go out one after the other, from both ends of the fan towards the middle.
local ORDER = { 1, 9, 2, 8, 3, 7, 4, 6, 5 }
function Boss:setHealth(fraction: number)
	self.health = fraction
	local want = math.clamp(math.ceil(fraction * FLAMES - 1e-6), 0, FLAMES)
	if want == self.lit then
		return
	end
	local puppet = self.creature.puppet
	for i, n in ORDER do
		local on = i > FLAMES - want
		local was = i > FLAMES - self.lit
		if on ~= was then
			if not on then
				Vfx.shards(self:flame(n), { shape = "spark", count = 14, color = FIRE, color2 = WHITE, speed = 26, gravity = 12, size = 1.5, life = 0.7 })
				Snd.at("boss_flame", "tick", 0.5, 0.5)
			end
			for _, k in self.flames[n] or {} do
				puppet.base[k] = if on then 0 else 1
				puppet.parts[k].Transparency = puppet.base[k]
			end
		end
	end
	self.lit = want
end

-- The hunter in the middle of a leap, for a leap that is cut off.
local leaping: any = nil
function WorldBoss.abort()
	local rig = leaping
	leaping = nil
	if rig then
		local held = Weapons.held(rig.character)
		if held then
			held.rush = 1
		end
		rig:release()
	end
end

-- One leap at its chest and back again, short enough to do every two seconds.
function Boss:strike(q: { character: Model, weapon: string, quality: string })
	local char, c = q.character, self.creature
	local color = Weapons.color[q.weapon] or WHITE
	local perfect = q.quality == "perfect"
	local root = char:FindFirstChild("HumanoidRootPart") :: BasePart
	Weapons.equip(char, q.weapon)
	local rig = Rig.new(char)
	leaping = rig
	local from = root.Position - UP * rig.hip
	local ok, err = xpcall(function()
		local away = ((from - self.position) * V(1, 0, 1))
		local out = if away.Magnitude > 1 then away.Unit else Layout.WORLD_BOSS.LookVector
		local side = out:Cross(UP)
		local chest = self.position + UP * self.height * 0.4 + out * (self.radius + 2)
		local function towards(p: Vector3): CFrame
			return CFrame.lookAt(p, p - out)
		end
		Stage.begin()
		local held = Weapons.held(char)
		if held then
			held.rush = 14
		end
		rig:place(towards(from))
		rig:pose(Strikes.POSE.crouch, 0.1)
		Stage.shot(function(t)
			local a = Ease.both(math.clamp(t / 0.5, 0, 1))
			local eye = from:Lerp(chest, a * 0.55) + out * (13 + 4 * a) + side * 7 + UP * 4
			return CFrame.lookAt(eye, (from + UP * 6):Lerp(chest, 0.35 + 0.5 * a)), 72 + 10 * a
		end)
		Clock.wait(0.12)
		Vfx.burst(from + UP * 0.5, "dust", 14, Color3.fromRGB(210, 210, 235), 0.8)
		Snd.at(Snd.name(weapon, "swing"), "whoosh", 0.7, 0.8)
		rig:pose(Strikes.POSE.overhead, 0.12)
		Clock.run(0.26, function(a)
			rig:place(towards(from:Lerp(chest, Ease.both(a)) + UP * math.sin(a * math.pi) * 9))
		end)
		rig:pose(Strikes.POSE.slam, 0.04)
		local power = if perfect then 1.5 else 1
		Snd.at(if perfect then "boss_hit_perfect" else "boss_hit", "boom", if perfect then 0.9 else 1.3, 0.8)
		Vfx.slash(CFrame.lookAt(chest, chest - out) * CFrame.Angles(0, 0, math.rad(rnd:NextNumber(-55, 55))), 15 * power, 0.32, color, "slash", 2)
		Vfx.star(chest, 13 * power, 0.32, WHITE, 8)
		Vfx.ring(CFrame.lookAt(chest, chest + out) * CFrame.Angles(math.rad(90), 0, 0), 1, 20 * power, 0.4, color)
		Vfx.shards(chest, { shape = "petal", count = if perfect then 34 else 18, color = color, color2 = self.pale or PALE, speed = 40, up = 12, gravity = 14, size = 1.1, life = 1.1 })
		Stage.flash(WHITE, 0.01, 0.12)
		Stage.shake(0.6 * power)
		Stage.punch(12 * power)
		c:play("shrug")
		if self.onHit then
			self:onHit(chest, power)
		end
		c:flood(WHITE, 0.15)
		Clock.later(0.09, function()
			c:flood(nil)
		end)
		Clock.freeze(if perfect then 0.08 else 0.04)
		if perfect then
			for _ = 1, 4 do
				Vfx.bolt(chest + Vfx.dir() * 3, chest + Vfx.dir() * rnd:NextNumber(12, 22), 0.4, color, 0.25, 3)
			end
		end
		rig:pose(Strikes.POSE.bounce, 0.1)
		Clock.run(0.4, function(a)
			rig:place(towards(chest:Lerp(from, Ease.both(a)) + UP * math.sin(a * math.pi) * 7))
		end)
		rig:pose(Strikes.POSE.hero, 0.12)
		Vfx.burst(from + UP * 0.4, "dust", 10, Color3.fromRGB(210, 210, 235), 0.6)
		if held then
			held.rush = 1
		end
	end, debug.traceback)
	rig:place(CFrame.lookAt(from, V(self.position.X, from.Y, self.position.Z)))
	leaping = nil
	rig:release()
	Stage.finish(0)
	if not ok then
		error(err)
	end
end

base.strike = Boss.strike

function Boss:clean()
	self.gone = true
	if self.stopFire then
		self.stopFire()
		self.stopFire = nil
	end
	mood(false, 2.5)
end

-- The last flame dies, it bows, and bursts into foxfire that rains over the village.
function Boss:fall()
	local c, at, h, r = self.creature, self.position, self.height, self.radius
	self:setHealth(0)
	self:clean()
	c.lift = 0
	Snd.at("boss_dying", "rush", 0.7, 0.6, 1.4)
	c.extra = function(p)
		p.head = CFrame.Angles(math.rad(-34), 0, 0)
		p.neck = CFrame.Angles(math.rad(-16), 0, 0)
	end
	Clock.run(1.0, function(a)
		c.shake = 0.1 + 0.25 * a
		c:flood(WHITE, 1 - 0.9 * Ease.inn(a))
		c.squash = V(1 + 0.05 * a, 1 - 0.1 * a, 1 + 0.05 * a)
	end)
	local M = at + UP * h * 0.45
	Snd.at("boss_fall", "boom", 0.45, 1)
	c:play("hidden")
	Vfx.play("beam", 1.6, { color = FIRE, trans = 0.3 }, function(a)
		local s = (r + 6) * (1 - a) ^ 1.5
		return CFrame.new(at - UP * 2), V(s, 320, s), 0.25 + 0.7 * a
	end)
	for i = 1, 5 do
		Clock.later((i - 1) * 0.12, function()
			Vfx.ring(CFrame.new(at + UP * (2 + i * h * 0.12)), r, Layout.WORLD_ARENA * (0.4 + 0.12 * i), 0.8, if i % 2 == 0 then RED else FIRE, "ringFat", 1)
		end)
	end
	Vfx.star(M, h, 0.6, PALE, 8)
	Vfx.shards(M, { shape = "petal", count = 90, color = FIRE, color2 = WHITE, speed = 95, up = 60, gravity = 22, drag = 1.2, size = 2.6, life = 3.2, spread = r })
	Vfx.shards(M, { shape = "petal", count = 50, color = RED, color2 = Color3.fromRGB(255, 214, 90), speed = 70, up = 40, gravity = 16, drag = 1.4, size = 2.2, life = 3, spread = r })
	Vfx.burst(at + UP * 2, "dust", 60, Color3.fromRGB(210, 220, 250), 3)
	Clock.wait(1.5)
	c:destroy()
end

-- Nobody was quick enough: it turns to smoke and is gone.
function Boss:leave()
	local c, at, h = self.creature, self.position, self.height
	self:clean()
	Snd.at("boss_leave", "rush", 0.8, 0.5, 1.4)
	local smoke, stop = Vfx.stream(CFrame.new(at + UP * h * 0.3), "dust", 90, Color3.fromRGB(150, 170, 230), 3, V(40, h * 0.6, 24))
	smoke.Name = "WorldSmoke"
	Clock.wait(0.7)
	Clock.run(1.1, function(a)
		c.grow = 1 - Ease.inn(a) + 0.001
		c.lift = h * 0.25 * a
	end)
	stop()
	c:destroy()
end

return WorldBoss
