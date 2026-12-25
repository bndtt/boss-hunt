--!strict
-- The only door to the fx modules. An effect that errors or hangs costs the player the effect, never the game.
local StarterGui = game:GetService("StarterGui")

local Safety = require(script.Parent.Safety)
local Theme = require(script.Parent.Parent.ui.Theme)
local Kit = require(script.Parent.Parent.ui.Kit)

local Fx = {}

local fxFolder = script.Parent.Parent:WaitForChild("fx")
local modules: { [string]: any } = {}
local warned: { [string]: boolean } = {}
local running: { [(boolean, any) -> ()]: boolean } = {}

local function warnOnce(label: string, problem: any)
	if not warned[label] then
		warned[label] = true
		warn(`[BossHunt] fx {label} failed: {problem}`)
	end
end

local function load(name: string): any
	local cached = modules[name]
	if cached ~= nil then
		return cached or nil
	end
	local ok, result = pcall(function()
		local found = fxFolder:WaitForChild(name, 5)
		assert(found, `fx/{name} is missing`)
		return require(found :: ModuleScript) :: any
	end)
	if not ok then
		warnOnce(name, result)
	end
	modules[name] = if ok then result else false
	return if ok then result else nil
end

-- Requiring up front means the first press of the game never waits on a module.
function Fx.preload()
	for _, name in { "Creatures", "Weapons", "Strikes", "SoulOpening", "Picture", "Gates", "RareBeam", "WorldBoss", "Regions" } do
		load(name)
	end
end

-- For calls that return straight away.
local function quick(label: string, fn: () -> ...any): (boolean, any)
	local ok, result = pcall(fn)
	if not ok then
		warnOnce(label, result)
	end
	return ok, result
end

-- Roblox's reset button is off while a show plays: nothing is lost by waiting, and a show cut in half is ugly.
local shows = 0
local function showing(change: number)
	shows += change
	pcall(function()
		StarterGui:SetCore("ResetButtonCallback", shows == 0)
	end)
end

-- For calls that yield. Gives up after `limit` seconds, or when Fx.abort is called.
local function guard(label: string, limit: number, fn: () -> ...any): (boolean, any)
	local thread = coroutine.running()
	local outcome: { any }? = nil
	local waiting = false

	local function finish(ok: boolean, value: any)
		if outcome then
			return
		end
		outcome = { ok, value }
		if waiting then
			task.spawn(thread)
		end
	end

	running[finish] = true
	showing(1)
	local worker = task.spawn(function()
		local ok, value = xpcall(fn, debug.traceback)
		if not ok then
			warn(`[BossHunt] fx {label} failed: {value}`)
			finish(false, nil)
		else
			finish(true, value)
		end
	end)

	if not outcome then
		local timer = task.delay(limit, function()
			warn(`[BossHunt] fx {label} did not finish within {limit}s`)
			finish(false, nil)
		end)
		waiting = true
		coroutine.yield()
		waiting = false
		pcall(task.cancel, timer)
	end
	running[finish] = nil
	showing(-1)
	if coroutine.status(worker) == "suspended" then
		pcall(task.cancel, worker)
	end

	local result = outcome :: { any }
	if not result[1] then
		Safety.restore()
	end
	return result[1], result[2]
end

function Fx.abort()
	local pending = {}
	for finish in running do
		table.insert(pending, finish)
	end
	for _, finish in pending do
		finish(false, nil)
	end
end

-- A glowing orb stands in when a creature cannot be built, so the loop still works.
local function standIn(rarity: number): any
	local model = Instance.new("Model")
	model.Name = "StandIn"
	local orb: Part = Kit.new("Part", {
		Shape = Enum.PartType.Ball,
		Size = Vector3.new(6, 6, 6),
		Color = Theme.rarity[rarity],
		Material = Enum.Material.Neon,
		Anchored = true,
		CanCollide = false,
		CanQuery = false,
	}, model)
	model.PrimaryPart = orb
	model.Parent = workspace
	return {
		model = model,
		height = 6,
		radius = 3,
		setCFrame = function(_: any, cframe: CFrame)
			orb.CFrame = cframe * CFrame.new(0, 3, 0)
		end,
		play = function(_: any, animation: string)
			orb.Transparency = if animation == "hidden" then 1 else 0
		end,
		destroy = function()
			model:Destroy()
		end,
	}
end

