--!strict
-- The local player's residents, wandering their own plot at real size.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Data = require(script.Parent.Data)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Project = require(script.Parent.Project)
local Kit = require(script.Parent.Parent.ui.Kit)
local Icons = require(script.Parent.Parent.ui.Icons)
local Tags = require(script.Parent.Parent.ui.Tags)
local Theme = require(script.Parent.Parent.ui.Theme)
local Format = require(script.Parent.Parent.ui.Format)
local Popup = require(script.Parent.Parent.ui.Popup)
local Sfx = require(script.Parent.Parent.ui.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Farm = {}

-- the farm size cap on a resident's radius, as in fx/Creatures
local MAX_RADIUS = 24

local player = Players.LocalPlayer
local random = Random.new()

type Resident = {
	catch: any,
	creature: any,
	position: Vector3,
	facing: Vector3,
	goal: Vector3?,
	rest: number,
	anchor: Part,
	tag: BillboardGui,
}

local residents: { [string]: Resident } = {}
local held: { [string]: boolean } = {}
local building: { [string]: boolean } = {}
local landing: { [string]: CFrame } = {}
local coinClock = 0

local function plot(): CFrame?
	local index = player:GetAttribute("Plot")
	if type(index) ~= "number" then
		return nil
	end
	return Data.Layout.plot(index)
end

local function randomPoint(radius: number): Vector3?
	local center = plot()
	if not center then
		return nil
	end
	local size = Data.Layout.PLOT_SIZE
	local reachX = math.max(0, size.X / 2 - radius - 2)
	local reachZ = math.max(0, size.Z / 2 - radius - 2)
	return center.Position + Vector3.new(random:NextNumber(-reachX, reachX), 0, random:NextNumber(-reachZ, reachZ))
end

-- The roomiest of a few random points, so that giants do not stand inside each other.
local function openPoint(radius: number, self: Resident?): Vector3?
	local best: Vector3?, room = nil, -math.huge
	for _ = 1, 8 do
		local point = randomPoint(radius)
		if not point then
			return nil
		end
		local closest = math.huge
		for _, other in residents do
			if other ~= self then
				local gap = (other.position - point).Magnitude - Fx.radius(other.creature) - radius
				closest = math.min(closest, gap)
			end
		end
		if closest > room then
			best, room = point, closest
		end
	end
	return best
end

local function scaleOf(catch: any): number
	local size = Data.Config.sizes[catch.size]
	return if size then size.scale else 1
end

local function estimateRadius(catch: any): number
	local scale = scaleOf(catch)
	return math.min(MAX_RADIUS, Fx.expectedRadius(catch.species, scale) or 3 * scale)
end

local function restFor(): number
	local low = Tune.get("farmRestMin")
	return random:NextNumber(low, math.max(low, Tune.get("farmRestMax")))
end

local function makeTag(catch: any, anchor: Part): BillboardGui
	local tag = Tags.create(anchor, Vector2.new(104, 40), 0)
	tag.MaxDistance = 140
	local panel = Kit.panel(tag, { Position = UDim2.fromScale(0.03, 0.04), Size = UDim2.fromScale(0.94, 0.92) })
	local stroke = panel:FindFirstChildOfClass("UIStroke") :: UIStroke
	stroke.Thickness = 3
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
	return tag
end

local function build(catch: any)
	local cframe = landing[catch.id]
	landing[catch.id] = nil
	local position = if cframe then cframe.Position else openPoint(estimateRadius(catch), nil)
	if not position then
		return
	end
	local center = plot()
	local facing = if cframe then cframe.LookVector elseif center then center.LookVector else Vector3.new(0, 0, -1)
	local creature = Fx.buildCreature(catch.species, catch.rarity, catch.size, true)
	Fx.creature(creature, "setCFrame", CFrame.lookAt(position, position + facing))
	Fx.creature(creature, "play", "idle")

	local anchor = Tags.anchor(position + Vector3.new(0, Fx.height(creature) + 0.6, 0))
	residents[catch.id] = {
		catch = catch,
		creature = creature,
		position = position,
		facing = facing,
		goal = nil,
		rest = random:NextNumber(0.8, 2.5),
		anchor = anchor,
		tag = makeTag(catch, anchor),
	}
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
		-- building can yield, and another State may arrive meanwhile
		if not residents[id] and not building[id] then
			building[id] = true
			local ok, problem = pcall(build, catch)
			building[id] = nil
			if not ok then
				warn(`[BossHunt] could not place a resident: {problem}`)
			end
		end
	end
end

-- Keeps a new resident out of sight while the soul is still flying to the farm.
function Farm.hold(id: string)
	held[id] = true
end

-- Picks where the soul should land; release() then builds the resident on that spot.
function Farm.spot(catch: any): CFrame
	local center = plot() or CFrame.new()
	local position = openPoint(estimateRadius(catch), nil) or center.Position
	local cframe = CFrame.lookAt(position, position + center.LookVector)
	landing[catch.id] = cframe
	return cframe
end

function Farm.release(id: string)
	held[id] = nil
	Farm.sync(Store.get())
end

function Farm.releaseAll()
	table.clear(held)
	Farm.sync(Store.get())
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

local function walk(resident: Resident, dt: number)
	if resident.rest > 0 then
		resident.rest -= dt
		if resident.rest <= 0 then
			resident.goal = openPoint(Fx.radius(resident.creature), resident)
			Fx.creature(resident.creature, "play", "walk")
		end
		return
	end
	local goal = resident.goal
	local offset = if goal then goal - resident.position else Vector3.zero
	local step = Tune.get("farmWalkSpeed") * math.sqrt(scaleOf(resident.catch)) * dt
	if offset.Magnitude <= step then
		resident.goal = nil
		resident.rest = restFor()
		Fx.creature(resident.creature, "play", "idle")
		return
	end
	local direction = offset.Unit
	resident.facing = resident.facing:Lerp(direction, math.min(1, dt * 6))
	resident.position += direction * step
	Fx.creature(resident.creature, "setCFrame", CFrame.lookAt(resident.position, resident.position + resident.facing))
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
		for _, resident in residents do
			walk(resident, dt)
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
