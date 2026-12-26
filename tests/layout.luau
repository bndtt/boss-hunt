-- sh tests/layout.sh
-- Builds the real menus on many screen sizes and measures them: nothing cut off, nothing over something else, and every
-- button big enough for a finger.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local Config = Roblox.require("shared/Config")
local Rules = Roblox.require("shared/Rules")

local state: any = nil
local function nothing() end
local quiet = setmetatable({}, { __index = function() return nothing end })
local function picture(parent: any)
	local view = Roblox.new("ViewportFrame")
	view.Size = { 1, 0, 1, 0 }
	view.Parent = parent
end
local silent = function() return false end
Roblox.source("client/fx/OwnSound", { hit = silent, play = function() end, has = silent, step = function() end, volume = function() return 1 end, name = function() end })
Roblox.source("client/Game/Music", { available = function() return true end, hush = function() end, start = function() end, isOn = silent, setOn = function() end })
Roblox.source("client/ui/Art", { set = nothing })
Roblox.source("client/ui/Sfx", { play = nothing })
Roblox.source("client/Game/Net", quiet)
Roblox.source("client/Game/Store", { get = function() return state end })
Roblox.source("client/Game/Project", {})
Roblox.source("client/Game/Data", {
	Config = Config,
	Rules = Rules,
	Attachments = Roblox.require("shared/Attachments"),
	BAR_SECONDS = 1,
	species = function(id) return Rules.species(Config, id) end,
	weapon = function(id) return Rules.weapon(Config, id) end,
})
Roblox.source("client/Game/Fx", {
	picture = picture,
	weaponIcon = function(_, parent) picture(parent) end,
})

-- What Roblox's top bar, a notch and the home bar leave of a phone. Both heights the top bar has had, 36 and 58.
local SCREENS = {
	{ name = "568x320, high bar", w = 568, h = 262 },
	{ name = "568x320", w = 568, h = 284 },
	{ name = "667x375, high bar", w = 667, h = 317 },
	{ name = "667x375", w = 667, h = 339 },
	{ name = "812x375 with a notch", w = 812 - 2 * 50, h = 375 - 58 - 21 },
	{ name = "932x430 with a notch", w = 932 - 2 * 59, h = 430 - 58 - 21 },
	{ name = "1024x768", w = 1024, h = 710 },
	{ name = "1920x1080", w = 1920, h = 1022 },
}
-- the smallest side of a button, on a phone's own scale
local FINGER = 38

type Rect = { left: number, top: number, right: number, bottom: number }
local function rect(object: any): Rect
	local at, size = object.AbsolutePosition, object.AbsoluteSize
	return { left = at.X, top = at.Y, right = at.X + size.X, bottom = at.Y + size.Y }
end
local function grown(a: Rect, b: Rect): Rect
	return {
		left = math.min(a.left, b.left),
		top = math.min(a.top, b.top),
		right = math.max(a.right, b.right),
		bottom = math.max(a.bottom, b.bottom),
	}
end
local function overlap(a: Rect, b: Rect): boolean
	return a.left < b.right - 0.5 and b.left < a.right - 0.5 and a.top < b.bottom - 0.5 and b.top < a.bottom - 0.5
end
local function written(r: Rect): string
	return string.format("%d..%d x %d..%d", r.left, r.right, r.top, r.bottom)
end

local function visible(object: any): boolean
	local at = object
	while at and at.ClassName ~= "ScreenGui" do
		if at.Visible == false then
			return false
		end
		at = at.Parent
	end
	return true
end
-- Everything drawn below here, without backdrops and other things meant to go past the edges.
local function drawn(root: any): { any }
	local list = {}
	for _, object in root:GetDescendants() do
		if object:IsA("GuiObject") and visible(object) then
			table.insert(list, object)
		end
	end
	return list
end
local function gui(name: string): any
	return Roblox.player.PlayerGui:FindFirstChild(name)
end

local passed, failed = 0, 0
local where = ""
local function fail(problem: string)
	failed += 1
	print(`FAIL {where}: {problem}`)
end
local function check(good: boolean, problem: string)
	if good then
		passed += 1
	else
		fail(problem)
	end
end

