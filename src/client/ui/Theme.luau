--!strict
local RunService = game:GetService("RunService")

local Theme = {}

Theme.ink = Color3.fromRGB(16, 14, 26)
Theme.panel = Color3.fromRGB(34, 30, 54)
Theme.dim = Color3.fromRGB(92, 86, 120)
Theme.accent = Color3.fromRGB(32, 228, 196)
Theme.gold = Color3.fromRGB(255, 200, 56)
Theme.red = Color3.fromRGB(255, 76, 96)
Theme.green = Color3.fromRGB(92, 232, 118)
Theme.white = Color3.fromRGB(246, 247, 255)

Theme.font = Font.new("rbxasset://fonts/families/GothamSSm.json", Enum.FontWeight.Heavy)

Theme.rarity = {
	Color3.fromRGB(214, 222, 236), -- Normal
	Color3.fromRGB(86, 220, 104), -- Uncommon
	Color3.fromRGB(64, 148, 255), -- Rare
	Color3.fromRGB(172, 96, 255), -- Epic
	Color3.fromRGB(255, 196, 48), -- Legendary
	Color3.fromRGB(236, 40, 78), -- Mythical
	Color3.fromRGB(96, 238, 255), -- Celestial (start of the shift)
} :: { Color3 }

local CELESTIAL = 7
local celestialCycle = {
	Color3.fromRGB(96, 238, 255),
	Color3.fromRGB(255, 255, 255),
	Color3.fromRGB(255, 128, 222),
}

local shifting: { [Instance]: string } = {}
local shiftConnection: RBXScriptConnection? = nil

local function cycleColor(): Color3
	local phase = (os.clock() * 0.9) % #celestialCycle
	local index = math.floor(phase)
	local from = celestialCycle[index + 1]
	local to = celestialCycle[(index + 1) % #celestialCycle + 1]
	return from:Lerp(to, phase - index)
end

local function step()
	if next(shifting) == nil then
		local connection = shiftConnection
		shiftConnection = nil
		if connection then
			connection:Disconnect()
		end
		return
	end
	local color = cycleColor()
	for instance, property in shifting do
		(instance :: any)[property] = color
	end
end

-- Colours a property by rarity, and keeps it shifting for Celestial until the instance is destroyed.
function Theme.paint(instance: Instance, property: string, rarity: number)
	(instance :: any)[property] = Theme.rarity[rarity] or Theme.rarity[1]
	if rarity ~= CELESTIAL then
		shifting[instance] = nil
		return
	end
	shifting[instance] = property
	instance.Destroying:Once(function()
		shifting[instance] = nil
	end)
	if not shiftConnection then
		shiftConnection = RunService.Heartbeat:Connect(step)
	end
end

return Theme
