--!strict
-- Tap or hold on a creature (or E / gamepad X or R2) to strike. Tap your own resident to retire it, or a plaza spot to use it.
local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local Data = require(script.Parent.Data)
local Net = require(script.Parent.Net)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)
local Targets = require(script.Parent.Targets)
local Farm = require(script.Parent.Farm)
local Places = require(script.Parent.Places)
local WorldBosses = require(script.Parent.WorldBosses)
local ui = script.Parent.Parent.ui
local Modal = require(ui.Modal)
local TimingBar = require(ui.TimingBar)
local Shop = require(ui.Shop)
local Stats = require(ui.Stats)
local Choice = require(ui.Choice)
local Daily = require(ui.Daily)
local RetireCard = require(ui.RetireCard)
local Reward = require(ui.Reward)
local WelcomeBack = require(ui.WelcomeBack)
local Book = require(ui.Book)
local Sfx = require(ui.Sfx)
local Popup = require(ui.Popup)
local Theme = require(ui.Theme)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local StrikeControl = {}

-- How far a pointer may wander before it is a camera drag, not a tap.
local TOUCH_SLOP = 24
local MOUSE_SLOP = 48
-- A quick tap should not flash the timing bar.
local BAR_DELAY = 0.12

local player = Players.LocalPlayer

type Hold = {
	id: string,
	input: InputObject?,
	key: Enum.KeyCode?,
	from: Vector2?,
	started: number,
	charge: Fx.Charge,
}
type Tap = { input: InputObject, from: Vector2, act: () -> () }

local hold: Hold? = nil
local tap: Tap? = nil
local releaseListeners: { (number) -> () } = {}

-- The world boss answers the same questions about its own id as Targets does about the creatures.
local function owner(id: string): any
	return if WorldBosses.is(id) then WorldBosses else Targets
end

local function root(): BasePart?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not character or not humanoid or humanoid.Health <= 0 then
		return nil
	end
	return character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

local function blocked(): boolean
	return Flow.isBusy() or Modal.isOpen()
end

function StrikeControl.isHolding(): boolean
	return hold ~= nil
end

-- Told how long the press was, every time one is let go as a strike.
function StrikeControl.onRelease(listener: (number) -> ())
	table.insert(releaseListeners, listener)
end

local function screenPoint(input: InputObject): Vector2
	return Vector2.new(input.Position.X, input.Position.Y)
end

function StrikeControl.cancel()
	tap = nil
	local current = hold
	if current then
		hold = nil
		current.charge.stop()
		owner(current.id).release(current.id)
		TimingBar.hide()
	end
end

local function begin(id: string, input: InputObject?, key: Enum.KeyCode?, from: Vector2?)
	local character = player.Character
	local state = Store.get()
	local target = owner(id).get(id)
	if not character or not root() or not state or not target then
		return
	end
	-- a key can start a strike while a finger is still down on something else, whose release would then go unseen
	tap = nil
	Net.hold(target.species)
	owner(id).engage(id)
	TimingBar.hide()
	Sfx.play("press")
	local current: Hold = {
		id = id,
		input = input,
		key = key,
		from = from,
		started = os.clock(),
		charge = { set = function() end, stop = function() end },
	}
	-- recorded before the wind-up starts, so a release is never missed if the effect yields
	hold = current
	local charge = Fx.charge(character, state.weapon)
	if hold == current then
		current.charge = charge
	else
		charge.stop()
	end
end

local function release()
	local current = hold
	if not current then
		return
	end
	hold = nil
	local held = os.clock() - current.started
	current.charge.stop()
	TimingBar.finish(Data.Rules.quality(Data.Config, held))
	for _, listener in releaseListeners do
		task.spawn(listener, held)
	end
	task.spawn(if WorldBosses.is(current.id) then WorldBosses.strike else Flow.strike, current.id, held)
end

local function openRetire(catch: any)
	local box = Farm.screenBox(catch.id)
	Sfx.play("click")
	RetireCard.open(catch, if box then (box.left + box.right) / 2 else nil)
end

local function pointerDown(input: InputObject)
	if hold or tap then
		-- a second finger means pinching or turning the camera
		if input.UserInputType == Enum.UserInputType.Touch then
			StrikeControl.cancel()
		end
		return
	end
	local point = screenPoint(input)
	local id, depth = Targets.pick(point)
	local catch, catchDepth = Farm.pick(point)
	local spot, spotDepth = Places.pick(point)
	local part = root()
	local worldId, worldDepth = WorldBosses.pick(point)
	if worldId and part and worldDepth < depth then
		id, depth = worldId, worldDepth
	end
	local inReach = id ~= nil and part ~= nil and (id == worldId or Targets.distance(id, part.Position) <= Tune.get("tapReach"))
	-- a creature in reach always wins over a spot; one too far off does not get in a nearer spot's way
	if spot and not inReach and spotDepth < catchDepth and (not id or spotDepth < depth) then
		tap = {
			input = input,
			from = point,
			act = function()
				Places.tap(spot, point)
			end,
		}
	elseif id and depth <= catchDepth then
		if inReach then
			begin(id, input, nil, point)
		else
			-- too far: an arrow says "walk up to it"
			Sfx.play("deny")
			Popup.screen(point, { "up" }, "", Theme.gold)
		end
	elseif catch then
		tap = {
			input = input,
			from = point,
			act = function()
				openRetire(catch)
			end,
		}
	end
end

