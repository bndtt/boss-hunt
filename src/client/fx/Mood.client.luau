-- The light changes as the player walks from one region into the next. Only on this client, and only colours: fight
-- scenes use exposure and their own colour effect, so the two never fight over a property.
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Tune = require(shared:WaitForChild("Tune"))

type Mood = { ambient: Color3, outdoor: Color3, air: Color3, decay: Color3, haze: number, density: number }
local rgb = Color3.fromRGB
local MOODS: { [string]: Mood } = {
	Forest = { ambient = rgb(118, 104, 130), outdoor = rgb(146, 128, 152), air = rgb(255, 208, 206), decay = rgb(190, 120, 170), haze = 1.4, density = 0.24 },
	Desert = { ambient = rgb(138, 112, 96), outdoor = rgb(164, 138, 118), air = rgb(255, 222, 168), decay = rgb(222, 140, 90), haze = 1.8, density = 0.27 },
	Lava = { ambient = rgb(122, 76, 84), outdoor = rgb(132, 86, 98), air = rgb(255, 142, 96), decay = rgb(132, 36, 44), haze = 2.6, density = 0.34 },
	Heaven = (require(script.Parent:WaitForChild("regions"):WaitForChild("Heaven")) :: any).mood,
}

local now: string? = nil
while true do
	task.wait(0.5)
	local character = Players.LocalPlayer.Character
	local air = Lighting:FindFirstChildOfClass("Atmosphere")
	if character and air then
		local z = character:GetPivot().Position.Z
		local here = "Forest"
		for _, region in Layout.REGIONS do
			if z < region.z then
				here = region.id
			end
		end
		if here ~= now then
			local m = MOODS[here] or MOODS.Forest
			local info = TweenInfo.new(if now then Tune.get("moodSeconds") else 0, Enum.EasingStyle.Sine)
			TweenService:Create(Lighting, info, { Ambient = m.ambient, OutdoorAmbient = m.outdoor }):Play()
			TweenService:Create(air, info, { Color = m.air, Decay = m.decay, Haze = m.haze, Density = m.density }):Play()
			now = here
		end
	end
end
