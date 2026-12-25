--!strict
-- The attachments page behind the shop: the weapon in hand with its sockets on the left, everything the smith sells on
-- the right. The gold socket is where the next tap goes. ui/Shop owns it: it opens, closes and refreshes with the shop.
-- With Config.attachments.on = false nothing here is ever built.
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

local Attachments = Data.Attachments

local Attach = {}

local WIDTH, HEADER, GAP = 616, 58, 8
local CARD_WIDTH, CARD_HEIGHT, COLUMNS = 90, 120, 4
local HEIGHT = HEADER + CARD_HEIGHT * 2 + GAP + 14
local LEFT = 186

local gui: ScreenGui? = nil
local root: TextButton? = nil
local update: ((any) -> ())? = nil
local requesting = false
local chosen = 1

-- What value means, as pictures around one number.
local SIGNS: { [string]: { before: string, after: string?, text: (number) -> string } } = {
	damage = { before = "sword", text = function(value)
		return `+{math.floor(value * 100 + 0.5)}%`
	end },
	-- the ring the timing bar shows for such a hit
	perfect = { before = "timing", text = function(value)
		return `+{math.floor(value * 100 + 0.5)}%`
	end },
	boss = { before = "boss", text = function(value)
		return `+{math.floor(value * 100 + 0.5)}%`
	end },
	drum = { before = "timing", text = function(value)
		return `x{value}`
	end },
	-- a hit this much too weak still wins
	second = { before = "cross", after = "check", text = function(value)
		return `{math.floor(value * 100 + 0.5)}%`
	end },
	overkill = { before = "coin", text = function(value)
		return `x{value}`
	end },
	-- seconds of the farm's gold
	jackpot = { before = "home", text = function(value)
		return `{value}s`
	end },
}

function Attach.picture(parent: Instance, id: string, props: { [string]: any }): ImageLabel
	local label = Kit.picture(parent, id, props)
	label.ScaleType = Enum.ScaleType.Fit
	return label
end

local function request(send: () -> (boolean, any)): boolean
	if requesting then
		return false
	end
	requesting = true
	local ok = send()
	requesting = false
	Sfx.play(if ok then "buy" else "deny")
	return ok
end

local function sockets(state: any): { string }
	return Attachments.sockets(Data.Config, state.attachments, state.weapon)
end

local function tapSocket(index: number)
	local state = Store.get()
	if not state or not state.attachments then
		return
	end
	if sockets(state)[index] ~= "" and not request(function()
		return Net.fit(state.weapon, index, nil)
	end) then
		return
	end
	chosen = index
	Attach.refresh(Store.get())
end

local function tapCard(entry: any)
	local state = Store.get()
	if not state or not state.attachments then
		return
	end
	if state.attachments.owned[entry.id] then
		local at = table.find(sockets(state), entry.id)
		if at then
			tapSocket(at)
		else
			request(function()
				return Net.fit(state.weapon, chosen, entry.id)
			end)
		end
	elseif Attachments.sold(Data.Config, Data.Rules, entry.id, state) and state.gold >= entry.price then
		request(function()
			return Net.buy("attachment", entry.id)
		end)
	else
		Sfx.play("deny")
	end
end

-- The lights of one that charges, all gold when it is ready.
local function pips(parent: GuiObject, entry: any, kit: any)
	local count = entry.charge
	local lit = math.min(kit.charge[entry.id] or 0, count)
	local size, step = 8, 10.5
	for index = 1, count do
		local dot = Kit.box(parent, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.new(0.5, (index - (count + 1) / 2) * step, 0.5, 0),
			Size = UDim2.fromOffset(size, size),
			BackgroundTransparency = 0,
			BackgroundColor3 = if lit >= count then Theme.gold elseif index <= lit then Theme.accent else Theme.ink,
			ZIndex = 4,
		})
		Kit.corner(dot, size)
	end
end

