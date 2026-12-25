--!strict
-- Weapons and farm slots.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Sfx = require(script.Parent.Sfx)
local Data = require(script.Parent.Parent.Game.Data)
local Store = require(script.Parent.Parent.Game.Store)
local Net = require(script.Parent.Parent.Game.Net)
local Fx = require(script.Parent.Parent.Game.Fx)

local Shop = {}

local gui = Screen.gui("BossHuntShop", 30)

local root: TextButton? = nil
local update: ((any) -> ())? = nil
local requesting = false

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
	Modal.focus(nil)
	Modal.set("shop", false)
	if root then
		root:Destroy()
	end
	root, update = nil, nil
end

local function coinRow(parent: Frame, amount: number, affordable: boolean)
	Icons.make(parent, "coin", { Position = UDim2.fromScale(0.04, 0.08), Size = UDim2.fromScale(0.26, 0.84) })
	Kit.text(parent, {
		Position = UDim2.fromScale(0.34, 0),
		Size = UDim2.fromScale(0.62, 1),
		Text = Format.short(amount),
		TextColor3 = if affordable then Theme.gold else Theme.red,
	})
end

local function weaponCard(panel: Frame, index: number, weapon: any): (any) -> ()
	local id = weapon.id
	local card = Kit.button(panel, {
		Position = UDim2.fromOffset(12 + (index - 1) * 150, 62),
		Size = UDim2.fromOffset(142, 164),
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
		elseif weapon.price and state.gold >= weapon.price then
			request("buy", function()
				return Net.buy("weapon", id)
			end)
		else
			Sfx.play("deny")
		end
	end)
	local stroke = card:FindFirstChildOfClass("UIStroke") :: UIStroke

	local art = Kit.box(card, { Position = UDim2.fromScale(0.08, 0.03), Size = UDim2.fromScale(0.84, 0.55) })
	Fx.weaponIcon(id, art)
	Icons.make(card, "power", { Position = UDim2.fromScale(0.2, 0.6), Size = UDim2.fromScale(0.18, 0.15) })
	Kit.text(card, {
		Position = UDim2.fromScale(0.4, 0.59),
		Size = UDim2.fromScale(0.42, 0.17),
		Text = `x{weapon.damage}`,
		TextColor3 = Theme.accent,
	})
	local status = Kit.box(card, { Position = UDim2.fromScale(0.08, 0.77), Size = UDim2.fromScale(0.84, 0.19) })

	local shown = ""
	return function(state: any)
		local owned = state.owned[id] == true
		local equipped = state.weapon == id
		local affordable = weapon.price ~= nil and state.gold >= weapon.price
		local key = `{owned}{equipped}{affordable}`
		if key == shown then
			return
		end
		shown = key
		status:ClearAllChildren()
		stroke.Color = if equipped then Theme.green elseif owned or affordable then Theme.accent else Theme.dim
		stroke.Thickness = if equipped then 5 else 2
		if equipped then
			Icons.make(status, "check", { Position = UDim2.fromScale(0.38, 0), Size = UDim2.fromScale(0.24, 1) })
		elseif owned then
			Kit.text(status, { Size = UDim2.fromScale(1, 1), Text = "EQUIP", TextColor3 = Theme.accent })
		elseif weapon.price then
			coinRow(status, weapon.price, affordable)
		else
			-- the reward weapon: a lock next to the creature that drops it
			Icons.make(status, "lock", { Position = UDim2.fromScale(0.18, 0), Size = UDim2.fromScale(0.24, 1) })
			local boss = Kit.box(status, { Position = UDim2.fromScale(0.52, -0.2), Size = UDim2.fromScale(0.34, 1.4) })
			Fx.picture(boss, Data.Config.finalSpecies, 1, 1)
		end
	end
end

local function slotRow(panel: Frame): (any) -> ()
	local holder = Kit.box(panel, { Position = UDim2.fromOffset(12, 234), Size = UDim2.fromOffset(592, 66) })
	local boxes: { Frame } = {}
	for index = 1, Data.Config.maxSlots do
		local box = Kit.box(holder, {
			Position = UDim2.fromOffset((index - 1) * 54, 10),
			Size = UDim2.fromOffset(46, 46),
			BackgroundTransparency = 0,
		})
		Kit.corner(box, 10)
		Kit.stroke(box, Theme.dim, 2)
		boxes[index] = box
	end

	local buy = Kit.button(holder, {
		Position = UDim2.fromOffset(Data.Config.maxSlots * 54 + 14, 0),
		Size = UDim2.fromOffset(110, 66),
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
	Icons.make(buy, "plus", { Position = UDim2.fromScale(0.36, 0.08), Size = UDim2.fromScale(0.28, 0.42) })
	local price = Kit.box(buy, { Position = UDim2.fromScale(0.08, 0.54), Size = UDim2.fromScale(0.84, 0.38) })

	local shown = ""
	return function(state: any)
		for index, box in boxes do
			box.BackgroundColor3 = if index <= state.slots then Theme.accent else Theme.panel
		end
		local cost = Data.Rules.slotPrice(Data.Config, state.slots)
		buy.Visible = cost ~= nil
		if not cost then
			return
		end
		local affordable = state.gold >= cost
		local key = `{cost}{affordable}`
		if key ~= shown then
			shown = key
			price:ClearAllChildren()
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
		Size = UDim2.fromScale(1, 1),
		Selectable = false,
	}, gui)
	backdrop.Activated:Connect(Shop.close)
	root = backdrop

	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromOffset(616, 306),
	})
	Screen.fit(gui, holder, 632, 314, 0.55, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), BackgroundTransparency = 0.04 })
	Kit.blocker(panel)

	Icons.make(panel, "coin", { Position = UDim2.fromOffset(16, 14), Size = UDim2.fromOffset(32, 32) })
	local gold = Kit.text(panel, {
		Position = UDim2.fromOffset(56, 14),
		Size = UDim2.fromOffset(220, 32),
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})

	local close = Kit.button(panel, {
		Position = UDim2.fromOffset(558, 8),
		Size = UDim2.fromOffset(48, 48),
	}, Shop.close)
	Icons.make(close, "cross", { Position = UDim2.fromScale(0.22, 0.22), Size = UDim2.fromScale(0.56, 0.56) })

	local updaters: { (any) -> () } = {}
	for index, weapon in Data.Config.weapons do
		table.insert(updaters, weaponCard(panel, index, weapon))
	end
	table.insert(updaters, slotRow(panel))

	update = function(state: any)
		gold.Text = Format.exact(state.gold)
		for _, updater in updaters do
			updater(state)
		end
	end
	Shop.refresh(Store.get())
	Kit.pop(panel)
	Modal.focus(close)
end

function Shop.refresh(state: any)
	if update and state then
		update(state)
	end
end

function Shop.isOpen(): boolean
	return root ~= nil
end

return Shop
