-- The creatures: posed from code, so there is no animation upload.
local Clock = require(script.Parent.Clock)
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local Vfx = require(script.Parent.Vfx)

local Creatures = {}
-- long = nose to tail, span = middle to wing tip, where that is much more than the radius says
local INFO: { [string]: { height: number, radius: number, burst: Color3, base: number?, long: number?, span: number? } } = {
	JellySpirit = { height = 5.9, radius = 2.4, burst = Color3.fromRGB(90, 240, 230) },
	WildBoar = { height = 8.8, radius = 3.4, base = 0.84, burst = Color3.fromRGB(255, 150, 80) },
	BambooBear = { height = 14.3, radius = 4.6, base = 0.86, burst = Color3.fromRGB(170, 235, 110) },
	MoonWolf = { height = 8.8, radius = 3.4, burst = Color3.fromRGB(130, 160, 255) },
	JadeGolem = { height = 14.4, radius = 5.2, burst = Color3.fromRGB(110, 255, 184) },
	BullDemon = { height = 19, radius = 5, burst = Color3.fromRGB(255, 96, 50) },
	ForestKing = { height = 46, radius = 9, burst = Color3.fromRGB(150, 255, 110) },
	Scarab = { height = 7.7, radius = 3.6, burst = Color3.fromRGB(80, 140, 255) },
	Scorpion = { height = 9.6, radius = 4.6, long = 14, burst = Color3.fromRGB(255, 140, 80) },
	Cobra = { height = 12.2, radius = 3.8, burst = Color3.fromRGB(80, 235, 210) },
	JackalGuard = { height = 14.6, radius = 4, burst = Color3.fromRGB(130, 120, 255) },
	StoneSphinx = { height = 14.4, radius = 6, base = 1.1, burst = Color3.fromRGB(255, 220, 140) },
	FireLizard = { height = 8, radius = 3.8, long = 15, burst = Color3.fromRGB(255, 120, 50) },
	MagmaTurtle = { height = 9.4, radius = 6, long = 16, burst = Color3.fromRGB(255, 170, 60) },
	LavaHound = { height = 11, radius = 4, long = 15, burst = Color3.fromRGB(255, 110, 40) },
	ObsidianKnight = { height = 17.6, radius = 4.4, burst = Color3.fromRGB(150, 110, 255) },
	VolcanoDragon = { height = 57, radius = 15, span = 37, burst = Color3.fromRGB(255, 130, 40) },
	NineTails = { height = 62, radius = 11, span = 43, base = 1.2, burst = Color3.fromRGB(90, 200, 255) },
	SandColossus = { height = 50, radius = 12, burst = Color3.fromRGB(255, 214, 130) },
	SharkGuard = { height = 16, radius = 4.6, long = 15, burst = Color3.fromRGB(110, 215, 255) },
	TideKraken = { height = 19.5, radius = 7, span = 9.5, burst = Color3.fromRGB(255, 120, 160) },
	SeaDragonKing = { height = 56, radius = 15, burst = Color3.fromRGB(90, 235, 255) },
}
Creatures.info = INFO

local sin, cos = math.sin, math.cos
local function A(x: number?, y: number?, z: number?): CFrame
	return CFrame.fromOrientation(math.rad(x or 0), math.rad(y or 0), math.rad(z or 0))
end
local function T(x: number, y: number, z: number): CFrame
	return CFrame.new(x, y, z)
end

