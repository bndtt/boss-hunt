local Clock = require(script.Parent.Clock)
local Mesh = require(script.Parent.Mesh)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))

local Weapons = {}
Weapons.color = {
	JadeSaber = Color3.fromRGB(56, 255, 136), SunSpear = Color3.fromRGB(255, 132, 22),
	ThunderHammer = Color3.fromRGB(110, 205, 255), JinguBang = Color3.fromRGB(255, 164, 38),
	StormRing = Color3.fromRGB(70, 240, 220), DragonScythe = Color3.fromRGB(255, 96, 30),
	ScarabSickle = Color3.fromRGB(255, 190, 50), Dragonmaw = Color3.fromRGB(255, 110, 30),
	TideTrident = Color3.fromRGB(40, 226, 235), AbyssAnchor = Color3.fromRGB(60, 200, 255),
	CloudFan = Color3.fromRGB(120, 215, 255), StarBow = Color3.fromRGB(190, 150, 255),
}

local held: { [Model]: any } = {}
local props = {}

local function motion(p, t: number, speed: number)
	local id = p.asset.pieces and p.kind
	p.turned = (p.turned or 0) + Clock.dt * speed
	if id == "StormRing" then
		-- its own running angle: speed times total time would jump whenever the speed changes
		p.pose.spin = CFrame.Angles(p.turned * 1.1, 0, 0)
		p.pose.eye = CFrame.new(0, math.sin(t * 2) * 0.18, 0) * CFrame.Angles(0, t * 0.9, 0)
		return
	end
	if id == "TideTrident" then
		p.water = (p.water or 0) + Clock.dt * speed * Tune.get("tridentWater")
		p.pose.spin = CFrame.Angles(0, p.water, 0)
		p.pose.float = CFrame.new(0, math.sin(t * 2.2) * 0.2, 0) * CFrame.Angles(0, t * 0.5, 0)
		return
	elseif id == "AbyssAnchor" then
		-- both ends of the chain lie on this axis, so it swings without leaving the ring or the shank
		p.pose.chain = CFrame.Angles(0, math.sin(t * 1.7) * Tune.get("anchorChain"), 0)
		p.pose.squeeze = CFrame.Angles(0, math.sin(t * 0.8) * 0.16, 0)
		p.pose.float = CFrame.new(0, math.sin(t * 1.6) * 0.25, 0) * CFrame.Angles(0, t * 0.6, 0)
		return
	end
	if id == "CloudFan" or id == "StarBow" then
		local life = Tune.get("heavenWeaponLife")
		-- leaves, limbs, string and arrow belong to the scene or the wind-up (rush above 1) while there is one: those fold
		-- the fan and draw the bow
		local free = p.character and not p.posed and speed == 1
		if id == "CloudFan" then
			p.pose.eye = CFrame.Angles(p.turned * 1.6 * life, 0, 0)
			p.pose.float = CFrame.new(0, math.sin(t * 5) * 0.12 * life, 0) * CFrame.Angles(math.sin(t * 1.3) * 0.06 * life, 0, 0)
			if free then
				for i = 1, 5 do
					p.pose["w" .. i] = CFrame.Angles(math.rad(3) * life * math.sin(t * 1.8 - i * 0.7), 0, 0)
				end
			end
		else
			p.pose.rings = CFrame.Angles(0, 0, p.turned * 0.9 * life)
			p.pose.float = CFrame.new(0, 0, math.sin(t * 1.4) * 0.14 * life)
			if free then
				local breath = math.rad(1.6) * life * math.sin(t * 1.7)
				p.pose.limbU, p.pose.limbL = CFrame.Angles(breath, 0, 0), CFrame.Angles(-breath, 0, 0)
				p.pose.strU, p.pose.strL = CFrame.Angles(-breath, 0, 0), CFrame.Angles(breath, 0, 0)
				p.pose.arrow = CFrame.Angles(0, 0, -p.turned * 0.6 * life)
			end
		end
		return
	end
	p.pose.spin = if id == "JinguBang" then CFrame.Angles(0, t * 3 * speed, 0) else CFrame.Angles(0, 0, t * 1.5 * speed)
	p.pose.float = CFrame.new(0, math.sin(t * 2.4) * 0.16, 0) * (if id == "JadeSaber" then CFrame.Angles(math.sin(t * 1.3) * 0.05, 0, 0) elseif id == "DragonScythe" then CFrame.Angles(math.sin(t * 1.1) * 0.03, 0, 0) else CFrame.Angles(0, t * 0.8, 0))
