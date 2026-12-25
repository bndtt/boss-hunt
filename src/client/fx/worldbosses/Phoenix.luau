-- The Phoenix: a falling star that lands as a giant firebird. Its ten great wing feathers are its health and burn out one by
-- one. Beaten, it falls to ash and rises again, small and gold; unbeaten, it simply flies off.
local fx = script.Parent.Parent
local Clock = require(fx.Clock)
local Creatures = require(fx.Creatures)
local Snd = require(fx.Snd)
local Stage = require(fx.Stage)
local Vfx = require(fx.Vfx)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Tune = require(shared:WaitForChild("Tune"))

local Ease = Clock.Ease
local V, UP, WHITE = Vector3.new, Vector3.yAxis, Color3.new(1, 1, 1)
local FIRE, GOLD, CRIMSON, TEAL = Color3.fromRGB(255, 110, 30), Color3.fromRGB(255, 205, 90), Color3.fromRGB(235, 40, 60), Color3.fromRGB(60, 235, 215)
local ASH, SMOKE, DUSK = Color3.fromRGB(62, 54, 64), Color3.fromRGB(110, 98, 108), Color3.fromRGB(255, 165, 130)
local rnd = Vfx.rnd
local FEATHERS = 10

local function A(x: number, y: number, z: number): CFrame
	return CFrame.fromOrientation(math.rad(x), math.rad(y), math.rad(z))
end
-- up = 1 wings straight up, -1 wings pressed down
local function wings(p: { [string]: CFrame }, up: number)
	local a = up * 26 - 16
	p.wingR, p.wingL = A(0, 0, a), A(0, 0, -a)
	p.wingBR, p.wingBL = A(0, 0, up * 16), A(0, 0, -up * 16)
end

local Phoenix = {}
Phoenix.__index = Phoenix
local Scene = {}

function Scene.warn(base: any, seconds: number)
	base.mood(true, 2, DUSK)
	local mine = base.token()
	for i = 0, 2 do
		task.delay(i * 1.3, function()
			Snd.play("boom", 2.1, 0.5)
			Vfx.ring(Layout.BELL * CFrame.new(0, 8, 0) * CFrame.Angles(math.rad(90), 0, 0), 2, 22, 1, GOLD)
		end)
	end
	-- a new star circles over the place, lower and brighter as the time runs out
	local at = Layout.WORLD_BOSS.Position
	local started, nextAt = Clock.t, 0
	local star = Vfx.shape("star8", CFrame.new(at + UP * 190), 0.1, { color = GOLD })
	local tail, stopTail = Vfx.stream(CFrame.new(at + UP * 190), "fire", 90 * Tune.get("phoenixEmbers"), FIRE, 2.2)
	Clock.each(function()
		local age = Clock.t - started
		if age > seconds or base.token() ~= mine then
			stopTail()
			star:Destroy()
			return true
		end
		local near = age / seconds
		local turn, wide = age * (0.7 + 1.1 * near), 70 - 45 * near
		local spot = at + V(math.cos(turn) * wide, 190 - 70 * near, math.sin(turn) * wide)
		tail.CFrame = CFrame.new(spot)
		Vfx.set(star, CFrame.new(spot) * workspace.CurrentCamera.CFrame.Rotation * CFrame.Angles(0, 0, age * 2), 5 + 9 * near + math.sin(age * 9))
		if age > nextAt then
			-- embers it sheds land where it will stand
			nextAt = age + 0.7 - 0.5 * near
			local a, r = rnd:NextNumber(0, 6.28), rnd:NextNumber(4, 40)
			local ground = at + V(math.cos(a) * r, 0, math.sin(a) * r)
			local spin = rnd:NextNumber(0, 6)
			Vfx.play("petal", 1.1, { color = if rnd:NextNumber() < 0.3 then GOLD else FIRE }, function(k)
				return CFrame.new(spot:Lerp(ground, k * k)) * CFrame.Angles(spin + k * 7, k * 4, 0), 2.4 + near
			end)
			Clock.later(1.1, function()
				if base.token() == mine then
					Vfx.burst(ground + UP, "fire", 8, FIRE, 1.2 + near)
					Vfx.ring(CFrame.new(ground + UP * 0.3), 0.5, 5 + 5 * near, 0.5, GOLD)
				end
			end)
			if near > 0.6 then
				Stage.shake(0.12 * near)
			end
		end
		return
	end)
	task.delay(seconds + 6, function()
		if base.token() == mine then
			base.mood(false, 2)
		end
	end)
