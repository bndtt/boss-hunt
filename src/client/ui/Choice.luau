--!strict
-- ABSORB or FARM. Buttons sit at the screen edges so the floating creature stays in view.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Sfx = require(script.Parent.Sfx)
local Store = require(script.Parent.Parent.Game.Store)
local Data = require(script.Parent.Parent.Game.Data)
local Fx = require(script.Parent.Parent.Game.Fx)

local Choice = {}

-- A tap that was skipping the soul opening must not land on a button that just appeared.
local ARM_SECONDS = 0.45

-- above the show's own layer (Stage, 40), whose cinema bars and "BIG!" would cover the cards
local gui = Screen.gui("BossHuntChoice", 45)

local root: Frame? = nil
local main: Frame? = nil
local row: Frame? = nil
local catchShown: any = nil
local waiter: thread? = nil
local armedAt = 0

function Choice.pick(mode: string, replaceId: string?)
	local thread = waiter
	if not thread or os.clock() < armedAt then
		return
	end
	waiter = nil
	task.spawn(thread, mode, replaceId)
end

-- room is the screen size at which it stands at its full size: larger numbers make it smaller
local function sideHolder(parent: Instance, onRight: boolean, width: number, height: number, y: number, room: Vector2?): Frame
	local holder = Kit.box(parent, {
		AnchorPoint = Vector2.new(if onRight then 1 else 0, 0.5),
		Position = UDim2.new(if onRight then 1 else 0, if onRight then -26 else 26, y, 0),
		Size = UDim2.fromOffset(width, height),
	})
	local at = room or Vector2.new(760, 360)
	Screen.fit(gui, holder, at.X, at.Y, 0.6, 1.8)
	return holder
end

local function bigButton(parent: Frame, tone: string, color: Color3, word: string, onActivate: () -> ()): TextButton
	local button = Kit.button(parent, { Size = UDim2.fromScale(1, 1), Tone = tone }, onActivate)
	Kit.roof(button, 202, 36, 7)
	Kit.tassel(button, 0.12, 40)
	Kit.tassel(button, 0.88, 40)
	Kit.frets(button, 15, 9, { 3, 4 })
	Kit.text(button, {
		Position = UDim2.fromScale(0.08, 0.79),
		Size = UDim2.fromScale(0.84, 0.12),
		Text = word,
		TextColor3 = color,
	})
	return button
end

local function residentCard(
	parent: Frame,
	x: number,
	resident: any,
	onSelect: () -> ()
): (TextButton, UIStroke)
	local card = Kit.button(parent, { Position = UDim2.fromOffset(x, 0), Size = UDim2.fromOffset(94, 130) }, onSelect)
	local stroke = Kit.outline(card, Theme.red, 4)
	local picture = Kit.box(card, { Position = UDim2.fromScale(0.08, 0.02), Size = UDim2.fromScale(0.84, 0.54) })
	Fx.picture(picture, resident.species, resident.rarity, resident.size)

	local stripe = Kit.box(card, {
		Position = UDim2.fromScale(0.12, 0.55),
		Size = UDim2.fromScale(0.76, 0.035),
		BackgroundTransparency = 0,
	})
	Theme.paint(stripe, "BackgroundColor3", resident.rarity)
	if resident.size > 1 then
		Kit.text(picture, {
			Size = UDim2.fromScale(1, 0.26),
			Text = string.rep("★", resident.size - 1),
			TextColor3 = Theme.gold,
			ZIndex = 3,
		})
	end

	Icons.make(card, "coin", { Position = UDim2.fromScale(0.07, 0.62), Size = UDim2.fromScale(0.22, 0.16) })
	Kit.text(card, {
		Position = UDim2.fromScale(0.31, 0.61),
		Size = UDim2.fromScale(0.65, 0.18),
		Text = `{Format.short(resident.gold)}/s`,
		TextColor3 = Theme.gold,
	})
	Icons.make(card, "power", { Position = UDim2.fromScale(0.07, 0.81), Size = UDim2.fromScale(0.22, 0.16) })
	Kit.text(card, {
		Position = UDim2.fromScale(0.31, 0.8),
		Size = UDim2.fromScale(0.65, 0.18),
		Text = `+{Format.short(resident.retire)}`,
		TextColor3 = Theme.accent,
	})
	return card, stroke
