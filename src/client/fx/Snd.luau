-- Only Roblox's built-in sounds, bent into shape with pitch and echo. Real audio needs an upload, which needs Artemis' OK.
local SoundService = game:GetService("SoundService")
local Snd = {}
local FILE = {
	boom = "rbxasset://sounds/impact_explosion_03.mp3", thump = "rbxasset://sounds/action_jump_land.mp3",
	tick = "rbxasset://sounds/volume_slider.ogg", whoosh = "rbxasset://sounds/action_jump.mp3", rush = "rbxasset://sounds/action_falling.ogg",
}
local group = Instance.new("SoundGroup")
group.Name = "FxSounds"
group.Volume = 0.8
group.Parent = SoundService
local echo = Instance.new("ReverbSoundEffect")
echo.DecayTime, echo.WetLevel, echo.DryLevel = 1.6, -9, 0
echo.Parent = group

function Snd.play(name: string, speed: number?, volume: number?, stopAfter: number?)
	pcall(function()
		local s = Instance.new("Sound")
		s.SoundId = FILE[name]
		s.PlaybackSpeed = speed or 1
		s.Volume = volume or 0.6
		s.SoundGroup = group
		s.Parent = group
		s:Play()
		task.delay(stopAfter or 4, s.Destroy, s)
	end)
end
return Snd
