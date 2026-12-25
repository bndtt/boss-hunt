--!strict
-- ABSORB or FARM. Buttons sit at the screen edges so the floating creature stays in view.
local UserInputService = game:GetService("UserInputService")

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
local farmButton: TextButton? = nil

local function onGamepad(): boolean
	return UserInputService.PreferredInput == Enum.PreferredInput.Gamepad
end

local function tooEarly(): boolean
	if os.clock() >= armedAt then
		return false
	end
	-- a finger tapping the soul open is not on a button, but A always is: it has to stop before it counts
	if onGamepad() then
		armedAt = os.clock() + ARM_SECONDS
	end
	return true
end

function Choice.pick(mode: string, replaceId: string?)
	local thread = waiter
	if not thread or tooEarly() then
		return
	end
	waiter = nil
	task.spawn(thread, mode, replaceId)
end

local function sideHolder(parent: Instance, onRight: boolean, width: number, height: number, y: number): Frame
	local holder = Kit.box(parent, {
		AnchorPoint = Vector2.new(if onRight then 1 else 0, 0.5),
		Position = UDim2.new(if onRight then 1 else 0, if onRight then -26 else 26, y, 0),
		Size = UDim2.fromOffset(width, height),
	})
	Screen.fit(gui, holder, 760, 360, 0.7, 1.8)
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
	-- the button under it is the one that does something, so a gamepad passes this one by
	local card = Kit.button(parent, { Position = UDim2.fromOffset(x, 0), Size = UDim2.fromOffset(94, 130), Selectable = false }, onSelect)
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
	return card, stroke
end

-- From the second page to the first; on the first there is nothing to go back to.
function Choice.back()
	if not row or not main then
		return
	end
	row:Destroy()
	row = nil
	armedAt = os.clock() + 0.25
	main.Visible = true
	Modal.focus(farmButton)
end

-- The second page, for a full farm, or for a world boss that already lives there: who lives there, and a button under each to absorb it for half its power. The new
-- creature then moves in.
function Choice.showReplace()
	local parent, catch = root, catchShown
	local state = Store.get()
	local residents = if state and catch
		then Data.Rules.makeRoom(Data.Config, state.residents, state.slots, catch.species)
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
	-- a second press of a gamepad's A would land on the first resident's button, which is selected below
	armedAt = os.clock() + ARM_SECONDS

	local page = Kit.box(parent, { Size = UDim2.fromScale(1, 1) })
	row = page
	local holder = Kit.box(page, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 4),
		Size = UDim2.fromOffset(640, 278),
	})
	Screen.fit(gui, holder, 710, 352, 0.55, 1.7)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), Active = true })
	Kit.roof(panel, 700, 48, 9)
	Kit.tassel(panel, 0.04, 30)
	Kit.tassel(panel, 0.96, 30)

	-- the new one, on its way into a full farm
	local art = Kit.box(panel, { Position = UDim2.fromOffset(18, 6), Size = UDim2.fromOffset(62, 56) })
	Fx.picture(art, catch.species, catch.rarity, catch.size)
	Icons.make(panel, "coin", { Position = UDim2.fromOffset(84, 20), Size = UDim2.fromOffset(28, 28) })
	Kit.text(panel, {
		Position = UDim2.fromOffset(114, 21),
		Size = UDim2.fromOffset(84, 25),
		Text = `{Format.short(catch.gold)}/s`,
		TextColor3 = Theme.gold,
	})
	Icons.make(panel, "up", { Position = UDim2.fromOffset(208, 20), Size = UDim2.fromOffset(28, 28), Rotation = 90 }, Theme.white)
	Icons.make(panel, "home", { Position = UDim2.fromOffset(244, 6), Size = UDim2.fromOffset(54, 54) })
	-- a farm holds one of each world boss, however much room it has
	local double = Data.Rules.worldBoss(Data.Config, catch.species) ~= nil and #residents == 1 and residents[1].species == catch.species
	Kit.text(panel, {
		Position = UDim2.fromOffset(302, 18),
		Size = UDim2.fromOffset(210, 30),
		Text = if double then "ONLY 1 PER FARM" else `FARM FULL {#(state :: any).residents}/{(state :: any).slots}`,
	})
	Kit.text(panel, {
		Position = UDim2.fromOffset(60, 64),
		Size = UDim2.fromOffset(520, 19),
		Text = if double then "ABSORB THE OLD ONE FOR 50%" else "ABSORB ONE FOR 50% TO MAKE ROOM",
		TextColor3 = Theme.accent,
	})

	local left = (640 - (#residents * 100 - 6)) / 2
	local first: TextButton? = nil
	for index, resident in residents do
		local x = left + (index - 1) * 100
		local stand = Kit.box(panel, { Position = UDim2.fromOffset(x, 88), Size = UDim2.fromOffset(94, 130) })
		-- only the green button takes it: a finger on the picture must not cost a creature
		local _, stroke = residentCard(stand, 0, resident, function() end)
		stroke.Enabled = false
		local take = Kit.button(panel, {
			Position = UDim2.fromOffset(x, 222),
			Size = UDim2.fromOffset(94, 44),
			Reach = { 2, 0, 11 },
			Tone = "jade",
		}, function()
			Choice.pick("farm", resident.id)
		end)
		Icons.make(take, "power", { Position = UDim2.fromScale(0.04, 0.1), Size = UDim2.fromScale(0.34, 0.76) })
		Kit.text(take, {
			Position = UDim2.fromScale(0.38, 0.22),
			Size = UDim2.fromScale(0.56, 0.54),
			Text = `+{Format.short(resident.retire)}`,
		})
		first = first or take
	end

	local back = Kit.button(panel, {
		Position = UDim2.fromOffset(580, 10),
		Size = UDim2.fromOffset(44, 44),
		Reach = { 12, 10, 10 },
		Tone = "red",
		ZIndex = 7,
	}, Choice.back)
	Icons.make(back, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	Kit.pop(panel)
	Modal.focus(first)
end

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
	root, main, row, catchShown, farmButton = nil, nil, nil, nil, nil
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
		if tooEarly() then
			return
		end
		if isFull() then
			Choice.showReplace()
		else
			Choice.pick("farm", nil)
		end
	end)
	farmButton = farm
	Icons.make(farm, "home", { Position = UDim2.fromScale(0.08, 0.05), Size = UDim2.fromScale(0.56, 0.51) })
	local picture = Kit.box(farm, { Position = UDim2.fromScale(0.52, 0.16), Size = UDim2.fromScale(0.42, 0.41), ZIndex = 2 })
	Fx.picture(picture, catch.species, catch.rarity, catch.size)
	Icons.make(farm, "coin", { Position = UDim2.fromScale(0.07, 0.575), Size = UDim2.fromScale(0.2, 0.18) })
	Kit.text(farm, {
		Position = UDim2.fromScale(0.28, 0.56),
		Size = UDim2.fromScale(0.65, 0.2),
		Text = `+{Format.short(catch.gold)}/s`,
	})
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
