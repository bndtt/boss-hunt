--!strict
-- Tracks which menus are open: world taps are ignored and Roblox's touch buttons are hidden meanwhile.
local GuiService = game:GetService("GuiService")
local UserInputService = game:GetService("UserInputService")

local Modal = {}

local open: { [string]: boolean } = {}

function Modal.isOpen(): boolean
	return next(open) ~= nil
end

function Modal.apply()
	pcall(function()
		GuiService.TouchControlsEnabled = not Modal.isOpen()
	end)
end

function Modal.set(name: string, value: boolean)
	open[name] = value or nil
	Modal.apply()
end

-- Moves gamepad focus into a menu; touch and mouse players get no selection box.
function Modal.focus(target: GuiObject?)
	pcall(function()
		if target and UserInputService.PreferredInput == Enum.PreferredInput.Gamepad then
			GuiService.SelectedObject = target
		elseif not target then
			GuiService.SelectedObject = nil
		end
	end)
end

return Modal
