-- sh tests/pad.sh
-- Plays the real menus and the real controls with nothing but a gamepad. The part of Roblox that moves the selection and
-- presses A is imitated here from its documentation; docs/merge/gamepad.md lists what only a real controller can show.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local Config = Roblox.require("shared/Config")
local Rules = Roblox.require("shared/Rules")
local Layout = Roblox.require("shared/Layout")
local task, Vector3, Enum = Roblox.task, Roblox.Vector3, Roblox.Enum
local gui, input = Roblox.GuiService, Roblox.UserInputService

-- ---------------------------------------------------------------- the game around the menus
local world: any = {}
local state: any = nil
local function nothing() end
local quiet = setmetatable({}, { __index = function() return nothing end })
local function picture(parent: any)
	local view = Roblox.new("ViewportFrame")
	view.Size = { 1, 0, 1, 0 }
	view.Parent = parent
end
local function resident(index: number): any
	return { id = `r{index}`, species = "WildBoar", rarity = 1, size = 1, gold = 5, absorb = 40, retire = 20 }
end
local silent = function() return false end
Roblox.source("client/fx/OwnSound", { hit = silent, play = function() end, has = silent, step = function() end, volume = function() return 1 end, name = function() end })
Roblox.source("client/Game/Music", { available = function() return true end, hush = function() end, start = function() end, isOn = silent, setOn = function() end })
Roblox.source("client/ui/Art", { set = nothing })
Roblox.source("client/ui/Sfx", { play = nothing })
Roblox.source("client/ui/Popup", quiet)
Roblox.source("client/Game/Project", {})
Roblox.source("client/Game/Safety", quiet)
Roblox.source("client/Game/RareSpawns", quiet)
Roblox.source("client/Game/Store", { get = function() return state end })
Roblox.source("client/Game/Data", {
	Config = Config,
	Rules = Rules,
	Attachments = Roblox.require("shared/Attachments"),
	Layout = Layout,
	BAR_SECONDS = 1,
	species = function(id) return Rules.species(Config, id) end,
	weapon = function(id) return Rules.weapon(Config, id) end,
})
Roblox.source("client/Game/Net", setmetatable({
	strike = function() return true, world.result end,
	choose = function(id, mode, replace)
		table.insert(world.chosen, { id = id, mode = mode, replace = replace })
		return true
	end,
	daily = function(id) world.collected = id return true end,
	buy = function(kind)
		world.bought += 1
		if kind == "slot" then
			state.slots += 1
			Roblox.require("client/ui/Shop").refresh(state)
		end
		return true
	end,
	equip = function() world.equipped += 1 return true end,
	retire = function() world.retired += 1 return true end,
}, { __index = function() return nothing end }))
Roblox.source("client/Game/Fx", setmetatable({
	picture = picture,
	weaponIcon = function(_, parent) picture(parent) end,
	charge = function() return { set = nothing, stop = nothing } end,
	height = function() return 6 end,
	-- the soul takes this long to open however often it is tapped
	openSoul = function() task.wait(1) return {} end,
	skip = function() world.skips += 1 end,
}, { __index = function() return nothing end }))
Roblox.source("client/Game/Targets", setmetatable({
	pick = function() return nil, math.huge end,
	nearest = function() return world.near end,
	get = function() return { species = "WildBoar", alive = true, creature = {}, position = Vector3.zero } end,
	setKey = function(_, key) world.key = key end,
}, { __index = function() return nothing end }))
Roblox.source("client/Game/Farm", setmetatable({
	pick = function() return nil, math.huge end,
	nearest = function() return world.home end,
	setKey = function(id, key) world.homeKey = id and key end,
}, { __index = function() return nothing end }))
Roblox.source("client/Game/Places", setmetatable({
	pick = function() return nil, math.huge end,
}, { __index = function() return nothing end }))
Roblox.source("client/Game/WorldBosses", setmetatable({
	is = function() return false end,
	pick = function() return nil, math.huge end,
}, { __index = function() return nothing end }))

Roblox.player.UserId = 1
Roblox.workspace.CurrentCamera.ViewportSize = Roblox.screen
local character, humanoid, root = Roblox.new("Model"), Roblox.new("Humanoid"), Roblox.new("Part")
humanoid.Health = 100
root.Name = "HumanoidRootPart"
humanoid.Parent, root.Parent = character, character
Roblox.player.Character = character

