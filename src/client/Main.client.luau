--!strict
local Players = game:GetService("Players")

local client = script.Parent
local gameFolder = client:WaitForChild("Game")
local ui = client:WaitForChild("ui")

local Net = require(gameFolder.Net)
local Store = require(gameFolder.Store)
local Fx = require(gameFolder.Fx)
local Safety = require(gameFolder.Safety)
local Targets = require(gameFolder.Targets)
local Farm = require(gameFolder.Farm)
local Flow = require(gameFolder.Flow)
local Neighbours = require(gameFolder.Neighbours)
local OthersWeapons = require(gameFolder.OthersWeapons)
local StrikeControl = require(gameFolder.StrikeControl)
local RareSpawns = require(gameFolder.RareSpawns)
local WorldBosses = require(gameFolder.WorldBosses)
local Travel = require(gameFolder.Travel)
local Places = require(gameFolder.Places)
local Board = require(gameFolder.Board)
local Guide = require(gameFolder.Guide)
local LiveConfig = require(gameFolder.LiveConfig)
local Music = require(gameFolder.Music)
local Hud = require(ui.Hud)
local Shop = require(ui.Shop)
local Stats = require(ui.Stats)
local Book = require(ui.Book)
local Daily = require(ui.Daily)
local RetireCard = require(ui.RetireCard)
local Reward = require(ui.Reward)
local WelcomeBack = require(ui.WelcomeBack)
local DevMenu = require(ui.DevMenu)
local Art = require(ui.Art)

local player = Players.LocalPlayer

local equippedOn: Model? = nil
local equippedWeapon: string? = nil

local function equip()
	local character = player.Character
	local state = Store.get()
	if Flow.isBusy() or not state or not character or not character:FindFirstChild("HumanoidRootPart") then
		return
	end
	if character ~= equippedOn or state.weapon ~= equippedWeapon then
		equippedOn, equippedWeapon = character, state.weapon
		Fx.equip(character, state.weapon)
	end
end

local function interrupt()
	StrikeControl.cancel()
	Flow.abort()
	Shop.close()
	Stats.close()
	Book.close()
	Daily.close()
	RetireCard.close()
	Reward.close()
	WelcomeBack.close()
end

local function characterAdded(character: Model)
	local humanoid = character:WaitForChild("Humanoid", 10) :: Humanoid?
	character:WaitForChild("HumanoidRootPart", 10)
	if not humanoid or player.Character ~= character then
		return
	end
	Safety.watch(character, humanoid)
	humanoid.Died:Once(interrupt)
	equip()
	if Store.get() then
		-- an interrupted show may have left the gates behind
		Fx.gates(Store.get())
	end
	task.delay(1, Flow.checkPending)
end

player.CharacterAdded:Connect(characterAdded)
player.CharacterRemoving:Connect(interrupt)
if player.Character then
	task.spawn(characterAdded, player.Character)
end

Fx.preload()
Art.preload()
Hud.start()
Targets.start()
Farm.start()
Neighbours.start()
OthersWeapons.start()
StrikeControl.start()
Flow.setHolding(StrikeControl.isHolding)
StrikeControl.onRelease(Guide.struck)
Places.start()
Board.start()
Guide.start()
RareSpawns.start()
WorldBosses.onTravel(Travel.worldBoss)
WorldBosses.start()
Music.start(WorldBosses.isStanding)
LiveConfig.start()
DevMenu.start()
Hud.onTravel(function(regionId: string?)
	if regionId then
		Travel.gate(regionId)
	else
		Travel.home()
	end
end)
Flow.onFinished(function()
	equip()
	-- held back during the show, so that a gate swings open where it can be seen
	Fx.gates(Store.get())
end)

-- Nothing is going on that a card would cover, and no soul is about to ask for a choice.
local function isFree(): boolean
	local state = Store.get()
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	return state ~= nil
		and not state.pending
		and not Flow.isBusy()
		and not StrikeControl.isHolding()
		and humanoid ~= nil
		and humanoid.Health > 0
end

local function apply(state: any)
	Hud.update(state)
	Shop.refresh(state)
	Stats.refresh(state)
	Book.refresh(state)
	Daily.refresh(state)
	Targets.refresh(state)
	-- on its own: it waits for models, and by then this State is an old one that must not decide anything below
	task.spawn(Farm.sync, state)
	if not Flow.isBusy() then
		Fx.gates(state)
	end
	Flow.dropStale(state)
	equip()
	task.defer(Flow.checkPending)
	WelcomeBack.offer(state.away, isFree)
end

Store.changed(apply)
if Store.get() then
	apply(Store.get())
end

while not Net.refresh() do
	task.wait(1)
end