end

local function worstIndex(list: { any }): number
	local worst = 1
	for index, resident in list do
		local current = list[worst]
		if resident.gold < current.gold or (resident.gold == current.gold and resident.retire < current.retire) then
			worst = index
		end
	end
	return worst
end

-- Picking which resident makes room, the weakest one to begin with. Both ways out say what they bring: absorbing, the
-- power of this soul; farming, the gold per second of the whole farm afterwards.
function Choice.showReplace()
	local parent = root
	local state = Store.get()
	local residents = if state and catchShown
		then Data.Rules.makeRoom(Data.Config, state.residents, state.slots, catchShown.species)
		else nil
	if not parent or not residents or #residents == 0 then
		return
	end
	if row then
		row:Destroy()
	end
	if main then
		main.Visible = false
	end
	armedAt = os.clock() + 0.25

	local holderFrame = Kit.box(parent, { Size = UDim2.fromScale(1, 1) })
	row = holderFrame

	local count = #residents
	local width = count * 94 + (count - 1) * 6
	local strip = Kit.box(holderFrame, {
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.new(0.5, 0, 1, -8),
		Size = UDim2.fromOffset(width, 130),
	})
	Screen.fit(gui, strip, 620, 360, 0.6, 1.6)

	local catch = catchShown
	local chosen = worstIndex(residents)
	local total: TextLabel, change: TextLabel
	local function promise()
		local difference = catch.gold - residents[chosen].gold
		total.Text = `{Format.short((state :: any).goldPerSec + difference)}/s`
		change.Text = `{if difference < 0 then "-" else "+"}{Format.short(math.abs(difference))}/s`
		change.TextColor3 = if difference < 0 then Theme.red else Theme.green
	end
	local strokes: { UIStroke } = {}
	local function highlight()
		for index, stroke in strokes do
			stroke.Enabled = index == chosen
		end
	end
	for index, resident in residents do
		local _, stroke = residentCard(strip, (index - 1) * 100, resident, function()
			chosen = index
			highlight()
			promise()
		end)
		strokes[index] = stroke
	end
	highlight()

	-- smaller than on the first screen, because six cards below take almost the whole width of a phone
	local room = Vector2.new(890, 425)
	local left = sideHolder(holderFrame, false, 172, 188, 0.37, room)
	local absorb = bigButton(left, "jade", Color3.fromRGB(168, 255, 230), "ABSORB", function()
		Choice.pick("absorb", nil)
	end)
	Icons.make(absorb, "power", { Position = UDim2.fromScale(0.22, 0.05), Size = UDim2.fromScale(0.56, 0.51) })
	Kit.text(absorb, {
		Position = UDim2.fromScale(0.08, 0.56),
		Size = UDim2.fromScale(0.84, 0.2),
		Text = `+{Format.short(catch.absorb)}`,
	})

	local right = sideHolder(holderFrame, true, 172, 188, 0.37, room)
	local confirmButton = bigButton(right, "gold", Color3.fromRGB(255, 240, 160), "FARM", function()
		local resident = residents[chosen]
		if resident then
			Choice.pick("farm", resident.id)
		end
	end)
	Icons.make(confirmButton, "home", { Position = UDim2.fromScale(0.08, 0.02), Size = UDim2.fromScale(0.5, 0.45) })
	local picture = Kit.box(confirmButton, { Position = UDim2.fromScale(0.52, 0.09), Size = UDim2.fromScale(0.4, 0.38), ZIndex = 2 })
	Fx.picture(picture, catch.species, catch.rarity, catch.size)
	Icons.make(confirmButton, "coin", { Position = UDim2.fromScale(0.07, 0.47), Size = UDim2.fromScale(0.2, 0.18) })
	total = Kit.text(confirmButton, { Position = UDim2.fromScale(0.28, 0.46), Size = UDim2.fromScale(0.65, 0.2) })
	change = Kit.text(confirmButton, { Position = UDim2.fromScale(0.28, 0.655), Size = UDim2.fromScale(0.65, 0.125) })
	promise()

	Modal.focus(confirmButton)
end

-- Whether somebody has to leave for this one: the farm is full, or this world boss already lives there.
local function isFull(): boolean
	local state = Store.get()
	return state ~= nil
		and catchShown ~= nil
		and Data.Rules.makeRoom(Data.Config, state.residents, state.slots, catchShown.species) ~= nil