local function label(object: any): string
	local text = object:FindFirstChildWhichIsA("TextLabel", true)
	return `{object.ClassName} "{object.Text or (text and text.Text) or ""}"`
end
local function inside(root: any)
	local screen = Roblox.screen
	for _, object in drawn(root) do
		local r = rect(object)
		if r.right - r.left > screen.X * 1.5 then
			continue
		end
		check(
			r.left >= -2 and r.top >= -2 and r.right <= screen.X + 2 and r.bottom <= screen.Y + 2,
			`{label(object)} is cut off: {written(r)}`
		)
	end
end
-- What a finger can hit of a button: itself and the clear buttons that widen it.
local function reach(button: any): Rect
	local r = rect(button)
	local wide = button:FindFirstChild("Reach")
	return if wide then grown(r, rect(wide)) else r
end
local function buttons(root: any): { any }
	local list = {}
	for _, object in drawn(root) do
		local size = object.AbsoluteSize
		if object.ClassName == "TextButton" and object.Name ~= "Reach" and object.BackgroundTransparency ~= 1 and size.X < Roblox.screen.X then
			table.insert(list, object)
		end
	end
	return list
end
local function fingers(root: any)
	local list = buttons(root)
	for index, button in list do
		local r = reach(button)
		check(
			r.right - r.left >= FINGER and r.bottom - r.top >= FINGER,
			string.format("%s is only %dx%d", label(button), r.right - r.left, r.bottom - r.top)
		)
		for other = index + 1, #list do
			check(not overlap(r, reach(list[other])), `{label(button)} lies over {label(list[other])}`)
		end
	end
end
-- No two texts share a place, except one written inside the other's box.
local function texts(root: any)
	local list = {}
	for _, object in drawn(root) do
		if object.ClassName == "TextLabel" and object.Text ~= "" then
			table.insert(list, object)
		end
	end
	for index, one in list do
		for other = index + 1, #list do
			check(not overlap(rect(one), rect(list[other])), `"{one.Text}" lies over "{list[other].Text}"`)
		end
	end
end
local function all(root: any)
	inside(root)
	fingers(root)
	texts(root)
end
-- What is painted in one block of the HUD, without the tassels: those may hang behind the next one.
local function painted(holder: any): { any }
	local list = {}
	for _, object in drawn(holder) do
		local at = object.Position
		local tassel = object.ClassName == "ImageLabel" and type(at) == "table" and at[3] == 1 and at[4] == 1
		if not tassel and (object.ClassName ~= "Frame" and object.ClassName ~= "TextLabel" or object.Text or object.BackgroundTransparency ~= 1) and object.Name ~= "Reach" then
			table.insert(list, object)
		end
	end
	return list
end
local function blocks(root: any)
	local list = root:GetChildren()
	for index, one in list do
		for other = index + 1, #list do
			local clash: string? = nil
			for _, a in painted(one) do
				for _, b in painted(list[other]) do
					if overlap(rect(a), rect(b)) then
						clash = `{label(a)} {written(rect(a))} lies over {label(b)} {written(rect(b))}`
					end
				end
			end
			check(clash == nil, clash or "")
		end
	end
end
local function each(body: () -> ())
	for _, screen in SCREENS do
		where = screen.name
		Roblox.screen = Roblox.Vector2.new(screen.w, screen.h)
		Roblox.errors = {}
		body()
		for _, problem in Roblox.errors do
			fail(problem)
		end
	end
end

Roblox.player.UserId = 1
Roblox.workspace.CurrentCamera.ViewportSize = Roblox.screen
local residents = {}
for index, species in { "VolcanoDragon", "JellySpirit", "SandColossus", "BullDemon", "ForestKing", "NineTails" } do
	table.insert(residents, { id = `c{index}`, species = species, rarity = 7, size = 4, absorb = 12500000, gold = 800000, retire = 6250000 })
end
state = {
	power = 987654321, gold = 123456789, goldPerSec = 4800000, weapon = "JinguBang",
	owned = { JadeSaber = true, JinguBang = true }, slots = 6, residents = residents,
	seen = {}, catches = 12345, seals = { ForestKing = true }, opened = { Forest = true, Desert = true },
}
local soul = { id = "new", species = "VolcanoDragon", rarity = 7, size = 4, absorb = 12500000, gold = 800000, retire = 6250000 }