-- ---------------------------------------------------------------- the gamepad
local function signal(): any
	local list = {}
	return {
		Connect = function(_, f)
			local link = {}
			list[link] = f
			function link:Disconnect() list[link] = nil end
			return link
		end,
		Fire = function(_, ...)
			for _, f in table.clone(list) do
				task.spawn(f, ...)
			end
		end,
	}
end
for _, name in { "InputBegan", "InputChanged", "InputEnded", "WindowFocusReleased", "GamepadDisconnected" } do
	input[name] = signal()
end
input.PreferredInput = Enum.PreferredInput.Gamepad

local function screenOf(object: any): any
	return object:FindFirstAncestorOfClass("ScreenGui")
end
local function usable(object: any): boolean
	local at = object
	while at and at.ClassName ~= "ScreenGui" do
		if at.Visible == false then
			return false
		end
		at = at.Parent
	end
	return at ~= nil and at.Enabled ~= false and object.Interactable ~= false
end
local function middle(object: any): any
	return object.AbsolutePosition + object.AbsoluteSize * 0.5
end
local playerGui = Roblox.player.PlayerGui
local function buttons(within: any): { any }
	local list = {}
	for _, object in within:GetDescendants() do
		if object.ClassName == "TextButton" and object.Selectable ~= false and usable(object) then
			table.insert(list, object)
		end
	end
	return list
end
local WAYS = { DPadUp = { 0, -1 }, DPadDown = { 0, 1 }, DPadLeft = { -1, 0 }, DPadRight = { 1, 0 } }
-- The nearest button that way: a step aside costs more than a step ahead.
local function neighbour(from: any, way: string): any
	local screen, at = screenOf(from), middle(from)
	local kept = screen.SelectionGroup and screen.SelectionBehaviorUp == Enum.SelectionBehavior.Stop
	local best, least = nil, math.huge
	for _, other in buttons(if kept then screen else playerGui) do
		local to = middle(other) - at
		local ahead = to.X * WAYS[way][1] + to.Y * WAYS[way][2]
		local aside = math.abs(to.X * WAYS[way][2]) + math.abs(to.Y * WAYS[way][1])
		if other ~= from and ahead > 1 and ahead + aside * 2 < least then
			best, least = other, ahead + aside * 2
		end
	end
	return best
end
local function covers(object: any, point: any): boolean
	local at, size = object.AbsolutePosition, object.AbsoluteSize
	return point.X >= at.X and point.X <= at.X + size.X and point.Y >= at.Y and point.Y <= at.Y + size.Y
end
local function clickAt(point: any)
	local hit = nil
	for _, object in playerGui:GetDescendants() do
		if object.ClassName == "TextButton" and usable(object) and covers(object, point) then
			hit = object
		end
	end
	if hit then
		hit.Activated:Fire()
	end
end
local function down(name: string)
	local key = Enum.KeyCode[name]
	local selected = gui.SelectedObject
	local taken = selected ~= nil and (name == "ButtonA" or WAYS[name] ~= nil)
	input.InputBegan:Fire({ UserInputType = Enum.UserInputType.Gamepad1, KeyCode = key, Position = Vector3.zero }, taken)
	if name == "ButtonA" and selected and usable(selected) then
		selected.Activated:Fire()
	elseif WAYS[name] and selected then
		gui.SelectedObject = neighbour(selected, name) or selected
	elseif name == "ButtonR2" then
		-- Roblox clicks at the pointer too, unless something has taken the key
		for _, action in Roblox.actions do
			if table.find(action.keys, key) then
				return
			end
		end
		clickAt(Roblox.screen * 0.5)
	end
end
local function up(name: string)
	input.InputEnded:Fire({ UserInputType = Enum.UserInputType.Gamepad1, KeyCode = Enum.KeyCode[name], Position = Vector3.zero }, false)
end
local function press(name: string)
	down(name)
	up(name)
	Roblox.run(0.05)
end

