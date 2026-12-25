local Clock = require(script.Parent.Clock)
local Mesh = require(script.Parent.Mesh)

local Weapons = {}
Weapons.color = {
	JadeSaber = Color3.fromRGB(56, 255, 136), SunSpear = Color3.fromRGB(255, 132, 22),
	ThunderHammer = Color3.fromRGB(110, 205, 255), JinguBang = Color3.fromRGB(255, 164, 38),
	StormRing = Color3.fromRGB(70, 240, 220), DragonScythe = Color3.fromRGB(255, 96, 30),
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

function Weapons.handCFrame(character: Model): CFrame?
	local hand = character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")
	return if hand then (hand :: BasePart).CFrame * GRIP else nil
end

function Weapons.equip(character: Model, weapon: string)
	local old = held[character]
	if old then
		if old.kind == weapon and old.model.Parent then
			return
		end
		old:destroy()
		props[old] = nil
	end
	local p = Weapons.prop(weapon)
	p.character = character
	p.scale = 0.72
	held[character] = p
	character.Destroying:Once(function()
		if held[character] == p then
			held[character] = nil
			props[p] = nil
			p:destroy()
		end
	end)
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
					p.cf = cf * (p.turn or CFrame.identity)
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
