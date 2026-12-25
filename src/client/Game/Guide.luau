--!strict
-- Wordless help until the second species is beaten, and again whenever only power keeps the next region shut: an arrow
-- over the first creature, a ring round the tag of the first one that needs a timed hit, and arrows on the road for a
-- player who seems lost.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Data = require(script.Parent.Data)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)
local Targets = require(script.Parent.Targets)
local StrikeControl = require(script.Parent.StrikeControl)
local WorldBosses = require(script.Parent.WorldBosses)
local ui = script.Parent.Parent.ui
local Kit = require(ui.Kit)
local Icons = require(ui.Icons)
local Tags = require(ui.Tags)
local Theme = require(ui.Theme)
local Modal = require(ui.Modal)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Guide = {}

local TICK = 0.2
local STEP_NAME = "BossHuntGuide"
-- the design size of a creature's tag in Targets, so that the ring lands on it and the arrow clears it
local TAG = Vector2.new(186, 58)
local ARROW = Vector2.new(48, 62)
-- arms of one ground arrow that points along -Z: its tip and the two ends
local TIP = Vector3.new(0, 0, -1.1)
local ENDS = { Vector3.new(-1.4, 0, 0.5), Vector3.new(1.4, 0, 0.5) }

local player = Players.LocalPlayer

type Goal = { species: string, id: string?, point: Vector3 }
type Chevron = { parts: { BasePart }, offsets: { CFrame }, scale: number }

local struck = false
local heldHit = false
local resting = false -- nothing to help with, and everything it drew is gone
local forced: string? = nil
local lastUseful = os.clock()
local progress = ""
local goalSpecies: string? = nil
local best = math.huge
local lost = false

local arrowGoal: Goal? = nil
local ringGoal: Goal? = nil
local trailGoal: Goal? = nil
local bound = false

local arrowTag: BillboardGui? = nil
local arrowAnchor: Part
local arrowArt: Frame
local ringTag: BillboardGui? = nil
local ringAnchor: Part
local ringPulse: Frame
local ringStroke: UIStroke
local folder: Folder? = nil
local chevrons: { Chevron } = {}

local function feet(): Vector3?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not humanoid or humanoid.Health <= 0 or not root then
		return nil
	end
	return root.Position - Vector3.new(0, 3, 0)
end

-- The creature of this species nearest to the player, or the near side of its ground while none is built.
local function locate(species: string, from: Vector3): Goal?
	local region, step = Data.Rules.place(Data.Config, species)
	if not region then
		return nil
	end
	local point: Vector3
	if step then
		local center, half = Data.Layout.herd(region.id, step)
		point = Vector3.new(
			math.clamp(from.X, center.X - half.X, center.X + half.X),
			center.Y,
			math.clamp(from.Z, center.Z - half.Z, center.Z + half.Z)
		)
	else
		point = Data.Layout.boss(region.id).Position
	end
	-- less than the gap to the next step's ground, so it cannot pick from there
	local id = Targets.nearest(point, 68)
	local target = if id then Targets.get(id) else nil
	if target and target.species == species then
		return { species = species, id = id, point = point }
	end
	return { species = species, id = nil, point = point }
end

local function where(goal: Goal): (Vector3, any)
	local target = if goal.id then Targets.get(goal.id) else nil
	if target and target.alive and target.creature then
		return target.position, target.creature
	end
	return goal.point, nil
end

local function newArrow()
	arrowAnchor = Tags.anchor(Vector3.zero)
	local tag = Tags.create(arrowAnchor, ARROW, 0)
	arrowArt = Kit.box(tag, {
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.fromScale(0.5, 1),
		Size = UDim2.fromScale(40 / ARROW.X, 40 / ARROW.Y),
	})
	local function layer(color: Color3, z: number): Frame
		return Icons.make(arrowArt, "up", { Size = UDim2.fromScale(1, 1), Rotation = 180, ZIndex = z }, color)
	end
	-- a dark copy behind with a thick line round it reads on grass, sand and stone alike
	for _, part in layer(Theme.ink, 1):GetChildren() do
		if part:IsA("Frame") then
			Kit.stroke(part, Theme.ink, 4)
		end
	end
	layer(Theme.gold, 2)
	arrowTag = tag
end

local function newRing()
	ringAnchor = Tags.anchor(Vector3.zero)
	local tag = Tags.create(ringAnchor, TAG, 0)
	tag.ClipsDescendants = false
	local function ring(): (Frame, UIStroke)
		local frame = Kit.box(tag, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			-- round the tag's panel, which sits right of its key label
			Position = UDim2.fromScale(0.57, 0.46),
			Size = UDim2.new(0.82, 8, 0.84, 8),
		})
		Kit.corner(frame, 16)
		-- white, because the tag of a timed hit is gold itself
		return frame, Kit.stroke(frame, Theme.white, 6)
	end
	ring()
	ringPulse, ringStroke = ring()
	ringTag = tag
