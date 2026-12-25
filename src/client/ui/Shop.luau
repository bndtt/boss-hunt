--!strict
-- Weapons and farm slots.
local GuiService = game:GetService("GuiService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Sfx = require(script.Parent.Sfx)
local Attach = require(script.Parent.Attach)
local Data = require(script.Parent.Parent.Game.Data)
local Store = require(script.Parent.Parent.Game.Store)
local Net = require(script.Parent.Parent.Game.Net)
local Fx = require(script.Parent.Parent.Game.Fx)

local Shop = {}

-- Two rows of cards; the farm card takes the last two places.
local WIDTH, HEADER, GAP = 616, 58, 8
local CARD_HEIGHT = 120
local COLUMNS = math.ceil((#Data.Config.weapons + 2) / 2)
local CARD_WIDTH = (WIDTH - 36 - GAP * (COLUMNS - 1)) / COLUMNS
local HEIGHT = HEADER + CARD_HEIGHT * 2 + GAP + 14

local function place(index: number): UDim2
	local column, row = (index - 1) % COLUMNS, (index - 1) // COLUMNS
	return UDim2.fromOffset(18 + column * (CARD_WIDTH + GAP), HEADER + row * (CARD_HEIGHT + GAP))
end

local gui = Screen.gui("BossHuntShop", 30)
gui.ClipToDeviceSafeArea = false

local root: TextButton? = nil
local update: ((any) -> ())? = nil
local requesting = false
-- where a gamepad starts: the weapon in the hand, which a press does nothing to
local start: TextButton? = nil

-- One server request at a time, so a fast double tap cannot buy twice.
local function request(successSound: string, send: () -> (boolean, any))
	if requesting then
		return
	end
	requesting = true
	local ok = send()
	requesting = false
	Sfx.play(if ok then successSound else "deny")
end

function Shop.close()
	Attach.close()
	-- closing what is not open would take the gamepad's selection away from the menu that is
	if not root then
		return
	end
	Modal.focus(nil)
	Modal.set("shop", false)
	root:Destroy()
	root, update, start = nil, nil, nil
end

local function coinRow(parent: Frame, amount: number, affordable: boolean)
	Icons.make(parent, "coin", { Position = UDim2.fromScale(0.04, 0.08), Size = UDim2.fromScale(0.26, 0.84) })
	Kit.text(parent, {
		Position = UDim2.fromScale(0.34, 0),
		Size = UDim2.fromScale(0.62, 1),
		Text = Format.short(amount),
		TextColor3 = if affordable then Theme.white else Theme.red,
	})
end

local function weaponCard(panel: Frame, index: number, weapon: any): (any) -> ()
	local id = weapon.id
	local card = Kit.button(panel, {
		Position = place(index),
		Size = UDim2.fromOffset(CARD_WIDTH, CARD_HEIGHT),
	}, function()
		local state = Store.get()
		if not state then
			return
		end
		if state.owned[id] then
			if state.weapon ~= id then
				request("buy", function()
					return Net.equip(id)
				end)
			end
		elseif Data.Rules.weaponSold(Data.Config, id, state) and state.gold >= weapon.price then
			request("buy", function()
				return Net.buy("weapon", id)
			end)
		else
			Sfx.play("deny")
		end
	end)

	local art = Kit.box(card, { Position = UDim2.fromScale(0, -0.07), Size = UDim2.fromScale(1, 0.72) })
	Fx.weaponIcon(id, art)
	local now = Store.get()
	if now and now.weapon == id then
		start = card
	end
	local strength = Kit.box(card, { Size = UDim2.fromScale(0.6, 0.22), ZIndex = 3 })
	Icons.make(strength, "power", { Size = UDim2.fromScale(0.36, 1), ZIndex = 3 })
	Kit.text(strength, {
		Position = UDim2.fromScale(0.36, 0.09),
		Size = UDim2.fromScale(0.62, 0.82),
		Text = `x{weapon.damage}`,
		ZIndex = 3,
	})
	local status = Kit.box(card, { Position = UDim2.fromScale(0.1, 0.76), Size = UDim2.fromScale(0.8, 0.18), ZIndex = 3 })

	local shown = ""
	return function(state: any)
		local owned = state.owned[id] == true
		local equipped = state.weapon == id
		local sold = Data.Rules.weaponSold(Data.Config, id, state)
		local affordable = sold and state.gold >= weapon.price
		local key = `{owned}{equipped}{affordable}{sold}`
		if key == shown then
			return
		end
		shown = key
		status:ClearAllChildren()
		-- to the left while the boss that drops it stands on the right
		strength.Position = UDim2.fromScale(if owned or weapon.price then 0.2 else 0.05, 0.55)
		Kit.skin(card, if equipped then "jade" elseif owned or affordable then "night" elseif weapon.price then "dim" else "red")
		if equipped then
			Icons.make(status, "check", { Position = UDim2.fromScale(0.38, 0), Size = UDim2.fromScale(0.24, 1) })
		elseif owned then
			Kit.text(status, { Size = UDim2.fromScale(1, 1), Text = "EQUIP", TextColor3 = Color3.fromRGB(168, 255, 230) })
		elseif weapon.price then
			coinRow(status, weapon.price, affordable)
			if not sold then
				-- its region is not open yet
				Icons.make(status, "lock", { Position = UDim2.fromScale(0.8, -3.9), Size = UDim2.fromScale(0.3, 1.3) }, Theme.gold)
			end
		else
			-- the reward weapon: a lock next to the creature that drops it
			Icons.make(status, "lock", { Position = UDim2.fromScale(0.08, 0), Size = UDim2.fromScale(0.24, 1) }, Theme.gold)
			local species = Data.Rules.rewardBoss(Data.Config, id)
			if species then
				local boss = Kit.box(status, { Position = UDim2.fromScale(0.52, -1.35), Size = UDim2.fromScale(0.52, 2.4) })
				Fx.picture(boss, species, 1, 1)
			end
		end
	end
end

local function slotRow(panel: Frame): (any) -> ()
	local first = #Data.Config.weapons + 1
	local cells = COLUMNS * 2 - first + 1
	local width = cells * CARD_WIDTH + (cells - 1) * GAP
	local holder = Kit.panel(panel, { Position = place(first), Size = UDim2.fromOffset(width, CARD_HEIGHT), Tone = "night" })
	local step = (width - 20) / Data.Config.maxSlots
	local side = math.min(44, step - 4)
	local boxes: { Frame } = {}
	for index = 1, Data.Config.maxSlots do
		local box = Kit.panel(holder, {
			Position = UDim2.fromOffset(10 + (index - 0.5) * step - side / 2, 10),
			Size = UDim2.fromOffset(side, side),
			Tone = "night",
			Frame = 0.75,
		})
		boxes[index] = box
	end

	local buy = Kit.button(holder, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 61),
		Size = UDim2.fromOffset(190, 50),
		Reach = { 8, 5, 8 },
		Tone = "gold",
	}, function()
		local state = Store.get()
		local price = state and Data.Rules.slotPrice(Data.Config, state.slots)
		if price and state.gold >= price then
			request("buy", function()
				return Net.buy("slot")
			end)
		else
			Sfx.play("deny")
		end
	end)
	Icons.make(buy, "home", { Position = UDim2.fromOffset(9, 2), Size = UDim2.fromOffset(44, 44) })
	Kit.text(buy, { Position = UDim2.fromOffset(49, 6), Size = UDim2.fromOffset(24, 16), Text = "+1" })
	local price = Kit.box(buy, { Position = UDim2.fromOffset(78, 10), Size = UDim2.fromOffset(98, 30) })
	-- what each box holds: a resident's picture, nothing, or a lock
	local held: { string } = {}

	local shown = ""
	return function(state: any)
		for index, box in boxes do
			local resident = state.residents[index]
			local open = index <= state.slots
			local holds = if resident then `{resident.id}` elseif open then "empty" else "lock"
			if held[index] ~= holds then
				held[index] = holds
				Kit.skin(box, if open then "jade" else "dim")
				local old = box:FindFirstChild("Holds")
				if old then
					old:Destroy()
				end
				local inside = Kit.box(box, { Name = "Holds", Position = UDim2.fromScale(0.08, 0.06), Size = UDim2.fromScale(0.84, 0.84) })
				if resident then
					Fx.picture(inside, resident.species, resident.rarity, resident.size)
				elseif not open then
					Icons.make(inside, "lock", { Position = UDim2.fromScale(0.28, 0.24), Size = UDim2.fromScale(0.44, 0.5) }, Color3.fromRGB(143, 148, 221))
				end
			end
		end
		local cost = Data.Rules.slotPrice(Data.Config, state.slots)
		buy.Visible = cost ~= nil
		if not cost then
			if GuiService.SelectedObject == buy then
				Modal.focus(start)
			end
			return
		end
		local affordable = state.gold >= cost
		local key = `{cost}{affordable}`
		if key ~= shown then
			shown = key
			price:ClearAllChildren()
			Kit.skin(buy, if affordable then "gold" else "dim")
			coinRow(price, cost, affordable)
		end
	end
end

function Shop.open()
	if root then
		return
	end
	Modal.set("shop", true)

	-- the dimmed backdrop swallows world taps, and tapping it closes the shop
	local backdrop: TextButton = Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BorderSizePixel = 0,
		BackgroundColor3 = Color3.new(0, 0, 0),
		BackgroundTransparency = 0.5,
		-- far past the safe area, so the dimming reaches every edge of a phone
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(3, 3),
		Selectable = false,
	}, gui)
	backdrop.Activated:Connect(Shop.close)
	root = backdrop

	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 4),
		Size = UDim2.fromOffset(WIDTH, HEIGHT),
	})
	-- the roof stands 43 above the panel, the tassels hang 35 below it
	Screen.fit(gui, holder, 690, HEIGHT + 78, 0.55, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.roof(panel, 676, 52, 9)
	Kit.tassel(panel, 0.04, 34)
	Kit.tassel(panel, 0.96, 34)
	Kit.frets(panel, 16, 9, { 3, 4 })
	Kit.blocker(panel)

	Icons.make(panel, "coin", { Position = UDim2.fromOffset(20, 10), Size = UDim2.fromOffset(38, 38) })
	local gold = Kit.text(panel, {
		Position = UDim2.fromOffset(64, 18),
		Size = UDim2.fromOffset(200, 25),
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})

	local close = Kit.button(panel, {
		Position = UDim2.fromOffset(WIDTH - 58, 8),
		Size = UDim2.fromOffset(42, 42),
		Reach = { 12, 12, 7 },
		Tone = "red",
		ZIndex = 7,
	}, Shop.close)
	Icons.make(close, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	local updaters: { (any) -> () } = {}
	for index, weapon in Data.Config.weapons do
		table.insert(updaters, weaponCard(panel, index, weapon))
	end
	table.insert(updaters, slotRow(panel))
	local door = Attach.door(panel, { Position = UDim2.fromOffset(WIDTH - 200, 8), Size = UDim2.fromOffset(128, 42), ZIndex = 7 }, function()
		Shop.close()
		Attach.open(Shop.open)
	end)
	if door then
		table.insert(updaters, door)
	end

	update = function(state: any)
		gold.Text = Format.exact(state.gold)
		for _, updater in updaters do
			updater(state)
		end
	end
	Shop.refresh(Store.get())
	Kit.pop(panel)
	Modal.focus(start or close)
end

function Shop.refresh(state: any)
	Attach.refresh(state)
	if update and state then
		update(state)
	end
end

function Shop.isOpen(): boolean
	return root ~= nil
end

return Shop
