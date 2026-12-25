--!strict
-- The hold-and-release meter. It fills upwards and stands beside the creature, never on it.
local Kit = require(script.Parent.Kit)
local Theme = require(script.Parent.Theme)
local Screen = require(script.Parent.Screen)
local Sfx = require(script.Parent.Sfx)
local Data = require(script.Parent.Parent.Game.Data)
local Project = require(script.Parent.Parent.Game.Project)

local TimingBar = {}

local WIDTH, HEIGHT = 30, 170
local timing = Data.Config.timing
local seconds = Data.BAR_SECONDS

local gui = Screen.gui("BossHuntTiming", 14)

local holder = Kit.box(gui, {
	AnchorPoint = Vector2.new(0.5, 0.5),
	Size = UDim2.fromOffset(WIDTH, HEIGHT),
	Visible = false,
})
local scale = Screen.fit(gui, holder, 800, 420, 0.8, 1.8)

local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), Frame = 0.75 })
local backStroke = Kit.outline(panel, Theme.accent, 3)
local back = Kit.box(panel, {
	Position = UDim2.fromOffset(7, 8),
	Size = UDim2.new(1, -14, 1, -16),
	BackgroundTransparency = 0,
	BackgroundColor3 = Theme.ink,
})
Kit.corner(back, 4)

local fill = Kit.box(back, {
	AnchorPoint = Vector2.new(0, 1),
	Position = UDim2.fromScale(0, 1),
	Size = UDim2.fromScale(1, 0),
	BackgroundColor3 = Theme.white,
	BackgroundTransparency = 0.45,
})
Kit.corner(fill, 4)

local function zone(color: Color3, transparency: number, order: number): Frame
	return Kit.box(back, {
		BackgroundColor3 = color,
		BackgroundTransparency = transparency,
		ZIndex = order,
	})
end

local good = zone(Theme.gold, 0.4, 2)
local perfect = zone(Theme.accent, 0, 3)
Kit.stroke(perfect, Theme.white, 2)

local marker = Kit.box(back, {
	AnchorPoint = Vector2.new(0.5, 0.5),
	Size = UDim2.new(1, 24, 0, 5),
	BackgroundColor3 = Theme.white,
	BackgroundTransparency = 0,
	ZIndex = 5,
})
Kit.stroke(marker, Theme.ink, 1)

local verdict = Kit.text(holder, {
	AnchorPoint = Vector2.new(0.5, 1),
	Position = UDim2.new(0.5, 0, 0, -2),
	Size = UDim2.fromOffset(70, 30),
})

local zoneNow = "tap"
local version = 0

local function stretch(frame: Frame, from: number, to: number)
	frame.Position = UDim2.fromScale(0, 1 - to / seconds)
	frame.Size = UDim2.fromScale(1, (to - from) / seconds)
end

local function place(box: Project.Box?)
	local size = gui.AbsoluteSize
	local half = Vector2.new(WIDTH, HEIGHT) * scale.Scale / 2
	local x, y = size.X * 0.7, size.Y * 0.5
	if box then
		local origin = gui.AbsolutePosition
		x = box.right - origin.X + 16 + half.X
		if x + half.X > size.X - 6 then
			x = box.left - origin.X - 16 - half.X
		end
		y = (box.top + box.bottom) / 2 - origin.Y
	end
	holder.Position = UDim2.fromOffset(
		math.clamp(x, half.X + 6, math.max(half.X + 6, size.X - half.X - 6)),
		math.clamp(y, half.Y + 34, math.max(half.Y + 34, size.Y - half.Y - 6))
	)
end

function TimingBar.update(box: Project.Box?, held: number)
	if not holder.Visible then
		version += 1
		zoneNow = "tap"
		verdict.Text = ""
		backStroke.Color = Theme.accent
		stretch(good, timing.goodMin, timing.goodMax)
		stretch(perfect, timing.perfectMin, timing.perfectMax)
		holder.Visible = true
	end
	place(box)
	local fraction = math.clamp(held / seconds, 0, 1)
	fill.Size = UDim2.fromScale(1, fraction)
	marker.Position = UDim2.fromScale(0.5, 1 - fraction)

	local quality = Data.Rules.quality(Data.Config, held)
	if quality ~= zoneNow then
		zoneNow = quality
		if quality == "perfect" then
			backStroke.Color = Theme.accent
			marker.BackgroundColor3 = Theme.accent
			Sfx.play("perfect")
		elseif quality == "good" then
			backStroke.Color = Theme.gold
			marker.BackgroundColor3 = Theme.gold
			if held < timing.perfectMin then
				Sfx.play("good")
			end
		else
			backStroke.Color = Theme.dim
			marker.BackgroundColor3 = Theme.white
		end
	end
end

function TimingBar.hide()
	version += 1
	holder.Visible = false
	marker.BackgroundColor3 = Theme.white
end

-- Leaves the bar up for a moment with stars for how good the release was.
function TimingBar.finish(quality: string)
	if not holder.Visible or quality == "tap" then
		TimingBar.hide()
		return
	end
	verdict.Text = if quality == "perfect" then "★★" else "★"
	verdict.TextColor3 = if quality == "perfect" then Theme.accent else Theme.gold
	Kit.pop(verdict)
	version += 1
	local mine = version
	task.delay(0.4, function()
		if mine == version then
			TimingBar.hide()
		end
	end)
end

return TimingBar
