-- Poses a player's own avatar from code. Angles are degrees around the joint's x, y, z.
local RunService = game:GetService("RunService")
local Clock = require(script.Parent.Clock)
local Weapons = require(script.Parent.Weapons)

local Rig = {}
Rig.__index = Rig

local NAMES = { "Root", "Waist", "Neck", "RightShoulder", "RightElbow", "RightWrist", "LeftShoulder", "LeftElbow", "LeftWrist", "RightHip", "RightKnee", "RightAnkle", "LeftHip", "LeftKnee", "LeftAnkle" }

-- HipHeight leaves the legs out on R6
local R6_LEGS = 2

export type Pose = { [string]: { number } }

function Rig.new(character: Model)
	local self = setmetatable({ character = character, joints = {}, now = {}, from = {}, goal = {}, t0 = 0, dur = 0, ease = Clock.Ease.out, weight = 1 }, Rig)
	local known = {}
	for _, n in NAMES do
		known[n] = true
		self.now[n] = CFrame.identity
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	-- R6 shares only the name "Neck", and that joint's axes are turned, so an old avatar plays its scenes unposed
	local r6 = humanoid ~= nil and humanoid.RigType == Enum.HumanoidRigType.R6
	for _, d in character:GetDescendants() do
		if not r6 and (d:IsA("Motor6D") or d:IsA("AnimationConstraint")) and known[d.Name] then
			self.joints[d.Name] = d
		end
	end
	local animator = humanoid and humanoid:FindFirstChildOfClass("Animator")
	if animator then
		for _, track in animator:GetPlayingAnimationTracks() do
			track:Stop(0.05)
		end
	end
	self.root = character:FindFirstChild("HumanoidRootPart")
	local weapon = Weapons.held(character)
	if weapon then
		weapon.posed = true
	end
	self.hip = if humanoid and self.root then humanoid.HipHeight + self.root.Size.Y / 2 + (if r6 then R6_LEGS else 0) else 3
	self.wasAnchored = self.root.Anchored
	self.root.Anchored = true
	-- After the Animator has written its own values for this frame, so ours win.
	self.link = RunService.PreSimulation:Connect(function()
		self:step()
	end)
	return self
end

local function toCFrame(v: { number }): CFrame
	return CFrame.new(v[4] or 0, v[5] or 0, v[6] or 0) * CFrame.fromOrientation(math.rad(v[1]), math.rad(v[2] or 0), math.rad(v[3] or 0))
end

function Rig:step()
	local a = if self.dur <= 0 then 1 else math.clamp((Clock.t - self.t0) / self.dur, 0, 1)
	local k = self.ease(a)
	for name, joint in self.joints do
		local goal = self.goal[name] or CFrame.identity
		local from = self.from[name] or CFrame.identity
		local v = from:Lerp(goal, k)
		self.now[name] = v
		joint.Transform = if self.weight >= 1 then v else joint.Transform:Lerp(v, self.weight)
	end
end

-- Moves to a pose over `seconds`; joints left out go back to rest.
function Rig:pose(pose: Pose, seconds: number?, ease: ((number) -> number)?)
	self:step()
	for _, n in NAMES do
		self.from[n] = self.now[n]
		self.goal[n] = if pose[n] then toCFrame(pose[n]) else CFrame.identity
	end
	self.t0, self.dur, self.ease = Clock.t, seconds or 0, ease or Clock.Ease.out
end

-- Feet at `cf`, facing its look direction.
function Rig:place(cf: CFrame)
	self.feet = cf
	self.root.CFrame = cf * CFrame.new(0, self.hip, 0)
end

function Rig:show(visible: boolean)
	for _, d in self.character:GetDescendants() do
		if d:IsA("BasePart") or d:IsA("Decal") then
			(d :: any).LocalTransparencyModifier = if visible then 0 else 1
		end
	end
end

function Rig:release()
	local weapon = Weapons.held(self.character)
	if weapon then
		weapon.posed = false
	end
	self:show(true)
	self:pose({}, 0.18)
	local root, anchored = self.root, self.wasAnchored
	task.delay(0.2, function()
		self.link:Disconnect()
		for _, joint in self.joints do
			joint.Transform = CFrame.identity
		end
		if root.Parent then
			root.AssemblyLinearVelocity = Vector3.zero
			root.Anchored = anchored
		end
	end)
end

return Rig
