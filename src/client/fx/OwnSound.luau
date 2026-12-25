--!strict
-- Plays our own sound for a moment, if it has been uploaded (shared/SoundBank). Every function answers nil when there is
-- none, and the caller then plays what the game used before.
local ContentProvider = game:GetService("ContentProvider")
local SoundService = game:GetService("SoundService")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local SoundBank = require(shared:WaitForChild("SoundBank")) :: any
local Tune = require(shared:WaitForChild("Tune")) :: any

local OwnSound = {}

local LONGEST = 5
local DIAL: { [string]: string } = { strikes = "soundStrikes", soul = "soundSoul", menu = "soundMenu", world = "soundWorld" }

local groupOf: { [string]: string } = {}
local uploaded: { Instance } = {}

-- No reverb here: the files bring their own.
local holder = Instance.new("SoundGroup")
holder.Name = "OwnSounds"
holder.Parent = SoundService

for group, moments in SoundBank.ids do
	for moment, id in moments do
		groupOf[moment] = group
		if id ~= 0 then
			local sound = Instance.new("Sound")
			sound.Name = moment
			sound.SoundId = `rbxassetid://{id}`
			sound.SoundGroup = holder
			table.insert(uploaded, sound)
		end
	end
end
if #uploaded > 0 then
	-- or the first strike of the game would be silent
	task.spawn(pcall, ContentProvider.PreloadAsync, ContentProvider, uploaded)
end

function OwnSound.volume(moment: string?): number
	local dial = DIAL[groupOf[moment or ""] or ""]
	return Tune.get("soundVolume") * (if dial then Tune.get(dial) else 1)
end

function OwnSound.has(moment: string?): boolean
	local group = groupOf[moment or ""]
	return group ~= nil and SoundBank.ids[group][moment :: string] ~= 0
end

function OwnSound.play(moment: string?, pitch: number?, volume: number?): Sound?
	if not OwnSound.has(moment) then
		return nil
	end
	local ok, sound = pcall(function(): Sound
		local s = Instance.new("Sound")
		s.Name = moment :: string
		s.SoundId = `rbxassetid://{SoundBank.ids[groupOf[moment :: string]][moment]}`
		local vary = Tune.get("soundVary")
		s.PlaybackSpeed = (pitch or 1) * Tune.get("soundPitch") * (1 + vary * (2 * math.random() - 1))
		s.Volume = Tune.get("soundOwn") * OwnSound.volume(moment) * (volume or 1)
		s.SoundGroup = holder
		s.Parent = holder
		s:Play()
		task.delay(LONGEST / math.min(1, s.PlaybackSpeed), s.Destroy, s)
		return s
	end)
	return if ok then sound else nil
end

-- part is "windup", "swing" or "impact".
function OwnSound.name(weapon: string, part: string): string?
	local prefix = SoundBank.weapon[weapon]
	return if prefix then `{prefix}_{part}` else nil
end

-- The killing frame: the weapon's own hit, and on top of it how good the timing was.
function OwnSound.hit(weapon: string, quality: string): boolean
	local hit = OwnSound.play(OwnSound.name(weapon, "impact"))
	if hit then
		OwnSound.play(if quality == "perfect" then "hit_perfect" elseif quality == "good" then "hit_good" else nil)
	end
	return hit ~= nil
end

-- A foot comes down. Quieter with distance, and never more than one in a short while, or a full farm would rattle.
local lastStep = -math.huge
function OwnSound.step(position: Vector3, height: number)
	local moment = if height >= 30 then "step_giant" elseif height >= 12 then "step_big" else "step_small"
	local camera = workspace.CurrentCamera
	if not camera or not OwnSound.has(moment) or os.clock() - lastStep < Tune.get("stepGap") then
		return
	end
	local range = Tune.get("stepRange") * (if height >= 30 then 2 else 1)
	local near = 1 - (camera.CFrame.Position - position).Magnitude / range
	if near > 0 then
		lastStep = os.clock()
		OwnSound.play(moment, nil, near ^ 2)
	end
end

return OwnSound
