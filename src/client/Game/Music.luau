--!strict
-- Plays the track that fits where the player is and fades between them. Silent until ASSETS holds uploaded ids.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")

local shared = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout")) :: any
local Tune = require(shared:WaitForChild("Tune")) :: any

local Music = {}

-- Asset ids of the files in assets/audio/music, by the same names. 0 = not uploaded yet.
Music.ASSETS = {
	village = 0,
	road = 0,
	boss = 0,
	world = 0,
	underwater = 0,
	heaven = 0,
} :: { [string]: number }

-- regions with a track of their own; the others share "road"
local REGIONS: { [string]: string } = { Underwater = "underwater", Heaven = "heaven" }
-- what plays instead of a track that has not been uploaded
local INSTEAD: { [string]: string } = { underwater = "road", heaven = "road", world = "boss" }
local FIGHTS = { boss = true, world = true }
local LOOK_EVERY = 0.25

type Track = { sound: Sound, share: number }

local tracks: { [string]: Track } = {}
local group: SoundGroup? = nil
local on = true
local hushed = false
local playing: string? = nil
local hush = 1

-- The track for a spot, uploaded or not.
function Music.at(position: Vector3, worldBossHere: boolean): string
	if worldBossHere and (position - Layout.WORLD_BOSS.Position).Magnitude <= Tune.get("musicWorldDistance") then
		return "world"
	end
	if position.Z > -Layout.PLAZA_RADIUS then
		return "village"
	end
	local here = "road"
	for _, region in Layout.REGIONS do
		local offset = position - Layout.arena(region.id)
		if math.sqrt(offset.X ^ 2 + offset.Z ^ 2) <= Layout.ARENA_RADIUS then
			return "boss"
		end
		if position.Z < region.z then
			here = REGIONS[region.id] or "road"
		end
	end
	return here
end

local function uploaded(name: string?): string?
	while name and (Music.ASSETS[name] or 0) == 0 do
		name = INSTEAD[name]
	end
	return name
end

function Music.available(): boolean
	for _, id in Music.ASSETS do
		if id ~= 0 then
			return true
		end
	end
	return false
end

function Music.isOn(): boolean
	return on
end

function Music.setOn(value: boolean)
	on = value
end

-- Quieter while a soul is opened and its choice is made.
function Music.hush(value: boolean)
	hushed = value
end

local function track(name: string): Track
	local found = tracks[name]
	if found then
		return found
	end
	local sound = Instance.new("Sound")
	sound.Name = name
	sound.SoundId = `rbxassetid://{Music.ASSETS[name]}`
	sound.Looped = true
	sound.Volume = 0
	sound.SoundGroup = group
	sound.Parent = group
	local made = { sound = sound, share = 0 }
	tracks[name] = made
	return made
end

local function toward(value: number, goal: number, step: number): number
	return if value < goal then math.min(goal, value + step) else math.max(goal, value - step)
end

local function step(dt: number)
	local wanted = if on then playing else nil
	local fade = Tune.get(if wanted and FIGHTS[wanted] then "musicFadeFight" else "musicFade")
	hush = toward(hush, if hushed then Tune.get("musicHush") else 1, dt / math.max(Tune.get("musicHushSeconds"), 0.01))
	if wanted then
		track(wanted)
	end
	for name, item in tracks do
		local goal = if name == wanted then 1 else 0
		if goal == 1 and not item.sound.IsPlaying then
			-- a fight starts with its drums; a place goes on where the player left it
			if FIGHTS[name] then
				item.sound.TimePosition = 0
			end
			item.sound:Play()
		end
		item.share = toward(item.share, goal, dt / math.max(fade, 0.01))
		-- the sine keeps two crossing tracks equally loud together
		local volume = math.sin(item.share * math.pi / 2) * hush * Tune.get("musicVolume")
		if math.abs(item.sound.Volume - volume) > 1e-3 or (volume == 0 and item.sound.Volume ~= 0) then
			item.sound.Volume = volume
		end
		if item.share == 0 and item.sound.IsPlaying then
			local at = item.sound.TimePosition
			item.sound:Stop()
			item.sound.TimePosition = at
		end
	end
end

-- worldBossHere: whether a world boss can be fought right now.
function Music.start(worldBossHere: () -> boolean)
	if group or not Music.available() then
		return
	end
	local made = Instance.new("SoundGroup")
	made.Name = "Music"
	made.Parent = SoundService
	group = made
	RunService.Heartbeat:Connect(step)
	task.spawn(function()
		local candidate: string? = nil
		local since = 0
		while true do
			local character = Players.LocalPlayer.Character
			local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if root then
				local name = uploaded(Music.at(root.Position, worldBossHere()))
				if name ~= candidate then
					candidate, since = name, os.clock()
				end
				-- someone who runs to and fro over a border does not flip the music each time
				if playing == nil or os.clock() - since >= Tune.get("musicSettle") then
					playing = candidate
				end
			end
			task.wait(LOOK_EVERY)
		end
	end)
end

return Music
