-- The Thunder God: called down by bolts, drops out of the sky, and lights its eight drums one by one. They are its
-- health: one goes dark for every eighth. fx/WorldBoss calls this and lends it `base`: the sky and the player's leap.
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
local VOLT, VIOLET, CLOUD = Color3.fromRGB(255, 214, 50), Color3.fromRGB(170, 110, 255), Color3.fromRGB(150, 145, 190)
local SKY = Color3.fromRGB(150, 130, 225)
local ID = "ThunderGod"
local DRUMS = 8
-- the outer drums die first, so the last light is the pair over its head
local ORDER = { 1, 8, 2, 7, 3, 6, 4, 5 }
local rnd = Vfx.rnd

local function turn(x: number, z: number?): CFrame
	return CFrame.Angles(math.rad(x), 0, math.rad(z or 0))
end

local function round(at: Vector3, near: number, far: number): Vector3
	local a, r = rnd:NextNumber(0, math.pi * 2), rnd:NextNumber(near, far)
	return at + V(math.cos(a) * r, 0, math.sin(a) * r)
end

-- From the clouds to the ground, with the mark it leaves.
local function skyBolt(spot: Vector3, width: number, color: Color3)
	local lean = V(rnd:NextNumber(-22, 22), 0, rnd:NextNumber(-22, 22))
	Vfx.bolt(spot + lean + UP * 130, spot, width, color, 0.28, 3)
	Vfx.ring(CFrame.new(spot + UP * 0.4), 1, 9 + width * 9, 0.45, color, "ringFat", 1)
	Vfx.burst(spot + UP, "spark", 10, color, 1.2)
end

local Scene = {}

function Scene.warn(base: any, seconds: number)
	local mine = base.mood(true, 2, SKY)
	local at = Layout.WORLD_BOSS.Position
	-- a drum far away that comes closer: the strokes and the bolts get faster together
	local started, nextAt = Clock.t, 0
	Clock.each(function()
		local age = Clock.t - started
		if age > seconds or base.token() ~= mine then
			return true
		end
		if age > nextAt then
			local near = age / seconds
			nextAt = age + 1.5 - 1.15 * near
			Snd.play("boom", 0.75 - 0.2 * near, 0.25 + 0.4 * near)
			for _ = 1, math.floor((1 + near * 1.5) * Tune.get("thunderBolts") + 0.5) do
				skyBolt(round(at, 4, 50 - 40 * near), 0.5 + 0.7 * near, if rnd:NextNumber() < 0.5 then VOLT else VIOLET)
			end
			if near > 0.6 then
				Stage.shake(0.14 * near)
			end
		end
		return
	end)
	Vfx.ring(Layout.BELL * CFrame.new(0, 8, 0) * CFrame.Angles(math.rad(90), 0, 0), 2, 22, 1, VOLT)
	-- it may never come, for example when the server has emptied
	task.delay(seconds + 6, function()
		if base.token() == mine then
			base.mood(false, 2)
		end
	end)
end

local Boss = {}
Boss.__index = Boss

