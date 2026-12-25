--!strict
-- The dev menu's server side: who may use it, and every change to a Config number.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local root = ReplicatedStorage:WaitForChild("BossHunt")
local modules = root:WaitForChild("Shared")
local Config = require(modules:WaitForChild("Config")) :: any
local DevSpecs = require(modules:WaitForChild("DevSpecs")) :: any
local WorldBoss = require(script.Parent.WorldBoss)

-- listed before anything can write, so the defaults are the files' own numbers
local byPath = DevSpecs.index(DevSpecs.list(Config))

local live = Instance.new("Folder")
live.Name = "LiveConfig"
live.Parent = root

local function mayUse(player: Player): boolean
	return RunService:IsStudio()
		or (game.CreatorType == Enum.CreatorType.User and player.UserId == game.CreatorId)
end

local function mark(player: Player)
	if mayUse(player) then
		player:SetAttribute("Dev", true)
	end
end

local remote = root:WaitForChild("Net"):WaitForChild("Dev") :: RemoteFunction

remote.OnServerInvoke = function(player: Player, path: unknown, value: unknown)
	if not mayUse(player) then
		return false, "bad"
	end
	-- calls the world boss now; value is how long the bell rings first, nil for the usual time
	if path == "world.now" and RunService:IsStudio() then
		local machine = WorldBoss.live
		local seconds = if type(value) == "number" and value >= 0 and value <= 60 then value else nil
		if not machine or not WorldBoss.ring(machine, seconds) then
			return false, "busy"
		end
		return true, nil
	end
	local ok, reason, written = DevSpecs.apply(Config, byPath, path, value)
	if ok then
		local spec = byPath[path :: string]
		live:SetAttribute(DevSpecs.attribute(spec.path), if written ~= spec.default then written else nil)
	end
	return ok, reason
end

Players.PlayerAdded:Connect(mark)
for _, player in Players:GetPlayers() do
	mark(player)
end
