--!strict
-- Icons drawn from frames, so the game needs no uploaded images. Each fills a square holder.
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
	coin = function(holder)
		local disc = bar(holder, 0.5, 0.5, 0.92, 0.92, Theme.gold)
		local corner = disc:FindFirstChildOfClass("UICorner") :: UICorner
		corner.CornerRadius = UDim.new(0.5, 0)
		Kit.stroke(disc, Color3.fromRGB(176, 112, 10), 2)
		bar(holder, 0.5, 0.5, 0.34, 0.34, Color3.fromRGB(255, 240, 160), 45)
	end,
	power = function(holder, color)
		local c = color or Theme.accent
		bar(holder, 0.6, 0.3, 0.24, 0.52, c, 32)
		bar(holder, 0.5, 0.5, 0.56, 0.18, c)
		bar(holder, 0.4, 0.7, 0.24, 0.52, c, 32)
	end,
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
	home = function(holder, color)
		local c = color or Theme.white
		bar(holder, 0.32, 0.3, 0.52, 0.14, c, -40)
		bar(holder, 0.68, 0.3, 0.52, 0.14, c, 40)
		bar(holder, 0.5, 0.66, 0.6, 0.48, c)
		local door = bar(holder, 0.5, 0.75, 0.18, 0.3, Theme.ink)
		door.ZIndex += 1
	end,
	-- a gateway: two posts under two beams
	shrine = function(holder, color)
		local c = color or Theme.red
		bar(holder, 0.5, 0.18, 0.96, 0.15, c)
		bar(holder, 0.5, 0.42, 0.76, 0.11, c)
		bar(holder, 0.28, 0.6, 0.13, 0.76, c)
		bar(holder, 0.72, 0.6, 0.13, 0.76, c)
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
	lock = function(holder, color)
		local c = color or Theme.white
		ring(holder, 0.46, 0.34, c, 3)
		local body = bar(holder, 0.5, 0.66, 0.68, 0.5, c)
		body.ZIndex += 1
	end,
}

function Icons.make(parent: Instance, kind: string, props: { [string]: any }, color: Color3?): Frame
	local holder = Kit.box(parent, props)
	if not holder:FindFirstChildOfClass("UIAspectRatioConstraint") then
		Kit.new("UIAspectRatioConstraint", {}, holder)
	end
	local build = draw[kind]
	if build then
		build(holder, color)
	end
	return holder
end

return Icons