end

function Scene.show(base: any): any
	local c = Creatures.build("Phoenix", {})
	local at = Layout.WORLD_BOSS.Position
	local self = setmetatable({
		base = base, strike = base.strike, pale = GOLD,
		creature = c, model = c.model, position = at, height = c.height, radius = c.radius, health = 1, lit = FEATHERS, awake = 0,
		gone = false, feathers = {} :: { [number]: { number } }, hurtAt = -9, hurtBy = 0, stance = nil :: number?,
	}, Phoenix)
	-- from the outermost feather of each wing inwards
	for i, piece in c.puppet.asset.pieces do
		local n, side = piece.seg:match("^lit(%d)([RL])$")
		if n then
			local order = (5 - (tonumber(n) :: number)) * 2 + (if side == "R" then 1 else 2)
			self.feathers[order] = self.feathers[order] or {}
			table.insert(self.feathers[order], i)
		end
	end
	self:kindle(true)
	c.extra = function(p)
		local since = Clock.t - self.hurtAt
		if since < 0.5 then
			local k = math.sin(since / 0.5 * math.pi) * self.hurtBy
			wings(p, 0.6 + 0.5 * k)
			p.neckA, p.neckB = A(9 * k, 0, 0), A(12 * k, 0, 0)
			p.head, p.jaw, p.crest = A(14 * k, 0, 0), A(-24 * k, 0, 0), A(-22 * k, 0, 0)
		end
		if self.stance then
			wings(p, self.stance)
		end
	end
	base.mood(true, 1.2, DUSK)

	local h, r = c.height, c.radius
	local home = Layout.WORLD_BOSS
	local from = home * CFrame.new(0, 210, 130)
	c:setCFrame(from)
	self.stance = 1.1
	local dive = Tune.get("phoenixDive")
	Snd.play("rush", 0.6, 0.8, dive + 0.4)
	local comet, stopComet = Vfx.stream(from, "fire", 200 * Tune.get("phoenixEmbers"), FIRE, 5, V(r, r, r))
	Clock.go(dive, function(a)
		if self.gone then
			return
		end
		local k = Ease.inn(a)
		c:setCFrame(from:Lerp(home, k) * A(-34 * (1 - k), 0, 0))
		comet.CFrame = c.cf * CFrame.new(0, h * 0.4, 0)
	end, function()
		stopComet()
		if self.gone then
			return
		end
		c:setCFrame(home)
		Snd.play("boom", 0.5, 1)
		Stage.shake(0.7)
		Vfx.burst(at + UP * 3, "dust", 50, SMOKE, 3)
		Vfx.burst(at + UP * 4, "fire", 60, FIRE, 5)
		Vfx.ring(CFrame.new(at + UP * 0.4), 4, Layout.WORLD_ARENA, 1.1, FIRE, "ringFat", 1)
		for i = 1, 3 do
			Vfx.ring(CFrame.new(at + UP * (h * 0.2 * i)), r, r + 30, 0.6 + i * 0.12, if i == 2 then GOLD else CRIMSON)
		end
		-- it folds over the crater, then throws the wings open and the feathers catch fire
		Clock.go(0.75, function(a)
			self.stance = if a < 0.4 then 1.1 - 1.9 * Ease.out(a / 0.4) else -0.8 + 2 * Ease.back((a - 0.4) / 0.6)
			if a > 0.45 then
				self.awake = math.min(FEATHERS, math.ceil((a - 0.45) / 0.5 * FEATHERS))
				self:kindle()
			end
		end, function()
			self.stance = nil
			self.awake = FEATHERS
			self:kindle()
			Snd.play("rush", 1.3, 0.5, 0.8)
		end)
	end)
	local embers, stopFire = Vfx.stream(CFrame.new(at + UP * h * 0.55), "fire", 45 * Tune.get("phoenixEmbers"), FIRE, 2.2, V(h * 0.9, h * 0.5, 14))
	embers.Name = "WorldFire"
	self.stopFire = stopFire
	return self
end

function Phoenix:clean()
	self.gone = true
	if self.stopFire then
		self.stopFire()
		self.stopFire = nil
	end
	self.base.mood(false, 2.5)
