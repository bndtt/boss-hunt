--!strict
-- The giant everyone on the server fights together: shows it, strikes it for this player and keeps its bar and card up
-- to date. What happens is decided by the server; its soul comes with the State and is opened by Flow.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local Net = require(script.Parent.Net)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)
local Project = require(script.Parent.Project)
local ui = script.Parent.Parent.ui
local Hud = require(ui.Hud)
local WorldBar = require(ui.WorldBar)
local Sfx = require(ui.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local WorldBosses = {}

local UPDATE_EVERY = 0.1
-- a press this long before the next strike is allowed is kept and sent in time, an earlier one is refused
local EARLY = 1

local player = Players.LocalPlayer

type Boss = {
	id: string,
	key: string,
	model: any, -- nil until it has stepped out
	endsAt: number,
	hp: number,
	max: number,
	yours: number,
	readyAt: number,
	over: boolean, -- fallen or leaving: still to be seen, no longer to be struck
}

local boss: Boss? = nil
local bell: { id: string, arrivesAt: number }? = nil
local striking = false
local previewing = false

local function position(): Vector3?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root then (root :: BasePart).Position else nil
end

local function away(from: Vector3): number
	return (Data.Layout.WORLD_BOSS.Position - from).Magnitude
end

local function standing(key: string?): Boss?
	local current = boss
	return if current and not current.over and current.model and (key == nil or current.key == key) then current else nil
end

local function paintBar(current: Boss, seconds: number)
	WorldBar.bar({
		id = current.id,
		hp = current.hp,
		max = current.max,
		seconds = seconds,
		hurry = seconds <= Tune.get("worldHurry"),
		yours = current.yours,
		need = Data.Config.world.minStrikes,
	})
end

local function update()
	local now, from = os.clock(), position()
	local current, ringing = boss, bell
	if ringing and now > ringing.arrivesAt + 5 then
		bell, ringing = nil, nil
	end

	local distance = if from then away(from) else math.huge
	local barUp = current ~= nil and distance <= Tune.get("worldBarDistance")
	Hud.setGoalAside(barUp)
	if not barUp then
		WorldBar.bar(nil)
	elseif current and not striking then
		-- during this player's own strike the bar waits for the hit to land
		paintBar(current, current.endsAt - now)
	end

	local id = if current then current.id elseif ringing then ringing.id else nil
	local camera = workspace.CurrentCamera
	if not id or not from or not camera or (current and (current.over or distance <= Data.Config.world.reach)) then
		WorldBar.card(nil)
	else
		local offset = Data.Layout.WORLD_BOSS.Position - from
		local look, right = camera.CFrame.LookVector, camera.CFrame.RightVector
		local ahead = Vector3.new(look.X, 0, look.Z)
		local endsAt = if current then current.endsAt else (ringing :: any).arrivesAt
		WorldBar.card({
			id = id,
			seconds = endsAt - now,
			studs = offset.Magnitude,
			turn = math.deg(math.atan2(offset:Dot(right), offset:Dot(if ahead.Magnitude > 0.05 then ahead.Unit else look))),
			health = if current then current.hp / math.max(current.max, 0.01) else nil,
			hurry = current ~= nil and endsAt - now <= Tune.get("worldHurry"),
		})
	end

	-- its soul waits for an open fight or menu, and nothing else says when that has closed
	local state = Store.get()
	if state and state.pending and Data.Rules.worldBoss(Data.Config, state.pending.species) then
		Flow.checkPending()
	end
end

-- Plays it out for a boss that is over, after this player's own last hit has landed.
local function finish(current: Boss, how: string)
	if current.over then
		return
	end
	current.over = true
	while striking do
		task.wait()
	end
	if current.model then
		Fx.worldEnd(current.model, how)
	end
	if boss == current then
		boss = nil
	end
end

local function warned(message: any)
	bell = { id = message.id, arrivesAt = os.clock() + message.startsIn }
	Sfx.play("perfect", 1, "boss_bell", true)
	Fx.worldWarn(message.id, message.startsIn)
end

local function here(message: any)
	bell = nil
	local current = boss
	if current and current.key == message.key then
		current.endsAt = os.clock() + message.endsIn
		current.hp, current.max, current.yours = message.hp, message.max, message.yours
		if current.model then
			Fx.worldHealth(current.model, current.hp / math.max(current.max, 0.01))
		end
		return
	end
	if current then
		task.spawn(finish, current, "leave")
	end
	local new: Boss = {
		id = message.id,
		key = message.key,
		model = nil,
		endsAt = os.clock() + message.endsIn,
		hp = message.hp,
		max = message.max,
		yours = message.yours,
		readyAt = 0,
		over = false,
	}
	boss = new
	local model = Fx.worldShow(message.id, Data.Layout.WORLD_BOSS)
	new.model = model
	-- building can yield, and it may be over by now
	if new.over then
		Fx.worldEnd(model, "leave")
	else
		Fx.worldHealth(model, new.hp / math.max(new.max, 0.01))
	end
end

local function fell(message: any)
	local current = boss
	if not current or current.key ~= message.key then
		return
	end
	current.hp = 0
	if message.earned then
		Flow.holdWorldSoul(true)
	end
	finish(current, "fall")
	Flow.holdWorldSoul(false)
	update()
end

local function heard(message: any)
	if type(message) ~= "table" or not Data.Rules.worldBoss(Data.Config, message.id) then
		return
	end
	if message.phase == "warn" then
		warned(message)
	elseif message.phase == "here" then
		here(message)
	elseif message.phase == "fallen" then
		fell(message)
	elseif message.phase == "left" then
		bell = nil
		if boss then
			finish(boss, "leave")
		end
	end
end

-- ---- What StrikeControl asks, in the same words as for Targets. Its id is the key of this appearance.

function WorldBosses.is(id: string): boolean
	return boss ~= nil and boss.key == id
end

function WorldBosses.get(id: string): any
	local current = standing(id)
	return if current then { species = current.id, alive = true } else nil
end

-- Out and not beaten yet, however far away.
function WorldBosses.isStanding(): boolean
	return standing() ~= nil
end

function WorldBosses.engage(_: string) end

function WorldBosses.release(_: string) end

-- Its key while this player could strike it from there.
function WorldBosses.near(from: Vector3): string?
	local current = standing()
	return if current and away(from) <= Data.Config.world.reach then current.key else nil
end

-- Only while in reach: it can be seen from afar, and a finger that turns the camera must not be taken for a strike.
function WorldBosses.pick(point: Vector2): (string?, number)
	local current, from = standing(), position()
	if current and from and WorldBosses.near(from) then
		local model = current.model
		local box, depth = Project.box(model.position, Fx.height(model), Fx.radius(model))
		if box and Project.hit(box, point, 0) then
			return current.key, depth
		end
	end
	return nil, math.huge
end

function WorldBosses.setKey(text: string?)
	WorldBar.setKey(text)
end

function WorldBosses.strike(id: string, heldSeconds: number)
	local current = standing(id)
	if not current then
		return
	end
	if current.readyAt - os.clock() > EARLY then
		Sfx.play("deny")
		return
	end
	if Flow.isBusy() then
		return
	end
	striking = true
	Flow.perform(function(alive: Flow.Alive): (() -> ())?
		-- asked at once even when early: that is when the server notes how long the press lasted
		local giveUp = os.clock() + EARLY + 1
		local ok, result = Net.worldStrike(id, heldSeconds)
		while not ok and result == "busy" and alive() and os.clock() < giveUp do
			task.wait(math.max(0.1, current.readyAt - os.clock()))
			ok, result = Net.worldStrike(id, heldSeconds)
		end
		if not alive() then
			return nil
		end
		if not ok then
			if result == "pending" then
				Net.refresh()
			else
				Sfx.play("deny")
			end
			return nil
		end
		-- counted from the answer, which is always later than the server's own count
		current.readyAt = os.clock() + Data.Config.world.strikeEvery
		current.yours = result.yours
		local character, state = player.Character, Store.get()
		if character and state then
			Fx.worldStrike(current.model, { character = character, weapon = state.weapon, quality = result.quality })
		end
		return nil
	end)
	striking = false
end

-- What a tap on the card does.
function WorldBosses.onTravel(handler: () -> ())
	WorldBar.onTap(handler)
end

-- For looking at the bar and the card without a boss.
function WorldBosses.preview(seconds: number)
	previewing = true
	Hud.setGoalAside(true)
	WorldBar.bar({ id = "NineTails", hp = 11, max = 18, seconds = 64, hurry = false, yours = 2, need = 3 })
	WorldBar.card({ id = "NineTails", seconds = 64, studs = 456, turn = 40, health = 0.6, hurry = false })
	WorldBar.setKey("E")
	task.wait(seconds)
	previewing = false
end

function WorldBosses.start()
	Net.onWorld(heard)
	task.spawn(function()
		while true do
			task.wait(UPDATE_EVERY)
			if not previewing then
				update()
			end
		end
	end)
end

return WorldBosses
