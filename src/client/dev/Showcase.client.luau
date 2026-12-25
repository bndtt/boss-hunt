-- Studio only. Set workspace attribute "Show" to play any scene on demand, e.g.
--   look 0 20 60 0 10 0 (camera at, looking at)
--   gate 3 [Desert] (lights that many seals; 5 opens it)     herd [walk|idle Desert] (one of each creature on step 1)
--   strike JadeSaber BullDemon full [step x z degrees size region]     (full, tap or weak)
--   hunt 0.6 (hits the nearest creature for real, holding that long)     choose absorb | choose farm [resident id to replace]     home     shrine Forest     neighbour 3 (six giants on that plot)     shop     book Desert | off     board 8     guide arrow | ring | trail | off     menu (dev menu)
--   world [seconds of bell] (calls the world boss for real)     world go     world hit 0.6     ui world (its bar and card)
--   open BullDemon 5 3     absorb MoonWolf 4 4     farm JadeGolem 3 2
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
	local ground = Layout.step(w[10] or "Forest", tonumber(w[5]) or 3) + Vector3.new(tonumber(w[6]) or 0, 0, tonumber(w[7]) or 0)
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
			Gates.update(seals)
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
				c:play(if w[2] == "walk" then "walk" else "idle")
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
			local hp = DAMAGE[w[3]]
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
local REAL: { [string]: (string?, string?, string?) -> () } = {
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
		local ok, err = pcall(real, w[2], w[3], w[4])
		workspace:SetAttribute("ShowState", if ok then "done" else "error " .. tostring(err))
	else
		run(line)
	end
end)
while not workspace:GetAttribute("FxReady") do
	task.wait(0.1)
end
workspace:SetAttribute("ShowState", "ready")