end

function Phoenix:feather(n: number): Vector3
	local list = self.feathers[n]
	return if list then self.creature.puppet.parts[list[1]].Position else self.creature:center()
end

-- Shows as many burning feathers as its health and its arrival allow; under each one lies a charred quill.
function Phoenix:kindle(quiet: boolean?)
	local puppet = self.creature.puppet
	local want = math.min(self.lit, self.awake)
	for n, list in self.feathers do
		local on = n > FEATHERS - want
		local was = puppet.base[list[1]] < 1
		if on ~= was then
			for _, k in list do
				puppet.base[k] = if on then 0 else 1
				puppet.parts[k].Transparency = puppet.base[k]
			end
			if not quiet then
				local spot = self:feather(n)
				if on then
					Vfx.star(spot, 10, 0.35, GOLD, 8)
					Snd.play("tick", 1.1 + n * 0.05, 0.3, 1)
				else
					Vfx.shards(spot, { shape = "petal", count = 12, color = FIRE, color2 = SMOKE, speed = 24, gravity = 14, drag = 1.6, size = 1.7, life = 1.2, spread = 5 })
					Vfx.burst(spot, "dust", 5, SMOKE, 1)
					Snd.play("tick", 0.5, 0.5)
				end
			end
		end
	end
end

function Phoenix:setHealth(fraction: number)
	self.health = fraction
	self.lit = math.clamp(math.ceil(fraction * FEATHERS - 1e-6), 0, FEATHERS)
	self:kindle()
end

-- Called by the shared leap at the moment of the hit.
function Phoenix:onHit(chest: Vector3, power: number)
	self.hurtAt, self.hurtBy = Clock.t, math.min(1, power / 1.5)
	Snd.play("whoosh", 0.45, 0.6)
	Vfx.shards(chest, { shape = "petal", count = math.floor(12 * power), color = CRIMSON, color2 = GOLD, speed = 34, up = 16, gravity = 9, drag = 1.6, size = 1.8, life = 1.6, spread = 4 })
end

-- Up into the sky with strong beats. The caller decides its size and light.
function Phoenix:flyOff(high: number)
	local c, at, h = self.creature, self.position, self.height
	local trail, stop = Vfx.stream(CFrame.new(at), "fire", 150 * Tune.get("phoenixEmbers"), GOLD, 3.4, V(10, 4, 10))
	local seconds = Tune.get("phoenixFlight")
	local beats = 0
	Clock.run(seconds, function(a)
		local turn = a * seconds * 1.7
		self.stance = math.cos(turn * math.pi * 2)
		if math.floor(turn + 0.5) > beats then
			beats += 1
			Snd.play("whoosh", 0.5, 0.7)
			Vfx.ring(CFrame.new(at + UP * (c.lift + 2)), 2, 26 * (0.4 + c.grow), 0.5, GOLD, "ringFat", 0.8)
		end
		c.lift = high * a ^ 2.4
		c:setCFrame(Layout.WORLD_BOSS * CFrame.Angles(0, 2.4 * a * a, 0))
		trail.CFrame = CFrame.new(at + UP * (c.lift + h * 0.3 * c.grow))
		if a > 0.85 then
			c.grow *= 0.86
		end
	end)
	stop()
	Vfx.star(at + UP * high, 40, 0.5, WHITE, 8)
end

