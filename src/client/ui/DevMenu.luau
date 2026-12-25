--!strict
-- The dev menu: sliders for Tune (this player only) and Config (the whole server). It is not a Modal, so the game
-- keeps running and stays playable beside it; its own buttons sink the presses that land on it.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Screen = require(script.Parent.Screen)
local Sfx = require(script.Parent.Sfx)
local Net = require(script.Parent.Parent.Game.Net)
local LiveConfig = require(script.Parent.Parent.Game.LiveConfig)
local shared = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared")
local Tune = require(shared:WaitForChild("Tune")) :: any
local DevSpecs = require(shared:WaitForChild("DevSpecs")) :: any

local DevMenu = {}

local TOGGLE_KEY = Enum.KeyCode.F4
local SEND_EVERY = 0.2
local DRAG_SLOP = 6

local player = Players.LocalPlayer

type Item = {
	key: string, -- Tune id or Config path
	server: boolean,
	group: string,
	name: string,
	default: number,
	min: number,
	max: number,
	step: number,
}

type Group = { name: string, server: boolean, items: { Item } }

type Drag = { key: string, stop: () -> () }

local gui: ScreenGui? = nil
local gear: Frame
local root: Frame? = nil
local list: ScrollingFrame
local groups: { Group } = {}
local current = 1
local shape = ""

local rows: { [string]: () -> () } = {}
local tabPaints: { () -> () } = {}
local cleanups: { () -> () } = {}
local drag: Drag? = nil

-- values asked of the server and not answered yet
local drafts: { [string]: number } = {}
local queued: { [string]: { value: number? } } = {}
local order: { string } = {}
local sending = false
local sentAt = 0

local function live(item: Item): number
	return if item.server then LiveConfig.value(item.key) else Tune.get(item.key)
end

local function shown(item: Item): number
	return drafts[item.key] or live(item)
end

local function differs(item: Item, value: number): boolean
	return math.abs(value - item.default) > 1e-7
end

local function refresh(key: string)
	local row = rows[key]
	if row then
		row()
	end
end

local function pump()
	if sending then
		return
	end
	sending = true
	task.spawn(function()
		while #order > 0 do
			local wait = sentAt + SEND_EVERY - os.clock()
			if wait > 0 then
				task.wait(wait)
			end
			local key = table.remove(order, 1)
			local entry = key and queued[key]
			if key and entry then
				queued[key] = nil
				sentAt = os.clock()
				local ok = Net.dev(key, entry.value)
				-- a newer value or a finger still on the slider outranks this answer
				local active = drag
				if not queued[key] and not (active and active.key == key) then
					drafts[key] = nil
					refresh(key)
					if not ok then
						Sfx.play("deny")
					end
				end
			end
		end
		sending = false
	end)
end

local function send(key: string, value: number?)
	if not queued[key] then
		table.insert(order, key)
	end
	queued[key] = { value = value }
	pump()
end

local function set(item: Item, value: number)
	if item.server then
		drafts[item.key] = value
		send(item.key, value)
	else
		Tune.set(item.key, if differs(item, value) then value else nil)
	end
	refresh(item.key)
end

local function reset(item: Item)
	if item.server then
		drafts[item.key] = item.default
		send(item.key, nil)
	else
		Tune.set(item.key, nil)
	end
	refresh(item.key)
end

local function resetGroup(group: Group)
	local left: { Item } = {}
	for _, item in group.items do
		if differs(item, shown(item)) then
			if item.server then
				queued[item.key] = nil
				table.insert(left, item)
			else
				reset(item)
			end
		end
	end
	if #left == 0 then
		return
	end
	task.spawn(function()
		while sending do
			task.wait()
		end
		-- one value may have to go back before another is allowed to, so refusals get another round
		local progressed = true
		while progressed and #left > 0 do
			progressed = false
			for index = #left, 1, -1 do
				local key = left[index].key
				if Net.dev(key, nil) then
					table.remove(left, index)
					progressed = true
					drafts[key] = nil
					refresh(key)
				end
			end
		end
		for _, item in left do
			drafts[item.key] = nil
			refresh(item.key)
		end
		if #left > 0 then
			Sfx.play("deny")
		end
	end)
