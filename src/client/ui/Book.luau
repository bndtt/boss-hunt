--!strict
-- The soul book: a page per region, a card per creature with the rarities and the biggest size caught.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Data = require(script.Parent.Parent.Game.Data)
local Store = require(script.Parent.Parent.Game.Store)
local Fx = require(script.Parent.Parent.Game.Fx)

local Book = {}

local CARD_WIDTH, CARD_HEIGHT, CARD_GAP = 160, 114, 10
local UNLIT = Color3.fromRGB(27, 22, 62)
local RIM = Color3.fromRGB(112, 116, 188)
local SHADOW = Color3.fromRGB(8, 6, 14)
local REGION_COLORS: { [string]: Color3 } = { Forest = Theme.green, Desert = Theme.gold, Lava = Theme.red }

local gui = Screen.gui("BossHuntBook", 30)
gui.ClipToDeviceSafeArea = false

type Card = {
	species: string,
	frame: Frame,
	art: Frame,
	pips: { { frame: Frame, stroke: UIStroke } },
	stars: { TextLabel },
	shown: string?,
}

local root: TextButton? = nil
local count: TextLabel
local dots: Frame
local pages: Frame
local price: Frame -- the power a closed region asks for
local priceText: TextLabel
local cards: { Card } = {}
local page = 1
local dotsShown: string? = nil

function Book.isOpen(): boolean
	return root ~= nil
end

function Book.close()
	local open = root
	if not open then
		return
	end
	root = nil
	table.clear(cards)
	dotsShown = nil
	Modal.focus(nil)
	Modal.set("book", false)
	open:Destroy()
end

local function regionOpen(region: any, state: any): boolean
	return if state then Data.Rules.regionOpen(Data.Config, region.id, state) else region == Data.Config.regions[1]
end

local function newCard(index: number, species: string, boss: boolean): Card
	local column, row = (index - 1) % 3, (index - 1) // 3
	local frame = Kit.panel(pages, {
		Position = UDim2.fromOffset(column * (CARD_WIDTH + CARD_GAP), row * (CARD_HEIGHT + CARD_GAP - 3)),
		Size = UDim2.fromOffset(CARD_WIDTH, CARD_HEIGHT - 3),
		Tone = "night",
		Frame = 0.75,
	})
	if boss then
		Kit.roof(frame, 130, 18, 4)
	end
	local art = Kit.box(frame, { Position = UDim2.fromOffset(20, 3), Size = UDim2.fromOffset(120, 84) })
	Fx.picture(art, species, 1, 1)

	local stars: { TextLabel } = {}
	for star = 1, #Data.Config.sizes - 1 do
		stars[star] = Kit.text(frame, {
			Position = UDim2.fromOffset(CARD_WIDTH - 25, 7 + (star - 1) * 21),
			Size = UDim2.fromOffset(19, 19),
			Text = "★",
			ZIndex = 4,
		})
	end

	local pips = {}
	local rarities = #Data.Config.rarities
	local step = 21
	local left = (CARD_WIDTH - (rarities - 1) * step - 17) / 2
	for rarity = 1, rarities do
		local pip = Kit.box(frame, {
			Position = UDim2.fromOffset(left + (rarity - 1) * step, CARD_HEIGHT - 27),
			Size = UDim2.fromOffset(17, 17),
			BackgroundTransparency = 0,
			BackgroundColor3 = UNLIT,
			ZIndex = 4,
		})
		Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, pip)
		pips[rarity] = { frame = pip, stroke = Kit.stroke(pip, RIM, 2) }
	end
	return { species = species, frame = frame, art = art, pips = pips, stars = stars, shown = nil }
end

local function paintCard(card: Card, entry: any, open: boolean)
	local mask = ""
	for rarity = 1, #card.pips do
		mask ..= if entry.rarities[rarity] then "1" else "0"
	end
	local key = `{open}{mask}{entry.size}`
	if card.shown == key then
		return
	end
	card.shown = key

	local caught = open and entry.size > 0
	local complete = caught and not string.find(mask, "0", 1, true)
	Kit.skin(card.frame, if complete then "gold" elseif caught then "jade" else "night")
	local picture = card.art:FindFirstChildWhichIsA("ViewportFrame")
	if picture then
		picture.ImageColor3 = if caught then Color3.new(1, 1, 1) else SHADOW
	end
	for rarity, pip in card.pips do
		local lit = open and entry.rarities[rarity] == true
		-- painting rarity 1 first also stops a Celestial pip from shifting on
		Theme.paint(pip.frame, "BackgroundColor3", if lit then rarity else 1)
		if not lit then
			pip.frame.BackgroundColor3 = UNLIT
		end
		pip.stroke.Color = if lit then Theme.white else RIM
		pip.frame.Visible = open
	end
	for star, label in card.stars do
		label.TextColor3 = if entry.size > star then Theme.gold else UNLIT
		label.Visible = open
	end
end

