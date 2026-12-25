-- Studio only. Set workspace attribute "Show" to play any scene on demand, e.g.
--   look 0 20 60 0 10 0 (camera at, looking at)
--   gate 3 [Desert] (lights that many seals; 5 opens it)     herd [walk|idle Desert] (one of each creature on step 1)
--   strike JadeSaber BullDemon full [step, or boss for the arena, x z degrees size region]     (full, tap or weak)
--   hunt 0.6 (hits the nearest creature for real, holding that long)     choose absorb | choose farm [resident id to replace]     home     shrine Forest     neighbour 3 (six giants on that plot)     shop     book Desert | off     board 8     guide arrow | ring | trail | off     menu (dev menu)
--   world [seconds of bell] (calls the world boss for real)     world go     world hit 0.6     ui world (its bar and card)
--   open BullDemon 5 3     absorb MoonWolf 4 4     farm JadeGolem 3 2
--   gain 499 1499 ForestKing 5 [last creature beaten] [new] (the HUD only: power from, to, whose soul, its rarity; new = that creature's seal is lit by it)
--   stats [full] (full = as if far into the game)     veil 0.6 [Forest] (stands you before that arena's exit with this part of the power; 1 opens it for good)
-- "HoldAt" (seconds) pauses the show at that moment so one frame can be looked at.
local RunService = game:GetService("RunService")
if not RunService:IsStudio() then
	return
end
local player = game:GetService("Players").LocalPlayer
local fx = script.Parent.Parent:WaitForChild("fx")
local Clock, Creatures, Strikes, SoulOpening =
	require(fx:WaitForChild("Clock")), require(fx:WaitForChild("Creatures")), require(fx:WaitForChild("Strikes")), require(fx:WaitForChild("SoulOpening"))

local Gates = require(fx:WaitForChild("Gates"))
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Config")) :: any
local Stage = require(fx:WaitForChild("Stage"))
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))

local gameFolder = script.Parent.Parent:WaitForChild("Game") :: any
local started, base = false, 0
local DAMAGE = { WildBoar = 150, BambooBear = 400, JellySpirit = 100, MoonWolf = 200, JadeGolem = 600, BullDemon = 2000, ForestKing = 10000, Scarab = 9000, Scorpion = 14000, Cobra = 20000, JackalGuard = 30000, StoneSphinx = 50000, SandColossus = 150000, FireLizard = 200000, MagmaTurtle = 300000, LavaHound = 500000, ObsidianKnight = 900000, VolcanoDragon = 5000000 }
RunService.RenderStepped:Connect(function()
	local hold = workspace:GetAttribute("HoldAt")
	if started then
		workspace:SetAttribute("ShowTime", Clock.t - base)
		if hold then
			Clock.scale = if Clock.t - base >= hold then 0 else 1
		elseif Clock.scale == 0 then
			Clock.scale = 1
		end
	end
end)