local function inputBegan(input: InputObject, processed: boolean)
	local kind, key = input.UserInputType, input.KeyCode
	if key == Enum.KeyCode.ButtonB then
		Shop.close()
		RetireCard.close()
		Reward.close()
		WelcomeBack.close()
		Book.close()
		Daily.close()
		Stats.close()
		Choice.back()
		if not Modal.isOpen() then
			-- the HUD, reached with the button that turns Roblox's selection on: the stick is for walking again
			Modal.focus(nil)
		end
		return
	end
	if key == Enum.KeyCode.T and not processed and Stats.isOpen() then
		Stats.close()
		return
	end
	if processed or blocked() then
		return
	end
	if kind == Enum.UserInputType.MouseButton1 or kind == Enum.UserInputType.Touch then
		pointerDown(input)
	elseif key == Enum.KeyCode.E or key == Enum.KeyCode.ButtonX or key == Enum.KeyCode.ButtonR2 then
		local part = root()
		local id = part and (Targets.nearest(part.Position, Tune.get("keyReach")) or WorldBosses.near(part.Position))
		if id and not hold then
			begin(id, nil, key, nil)
		elseif part and not id and not hold then
			local spot = Places.nearest(part.Position)
			if spot then
				Places.use(spot)
			end
		end
	elseif key == Enum.KeyCode.T or key == Enum.KeyCode.DPadUp then
		-- with a HUD button selected the D-pad moves between those
		if not hold and not (key == Enum.KeyCode.DPadUp and GuiService.SelectedObject) then
			Sfx.play("click")
			Stats.open()
		end
	elseif key == Enum.KeyCode.R or key == Enum.KeyCode.ButtonY then
		local part = root()
		local catch = part and Farm.nearest(part.Position, Tune.get("retireReach"))
		if catch and not hold then
			openRetire(catch)
		end
	end
end

local function matches(pointer: InputObject, input: InputObject): boolean
	if pointer.UserInputType == Enum.UserInputType.Touch then
		return input == pointer
	end
	return input.UserInputType == pointer.UserInputType
end

local function strayed(pointer: InputObject, from: Vector2, input: InputObject): boolean
	local slop = if pointer.UserInputType == Enum.UserInputType.Touch then TOUCH_SLOP else MOUSE_SLOP
	return (screenPoint(input) - from).Magnitude > slop
end

local function inputChanged(input: InputObject)
	local current = hold
	local pointer = if current then current.input elseif tap then tap.input else nil
	local from = if current then current.from elseif tap then tap.from else nil
	if not pointer or not from then
		return
	end
	local moved = if pointer.UserInputType == Enum.UserInputType.Touch
		then input == pointer
		else input.UserInputType == Enum.UserInputType.MouseMovement
	if moved and strayed(pointer, from, input) then
		StrikeControl.cancel()
	end
end

local function inputEnded(input: InputObject)
	local current = hold
	if current then
		if current.input then
			if matches(current.input, input) then
				release()
			end
		elseif input.KeyCode == current.key then
			release()
		end
		return
	end
	local pending = tap
	if pending and matches(pending.input, input) then
		tap = nil
		if not blocked() and not strayed(pending.input, pending.from, input) then
			pending.act()
		end
	end
end

local function step()
	local current = hold
	if not current then
		return
	end
	-- no box for the world boss: it can fill the screen, and the bar would be pushed over the HUD
	local box = if WorldBosses.is(current.id) then nil else Targets.box(current.id)
	local target = owner(current.id).get(current.id)
	if blocked() or not root() or not target or not target.alive then
		StrikeControl.cancel()
		return
	end
	local held = os.clock() - current.started
	current.charge.set(math.clamp(held / Data.BAR_SECONDS, 0, 1))
	if held >= BAR_DELAY then
		TimingBar.update(box, held)
	end
end

-- On a PlayStation controller Roblox's X is the square, and its cross is another button.
local PLAYSTATION: { [string]: string } = { ButtonSquare = "□", ButtonTriangle = "△" }

local function padKey(key: Enum.KeyCode, xbox: string): string
	return PLAYSTATION[UserInputService:GetStringForKeyCode(key)] or xbox
end

local function keyName(): string?
	local preferred = UserInputService.PreferredInput
	if preferred == Enum.PreferredInput.KeyboardAndMouse then
		return "E"
	elseif preferred == Enum.PreferredInput.Gamepad then
		return padKey(Enum.KeyCode.ButtonX, "X")
	end
	return nil
end

local function hintRetire(part: BasePart?)
	local pad = UserInputService.PreferredInput == Enum.PreferredInput.Gamepad
	local catch = if pad and part and not blocked() then Farm.nearest(part.Position, Tune.get("retireReach")) else nil
	Farm.setKey(if catch then catch.id else nil, if catch then padKey(Enum.KeyCode.ButtonY, "Y") else nil)
end

function StrikeControl.start()
	UserInputService.InputBegan:Connect(inputBegan)
	UserInputService.InputChanged:Connect(inputChanged)
	UserInputService.InputEnded:Connect(inputEnded)
	UserInputService.WindowFocusReleased:Connect(StrikeControl.cancel)
	-- one that runs out of battery in the middle of a press would hold it for good
	UserInputService.GamepadDisconnected:Connect(StrikeControl.cancel)
	RunService.RenderStepped:Connect(step)

	task.spawn(function()
		while true do
			task.wait(0.25)
			local part = root()
			local id = if part and not blocked() then Targets.nearest(part.Position, Tune.get("keyReach")) else nil
			local worldId = if part and not id and not blocked() then WorldBosses.near(part.Position) else nil
			local key = keyName()
			Targets.setKey(id, key)
			WorldBosses.setKey(if worldId then key else nil)
			Places.setKey(if id or worldId then nil else key)
			hintRetire(part)
		end
	end)
end

return StrikeControl