type Pose = { [string]: CFrame }
-- Each returns the pose, a vertical bob and a squash amount. w = walk speed 0..1.
-- Any squash but 0 resizes every part every frame, so only the jelly breathes that way.
local MOVES: { [string]: (number, number, Pose) -> (number, number) } = {
	JellySpirit = function(t, w, p)
		local hop = if w > 0 then math.abs(sin(t * 5)) else 0
		p.tip = A(sin(t * 2.1) * 12 - w * 10, 0, sin(t * 1.6) * 14)
		p.armL, p.armR = A(0, 0, -14 + sin(t * 3) * 16 - hop * 25), A(0, 0, 14 - sin(t * 3) * 16 + hop * 25)
		p.body = A(sin(t * 1.3) * 3, sin(t * 0.7) * 6, 0)
		return hop * 1.6, sin(t * 3) * 0.045 + (if w > 0 then (hop - 0.5) * 0.16 else 0)
	end,
	MoonWolf = function(t, w, p)
		p.tail = A(sin(t * 1.7) * 8, sin(t * 2.3) * 24, 0)
		if w > 0 then
			for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
				local s = sin(t * 7 + (if i > 2 then math.pi else 0))
				p[leg] = A(s * 30)
				p[(leg:gsub("leg", "shin"))] = A(-math.max(0, cos(t * 7 + (if i > 2 then math.pi else 0))) * 38)
			end
			p.head = A(-6 + sin(t * 14) * 4)
			return math.abs(sin(t * 7)) * 0.35, 0
		end
		p.head = A(sin(t * 1.1) * 5, sin(t * 0.55) * 22, 0)
		p.jaw = A(-5 - 5 * math.max(0, sin(t * 6)))
		return 0, 0
	end,
	WildBoar = function(t, w, p)
		p.tail = A(sin(t * 5) * 10, sin(t * 7) * 24, 0)
		if w > 0 then
			for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
				p[leg] = A(sin(t * 8 + (if i > 2 then math.pi else 0)) * 34)
			end
			p.head = A(6 + sin(t * 8) * 5)
			p.body = A(sin(t * 8) * 2.5)
			return math.abs(sin(t * 8)) * 0.4, 0
		end
		-- pawing the ground, about to charge
		local paw = math.max(0, sin(t * 0.8)) ^ 3
		p.legFR = A(-paw * 22 + paw * sin(t * 9) * 20)
		p.head = A(paw * 14 + sin(t * 1.3) * 3, sin(t * 0.6) * 16 * (1 - paw), 0)
		return 0, 0
	end,
	BambooBear = function(t, w, p)
		local s = sin(t * 3.4)
		p.torso = A(sin(t * 1.4) * 2, w * s * 8, w * s * 6 + (1 - w) * sin(t * 0.9) * 2)
		p.head = A(sin(t * 1.4 + 1) * 3, sin(t * 0.5) * 18, w * -s * 5)
		p.armL, p.armR = A(-w * s * 26 + sin(t * 1.4) * 3, 0, -4), A(w * s * 26 + sin(t * 1.4 + 0.7) * 3, 0, 4)
		p.foreL, p.foreR = A(26 + sin(t * 1.4) * 5), A(26 + sin(t * 1.4 + 1.2) * 5)
		p.legL, p.legR = A(w * s * 26), A(-w * s * 26)
		return w * math.abs(s) * 0.45, 0
	end,
	JadeGolem = function(t, w, p)
		local s = sin(t * 3.2)
		p.torso = A(sin(t * 1.2) * 2, w * s * 7, w * s * 5)
		p.head = A(sin(t * 1.2 + 1) * 3, sin(t * 0.6) * 16, 0)
		p.armL, p.armR = A(-w * s * 24 + sin(t * 1.2) * 4, 0, -4), A(w * s * 24 + sin(t * 1.2 + 0.6) * 4, 0, 4)
		p.fistL, p.fistR = A(12 + sin(t * 1.4) * 5) * T(0, sin(t * 1.8) * 0.25, 0), A(12 + sin(t * 1.4 + 1) * 5) * T(0, sin(t * 1.8 + 2) * 0.25, 0)
		p.legL, p.legR = A(w * s * 22), A(-w * s * 22)
		return w * math.abs(s) * 0.5, 0
	end,
	BullDemon = function(t, w, p)
		local s = sin(t * 4)
		p.torso = A(-5 + sin(t * 1.8) * 2.5, w * s * 9, 0)
		p.head = A(5 + sin(t * 1.8 + 1) * 4, sin(t * 0.7) * 18, 0)
		p.armL, p.armR = A(-w * s * 32 + 6, 0, -9 - sin(t * 1.8) * 2), A(w * s * 32 + 6, 0, 9 + sin(t * 1.8) * 2)
		p.foreL, p.foreR = A(24 + sin(t * 1.8) * 4), A(24 + sin(t * 1.8 + 0.7) * 4)
		p.legL, p.legR = A(w * s * 30, 0, -3), A(-w * s * 30, 0, 3)
		p.shinL, p.shinR = A(-w * math.max(0, -s) * 40), A(-w * math.max(0, s) * 40)
		return w * math.abs(s) * 0.5, 0
	end,
	ForestKing = function(t, w, p)
		p.robe = A(0, 0, sin(t * 0.7) * 1.2 + w * sin(t * 2) * 3)
		p.torso = A(sin(t * 0.9) * 2, sin(t * 0.45) * 7, 0)
		p.head = A(-8 + sin(t * 0.9 + 1) * 4, sin(t * 0.5) * 14, sin(t * 0.7) * 3)
		p.armL, p.armR = A(8 + sin(t * 0.9) * 6, 0, -10 - sin(t * 0.8) * 5), A(8 + sin(t * 0.9 + 1) * 6, 0, 10 + sin(t * 0.8) * 5)
		p.foreL, p.foreR = A(16 + sin(t * 1.1) * 9, 0, 0), A(16 + sin(t * 1.1 + 2) * 9, 0, 0)
		return sin(t * 0.9) * 0.5 + 0.4, 0
	end,
	Scarab = function(t, w, p)
		for i, leg in { "legAR", "legBL", "legCR", "legAL", "legBR", "legCL" } do
			local s = sin(t * 10 + (if i > 3 then math.pi else 0))
			p[leg] = A(w * s * 16, w * s * 12, (1 - w) * sin(t * 1.5 + i) * 2)
		end
		-- now and then the wing cases lift and the light inside shows
		local open = math.max(0, sin(t * 0.7)) ^ 6 * (1 - w)
		p.shellR, p.shellL = A(-open * 16, open * 30, -open * 14), A(-open * 16, -open * 30, open * 14)
		p.sun = A(0, 0, t * 26)
		p.head = A(sin(t * 1.3) * 4, sin(t * 0.7) * 12, 0)
		p.body = A(0, 0, w * sin(t * 10) * 3)
		return w * math.abs(sin(t * 10)) * 0.2 + open * 0.3, 0
	end,
	Scorpion = function(t, w, p)
		local s = sin(t * 9)
		p.legAR, p.legBL = A(0, w * s * 14, 0), A(0, w * s * 14, 0)
		p.legAL, p.legBR = A(0, -w * s * 14, 0), A(0, -w * s * 14, 0)
		-- the tail coils back, then jabs
		local jab = math.max(0, sin(t * 0.9)) ^ 12 * (1 - w)
		p.tailA = A(-6 + sin(t * 1.1) * 4 + jab * 12, sin(t * 0.8) * 9, 0)
		p.tailB = A(-4 + sin(t * 1.1 + 0.6) * 5 + jab * 18, sin(t * 0.8 + 0.7) * 10, 0)
		p.sting = A(sin(t * 1.1 + 1.2) * 6 - jab * 20, 0, 0)
		p.armR, p.armL = A(0, 6 + sin(t * 1.3) * 7, 0), A(0, -6 - sin(t * 1.3 + 0.8) * 7, 0)
		p.clawR, p.clawL = A(0, sin(t * 2.6) * 9, 0), A(0, -sin(t * 2.6 + 1) * 9, 0)
		return w * math.abs(s) * 0.18, 0
	end,
	Cobra = function(t, w, p)
		local sway = sin(t * 1.2)
		p.coil = A(0, w * sin(t * 4) * 14 + sin(t * 0.5) * 5, 0)
		p.neck = A(w * -10 + sin(t * 0.9) * 3, sway * 10, sway * 7)
		p.head = A(4 + sin(t * 0.9 + 0.8) * 5 + w * 8, sin(t * 1.2 + 0.7) * 12, -sway * 9)
		p.jaw = A(-7 - 9 * math.max(0, sin(t * 2.3)) ^ 3)
		return w * math.abs(sin(t * 4)) * 0.25, 0
	end,
	JackalGuard = function(t, w, p)
		local s = sin(t * 4)
		p.torso = A(sin(t * 1.3) * 2 - w * 5, w * s * 9, 0)
		p.head = A(sin(t * 1.3 + 1) * 3 + w * 4, sin(t * 0.5) * 24 * (1 - w), 0)
		p.armL, p.armR = A(-w * s * 28 + sin(t * 1.3) * 3, 0, -5), A(w * s * 9 + sin(t * 1.3 + 0.6) * 2, 0, 5)
		p.foreL, p.foreR = A(18 + w * 16), A(6 - w * s * 9)
		p.legL, p.legR = A(w * s * 30), A(-w * s * 30)
		p.shinL, p.shinR = A(-w * math.max(0, cos(t * 4)) * 34), A(-w * math.max(0, -cos(t * 4)) * 34)
		return w * math.abs(s) * 0.35, 0
	end,
	StoneSphinx = function(t, w, p)
		for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
			p[leg] = A(w * sin(t * 3.4 + (if i > 2 then math.pi else 0)) * 24)
		end
		local beat = sin(t * 1.1)
		p.wingR, p.wingL = A(0, 0, beat * 9), A(0, 0, -beat * 9)
		p.head = A(sin(t * 0.8) * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.tail = A(sin(t * 0.9) * 6, sin(t * 1.4) * 22, 0)
		p.body = A(w * sin(t * 6.8) * 1.5, 0, w * sin(t * 3.4) * 2.5)
		return w * math.abs(sin(t * 3.4)) * 0.35, 0
	end,
	FireLizard = function(t, w, p)
		for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
			local s = sin(t * 8 + (if i > 2 then math.pi else 0))
			p[leg] = A(w * s * 14, w * s * 22, 0)
		end
		p.body = A(0, w * sin(t * 8) * 7, 0)
		p.head = A(sin(t * 1.6) * 4, sin(t * 0.7) * 16 * (1 - w) - w * sin(t * 8) * 7, 0)
		p.jaw = A(-5 - 9 * math.max(0, sin(t * 1.9)) ^ 3)
		p.tailA, p.tailB = A(0, sin(t * 2.1) * 14 + w * sin(t * 8 + 1) * 10, 0), A(0, sin(t * 2.1 - 0.9) * 18 + w * sin(t * 8) * 12, 0)
		return w * math.abs(sin(t * 8)) * 0.2, 0
	end,
	MagmaTurtle = function(t, w, p)
		for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
			p[leg] = A(w * sin(t * 3 + (if i > 2 then math.pi else 0)) * 20)
		end
		p.head = A(sin(t * 0.9) * 6, sin(t * 0.5) * 18, 0) * T(0, 0, sin(t * 0.6) * 0.35)
		p.tail = A(0, sin(t * 1.8) * 20, 0)
		p.body = A(w * sin(t * 6) * 1.2, 0, w * sin(t * 3) * 3)
		return w * math.abs(sin(t * 3)) * 0.25 + sin(t * 1.1) * 0.06, 0
	end,
	LavaHound = function(t, w, p)
		for i, leg in { "legFL", "legBR", "legFR", "legBL" } do
			local s = sin(t * 7 + (if i > 2 then math.pi else 0))
			p[leg] = A(w * s * 30)
			p[(leg:gsub("leg", "shin"))] = A(-w * math.max(0, cos(t * 7 + (if i > 2 then math.pi else 0))) * 36)
		end
		p.tail = A(sin(t * 1.9) * 9, sin(t * 2.6) * 26, 0)
		p.head = A(-3 + sin(t * 1.2) * 5 + w * sin(t * 14) * 4, sin(t * 0.6) * 20 * (1 - w), 0)
		p.jaw = A(-6 - 6 * math.max(0, sin(t * 7)))
		return w * math.abs(sin(t * 7)) * 0.4, 0
	end,
	ObsidianKnight = function(t, w, p)
		local s = sin(t * 3.2)
		p.torso = A(sin(t * 1.1) * 1.5 - w * 4, w * s * 8, 0)
		p.head = A(sin(t * 1.1 + 1) * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.cape = A(-5 + sin(t * 1.4) * 5 - w * 14, sin(t * 0.9) * 4, 0)
		p.armL, p.armR = A(-w * s * 24 + sin(t * 1.1) * 3, 0, -5), A(w * s * 12 + sin(t * 1.1 + 0.6) * 3, 0, 5)
		p.foreL, p.foreR = A(14 + w * 14), A(10 + sin(t * 1.1) * 3)
		p.legL, p.legR = A(w * s * 28), A(-w * s * 28)
		p.shinL, p.shinR = A(-w * math.max(0, cos(t * 3.2)) * 30), A(-w * math.max(0, -cos(t * 3.2)) * 30)
		return w * math.abs(s) * 0.4, 0
	end,
	VolcanoDragon = function(t, w, p)
		-- two slow beats, then the wings are held wide for a moment
		local beat = sin(t * 1.5) * (0.55 + 0.45 * sin(t * 0.35))
		p.wingR, p.wingL = A(0, beat * 8, beat * 22), A(0, -beat * 8, -beat * 22)
		p.wingBR, p.wingBL = A(0, 0, sin(t * 1.5 - 0.7) * 20), A(0, 0, -sin(t * 1.5 - 0.7) * 20)
		p.body = A(sin(t * 0.8) * 1.5, sin(t * 0.4) * 4, 0)
		p.neckA = A(sin(t * 0.8) * 5, sin(t * 0.5) * 9, sin(t * 0.6) * 3)
		p.neckB = A(-sin(t * 0.8 + 0.6) * 6, sin(t * 0.5 + 0.7) * 10, 0)
		p.head = A(4 + sin(t * 0.8 + 1.1) * 6, sin(t * 0.5 + 1.3) * 12, sin(t * 0.7) * 4)
		p.jaw = A(-4 - 13 * math.max(0, sin(t * 0.55)) ^ 4)
		p.tail = A(0, sin(t * 0.7) * 7, 0)
		p.armL, p.armR = A(sin(t * 0.9) * 8), A(sin(t * 0.9 + 1) * 8)
		return 0, 0
	end,
	NineTails = function(t, w, p)
		-- the tails move as one wave through the fan, each joint a little later than the one before it
		for i = 1, 9 do
			local late = i * 0.55
			local out = (i - 5) * 0.7
			p["tail" .. i .. "a"] = A(sin(t * 0.9 + late) * 3, 0, sin(t * 0.7 + late) * 3 - out * sin(t * 0.35))
			p["tail" .. i .. "b"] = A(sin(t * 0.9 + late - 0.8) * 5, 0, sin(t * 0.7 + late - 0.7) * 6)
			p["tail" .. i .. "c"] = A(sin(t * 0.9 + late - 1.6) * 7, 0, sin(t * 0.7 + late - 1.4) * 9)
			p["flame" .. i] = T(0, sin(t * 2.6 + i) * 0.5, 0) * A(0, t * 70 + i * 40, sin(t * 3 + i) * 8)
		end
		local breath = sin(t * 1.1) * 1.2
		p.chest = A(breath)
		-- the front legs hang on the chest, and its paws stay where they are
		p.legFR, p.legFL = A(-breath), A(-breath)
		p.neck = A(sin(t * 0.6) * 3, sin(t * 0.37) * 9, 0)
		p.head = A(sin(t * 0.8) * 4, sin(t * 0.37 + 0.5) * 12, sin(t * 0.5) * 7)
		p.jaw = A(-10 * math.max(0, sin(t * 0.6)) ^ 5)
		local twitch = math.max(0, sin(t * 1.7)) ^ 12
		p.earR, p.earL = A(0, 0, -twitch * 14), A(0, 0, math.max(0, sin(t * 1.3 + 1)) ^ 12 * 14)
		p.bell = A(sin(t * 1.9) * 6, 0, sin(t * 1.4) * 8)
		p.shideR, p.shideL = A(sin(t * 1.6) * 7, 0, 4), A(sin(t * 1.6 + 1) * 7, 0, -4)
		return 0, 0
	end,
	SandColossus = function(t, w, p)
		p.storm, p.storm2 = A(0, -t * 46 % 360, 0), A(0, -t * 34 % 360, 0)
		p.ruins = A(0, t * 17 % 360, 0) * T(0, sin(t * 0.8) * 0.8, 0)
		p.torso = A(sin(t * 0.7) * 2, sin(t * 0.4) * 8, sin(t * 0.55) * 1.5)
		p.head = T(0, sin(t * 1.1) * 0.7, 0) * A(5 + sin(t * 0.7) * 3, sin(t * 0.33) * 16, 0)
		p.halo = A(0, 0, t * 9)
		p.armL, p.armR = A(sin(t * 0.8) * 7, 0, -4 - sin(t * 0.7) * 5), A(sin(t * 0.8 + 1.1) * 7, 0, 4 + sin(t * 0.7) * 5)
		p.handL, p.handR = T(0, sin(t * 1.2) * 0.6, 0) * A(8 + sin(t) * 8), T(0, sin(t * 1.2 + 1.6) * 0.6, 0) * A(8 + sin(t + 1.4) * 8)
		return sin(t * 0.8) * 0.5 + 0.3 + w * 0.4, 0
	end,
	SharkGuard = function(t, w, p)
		-- a guard's march: heavy steps, the shield held still, the tail swinging against the hips
		local s = sin(t * 3.4)
		p.hips = A(0, w * s * 7, w * s * 3)
		p.torso = A(sin(t * 1.2) * 1.5 - w * 5, -w * s * 12, -w * s * 3)
		p.head = A(sin(t * 1.2 + 1) * 3 + w * 4, w * s * 5 + sin(t * 0.5) * 24 * (1 - w), 0)
		p.jaw = A(5 - 10 * math.max(0, sin(t * 0.8)) ^ 6)
		p.tail = A(sin(t * 1.1) * 4, sin(t * 1.5) * 12 * (1 - w) - w * s * 16, 0)
		p.tailB = A(0, sin(t * 1.5 - 0.8) * 16 * (1 - w) - w * sin(t * 3.4 - 0.8) * 22, 0)
		p.armR, p.armL = A(w * s * 14 + sin(t * 1.2 + 0.5) * 2, 0, 4), A(-w * s * 8 + sin(t * 1.2) * 3, 0, -4)
		-- the lance stays upright while the arm moves
		p.foreR = A(-w * s * 12 - sin(t * 1.2 + 0.5) * 2, 0, -4)
		p.foreL = A(w * 8 + sin(t * 1.2 + 0.4) * 3)
		p.shield = A(sin(t * 1.2 + 0.8) * 3, 0, sin(t * 0.9) * 3)
		p.legL, p.legR = A(w * s * 26), A(-w * s * 26)
		p.shinL, p.shinR = A(-w * math.max(0, cos(t * 3.4)) * 32), A(-w * math.max(0, -cos(t * 3.4)) * 32)
		return w * math.abs(s) * 0.4, 0
	end,
	TideKraken = function(t, w, p)
		-- three arms reach while the other three pull, and every tip follows its own arm a little late
		for i, arm in { "AR", "BL", "CR", "AL", "BR", "CL" } do
			local side = if arm:sub(2) == "R" then 1 else -1
			local phase = t * 4 + (if i > 3 then math.pi else 0)
			local up = math.max(0, cos(phase))
			p["leg" .. arm] = A(0, side * w * sin(phase) * 17, side * (w * up * 14 + (1 - w) * sin(t * 1.3 + i * 1.7) * 2))
			p["tip" .. arm] = A(0, side * (w * sin(phase - 0.9) * 15 + (1 - w) * sin(t * 1.1 + i * 2.1) * 9), side * (w * up * 8 + (1 - w) * (3 + sin(t * 1.3 + i * 1.7 - 0.8) * 3)))
		end
		p.body = A(w * 4 + sin(t * 1.2) * 1.5, sin(t * 0.6) * 5 * (1 - w), w * sin(t * 4) * 3)
		p.mantle = A(sin(t * 1.2 - 0.6) * 5 + w * 6, sin(t * 0.8) * 5, sin(t * 0.9) * 4 - w * sin(t * 4 - 0.6) * 5)
		p.finR, p.finL = A(0, sin(t * 2.2) * 12, sin(t * 2.2 + 0.6) * 14), A(0, -sin(t * 2.2) * 12, -sin(t * 2.2 + 0.6) * 14)
		-- the carrying arms stay close to the ball: small turns only, or they would let go of it
		p.liftR, p.liftL = A(sin(t * 1.1) * 2, 0, sin(t * 1.4) * 2.5), A(sin(t * 1.1 + 0.4) * 2, 0, -sin(t * 1.4) * 2.5)
		p.liftBR, p.liftBL = A(0, 0, -sin(t * 1.4) * 3), A(0, 0, sin(t * 1.4) * 3)
		p.liftCR, p.liftCL = A(sin(t * 1.7) * 3, 0, sin(t * 1.4 + 0.5) * 3), A(sin(t * 1.7 + 0.8) * 3, 0, -sin(t * 1.4 + 0.5) * 3)
		p.orb = T(0, sin(t * 1.4) * 0.25, 0) * A(sin(t * 0.7) * 8, t * 30 % 360, 0)
		p.fish = A(0, t * 45 % 360, 0)
		return w * math.abs(sin(t * 4)) * 0.3 + sin(t * 1.2) * 0.06, 0
	end,
	SeaDragonKing = function(t, w, p)
		-- He rides his whirlpool. A turn runs up the coils, each a little later than the one below, so the body seems to
		-- wind through them; walking makes the same wave stronger and faster.
		local pace, reach = 0.9 + w * 1.5, 4 + w * 5
		p.pool, p.waves = A(0, -t * (14 + w * 40) % 360, 0), A(0, -t * (22 + w * 50) % 360, 0) * T(0, sin(t * 1.6) * 0.35, 0)
		p.pearl = T(0, sin(t * 1.1) * 0.35, 0) * A(0, t * 24 % 360, 0)
		p.coilA = A(0, sin(t * pace) * reach, 0)
		p.coilB = A(0, sin(t * pace - 0.9) * reach, 0)
		p.coilC = A(0, sin(t * pace - 1.8) * reach, 0)
		p.tail = A(sin(t * 1.3) * 5, 0, sin(t * 1.3 + 0.8) * (7 + w * 6))
		-- the head keeps looking ahead whatever the coils do
		local turned = (sin(t * pace) + sin(t * pace - 0.9) + sin(t * pace - 1.8)) * reach
		p.chest = A(sin(t * 0.8) * 2 - w * 3, -turned * 0.4, sin(t * pace - 2.4) * (2 + w * 2))
		p.neck = A(sin(t * 0.8 + 0.7) * 4, -turned * 0.3 + sin(t * 0.45) * 6 * (1 - w), sin(t * 0.6) * 3)
		p.head = A(3 + sin(t * 0.8 + 1.4) * 5, -turned * 0.3 + sin(t * 0.45 + 0.6) * 9 * (1 - w), sin(t * 0.7) * 4)
		-- modelled roaring, so at rest it is held half shut
		p.jaw = A(7 + sin(t * 0.8) * 2 - 14 * math.max(0, sin(t * 0.55)) ^ 4)
		p.mane = A(sin(t * 1.2) * 4 - w * 4, sin(t * 0.9) * 4, 0)
		p.whiskR, p.whiskL = A(sin(t * 1.4) * 6, sin(t * 1.1) * 7, sin(t * 1.4) * 7), A(sin(t * 1.4 + 0.5) * 6, -sin(t * 1.1 + 0.5) * 7, -sin(t * 1.4 + 0.5) * 7)
		local flick = math.max(0, sin(t * 1.5)) ^ 8
		p.earR, p.earL = A(0, -6 - flick * 16, 0), A(0, 6 + flick * 16, 0)
		p.armR, p.armL = A(sin(t * 0.9) * 6 + w * sin(t * pace) * 10, 0, 4 + sin(t * 0.8) * 5), A(sin(t * 0.9 + 1) * 6 - w * sin(t * pace) * 10, 0, -4 - sin(t * 0.8 + 1) * 5)
		p.foreR, p.foreL = A(sin(t * 1.1) * 8, 0, sin(t * 0.9 + 0.5) * 6), A(sin(t * 1.1 + 1.6) * 8, 0, -sin(t * 0.9 + 1.5) * 6)
		return 0, 0
	end,
}

local Creature = {}
Creature.__index = Creature
local live = {}
local rnd = Random.new()

-- Biggest a farm resident may get, so a Colossal boss still fits its plot.
local MAX_HEIGHT, MAX_RADIUS, MAX_SPAN = 70, 24, 38

function Creatures.build(species: string, opts: { rarity: number?, size: number?, limit: boolean? }?)
	local info = INFO[species]
	local o = opts or {}
	local scale = Palette.scale[(o :: any).size or 1] * (info.base or 1)
	if (o :: any).limit then
		scale = math.min(scale, MAX_HEIGHT / info.height, MAX_RADIUS / info.radius, MAX_SPAN / (info.span or info.radius))
	end
	local self = setmetatable({
		species = species, puppet = Mesh.puppet(species), cf = CFrame.identity, mode = "idle", t = rnd:NextNumber(0, 20),
		scale = scale, grow = 1, squash = Vector3.one, still = false, shake = 0, lift = 0, extra = nil,
		height = info.height * scale, radius = info.radius * scale, burst = info.burst, rarity = (o :: any).rarity or 1,
	}, Creature)
	self.model = self.puppet.model
	if self.rarity >= 2 then
		local c = Palette.of(self.rarity)
		self.puppet:tint(c, 0.12 + 0.05 * self.rarity, c)
		self:aura(c)
	end
	live[self] = true
	return self
end

function Creature:aura(color: Color3)
	local core = self.puppet.parts[1]
	local e = Instance.new("ParticleEmitter")
	e.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	e.Color = ColorSequence.new(Color3.new(1, 1, 1), color)
	e.LightEmission, e.LightInfluence = 1, 0
	e.Rate = 3 + self.rarity * 2
	e.Lifetime = NumberRange.new(0.8, 1.6)
	e.Speed = NumberRange.new(1 * self.scale, 3 * self.scale)
	e.Acceleration = Vector3.new(0, 4 * self.scale, 0)
	e.SpreadAngle = Vector2.new(180, 180)
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.3, 0.35 * self.scale + 0.25), NumberSequenceKeypoint.new(1, 0) })
	e.Parent = core
	if self.rarity >= 5 then
		local h = Instance.new("Highlight")
		h.FillTransparency = 1
		h.OutlineColor = color
		h.OutlineTransparency = 0.25
		h.DepthMode = Enum.HighlightDepthMode.Occluded
		h.Parent = self.model
		self.outline = h
	end
