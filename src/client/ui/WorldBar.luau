--!strict
-- The world boss on screen: its big health bar at the top, with the seconds left and one mark for each strike that earns
-- its soul, and the card that says where it is and jumps there when tapped.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Screen = require(script.Parent.Screen)
local Fx = require(script.Parent.Parent.Game.Fx)

local WorldBar = {}

local WIDTH = 330
local PIP, PIP_GAP = 22, 8

export type Bar = { id: string, hp: number, max: number, seconds: number, hurry: boolean, yours: number, need: number }
-- health is nil while the bell still rings; turn is in degrees clockwise from straight ahead
export type Card = { id: string, seconds: number, studs: number, turn: number, health: number?, hurry: boolean }

local bar: Frame
local barArt: Frame
local barFill: Frame
local barText: TextLabel
local barSeconds: TextLabel
local pipRow: Frame
local key: TextLabel
local pips: { { box: Frame, lit: boolean } } = {}
local barId: string? = nil

local card: Frame
local cardArt: Frame
local cardSeconds: TextLabel
local cardArrow: Frame
local cardStuds: TextLabel
local cardHealth: Frame
local cardFill: Frame
local cardId: string? = nil

local tapped: (() -> ())? = nil

local function buildBar(gui: ScreenGui)
	bar = Kit.box(gui, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 2),
		Size = UDim2.fromOffset(WIDTH, 88),
		Visible = false,
	})
	Screen.fit(gui, bar, 800, 400, 0.8, 1.7)
	local panel = Kit.panel(bar, { Position = UDim2.fromOffset(0, 18), Size = UDim2.new(1, 0, 0, 44), Frame = 0.85 })
	Kit.roof(panel, WIDTH + 32, 26, 7)
	Kit.outline(panel, Theme.gold, 3)
	barArt = Kit.box(panel, { Position = UDim2.fromOffset(4, 1), Size = UDim2.fromOffset(44, 42) })
	local well = Kit.well(panel, { Position = UDim2.fromOffset(52, 11), Size = UDim2.fromOffset(218, 24) })
	local track = Kit.box(well, { Position = UDim2.fromOffset(2, 2), Size = UDim2.new(1, -4, 1, -4) })
	barFill = Kit.box(track, { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 0, BackgroundColor3 = Theme.red })
	Kit.corner(barFill, 7)
	barText = Kit.text(track, { Position = UDim2.fromScale(0, 0.04), Size = UDim2.fromScale(1, 0.96), ZIndex = 3 })
	barSeconds = Kit.text(panel, { Position = UDim2.fromOffset(276, 10), Size = UDim2.fromOffset(46, 25) })

	pipRow = Kit.box(bar, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 66),
		Size = UDim2.fromOffset(0, PIP),
	})
	key = Kit.text(pipRow, {
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.fromOffset(-PIP_GAP, 0),
		Size = UDim2.fromOffset(PIP, PIP),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.panel,
		Visible = false,
	})
	Kit.corner(key, 6)
end

local function buildCard(gui: ScreenGui)
	-- as wide as itself plus the shop button, so that at every scale it stands just left of that button
	local holder = Kit.box(gui, {
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -10, 0.36, 0),
		Size = UDim2.fromOffset(164, 104),
	})
	Screen.fit(gui, holder, 800, 400, 0.8, 1.7)
	card = Kit.box(holder, { Size = UDim2.fromOffset(76, 104), Visible = false })
	local button = Kit.button(card, { Size = UDim2.fromScale(1, 1), Tone = "gold", Frame = 0.9, Selectable = true }, function()
		if tapped then
			tapped()
		end
	end)
	Kit.outline(button, Theme.red, 3)
	cardArt = Kit.box(button, { Position = UDim2.fromOffset(3, -16), Size = UDim2.fromOffset(70, 66) })
	cardHealth = Kit.box(button, {
		Position = UDim2.fromOffset(9, 49),
		Size = UDim2.fromOffset(58, 6),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.ink,
	})
	Kit.corner(cardHealth, 3)
	cardFill = Kit.box(cardHealth, { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 0, BackgroundColor3 = Theme.red })
	Kit.corner(cardFill, 3)
	cardSeconds = Kit.text(button, { Position = UDim2.fromOffset(8, 57), Size = UDim2.fromOffset(60, 20) })
	cardArrow = Icons.make(button, "up", { Position = UDim2.fromOffset(11, 79), Size = UDim2.fromOffset(17, 17) }, Theme.white)
	cardStuds = Kit.text(button, { Position = UDim2.fromOffset(31, 80), Size = UDim2.fromOffset(38, 16) })