function Scene.show(base: any): any
	local c = Creatures.build(ID, {})
	local at = Layout.WORLD_BOSS.Position
	c:setCFrame(Layout.WORLD_BOSS)
	local self = setmetatable({
		base = base, creature = c, model = c.model, position = at, height = c.height, radius = c.radius, pale = VOLT,
		want = DRUMS, ready = 0, on = {} :: { [number]: boolean }, lights = {} :: { [number]: { number } }, hurt = 0, tired = 0, gone = false,
	}, Boss)
	for i, piece in c.puppet.asset.pieces do
		local n = tonumber(piece.seg:match("^light(%d)$"))
		if n then
			self.lights[n] = self.lights[n] or {}
			table.insert(self.lights[n], i)
			c.puppet.base[i], c.puppet.parts[i].Transparency = 1, 1
		end
	end
	c.extra = function(p)
		local k, tired = self.hurt, self.tired
		if k > 0 then
			p.torso = (p.torso or CFrame.identity) * turn(9 * k)
			p.head = (p.head or CFrame.identity) * turn(15 * k)
			p.jaw = turn(-22 * k)
			p.hoop = (p.hoop or CFrame.identity) * turn(-8 * k, 5 * k)
		end
		if tired > 0 then
			-- both sticks sink and the head follows
			p.torso, p.head, p.jaw = turn(-14 * tired), turn(-24 * tired), turn(-10 * tired)
			p.armR, p.armL = turn(-6 * tired, -9 * tired), turn(-6 * tired, 9 * tired)
			p.foreR, p.foreL = turn(-34 * tired), turn(-34 * tired)
			p.hoop = turn(12 * tired, 4 * tired)
		end
	end
	base.mood(true, 1.2, SKY)

	local h, r = c.height, c.radius
	local drop = Tune.get("thunderDrop")
	c.lift = h * 3
	Snd.play("rush", 0.5, 0.8, drop + 0.6)
	for i = 0, 2 do
		Clock.later(i * drop * 0.3, function()
			if not self.gone then
				skyBolt(at + V((i - 1) * 9, 0, 0), 2, if i == 1 then VOLT else VIOLET)
			end
		end)
	end
	Clock.go(drop, function(a)
		if not self.gone then
			c.lift = h * 3 * (1 - Ease.inn(a))
		end
	end, function()
		if self.gone then
			return
		end
		c.lift = 0
		Snd.play("boom", 0.42, 1)
		Snd.play("thump", 0.5, 1)
		Stage.shake(0.7)
		Vfx.fangs(at, r + 12, 16, 7, 1.6)
		Vfx.burst(at + UP * 3, "dust", 50, CLOUD, 3)
		for i = 1, 3 do
			Vfx.ring(CFrame.new(at + UP * 0.4 * i), r, Layout.WORLD_ARENA * (0.45 + 0.18 * i), 0.6 + i * 0.12, if i == 2 then WHITE else VOLT, "ringFat", 1)
		end
		self:wake()
	end)
	local cloud, stopCloud = Vfx.stream(CFrame.new(at + UP * 2), "dust", 14, CLOUD, 1.8, V(r * 3, 2, r * 3))
	cloud.Name = "WorldFire"
	self.stopCloud = stopCloud
	return self
end

-- A roll over all eight drums, each a little higher than the one before, and then its storm goes on by itself.
function Boss:wake()
	for n = 1, DRUMS do
		Clock.later(0.25 + n * Tune.get("thunderRoll"), function()
			if self.gone then
				return
			end
			self.ready = n
			self:lamps()
			if self.on[n] then
				Snd.play("thump", 0.7 + n * 0.08, 0.7)
				Vfx.star(self:drum(n), 13, 0.35, VOLT, 8)
			end
		end)
	end
	local c = self.creature
	local function landed(): number
		return math.floor(c.t / Creatures.beat() + 1 - Creatures.BEAT_HIT)
	end
	local beats, nextArc = landed(), Clock.t + 2
	Clock.each(function()
		if self.gone then
			return true
		end
		self.hurt = math.max(0, self.hurt - Clock.dt * 2.6)
		-- the arms beat a drum on their own time; lightning answers when the stick lands
		local count = landed()
		if count ~= beats then
			beats = count
			local n = if count % 2 == 0 then 2 else 7
			if next(self.on) then
				Snd.play("boom", 0.9, 0.35)
				Vfx.ring(CFrame.lookAt(self:drum(n), self:drum(n) + Layout.WORLD_BOSS.LookVector) * CFrame.Angles(math.rad(90), 0, 0), 3, 13, 0.4, VOLT)
				for _ = 1, math.floor(Tune.get("thunderBolts") + 0.5) do
					skyBolt(round(self.position, self.radius + 14, Layout.WORLD_ARENA - 4), 0.8, VOLT)
				end
			end
		end
		if Clock.t > nextArc then
			nextArc = Clock.t + rnd:NextNumber(1, 2.2)
			local n = rnd:NextInteger(1, DRUMS - 1)
			if self.on[n] and self.on[n + 1] and Tune.get("thunderBolts") > 0 then
				Vfx.bolt(self:drum(n), self:drum(n + 1), 0.4, VOLT, 0.2)
			end
		end
		return
	end)
end

function Boss:drum(n: number): Vector3
	local list = self.lights[n]
	return if list then self.creature.puppet.parts[list[1]].Position else self.creature:center()
end

function Boss:lamps()
	local puppet = self.creature.puppet
	for i, n in ORDER do
		local on = n <= self.ready and i > DRUMS - self.want
		if on ~= (self.on[n] == true) then
			self.on[n] = if on then true else nil
			for _, k in self.lights[n] or {} do
				puppet.base[k] = if on then 0 else 1
				puppet.parts[k].Transparency = puppet.base[k]
			end
			if not on then
				Vfx.shards(self:drum(n), { shape = "spark", count = 14, color = VOLT, color2 = WHITE, speed = 28, gravity = 16, size = 1.6, life = 0.7 })
				Vfx.burst(self:drum(n), "dust", 6, CLOUD, 1)
				Snd.play("thump", 0.45, 0.9)
			end
		end
	end
