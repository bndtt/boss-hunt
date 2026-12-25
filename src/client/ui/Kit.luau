--!strict
-- Small builders so every panel and button in the game looks and feels the same.
local TweenService = game:GetService("TweenService")

local Theme = require(script.Parent.Theme)
local Sfx = require(script.Parent.Sfx)

local Kit = {}

function Kit.new(className: string, props: { [string]: any }, parent: Instance?): any
	local instance = Instance.new(className) :: any
	for key, value in props do
		instance[key] = value
	end
	if parent then
		instance.Parent = parent
	end
	return instance
end

function Kit.corner(target: Instance, radius: number?): UICorner
	return Kit.new("UICorner", { CornerRadius = UDim.new(0, radius or 12) }, target)
end

function Kit.stroke(target: Instance, color: Color3, thickness: number?): UIStroke
	return Kit.new("UIStroke", {
		Color = color,
		Thickness = thickness or 2,
		ApplyStrokeMode = Enum.ApplyStrokeMode.Border,
	}, target)
end

local function merged(defaults: { [string]: any }, props: { [string]: any }): { [string]: any }
	for key, value in props do
		defaults[key] = value
	end
	return defaults
end

function Kit.box(parent: Instance?, props: { [string]: any }): Frame
	return Kit.new("Frame", merged({ BorderSizePixel = 0, BackgroundTransparency = 1 }, props), parent)
end

function Kit.panel(parent: Instance?, props: { [string]: any }): Frame
	local frame = Kit.new(
		"Frame",
		merged({ BorderSizePixel = 0, BackgroundColor3 = Theme.ink, BackgroundTransparency = 0.12 }, props),
		parent
	)
	Kit.corner(frame, 12)
	Kit.stroke(frame, Theme.accent, 2)
	return frame
end

function Kit.text(parent: Instance?, props: { [string]: any }): TextLabel
	local label = Kit.new("TextLabel", merged({
		BackgroundTransparency = 1,
		FontFace = Theme.font,
		TextColor3 = Theme.white,
		TextScaled = true,
		Text = "",
	}, props), parent)
	Kit.new("UIStroke", { Color = Theme.ink, Thickness = 2 }, label)
	return label
end

local function tween(scale: UIScale, goal: number, time: number, style: Enum.EasingStyle?)
	TweenService:Create(scale, TweenInfo.new(time, style or Enum.EasingStyle.Quad), { Scale = goal }):Play()
end

-- Bounces a freshly shown element in. Reuses the element's UIScale when it already has one.
function Kit.pop(target: GuiObject)
	local scale = target:FindFirstChildOfClass("UIScale") or Kit.new("UIScale", {}, target)
	local rest = scale:GetAttribute("Rest")
	if not rest then
		rest = scale.Scale
		scale:SetAttribute("Rest", rest)
	end
	scale.Scale = rest * 0.55
	tween(scale, rest, 0.28, Enum.EasingStyle.Back)
end

-- Sits behind a panel's contents and swallows taps, so they do not reach a backdrop underneath.
function Kit.blocker(parent: Instance)
	Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(1, 1),
		ZIndex = 0,
		Selectable = false,
	}, parent)
end

function Kit.button(parent: Instance?, props: { [string]: any }, onActivate: () -> ()): TextButton
	local button = Kit.new("TextButton", merged({
		AutoButtonColor = false,
		BorderSizePixel = 0,
		BackgroundColor3 = Theme.panel,
		Text = "",
	}, props), parent) :: TextButton
	Kit.corner(button, 12)
	Kit.stroke(button, Theme.accent, 2)
	local scale: UIScale = Kit.new("UIScale", {}, button)

	local function isPointer(input: InputObject): boolean
		return input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch
	end
	button.InputBegan:Connect(function(input)
		if isPointer(input) then
			tween(scale, 0.9, 0.07)
		end
	end)
	button.InputEnded:Connect(function(input)
		if isPointer(input) then
			tween(scale, 1, 0.18, Enum.EasingStyle.Back)
		end
	end)
	button.MouseEnter:Connect(function()
		tween(scale, 1.04, 0.1)
	end)
	button.MouseLeave:Connect(function()
		tween(scale, 1, 0.1)
	end)
	button.Activated:Connect(function()
		Sfx.play("click")
		scale.Scale = 0.92
		tween(scale, 1, 0.22, Enum.EasingStyle.Back)
		onActivate()
	end)
	return button
end

return Kit
