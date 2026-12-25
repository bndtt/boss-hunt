--!strict
-- The local player's residents, wandering their own plot at real size.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Data = require(script.Parent.Data)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Project = require(script.Parent.Project)
local Wander = require(script.Parent.Wander)
local Kit = require(script.Parent.Parent.ui.Kit)
local Icons = require(script.Parent.Parent.ui.Icons)
local Tags = require(script.Parent.Parent.ui.Tags)
local Theme = require(script.Parent.Parent.ui.Theme)
local Format = require(script.Parent.Parent.ui.Format)
local Popup = require(script.Parent.Parent.ui.Popup)
local Sfx = require(script.Parent.Parent.ui.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Farm = {}

local player = Players.LocalPlayer
local random = Random.new()

type Resident = Wander.Walker & { anchor: Part, tag: BillboardGui }

local residents: { [string]: Resident } = {}
local held: { [string]: boolean } = {}
local building: { [string]: boolean } = {}
local landing: { [string]: CFrame } = {}
local coinClock = 0
-- the resident a gamepad's retire button would take, and that button's name
local keyId: string?, keyText: string? = nil, nil

local function plot(): CFrame?
	local index = player:GetAttribute("Plot")
	if type(index) ~= "number" then
		return nil
	end
	return Data.Layout.plot(index)
end

local function openPoint(radius: number): Vector3?
	local center = plot()
	return if center then Wander.openPoint(center, radius, residents, nil) else nil
end

local function makeTag(catch: any, anchor: Part): BillboardGui
	local tag = Tags.create(anchor, Vector2.new(104, 40), 0)
	tag.MaxDistance = 140
	local panel = Kit.panel(tag, { Position = UDim2.fromScale(0.04, 0.05), Size = UDim2.fromScale(0.92, 0.82), Tone = "night", Frame = 0.65 })
	local stroke = Kit.outline(panel, Theme.white, 3)
	Theme.paint(stroke, "Color", catch.rarity)

	local stars = catch.size - 1
	local rowTop, rowHeight = if stars > 0 then 0.44 else 0.16, if stars > 0 then 0.5 else 0.68
	if stars > 0 then
		local label = Kit.text(panel, {
			Position = UDim2.fromScale(0, 0.02),
			Size = UDim2.fromScale(1, 0.42),
			Text = string.rep("★", stars),
		})
		Theme.paint(label, "TextColor3", catch.rarity)
	end
	Icons.make(panel, "coin", { Position = UDim2.fromScale(0.08, rowTop), Size = UDim2.fromScale(0.28, rowHeight) })
	Kit.text(panel, {
		Position = UDim2.fromScale(0.38, rowTop),
		Size = UDim2.fromScale(0.58, rowHeight),
		Text = Format.short(catch.gold),
		TextColor3 = Theme.gold,
	})
	local key = Kit.text(tag, {
		Name = "Key",
		Size = UDim2.fromScale(0.18, 0.46),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.panel,
		ZIndex = 5,
		Visible = false,
	})
	Kit.corner(key, 6)
	return tag
end

local function showKey(id: string, visible: boolean)
	local resident = residents[id]
	local key = resident and resident.tag:FindFirstChild("Key") :: TextLabel?
	if key then
		key.Visible = visible
		key.Text = keyText or ""
	end
end

-- Only for a gamepad: a finger or a mouse just taps the creature, and nothing else would tell of the button.
function Farm.setKey(id: string?, text: string?)
	-- repeated for the same one too: its tag is made anew when it earns more
	if keyId and keyId ~= id then
		showKey(keyId, false)
	end
	keyId, keyText = id, text
	if id then
		showKey(id, text ~= nil)
	end
end

local function build(catch: any)
	local cframe = landing[catch.id]
	landing[catch.id] = nil
	local position = if cframe then cframe.Position else openPoint(Wander.radius(catch))
	if not position then
		return
	end
	local center = plot()
	local facing = if cframe then cframe.LookVector elseif center then center.LookVector else Vector3.new(0, 0, -1)
	local resident = Wander.create(catch, position, facing) :: any

	local anchor = Tags.anchor(position + Vector3.new(0, Fx.height(resident.creature) + 0.6, 0))
	resident.anchor, resident.tag = anchor, makeTag(catch, anchor)
	residents[catch.id] = resident
end

local function remove(id: string)
	local resident = residents[id]
	if not resident then
		return
	end
	residents[id] = nil
	Fx.creature(resident.creature, "destroy", nil)
	resident.tag:Destroy()
	resident.anchor:Destroy()
end

function Farm.sync(state: any)
	if not state then
		return
	end
	local wanted: { [string]: any } = {}
	for _, catch in state.residents do
		if not held[catch.id] then
			wanted[catch.id] = catch
		end
	end
	local gone = {}
	for id in residents do
		if not wanted[id] then
			table.insert(gone, id)
		end
	end
	for _, id in gone do
		remove(id)
	end
	for id, catch in wanted do
		local resident = residents[id]
		-- a world boss earns more once its owner opens a region
		if resident and resident.catch.gold ~= catch.gold then
			resident.tag:Destroy()
			resident.tag = makeTag(catch, resident.anchor)
		end
		if resident then
			resident.catch = catch
		end
		-- building can yield, and another State may arrive meanwhile
		if not residents[id] and not building[id] then
			building[id] = true
			local ok, problem = pcall(build, catch)
			building[id] = nil
			if not ok then
				warn(`[BossHunt] could not place a resident: {problem}`)
			end
			local latest = Store.get()
			if latest ~= state then
				Farm.sync(latest)
				return
			end
		end
	end
end

-- Keeps a new resident out of sight while the soul is still flying to the farm.
function Farm.hold(id: string)
	held[id] = true
end

-- Picks where the soul should land; release() then builds the resident on that spot, without holding up the caller: the
-- HUD must not stay away until a model has loaded.
function Farm.spot(catch: any): CFrame
	local center = plot() or CFrame.new()
	local position = openPoint(Wander.radius(catch)) or center.Position
	local cframe = CFrame.lookAt(position, position + center.LookVector)
	landing[catch.id] = cframe
	return cframe
end

function Farm.release(id: string)
	held[id] = nil
	task.spawn(Farm.sync, Store.get())
end

function Farm.releaseAll()
	table.clear(held)
	task.spawn(Farm.sync, Store.get())
end

local function box(resident: Resident): (Project.Box?, number)
	return Project.box(resident.position, Fx.height(resident.creature), Fx.radius(resident.creature))
end

function Farm.pick(point: Vector2): (any, number)
	local best: any, depth = nil, math.huge
	for _, resident in residents do
		local area, distance = box(resident)
		if area and distance < depth and Project.hit(area, point, resident.tag.AbsoluteSize.Y) then
			best, depth = resident.catch, distance
		end
	end
	return best, depth
end

function Farm.nearest(position: Vector3, limit: number): any
	local best: any, distance = nil, limit
	for _, resident in residents do
		local away = (resident.position - position).Magnitude - Fx.radius(resident.creature)
		if away < distance then
			best, distance = resident.catch, away
		end
	end
	return best
end

function Farm.screenBox(id: string): Project.Box?
	local resident = residents[id]
	if not resident then
		return nil
	end
	return (box(resident))
end

local function placeTags()
	for _, resident in residents do
		Tags.place(resident.tag, resident.anchor, resident.position, Fx.height(resident.creature) + 0.6)
	end
end

local function payCoin()
	local character = player.Character
	local center = plot()
	-- hidden tags mean a strike or soul opening is on screen, which should not hear coins
	if not Tags.isVisible() or not character or not center then
		return
	end
	if (character:GetPivot().Position - center.Position).Magnitude > Tune.get("farmCoinRange") then
		return
	end
	local list = {}
	for _, resident in residents do
		table.insert(list, resident)
	end
	if #list == 0 then
		return
	end
	local resident = list[random:NextInteger(1, #list)]
	local height = Fx.height(resident.creature)
	Popup.world(resident.position + Vector3.new(0, height + 3, 0), `+{Format.short(resident.catch.gold)}`)
	Sfx.play("coin")
end

function Farm.start()
	player:GetAttributeChangedSignal("Plot"):Connect(function()
		local ids = {}
		for id in residents do
			table.insert(ids, id)
		end
		for _, id in ids do
			remove(id)
		end
		Farm.sync(Store.get())
	end)

	RunService.Heartbeat:Connect(function(dt)
		-- tags are hidden during a show, and play() would bring back residents the strike has put out of the shot
		if not Tags.isVisible() then
			return
		end
		local center = plot()
		for _, resident in residents do
			Wander.step(resident, dt, center, residents)
		end
		coinClock += dt
		if coinClock >= Tune.get("farmCoinEvery") then
			coinClock = 0
			payCoin()
		end
	end)
	RunService:BindToRenderStep("BossHuntFarmTags", Enum.RenderPriority.Camera.Value + 1, placeTags)
end

return Farm
