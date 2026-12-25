-- The opening trick of the Thunder God's soul: every tap beats the next storm drum, and lightning answers, louder each
-- time. SoulOpening calls wind (the squeeze before a new rarity), beat (its burst) and step (every frame).
local fx = script.Parent.Parent
local Clock = require(fx.Clock)
local Snd = require(fx.Snd)
local Vfx = require(fx.Vfx)

local Ease = Clock.Ease
local V, WHITE = Vector3.new, Color3.new(1, 1, 1)
local rnd = Vfx.rnd
-- the mallet hangs in the gap at the foot of the hoop
local REST = CFrame.new(0, -3.5, -0.2) * CFrame.Angles(0, 0, math.rad(68))

local SoulThunder = {}

function SoulThunder.new(crystal: any): any
	local segs = crystal.asset.segs
	local pivot: Vector3 = segs.mallet.pivot
	local skin: { [number]: BasePart } = {}
	local count = 0
	for i, piece in crystal.asset.pieces do
		local n = tonumber(piece.seg:match("^f(%d)$"))
		if n then
			skin[n] = crystal.parts[i]
			count = math.max(count, n)
		end
	end
	local aim: number? = nil
	local windT, windS = 0, 1
	local since, struck = 10, 0
	local hold = REST

	local trick = {}

	function trick.wind(tier: number, seconds: number)
		aim, windT, windS = math.min(tier, count), 0, seconds
	end

	function trick.beat(tier: number, color: Color3)
		local n = math.min(tier, count)
		aim, struck, since = nil, n, 0
		local loud = tier / 7
		Snd.play("boom", 1.5 - 0.8 * loud, 0.35 + 0.6 * loud)
		local from = skin[n].Position
		Vfx.star(from - V(0, 0, 1), 4 + 4 * loud, 0.28, WHITE, 8)
		-- the answer: from above into the drum, and on from every lit drum into the cloud
		for _ = 1, 1 + math.floor(tier / 3) do
			Vfx.bolt(from + V(rnd:NextNumber(-7, 7), 14, rnd:NextNumber(0, 5)), from, 0.08 + 0.16 * loud, color, 0.16 + 0.14 * loud, 1 + tier // 2)
		end
		for i = 1, n do
			Vfx.bolt(skin[i].Position, crystal.cf.Position + Vfx.dir() * 0.6, 0.05 + 0.06 * loud, color, 0.16)
		end
	end

	-- apart runs from 0 to 1 while the whole soul flies to pieces
	function trick.step(dt: number, apart: number)
		since += dt
		for n = 1, count do
			local at: Vector3 = segs["b" .. n].pivot
			local mine = if n == struck then 1 elseif n < struck then 0.35 else 0
			local ring = mine * math.exp(-since * 7)
			crystal.pose["b" .. n] = CFrame.new(at.Unit * apart * 11 + V(0, 0, ring * 0.9 * math.cos(since * 26)))
				* CFrame.Angles(ring * 0.3 * math.sin(since * 30) + apart * 5, apart * 4, 0)
		end
		local goal = REST
		local quick = 9
		if aim then
			windT += dt
			local a = math.clamp(windT / windS, 0, 1)
			local face = (segs["b" .. aim].pivot :: Vector3) + V(0, 0, -1.05)
			-- drawn back towards the player, then down on the skin at the very end
			local down = Ease.inn(math.clamp((a - 0.6) / 0.4, 0, 1))
			goal = CFrame.new(face + V(0, 0.9, -2.4) * (1 - down)) * CFrame.Angles(math.rad(-15 - 50 * down), 0, 0)
			quick = 22 + 40 * down
		elseif since < 0.12 then
			goal = hold
		end
		hold = hold:Lerp(goal, math.min(1, dt * quick))
		crystal.pose.mallet = CFrame.new(-pivot + V(0, -apart * 6, -apart * 3)) * hold * CFrame.Angles(apart * 6, 0, 0)
	end

	return trick
end

return SoulThunder
