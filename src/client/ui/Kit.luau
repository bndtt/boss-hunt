--!strict
-- Small builders so every panel and button in the game looks and feels the same.
local TweenService = game:GetService("TweenService")

local Theme = require(script.Parent.Theme)
local Sfx = require(script.Parent.Sfx)
local Art = require(script.Parent.Art)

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

-- What shows until a frame's picture is unpacked.
local FALLBACK: { [string]: Color3 } = {
	red = Color3.fromRGB(90, 18, 48),
	jade = Color3.fromRGB(12, 106, 98),
	gold = Color3.fromRGB(223, 127, 30),
	night = Color3.fromRGB(41, 42, 102),
	dim = Color3.fromRGB(53, 49, 72),
}
-- design pixels in the frame pictures: the ledge below the frame, and how many picture pixels make one
local LEDGE, PIXELS = 5, 2

function Kit.picture(parent: Instance, name: string, props: { [string]: any }): ImageLabel
	local label = Kit.new("ImageLabel", merged({ BackgroundTransparency = 1, BorderSizePixel = 0 }, props), parent)
	Art.set(label, name)
	return label
end

-- Dresses a frame or button in lacquer: "red", "jade", "gold", "night" or "dim". Call again to change it.
function Kit.skin(target: GuiObject, tone: string)
	if target:GetAttribute("Tone") == tone then
		return
	end
	target:SetAttribute("Tone", tone)
	local skin = target:FindFirstChild("Skin") :: ImageLabel?
	if not skin then
		local thickness = target:GetAttribute("Frame") or 1
		skin = Kit.new("ImageLabel", {
			Name = "Skin",
			BackgroundTransparency = 1,
			Size = UDim2.new(1, 0, 1, LEDGE * thickness),
			SliceScale = thickness / PIXELS,
			ZIndex = 0,
		}, target)
		target.BackgroundTransparency = 0
	end
	target.BackgroundColor3 = FALLBACK[tone]
	Art.set(skin :: ImageLabel, tone, function()
		target.BackgroundTransparency = 1
	end)
end

-- Colours and thickens the line around a panel, on top of its gold frame. nil takes it away.
function Kit.outline(target: Instance, color: Color3?, thickness: number?): UIStroke
	local stroke = target:FindFirstChildOfClass("UIStroke") or Kit.stroke(target, Theme.ink, 0)
	stroke.Enabled = color ~= nil
	if color then
		stroke.Color = color
		stroke.Thickness = thickness or 3
	end
	return stroke
end

local function dressed(className: string, parent: Instance?, defaults: { [string]: any }, props: { [string]: any }): any
	local tone, frame = props.Tone or defaults.Tone, props.Frame or 1
	local all = merged(defaults, props)
	all.Tone, all.Frame = nil, nil
	local target = Kit.new(className, all, parent)
	target:SetAttribute("Frame", frame)
	Kit.corner(target, 14 * frame)
	Kit.skin(target, tone)
	return target
end

-- props may also hold Tone (see Kit.skin) and Frame, the thickness of the gold edge (1 is normal, smaller for small things).
function Kit.panel(parent: Instance?, props: { [string]: any }): Frame
	return dressed("Frame", parent, { BorderSizePixel = 0, Tone = "red" }, props)
end

function Kit.text(parent: Instance?, props: { [string]: any }): TextLabel
	local label = Kit.new("TextLabel", merged({
		BackgroundTransparency = 1,
		FontFace = Theme.font,
		TextColor3 = Theme.white,
		TextScaled = true,
		Text = "",
	}, props), parent)
	Kit.new("UIStroke", { Color = Theme.ink, Thickness = 2.5, LineJoinMode = Enum.LineJoinMode.Round }, label)
	return label
end

-- A curved palace roof sitting on a panel: child of the panel's holder, as wide as it plus the eaves.
function Kit.roof(parent: Instance, width: number, height: number, overlap: number?): ImageLabel
	return Kit.picture(parent, "roof", {
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.new(0.5, 0, 0, overlap or 5),
		Size = UDim2.fromOffset(width, height),
		ZIndex = 6,
	})
end

-- Hangs from a panel's bottom edge, x across.
function Kit.tassel(parent: Instance, x: number, height: number): ImageLabel
	return Kit.picture(parent, "tassel", {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(x, 0, 1, 1),
		Size = UDim2.fromOffset(height * 0.47, height),
		ZIndex = 0,
	})
end

-- The corner pattern. corners: 1 top left, then clockwise.
function Kit.frets(parent: Instance, size: number, inset: number, corners: { number })
	for _, corner in corners do
		local right, bottom = corner == 2 or corner == 3, corner >= 3
		Kit.picture(parent, "fret", {
			AnchorPoint = Vector2.new(if right then 1 else 0, if bottom then 1 else 0),
			Position = UDim2.new(if right then 1 else 0, if right then -inset else inset, if bottom then 1 else 0, if bottom then -inset else inset),
			Size = UDim2.fromOffset(size, size),
			Rotation = (corner - 1) * 90,
		})
	end
end

-- A dark sunken strip with a gold rim, for bars.
function Kit.well(parent: Instance, props: { [string]: any }): Frame
	local frame = Kit.box(parent, props)
	local rim = Kit.picture(frame, "well", { Size = UDim2.fromScale(1, 1), ZIndex = 0 })
	rim.SliceScale = 1 / PIXELS
	return frame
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

-- Takes Tone and Frame like Kit.panel; Tone "plain" is a flat button for the dev menu. Reach = { side, top, bottom } lets
-- a finger hit it that many design pixels outside its edges, for buttons that get small on a phone.
function Kit.button(parent: Instance?, props: { [string]: any }, onActivate: () -> ()): TextButton
	local defaults = { AutoButtonColor = false, BorderSizePixel = 0, Text = "", Tone = "night" }
	local reach: { number }? = props.Reach
	props.Reach = nil
	local button: TextButton
	if props.Tone == "plain" then
		defaults.Tone = nil :: any
		local all = merged(defaults, props)
		all.Tone, all.BackgroundColor3 = nil, props.BackgroundColor3 or Theme.panel
		button = Kit.new("TextButton", all, parent)
		Kit.corner(button, 12)
		Kit.stroke(button, Theme.accent, 2)
	else
		button = dressed("TextButton", parent, defaults, props)
	end
	local scale: UIScale = Kit.new("UIScale", {}, button)

	local function isPointer(input: InputObject): boolean
		return input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch
	end
	local function pressable(target: TextButton)
		target.InputBegan:Connect(function(input)
			if isPointer(input) then
				tween(scale, 0.9, 0.07)
			end
		end)
		target.InputEnded:Connect(function(input)
			if isPointer(input) then
				tween(scale, 1, 0.18, Enum.EasingStyle.Back)
			end
		end)
		target.Activated:Connect(function()
			Sfx.play("click")
			scale.Scale = 0.92
			tween(scale, 1, 0.22, Enum.EasingStyle.Back)
			onActivate()
		end)
	end
	pressable(button)
	if reach then
		local side, top, bottom = reach[1], reach[2], reach[3]
		pressable(Kit.new("TextButton", {
			Name = "Reach",
			Text = "",
			AutoButtonColor = false,
			BackgroundTransparency = 1,
			Position = UDim2.fromOffset(-side, -top),
			Size = UDim2.new(1, side * 2, 1, top + bottom),
			Selectable = false,
		}, button))
	end
	button.MouseEnter:Connect(function()
		tween(scale, 1.04, 0.1)
	end)
	button.MouseLeave:Connect(function()
		tween(scale, 1, 0.1)
	end)
	return button
end

return Kit
