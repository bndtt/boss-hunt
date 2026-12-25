--!strict
-- Strike, soul opening, choice: one sequence at a time, and always back to a playable game afterwards.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local Data = require(script.Parent.Data)
local Net = require(script.Parent.Net)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Safety = require(script.Parent.Safety)
local Targets = require(script.Parent.Targets)
local RareSpawns = require(script.Parent.RareSpawns)
local Farm = require(script.Parent.Farm)
local Music = require(script.Parent.Music)
local ui = script.Parent.Parent.ui
local Hud = require(ui.Hud)
local Shop = require(ui.Shop)
local Stats = require(ui.Stats)
local Daily = require(ui.Daily)
local Choice = require(ui.Choice)
local RetireCard = require(ui.RetireCard)
local Reward = require(ui.Reward)
local Sparks = require(ui.Sparks)
local Tags = require(ui.Tags)
local Popup = require(ui.Popup)
local Theme = require(ui.Theme)
local Format = require(ui.Format)
local Sfx = require(ui.Sfx)
local OwnSound = require(script.Parent.Parent.fx.OwnSound)
local Modal = require(ui.Modal)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Flow = {}

local player = Players.LocalPlayer

local generation = 0
local busy = false
-- a State sent before the server saw our choice must not reopen the menu
local resolved: { [string]: boolean } = {}
local skipConnection: RBXScriptConnection? = nil
local finishedListener: (() -> ())? = nil
-- the soul whose menu is open and waiting for the player
local asking: string? = nil

-- whether the player is holding a press on a creature; StrikeControl knows, and it needs this module itself
local holding: () -> boolean = function()
	return false
end

local wonAt = -math.huge

-- world-boss souls whose opening this client has shown, and whether they have to wait for the fall to finish
local openedWorld: { [string]: boolean } = {}
local worldHeld = false

export type Alive = () -> boolean

function Flow.isBusy(): boolean
	return busy
end

function Flow.onFinished(listener: () -> ())
	finishedListener = listener
end

function Flow.setHolding(isHolding: () -> boolean)
	holding = isHolding
end

local function showWorld(visible: boolean)
	Hud.setVisible(visible)
	Tags.setVisible(visible)
	Targets.setFrozen(not visible)
end

local function stopSkip()
	if skipConnection then
		skipConnection:Disconnect()
		skipConnection = nil
	end
end

-- The dev menu lies over the show, and a tap on it is meant for it alone.
local function onDevMenu(input: InputObject): boolean
	local playerGui = player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return false
	end
	for _, object in playerGui:GetGuiObjectsAtPosition(input.Position.X, input.Position.Y) do
		if object:FindFirstAncestor("BossHuntDev") then
			return true
		end
	end
	return false
end

local function listenSkip()
	stopSkip()
	skipConnection = UserInputService.InputBegan:Connect(function(input, processed)
		local kind, key = input.UserInputType, input.KeyCode
		if (kind == Enum.UserInputType.Touch or kind == Enum.UserInputType.MouseButton1) and onDevMenu(input) then
			return
		end
		-- pointer taps count even when "processed": the show may cover the screen with its own gui
		if
			kind == Enum.UserInputType.Touch
			or kind == Enum.UserInputType.MouseButton1
			or key == Enum.KeyCode.ButtonA
			or key == Enum.KeyCode.ButtonX
			or key == Enum.KeyCode.ButtonR2
			or (not processed and (key == Enum.KeyCode.E or key == Enum.KeyCode.Space))
		then
			Fx.skip()
		end
	end)
end

local function cleanup()
	stopSkip()
	Music.hush(false)
	Choice.close()
	Farm.releaseAll()
	showWorld(true)
	Safety.restore()
	Targets.resetAll()
	busy = false
	-- after the HUD is back, so a newly lit seal pops where it can be seen
	Hud.setFighting(false)
end

-- body may return a function to run once the player is back in control.
local function run(body: (Alive) -> (() -> ())?)
	if busy then
		return
	end
	busy = true
	Hud.setFighting(true)
	local mine = generation
	local function alive(): boolean
		return mine == generation
	end

	Shop.close()
	Stats.close()
	Daily.close()
	RetireCard.close()
	Reward.close()
	-- a HUD button a gamepad had selected would keep its selection behind the show, and take the stick and A after it
	Modal.focus(nil)

	local ok, after = xpcall(body, debug.traceback, alive)
	if not ok then
		warn(`[BossHunt] flow failed: {after}`)
	end
	if not alive() then
		return
	end
	cleanup()
	if ok and after then
		(after :: any)()
	end
	if finishedListener then
		finishedListener()
	end
	task.delay(1, Flow.checkPending)