end

-- A free weapon the effects can throw, spin and scale. Origin at the grip, long axis +y, edge -z.
function Weapons.prop(weapon: string)
	local p = Mesh.puppet(weapon)
	p.kind = weapon
	p.t = 0
	p.rush = 1
	props[p] = true
	return p
end

local GRIP = CFrame.fromMatrix(Vector3.new(0, -0.15, 0), Vector3.xAxis, -Vector3.zAxis, Vector3.yAxis)
Weapons.GRIP = GRIP
-- How a weapon is carried while no scene poses the hunter. The scythe's blade would hang into the ground.
local CARRY = {
	DragonScythe = CFrame.Angles(math.rad(98), 0, 0),
	-- leans back over the shoulder with its face to the camera; upright, its front blade would reach the ground
	CloudFan = CFrame.Angles(math.rad(122), 0, 0) * CFrame.Angles(0, 0, math.rad(-14)) * CFrame.Angles(0, math.rad(-50), 0),
	-- level at the hip, arrow up: held upright its lower wing would be in the ground
	StarBow = CFrame.Angles(0, math.rad(202), 0),
}
-- The hand slides a little down the grip, or the end of the shaft would touch the ground.
CARRY.TideTrident = CFrame.Angles(math.rad(98), 0, 0) * CFrame.new(0, 0.4, 0)
local function carry(kind: string): CFrame
	if kind == "AbyssAnchor" then
		return CFrame.Angles(math.rad(90 + Tune.get("anchorLean")), 0, 0) * CFrame.new(0, 0.4, 0)
	end
	return CARRY[kind] or CFrame.identity
end

function Weapons.handCFrame(character: Model): CFrame?
	local hand = character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
	return if hand then (hand :: BasePart).CFrame * GRIP else nil
end

-- The weapon asked for last, by character. A model can take a while to load after joining, and two calls may wait at once.
local wanted: { [Model]: string } = {}

function Weapons.equip(character: Model, weapon: string)
	if not wanted[character] then
		character.Destroying:Once(function()
			wanted[character] = nil
			local p = held[character]
			held[character] = nil
			if p then
				Weapons.drop(p)
			end
		end)
	end
	wanted[character] = weapon
	local loaded: string?
	repeat
		loaded = wanted[character]
		if not loaded then
			return
		end
		Mesh.get(loaded)
	until wanted[character] == loaded

	local old = held[character]
	if old then
		if old.kind == loaded and old.model.Parent then
			return
		end
		Weapons.drop(old)
	end
	local p = Weapons.prop(loaded)
	p.character = character
	p.scale = 0.72
	held[character] = p
end

function Weapons.held(character: Model)
	return held[character]
end

function Weapons.hide(character: Model, hidden: boolean)
	local p = held[character]
	if p then
		p.away = hidden
		p.model.Parent = if hidden then nil else workspace
	end
end

function Weapons.drop(p)
	props[p] = nil
	p:destroy()
end

-- Every weapon that is in nobody's hand, for a scene that was cut off.
function Weapons.dropLoose()
	for p in table.clone(props) do
		if not p.character then
			Weapons.drop(p)
		end
	end
end

local RunService = game:GetService("RunService")
-- After the character has moved this frame, so the weapon never trails behind the hand.
RunService:BindToRenderStep("BossHuntWeapons", Enum.RenderPriority.Camera.Value + 5, function()
	for p in props do
		if p.dead then
			props[p] = nil
			continue
		end
		p.t += Clock.dt
		motion(p, p.t, p.rush)
		if p.character then
			if not p.away then
				local cf = Weapons.handCFrame(p.character)
				if cf then
					p.cf = cf * (if p.posed then CFrame.identity else carry(p.kind))
					p:apply()
				end
			end
		else
			p:apply()
		end
	end
end)

function Weapons.icon(weapon: string, parent: GuiObject)
	require(script.Parent.Picture).weapon(parent, weapon)
end

return Weapons
