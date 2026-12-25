--!strict
-- The richest farms on this server, written on the board in the plaza.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local ui = script.Parent.Parent.ui
local Kit = require(ui.Kit)
local Icons = require(ui.Icons)
local Theme = require(ui.Theme)
local Format = require(ui.Format)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Board = {}

local MOST_ROWS = 8
local CANVAS_WIDTH = 600
local MEDALS = { Theme.gold, Color3.fromRGB(216, 226, 244), Color3.fromRGB(224, 142, 84) }

type Row = { frame: Frame, rank: TextLabel, picture: ImageLabel, name: TextLabel, gold: TextLabel }

local surface: SurfaceGui? = nil
local rows: { Row } = {}
local forced: { any }? = nil
local drawn: string? = nil

local function newRow(parent: Instance, index: number, height: number): Row
	local frame = Kit.box(parent, {
		Position = UDim2.fromOffset(0, (index - 1) * height),
		Size = UDim2.fromOffset(CANVAS_WIDTH, height - 4),
		BackgroundColor3 = Theme.ink,
		BackgroundTransparency = 0.35,
		Visible = false,
	})
	Kit.corner(frame, 10)
	local inside = height - 4
	local text = math.floor(inside * 0.68)
	local function label(x: number, width: number, alignment: Enum.TextXAlignment): TextLabel
		return Kit.text(frame, {
			Position = UDim2.fromOffset(x, 0),
			Size = UDim2.fromOffset(width, inside),
			TextScaled = false,
			TextSize = text,
			TextXAlignment = alignment,
			TextTruncate = Enum.TextTruncate.AtEnd,
		})
	end
	local rank = label(6, 40, Enum.TextXAlignment.Center)
	local picture: ImageLabel = Kit.new("ImageLabel", {
		Position = UDim2.fromOffset(52, 2),
		Size = UDim2.fromOffset(inside - 4, inside - 4),
		BorderSizePixel = 0,
		BackgroundColor3 = Theme.panel,
	}, frame)
	Kit.corner(picture, 10)
	local nameAt = 52 + inside + 8
	local name = label(nameAt, 388 - nameAt, Enum.TextXAlignment.Left)
	Icons.make(frame, "coin", {
		Position = UDim2.fromOffset(396, 4),
		Size = UDim2.fromOffset(inside - 8, inside - 8),
	})
	local gold = label(396 + inside, CANVAS_WIDTH - 404 - inside, Enum.TextXAlignment.Right)
	gold.TextColor3 = Theme.gold
	return { frame = frame, rank = rank, picture = picture, name = name, gold = gold }
end

local function farmers(): { any }
	local list = {}
	for _, player in Players:GetPlayers() do
		local gold = player:GetAttribute("FarmGold")
		table.insert(list, {
			userId = player.UserId,
			name = player.DisplayName,
			gold = if type(gold) == "number" then gold else 0,
		})
	end
	return list
end

local function draw()
	if not surface then
		return
	end
	local list = Data.Rules.board(forced or farmers(), math.floor(Tune.get("boardRows") + 0.5))
	local parts = {}
	for _, entry in list do
		table.insert(parts, `{entry.userId}|{entry.name}|{entry.gold}`)
	end
	local key = table.concat(parts, "\n")
	if key == drawn then
		return
	end
	drawn = key
	for index, row in rows do
		local entry = list[index]
		row.frame.Visible = entry ~= nil
		if not entry then
			continue
		end
		row.rank.Text = tostring(entry.rank)
		row.rank.TextColor3 = MEDALS[entry.rank] or Theme.white
		local picture = `rbxthumb://type=AvatarHeadShot&id={entry.userId}&w=150&h=150`
		if row.picture.Image ~= picture then
			row.picture.Image = picture
		end
		row.name.Text = entry.name
		row.gold.Text = `{Format.short(entry.gold)}/s`
	end
end

local function build(face: BasePart)
	local aspect = if face.Size.X > 0 then face.Size.Y / face.Size.X else 0.75
	local height = math.floor(CANVAS_WIDTH * aspect + 0.5)
	local gui: SurfaceGui = Kit.new("SurfaceGui", {
		Name = "BossHuntBoard",
		Face = Enum.NormalId.Front,
		LightInfluence = 0.3,
		MaxDistance = Tune.get("boardDistance"),
		SizingMode = Enum.SurfaceGuiSizingMode.FixedSize,
		CanvasSize = Vector2.new(CANVAS_WIDTH, height),
		ZIndexBehavior = Enum.ZIndexBehavior.Sibling,
	}, face)
	for index = 1, MOST_ROWS do
		-- on a tall board the rows stop growing, or the numbers would no longer fit beside the names
		rows[index] = newRow(gui, index, math.min(height // MOST_ROWS, 64))
	end
	surface = gui
end

-- For a photograph: these farms instead of the real ones, as { userId, name, gold }. nil goes back to the real ones.
function Board.preview(list: { any }?)
	forced = list
	draw()
end

function Board.start()
	task.spawn(function()
		-- the scenery draws the board on this client, some time after joining; a timeout keeps the wait quiet
		local face: Instance? = nil
		while not face do
			local scenery = workspace:WaitForChild("Scenery", 30)
			face = scenery and scenery:WaitForChild("BoardFace", 30)
		end
		build(face :: BasePart)
		while true do
			local gui = surface :: SurfaceGui
			gui.MaxDistance = Tune.get("boardDistance")
			draw()
			task.wait(Tune.get("boardEvery"))
		end
	end)
end

return Board