end

function Creature:setCFrame(cf: CFrame)
	self.cf = cf
end

function Creature:center(): Vector3
	return (self.cf * CFrame.new(0, self.height * 0.5, 0)).Position
end

function Creature:play(mode: string)
	if mode == "shrug" then
		self.flinch = 0.45
		return
	end
	self.mode = mode
	self.model.Parent = if mode == "hidden" then nil else workspace
end

-- Holds its pose and costs nothing until rest(false): for giants far away.
function Creature:rest(on: boolean)
	self.resting = on
	self.posed = false
end

-- Clears the stage: everything except `star` steps out of the shot until it is called with nil.
function Creatures.solo(star: any?)
	for c in live do
		if star and c ~= star then
			c.model.Parent = nil
		elseif c.mode ~= "hidden" then
			c.model.Parent = workspace
		end
	end
end

-- One flat colour over the whole body (hit flash, silhouette). nil removes it.
function Creature:flood(color: Color3?, transparency: number?)
	if not color then
		if self.mask then
			self.mask:Destroy()
			self.mask = nil
		end
		return
	end
	local h = self.mask
	if not h then
		h = Instance.new("Highlight")
		h.DepthMode = Enum.HighlightDepthMode.Occluded
		h.OutlineTransparency = 1
		h.Parent = self.model
		self.mask = h
	end
	h.FillColor = color
	h.FillTransparency = transparency or 0
