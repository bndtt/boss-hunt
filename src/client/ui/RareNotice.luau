--!strict
-- A small card for one rare spawn that is out: its picture, the seconds left, and which way and how far.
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
	-- on a phone the shop button above it (centred at 0.34) needs more room than the screen's share leaves
	local function place()
		local height = gui.AbsoluteSize.Y
		frame.Position = UDim2.new(1, -10, 0, math.max(height * 0.58, height * 0.34 + 110 * Screen.scale(gui, 800, 400, 0.8, 1.7)))
	end
	gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(place)
	place()
	local panel = Kit.panel(frame, { Size = UDim2.fromScale(1, 1), Tone = "gold", Frame = 0.9 })
	stroke = Kit.outline(panel, Theme.gold, 3)
	art = Kit.box(panel, { Position = UDim2.fromOffset(3, -16), Size = UDim2.fromOffset(70, 68) })
	seconds = Kit.text(panel, { Position = UDim2.fromOffset(8, 51), Size = UDim2.fromOffset(60, 21) })
	arrow = Icons.make(panel, "up", { Position = UDim2.fromOffset(11, 74), Size = UDim2.fromOffset(17, 17) }, Theme.white)
	distance = Kit.text(panel, {
		Position = UDim2.fromOffset(31, 75),
		Size = UDim2.fromOffset(38, 16),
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