local function sign(parent: GuiObject, entry: any)
	local look = SIGNS[entry.kind]
	local row = Kit.box(parent, { Position = UDim2.fromOffset(6, 68), Size = UDim2.fromOffset(CARD_WIDTH - 12, 20), ZIndex = 3 })
	local wide = if look.after then 40 else 54
	local start = (CARD_WIDTH - 12 - 22 - wide - (if look.after then 18 else 0)) / 2
	local first = { Position = UDim2.fromOffset(start, 0), Size = UDim2.fromOffset(20, 20), ZIndex = 3 }
	if look.before == "boss" then
		Fx.picture(Kit.box(row, { Position = UDim2.fromOffset(start - 5, -5), Size = UDim2.fromOffset(29, 29), ZIndex = 3 }), Data.Config.regions[1].boss, 1, 1)
	else
		Icons.make(row, look.before, first)
	end
	Kit.text(row, {
		Position = UDim2.fromOffset(start + 23, 1),
		Size = UDim2.fromOffset(wide, 18),
		Text = look.text(entry.value),
		-- green for what it gives, so that it is never read as a price
		TextColor3 = Theme.green,
		TextXAlignment = Enum.TextXAlignment.Left,
		ZIndex = 3,
	})
	if look.after then
		Icons.make(row, look.after, { Position = UDim2.fromOffset(start + 24 + wide, 2), Size = UDim2.fromOffset(16, 16), ZIndex = 3 })
	end
end

local function card(panel: Frame, index: number, entry: any): (any) -> ()
	local column, row = (index - 1) % COLUMNS, (index - 1) // COLUMNS
	local button = Kit.button(panel, {
		Position = UDim2.fromOffset(LEFT + 28 + column * (CARD_WIDTH + GAP), HEADER + row * (CARD_HEIGHT + GAP)),
		Size = UDim2.fromOffset(CARD_WIDTH, CARD_HEIGHT),
	}, function()
		tapCard(entry)
	end)
	local art = Attach.picture(button, entry.id, {
		AnchorPoint = Vector2.new(0.5, 0),
		-- below the lights, for one that has them
		Position = UDim2.new(0.5, 0, 0, if entry.charge then 12 else 3),
		Size = if entry.charge then UDim2.fromOffset(57, 57) else UDim2.fromOffset(66, 66),
		ZIndex = 2,
	})
	sign(button, entry)
	local status = Kit.box(button, { Position = UDim2.fromOffset(8, 91), Size = UDim2.fromOffset(CARD_WIDTH - 16, 21), ZIndex = 3 })
	local lights = Kit.box(button, { Position = UDim2.fromOffset(6, 2), Size = UDim2.fromOffset(CARD_WIDTH - 12, 12), ZIndex = 4 })

	local shown = ""
	return function(state: any)
		local kit = state.attachments
		local owned = kit.owned[entry.id] == true
		local fitted = table.find(sockets(state), entry.id) ~= nil
		local sold = Attachments.sold(Data.Config, Data.Rules, entry.id, state)
		local affordable = sold and state.gold >= entry.price
		local charge = if owned and entry.charge then kit.charge[entry.id] or 0 else -1
		local key = `{owned}{fitted}{sold}{affordable}{charge}`
		if key == shown then
			return
		end
		shown = key
		Kit.skin(button, if fitted then "jade" elseif owned or affordable then "night" else "dim")
		art.ImageColor3 = if owned or sold then Color3.new(1, 1, 1) else Color3.fromRGB(70, 66, 92)
		lights:ClearAllChildren()
		if charge >= 0 then
			pips(lights, entry, kit)
		end
		status:ClearAllChildren()
		if fitted then
			Icons.make(status, "check", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, 0), Size = UDim2.fromOffset(21, 21) })
		elseif owned then
			Kit.text(status, { Size = UDim2.fromScale(1, 1), Text = "FIT", TextColor3 = Color3.fromRGB(168, 255, 230) })
		else
			Icons.make(status, if sold then "coin" else "lock", { Size = UDim2.fromOffset(21, 21) }, if sold then nil else Theme.gold)
			Kit.text(status, {
				Position = UDim2.fromOffset(25, 1),
				Size = UDim2.new(1, -25, 1, -2),
				Text = Format.short(entry.price),
				TextColor3 = if affordable then Theme.white elseif sold then Theme.red else Theme.dim,
			})
		end
	end
end