local function run(line: string)
	local w = line:split(" ")
	local pause = workspace:GetAttribute("HoldAt")
	local ending = w[1] == "absorb" or w[1] == "farm"
	if ending then
		workspace:SetAttribute("HoldAt", nil)
	end
	local char = player.Character or player.CharacterAdded:Wait()
	workspace:SetAttribute("ShowState", "running")
	workspace:SetAttribute("ShowTime", 0)
	started, base = not ending, Clock.t
	local ground = (if w[5] == "boss" then Layout.boss(w[10] or "Forest").Position else (Layout.step(w[10] or "Forest", tonumber(w[5]) or 3))) + Vector3.new(tonumber(w[6]) or 0, 0, tonumber(w[7]) or 0)
	local at = CFrame.new(ground) * CFrame.Angles(0, math.pi + math.rad(tonumber(w[8]) or 0), 0)
	-- as in a real fight: herds stand still and out of sight, tags are off
	local staged = w[1] ~= "gate" and w[1] ~= "herd" and w[1] ~= "look"
	if staged then
		require(gameFolder.Targets).setFrozen(true)
		require(script.Parent.Parent.ui.Tags :: any).setVisible(false)
	end
	local hud = {}
	for _, g in player.PlayerGui:GetDescendants() do
		if g:IsA("LayerCollector") and g.Name ~= "FxScreen" and g.Enabled then
			g.Enabled = false
			table.insert(hud, g)
		end
	end
	local ok, err = pcall(function()
		if w[1] == "gate" then
			local seals = {}
			for _, region in Config.regions do
				if region.id == (w[3] or "Forest") then
					for i = 1, tonumber(w[2]) or 0 do
						seals[region.species[i]] = true
					end
					break
				end
				for _, species in region.species do
					seals[species] = true
				end
				seals[region.boss] = true
			end
			Gates.update({ seals = seals, power = math.huge, opened = {} })
		elseif w[1] == "herd" then
			local id = w[3] or "Forest"
			local spot = Layout.herd(id, 1)
			local index = 1
			for i, region in Config.regions do
				index = if region.id == id then i else index
			end
			for i, species in Config.regions[index].species do
				local c = Creatures.build(species, {})
				local p = spot + Vector3.new((i - 3) * 13, 0, 0)
				c:setCFrame(CFrame.lookAt(p, p + Vector3.new(0.25, 0, 1)))
				c:play(if w[2] == "walk" then "march" else "idle")
			end
		elseif w[1] == "look" then
			local n = {}
			for i = 2, 7 do
				n[i - 1] = tonumber(w[i]) or 0
			end
			Stage.begin()
			Stage.look(Vector3.new(n[1], n[2], n[3]), Vector3.new(n[4], n[5], n[6]), 70)
			while not workspace:GetAttribute("Close") do
				task.wait()
			end
			workspace:SetAttribute("Close", nil)
			Stage.finish()
		elseif w[1] == "strike" then
			local c = Creatures.build(w[3], { size = tonumber(w[9]) })
			c:setCFrame(at)
			local hp = DAMAGE[w[3]] or 1e7
			Strikes.play({ character = char, creature = c, full = w[4] == "full", result = { win = w[4] ~= "weak", species = w[3], weapon = w[2], quality = if w[4] == "full" then "perfect" else "tap", damage = hp * 1.5, hp = hp, shortfall = 0, overkill = 1.5, bonusGold = 0, firstKing = false } })
			c:destroy()
		else
			local catch = { id = "x", species = w[2], rarity = tonumber(w[3]) or 1, size = tonumber(w[4]) or 1, absorb = 1, gold = 1, retire = 0.5 }
			if ending then
				-- tap through the opening: only what comes after it is being looked at
				task.spawn(function()
					while not started do
						SoulOpening.skip()
						task.wait(0.1)
					end
				end)
			end
			local reveal = SoulOpening.play({ character = char, from = at.Position, catch = catch })
			if w[1] == "open" then
				while not workspace:GetAttribute("Close") do
					task.wait()
				end
				workspace:SetAttribute("Close", nil)
				reveal:absorb()
			else
				started, base = true, Clock.t
				workspace:SetAttribute("HoldAt", pause)
				if w[1] == "absorb" then reveal:absorb() else reveal:toFarm(at) end
			end
		end
	end)
	started = false
	Clock.scale = 1
	if staged then
		require(gameFolder.Targets).setFrozen(false)
		require(script.Parent.Parent.ui.Tags :: any).setVisible(true)
	end
	for _, g in hud do
		g.Enabled = true
	end
	workspace:SetAttribute("ShowState", if ok then "done" else "error " .. tostring(err))
end

-- The real game, not a staged scene: same modules, same server requests, HUD left alone.
-- the current State as if every creature up to this one had been beaten
local function pretend(last: string?): any
	local state = table.clone(require(gameFolder.Store).get())
	state.seals, state.seen, state.opened, state.pending = table.clone(state.seals), table.clone(state.seen), {}, nil
	if last then
		table.clear(state.seals)
		for _, region in Config.regions do
			for _, species in region.species do
				state.seals[species] = true
				if species == last then return state end
			end
			state.seals[region.boss] = true
			if region.boss == last then return state end
		end
	end
	return state
end

