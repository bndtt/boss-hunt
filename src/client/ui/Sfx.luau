--!strict
local SoundService = game:GetService("SoundService")
local OwnSound = require(script.Parent.Parent.fx.OwnSound)

local Sfx = {}

type Spec = { file: string, speed: number, volume: number }

-- Only files that current Roblox installs still ship in content/sounds.
local SPECS: { [string]: Spec } = {
	click = { file = "volume_slider.ogg", speed = 1, volume = 0.6 },
	press = { file = "volume_slider.ogg", speed = 0.75, volume = 0.5 },
	deny = { file = "volume_slider.ogg", speed = 0.45, volume = 0.8 },
	good = { file = "volume_slider.ogg", speed = 1.35, volume = 0.6 },
	perfect = { file = "volume_slider.ogg", speed = 1.9, volume = 0.8 },
	coin = { file = "volume_slider.ogg", speed = 2.4, volume = 0.2 },
	buy = { file = "volume_slider.ogg", speed = 1.6, volume = 0.8 },
	impact = { file = "impact_explosion_03.mp3", speed = 0.9, volume = 0.7 },
	absorb = { file = "action_jump.mp3", speed = 0.7, volume = 0.8 },
	tick = { file = "volume_slider.ogg", speed = 1.1, volume = 0.45 },
	appear = { file = "action_jump_land.mp3", speed = 1.5, volume = 0.3 },
}

-- Which of our own sounds each one becomes once it is uploaded, unless the caller names another.
local OWN: { [string]: string } = {
	click = "click", press = "press", deny = "deny", good = "bar_good", perfect = "bar_perfect", coin = "coin", buy = "buy",
	absorb = "absorb_done", tick = "tick", appear = "appear",
}

local sounds: { [string]: Sound } = {}

-- speed multiplies the sound's own. `moment` names our own sound for this place, which then plays at its own pitch.
-- `covered`: that sound is already played elsewhere, so once it is uploaded nothing plays here.
function Sfx.play(name: string, speed: number?, moment: string?, covered: boolean?)
	local own = moment or OWN[name]
	if OwnSound.has(own) then
		if not covered then
			OwnSound.play(own, if moment then 1 else speed)
		end
		return
	end
	local spec = SPECS[name]
	if not spec then
		return
	end
	pcall(function()
		local sound = sounds[name]
		if not sound then
			sound = Instance.new("Sound")
			sound.Name = `BossHunt_{name}`
			sound.SoundId = `rbxasset://sounds/{spec.file}`
			sound.Parent = SoundService
			sounds[name] = sound
		end
		sound.Volume = spec.volume * OwnSound.volume(own)
		sound.PlaybackSpeed = spec.speed * (speed or 1)
		SoundService:PlayLocalSound(sound)
	end)
end

return Sfx
