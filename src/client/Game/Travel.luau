--!strict
-- The Home and shrine jumps. The character belongs to this client, so it is simply moved here.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local Flow = require(script.Parent.Flow)
local StrikeControl = require(script.Parent.StrikeControl)
local Modal = require(script.Parent.Parent.ui.Modal)
local Sfx = require(script.Parent.Parent.ui.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Travel = {}

local player = Players.LocalPlayer

-- rise tilts the view up, in studs of camera height lost; without it the camera looks down over the shoulder.
local function jump(destination: CFrame, rise: number?)
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not character or not humanoid or humanoid.Health <= 0 or not root then
		return
	end
	if Flow.isBusy() or StrikeControl.isHolding() or Modal.isOpen() then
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
	Sfx.play("appear")
end

function Travel.home()
	jump(Data.Layout.SPAWN)
end

-- In front of the gate, looking through it.
function Travel.gate(regionId: string)
	local gate = Data.Layout.gate(regionId)
	local at = gate.Position + gate.LookVector * Tune.get("shrineStandOff") + Vector3.new(0, 4, 0)
	jump(CFrame.lookAt(at, at - gate.LookVector))
end

-- At the feet of the world boss, looking up at it.
function Travel.worldBoss()
	local boss = Data.Layout.WORLD_BOSS
	local at = boss.Position + boss.LookVector * Tune.get("worldStandOff") + Vector3.new(0, 4, 0)
	jump(CFrame.lookAt(at, at - boss.LookVector), Tune.get("worldLookUp"))
end

return Travel
