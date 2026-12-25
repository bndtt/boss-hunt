--!strict
-- The plaza spots that can be used: the soul book and the smith's shop. StrikeControl sends the taps and keys here.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local Flow = require(script.Parent.Flow)
local Project = require(script.Parent.Project)
local ui = script.Parent.Parent.ui
local Kit = require(ui.Kit)
local Icons = require(ui.Icons)
local Tags = require(ui.Tags)
local Theme = require(ui.Theme)
local Modal = require(ui.Modal)
local Popup = require(ui.Popup)
local Sfx = require(ui.Sfx)
local Book = require(ui.Book)
local Shop = require(ui.Shop)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Places = {}

local player = Players.LocalPlayer

type View = { anchor: Part, tag: BillboardGui, panel: Frame, key: TextLabel, size: number }

export type Spot = {
	icon: string,
	cframe: CFrame,
	height: number, -- of the model, for tapping on it
	radius: number,
	iconHeight: string, -- dev setting
	forward: number, -- how far in front of the model the icon floats
	open: () -> (),
	view: View?,
}

local spots: { Spot } = {
	{
		icon = "book",
		cframe = Data.Layout.BOOK,
		height = 11,
		radius = 5,
		iconHeight = "placeBookIconHeight",
		forward = 4,
		open = function()
			Book.open()
		end,
		view = nil,
	},
	{
		icon = "hammer",
		cframe = Data.Layout.SHOP,
		height = 22,
		radius = 13,
		iconHeight = "placeSmithIconHeight",
		forward = 5,
		open = function()
			Shop.open()
		end,
		view = nil,
	},
}

local keyText: string? = nil
local shown: Spot? = nil
local reachable = false -- the key is only offered where it would work

local function feet(): Vector3?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not humanoid or humanoid.Health <= 0 or not root then
		return nil
	end
	return root.Position
end

local function usable(): boolean
	return not Flow.isBusy() and not Modal.isOpen()
end

-- From the model's side, along the ground.
local function distance(spot: Spot, position: Vector3): number
	local away = position - spot.cframe.Position
	return Vector3.new(away.X, 0, away.Z).Magnitude - spot.radius
end

local function closest(position: Vector3, limit: number): Spot?
	local best: Spot? = nil
	local least = limit
	for _, spot in spots do
		local away = distance(spot, position)
		if away <= least then
			best, least = spot, away
		end
	end
	return best
end

-- The nearest spot under a screen point, the floating icon counting as part of it.
function Places.pick(point: Vector2): (Spot?, number)
	local best: Spot? = nil
	local depth = math.huge
	for _, spot in spots do
		local box, away = Project.box(spot.cframe.Position, spot.height, spot.radius)
		local view = spot.view
		local onIcon = false
		if view and spot == shown and view.tag.Enabled then
			-- the billboard stands on its anchor; its parts only know positions inside it
			local foot = (workspace.CurrentCamera :: Camera):WorldToScreenPoint(view.anchor.Position)
			local size = view.tag.AbsoluteSize
			onIcon = foot.Z > 0
				and math.abs(point.X - foot.X) <= size.X / 2
				and point.Y <= foot.Y
				and point.Y >= foot.Y - size.Y
		end
		if box and away < depth and (onIcon or Project.hit(box, point, 0)) then
			best, depth = spot, away
		end
	end
	return best, depth
end

function Places.nearest(position: Vector3): Spot?
	return closest(position, Tune.get("placeReach"))
end

function Places.use(spot: Spot)
	if usable() then
		Sfx.play("click")
		spot.open()
	end
end

-- A tap on the model or its icon: opens it, or says "walk up to it".
function Places.tap(spot: Spot, point: Vector2)
	local position = feet()
	if not position then
		return
	end
	if distance(spot, position) <= Tune.get("placeTapReach") then
		Places.use(spot)
	else
		Sfx.play("deny")
		Popup.screen(point, { "up" }, "", Theme.gold)
	end
end

local function paintKey()
	for _, spot in spots do
		local view = spot.view
		if view then
			local show = spot == shown and reachable and keyText ~= nil
			view.key.Visible = show
			if show then
				view.key.Text = keyText :: string
			end
		end
	end
end

-- The E or X under the icon; nil while there is nothing to press or a creature is in reach.
function Places.setKey(text: string?)
	keyText = text
	paintKey()
end

local function newView(spot: Spot, size: number): View
	local anchor = Tags.anchor(spot.cframe.Position)
	local tag = Tags.create(anchor, Vector2.new(size + 8, size + 24), 0)
	local panel = Kit.panel(tag, {
		Position = UDim2.fromScale(4 / (size + 8), 0),
		Size = UDim2.fromScale(size / (size + 8), size / (size + 24)),
		Tone = "night",
		Frame = 0.75,
	})
	Icons.make(panel, spot.icon, { Position = UDim2.fromScale(0.12, 0.1), Size = UDim2.fromScale(0.76, 0.76) })
	local key = Kit.text(tag, {
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.fromScale(0.5, 1),
		Size = UDim2.fromScale(24 / (size + 8), 22 / (size + 24)),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.panel,
		Visible = false,
	})
	Kit.corner(key, 6)
	return { anchor = anchor, tag = tag, panel = panel, key = key, size = size }
end

local function dropView(spot: Spot)
	local view = spot.view
	if view then
		spot.view = nil
		view.tag:Destroy()
		view.anchor:Destroy()
	end
end

local function update()
	local position = feet()
	local near = if position and usable() then closest(position, Tune.get("placeNear")) else nil
	local changed = near ~= shown
	local within = near ~= nil and position ~= nil and distance(near, position) <= Tune.get("placeReach")
	local repaint = within ~= reachable
	shown, reachable = near, within
	for _, spot in spots do
		if spot ~= near then
			if spot.view then
				Tags.setHidden(spot.view.tag, true)
			end
			continue
		end
		local size = Tune.get("placeIconSize")
		if spot.view and spot.view.size ~= size then
			dropView(spot)
			changed = true
		end
		local view = spot.view or newView(spot, size)
		spot.view = view
		local foot = (spot.cframe * CFrame.new(0, 0, -spot.forward)).Position
		Tags.place(view.tag, view.anchor, foot, Tune.get(spot.iconHeight))
		if changed then
			Tags.setHidden(view.tag, false)
			Kit.pop(view.panel)
		end
	end
	if changed or repaint then
		paintKey()
	end
end

function Places.start()
	task.spawn(function()
		while true do
			task.wait(0.2)
			-- a waiting soul's choice can start by itself while the book is open
			if Flow.isBusy() then
				Book.close()
			end
			update()
		end
	end)
end

return Places