-- limit keeps a farm resident small enough for its plot.
function Fx.buildCreature(species: string, rarity: number?, size: number?, limit: boolean?): any
	local module = load("Creatures")
	if module then
		local ok, creature = quick("Creatures.build", function()
			return module.build(species, { rarity = rarity, size = size, limit = limit })
		end)
		if ok and creature then
			return creature
		end
	end
	return standIn(rarity or 1)
end

-- The radius a creature will have at this scale, before it is built. nil when unknown.
function Fx.expectedRadius(species: string, scale: number): number?
	local module = load("Creatures")
	local info = module and type(module.info) == "table" and module.info[species]
	return if info then info.radius * scale * (info.base or 1) else nil
end

-- state is the latest State: its seals, power and opened regions.
function Fx.gates(state: any)
	local module = load("Gates")
	if module then
		-- the first call builds the gates and may yield
		task.spawn(quick, "Gates.update", function()
			module.update(state)
		end)
	end
end

-- Returns the function that takes the beam away again.
function Fx.rareBeam(position: Vector3, rarity: number): () -> ()
	local module = load("RareBeam")
	if module then
		local ok, remove = quick("RareBeam.show", function()
			return module.show(position, rarity)
		end)
		if ok and type(remove) == "function" then
			return function()
				quick("RareBeam remove", remove)
			end
		end
	end
	return function() end
end

local function call(creature: any, method: string, argument: any)
	creature[method](creature, argument)
end

function Fx.creature(creature: any, method: string, argument: any)
	-- called for every walking creature in every frame, so it makes nothing that has to be cleaned up again
	local ok, problem = pcall(call, creature, method, argument)
	if not ok then
		warnOnce(`Creature:{method}`, problem)
	end
end

function Fx.height(creature: any): number
	return if type(creature.height) == "number" then creature.height else 6
end

function Fx.radius(creature: any): number
	return if type(creature.radius) == "number" then creature.radius else 3
end

function Fx.equip(character: Model, weapon: string)
	local module = load("Weapons")
	if module then
		-- may yield while waiting for limbs, so it must not hold up the caller
		task.spawn(quick, "Weapons.equip", function()
			module.equip(character, weapon)
			local strikes = load("Strikes")
			if strikes then
				strikes.prepare(weapon)
			end
		end)
	end
end

-- Starts loading a creature and its soul before they are needed.
function Fx.prepare(species: string)
	local module = load("Regions")
	if module then
		quick("Regions.prepare", function()
			module.prepare(species)
		end)
	end
end

function Fx.regionReady(regionId: string): boolean
	local module = load("Regions")
	if not module then
		return true
	end
	local ok, ready = quick("Regions.ready", function()
		return module.ready(regionId)
	end)
	return not ok or ready
end

-- Yields until the region's gate and scenery stand, at most `limit` seconds.
function Fx.regionVisit(regionId: string, limit: number)
	local module = load("Regions")
	if module then
		quick("Regions.visit", function()
			module.visit(regionId, limit)
		end)
	end
end

local function placeholder(parent: GuiObject)
	Kit.text(parent, { Size = UDim2.fromScale(1, 1), Text = "?" })
end

function Fx.weaponIcon(weapon: string, parent: GuiObject)
	local module = load("Weapons")
	if not module then
		placeholder(parent)
		return
	end
	task.spawn(function()
		if not quick("Weapons.icon", function()
			module.icon(weapon, parent)
		end) then
			placeholder(parent)
		end
	end)
end

function Fx.picture(parent: GuiObject, species: string, rarity: number, size: number)
	local module = load("Picture")
	if not module then
		placeholder(parent)
		return
	end
	task.spawn(function()
		if not quick("Picture.creature", function()
			module.creature(parent, species, rarity, size)
		end) then
			placeholder(parent)
		end
	end)
end

export type Charge = { set: (number) -> (), stop: () -> () }

function Fx.charge(character: Model, weapon: string): Charge
	local handle: any = nil
	local module = load("Strikes")
	if module then
		local ok, result = quick("Strikes.charge", function()
			return module.charge(character, weapon)
		end)
		handle = if ok then result else nil
	end
	return {
		set = function(fraction: number)
			if handle then
				quick("charge:set", function()
					handle:set(fraction)
				end)
			end
		end,
		stop = function()
			if handle then
				local ok = quick("charge:stop", function()
					handle:stop()
				end)
				handle = nil
				if not ok then
					Safety.restore()
				end
			end
		end,
	}
end

