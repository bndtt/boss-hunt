--!strict
-- Players walk through each other. Spawning, the Home and shrine jumps and the world boss's card put everybody on the
-- very same spot, where Roblox would push the bodies apart, and nobody should block a gate or shove someone in a fight.
local PhysicsService = game:GetService("PhysicsService")
local Players = game:GetService("Players")

local GROUP = "BossHuntPlayers"

PhysicsService:RegisterCollisionGroup(GROUP)
PhysicsService:CollisionGroupSetCollidable(GROUP, GROUP, false)

local function include(object: Instance)
	if object:IsA("BasePart") then
		object.CollisionGroup = GROUP
	end
end

local function characterAdded(character: Model)
	-- clothes and other accessories arrive after the body
	character.DescendantAdded:Connect(include)
	for _, object in character:GetDescendants() do
		include(object)
	end
end

local function playerAdded(player: Player)
	player.CharacterAdded:Connect(characterAdded)
	if player.Character then
		characterAdded(player.Character)
	end
end

Players.PlayerAdded:Connect(playerAdded)
for _, player in Players:GetPlayers() do
	playerAdded(player)
end