end

local function save()
	local changed = {}
	for _, group in groups do
		for _, item in group.items do
			local value = live(item)
			if differs(item, value) then
				table.insert(changed, { key = item.key, value = value })
			end
		end
	end
	print(DevSpecs.line(changed))
end

-- A mouse drags at once. A finger must first move sideways, so that a swipe up or down still scrolls the list.
local function startDrag(item: Item, track: GuiObject, input: InputObject)
	-- a release that never arrived must not lock the sliders for good
	if drag then
		drag.stop()
	end
	local touch = input.UserInputType == Enum.UserInputType.Touch
	local from = input.Position
	local locked = false
	local connections: { RBXScriptConnection } = {}

	local function moveTo(x: number)
		local fraction = math.clamp((x - track.AbsolutePosition.X) / math.max(1, track.AbsoluteSize.X), 0, 1)
		local value = DevSpecs.snap(item, item.min + fraction * (item.max - item.min))
		if value ~= shown(item) then
			set(item, value)
		end
	end

	local function stop()
		for _, connection in connections do
			connection:Disconnect()
		end
		table.clear(connections)
		drag = nil
		list.ScrollingEnabled = true
		if item.server and drafts[item.key] then
			send(item.key, drafts[item.key])
		end
	end

	local function lock()
		locked = true
		list.ScrollingEnabled = false
	end

	drag = { key = item.key, stop = stop }
	table.insert(
		connections,
		UserInputService.InputChanged:Connect(function(moved)
			local mine = if touch then moved == input else moved.UserInputType == Enum.UserInputType.MouseMovement
			if not mine then
				return
			end
			if not locked then
				local away = moved.Position - from
				if math.abs(away.X) > DRAG_SLOP and math.abs(away.X) >= math.abs(away.Y) then
					lock()
				elseif math.abs(away.Y) > DRAG_SLOP then
					stop()
					return
				else
					return
				end
			end
			moveTo(moved.Position.X)
		end)
	)
	table.insert(
		connections,
		UserInputService.InputEnded:Connect(function(ended)
			local mine = if touch then ended == input else ended.UserInputType == Enum.UserInputType.MouseButton1
			if mine then
				-- a tap that never moved jumps there
				if not locked then
					moveTo(from.X)
				end
				stop()
			end
		end)
	)
	table.insert(connections, UserInputService.WindowFocusReleased:Connect(stop))

	if not touch then
		lock()
		moveTo(from.X)
	end
end