end

-- Another module's sequence, under the same rules: one at a time, and cleaned up afterwards. Yields until it is over.
function Flow.perform(body: (Alive) -> (() -> ())?)
	run(body)
end

-- Asks absorb or farm until the server accepts one. reveal is nil when the soul is not on screen.
local function settle(catch: any, reveal: any, alive: Alive)
	Choice.show(catch, reveal == nil)
	while alive() do
		asking = catch.id
		local mode, replaceId = Choice.wait()
		asking = nil
		if not mode or not alive() then
			break
		end
		if mode == "farm" then
			Farm.hold(catch.id)
		end
		local ok, reason = Net.choose(catch.id, mode, replaceId)
		if ok then
			resolved[catch.id] = true
		end
		if not alive() then
			break
		end

		if ok then
			Choice.close()
			if mode == "farm" then
				local spot = Farm.spot(catch)
				if reveal then
					Fx.toFarm(reveal, spot)
				end
				if alive() then
					Farm.release(catch.id)
				end
			elseif reveal then
				Fx.absorb(reveal)
			else
				Sfx.play("absorb")
			end
			return
		end

		Farm.release(catch.id)
		if reason == "full" or reason == "one" then
			Choice.showReplace()
		else
			Sfx.play("deny")
			if Net.refresh() and alive() then
				local pending = Store.get().pending
				if not pending or pending.id ~= catch.id then
					resolved[catch.id] = true
					break
				end
			end
		end
	end
	Fx.dropReveal(reveal)
end

-- The server spaces strikes out. One that comes a little early waits its turn here, and the player keeps the hit.
local function sendStrike(species: string, heldSeconds: number, rareId: string?, alive: Alive): (boolean, any)
	local giveUp = os.clock() + Data.Config.timing.winCooldown + 1
	while true do
		local ok, result = Net.strike(species, heldSeconds, rareId)
		if ok and result.win then
			wonAt = os.clock()
		end
		if ok or result ~= "busy" or not alive() or os.clock() > giveUp then
			return ok, result
		end
		task.wait(math.max(0.15, wonAt + Data.Config.timing.winCooldown - os.clock()))
	end
end

local function isAlive(): boolean
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return humanoid ~= nil and humanoid.Health > 0
end

-- After the gain in power has been seen, which plays where the card would lie.
local function showReward(weaponId: string)
	task.spawn(function()
		repeat
			task.wait(0.1)
			-- any menu gives up a press, and a card for a dead player would be closed with the old character
		until not busy and not holding() and isAlive() and not Hud.isGaining() and not Modal.isOpen()
		Reward.show(weaponId)
	end)
end

-- The attachments of these kinds that worked in this hit.
local function burst(result: any, kinds: { [string]: boolean })
	local shown = 0
	for _, id in result.fired or {} do
		if kinds[Data.Attachments.find(Data.Config, id).kind] then
			shown += 1
			Sparks.show(id, shown)
		end
	end
end

local function showShortfall(id: string, shortfall: number)
	-- a moment for the camera to come back before asking where the creature is
	task.delay(0.15, function()
		local camera = workspace.CurrentCamera
		local box = Targets.box(id)
		local point = if box
			then Vector2.new((box.left + box.right) / 2, box.top - 90)
			else camera.ViewportSize * Vector2.new(0.5, 0.3)
		Popup.screen(point, { "cross", "power" }, `+{Format.short(math.ceil(shortfall))}`, Theme.red, true)
		Sfx.play("deny")
	end)
end

