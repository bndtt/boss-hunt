--!strict
-- The three small tasks of the day: a picture, a bar and the gold to collect. Shown only while the State carries tasks,
-- which the server sends only when Config.daily.on.
local GuiService = game:GetService("GuiService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Sfx = require(script.Parent.Sfx)
local Data = require(script.Parent.Parent.Game.Data)
local Net = require(script.Parent.Parent.Game.Net)
local Store = require(script.Parent.Parent.Game.Store)
local Fx = require(script.Parent.Parent.Game.Fx)

local Daily = {}

-- one entry of State.daily
type Task = { id: string, species: string?, have: number, need: number, reward: number, claimed: boolean }

local CARD_WIDTH, CARD_HEIGHT, CARD_GAP, EDGE = 180, 212, 12, 18

local gui = Screen.gui("BossHuntDaily", 30)
gui.ClipToDeviceSafeArea = false

type Card = {
	frame: Frame,
	fill: Frame,
	text: TextLabel,
	button: TextButton,
	coin: Frame,
	reward: TextLabel,
	check: Frame,
	task: Task,
	shown: string?,
}

local root: TextButton? = nil
local holder: Frame
local panel: Frame
local closeButton: TextButton
local cards: { Card } = {}
local listed: string? = nil
local claiming = false
-- made-up tasks from the Showcase, which the real State must not wipe off the screen
local pretending = false

function Daily.isOpen(): boolean
	return root ~= nil
end

function Daily.close()
	local open = root
	if not open then
		return
	end
	root = nil
	listed = nil
	pretending = false
	table.clear(cards)
	Modal.focus(nil)
	Modal.set("daily", false)
	open:Destroy()
end

local function isDone(task: Task): boolean
	return task.have >= task.need
end

-- Whether there is gold to collect, for the mark on the HUD's button.
function Daily.isReady(tasks: { Task }?): boolean
	for _, task in tasks or {} do
		if isDone(task) and not task.claimed then
			return true
		end
	end
	return false
end

local function entry(id: string): any
	for _, task in Data.Config.daily.tasks do
		if task.id == id then
			return task
		end
	end
	return nil
end

local function icon(parent: Instance, kind: string, x: number, y: number, size: number, color: Color3?, above: number?)
	Icons.make(parent, kind, {
		Position = UDim2.fromOffset(x, y),
		Size = UDim2.fromOffset(size, size),
		ZIndex = 1 + (above or 0),
	}, color)
end

-- Draws in a box 100 wide and 84 high. A creature's own picture where there is one, else the signs the HUD already uses.
local function drawPicture(art: Frame, task: Task)
	local id = task.id
	local config = entry(id)
	if task.species then
		Fx.picture(art, task.species, 1, 1)
	elseif id == "world" then
		local boss = Data.Config.world.bosses[1]
		if boss then
			Fx.picture(art, boss.id, 1, 1)
		end
	elseif config and config.rarity then
		local halo = Kit.box(art, {
			Position = UDim2.fromOffset(12, 4),
			Size = UDim2.fromOffset(76, 76),
			BackgroundTransparency = 0.35,
		})
		Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, halo)
		Theme.paint(halo, "BackgroundColor3", config.rarity)
		Kit.stroke(halo, Theme.white, 3)
		icon(art, "power", 13, 3, 74, nil, 1)
	elseif id == "beat" then
		icon(art, "sword", 14, 6, 72)
	elseif id == "perfect" then
		icon(art, "timing", 14, 6, 72)
	elseif id == "good" then
		icon(art, "timing", 14, 6, 72, Theme.accent)
	elseif id == "absorb" then
		icon(art, "power", 4, 0, 80)
		icon(art, "up", 64, 42, 36, nil, 2)
	elseif id == "farm" then
		icon(art, "home", 10, 0, 82)
	elseif id == "overkill" then
		icon(art, "sword", 4, 6, 72)
		Kit.text(art, {
			Position = UDim2.fromOffset(52, 44),
			Size = UDim2.fromOffset(48, 36),
			Text = `x{Data.Config.daily.overkill}`,
			TextColor3 = Theme.gold,
			ZIndex = 4,
		})
	else
		icon(art, "coin", 14, 5, 74)
	end
end

local function claim(card: Card)
	local task = card.task
	if claiming or task.claimed or not isDone(task) then
		return
	end
	claiming = true
	local ok = if pretending then true else Net.daily(task.id)
	claiming = false
	-- the State that follows says it has been collected
	if ok and root and card.frame.Parent then
		Kit.pop(card.frame)
		Sfx.play("buy")
	elseif not ok then
		Sfx.play("deny")
	end
end