local function makeRow(item: Item, scale: number, index: number)
	local function px(value: number): number
		return math.floor(value * scale + 0.5)
	end

	local row = Kit.box(list, {
		Size = UDim2.new(1, -px(8), 0, px(52)),
		LayoutOrder = index,
		BackgroundTransparency = 0.2,
		BackgroundColor3 = Theme.panel,
	})
	Kit.corner(row, px(8))

	local name = Kit.text(row, {
		Position = UDim2.fromOffset(px(8), px(5)),
		Size = UDim2.new(1, -px(100), 0, px(18)),
		Text = item.name,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	Kit.new("UITextSizeConstraint", { MaxTextSize = px(14) }, name)

	local box: TextBox = Kit.new("TextBox", {
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -px(32), 0, px(3)),
		Size = UDim2.fromOffset(px(56), px(22)),
		BorderSizePixel = 0,
		BackgroundColor3 = Theme.ink,
		FontFace = Theme.font,
		TextColor3 = Theme.white,
		TextScaled = true,
		ClearTextOnFocus = true,
		Text = "",
	}, row)
	Kit.corner(box, px(6))
	Kit.new("UITextSizeConstraint", { MaxTextSize = px(15) }, box)

	local back = Kit.button(row, { Tone = "plain",
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -px(4), 0, px(3)),
		Size = UDim2.fromOffset(px(24), px(22)),
		Visible = false,
	}, function()
		reset(item)
	end)
	Icons.make(back, "reset", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(0.75, 0.75),
	}, Theme.gold)

	-- taller than the line it shows, so a finger can hit it
	local hit: TextButton = Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BackgroundTransparency = 1,
		Position = UDim2.fromOffset(px(8), px(27)),
		Size = UDim2.new(1, -px(16), 0, px(24)),
		Selectable = false,
	}, row)
	local track = Kit.box(hit, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.new(1, -px(14), 0, px(6)),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.dim,
	})
	Kit.corner(track, px(3))
	local span = item.max - item.min
	local function fractionOf(value: number): number
		return if span > 0 then math.clamp((value - item.min) / span, 0, 1) else 0
	end
	local fill = Kit.box(track, { BackgroundTransparency = 0 })
	Kit.corner(fill, px(3))
	Kit.box(track, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(fractionOf(item.default), 0.5),
		Size = UDim2.fromOffset(px(2), px(12)),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.white,
		ZIndex = 2,
	})
	local knob = Kit.box(track, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Size = UDim2.fromOffset(px(16), px(16)),
		BackgroundTransparency = 0,
		ZIndex = 3,
	})
	Kit.corner(knob, px(8))

	hit.InputBegan:Connect(function(input)
		local kind = input.UserInputType
		local press = kind == Enum.UserInputType.MouseButton1 or kind == Enum.UserInputType.Touch
		if press and input.UserInputState == Enum.UserInputState.Begin then
			startDrag(item, track, input)
		end
	end)

	local function paint()
		local value = shown(item)
		local changed = differs(item, value)
		local color = if changed then Theme.gold else Theme.accent
		local text = DevSpecs.format(value)
		box.PlaceholderText = text
		if not box:IsFocused() then
			box.Text = text
		end
		box.TextColor3 = if changed then Theme.gold else Theme.white
		name.TextColor3 = box.TextColor3
		row.BackgroundColor3 = if changed then Theme.panel:Lerp(Theme.gold, 0.18) else Theme.panel
		fill.BackgroundColor3 = color
		knob.BackgroundColor3 = color
		fill.Size = UDim2.fromScale(fractionOf(value), 1)
		knob.Position = UDim2.fromScale(fractionOf(value), 0.5)
		back.Visible = changed
	end

	box.FocusLost:Connect(function()
		local typed = string.gsub(box.Text, "%s", "")
		typed = string.gsub(typed, ",", ".")
		local value = DevSpecs.typed(item, tonumber(typed))
		if value and value ~= shown(item) then
			set(item, value)
		end
		paint()
	end)

	rows[item.key] = paint
	if not item.server then
		local connection = Tune.changed(item.key, paint)
		table.insert(cleanups, function()
			connection:Disconnect()
		end)
	end
	paint()
end

local function clearRows()
	if drag then
		drag.stop()
	end
	for _, cleanup in cleanups do
		cleanup()
	end
	table.clear(cleanups)
	table.clear(rows)
end

local function showGroup(index: number, scale: number)
	clearRows()
	current = index
	for _, child in list:GetChildren() do
		if child:IsA("GuiObject") then
			child:Destroy()
		end
	end
	list.CanvasPosition = Vector2.zero
	for at, item in groups[index].items do
		makeRow(item, scale, at)
	end
	for _, paint in tabPaints do
		paint()
	end
end

local function close()
	if not root then
		return
	end
	clearRows()
	table.clear(tabPaints)
	root:Destroy()
	root = nil
	gear.Visible = true
end

