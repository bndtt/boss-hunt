--!strict
-- Icons that each fill a square holder: the four main ones are pictures of 3D models, the rest are drawn from frames.
local Theme = require(script.Parent.Theme)
local Kit = require(script.Parent.Kit)

local Icons = {}

local function bar(parent: Instance, x: number, y: number, w: number, h: number, color: Color3, rotation: number?): Frame
	local frame = Kit.box(parent, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(x, y),
		Size = UDim2.fromScale(w, h),
		Rotation = rotation or 0,
		BackgroundTransparency = 0,
		BackgroundColor3 = color,
		ZIndex = parent:IsA("GuiObject") and parent.ZIndex or 1,
	})
	Kit.new("UICorner", { CornerRadius = UDim.new(0.2, 0) }, frame)
	return frame
end

local function ring(parent: Instance, size: number, y: number, color: Color3, thickness: number): Frame
	local frame = Kit.box(parent, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, y),
		Size = UDim2.fromScale(size, size),
	})
	Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, frame)
	Kit.stroke(frame, color, thickness)
	return frame
end

local draw: { [string]: (Frame, Color3?) -> () } = {
	check = function(holder, color)
		local c = color or Theme.green
		bar(holder, 0.28, 0.6, 0.18, 0.42, c, -45)
		bar(holder, 0.62, 0.5, 0.18, 0.78, c, 45)
	end,
	cross = function(holder, color)
		local c = color or Theme.red
		bar(holder, 0.5, 0.5, 0.18, 0.92, c, 45)
		bar(holder, 0.5, 0.5, 0.18, 0.92, c, -45)
	end,
	plus = function(holder, color)
		local c = color or Theme.white
		bar(holder, 0.5, 0.5, 0.2, 0.82, c)
		bar(holder, 0.5, 0.5, 0.82, 0.2, c)
	end,
	up = function(holder, color)
		local c = color or Theme.green
		bar(holder, 0.33, 0.36, 0.18, 0.52, c, 45)
		bar(holder, 0.67, 0.36, 0.18, 0.52, c, -45)
		bar(holder, 0.5, 0.64, 0.2, 0.6, c)
	end,
	timing = function(holder, color)
		local c = color or Theme.gold
		ring(holder, 0.8, 0.5, c, 3)
		local dot = bar(holder, 0.5, 0.5, 0.32, 0.32, c)
		local corner = dot:FindFirstChildOfClass("UICorner") :: UICorner
		corner.CornerRadius = UDim.new(0.5, 0)
	end,
	gear = function(holder, color)
		local c = color or Theme.white
		for turn = 0, 135, 45 do
			bar(holder, 0.5, 0.5, 0.18, 0.96, c, turn)
		end
		local function disc(size: number, fill: Color3, above: number)
			local frame = bar(holder, 0.5, 0.5, size, size, fill)
			frame.ZIndex += above
			local corner = frame:FindFirstChildOfClass("UICorner") :: UICorner
			corner.CornerRadius = UDim.new(0.5, 0)
		end
		disc(0.66, c, 1)
		disc(0.28, Theme.panel, 2)
	end,
	-- an arrow pointing back
	reset = function(holder, color)
		local c = color or Theme.white
		bar(holder, 0.55, 0.5, 0.76, 0.18, c)
		bar(holder, 0.31, 0.35, 0.18, 0.48, c, 45)
		bar(holder, 0.31, 0.65, 0.18, 0.48, c, -45)
	end,
	-- an arrow into a tray
	save = function(holder, color)
		local c = color or Theme.white
		bar(holder, 0.5, 0.33, 0.17, 0.58, c)
		bar(holder, 0.37, 0.47, 0.16, 0.42, c, -45)
		bar(holder, 0.63, 0.47, 0.16, 0.42, c, 45)
		bar(holder, 0.5, 0.88, 0.84, 0.15, c)
		bar(holder, 0.15, 0.76, 0.14, 0.32, c)
		bar(holder, 0.85, 0.76, 0.14, 0.32, c)
	end,
	book = function(holder, color)
		bar(holder, 0.5, 0.55, 0.96, 0.72, color or Theme.red)
		bar(holder, 0.29, 0.49, 0.38, 0.66, Theme.white, 4)
		bar(holder, 0.71, 0.49, 0.38, 0.66, Theme.white, -4)
		bar(holder, 0.5, 0.53, 0.08, 0.72, Theme.gold)
		for _, x in { 0.29, 0.71 } do
			bar(holder, x, 0.37, 0.22, 0.07, Theme.dim)
			bar(holder, x, 0.55, 0.22, 0.07, Theme.dim)
		end
	end,
	sword = function(holder, color)
		bar(holder, 0.6, 0.4, 0.2, 0.92, color or Color3.fromRGB(226, 234, 255), 45)
		bar(holder, 0.62, 0.38, 0.05, 0.78, Theme.white, 45)
		bar(holder, 0.31, 0.69, 0.56, 0.15, Theme.gold, 45)
		bar(holder, 0.18, 0.82, 0.15, 0.34, Color3.fromRGB(190, 122, 70), 45)
	end,
	paw = function(holder, color)
		local c = color or Color3.fromRGB(255, 196, 140)
		for _, pad in { { 0.5, 0.69, 0.56, 0.46 }, { 0.17, 0.46, 0.22, 0.28 }, { 0.38, 0.22, 0.22, 0.3 }, { 0.62, 0.22, 0.22, 0.3 }, { 0.83, 0.46, 0.22, 0.28 } } do
			local frame = bar(holder, pad[1], pad[2], pad[3], pad[4], c)
			local corner = frame:FindFirstChildOfClass("UICorner") :: UICorner
			corner.CornerRadius = UDim.new(0.5, 0)
		end
	end,
	hammer = function(holder, color)
		bar(holder, 0.42, 0.6, 0.17, 0.78, Color3.fromRGB(190, 122, 70), 45)
		bar(holder, 0.66, 0.34, 0.66, 0.32, color or Color3.fromRGB(196, 206, 232), 45)
		bar(holder, 0.66, 0.34, 0.12, 0.34, Theme.gold, 45)
	end,
	-- a list on a scroll, for the daily tasks
	tasks = function(holder, color)
		bar(holder, 0.5, 0.5, 0.6, 0.72, Theme.white)
		for _, y in { 0.15, 0.85 } do
			bar(holder, 0.5, y, 0.8, 0.15, color or Theme.red)
		end
		for _, y in { 0.31, 0.5, 0.69 } do
			bar(holder, 0.32, y, 0.11, 0.09, Theme.gold)
			bar(holder, 0.59, y, 0.32, 0.07, Theme.dim)
\t\tend
\tend,
	music = function(holder, color)
		local c = color or Theme.white
		bar(holder, 0.62, 0.2, 0.62, 0.17, c, -10)
		bar(holder, 0.36, 0.5, 0.1, 0.58, c)
		bar(holder, 0.88, 0.42, 0.1, 0.58, c)
		for _, at in { { 0.24, 0.78 }, { 0.76, 0.7 } } do
			local head = bar(holder, at[1], at[2], 0.34, 0.25, c, -18)
			local corner = head:FindFirstChildOfClass("UICorner") :: UICorner
			corner.CornerRadius = UDim.new(0.5, 0)
		end
	end,
	lock = function(holder, color)
		local c = color or Theme.white
		ring(holder, 0.46, 0.34, c, 3)
		local body = bar(holder, 0.5, 0.66, 0.68, 0.5, c)
		body.ZIndex += 1
	end,
}

-- by icon name, the picture in art/
local PICTURES = { coin = "coin", power = "soul", home = "home", shrine = "gate" }

function Icons.make(parent: Instance, kind: string, props: { [string]: any }, color: Color3?): Frame
	local holder = Kit.box(parent, props)
	if not holder:FindFirstChildOfClass("UIAspectRatioConstraint") then
		Kit.new("UIAspectRatioConstraint", {}, holder)
	end
	local build = draw[kind]
	if PICTURES[kind] then
		Kit.picture(holder, PICTURES[kind], { Size = UDim2.fromScale(1, 1), ZIndex = holder.ZIndex })
	elseif build then
		build(holder, color)
	end
	return holder
end

return Icons