local function bench(panel: Frame): (any) -> ()
	local holder = Kit.panel(panel, {
		Position = UDim2.fromOffset(18, HEADER),
		Size = UDim2.fromOffset(LEFT, CARD_HEIGHT * 2 + GAP),
		Tone = "night",
	})
	local art = Kit.box(holder, { Position = UDim2.fromOffset(18, 4), Size = UDim2.fromOffset(150, 122) })
	local strength = Kit.box(holder, { Position = UDim2.fromOffset(44, 120), Size = UDim2.fromOffset(100, 30), ZIndex = 3 })
	Icons.make(strength, "power", { Size = UDim2.fromOffset(28, 28), ZIndex = 3 })
	local times = Kit.text(strength, { Position = UDim2.fromOffset(33, 2), Size = UDim2.fromOffset(66, 26), TextXAlignment = Enum.TextXAlignment.Left, ZIndex = 3 })

	local count = Data.Config.attachments.sockets
	local side = math.min(76, (LEFT - 24) / count - 6)
	local boxes: { TextButton } = {}
	for index = 1, count do
		boxes[index] = Kit.button(holder, {
			Position = UDim2.fromOffset(LEFT / 2 + (index - (count + 1) / 2) * (side + 10) - side / 2, 158),
			Size = UDim2.fromOffset(side, side),
			Frame = 0.8,
		}, function()
			tapSocket(index)
		end)
	end

	local weaponShown = ""
	local held: { string } = {}
	return function(state: any)
		if weaponShown ~= state.weapon then
			weaponShown = state.weapon
			art:ClearAllChildren()
			Fx.weaponIcon(state.weapon, art)
			table.clear(held)
		end
		-- what every hit gets; the ones for bosses and perfect hits show on their own cards
		local boost = Data.Rules.boost(Data.Config, state.attachments, state.weapon, "tap")
		times.Text = `x{math.floor(Data.weapon(state.weapon).damage * boost * 10 + 0.5) / 10}`
		times.TextColor3 = if boost > 1 then Theme.green else Theme.white
		local list = sockets(state)
		-- once filled, the gold socket moves on to an empty one or the next, so that taps on two cards fill both
		if held[chosen] and held[chosen] ~= list[chosen] and list[chosen] ~= "" then
			chosen = table.find(list, "") or chosen % count + 1
		end
		for index, box in boxes do
			Kit.skin(box, if list[index] ~= "" then "jade" else "dim")
			Kit.outline(box, if index == chosen then Theme.gold else nil, 3)
			if held[index] ~= list[index] then
				local before = held[index]
				held[index] = list[index]
				local old = box:FindFirstChild("Holds")
				if old then
					old:Destroy()
				end
				local inside = Kit.box(box, { Name = "Holds", Size = UDim2.fromScale(1, 1), ZIndex = 2 })
				if list[index] == "" then
					Icons.make(inside, "plus", { Position = UDim2.fromScale(0.32, 0.32), Size = UDim2.fromScale(0.36, 0.36), ZIndex = 2 }, Theme.dim)
				else
					Attach.picture(inside, list[index], { Position = UDim2.fromScale(0.06, 0.05), Size = UDim2.fromScale(0.88, 0.88), ZIndex = 2 })
					if before then
						Kit.pop(inside)
					end
				end
			end
		end
	end
end

function Attach.close()
	if not root then
		return
	end
	Modal.focus(nil)
	Modal.set("attach", false)
	root:Destroy()
	root, update = nil, nil
end

