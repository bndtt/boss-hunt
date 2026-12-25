--!strict
-- Tracks which menus are open: world taps are ignored and Roblox's touch buttons are hidden meanwhile.
local ContextActionService = game:GetService("ContextActionService")
local GuiService = game:GetService("GuiService")
local UserInputService = game:GetService("UserInputService")

local Modal = {}

local TRIGGERS = "BossHuntMenuTriggers"

local open: { [string]: boolean } = {}
-- what a gamepad has, or would have, selected in the open menu
local wanted: GuiObject? = nil

function Modal.isOpen(): boolean
	return next(open) ~= nil
end

function Modal.apply()
	pcall(function()
		GuiService.TouchControlsEnabled = not Modal.isOpen()
	end)
end

function Modal.set(name: string, value: boolean)
	local before = Modal.isOpen()
	open[name] = value or nil
	Modal.apply()
	if Modal.isOpen() == before then
		return
	end
	-- Roblox turns the triggers into mouse clicks wherever the pointer was left. R2 strikes and taps souls open, and
	-- would press whatever a menu has there.
	if before then
		ContextActionService:UnbindAction(TRIGGERS)
	else
		ContextActionService:BindActionAtPriority(TRIGGERS, function()
			return Enum.ContextActionResult.Sink
		end, false, Enum.ContextActionPriority.High.Value, Enum.KeyCode.ButtonR2, Enum.KeyCode.ButtonL2)
	end
end

local function onGamepad(): boolean
	return UserInputService.PreferredInput == Enum.PreferredInput.Gamepad
end

-- Without this a gamepad would walk out of the menu, onto the HUD behind it.
local function keepInside(target: GuiObject)
	local screen = target:FindFirstAncestorOfClass("ScreenGui")
	if screen and not screen.SelectionGroup then
		screen.SelectionGroup = true
		screen.SelectionBehaviorUp = Enum.SelectionBehavior.Stop
		screen.SelectionBehaviorDown = Enum.SelectionBehavior.Stop
		screen.SelectionBehaviorLeft = Enum.SelectionBehavior.Stop
		screen.SelectionBehaviorRight = Enum.SelectionBehavior.Stop
	end
end

-- Moves gamepad focus into a menu; touch and mouse players get no selection box. With `after`, for a card that comes by
-- itself: a jump pressed as it appears must not press its button too.
function Modal.focus(target: GuiObject?, after: number?)
	wanted = if after then nil else target
	if target then
		keepInside(target)
	end
	GuiService.SelectedObject = if wanted and onGamepad() then wanted else nil
	if target and after then
		task.delay(after, function()
			-- nil also when another menu or selection has come in between
			if target:IsDescendantOf(game) and not wanted and Modal.isOpen() then
				Modal.focus(target)
			end
		end)
	end
end

-- An open menu always has something selected: also for a gamepad picked up later, or after the button that switches
-- Roblox's selection off.
local function keep()
	local target = wanted
	if not target or not Modal.isOpen() then
		return
	end
	local selected = GuiService.SelectedObject
	if not onGamepad() then
		if selected then
			GuiService.SelectedObject = nil
		end
	elseif not selected and target:IsDescendantOf(game) then
		GuiService.SelectedObject = target
	elseif selected and selected:FindFirstAncestorOfClass("ScreenGui") == target:FindFirstAncestorOfClass("ScreenGui") then
		wanted = selected
	end
end

GuiService:GetPropertyChangedSignal("SelectedObject"):Connect(function()
	task.defer(keep)
end)
UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(keep)

return Modal
