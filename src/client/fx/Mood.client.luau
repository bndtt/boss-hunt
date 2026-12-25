-- The light changes as the player walks from one region into the next. Only on this client, and never exposure: fight
-- scenes use that and their own colour effect, so the two never fight over a property.
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Tune = require(shared:WaitForChild("Tune"))
local RegionLook = require(script.Parent:WaitForChild("RegionLook"))

local WHITE = "rbxasset://textures/sky/white.png" -- comes with Roblox itself
local function setSky(kind: string?)
	local old = Lighting:FindFirstChild("RegionSky")
	if old then
		old:Destroy()
	end
	if kind then
		local sky = Instance.new("Sky")
		sky.Name = "RegionSky"
		if kind == "paper" then
			sky.SkyboxBk, sky.SkyboxDn, sky.SkyboxFt = WHITE, WHITE, WHITE
			sky.SkyboxLf, sky.SkyboxRt, sky.SkyboxUp = WHITE, WHITE, WHITE
			sky.CelestialBodiesShown = false
		end
		sky.Parent = Lighting
	end
end

local now: string? = nil
local day = { clock = Lighting.ClockTime, brightness = Lighting.Brightness }
while true do
	task.wait(0.5)
	local character = Players.LocalPlayer.Character
	local air = Lighting:FindFirstChildOfClass("Atmosphere")
	if character and air then
		local z = character:GetPivot().Position.Z
		local here = Layout.REGIONS[1].id
		for _, region in Layout.REGIONS do
			if z < region.z then
				here = region.id
			end
		end
		local look = RegionLook.of(here)
		if here ~= now and look then
			local m = look.mood
			setSky(m.sky)
			local info = TweenInfo.new(if now then Tune.get("moodSeconds") else 0, Enum.EasingStyle.Sine)
			TweenService:Create(Lighting, info, { Ambient = m.ambient, OutdoorAmbient = m.outdoor, ClockTime = m.clock or day.clock, Brightness = m.brightness or day.brightness }):Play()
			TweenService:Create(air, info, { Color = m.air, Decay = m.decay, Haze = m.haze, Density = m.density }):Play()
			now = here
		end
	end
end