-- back returns to the shop.
function Attach.open(back: () -> ())
	local state = Store.get()
	if root or not state or not Attachments.shown(Data.Config, Data.Rules, state) then
		return
	end
	Modal.set("attach", true)
	chosen = Attachments.emptySocket(Data.Config, state.attachments, state.weapon) or 1
	local screen = gui or Screen.gui("BossHuntAttach", 30)
	screen.ClipToDeviceSafeArea = false
	gui = screen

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
	}, screen)
	backdrop.Activated:Connect(Attach.close)
	root = backdrop

	-- the same place and size as the shop, so going back and forth does not jump
	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 8),
		Size = UDim2.fromOffset(WIDTH, HEIGHT),
	})
	Screen.fit(screen, holder, 690, HEIGHT + 78, 0.55, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.roof(panel, 676, 52, 9)
	Kit.tassel(panel, 0.04, 34)
	Kit.tassel(panel, 0.96, 34)
	Kit.frets(panel, 16, 9, { 3, 4 })
	Kit.blocker(panel)

	local function goBack()
		Attach.close()
		back()
	end
	local backButton = Kit.button(panel, { Position = UDim2.fromOffset(16, 8), Size = UDim2.fromOffset(42, 42), ZIndex = 7 }, goBack)
	Icons.make(backButton, "reset", { Position = UDim2.fromScale(0.22, 0.22), Size = UDim2.fromScale(0.56, 0.56) })
	Icons.make(panel, "coin", { Position = UDim2.fromOffset(72, 10), Size = UDim2.fromOffset(38, 38) })
	local gold = Kit.text(panel, {
		Position = UDim2.fromOffset(116, 18),
		Size = UDim2.fromOffset(200, 25),
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	local close = Kit.button(panel, {
		Position = UDim2.fromOffset(WIDTH - 58, 8),
		Size = UDim2.fromOffset(42, 42),
		Tone = "red",
		ZIndex = 7,
	}, Attach.close)
	Icons.make(close, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	local updaters = { bench(panel) }
	for index, entry in Data.Config.attachments.list do
		table.insert(updaters, card(panel, index, entry))
	end
	update = function(now: any)
		gold.Text = Format.exact(now.gold)
		for _, updater in updaters do
			updater(now)
		end
	end
	Attach.refresh(state)
	Kit.pop(panel)
	Modal.focus(close)
end

function Attach.refresh(state: any)
	if update and state and state.attachments then
		update(state)
	end
end

function Attach.isOpen(): boolean
	return root ~= nil
end

-- Whether a socket of the weapon in hand is empty while something could go into it.
function Attach.canFill(state: any): boolean
	if not state.attachments or not Attachments.emptySocket(Data.Config, state.attachments, state.weapon) then
		return false
	end
	local list = sockets(state)
	for _, entry in Data.Config.attachments.list do
		local owned = state.attachments.owned[entry.id]
		local buyable = state.gold >= entry.price and Attachments.sold(Data.Config, Data.Rules, entry.id, state)
		if (owned or buyable) and not table.find(list, entry.id) then
			return true
		end
	end
	return false
end

-- The way in, for the shop's top row: the sockets as they are. Returns its updater, or nil while there is nothing to show.
function Attach.door(panel: Frame, props: { [string]: any }, onTap: () -> ()): ((any) -> ())?
	if not Attachments.on(Data.Config) then
		return nil
	end
	local button: TextButton? = nil
	local shown = ""
	return function(state: any)
		if not state.attachments or not Attachments.shown(Data.Config, Data.Rules, state) then
			return
		end
		local list = sockets(state)
		local fill = Attach.canFill(state)
		local key = `{table.concat(list, ",")}{fill}`
		if key == shown then
			return
		end
		shown = key
		local current = button or Kit.button(panel, props, onTap)
		button = current
		Kit.skin(current, if fill then "gold" else "jade")
		local old = current:FindFirstChild("Holds")
		if old then
			old:Destroy()
		end
		local inside = Kit.box(current, { Name = "Holds", Size = UDim2.fromScale(1, 1) })
		Icons.make(inside, "sword", { Position = UDim2.fromOffset(10, 7), Size = UDim2.fromOffset(28, 28) })
		for index, id in list do
			local box = Kit.panel(inside, {
				Position = UDim2.fromOffset(44 + (index - 1) * 40, 4),
				Size = UDim2.fromOffset(34, 34),
				Tone = "night",
				Frame = 0.55,
			})
			if id == "" then
				Icons.make(box, "plus", { Position = UDim2.fromScale(0.26, 0.26), Size = UDim2.fromScale(0.48, 0.48) }, if fill then Theme.gold else Theme.dim)
			else
				Attach.picture(box, id, { Position = UDim2.fromScale(0.04, 0.02), Size = UDim2.fromScale(0.92, 0.92) })
			end
		end
	end
end

return Attach