function Phoenix:fall()
	local c, at, h, r = self.creature, self.position, self.height, self.radius
	self.awake = FEATHERS
	self:setHealth(0)
	self:clean()
	c:setCFrame(Layout.WORLD_BOSS)
	c.lift = 0
	-- a last cry with the wings thrown up
	Snd.play("rush", 0.7, 0.6, 1.4)
	c.extra = function(p)
		p.neckA, p.neckB, p.head = A(10, 0, 0), A(14, 0, 0), A(22, 0, 0)
		p.jaw, p.crest = A(-26, 0, 0), A(-24, 0, 0)
		wings(p, self.stance or 0)
	end
	Clock.run(0.8, function(a)
		self.stance = 1.3 * Ease.back(a)
		c.shake = 0.1 + 0.2 * a
		c:flood(FIRE, 1 - 0.75 * Ease.inn(a))
	end)
	-- burnt out: it sinks together into a heap of ash
	c.shake = 0
	c:flood(nil)
	c.puppet:light(ASH, Enum.Material.SmoothPlastic)
	c.still = true
	Snd.play("boom", 0.7, 0.8)
	Vfx.play("beam", 0.9, { color = FIRE, trans = 0.3 }, function(a)
		local s = (r + 8) * (1 - a) ^ 1.5
		return CFrame.new(at - UP * 2), V(s, 200, s), 0.25 + 0.7 * a
	end)
	Vfx.shards(at + UP * h * 0.6, { shape = "petal", count = 50, color = ASH, color2 = SMOKE, material = Enum.Material.SmoothPlastic, speed = 30, up = 8, gravity = 20, drag = 1.4, size = 2.2, life = 2, spread = h * 0.45, floor = at.Y + 0.3 })
	Clock.run(0.7, function(a)
		local k = Ease.inn(a)
		self.stance = 1.3 - 2.6 * k
		c.squash = V(1 - 0.35 * k, 1 - 0.9 * k, 1 - 0.35 * k)
	end)
	Snd.play("thump", 0.5, 0.9)
	Vfx.burst(at + UP * 2, "dust", 45, SMOKE, 3)
	-- silence, and a heart that still glows
	local ash = Tune.get("phoenixAsh")
	local thuds = 0
	Clock.run(ash, function(a)
		local beat = math.max(0, math.sin(a * math.pi * 4)) ^ 3
		if math.floor(a * 2 + 0.75) > thuds then
			thuds += 1
			Snd.play("thump", 0.7 + 0.25 * thuds, 0.7)
			Vfx.burst(at + UP * 4, "mote", 14, GOLD, 3)
		end
		c:flood(FIRE, 1 - (0.35 + 0.4 * a) * beat)
	end)

	-- and it rises again, young and golden
	Stage.shake(0.8)
	Snd.play("boom", 0.45, 1)
	c.puppet:light(nil)
	c.still = false
	c.squash = Vector3.one
	c.grow = Tune.get("phoenixReborn")
	self.lit = FEATHERS
	self:kindle(true)
	c:flood(GOLD, 0.1)
	Clock.go(1.2, function(a)
		c:flood(GOLD, 0.1 + 0.8 * a)
	end)
	Vfx.play("beam", 1.6, { color = GOLD, trans = 0.3 }, function(a)
		local s = (r + 4) * (1 - a) ^ 1.5
		return CFrame.new(at - UP * 2), V(s, 320, s), 0.25 + 0.7 * a
	end)
	for i = 1, 5 do
		Clock.later((i - 1) * 0.12, function()
			Vfx.ring(CFrame.new(at + UP * (2 + i * h * 0.12)), r, Layout.WORLD_ARENA * (0.4 + 0.12 * i), 0.8, if i % 2 == 0 then TEAL else FIRE, "ringFat", 1)
		end)
	end
	Vfx.star(at + UP * h * 0.3, h, 0.6, GOLD, 8)
	Vfx.shards(at + UP * 6, { shape = "petal", count = 90, color = GOLD, color2 = CRIMSON, speed = 95, up = 60, gravity = 20, drag = 1.2, size = 2.6, life = 3.2, spread = r })
	Vfx.shards(at + UP * 4, { shape = "petal", count = 30, color = ASH, color2 = TEAL, speed = 60, up = 30, gravity = 22, drag = 1.4, size = 2, life = 2.4, spread = r })
	self:flyOff(260)
	c:destroy()
end

-- Nobody was quick enough: it beats its wings and flies on.
function Phoenix:leave()
	local c, at = self.creature, self.position
	self:clean()
	c:setCFrame(Layout.WORLD_BOSS)
	c.lift = 0
	c.extra = function(p)
		wings(p, self.stance or 0)
		p.neckB, p.head = A(-8, 0, 0), A(16, 0, 0)
	end
	Snd.play("rush", 0.8, 0.5, 1.4)
	Clock.run(0.6, function(a)
		self.stance = 1.2 * Ease.both(a)
		c.squash = V(1, 1 - 0.08 * math.sin(a * math.pi), 1)
	end)
	c.squash = Vector3.one
	Vfx.burst(at + UP * 2, "dust", 50, SMOKE, 3)
	self:flyOff(240)
	c:destroy()
end

return Scene
