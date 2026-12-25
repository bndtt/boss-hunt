--!strict
-- Tells a player when the server has not been able to save their farm for a while, and when it can again. Never seen
-- while saves are only kept in memory. Roblox draws the message itself, so it fits every screen.
local Players = game:GetService("Players")
local StarterGui = game:GetService("StarterGui")

local player = Players.LocalPlayer
local SHOWN_FOR = 15
local TRIES = 5

local function tell(title: string, text: string)
	for _ = 1, TRIES do
		-- errors until Roblox's own menus have loaded
		local ok = pcall(function()
			StarterGui:SetCore("SendNotification", { Title = title, Text = text, Duration = SHOWN_FOR })
		end)
		if ok then
			return
		end
		task.wait(1)
	end
end

local function update()
	if player:GetAttribute("SaveTrouble") then
		tell("Saving has trouble", "Stay in the game: we keep trying.")
	else
		tell("Saved", "Your farm is safe again.")
	end
end

player:GetAttributeChangedSignal("SaveTrouble"):Connect(update)
if player:GetAttribute("SaveTrouble") then
	update()
end