end

local function newChevron(): Chevron
	local parts = {}
	for index = 1, 4 do
		local gold = index > 2
		parts[index] = Kit.new("Part", {
			Anchored = true,
			CanCollide = false,
			CanQuery = false,
			CanTouch = false,
			CastShadow = false,
			Material = if gold then Enum.Material.Neon else Enum.Material.SmoothPlastic,
			Color = if gold then Theme.gold else Theme.ink,
		})
	end
	return { parts = parts, offsets = {}, scale = 0 }
end

local function sizeChevron(chevron: Chevron, scale: number)
	chevron.scale = scale
	for index, part in chevron.parts do
		local gold = index > 2
		local from, to = TIP * scale, ENDS[(index - 1) % 2 + 1] * scale
		local width = (if gold then 0.55 else 1) * scale
		part.Size = Vector3.new(width, 0.2, (to - from).Magnitude + width * 0.5)
		chevron.offsets[index] = CFrame.lookAt((from + to) / 2 + Vector3.new(0, if gold then 0.08 else 0, 0), to
			+ Vector3.new(0, if gold then 0.08 else 0, 0))
	end
end

local function hideChevrons(from: number)
	for index = from, #chevrons do
		for _, part in chevrons[index].parts do
			part.Parent = nil
		end
	end
end

local ramps: { number } = {}
for _, region in Data.Layout.REGIONS do
	for index = 0, Data.Layout.STEPS do
		table.insert(ramps, region.z - index * (Data.Layout.STEP_LENGTH + Data.Layout.RAMP_LENGTH))
	end
end

local function drawTrail(goal: Goal)
	local from = feet()
	if not from then
		hideChevrons(1)
		return
	end
	local to = where(goal)
	local points = Data.Rules.roadPath(
		ramps,
		Data.Layout.RAMP_LENGTH,
		Data.Layout.PLAZA_RADIUS,
		Data.Layout.ROAD_WIDTH / 2,
		{ x = from.X, z = from.Z },
		{ x = to.X, z = to.Z }
	)
	local length = Data.Rules.pathLength(points)
	local spacing = Tune.get("guideSpacing")
	local start = Tune.get("guideStart") + (os.clock() * Tune.get("guideFlow")) % spacing
	local scale, lift = Tune.get("guideArrowSize"), Tune.get("guideLift")
	local parts: { BasePart }, frames: { CFrame } = {}, {}
	local used = 0
	for index = 1, math.floor(Tune.get("guideArrows") + 0.5) do
		local distance = start + (index - 1) * spacing
		if distance > length - 4 then
			break
		end
		local point, way = Data.Rules.along(points, distance)
		if not point or not way then
			break
		end
		local here = Vector3.new(point.x, 0, point.z)
		local ahead = here + Vector3.new(way.x, 0, way.z) * 1.5
		-- looking at the ground a little further on tilts the arrow up the ramps
		local base = CFrame.lookAt(
			here + Vector3.new(0, Data.Layout.ground(here) + lift, 0),
			ahead + Vector3.new(0, Data.Layout.ground(ahead) + lift, 0)
		)
		used = index
		local chevron = chevrons[index] or newChevron()
		chevrons[index] = chevron
		if chevron.scale ~= scale then
			sizeChevron(chevron, scale)
		end
		-- one right in front of the lens would fill the screen
		if (base.Position - workspace.CurrentCamera.CFrame.Position).Magnitude < Tune.get("guideClear") then
			base -= Vector3.new(0, 60, 0)
		end
		for k, part in chevron.parts do
			part.Parent = folder
			table.insert(parts, part)
			table.insert(frames, base * chevron.offsets[k])
		end
	end
	hideChevrons(used + 1)
	workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
end

local function frame()
	local now = os.clock()
	local arrow = arrowGoal
	if arrow and arrowTag then
		local position, creature = where(arrow)
		local height = if creature then Fx.height(creature) + 0.8 else 8
		-- where the creature's tag stands, but hanging down from there: between the tag and the creature
		Tags.place(arrowTag, arrowAnchor, position, height, arrowTag.AbsoluteSize.Y * TAG.Y / ARROW.Y)
		arrowTag.SizeOffset = Vector2.new(0, -0.42)
		local bounce = math.abs(math.sin(now * math.pi * Tune.get("guideBounce")))
		arrowArt.Position = UDim2.fromScale(0.5, 1 - bounce * (1 - 40 / ARROW.Y))
	end
	local ring = ringGoal
	if ring and ringTag then
		local position, creature = where(ring)
		if creature then
			Tags.place(ringTag, ringAnchor, position, Fx.height(creature) + 0.8)
		end
		local phase = (now * Tune.get("guidePulse")) % 1
		local grow = 8 + phase * 40
		ringPulse.Size = UDim2.new(0.82, grow, 0.84, grow)
		ringStroke.Transparency = phase
	end
	if trailGoal then
		drawTrail(trailGoal)
	end