function Fx.strike(arguments: any): boolean
	local module = load("Strikes")
	if not module then
		return false
	end
	local ok = guard("Strikes.play", 15, function()
		module.play(arguments)
	end)
	if not ok then
		quick("Strikes.abort", module.abort)
	end
	return ok
end

function Fx.openSoul(arguments: any): any
	local module = load("SoulOpening")
	if not module then
		return nil
	end
	-- the longest one, untapped, takes 25 s, and twice that at 10 frames a second
	local ok, reveal = guard("SoulOpening.play", 60, function()
		return module.play(arguments)
	end)
	if not ok then
		quick("SoulOpening.abort", module.abort)
	end
	return if ok then reveal else nil
end

function Fx.skip()
	local module = load("SoulOpening")
	if module then
		quick("SoulOpening.skip", function()
			module.skip()
		end)
	end
end

function Fx.absorb(reveal: any)
	if not guard("Reveal:absorb", 10, function()
		reveal:absorb()
	end) then
		Fx.dropReveal(reveal)
	end
end

function Fx.toFarm(reveal: any, cframe: CFrame)
	if not guard("Reveal:toFarm", 10, function()
		reveal:toFarm(cframe)
	end) then
		Fx.dropReveal(reveal)
	end
end

-- ---- World boss: fx/WorldBoss. Everyone shares it, so its fall must play out even when this player's own show is
-- aborted: that is why these do not go through guard.
local function finishes(label: string, limit: number, fn: () -> ...any): boolean
	local done, good = false, false
	local worker = task.spawn(function()
		good = quick(label, fn)
		done = true
	end)
	local deadline = os.clock() + limit
	while not done and os.clock() < deadline do
		task.wait()
	end
	if not done then
		warnOnce(label, `not finished within {limit}s`)
		pcall(task.cancel, worker)
	end
	return done and good
end

function Fx.worldWarn(id: string, seconds: number)
	Fx.prepare(id)
	local module = load("WorldBoss")
	if module and module.warn then
		task.spawn(quick, "WorldBoss.warn", function()
			module.warn(id, seconds)
		end)
	end
end

-- A coloured giant, for as long as fx/WorldBoss cannot show the real one.
local function giantStandIn(at: CFrame): any
	local height, radius = 44, 14
	local body: Part = Kit.new("Part", {
		Name = "WorldBossStandIn",
		Size = Vector3.new(radius * 2, height, radius * 1.4),
		CFrame = at * CFrame.new(0, height / 2, 0),
		Color = Theme.gold,
		Anchored = true,
		CanCollide = false,
		CanQuery = false,
	}, workspace)
	local function vanish()
		body:Destroy()
	end
	return {
		model = body,
		position = at.Position,
		height = height,
		radius = radius,
		setHealth = function(_: any, fraction: number)
			body.Color = Theme.red:Lerp(Theme.gold, fraction)
		end,
		strike = function()
			body.Material = Enum.Material.Neon
			task.wait(0.4)
			body.Material = Enum.Material.Plastic
		end,
		fall = vanish,
		leave = vanish,
	}
end

function Fx.worldShow(id: string, at: CFrame): any
	local module = load("WorldBoss")
	if module and module.show then
		local ok, boss = quick("WorldBoss.show", function()
			return module.show(id)
		end)
		if ok and type(boss) == "table" and typeof(boss.position) == "Vector3" then
			return boss
		end
	end
	return giantStandIn(at)
end

function Fx.worldHealth(boss: any, fraction: number)
	quick("Boss:setHealth", function()
		boss:setHealth(fraction)
	end)
end

function Fx.worldStrike(boss: any, arguments: any): boolean
	local ok = guard("Boss:strike", 6, function()
		boss:strike(arguments)
	end)
	local module = load("WorldBoss")
	if not ok and module and module.abort then
		quick("WorldBoss.abort", module.abort)
	end
	return ok
end

-- how is "fall" or "leave". Yields until it is gone, and takes it away itself when the effect could not.
function Fx.worldEnd(boss: any, how: string)
	if not finishes(`Boss:{how}`, 15, function()
		boss[how](boss)
	end) then
		quick("Boss model", function()
			if typeof(boss.model) == "Instance" then
				boss.model:Destroy()
			end
		end)
	end
end

-- For a reveal nobody will finish (respawn mid-show). Only acts if the effect offers destroy().
function Fx.dropReveal(reveal: any)
	if type(reveal) == "table" and type(reveal.destroy) == "function" then
		quick("Reveal:destroy", function()
			reveal:destroy()
		end)
	end
end

return Fx