end

function WorldBar.build(gui: ScreenGui)
	buildBar(gui)
	buildCard(gui)
end

function WorldBar.onTap(handler: () -> ())
	tapped = handler
end

local function setPips(yours: number, need: number)
	if #pips ~= need then
		for _, pip in pips do
			pip.box:Destroy()
		end
		table.clear(pips)
		pipRow.Size = UDim2.fromOffset(math.max(0, need * PIP + (need - 1) * PIP_GAP), PIP)
		for index = 1, need do
			local box = Kit.panel(pipRow, {
				Position = UDim2.fromOffset((index - 1) * (PIP + PIP_GAP), 0),
				Size = UDim2.fromOffset(PIP, PIP),
				Tone = "night",
				Frame = 0.5,
			})
			pips[index] = { box = box, lit = false }
		end
	end
	for index, pip in pips do
		local lit = index <= yours
		if lit ~= pip.lit then
			pip.lit = lit
			Kit.skin(pip.box, if lit then "jade" else "night")
			if lit then
				Icons.make(pip.box, "check", { Name = "Check", Position = UDim2.fromScale(0.14, 0.12), Size = UDim2.fromScale(0.72, 0.72) })
				Kit.pop(pip.box)
			else
				local check = pip.box:FindFirstChild("Check")
				if check then
					check:Destroy()
				end
			end
		end
	end
end

local function clock(label: TextLabel, seconds: number, hurry: boolean)
	label.Text = tostring(math.max(0, math.ceil(seconds)))
	label.TextColor3 = if hurry then Theme.red else Theme.white
end

-- nil hides it.
function WorldBar.bar(show: Bar?)
	if not show then
		if barId then
			barId = nil
			bar.Visible = false
			barArt:ClearAllChildren()
			setPips(0, 0)
		end
		return
	end
	setPips(show.yours, show.need)
	if barId ~= show.id then
		barId = show.id
		Fx.picture(barArt, show.id, 1, 1)
		bar.Visible = true
		Kit.pop(bar)
	end
	barFill.Size = UDim2.fromScale(math.clamp(show.hp / math.max(show.max, 0.01), 0, 1), 1)
	barText.Text = `{math.ceil(show.hp)} / {math.ceil(show.max)}`
	clock(barSeconds, show.seconds, show.hurry)
end

-- nil hides it.
function WorldBar.card(show: Card?)
	if not show then
		if cardId then
			cardId = nil
			card.Visible = false
			cardArt:ClearAllChildren()
		end
		return
	end
	if cardId ~= show.id then
		cardId = show.id
		Fx.picture(cardArt, show.id, 1, 1)
		card.Visible = true
		Kit.pop(card)
	end
	cardHealth.Visible = show.health ~= nil
	cardFill.Size = UDim2.fromScale(math.clamp(show.health or 1, 0, 1), 1)
	clock(cardSeconds, show.seconds, show.hurry)
	cardStuds.Text = tostring(math.floor(show.studs + 0.5))
	cardArrow.Rotation = show.turn
end

-- The E or X beside the marks; nil while pressing it would not strike.
function WorldBar.setKey(text: string?)
	key.Visible = text ~= nil
	key.Text = text or ""
end

-- How low the bar reaches, in screen coordinates.
function WorldBar.bottom(): number
	return pipRow.AbsolutePosition.Y + pipRow.AbsoluteSize.Y
end

return WorldBar