-- Panel width, height and scale, and the gear's place beside the wider of the two bars at the top.
local function measure(size: Vector2): (number, number, number, number)
	local hud = math.clamp(math.min(size.X / 800, size.Y / 400), 0.8, 1.7)
	local scale = math.clamp(math.min(size.X / 800, size.Y / 400), 1, 1.4)
	-- as wide as the space right of the goal bar, and never much over 40% of the screen
	local free = size.X / 2 - 125 * hud - 6
	local width = math.floor(math.clamp(math.min(free, size.X * 0.4), 200, 270 * scale))
	local height = math.floor(size.Y - 8)
	return width, height, scale, math.floor(188 * hud + 4)
end

local function open()
	local screen = gui
	if not screen or root or screen.AbsoluteSize.X <= 0 then
		return
	end
	local width, height, scale = measure(screen.AbsoluteSize)
	local function px(value: number): number
		return math.floor(value * scale + 0.5)
	end

	-- a button so that no press on the panel reaches the world or the camera
	local panel: TextButton = Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BorderSizePixel = 0,
		BackgroundColor3 = Theme.ink,
		BackgroundTransparency = 0.12,
		AnchorPoint = Vector2.new(1, 0),
		Position = UDim2.new(1, -4, 0, 4),
		Size = UDim2.fromOffset(width, height),
		Selectable = false,
	}, screen)
	Kit.corner(panel, px(12))
	Kit.stroke(panel, Theme.accent, 2)
	root = panel
	gear.Visible = false

	local function headerButton(icon: string, color: Color3?, onActivate: () -> ()): (TextButton, Frame)
		local button = Kit.button(panel, { Tone = "plain", Size = UDim2.fromOffset(px(40), px(32)) }, onActivate)
		local art = Icons.make(button, icon, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.fromScale(0.68, 0.68),
		}, color)
		return button, art
	end

	local resetAll = headerButton("reset", Theme.gold, function()
		resetGroup(groups[current])
	end)
	resetAll.Position = UDim2.fromOffset(px(6), px(6))

	local saveButton: TextButton
	local saveArt: Frame
	local tick: Frame? = nil
	saveButton, saveArt = headerButton("save", Theme.accent, function()
		save()
		if tick then
			return
		end
		saveArt.Visible = false
		local mark = Icons.make(saveButton, "check", {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.fromScale(0.68, 0.68),
		})
		tick = mark
		task.delay(1, function()
			mark:Destroy()
			saveArt.Visible = true
			tick = nil
		end)
	end)
	saveButton.Position = UDim2.fromOffset(px(52), px(6))

	local closeButton = headerButton("cross", nil, close)
	closeButton.AnchorPoint = Vector2.new(1, 0)
	closeButton.Position = UDim2.new(1, -px(6), 0, px(6))

	local tabs: ScrollingFrame = Kit.new("ScrollingFrame", {
		BackgroundTransparency = 1,
		BorderSizePixel = 0,
		Position = UDim2.fromOffset(px(4), px(42)),
		Size = UDim2.new(1, -px(8), 0, px(36)),
		CanvasSize = UDim2.new(),
		AutomaticCanvasSize = Enum.AutomaticSize.X,
		ScrollingDirection = Enum.ScrollingDirection.X,
		ScrollBarThickness = px(3),
	}, panel)
	Kit.new("UIListLayout", {
		FillDirection = Enum.FillDirection.Horizontal,
		SortOrder = Enum.SortOrder.LayoutOrder,
		Padding = UDim.new(0, px(5)),
	}, tabs)
	Kit.new("UIPadding", {
		PaddingLeft = UDim.new(0, 2),
		PaddingRight = UDim.new(0, 2),
		PaddingTop = UDim.new(0, 2),
	}, tabs)
	-- a mouse has no swipe
	tabs.InputChanged:Connect(function(input)
		if input.UserInputType == Enum.UserInputType.MouseWheel then
			tabs.CanvasPosition -= Vector2.new(input.Position.Z * px(60), 0)
		end
	end)

	for index, group in groups do
		-- gold tabs change the whole server, teal tabs only this screen
		local color = if group.server then Theme.gold else Theme.accent
		local button = Kit.button(tabs, { Tone = "plain",
			Size = UDim2.fromOffset(px(math.max(48, #group.name * 8 + 16)), px(28)),
			LayoutOrder = index,
		}, function()
			showGroup(index, scale)
		end)
		local stroke = button:FindFirstChildOfClass("UIStroke") :: UIStroke
		stroke.Color = color
		local label = Kit.text(button, {
			Position = UDim2.fromScale(0.08, 0.18),
			Size = UDim2.fromScale(0.84, 0.64),
			Text = group.name,
		})
		table.insert(tabPaints, function()
			local chosen = index == current
			button.BackgroundColor3 = if chosen then color else Theme.panel
			label.TextColor3 = if chosen then Theme.white else color
		end)
	end

	list = Kit.new("ScrollingFrame", {
		BackgroundTransparency = 1,
		BorderSizePixel = 0,
		Position = UDim2.fromOffset(px(4), px(82)),
		Size = UDim2.new(1, -px(8), 1, -px(86)),
		CanvasSize = UDim2.new(),
		AutomaticCanvasSize = Enum.AutomaticSize.Y,
		ScrollingDirection = Enum.ScrollingDirection.Y,
		ScrollBarThickness = px(4),
	}, panel)
	Kit.new("UIListLayout", { SortOrder = Enum.SortOrder.LayoutOrder, Padding = UDim.new(0, px(4)) }, list)

	showGroup(current, scale)
end

function DevMenu.toggle()
	if root then
		close()
	else
		open()
	end
end

local function collect()
	local byName: { [string]: Group } = {}
	local function add(item: Item)
		local key = `{item.server}:{item.group}`
		local group = byName[key]
		if not group then
			group = { name = item.group, server = item.server, items = {} }
			byName[key] = group
			table.insert(groups, group)
		end
		table.insert(group.items, item)
	end
	local function item(source: any, key: string, server: boolean): Item
		return {
			key = key,
			server = server,
			group = source.group,
			name = source.name,
			default = source.default,
			min = source.min,
			max = source.max,
			step = source.step,
		}
	end
	for _, spec in Tune.specs do
		add(item(spec, spec.id, false))
	end
	for _, spec in LiveConfig.specs do
		add(item(spec, spec.path, true))
	end
end

local function build()
	if gui then
		return
	end
	collect()
	local screen = Screen.gui("BossHuntDev", 50)
	gui = screen

	gear = Kit.box(screen, {})
	local button = Kit.button(gear, { Tone = "plain", Size = UDim2.fromScale(1, 1), Selectable = false }, DevMenu.toggle)
	Icons.make(button, "gear", { Position = UDim2.fromScale(0.16, 0.16), Size = UDim2.fromScale(0.68, 0.68) })

	local function layout()
		local size = screen.AbsoluteSize
		if size.X <= 0 or size.Y <= 0 then
			return
		end
		local width, height, scale, offset = measure(size)
		gear.Position = UDim2.new(0.5, offset, 0, 4)
		gear.Size = UDim2.fromOffset(math.floor(40 * scale), math.floor(40 * scale))
		local nextShape = `{width}:{height}:{scale}`
		if nextShape ~= shape then
			shape = nextShape
			if root then
				close()
				open()
			end
		end
	end
	screen:GetPropertyChangedSignal("AbsoluteSize"):Connect(layout)
	layout()

	LiveConfig.changed(refresh)
	UserInputService.InputBegan:Connect(function(input)
		if input.KeyCode == TOGGLE_KEY and not UserInputService:GetFocusedTextBox() then
			DevMenu.toggle()
		end
	end)
end

function DevMenu.start()
	local function check()
		if player:GetAttribute("Dev") == true then
			build()
		end
	end
	player:GetAttributeChangedSignal("Dev"):Connect(check)
	check()
end

return DevMenu