end

function Boss:setHealth(fraction: number)
	self.want = math.clamp(math.ceil(fraction * DRUMS - 1e-6), 0, DRUMS)
	self:lamps()
end

function Boss:strike(q: { character: Model, weapon: string, quality: string })
	-- when the leap lands, see WorldBoss.strike
	Clock.later(0.4, function()
		if not self.gone then
			self.hurt = if q.quality == "perfect" then 1 else 0.7
		end
	end)
	self.base.strike(self, q)
end

function Boss:clean()
	self.gone = true
	self.hurt = 0
	if self.stopCloud then
		self.stopCloud()
		self.stopCloud = nil
	end
	self.base.mood(false, 2.5)
end

-- The last drum goes dark, the sticks sink, and the storm takes it back: every bolt that is left strikes the giant.
function Boss:fall()
	local c, at, h, r = self.creature, self.position, self.height, self.radius
	self:setHealth(0)
	self:clean()
	c.lift = 0
	Snd.play("rush", 0.6, 0.6, 1.6)
	Clock.run(0.7, function(a)
		self.tired = Ease.both(a)
	end)
	local M = at + UP * h * 0.45
	for i = 1, 5 do
		local spot = at + V(rnd:NextNumber(-r, r), h * rnd:NextNumber(0.45, 0.95), rnd:NextNumber(-r, r) * 0.6)
		Vfx.bolt(spot + V(rnd:NextNumber(-30, 30), 110, rnd:NextNumber(-30, 30)), spot, 1 + i * 0.25, if i % 2 == 0 then VIOLET else VOLT, 0.25, 3)
		Vfx.star(spot, 12 + i * 3, 0.25, WHITE, 8)
		Snd.play("boom", 1.3 - i * 0.12, 0.5)
		c.shake = 0.08 + 0.05 * i
		c:flood(WHITE, 1 - 0.17 * i)
		Clock.wait(0.24 - 0.03 * i)
	end
	Snd.play("boom", 0.4, 1)
	c:play("hidden")
	Vfx.play("beam", 1.5, { color = VOLT, trans = 0.3 }, function(a)
		local s = (r + 5) * (1 - a) ^ 1.5
		return CFrame.new(at - UP * 2), V(s, 320, s), 0.25 + 0.7 * a
	end)
	for i = 1, 4 do
		Clock.later((i - 1) * 0.13, function()
			Vfx.ring(CFrame.new(at + UP * (2 + i * h * 0.13)), r, Layout.WORLD_ARENA * (0.4 + 0.14 * i), 0.8, if i % 2 == 0 then VIOLET else VOLT, "ringFat", 1)
		end)
	end
	Vfx.star(M, h, 0.6, WHITE, 8)
	Vfx.shards(M, { shape = "spark", count = 70, color = VOLT, color2 = WHITE, speed = 95, up = 60, gravity = 26, drag = 1.2, size = 3, life = 3, spread = r })
	Vfx.shards(M, { shape = "petal", count = 40, color = VIOLET, color2 = CLOUD, speed = 70, up = 40, gravity = 18, drag = 1.4, size = 2.4, life = 3, spread = r })
	Vfx.burst(at + UP * h * 0.4, "dust", 60, CLOUD, 3)
	Clock.wait(1.6)
	c:destroy()
end

-- Nobody was quick enough: one last beat, and it rides a bolt back into the clouds.
function Boss:leave()
	local c, at, h = self.creature, self.position, self.height
	self:clean()
	Snd.play("rush", 0.8, 0.5, 1.6)
	local cloud, stop = Vfx.stream(CFrame.new(at + UP * h * 0.2), "dust", 80, CLOUD, 3, V(36, h * 0.4, 24))
	cloud.Name = "WorldSmoke"
	Clock.wait(0.6)
	skyBolt(at, 2.4, VOLT)
	Snd.play("boom", 0.6, 0.7)
	Clock.run(0.8, function(a)
		c.lift = h * 4 * Ease.inn(a)
		c.grow = 1 - 0.6 * Ease.inn(a)
	end)
	stop()
	c:destroy()
end

return Scene
