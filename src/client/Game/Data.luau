--!strict
-- The one place the client reads the shared modules from.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local shared = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared")

local Data = {}

Data.Config = require(shared:WaitForChild("Config")) :: any
Data.Rules = require(shared:WaitForChild("Rules")) :: any
Data.Layout = require(shared:WaitForChild("Layout")) :: any
Data.Attachments = require(shared:WaitForChild("Attachments")) :: any

-- Length of the timing bar: past this the bar stays full (and the hit counts as a tap).
Data.BAR_SECONDS = 1

function Data.species(id: string): any
	return Data.Rules.species(Data.Config, id)
end

function Data.weapon(id: string): any
	return Data.Rules.weapon(Data.Config, id)
end

return Data
