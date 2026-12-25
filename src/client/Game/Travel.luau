--!strict
-- The Home and shrine jumps. The character belongs to this client, so it is simply moved here.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Data = require(script.Parent.Data)
local Flow = require(script.Parent.Flow)
local Fx = require(script.Parent.Fx)
local StrikeControl = require(script.Parent.StrikeControl)
local Modal = require(script.Parent.Parent.ui.Modal)
local Kit = require(script.Parent.Parent.ui.Kit)
local Screen = require(script.Parent.Parent.ui.Screen)
local Sfx = require(script.Parent.Parent.ui.Sfx)
local Theme = require(script.Parent.Parent.ui.Theme)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Travel = {}

local player = Players.LocalPlayer
local waiting = false

-- Hides the view while a far region is still being loaded. Returns the function that brings it back.
local function cover(): () -> ()
	local gui = Screen.gui("Travel", 90)
	gui.ScreenInsets = Enum.ScreenInsets.None
	local sheet: Frame = Kit.new("Frame", {
		Size = UDim2.fromScale(1, 1),
		BackgroundColor3 = Theme.ink,
		BackgroundTransparency = 1,
		BorderSizePixel = 0,
	}, gui)
	local seconds = Tune.get("travelFade")
	TweenService:Create(sheet, TweenInfo.new(seconds), { BackgroundTransparency = 0 }):Play()
	task.wait(seconds)
	return function()
		local tween = TweenService:Create(sheet, TweenInfo.new(seconds), { BackgroundTransparency = 1 })
		tween.Completed:Once(function()
			gui:Destroy()
		end)
		tween:Play()
	end
end

local function free(): boolean
	return not (Flow.isBusy() or StrikeControl.isHolding() or Modal.isOpen())
end

-- rise tilts the view up, in studs of camera height lost; without it the camera looks down over the shoulder.
local function jump(destination: CFrame, rise: number?)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not character or not humanoid or humanoid.Health <= 0 or not root then
		return
	end
	if not free() then
		Sfx.play("deny")
		return
	end
	-- the button that was pressed for this would keep the stick from walking and A from jumping
	Modal.focus(nil)
	humanoid.Sit = false
	character:PivotTo(destination)
	root.AssemblyLinearVelocity = Vector3.zero

	-- the default camera keeps whatever direction it is given, so turn it the way the character faces
	local camera = workspace.CurrentCamera
	if camera then
		local focus = destination.Position + Vector3.new(0, 1.5, 0)
		local back = Tune.get("travelCameraDistance")
		camera.CFrame = CFrame.lookAt(focus - destination.LookVector * back + Vector3.new(0, if rise then -rise else back * 0.45, 0), focus)
	end
	Sfx.play("appear", 1, "travel")
end

function Travel.home()
	jump(Data.Layout.SPAWN)
end

-- In front of the gate, looking through it.
function Travel.gate(regionId: string)
	local gate = Data.Layout.gate(regionId)
	local at = gate.Position + gate.LookVector * Tune.get("shrineStandOff") + Vector3.new(0, 4, 0)
	local destination = CFrame.lookAt(at, at - gate.LookVector)
	if Fx.regionReady(regionId) or not free() then
		jump(destination)
		return
	end
	if waiting then
		return
	end
	waiting = true
	local character = player.Character
	local uncover = cover()
	Fx.regionVisit(regionId, Tune.get("regionTravelWait"))
	-- they may have died meanwhile and stand in the village again
	if player.Character == character then
		jump(destination)
	end
	uncover()
	waiting = false
end

-- At the feet of the world boss, looking up at it.
function Travel.worldBoss()
	local boss = Data.Layout.WORLD_BOSS
	local at = boss.Position + boss.LookVector * Tune.get("worldStandOff") + Vector3.new(0, 4, 0)
	jump(CFrame.lookAt(at, at - boss.LookVector), Tune.get("worldLookUp"))
end

return Travel