end

function Choice.close()
	Modal.focus(nil)
	Modal.set("choice", false)
	if root then
		root:Destroy()
	end
	root, main, row, catchShown = nil, nil, nil, nil
	local thread = waiter
	waiter = nil
	if thread then
		task.spawn(thread, nil, nil)
	end
end

-- withCard draws the creature in the middle, for when no soul is floating there.
function Choice.show(catch: any, withCard: boolean)
	Choice.close()
	catchShown = catch
	armedAt = os.clock() + ARM_SECONDS
	Modal.set("choice", true)

	local parent = Kit.box(gui, { Size = UDim2.fromScale(1, 1) })
	root = parent
	local mainFrame = Kit.box(parent, { Size = UDim2.fromScale(1, 1) })
	main = mainFrame

	local left = sideHolder(mainFrame, false, 172, 188, 0.45)
	local absorb = bigButton(left, "jade", Color3.fromRGB(168, 255, 230), "ABSORB", function()
		Choice.pick("absorb", nil)
	end)
	Icons.make(absorb, "power", { Position = UDim2.fromScale(0.22, 0.05), Size = UDim2.fromScale(0.56, 0.51) })
	Kit.text(absorb, {
		Position = UDim2.fromScale(0.08, 0.56),
		Size = UDim2.fromScale(0.84, 0.2),
		Text = `+{Format.short(catch.absorb)}`,
	})
	Kit.pop(absorb)

	local right = sideHolder(mainFrame, true, 172, 188, 0.45)
	local farm = bigButton(right, "gold", Color3.fromRGB(255, 240, 160), "FARM", function()
		if os.clock() < armedAt then
			return
		end
		if isFull() then
			Choice.showReplace()
		else
			Choice.pick("farm", nil)
		end
	end)
	Icons.make(farm, "home", { Position = UDim2.fromScale(0.08, 0.05), Size = UDim2.fromScale(0.56, 0.51) })
	local picture = Kit.box(farm, { Position = UDim2.fromScale(0.52, 0.16), Size = UDim2.fromScale(0.42, 0.41), ZIndex = 2 })
	Fx.picture(picture, catch.species, catch.rarity, catch.size)
	Icons.make(farm, "coin", { Position = UDim2.fromScale(0.07, 0.575), Size = UDim2.fromScale(0.2, 0.18) })
	Kit.text(farm, {
		Position = UDim2.fromScale(0.28, 0.56),
		Size = UDim2.fromScale(0.65, 0.2),
		Text = `+{Format.short(catch.gold)}/s`,
	})
	if isFull() then
		local badge = Kit.text(farm, {
			Position = UDim2.fromScale(0.72, 0.03),
			Size = UDim2.fromScale(0.24, 0.2),
			BackgroundTransparency = 0,
			BackgroundColor3 = Theme.red,
			Text = "⇄",
			ZIndex = 3,
		})
		Kit.corner(badge, 8)
	end
	Kit.pop(farm)

	if withCard then
		local holder = Kit.box(mainFrame, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.4),
			Size = UDim2.fromOffset(160, 176),
		})
		Screen.fit(gui, holder, 760, 400, 0.7, 1.8)
		local card = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), Tone = "night" })
		local stroke = Kit.outline(card, Theme.white, 5)
		Theme.paint(stroke, "Color", catch.rarity)
		local art = Kit.box(card, { Position = UDim2.fromScale(0.06, 0.04), Size = UDim2.fromScale(0.88, 0.76) })
		Fx.picture(art, catch.species, catch.rarity, catch.size)
		local stars = Kit.text(card, {
			Position = UDim2.fromScale(0.05, 0.8),
			Size = UDim2.fromScale(0.9, 0.17),
			Text = string.rep("★", catch.rarity),
		})
		Theme.paint(stars, "TextColor3", catch.rarity)
		Kit.pop(card)
	end

	Sfx.play("appear")
	Modal.focus(absorb)
end

-- Yields until the player picks. Returns nil if the menu was closed instead.
function Choice.wait(): (string?, string?)
	if not root or not catchShown then
		return nil, nil
	end
	waiter = coroutine.running()
	return coroutine.yield()
end

return Choice
