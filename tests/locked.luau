-- sh tests/locked.sh   Players download no model of a region that is closed, and every model of one that is open.
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
local files, texts = arguments[1], {}
for i = 2, #arguments, 2 do
	texts[arguments[i]] = arguments[i + 1]
end
local failed = 0

local function run(open: number): ({ [string]: boolean }, any)
	for path, text in texts do
		if path == "shared/Config" then
			local changed, n = text:gsub("local OPEN = %d+", `local OPEN = {open}`)
			assert(n == 1, "Config opens its regions differently")
			text = changed
		end
		Roblox.source(path, text)
		Roblox.forget(path)
	end
	local meshes = Roblox.item("client/fx/meshes")
	for name in files:gmatch("([%w_]+)%.luau") do
		Roblox.item(`client/fx/meshes/{name}`)
	end
	local scripts = Roblox.service("StarterPlayer"):FindFirstChild("StarterPlayerScripts")
	if not scripts then
		scripts = Roblox.new("Folder")
		scripts.Name = "StarterPlayerScripts"
		scripts.Parent = Roblox.service("StarterPlayer")
	end
	local client = Roblox.item("client")
	client.Name = "BossHunt"
	client.Parent = scripts
	Roblox.require("server/Locked")
	local left = {}
	for _, file in meshes:GetChildren() do
		left[file.Name] = true
	end
	return left, Roblox.require("shared/Config")
end

local function check(label: string, pass: boolean)
	if not pass then
		failed += 1
		print(`FAIL {label}`)
	end
end

local all = 0
for _ in files:gmatch("[%w_]+%.luau") do
	all += 1
end
local _, built = texts["shared/Config"]:match("\n\tregions = {(.-)\n\t} ::"):gsub('\n\t\t\tid = "', "")
-- most first: what was thrown away does not come back
local before = math.huge
for open = built, 3, -1 do
	local left, config = run(open)
	local palette = Roblox.require("client/fx/Palette")
	local count = 0
	for _ in left do
		count += 1
	end
	check(`{open} open: fewer models than with one more region`, count < before or open == built)
	check("all open: nothing is thrown away", open < built or count == all)
	before = count
	for index, region in config.regions do
		local look = Roblox.require(`client/fx/regions/{region.id}`)
		for _, name in { look.asset, look.gate.asset, region.boss, palette.soul[region.boss].asset, table.unpack(region.species) } do
			check(`{open} open: {name} of {region.id} is there`, left[name] == true)
		end
	end
	for _, region in config.locked do
		check(`{open} open: {region.boss} of {region.id} is gone`, left[region.boss] == nil and left[region.boss .. "_2"] == nil)
	end
	for _, boss in config.world.bosses do
		check(`{open} open: the world boss {boss.id} is there`, left[boss.id] == true and left[palette.soul[boss.id].asset] == true)
	end
	for _, name in { "Landmarks", "Scenery", "VillageScenery", "StarBow", "Soul" } do
		check(`{open} open: {name} is there`, left[name] == true)
	end
end
print(if failed == 0 then "locked: all passed" else `locked: {failed} failed`)
assert(failed == 0)