local function newCard(index: number, count: number, task: Task): Card
	local width = count * CARD_WIDTH + (count - 1) * CARD_GAP
	local frame = Kit.panel(panel, {
		Position = UDim2.new(0.5, (index - 1) * (CARD_WIDTH + CARD_GAP) - width / 2, 0, 64),
		Size = UDim2.fromOffset(CARD_WIDTH, CARD_HEIGHT),
		Tone = "night",
		Frame = 0.75,
	})
	drawPicture(Kit.box(frame, { Position = UDim2.fromOffset(40, 6), Size = UDim2.fromOffset(100, 84) }), task)
	local config, creature = entry(task.id), if task.species then Data.species(task.species) else nil
	Kit.text(frame, {
		Position = UDim2.fromOffset(10, 92),
		Size = UDim2.fromOffset(CARD_WIDTH - 20, 19),
		Text = if creature then creature.name elseif config then config.name else "",
	})

	local well = Kit.well(frame, { Position = UDim2.fromOffset(12, 115), Size = UDim2.fromOffset(CARD_WIDTH - 24, 26) })
	local track = Kit.box(well, { Position = UDim2.fromOffset(2, 2), Size = UDim2.new(1, -4, 1, -4) })
	local fill = Kit.box(track, { Size = UDim2.fromScale(0, 1), BackgroundTransparency = 0, BackgroundColor3 = Theme.accent })
	Kit.corner(fill, 8)
	local text = Kit.text(track, { Position = UDim2.fromScale(0, 0.06), Size = UDim2.fromScale(1, 0.9), ZIndex = 3 })

	local card: Card
	local button = Kit.button(frame, {
		Position = UDim2.fromOffset(12, 148),
		Size = UDim2.fromOffset(CARD_WIDTH - 24, 54),
		Tone = "dim",
		Frame = 0.85,
		Selectable = true,
	}, function()
		claim(card)
	end)
	local coin = Icons.make(button, "coin", { Position = UDim2.fromOffset(16, 9), Size = UDim2.fromOffset(36, 36) })
	local reward = Kit.text(button, {
		Position = UDim2.fromOffset(58, 13),
		Size = UDim2.fromOffset(86, 28),
		Text = `+{Format.short(task.reward)}`,
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	local check = Icons.make(button, "check", { Position = UDim2.fromOffset(61, 10), Size = UDim2.fromOffset(34, 34) })
	card = {
		frame = frame,
		fill = fill,
		text = text,
		button = button,
		coin = coin,
		reward = reward,
		check = check,
		task = task,
		shown = nil,
	}
	return card
end

local function paintCard(card: Card, task: Task)
	card.task = task
	local key = `{task.have}{task.claimed}`
	if card.shown == key then
		return
	end
	card.shown = key
	local done = isDone(task)
	Kit.skin(card.frame, if done then "jade" else "night")
	card.fill.Size = UDim2.fromScale(math.clamp(task.have / task.need, 0, 1), 1)
	card.fill.Visible = task.have > 0
	card.fill.BackgroundColor3 = if done then Theme.green else Theme.accent
	card.text.Text = `{Format.short(task.have)} / {Format.short(task.need)}`
	Kit.skin(card.button, if done and not task.claimed then "gold" else "dim")
	card.button.Interactable = done and not task.claimed
	if not card.button.Interactable and GuiService.SelectedObject == card.button then
		Modal.focus(closeButton)
	end
	card.coin.Visible = not task.claimed
	card.reward.Visible = not task.claimed
	card.reward.TextColor3 = if done then Theme.white else Theme.gold
	card.check.Visible = task.claimed
end

local function paint(tasks: { Task })
	local key = ""
	for _, task in tasks do
		key ..= `{task.id} {task.species} {task.need} {task.reward};`
	end
	if key ~= listed then
		listed = key
		for _, card in cards do
			card.frame:Destroy()
		end
		table.clear(cards)
		for index, task in tasks do
			cards[index] = newCard(index, #tasks, task)
		end
	end
	for index, task in tasks do
		paintCard(cards[index], task)
	end
end

local function show(tasks: { Task })
	if root then
		paint(tasks)
		return
	end
	Modal.set("daily", true)
	local backdrop: TextButton = Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BorderSizePixel = 0,
		BackgroundColor3 = Color3.new(0, 0, 0),
		BackgroundTransparency = 0.5,
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(3, 3),
		Selectable = false,
	}, gui)
	backdrop.Activated:Connect(Daily.close)
	root = backdrop

	holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 3),
		Size = UDim2.fromOffset(3 * CARD_WIDTH + 2 * CARD_GAP + 2 * EDGE, CARD_HEIGHT + 64 + EDGE),
	})
	-- tight, so that the buttons stay as big as a fingertip on the smallest phone
	Screen.fit(gui, holder, 690, 372, 0.55, 1.8)
	panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.roof(panel, 660, 52, 9)
	Kit.tassel(panel, 0.04, 34)
	Kit.tassel(panel, 0.96, 34)
	Kit.blocker(panel)
	Icons.make(panel, "tasks", { Position = UDim2.fromOffset(22, 12), Size = UDim2.fromOffset(44, 44) })
	closeButton = Kit.button(panel, {
		Position = UDim2.new(1, -66, 0, 7),
		Size = UDim2.fromOffset(54, 54),
		Tone = "red",
		ZIndex = 7,
	}, Daily.close)
	Icons.make(closeButton, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	paint(tasks)
	Kit.pop(panel)
	Modal.focus(closeButton)
	for _, card in cards do
		if card.button.Interactable then
			Modal.focus(card.button)
			break
		end
	end
end

function Daily.open()
	local state = Store.get()
	if state and state.daily and #state.daily > 0 then
		show(state.daily)
	end
end

function Daily.refresh(state: any)
	if not root or pretending or not state then
		return
	end
	if state.daily and #state.daily > 0 then
		paint(state.daily)
	else
		Daily.close()
	end
end

-- For the Showcase: any tasks, also while the real ones are switched off.
function Daily.preview(tasks: { Task })
	Daily.close()
	pretending = true
	show(tasks)
end

return Daily