-- ---------------------------------------------------------------- the modules
local Modal = Roblox.require("client/ui/Modal")
local Hud = Roblox.require("client/ui/Hud")
local Shop = Roblox.require("client/ui/Shop")
local Stats = Roblox.require("client/ui/Stats")
local Book = Roblox.require("client/ui/Book")
local Attach = Roblox.require("client/ui/Attach")
local Daily = Roblox.require("client/ui/Daily")
local Reward = Roblox.require("client/ui/Reward")
local WelcomeBack = Roblox.require("client/ui/WelcomeBack")
local RetireCard = Roblox.require("client/ui/RetireCard")
local Choice = Roblox.require("client/ui/Choice")
local Flow = Roblox.require("client/Game/Flow")
local StrikeControl = Roblox.require("client/Game/StrikeControl")
local Travel = Roblox.require("client/Game/Travel")

local function fresh()
	world.near, world.home, world.key = nil, nil, nil
	world.chosen, world.bought, world.equipped, world.retired, world.skips = {}, 0, 0, 0, 0
	state = {
		power = 400, gold = 1e9, goldPerSec = 15, weapon = "SunSpear", owned = { JadeSaber = true, SunSpear = true },
		slots = 3, residents = { resident(1), resident(2), resident(3) }, pending = nil, seen = {}, catches = 4,
		seals = { JellySpirit = true, WildBoar = true, MoonWolf = true, BambooBear = true, JadeGolem = true }, opened = { Forest = true, Desert = true },
		attachments = { owned = {}, fitted = {}, charge = {} },
	}
	input.PreferredInput = Enum.PreferredInput.Gamepad
	gui.SelectedObject = nil
end
fresh()
Hud.start()
Hud.update(state)
Hud.onTravel(function(region)
	if region then
		Travel.gate(region)
	else
		Travel.home()
	end
end)
StrikeControl.start()
local CATCH = { id = "new", species = "MoonWolf", rarity = 2, size = 1, absorb = 120, gold = 12, retire = 60 }