local Choice = Roblox.require("client/ui/Choice")
each(function()
	where = `ABSORB/FARM, {where}`
	Choice.show(soul, true)
	Roblox.run(1)
	all(gui("BossHuntChoice"))
	Choice.close()
end)
each(function()
	where = `farm full, {where}`
	Choice.show(soul, false)
	Choice.showReplace()
	Roblox.run(1)
	all(gui("BossHuntChoice"))
	Choice.close()
end)

where = "a second world boss"
local function says(root: any, word: string): boolean
	for _, object in drawn(root) do
		if object.ClassName == "TextLabel" and string.find(object.Text or "", word, 1, true) then
			return true
		end
	end
	return false
end
local full = state
state = table.clone(full)
state.residents = { residents[6] }
Choice.show({ id = "fox", species = "NineTails", rarity = 1, size = 3, absorb = 10, gold = 10, retire = 5 }, false)
Choice.showReplace()
check(says(gui("BossHuntChoice"), "PER FARM"), "the page does not say why the old one has to go")
check(not says(gui("BossHuntChoice"), "FARM FULL"), "a farm with room is called full")
Choice.close()
state = full

for name, menu in { Shop = "BossHuntShop", Stats = "BossHuntStats", Book = "BossHuntBook" } do
	local module = Roblox.require(`client/ui/{name}`)
	each(function()
		where = `{name}, {where}`
		module.open()
		Roblox.run(1)
		all(gui(menu))
		module.close()
	end)
end

for _, card in {
	{ "Reward", "BossHuntReward", function(module) module.show("DragonScythe") end },
	{ "WelcomeBack", "BossHuntWelcomeBack", function(module) module.show({ seconds = 28800, gold = 138240000000 }) end },
	{ "RetireCard", "BossHuntRetire", function(module) module.open(soul, 100) end },
} :: { { any } } do
	local module = Roblox.require(`client/ui/{card[1]}`)
	each(function()
		where = `{card[1]}, {where}`
		card[3](module)
		Roblox.run(3)
		all(gui(card[2]))
		module.close()
	end)
end

-- ---- the HUD, with everything it can show at once
local Hud = Roblox.require("client/ui/Hud")
local WorldBar = Roblox.require("client/ui/WorldBar")
local RareNotice = Roblox.require("client/ui/RareNotice")
Hud.start()
each(function()
	where = `HUD, {where}`
	local root = gui("BossHuntHud")
	root:GetPropertyChangedSignal("AbsoluteSize"):Fire()
	Hud.setGoalAside(false)
	WorldBar.bar(nil)
	WorldBar.card({ id = "NineTails", seconds = 90, studs = 1234, turn = 0, health = 0.5, hurry = false })
	RareNotice.show("BullDemon", 7, 4)
	RareNotice.update(60, 1234, 0)
	Hud.update(state)
	Roblox.run(1)
	all(root)
	blocks(root)
	Hud.setGoalAside(true)
	WorldBar.bar({ id = "NineTails", hp = 48, max = 48, seconds = 90, hurry = false, yours = 2, need = 3 })
	WorldBar.setKey("E")
	Roblox.run(1)
	all(root)
	blocks(root)
end)

where = "HUD beside a card"
local Reward, Shop, Stats = Roblox.require("client/ui/Reward"), Roblox.require("client/ui/Shop"), Roblox.require("client/ui/Stats")
local function pressAll()
	for _, button in buttons(gui("BossHuntHud")) do
		button.Activated:Fire()
	end
end
Hud.setGoalAside(false)
Reward.show("DragonScythe")
pressAll()
check(not Shop.isOpen() and not Stats.isOpen(), "a menu opened over the reward card")
Reward.close()
Hud.setFighting(true)
pressAll()
check(not Shop.isOpen() and not Stats.isOpen(), "a menu opened while a strike waits for the server")
Hud.setFighting(false)
pressAll()
check(Shop.isOpen() ~= Stats.isOpen(), "one tap each on the HUD's buttons opens exactly one menu")
Shop.close()
Stats.close()

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed")
end
