--!strict
-- Every billboard goes through here so they can all be hidden during a strike and sized to the screen.
local Kit = require(script.Parent.Kit)
local Screen = require(script.Parent.Screen)

local Tags = {}

local registry: { [BillboardGui]: Vector2 } = {}
local visible = true

local function factor(): number
	local camera = workspace.CurrentCamera
	if not camera then
		return 1
	end
	local size = camera.ViewportSize
	return math.clamp(math.min(size.X / 800, size.Y / 450), 0.75, 1.5)
end

local function resize()
	local value = factor()
	for billboard, design in registry do
		billboard.Size = UDim2.fromOffset(design.X * value, design.Y * value)
	end
end

local viewportConnection: RBXScriptConnection? = nil
local function watchCamera()
	if viewportConnection then
		viewportConnection:Disconnect()
	end
	local camera = workspace.CurrentCamera
	if camera then
		viewportConnection = camera:GetPropertyChangedSignal("ViewportSize"):Connect(resize)
	end
	resize()
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(watchCamera)
watchCamera()

-- The billboard's bottom edge sits at offsetY above the adornee, so it never covers what is below it.
function Tags.create(adornee: BasePart, design: Vector2, offsetY: number): BillboardGui
	local value = factor()
	local billboard: BillboardGui = Kit.new("BillboardGui", {
		Adornee = adornee,
		Size = UDim2.fromOffset(design.X * value, design.Y * value),
		SizeOffset = Vector2.new(0, 0.5),
		StudsOffsetWorldSpace = Vector3.new(0, offsetY, 0),
		AlwaysOnTop = true,
		LightInfluence = 0,
		ResetOnSpawn = false,
		Enabled = visible,
	}, Screen.playerGui())
	registry[billboard] = design
	billboard.Destroying:Once(function()
		registry[billboard] = nil
	end)
	return billboard
end

local function show(billboard: BillboardGui)
	billboard.Enabled = visible and not billboard:GetAttribute("Hidden") and not billboard:GetAttribute("Crowded")
end

local ceiling: (() -> number)? = nil

-- The HUD says how low its top row reaches, in screen coordinates.
function Tags.setCeiling(source: () -> number)
	ceiling = source
end

-- Puts the anchor at the top of something tall, or lower when the tag would then cover the HUD. room = pixels to keep
-- free above the anchor, the tag's own height unless given.
function Tags.place(billboard: BillboardGui, anchor: BasePart, feet: Vector3, height: number, room: number?)
	local top = feet + Vector3.new(0, height, 0)
	local crowded = false
	local camera = workspace.CurrentCamera
	if camera and ceiling then
		local point = camera:WorldToScreenPoint(top)
		local lowest = ceiling()
		local limit = lowest + (room or billboard.AbsoluteSize.Y)
		if point.Z > 0 and point.Y < limit then
			-- the world height that shows at the limit, on the upright plane through the creature
			local look = camera.CFrame.LookVector
			local normal = Vector3.new(look.X, 0, look.Z)
			local ray = camera:ScreenPointToRay(point.X, limit)
			local facing = ray.Direction:Dot(normal)
			if facing > 0.05 then
				local y = (ray.Origin + ray.Direction * ((top - ray.Origin):Dot(normal) / facing)).Y
				top = Vector3.new(top.X, math.min(y, top.Y), top.Z)
				-- all of it is behind the HUD: no tag until the player is closer
				crowded = camera:WorldToScreenPoint(feet).Y < lowest
			end
		end
	end
	if anchor.Position ~= top then
		anchor.Position = top
	end
	if crowded ~= (billboard:GetAttribute("Crowded") == true) then
		billboard:SetAttribute("Crowded", crowded)
		show(billboard)
	end
end

function Tags.setVisible(value: boolean)
	visible = value
	for billboard in registry do
		show(billboard)
	end
end

-- Hides one billboard for good, whatever setVisible does to the rest.
function Tags.setHidden(billboard: BillboardGui, hidden: boolean)
	billboard:SetAttribute("Hidden", hidden)
	show(billboard)
end

function Tags.isVisible(): boolean
	return visible
end

-- An invisible client-only part for a billboard to hang on, independent of the creature model.
function Tags.anchor(position: Vector3): Part
	return Kit.new("Part", {
		Name = "BossHuntAnchor",
		Anchored = true,
		CanCollide = false,
		CanQuery = false,
		CanTouch = false,
		Transparency = 1,
		Size = Vector3.one,
		Position = position,
	}, workspace)
end

return Tags
