--!strict
-- The weapons in the other players' hands. The server names each one in the player's attribute Weapon; models are drawn
-- by every client for itself, so without this the others would walk around empty-handed.
local Players = game:GetService("Players")

local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)

local OthersWeapons = {}

-- A new body or a new weapon is seen within this time. No event tells when a body has its hands.
local EVERY = 0.5

local player = Players.LocalPlayer

type Shown = { character: Model, weapon: string }
local shown: { [Player]: Shown } = {}

local function update()
	for _, other in Players:GetPlayers() do
		local character, weapon = other.Character, other:GetAttribute("Weapon")
		if other == player or not character or type(weapon) ~= "string" then
			continue
		end
		local before = shown[other]
		local changed = not before or before.character ~= character or before.weapon ~= weapon
		if changed and (character:FindFirstChild("RightHand") or character:FindFirstChild("Right Arm")) then
			shown[other] = { character = character, weapon = weapon }
			Fx.equip(character, weapon)
		end
	end
end

function OthersWeapons.start()
	Players.PlayerRemoving:Connect(function(other)
		shown[other] = nil
	end)
	task.spawn(function()
		while true do
			task.wait(EVERY)
			-- a weapon popping up would be seen in a show
			if not Flow.isBusy() then
				update()
			end
		end
	end)
end

return OthersWeapons
