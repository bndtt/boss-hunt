-- The opening trick of the Phoenix's soul: a cold black egg that every new rarity heats up, in that rarity's own colour,
-- until it is white-hot; the last tap sets the whole screen alight. SoulOpening calls wind (the squeeze before a new
-- rarity), beat (its burst), burst (the shell breaks for good) and step (every frame).
local fx = script.Parent.Parent
local Clock = require(fx.Clock)
local Snd = require(fx.Snd)
local Vfx = require(fx.Vfx)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Tune = require(shared:WaitForChild("Tune"))

local Ease = Clock.Ease
local V, UP, WHITE = Vector3.new, Vector3.yAxis, Color3.new(1, 1, 1)
local COLD, STONE, ASH, FIRE = Color3.fromRGB(38, 34, 46), Color3.fromRGB(120, 112, 124), Color3.fromRGB(96, 86, 100), Color3.fromRGB(255, 110, 24)
local rnd = Vfx.rnd

local SoulPhoenix = {}

-- A wall of flames that sweeps up in front of the camera, whatever the shape of the screen.
local function blaze(color: Color3)
	local seconds = Tune.get("phoenixBlaze")
	local deep = 5
	local function corner(): (CFrame, number, number)
		local cam = workspace.CurrentCamera
		local high = math.tan(math.rad(cam.FieldOfView / 2)) * deep
		return cam.CFrame, high, high * math.max(1, cam.ViewportSize.X / math.max(1, cam.ViewportSize.Y))
	end
	for layer, tint in { FIRE, color, color:Lerp(WHITE, 0.6) } do
		-- the paler and nearer a layer is, the later it comes and the less it covers
		local late, tall = (layer - 1) * 0.09, 1.5 - 0.35 * layer
		local function middle(a: number): number
			return -2.6 + 5.4 * math.clamp((a - late) / (1 - late), 0, 1)
		end
		Vfx.play("sheet", seconds, { color = tint }, function(a)
			local cf, high, wide = corner()
			return cf * CFrame.new(0, middle(a) * high, -deep + layer * 0.12) * CFrame.Angles(math.rad(90), 0, 0), V(wide * 2.4, 1, high * 2 * tall), 0
		end)
		local tongues = 9
		for i = 1, tongues do
			for _, edge in { 1, -1 } do
				local x, size, beat = (i - 0.5) / tongues * 2 - 1 + rnd:NextNumber(-0.06, 0.06), rnd:NextNumber(0.75, 1.35), rnd:NextNumber(0, 6)
				Vfx.play("petal", seconds, { color = tint }, function(a)
					local cf, high, wide = corner()
					local lick = size * (1 + 0.22 * math.sin(Clock.t * 26 + beat))
					return cf * CFrame.new(x * wide * 1.15, (middle(a) + edge * tall) * high, -deep + layer * 0.12) * CFrame.Angles(0, 0, 0.16 * math.sin(Clock.t * 15 + beat)),
						V(wide * 0.62 * size, high * 1.5 * lick, 0.3), 0
				end)
			end
		end
	end
end

function SoulPhoenix.new(crystal: any): any
	local shell: { BasePart } = {}
	for i, piece in crystal.asset.pieces do
		if piece.seg:match("^s%d+$") then
			table.insert(shell, crystal.parts[i])
		end
	end
	local heat, goal, glow, color = 0, 0, 0, WHITE

	local trick = {}

	function trick.wind(_tier: number, seconds: number)
		-- it draws breath: embers are pulled in from the nest
		Vfx.shards(crystal.cf.Position - UP * 2, { shape = "petal", count = 8, color = ASH, color2 = color, speed = 11, up = 7, gravity = 0, size = 0.3, life = seconds + 0.25, home = function()
			return crystal.cf.Position
		end })
	end

	function trick.beat(tier: number, now: Color3)
		color, goal, glow = now, tier / 7, 1
		local at = crystal.cf.Position
		Snd.play("rush", 0.8 + 0.12 * tier, 0.25 + 0.05 * tier, 0.5)
		Vfx.burst(at - UP * 1.6, "fire", 8 + tier * 6, now, 0.4 + 0.12 * tier)
		-- the ash is blown off the nest
		Vfx.shards(at - UP * 2.2, { shape = "petal", count = 8 + tier * 2, color = ASH, color2 = STONE, material = Enum.Material.SmoothPlastic, speed = 13 + 2 * tier, up = 5, gravity = 16, size = 0.36, life = 0.9, flat = true, spread = 2.4 })
	end

	-- answers how long the flames hide everything
	function trick.burst(now: Color3): number
		Snd.play("rush", 0.55, 0.9, Tune.get("phoenixBlaze") + 0.6)
		Snd.play("boom", 0.6, 0.6)
		blaze(now)
		return Tune.get("phoenixBlaze") * 0.5
	end

	function trick.step(dt: number, _apart: number)
		heat += (goal - heat) * math.min(1, dt * 9)
		glow = math.max(0, glow - dt * 2.4)
		-- black, stone grey, the colour of the rarity, white
		local tint = if heat < 0.2 then COLD:Lerp(STONE, heat / 0.2 * 0.6) else COLD:Lerp(STONE, 0.6):Lerp(color, math.min(1, (heat - 0.2) / 0.45))
		tint = tint:Lerp(WHITE, math.clamp((heat - 0.68) / 0.32, 0, 1) * 0.85):Lerp(WHITE, Ease.inn(glow) * 0.6)
		-- light of its own from Legendary on: before that it is a stone with something warm inside
		local hot = heat > 0.62
		for _, p in shell do
			p.Color = tint
			p.Material = if hot then Enum.Material.Neon else Enum.Material.SmoothPlastic
		end
	end

	return trick
end

return SoulPhoenix