local REAL: { [string]: (...string?) -> () } = {
	gain = function(from, to, species, rarity, last, new)
		local Hud = require(script.Parent.Parent.ui.Hud) :: any
		local before, after = pretend(last), pretend(last)
		before.power, after.power = tonumber(from) or 100, tonumber(to) or 200
		before.pending = { id = "show", species = species or "JellySpirit", rarity = tonumber(rarity) or 1, size = 1 }
		if new and last then
			before.seals[last] = nil
		end
		Hud.update(before)
		task.wait(1.2)
		Hud.update(after)
		task.wait(4)
		Hud.update(require(gameFolder.Store).get())
	end,
	stats = function(full)
		local Stats = require(script.Parent.Parent.ui.Stats) :: any
		if Stats.isOpen() then
			Stats.close()
			return
		end
		Stats.open()
		if full then
			local state = pretend("SandColossus")
			state.power, state.weapon, state.slots, state.goldPerSec, state.catches = 4812650, "JinguBang", 6, 48250, 1284
			state.residents = { { id = "a", species = "StoneSphinx", rarity = 6, size = 3, gold = 10080 }, { id = "b", species = "Cobra", rarity = 3, size = 1, gold = 112 } }
			for i, region in Config.regions do
				for j, species in region.species do
					state.seen[`{species}:{(i + j) % 7 + 1}:1`] = true
				end
			end
			Stats.refresh(state)
		end
	end,
	veil = function(part, id)
		local at = 1
		for i, region in Config.regions do
			at = if region.id == id then i else at
		end
		local beyond = assert(Config.regions[at + 1], "nothing behind that arena")
		local state = pretend(nil)
		state.seals[Config.regions[at].boss] = true
		state.power = (tonumber(part) or 0) * beyond.power
		local exit = Layout.exit(Config.regions[at].id)
		local stand = exit.Position + exit.LookVector * 34 + Vector3.new(0, 4, 0)
		assert(player.Character):PivotTo(CFrame.lookAt(stand, stand - exit.LookVector))
		workspace.CurrentCamera.CFrame = CFrame.lookAt(stand + exit.LookVector * 14 + Vector3.new(0, 5, 0), stand + Vector3.new(0, 4, 0))
		task.wait(0.3)
		Gates.update(state)
	end,
	hunt = function(held)
		local Targets, Flow, Net = require(gameFolder.Targets), require(gameFolder.Flow), require(gameFolder.Net)
		local char = player.Character :: Model
		local id = Targets.nearest(char:GetPivot().Position, 400)
		local target = if id then Targets.get(id) else nil
		assert(id and target, "nothing to hit")
		workspace:SetAttribute("Hunted", target.species)
		Net.hold(target.species)
		Targets.engage(id)
		task.wait(tonumber(held) or 0)
		Flow.strike(id, tonumber(held) or 0)
	end,
	choose = function(mode, replaceId)
		(require(script.Parent.Parent.ui.Choice) :: any).pick(mode, replaceId)
	end,
	menu = function()
		(require(script.Parent.Parent.ui.DevMenu) :: any).toggle()
	end,
	shop = function()
		local Shop = require(script.Parent.Parent.ui.Shop) :: any
		if Shop.isOpen() then Shop.close() else Shop.open() end
	end,
	-- the attachments page (Config.attachments.on)     attach burst OniHorn: the picture when one works
	attach = function(what, id)
		local ui = script.Parent.Parent.ui :: any
		if what == "burst" then
			require(ui.Sparks).show(id or "PhoenixFeather")
		else
			require(ui.Attach).open(require(ui.Shop).open)
			assert(require(ui.Attach).isOpen(), "switched off, or no region that sells any is open")
		end
	end,
	neighbour = function(plot)
		require(gameFolder.Neighbours).fake(tonumber(plot))
	end,
	world = function(what, held)
		local Net = require(gameFolder.Net)
		if what == "go" then
			require(gameFolder.Travel).worldBoss()
		elseif what == "hit" then
			local WorldBosses = require(gameFolder.WorldBosses)
			local key = WorldBosses.near((player.Character :: Model):GetPivot().Position)
			assert(key, "no world boss in reach")
			Net.hold(WorldBosses.get(key).species)
			task.wait(tonumber(held) or 0)
			WorldBosses.strike(key, tonumber(held) or 0)
		else
			local ok, reason = Net.dev("world.now", tonumber(what))
			assert(ok, `refused: {reason}`)
		end
	end,
	-- one piece of the interface on its own: ui bar | retire | reward | rare | world | popup | welcome [gold] [hours]
	ui = function(which, first, second)
		local ui = script.Parent.Parent.ui :: any
		local catch = { id = "x", species = "BambooBear", rarity = 5, size = 3, absorb = 180, gold = 300, retire = 90 }
		if which == "bar" then
			require(ui.TimingBar).update(nil, 0.6)
		elseif which == "retire" then
			require(ui.RetireCard).open(catch, 0)
		elseif which == "reward" then
			require(ui.Reward).show("JinguBang")
		elseif which == "welcome" then
			require(ui.WelcomeBack).show({ gold = tonumber(first) or 48250, seconds = (tonumber(second) or 8) * 3600 })
		elseif which == "rare" then
			require(ui.RareNotice).show("WildBoar", 3, 1)
			require(ui.RareNotice).update(57, 34, 40)
		elseif which == "world" then
			require(gameFolder.WorldBosses).preview(8)
		elseif which == "popup" then
			local Popup, Theme = require(ui.Popup), require(ui.Theme)
			Popup.screen(Vector2.new(500, 300), { "cross", "power" }, "+242", Theme.red, true)
			Popup.screen(Vector2.new(500, 420), { "coin" }, "+18", Theme.gold)
		end
	end,
	book = function(region)
		local Book = require(script.Parent.Parent.ui.Book :: any)
		if region == "off" then
			Book.close()
		else
			Book.open(region)
		end
	end,
	-- three of the daily tasks, also while they are switched off: daily 1 to daily 4 | off
	daily = function(which)
		local Daily = require(script.Parent.Parent.ui.Daily :: any)
		if which == "off" then
			Daily.close()
			return
		end
		local tasks, first = {}, ((tonumber(which) or 1) - 1) * 3
		for i = 1, 3 do
			local entry = Config.daily.tasks[first + i]
			local need = if entry.id == "gold" then 48000 else entry.need
			tasks[i] = {
				id = entry.id,
				species = if entry.id == "species" then "Cobra" elseif entry.id == "boss" then "SandColossus" else nil,
				need = need,
				have = if i == 3 then math.floor(need / 3) else need,
				reward = 9600,
				claimed = i == 1,
			}
		end
		Daily.preview(tasks)
	end,
	board = function(count)
		local names = { "PopularLoner11224", "Mia", "xX_DragonSlayer_Xx", "Leo", "SunnyDay", "Kai", "Noah7", "Zoe" }
		local rows = {}
		for i = 1, tonumber(count) or 8 do
			rows[i] = { userId = i, name = names[i], gold = 12600 / i ^ 2 }
		end
		require(gameFolder.Board).preview(rows)
	end,
	-- which of the things that hold the interface back is on
	why = function()
		local ui = script.Parent.Parent.ui :: any
		workspace:SetAttribute("Why", `fight {require(gameFolder.Flow).isBusy()} menu {require(ui.Modal).isOpen()} holding {require(gameFolder.StrikeControl).isHolding()} tags {require(ui.Tags).isVisible()}`)
	end,
	guide = function(state)
		require(gameFolder.Guide).preview(if state == "off" then nil else state)
	end,
	home = function()
		require(gameFolder.Travel).home()
	end,
	shrine = function(region)
		require(gameFolder.Travel).gate(region or "Forest")
	end,
}
workspace:GetAttributeChangedSignal("Show"):Connect(function()
	local line = workspace:GetAttribute("Show")
	if not line then
		return
	end
	workspace:SetAttribute("Show", nil)
	local w = line:split(" ")
	local real = REAL[w[1]]
	if real then
		workspace:SetAttribute("ShowState", "running")
		local ok, err = pcall(real, table.unpack(w, 2))
		workspace:SetAttribute("ShowState", if ok then "done" else "error " .. tostring(err))
	else
		run(line)
	end
end)
while not workspace:GetAttribute("FxReady") do
	task.wait(0.1)
end
workspace:SetAttribute("ShowState", "ready")