end

function Creature:destroy()
	live[self] = nil
	self.puppet:destroy()
end

local function update(self, dt: number)
	if self.mode == "hidden" or self.resting and self.posed then
		return
	end
	self.posed = true
	if not self.still then
		self.t += dt
	end
	local pose: Pose = {}
	local bob, sq = MOVES[self.species](self.t, if self.mode == "walk" then 1 else 0, pose)
	if self.extra then
		self.extra(pose)
	end
	local tilt = CFrame.identity
	if self.flinch then
		self.flinch -= dt
		if self.flinch <= 0 then
			self.flinch = nil
		else
			local k = sin(self.flinch / 0.45 * math.pi)
			tilt = A(k * 9)
			sq -= k * 0.05
		end
	end
	local p = self.puppet
	p.pose = pose
	p.scale = self.scale * self.grow
	p.stretch = if sq == 0 and self.squash == Vector3.one then Vector3.one else Vector3.new(1 - sq * 0.5, 1 + sq, 1 - sq * 0.5) * self.squash
	local s = self.shake * self.scale
	p.cf = self.cf * T(rnd:NextNumber(-s, s), (bob * self.scale + self.lift) * self.squash.Y, rnd:NextNumber(-s, s)) * tilt
	p:apply()
end

Clock.each(function(dt)
	if dt == 0 then
		return
	end
	local eye = workspace.CurrentCamera.CFrame
	for c in live do
		c.skip = (c.skip or 0) + 1
		local to = c.cf.Position - eye.Position
		local far = to.Magnitude > 260 * c.scale or (to:Dot(eye.LookVector) < -20 * c.scale)
		if not far or c.skip % 6 == 0 then
			update(c, dt)
		end
	end
	return
end)

return Creatures
