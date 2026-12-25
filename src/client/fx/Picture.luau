-- Pictures for buttons and cards, drawn from the real models. Big ones turn slowly. Small ones, a dozen of which are
-- always on screen, are drawn once: Roblox redraws the whole picture whenever something in it moves.
local RunService = game:GetService("RunService")
local Creatures = require(script.Parent.Creatures)
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))

local Picture = {}

local pictures: { [ViewportFrame]: () -> () } = {}
local moving: { ViewportFrame } = {}

local function onScreen(v: Instance): boolean
	local at: Instance? = v
	while at and not at:IsA("LayerCollector") do
		if at:IsA("GuiObject") and not at.Visible then
			return false
		end
		at = at.Parent
	end
	return at ~= nil and (at :: LayerCollector).Enabled
end

-- The biggest pictures that can be seen are the ones that turn.
local function choose()
	table.clear(moving)
	for v in pictures do
		if not v:IsDescendantOf(game) then
			pictures[v] = nil
		elseif v.AbsoluteSize.Y >= Tune.get("livePictureSize") and onScreen(v) then
			table.insert(moving, v)
		end
	end
	table.sort(moving, function(a, b)
		return a.AbsoluteSize.Y > b.AbsoluteSize.Y
	end)
	for i = #moving, math.floor(Tune.get("livePictures")) + 1, -1 do
		moving[i] = nil
	end
end

local n = 0
RunService.RenderStepped:Connect(function()
	n += 1
	if n % 12 == 0 then
		choose()
	end
	if n % 2 == 0 then
		for _, v in moving do
			pictures[v]()
		end
	end
end)

local function view(parent: GuiObject): (ViewportFrame, Camera)
	local v = Instance.new("ViewportFrame")
	v.Name = "Picture"
	v.BackgroundTransparency = 1
	v.Size = UDim2.fromScale(1, 1)
	v.ZIndex = parent.ZIndex + 1
	v.Ambient = Color3.fromRGB(170, 175, 205)
	v.LightColor = Color3.fromRGB(255, 246, 230)
	v.LightDirection = Vector3.new(0.5, -1, 0.7)
	local cam = Instance.new("Camera")
	cam.FieldOfView = 24
	cam.Parent = v
	v.CurrentCamera = cam
	v.Parent = parent
	return v, cam
end

local function show(parent: GuiObject, asset: string, fit: (any) -> (), turn: (number) -> CFrame, size: Vector3, middle: Vector3)
	local v, cam = view(parent)
	task.spawn(function()
		local ok, p = pcall(Mesh.puppet, asset, v)
		if not ok or not v.Parent then
			return
		end
		fit(p)
		local reach = math.max(size.X, size.Y, size.Z) * 0.5 / math.tan(math.rad(12)) * 1.12
		cam.CFrame = CFrame.lookAt(Vector3.new(0, size.Y * 0.12, -reach), Vector3.zero)
		local function draw()
			p.cf = turn(os.clock()) * CFrame.new(-middle)
			p:apply()
		end
		draw()
		pictures[v] = draw
	end)
end


function Picture.creature(parent: GuiObject, species: string, rarity: number?, _size: number?)
	local info = Creatures.info[species]
	local h = info.height * 1.02
	local wide = math.max(h * 0.9, info.radius * 2.3)
	show(parent, species, function(p)
		if rarity and rarity >= 2 then
			local c = Palette.of(rarity)
			p:tint(c, 0.12 + 0.05 * rarity, c)
		end
	end, function(t)
		return CFrame.Angles(0, math.rad(-24) + math.sin(t * 0.9) * 0.3, 0)
	end, Vector3.new(wide, h, wide), Vector3.new(0, h * 0.5, 0))
end

local SPAN = { JadeSaber = { -3.6, 9.2 }, SunSpear = { -1.5, 10 }, ThunderHammer = { -3, 9 }, JinguBang = { -6.6, 6.6 }, StormRing = { -2.4, 9.3 }, DragonScythe = { -6.6, 11.6 }, ScarabSickle = { -2.2, 10.4 }, Dragonmaw = { -3.2, 12 }, CloudFan = { -2.6, 11.4 }, StarBow = { -9.8, 9.8 } }
SPAN.TideTrident, SPAN.AbyssAnchor = { -2.8, 14.1 }, { -2.8, 14 }
-- blades that are thin from the front, so they are shown from the side
local FLAT = { JadeSaber = true, StormRing = true, DragonScythe = true, ScarabSickle = true, Dragonmaw = true, CloudFan = true, StarBow = true, TideTrident = true, AbyssAnchor = true }
function Picture.weapon(parent: GuiObject, weapon: string)
	local s = SPAN[weapon]
	local len = s[2] - s[1]
	show(parent, weapon, function() end, function(t)
		return CFrame.Angles(0, 0, math.rad(if weapon == "ThunderHammer" then -24 else -40)) * CFrame.Angles(0, (if FLAT[weapon] then 1.5 else 0.5) + math.sin(t * 0.8) * 0.5, 0)
	end, Vector3.new(len, len, len) * 0.82, Vector3.new(0, (s[1] + s[2]) / 2, 0))
end

return Picture