end

local function show(arrow: Goal?, ring: Goal?, trail: Goal?)
	arrowGoal, ringGoal, trailGoal = arrow, ring, trail
	if arrow and not arrowTag then
		newArrow()
	end
	if ring and not ringTag then
		newRing()
	end
	if trail and not folder then
		folder = Kit.new("Folder", { Name = STEP_NAME }, workspace)
	end
	if arrowTag then
		Tags.setHidden(arrowTag, arrow == nil)
	end
	if ringTag then
		Tags.setHidden(ringTag, ring == nil)
	end
	if not trail then
		hideChevrons(1)
	end

	local wanted = arrow ~= nil or ring ~= nil or trail ~= nil
	if wanted == bound then
		return
	end
	bound = wanted
	if wanted then
		-- after the camera has moved for this frame, or the ring would lag behind the tag
		RunService:BindToRenderStep(STEP_NAME, Enum.RenderPriority.Camera.Value + 1, frame)
	else
		RunService:UnbindFromRenderStep(STEP_NAME)
	end
end

local function destroy()
	show(nil, nil, nil)
	if arrowTag then
		arrowTag:Destroy()
		arrowAnchor:Destroy()
		arrowTag = nil
	end
	if ringTag then
		ringTag:Destroy()
		ringAnchor:Destroy()
		ringTag = nil
	end
	for _, chevron in chevrons do
		for _, part in chevron.parts do
			part:Destroy()
		end
	end
	table.clear(chevrons)
	if folder then
		folder:Destroy()
		folder = nil
	end
end

local function rest()
	lastUseful = os.clock()
	lost = false
	show(nil, nil, nil)
end

local function decide()
	local state = Store.get()
	if not forced then
		local second = Data.Config.regions[1].species[2]
		if state and state.seals[second] and not Data.Rules.powerLock(Data.Config, state) then
			if not resting then
				resting = true
				destroy()
			end
			return
		end
		resting = false
	end
	local from = feet()
	-- with the world boss in reach there is nothing better to point at
	if not state or not from or Flow.isBusy() or Modal.isOpen() or StrikeControl.isHolding() or WorldBosses.near(from) then
		rest()
		return
	end

	local species = Data.Rules.guideSpecies(Data.Config, state)
	local goal = if species then locate(species, from) else nil
	if not species or not goal then
		rest()
		return
	end

	if forced then
		show(
			if forced == "arrow" then goal else nil,
			if forced == "ring" then goal else nil,
			if forced == "trail" then goal else nil
		)
		return
	end

	local seals = 0
	for _ in state.seals do
		seals += 1
	end
	-- gold is left out: it rises by itself
	local now = `{state.catches}|{state.power}|{state.weapon}|{seals}`
	if now ~= progress then
		progress = now
		lastUseful, lost = os.clock(), false
	end
	if state.catches > 0 then
		struck = true
	end

	local position = where(goal)
	local away = Vector3.new(position.X - from.X, 0, position.Z - from.Z).Magnitude
	if species ~= goalSpecies then
		goalSpecies, best = species, away
	end
	if away <= Tune.get("guideArrive") then
		lastUseful, lost, best = os.clock(), false, away
	elseif not lost then
		-- once the arrows are out they stay until the player arrives, or they would blink out on the first step
		if away < best - Tune.get("guideProgress") then
			best, lastUseful = away, os.clock()
		end
		lost = os.clock() - lastUseful >= Tune.get("guideIdle")
	end

	local ring: Goal? = nil
	local region = Data.Rules.currentRegion(Data.Config, state.seals)
	local nextId = Data.Rules.nextGoal(Data.Config, region.id, state.seals)
	if not heldHit and nextId and not Data.Rules.strikeRefusal(Data.Config, nextId, state) then
		local hint = Data.Rules.hint(Data.Config, state.power, state.weapon, nextId, state.attachments)
		if hint == "good" or hint == "perfect" then
			local timed = locate(nextId, from)
			-- on the nearest creature only, which is sure to have a tag to ring
			if timed and timed.id and Targets.nearest(from, Tune.get("tagDistance")) == timed.id then
				ring = timed
			end
		end
	end

	show(if struck then nil else goal, ring, if lost then goal else nil)
end

function Guide.struck(held: number)
	struck = true
	if Data.Rules.quality(Data.Config, held) ~= "tap" then
		heldHit = true
	end
	rest()
end

-- For a photograph: "arrow", "ring" or "trail" whatever the player has done. nil goes back to normal.
function Guide.preview(part: string?)
	forced = part
	if not part then
		rest()
		if resting then
			destroy()
		end
	end
end

function Guide.start()
	task.spawn(function()
		while true do
			task.wait(TICK)
			decide()
		end
	end)
end

return Guide
