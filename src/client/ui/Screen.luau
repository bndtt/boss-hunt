--!strict
-- ScreenGuis inside Roblox's safe area (below the top bar, clear of notches), and scaling that keeps
-- fixed design sizes fitting anything from a small phone to 1440p.
local Players = game:GetService("Players")

local Kit = require(script.Parent.Kit)

local Screen = {}

local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui") :: PlayerGui

function Screen.playerGui(): PlayerGui
	return playerGui
end

function Screen.gui(name: string, order: number): ScreenGui
	return Kit.new("ScreenGui", {
		Name = name,
		DisplayOrder = order,
		ResetOnSpawn = false,
		ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets,
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
	}, playerGui)
end

-- What Screen.fit would scale something to on this screen.
function Screen.scale(gui: ScreenGui, referenceWidth: number, referenceHeight: number, minimum: number, maximum: number): number
	local size = gui.AbsoluteSize
	return math.clamp(math.min(size.X / referenceWidth, size.Y / referenceHeight), minimum, maximum)
end

function Screen.fit(
	gui: ScreenGui,
	target: GuiObject,
	referenceWidth: number,
	referenceHeight: number,
	minimum: number,
	maximum: number
): UIScale
	local scale: UIScale = Kit.new("UIScale", {}, target)
	local function apply()
		local size = gui.AbsoluteSize
		if size.X <= 0 or size.Y <= 0 then
			return
		end
		local value = Screen.scale(gui, referenceWidth, referenceHeight, minimum, maximum)
		scale:SetAttribute("Rest", value)
		scale.Scale = value
	end
	local connection = gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(apply)
	target.Destroying:Once(function()
		connection:Disconnect()
	end)
	apply()
	return scale
end

-- A screen point (as returned by Camera:WorldToScreenPoint) as an offset inside this gui.
function Screen.localPoint(gui: ScreenGui, point: Vector2): Vector2
	return point - gui.AbsolutePosition
end

return Screen
