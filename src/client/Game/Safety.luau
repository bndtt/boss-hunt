--!strict
-- Puts movement, camera and controls back to how they were at spawn, whatever an effect left behind.
local Players = game:GetService("Players")

local Modal = require(script.Parent.Parent.ui.Modal)

local Safety = {}

local player = Players.LocalPlayer

type Baseline = {
	character: Model,
	humanoid: Humanoid,
	walkSpeed: number,
	jumpPower: number,
	jumpHeight: number,
	autoRotate: boolean,
}

local baseline: Baseline? = nil
local fieldOfView = if workspace.CurrentCamera then workspace.CurrentCamera.FieldOfView else 70

-- Call right after spawn, before any effect has touched the character.
function Safety.watch(character: Model, humanoid: Humanoid)
	baseline = {
		character = character,
		humanoid = humanoid,
		walkSpeed = humanoid.WalkSpeed,
		jumpPower = humanoid.JumpPower,
		jumpHeight = humanoid.JumpHeight,
		autoRotate = humanoid.AutoRotate,
	}
end

local function controls()
	local module = player:WaitForChild("PlayerScripts"):FindFirstChild("PlayerModule")
	if module then
		(require(module :: ModuleScript) :: any):GetControls():Enable()
	end
end

function Safety.restore()
	local saved = baseline
	if saved and saved.character == player.Character and saved.humanoid.Health > 0 then
		local humanoid = saved.humanoid
		humanoid.WalkSpeed = saved.walkSpeed
		humanoid.JumpPower = saved.jumpPower
		humanoid.JumpHeight = saved.jumpHeight
		humanoid.AutoRotate = saved.autoRotate
		local root = saved.character:FindFirstChild("HumanoidRootPart")
		if root then
			(root :: BasePart).Anchored = false
		end
	end

	local camera = workspace.CurrentCamera
	if camera then
		if camera.CameraType == Enum.CameraType.Scriptable then
			camera.CameraType = Enum.CameraType.Custom
		end
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			camera.CameraSubject = humanoid
		end
		camera.FieldOfView = fieldOfView
	end

	pcall(function()
		(require(script.Parent.Parent.fx.Stage) :: any).reset()
	end)
	pcall(controls)
	Modal.apply()
end

return Safety
