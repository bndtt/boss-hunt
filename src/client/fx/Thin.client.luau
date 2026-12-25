-- Hides scenery that is too small in the picture to be missed, on devices that ask for it (dev settings, "Power saving").
-- It only makes parts invisible, so whoever placed them can still move or destroy them at any time.
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local root = workspace:WaitForChild("Scenery")

local PER_FRAME = 250
-- a hidden part comes back a little nearer than where it went, or it would flicker at the border
local BACK = 0.85

local hidden: { [BasePart]: boolean } = {}

while true do
	local parts, done = root:GetDescendants(), 0
	local least = Tune.get("powerScenery") / 1000
	if least <= 0 and next(hidden) == nil then
		task.wait(2)
		continue
	end
	for part in hidden do
		if not part.Parent then
			hidden[part] = nil
		end
	end
	for _, part in parts do
		if part:IsA("BasePart") and part.Transparency < 1 then
			local away = (part.Position - workspace.CurrentCamera.CFrame.Position).Magnitude
			local share = part.Size.Magnitude / 2 / math.max(1, away)
			local hide = share < (if hidden[part] then least / BACK else least)
			if hide ~= (hidden[part] == true) then
				hidden[part] = hide or nil
				part.LocalTransparencyModifier = if hide then 1 else 0
			end
		end
		done += 1
		if done % PER_FRAME == 0 then
			task.wait()
		end
	end
	task.wait(0.5)
end