function Flow.strike(id: string, heldSeconds: number)
	if busy then
		Targets.release(id)
		return
	end
	run(function(alive: Alive): (() -> ())?
		local target = Targets.get(id)
		if not target then
			return nil
		end
		local species, rare = target.species, target.rare
		local ok, result = sendStrike(species, heldSeconds, if rare then rare.id else nil, alive)
		if not alive() then
			return nil
		end
		if not ok then
			if result == "pending" then
				Net.refresh()
			elseif result ~= "busy" then
				if result == "gone" and rare then
					RareSpawns.done(rare.id)
				end
				Sfx.play("deny")
			end
			return nil
		end

		local character = player.Character
		if not character or not target.creature then
			return nil
		end

		Targets.face(id)
		showWorld(false)
		if result.second then
			-- the hit that was too weak is seen to fail first
			local miss = table.clone(result)
			miss.win, miss.catch, miss.reward, miss.firstKing = false, nil, nil, false
			Fx.strike({ character = character, creature = target.creature, result = miss })
			if not alive() then
				return nil
			end
			Targets.face(id)
			burst(result, { second = true })
			task.wait(Data.Config.attachments.show.secondWait)
			if not alive() then
				return nil
			end
		end
		Fx.strike({
			character = character,
			creature = target.creature,
			result = result,
			onImpact = function()
				if not OwnSound.hit(result.weapon, result.quality) then
					Sfx.play("impact")
				end
				burst(result, { drum = true })
			end,
		})
		if not alive() then
			return nil
		end

		if not result.win then
			-- the scene may have turned it, and the player now stands somewhere else
			Targets.face(id)
			return function()
				showShortfall(id, result.shortfall)
			end
		end

		local from = target.position + Vector3.new(0, Fx.height(target.creature) / 2, 0)
		Targets.defeat(id)
		if rare then
			RareSpawns.done(rare.id)
		end

		local catch = result.catch
		if catch then
			listenSkip()
			Music.hush(true)
			local reveal = Fx.openSoul({ character = character, from = from, catch = catch })
			stopSkip()
			if not alive() then
				Fx.dropReveal(reveal)
				return nil
			end
			settle(catch, reveal, alive)
		end

		return function()
			if result.bonusGold > 0 then
				Popup.screen(Hud.goldPoint(), { "coin" }, `+{Format.short(result.bonusGold)}`, Theme.gold)
				Sfx.play("coin", 1, "coins")
			end
			burst(result, { overkill = true, jackpot = true })
			if result.reward then
				showReward(result.reward)
			end
		end
	end)
end

-- The server no longer has the soul the menu asks about, so there is nothing left to choose.
function Flow.dropStale(state: any)
	if asking and not (state.pending and state.pending.id == asking) then
		resolved[asking] = true
		Choice.close()
	end
end

-- Where the boss fell, or right ahead of a player who has walked away from it.
local function worldSoulFrom(character: Model): Vector3
	local at, boss = character:GetPivot(), Data.Layout.WORLD_BOSS.Position
	if (at.Position - boss).Magnitude <= Data.Config.world.reach then
		return boss + Vector3.new(0, 6, 0)
	end
	return at.Position + at.LookVector * Tune.get("worldSoulAhead")
end

-- After a rejoin or respawn with a soul still waiting: the choice again, without the show.
function Flow.checkPending()
	local state = Store.get()
	local catch = state and state.pending
	if busy or not catch or resolved[catch.id] then
		return
	end
	if not isAlive() then
		return
	end
	local character = player.Character
	-- a creature's soul was opened right after the strike; this one has not been seen yet
	local fresh = Data.Rules.worldBoss(Data.Config, catch.species) ~= nil and not openedWorld[catch.id]
	if fresh and (worldHeld or holding() or Modal.isOpen()) then
		return
	end
	run(function(alive: Alive): (() -> ())?
		showWorld(false)
		local reveal: any = nil
		if fresh then
			openedWorld[catch.id] = true
			listenSkip()
			Music.hush(true)
			reveal = Fx.openSoul({ character = character, from = worldSoulFrom(character :: Model), catch = catch })
			stopSkip()
			if not alive() then
				Fx.dropReveal(reveal)
				return nil
			end
		end
		settle(catch, reveal, alive)
		return nil
	end)
end

-- While true, the soul of a world boss waits: it is still falling.
function Flow.holdWorldSoul(value: boolean)
	worldHeld = value
end

-- For death and respawn. The interrupted sequence sees it is stale and stops.
function Flow.abort()
	if not busy then
		return
	end
	generation += 1
	Fx.abort()
	cleanup()
end

return Flow