local passed, failed = 0, 0
local function test(name: string, body: () -> ())
	Roblox.errors = {}
	fresh()
	local ok, problem = xpcall(body, debug.traceback)
	if ok and #Roblox.errors > 0 then
		ok, problem = false, Roblox.errors[1]
	end
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {name}: {problem}`)
	end
	for _, menu in { Shop, Attach, Daily, Stats, Book, Reward, WelcomeBack, RetireCard, Choice } do
		menu.close()
	end
	Roblox.run(1)
end
local function equal(actual: any, expected: any, label: string)
	if actual ~= expected then
		error(`{label}: expected {expected}, got {actual}`, 2)
	end
end

-- both still switched off in the game
Config.attachments.on = true
local function tasks(): { any }
	return {
		{ id = "beat", have = 2, need = 5, reward = 900, claimed = false },
		{ id = "perfect", have = 3, need = 3, reward = 900, claimed = false },
		{ id = "farm", have = 0, need = 1, reward = 900, claimed = false },
	}
end

local MENUS = {
	{ name = "shop", open = Shop.open },
	{ name = "attachments", open = function() Attach.open(Shop.open) end },
	{ name = "daily tasks", open = function() Daily.preview(tasks()) end },
	{ name = "stats", open = Stats.open },
	{ name = "book", open = Book.open },
	{ name = "reward card", open = function() Reward.show("JinguBang") end },
	{ name = "welcome card", open = function() WelcomeBack.show({ seconds = 7200, gold = 900 }) end },
	{ name = "retire card", open = function() RetireCard.open(CATCH, nil) end },
	{ name = "absorb or farm", open = function() Choice.show(CATCH, true) end, stays = true },
	{ name = "full farm", open = function() Choice.show(CATCH, true) Choice.showReplace() end, stays = true },
}
for _, size in { { 568, 262 }, { 1920, 1022 } } do
	for _, menu in MENUS do
		test(`{menu.name} at {size[1]}x{size[2]}: every button is reached, nothing outside it is, and B closes`, function()
			Roblox.screen = Roblox.Vector2.new(size[1], size[2])
			menu.open()
			Roblox.run(1)
			local start = gui.SelectedObject
			assert(start and usable(start), "nothing is selected")
			local screen = screenOf(start)
			local found, open = { [start] = true }, { start }
			while #open > 0 do
				local from = table.remove(open)
				for way in WAYS do
					local to = neighbour(from, way)
					if to and not found[to] then
						assert(screenOf(to) == screen, `{way} leads out of it, to {screenOf(to).Name}`)
						found[to] = true
						table.insert(open, to)
					end
				end
			end
			for _, button in buttons(screen) do
				assert(found[button], "a button is out of reach")
			end
			press("ButtonB")
			if menu.stays then
				assert(gui.SelectedObject, "still something selected")
				equal(Modal.isOpen(), true, "open")
			else
				equal(Modal.isOpen(), false, "open")
				equal(gui.SelectedObject, nil, "selected")
				equal(next(Roblox.actions), nil, "triggers still held back")
			end
		end)
	end
end

local function strikeAndWin()
	world.near = "boar"
	world.result = { win = true, bonusGold = 0, catch = CATCH }
	down("ButtonX")
	Roblox.run(0.6)
	up("ButtonX")
end

test("tapping the soul open with A does not absorb it", function()
	strikeAndWin()
	-- five taps a second, a second longer than the opening lasts
	for _ = 1, 10 do
		press("ButtonA")
		Roblox.run(0.15)
	end
	assert(world.skips > 0, "A taps the soul")
	equal(#world.chosen, 0, "chosen while still tapping")
	Roblox.run(0.6)
	press("ButtonA")
	equal(#world.chosen, 1, "chosen by a press of its own")
	equal(world.chosen[1].mode, "absorb", "mode")
	Roblox.run(1)
	equal(Flow.isBusy(), false, "busy")
	equal(gui.SelectedObject, nil, "selected afterwards")
end)

test("pressing FARM twice on a full farm costs no resident, B goes back", function()
	strikeAndWin()
	Roblox.run(2)
	press("DPadRight")
	press("ButtonA")
	Roblox.run(0.25)
	press("ButtonA")
	equal(#world.chosen, 0, "chosen by the second press")
	press("ButtonB")
	Roblox.run(0.6)
	-- back on FARM, where the player came from
	press("ButtonA")
	Roblox.run(0.6)
	press("DPadRight")
	press("ButtonA")
	equal(#world.chosen, 1, "chosen")
	equal(world.chosen[1].mode, "farm", "mode")
	equal(world.chosen[1].replace, "r2", "the second one makes room")
	Roblox.run(1)
end)

test("the right trigger presses nothing in a menu", function()
	for _, menu in MENUS do
		menu.open()
		Roblox.run(1)
		press("ButtonR2")
		equal(Modal.isOpen(), true, `{menu.name} is open`)
		equal(world.bought + world.equipped + world.retired, 0, `{menu.name}: bought`)
		for _, other in { Shop, Attach, Daily, Stats, Book, Reward, WelcomeBack, RetireCard, Choice } do
			other.close()
		end
	end
end)

test("a controller picked up in an open menu gets a selection, and a mouse loses it", function()
	input.PreferredInput = Enum.PreferredInput.KeyboardAndMouse
	Shop.open()
	Roblox.run(0.2)
	equal(gui.SelectedObject, nil, "selected with a mouse")
	input.PreferredInput = Enum.PreferredInput.Gamepad
	Roblox.run(0.2)
	assert(gui.SelectedObject, "nothing selected")
	press("DPadRight")
	local second = gui.SelectedObject
	-- Roblox's own button for it, or a bump of the mouse
	gui.SelectedObject = nil
	Roblox.run(0.2)
	equal(gui.SelectedObject, second, "selected again")
	input.PreferredInput = Enum.PreferredInput.KeyboardAndMouse
	Roblox.run(0.2)
	equal(gui.SelectedObject, nil, "selected with a mouse")
end)

test("a jump does not close a card that has just come", function()
	Reward.show("JinguBang")
	press("ButtonA")
	Roblox.run(0.2)
	press("ButtonA")
	equal(world.equipped, 0, "equipped")
	equal(Modal.isOpen(), true, "open")
	Roblox.run(1)
	press("ButtonA")
	equal(world.equipped, 1, "equipped")
end)

test("the shop starts where a press does nothing, and keeps a selection when the last place is bought", function()
	Shop.open()
	press("ButtonA")
	equal(world.bought + world.equipped, 0, "bought or equipped by the first press")
	equal(Shop.isOpen(), true, "open")
	state.slots = Config.maxSlots - 1
	Shop.refresh(state)
	for _, button in buttons(playerGui:FindFirstChild("BossHuntShop")) do
		if button.AbsoluteSize.X > button.AbsoluteSize.Y * 3.5 then
			gui.SelectedObject = button
		end
	end
	press("ButtonA")
	Roblox.run(0.5)
	equal(world.bought, 1, "bought")
	equal(state.slots, Config.maxSlots, "slots")
	assert(usable(gui.SelectedObject), "the selection is on a button that is gone")
end)

test("collecting a daily task leaves the selection on a button that works", function()
	state.daily = tasks()
	Daily.open()
	Roblox.run(1)
	press("ButtonA")
	equal(world.collected, "perfect", "collected")
	local after = tasks()
	after[2].claimed = true
	state.daily = after
	Daily.refresh(state)
	assert(usable(gui.SelectedObject), "the selection is on a button that no longer works")
end)

local function hudButton(at: number): any
	-- top to bottom, as they stand on the left: power, home and gate
	local list = buttons(playerGui:FindFirstChild("BossHuntHud"))
	table.sort(list, function(a, b)
		local one, two = middle(a), middle(b)
		return if math.abs(one.Y - two.Y) > 4 then one.Y < two.Y else one.X < two.X
	end)
	local left = {}
	for _, button in list do
		if middle(button).X < Roblox.screen.X / 2 then
			table.insert(left, button)
		end
	end
	return left[at]
end

test("a HUD button lets go of the stick once it has been used, or with B", function()
	gui.SelectedObject = hudButton(2)
	root.CFrame, character.CFrame = Roblox.CFrame.new(5, 5, 5), Roblox.CFrame.new(5, 5, 5)
	press("ButtonA")
	equal(character:GetPivot(), Layout.SPAWN, "home")
	equal(gui.SelectedObject, nil, "selected after the jump")
	gui.SelectedObject = hudButton(2)
	press("ButtonB")
	equal(gui.SelectedObject, nil, "selected after B")
	gui.SelectedObject = hudButton(1)
	press("ButtonA")
	equal(Stats.isOpen(), true, "stats")
	press("ButtonB")
	equal(gui.SelectedObject, nil, "selected after the stats")
end)

test("the D-pad on the HUD moves the selection instead of opening the stats", function()
	gui.SelectedObject = hudButton(2)
	press("DPadUp")
	equal(Stats.isOpen(), false, "stats")
	equal(gui.SelectedObject, hudButton(1), "selected")
	gui.SelectedObject = nil
	press("DPadUp")
	equal(Stats.isOpen(), true, "stats without a selection")
end)

test("a strike drops the selection of the HUD, and A then opens the soul only", function()
	gui.SelectedObject = hudButton(2)
	character.CFrame = Roblox.CFrame.new(5, 5, 5)
	strikeAndWin()
	press("ButtonA")
	equal(world.skips, 1, "taps on the soul")
	equal(character:GetPivot(), Roblox.CFrame.new(5, 5, 5), "still here")
	Roblox.run(2)
	press("ButtonA")
	Roblox.run(2)
	equal(gui.SelectedObject, nil, "selected afterwards")
end)

test("the hint names the button as it is on the controller", function()
	world.near, world.home = "boar", resident(1)
	Roblox.run(0.5)
	equal(world.key, "X", "Xbox")
	equal(world.homeKey, "Y", "Xbox, retire")
	local before = input.GetStringForKeyCode
	input.GetStringForKeyCode = function(_, key)
		return if key == Enum.KeyCode.ButtonX then "ButtonSquare" else "ButtonTriangle"
	end
	Roblox.run(0.5)
	equal(world.key, "□", "PlayStation")
	equal(world.homeKey, "△", "PlayStation, retire")
	input.GetStringForKeyCode = before
	input.PreferredInput = Enum.PreferredInput.Touch
	Roblox.run(0.5)
	equal(world.key, nil, "touch")
	equal(world.homeKey, nil, "touch, retire")
end)

test("a controller that dies in the middle of a press lets go of it", function()
	world.near = "boar"
	down("ButtonX")
	Roblox.run(0.3)
	equal(StrikeControl.isHolding(), true, "holding")
	input.GamepadDisconnected:Fire()
	equal(StrikeControl.isHolding(), false, "holding")
end)

-- NEXT

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed", 0)
end
