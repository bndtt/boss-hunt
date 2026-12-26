-- sh tests/music.sh
-- Which track plays where, and that every fade ends with one track or silence.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local Vector3 = Roblox.Vector3
local Music = Roblox.require("client/Game/Music")
local Layout = Roblox.require("shared/Layout")
local Tune = Roblox.require("shared/Tune")

local passed, failed = 0, 0
local function test(name: string, body: () -> ())
	local ok, problem = pcall(body)
	if ok and #Roblox.errors > 0 then
		ok, problem = false, table.remove(Roblox.errors)
	end
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {name}: {problem}`)
	end
end
local function equal(actual: any, expected: any, label: string?)
	if actual ~= expected then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

local character, root = Roblox.new("Model"), Roblox.new("Part")
root.Name, root.Parent = "HumanoidRootPart", character
local function stand(at: any)
	root.Position = at
end
local worldBoss = false
local function sounds(): { [string]: number }
	local heard = {}
	local group = Roblox.sound:FindFirstChild("Music")
	for _, sound in if group then group:GetChildren() else {} do
		if sound.IsPlaying then
			heard[sound.Name] = sound.Volume
		end
	end
	return heard
end
local function only(name: string?)
	for other, volume in sounds() do
		if other ~= name then
			error(`{other} still plays at {volume}, wanted {name}`, 2)
		end
	end
	if name and not sounds()[name] then
		error(`{name} does not play`, 2)
	end
end

local PLAZA, FARM = Vector3.new(0, 4, 12), Layout.plot(3).Position
local ARENA = Layout.arena("Forest")
local STEP = Layout.step("Desert", 2)
local GIANT = Layout.WORLD_BOSS.Position - Vector3.new(0, 0, 50)

test("every place has its track", function()
	equal(Music.at(PLAZA, false), "village")
	equal(Music.at(FARM, false), "village")
	equal(Music.at(STEP, false), "road")
	for _, region in Layout.REGIONS do
		equal(Music.at(Layout.arena(region.id), false), "boss", region.id)
		equal(Music.at(Layout.step(region.id, 5), false), ({ Underwater = "underwater", Heaven = "heaven" })[region.id] or "road", region.id)
	end
	equal(Music.at(GIANT, true), "world")
	equal(Music.at(GIANT, false), "village")
	equal(Music.at(PLAZA, true), "village", "the plaza is far from the world boss")
end)

test("without ids nothing is made", function()
	equal(Music.available(), false)
	Music.start(function() return false end)
	Roblox.run(1)
	equal(Roblox.sound:FindFirstChild("Music"), nil)
end)

test("the tracks follow the player", function()
	Music.ASSETS.village, Music.ASSETS.road, Music.ASSETS.boss = 1, 2, 3
	Roblox.player.Character = character
	stand(PLAZA)
	Music.start(function() return worldBoss end)
	Roblox.run(5)
	only("village")
	assert(math.abs(sounds().village - Tune.get("musicVolume")) < 0.01, "full loudness")
	stand(STEP)
	Roblox.run(5)
	only("road")
	stand(ARENA)
	Roblox.run(2)
	assert(sounds().boss > 0.3, "a fight fades in fast")
	Roblox.run(3)
	only("boss")
end)

test("a quick step over a border changes nothing", function()
	stand(STEP)
	Roblox.run(0.4)
	stand(ARENA)
	Roblox.run(1)
	only("boss")
end)

test("a missing track has a stand-in", function()
	worldBoss = true
	stand(GIANT)
	Roblox.run(5)
	only("boss")
	worldBoss = false
	Roblox.run(5)
	only("village")
end)

test("a soul makes it quieter and gives it back", function()
	Music.hush(true)
	Roblox.run(3)
	assert(math.abs(sounds().village - Tune.get("musicVolume") * Tune.get("musicHush")) < 0.01, "quiet")
	Music.hush(false)
	Roblox.run(3)
	assert(math.abs(sounds().village - Tune.get("musicVolume")) < 0.01, "back")
end)

test("the switch silences it and brings it back", function()
	Music.setOn(false)
	Roblox.run(5)
	only(nil)
	stand(STEP)
	Roblox.run(3)
	only(nil)
	Music.setOn(true)
	Roblox.run(5)
	only("road")
end)

test("a changed mind in the middle of a fade", function()
	for _ = 1, 6 do
		stand(ARENA)
		Roblox.run(1.3)
		stand(PLAZA)
		Roblox.run(1.1)
	end
	Roblox.run(5)
	only("village")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("tests failed")
end
