--!strict
-- Models of regions that are not open yet stay on the server: otherwise every player would download them for nothing.
-- What an open region or a world boss also uses stays. Runs once, when the server starts.
local modules = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Config = require(modules:WaitForChild("Config")) :: any
local fx = game:GetService("StarterPlayer"):WaitForChild("StarterPlayerScripts"):WaitForChild("BossHunt"):WaitForChild("fx")
local Palette = require(fx:WaitForChild("Palette")) :: any
local meshes = fx:WaitForChild("meshes")

type Region = { id: string, species: { string }, boss: string }

local function creature(names: { [string]: boolean }, id: string)
	names[id] = true
	local soul = Palette.soul[id]
	if soul then
		names[soul.asset] = true
	end
end

-- The mesh files a region needs, by name.
local function models(list: { Region }): { [string]: boolean }
	local names: { [string]: boolean } = {}
	for _, region in list do
		for _, id in region.species do
			creature(names, id)
		end
		creature(names, region.boss)
		local file = fx.regions:FindFirstChild(region.id)
		if file then
			local look = (require :: any)(file)
			names[look.asset], names[look.gate.asset] = true, true
		end
	end
	return names
end

local keep, drop = models(Config.regions), models(Config.locked)
for _, boss in Config.world.bosses do
	creature(keep, boss.id)
end
for _, file in meshes:GetChildren() do
	-- a large model is split: Name, Name_2, Name_3
	local name = file.Name:gsub("_%d+$", "")
	if drop[name] and not keep[name] then
		file:Destroy()
	end
end
