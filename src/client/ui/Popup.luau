--!strict
-- Short-lived numbers: on screen, or floating over something in the world.
local TweenService = game:GetService("TweenService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Screen = require(script.Parent.Screen)
local Tags = require(script.Parent.Tags)
local Theme = require(script.Parent.Theme)

local Popup = {}

local gui = Screen.gui("BossHuntPopups", 16)

local function content(parent: GuiObject, icons: { string }, text: string, color: Color3)
	local count = #icons
	if text == "" then
		for _, kind in icons do
			Icons.make(parent, kind, { Size = UDim2.fromScale(1, 1) }, color)
		end
		return
	end
	for index, kind in icons do
		Icons.make(parent, kind, {
			Size = UDim2.fromScale(0.21, 0.8),
			Position = UDim2.fromScale((index - 1) * 0.2, 0.1),
		}, if kind == "coin" then nil else color)
	end
	Kit.text(parent, {
		Position = UDim2.fromScale(count * 0.21, 0.05),
		Size = UDim2.fromScale(1 - count * 0.21, 0.9),
		Text = text,
		TextColor3 = color,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
end

-- point is in screen coordinates; the popup is kept fully on screen.
function Popup.screen(point: Vector2, icons: { string }, text: string, color: Color3, big: boolean?)
	local width, height = if big then 200 else 130, if big then 58 else 36
	if text == "" then
		width = height
	end
	local at = Screen.localPoint(gui, point)
	local size = gui.AbsoluteSize
	local x = math.clamp(at.X, width / 2 + 6, math.max(width / 2 + 6, size.X - width / 2 - 6))
	local y = math.clamp(at.Y, height / 2 + 46, math.max(height / 2 + 46, size.Y - height / 2 - 6))
	local frame = Kit.panel(gui, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromOffset(x, y),
		Size = UDim2.fromOffset(width, height),
		Tone = if color == Theme.red then "red" else "night",
		Frame = 0.75,
	})
	local inner = Kit.box(frame, { Position = UDim2.fromScale(0.06, 0.08), Size = UDim2.fromScale(0.9, 0.84) })
	-- the red panel already says "no"
	content(inner, icons, text, if color == Theme.red then Theme.white else color)
	Kit.pop(frame)
	if big then
		-- a quick shake reads as "not enough" without any words
		frame.Rotation = -9
		TweenService:Create(frame, TweenInfo.new(0.5, Enum.EasingStyle.Elastic), { Rotation = 0 }):Play()
	end
	TweenService:Create(frame, TweenInfo.new(1.6, Enum.EasingStyle.Quad), { Position = UDim2.fromOffset(x, y - 40) })
		:Play()
	task.delay(1.6, function()
		local scale = frame:FindFirstChildOfClass("UIScale")
		if scale then
			TweenService:Create(scale, TweenInfo.new(0.18, Enum.EasingStyle.Back, Enum.EasingDirection.In), { Scale = 0 })
				:Play()
		end
		task.delay(0.2, frame.Destroy, frame)
	end)
end

function Popup.world(position: Vector3, text: string)
	local anchor = Tags.anchor(position)
	local billboard = Tags.create(anchor, Vector2.new(82, 26), 0)
	billboard.MaxDistance = 130
	local inner = Kit.box(billboard, { Size = UDim2.fromScale(1, 1) })
	content(inner, { "coin" }, text, Theme.gold)
	TweenService:Create(billboard, TweenInfo.new(1.1), { StudsOffsetWorldSpace = Vector3.new(0, 4, 0) }):Play()
	task.delay(1.1, function()
		billboard:Destroy()
		anchor:Destroy()
	end)
end

return Popup