local function paintDots(state: any)
	local key = tostring(page)
	for _, region in Data.Config.regions do
		key ..= if regionOpen(region, state) then "o" else "-"
	end
	if key == dotsShown then
		return
	end
	dotsShown = key
	dots:ClearAllChildren()
	local total = #Data.Config.regions
	for index, region in Data.Config.regions do
		local size = if index == page then 32 else 21
		local open = regionOpen(region, state)
		local dot = Kit.box(dots, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.new(0.5, (index - (total + 1) / 2) * 42, 0.5, 0),
			Size = UDim2.fromOffset(size, size),
			BackgroundTransparency = 0,
			BackgroundColor3 = if open then REGION_COLORS[region.id] or Theme.accent else UNLIT,
		})
		Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, dot)
		Kit.stroke(dot, if index == page then Theme.white else Theme.ink, 3)
		if not open then
			Icons.make(dot, "lock", { Position = UDim2.fromScale(0.18, 0.16), Size = UDim2.fromScale(0.64, 0.68) }, RIM)
		end
	end
end

local function paint(state: any)
	local region = Data.Config.regions[page]
	local entries, found, total = Data.Rules.book(Data.Config, if state then state.seen else {})
	local counted = `{found}/{total}`
	if count.Text ~= counted then
		count.Text = counted
	end
	local open = regionOpen(region, state)
	for _, card in cards do
		paintCard(card, entries[card.species], open)
	end
	paintDots(state)
	price.Visible = not open and region.power ~= nil
	if price.Visible then
		priceText.Text = Format.short(region.power)
		priceText.TextColor3 = if state and state.power >= region.power then Theme.green else Theme.white
	end
end

-- Only the page on show has pictures.
local function show(index: number)
	page = (index - 1) % #Data.Config.regions + 1
	local region = Data.Config.regions[page]
	pages:ClearAllChildren()
	table.clear(cards)
	for place, species in region.species do
		table.insert(cards, newCard(place, species, false))
	end
	table.insert(cards, newCard(#region.species + 1, region.boss, true))
	paint(Store.get())
end

local function regionIndex(id: string): number
	for index, region in Data.Config.regions do
		if region.id == id then
			return index
		end
	end
	return 1
end

-- regionId nil opens the region the player is fighting in.
function Book.open(regionId: string?)
	local state = Store.get()
	local wanted = regionId
		or Data.Rules.currentRegion(Data.Config, if state then state.seals else {}).id
	if root then
		show(regionIndex(wanted))
		return
	end
	Modal.set("book", true)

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
	backdrop.Activated:Connect(Book.close)
	root = backdrop

	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 8),
		Size = UDim2.fromOffset(640, 306),
	})
	Screen.fit(gui, holder, 714, 400, 0.55, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.roof(panel, 700, 52, 9)
	Kit.tassel(panel, 0.04, 34)
	Kit.tassel(panel, 0.96, 34)
	Kit.frets(panel, 16, 9, { 3, 4 })
	Kit.blocker(panel)

	Icons.make(panel, "book", { Position = UDim2.fromOffset(18, 9), Size = UDim2.fromOffset(46, 46) })
	count = Kit.text(panel, {
		Position = UDim2.fromOffset(72, 20),
		Size = UDim2.fromOffset(150, 26),
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	dots = Kit.box(panel, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 14),
		Size = UDim2.fromOffset(180, 40),
	})
	price = Kit.box(panel, { Position = UDim2.fromOffset(440, 17), Size = UDim2.fromOffset(130, 34), Visible = false })
	Icons.make(price, "power", { Size = UDim2.fromOffset(36, 36) })
	priceText = Kit.text(price, {
		Position = UDim2.fromOffset(40, 5),
		Size = UDim2.fromOffset(88, 26),
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	pages = Kit.box(panel, {
		Position = UDim2.fromOffset(70, 66),
		Size = UDim2.fromOffset(3 * CARD_WIDTH + 2 * CARD_GAP, 2 * CARD_HEIGHT + CARD_GAP),
	})

	local close = Kit.button(panel, {
		Position = UDim2.fromOffset(580, 12),
		Size = UDim2.fromOffset(46, 46),
		Reach = { 10, 10, 10 },
		Tone = "red",
		ZIndex = 7,
	}, Book.close)
	Icons.make(close, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	local function arrow(x: number, turn: number, by: number): TextButton
		local button = Kit.button(panel, {
			Position = UDim2.fromOffset(x, 126),
			Size = UDim2.fromOffset(52, 108),
			Reach = { 5, 5, 5 },
			Tone = "jade",
			Frame = 0.85,
		}, function()
			show(page + by)
		end)
		Icons.make(button, "up", {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.fromOffset(38, 38),
			Rotation = turn,
		}, Theme.white)
		return button
	end
	arrow(10, -90, -1)
	local forward = arrow(578, 90, 1)

	show(regionIndex(wanted))
	Kit.pop(panel)
	Modal.focus(forward)
end

function Book.refresh(state: any)
	if root and state then
		paint(state)
	end
end

return Book
