--!strict
-- A small card while a rare spawn is out: its picture, the seconds left, and which way and how far.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Screen = require(script.Parent.Screen)
local Fx = require(script.Parent.Parent.Game.Fx)

local RareNotice = {}

local holder: Frame? = nil
local stroke: UIStroke
local art: Frame
local seconds: TextLabel
local arrow: Frame
local distance: TextLabel

function RareNotice.build(gui: ScreenGui)
	local frame = Kit.box(gui, {
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -10, 0.58, 0),
		Size = UDim2.fromOffset(76, 100),
		Visible = false,
	})
	holder = frame
	Screen.fit(gui, frame, 800, 400, 0.8, 1.7)
	local panel = Kit.panel(frame, { Size = UDim2.fromScale(1, 1) })
	stroke = panel:FindFirstChildOfClass("UIStroke") :: UIStroke
	stroke.Thickness = 4
	art = Kit.box(panel, { Position = UDim2.fromOffset(10, 2), Size = UDim2.fromOffset(56, 52) })
	seconds = Kit.text(panel, { Position = UDim2.fromOffset(8, 52), Size = UDim2.fromOffset(60, 22) })
	arrow = Icons.make(panel, "up", { Position = UDim2.fromOffset(8, 75), Size = UDim2.fromOffset(20, 20) }, Theme.gold)
	distance = Kit.text(panel, {
		Position = UDim2.fromOffset(32, 76),
		Size = UDim2.fromOffset(38, 18),
		TextColor3 = Theme.gold,
	})
end

function RareNotice.show(species: string, rarity: number, size: number)
	local frame = holder
	if not frame then
		return
	end
	-- a Normal rare is a giant one: gold still says "special"
	Theme.paint(stroke, "Color", if rarity >= 2 then rarity else 5)
	art:ClearAllChildren()
	Fx.picture(art, species, rarity, size)
	frame.Visible = true
	Kit.pop(frame)
end

-- turn is in degrees clockwise from straight ahead.
function RareNotice.update(secondsLeft: number, studs: number, turn: number)
	seconds.Text = tostring(math.max(0, math.ceil(secondsLeft)))
	distance.Text = tostring(math.floor(studs + 0.5))
	arrow.Rotation = turn
end

function RareNotice.hide()
	if holder then
		holder.Visible = false
		art:ClearAllChildren()
	end
end

return RareNotice
