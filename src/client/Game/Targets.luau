--!strict
-- This player's own creatures on the road: a roaming herd on each step, the boss in its arena and the rare spawn.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Data = require(script.Parent.Data)
local Fx = require(script.Parent.Fx)
local Project = require(script.Parent.Project)
local Kit = require(script.Parent.Parent.ui.Kit)
local Icons = require(script.Parent.Parent.ui.Icons)
local Tags = require(script.Parent.Parent.ui.Tags)
local Theme = require(script.Parent.Parent.ui.Theme)
local Format = require(script.Parent.Parent.ui.Format)
local Sfx = require(script.Parent.Parent.ui.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Targets = {}

local SLOW_EVERY = 0.2
local TOWARDS_PLAZA = Vector3.new(0, 0, 1)

local player = Players.LocalPlayer
local random = Random.new()

type Herd = {
	species: string,
	region: string,
	boss: boolean,
	center: Vector3,
	half: Vector3,
	members: { Target },
	active: boolean,
}

export type Target = {
	id: string,
	species: string,
	rare: any, -- the announced rare spawn, nil for a herd creature
	herd: Herd?,
	creature: any, -- nil until built
	position: Vector3, -- feet
	facing: Vector3,
	alive: boolean, -- standing there and able to be struck
	engaged: boolean, -- held still for a strike
	goal: Vector3?,
	rest: number,
	looking: boolean,
	arriving: boolean,
	respawnAt: number?,
	expired: boolean, -- a rare that left while it was being struck
	removed: boolean,
}

type Slot = {
	anchor: Part,
	tag: BillboardGui,
	panel: Frame,
	stroke: UIStroke,
	title: TextLabel,
	signal: Frame,
	hp: TextLabel,
	key: TextLabel,
	target: Target?,
	shown: string?, -- what the tag was last painted with, so a new State does not redraw it for nothing
}

local herds: { Herd } = {}
local byId: { [string]: Target } = {}
local queue: { Target } = {}
local slots: { Slot } = {}
local state: any = nil
local frozen = false
local made = 0
local keyId: string? = nil
local keyText: string? = nil

local function feet(): Vector3?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root then (root :: BasePart).Position - Vector3.new(0, 3, 0) else nil
end

local function flat(vector: Vector3): Vector3?
	local level = Vector3.new(vector.X, 0, vector.Z)
	return if level.Magnitude > 0.05 then level.Unit else nil
end

local function heightOf(target: Target): number
	return Fx.height(target.creature)
end

local function radiusOf(target: Target): number
	if target.creature then
		return Fx.radius(target.creature)
	end
	return Fx.expectedRadius(target.species, 1) or 3
end

local function apply(target: Target)
	if target.creature then
		Fx.creature(target.creature, "setCFrame", CFrame.lookAt(target.position, target.position + target.facing))
	end
end

local function turn(target: Target, direction: Vector3?, alpha: number)
	if not direction or target.facing:Dot(direction) > 0.9998 then
		return
	end
	local from = target.facing
	-- straight behind: a plain blend would pass through zero
	if from:Dot(direction) < -0.95 then
		from = (from + Vector3.new(-from.Z, 0, from.X) * 0.4).Unit
	end
	target.facing = from:Lerp(direction, math.min(1, alpha)).Unit
	apply(target)
end

local function restFor(): number
	local low = Tune.get("herdRestMin")
	return random:NextNumber(low, math.max(low, Tune.get("herdRestMax")))
end

local function stop(target: Target, rest: number)
	target.goal = nil
	target.rest = rest
	target.arriving = false
	if target.creature then
		Fx.creature(target.creature, "play", "idle")
	end
end

local function walkTo(target: Target, goal: Vector3)
	target.goal = goal
	target.looking = false
	if target.creature then
		Fx.creature(target.creature, "play", "walk")
	end
end

local function inside(herd: Herd, point: Vector3): Vector3
	local center, half = herd.center, herd.half
	return Vector3.new(
		math.clamp(point.X, center.X - half.X, center.X + half.X),
		center.Y,
		math.clamp(point.Z, center.Z - half.Z, center.Z + half.Z)
	)
end

-- The roomiest of a few random points, near `around` when given, so that creatures do not stand inside each other.
-- Past the wanted gap one spot is as good as another, or the herd would always be pushed out to the edges.

local function openSpot(herd: Herd, self: Target, around: Vector3?, reach: number): Vector3
	local best, room = herd.center, -math.huge
	for _ = 1, 8 do
		local point: Vector3
		if around then
			local angle, length = random:NextNumber(0, math.pi * 2), random:NextNumber(reach * 0.35, reach)
			point = inside(herd, around + Vector3.new(math.cos(angle) * length, 0, math.sin(angle) * length))
		else
			point = herd.center
				+ Vector3.new(
					random:NextNumber(-herd.half.X, herd.half.X),
					0,
					random:NextNumber(-herd.half.Z, herd.half.Z)
				)
		end
		local closest = Tune.get("herdSpacing")
		for _, other in byId do
			if other ~= self and not other.removed then
				local where = other.goal or other.position
				closest = math.min(closest, (where - point).Magnitude - radiusOf(other) - radiusOf(self))
			end
		end
		if closest > room then
			best, room = point, closest
		end
	end
	return best
end

-- Whether stepping there would push further into someone.
local function crowded(target: Target, nextPosition: Vector3, playerFeet: Vector3?): boolean
	local own = radiusOf(target)
	if playerFeet then
		local after = (playerFeet - nextPosition).Magnitude
		if after < own + 2 and after < (playerFeet - target.position).Magnitude then
			return true
		end
	end
	for _, other in byId do
		if other ~= target and other.alive then
			local after = (other.position - nextPosition).Magnitude
			if after < own + radiusOf(other) and after < (other.position - target.position).Magnitude then
				return true
			end
		end
	end
	return false
end

local function step(target: Target, dt: number, playerFeet: Vector3?)
	local toPlayer = if playerFeet then flat(playerFeet - target.position) else nil
	if target.engaged then
		turn(target, toPlayer, dt * 14)
		return
	end

	local herd = target.herd
	local near = playerFeet ~= nil
		and (playerFeet - target.position).Magnitude < Tune.get("herdLookDistance") + radiusOf(target) * 2
	if not herd or herd.boss then
		turn(target, if near then toPlayer else TOWARDS_PLAZA, dt * 2.5)
		return
	end

	local goal = target.goal
	if goal then
		local offset = goal - target.position
		-- slower until it faces the way it goes, or it would slide sideways
		local ahead = flat(offset)
		local length = Tune.get("herdWalkSpeed") * dt * (if ahead then math.max(0.1, target.facing:Dot(ahead)) else 1)
		if offset.Magnitude <= length or length <= 0 then
			stop(target, restFor())
			return
		end
		local nextPosition = target.position + offset.Unit * length
		-- one walking in from the edge keeps coming, or it could be shut out for good
		if not target.arriving and crowded(target, nextPosition, playerFeet) then
			stop(target, random:NextNumber(0.3, 1.2))
			return
		end
		target.position = nextPosition
		turn(target, flat(offset), dt * 6)
		apply(target)
		return
	end

	if target.looking then
		turn(target, toPlayer, dt * 4)
	end
	target.rest -= dt
	if target.rest > 0 then
		return
	end
	if near and not target.looking and random:NextNumber() < Tune.get("herdLookChance") then
		target.looking = true
		target.rest = random:NextNumber(1.5, 3)
	else
		walkTo(target, openSpot(herd, target, target.position, Tune.get("herdStroll")))
	end
end

local function newTarget(species: string, herd: Herd?, rare: any): Target
	made += 1
	local target: Target = {
		id = if rare then rare.id else `{species}#{made}`,
		species = species,
		rare = rare,
		herd = herd,
		creature = nil,
		position = Vector3.zero,
		facing = TOWARDS_PLAZA,
		alive = false,
		engaged = false,
		goal = nil,
		rest = restFor(),
		looking = false,
		arriving = false,
		respawnAt = nil,
		expired = false,
		removed = false,
	}
	byId[target.id] = target
	return target
end

local function dropTag(target: Target)
	for _, slot in slots do
		if slot.target == target then
			slot.target = nil
			slot.key.Visible = false
			Tags.setHidden(slot.tag, true)
		end
	end
end

local function destroyCreature(target: Target)
	target.alive = false
	if target.creature then
		Fx.creature(target.creature, "destroy", nil)
		target.creature = nil
	end
end

local function discard(target: Target)
	target.removed = true
	dropTag(target)
	destroyCreature(target)
	byId[target.id] = nil
end

local function build(target: Target)
	if target.removed or target.creature then
		return
	end
	local rare = target.rare
	local creature = Fx.buildCreature(target.species, rare and rare.rarity, rare and rare.size)
	-- building can yield, and the herd may have gone meanwhile
	if target.removed then
		Fx.creature(creature, "destroy", nil)
		return
	end
	target.creature = creature
	target.alive = true
	-- its soul, for the fight that may come
	Fx.prepare(target.species)

	local herd = target.herd
	if target.arriving and herd then
		local side = if random:NextNumber() < 0.5 then -1 else 1
		target.position =
			Vector3.new(herd.center.X + side * herd.half.X, herd.center.Y, herd.center.Z + random:NextNumber(-1, 1) * herd.half.Z)
		local goal = openSpot(herd, target, target.position, herd.half.X * 0.6)
		target.facing = flat(goal - target.position) or target.facing
		apply(target)
		walkTo(target, goal)
	else
		apply(target)
		Fx.creature(creature, "play", "idle")
	end
end

local function addMember(herd: Herd)
	local target = newTarget(herd.species, herd, nil)
	if herd.boss then
		target.position = herd.center
	else
		target.position = openSpot(herd, target, nil, 0)
		target.facing = flat(Vector3.new(random:NextNumber(-1, 1), 0, random:NextNumber(-1, 1))) or TOWARDS_PLAZA
	end
	table.insert(herd.members, target)
	table.insert(queue, target)
end

local function clearHerd(herd: Herd)
	for _, target in herd.members do
		discard(target)
	end
	table.clear(herd.members)
	herd.active = false
end

local function herdDistance(herd: Herd, point: Vector3): number
	local away = point - herd.center
	local x = math.max(0, math.abs(away.X) - herd.half.X)
	local z = math.max(0, math.abs(away.Z) - herd.half.Z)
	return Vector3.new(x, away.Y, z).Magnitude
end

local function resize(herd: Herd)
	local want = if herd.boss then 1 else math.floor(Tune.get("herdSize") + 0.5)
	while #herd.members < want do
		addMember(herd)
	end
	for index = #herd.members, 1, -1 do
		if #herd.members <= want then
			break
		end
		if not herd.members[index].engaged then
			discard(table.remove(herd.members, index) :: Target)
		end
	end
end

local function updateHerd(herd: Herd, playerFeet: Vector3)
	local distance = herdDistance(herd, playerFeet)
	local appear = Tune.get(if herd.boss then "bossBuildDistance" else "herdBuildDistance")
	-- the gap between the two keeps a herd from flickering at the border
	local remove = if herd.boss
		then appear + 60
		else math.max(Tune.get("herdRemoveDistance"), appear + 20)

	if not herd.active then
		if distance > appear then
			return
		end
		herd.active = true
	elseif distance > remove then
		for _, target in herd.members do
			if target.engaged then
				return
			end
		end
		clearHerd(herd)
		return
	end

	resize(herd)
	for _, target in herd.members do
		local at = target.respawnAt
		if at and os.clock() >= at then
			target.respawnAt = nil
			-- a fresh copy rather than the old model, which the strike effect may have taken apart
			destroyCreature(target)
			target.arriving = not herd.boss
			target.rest = restFor()
			table.insert(queue, target)
			if herd.boss then
				Sfx.play("appear")
			end
		end
	end
end

local function signalFor(target: Target): (string, Color3)
	-- a region not yet open, for its boss or for its power, or a boss behind its seals: exactly what the server would refuse
	if state and Data.Rules.strikeRefusal(Data.Config, target.species, state) then
		return "lock", Theme.white
	end
	local hint = if state then Data.Rules.hint(Data.Config, state.power, state.weapon, target.species, state.attachments) else "no"
	if hint == "yes" then
		return "check", Theme.green
	elseif hint == "no" then
		return "cross", Theme.red
	end
	return "timing", Theme.gold
end

-- the tag's colour says it too: green wins, gold needs a timed hit, red is too strong
local TONE = { check = "jade", timing = "gold", cross = "red", lock = "dim" }

local function newSlot(): Slot
	local anchor = Tags.anchor(Vector3.zero)
	local tag = Tags.create(anchor, Vector2.new(186, 58), 0)
	Tags.setHidden(tag, true)

	local panel = Kit.panel(tag, { Position = UDim2.fromScale(0.16, 0.04), Size = UDim2.fromScale(0.82, 0.84), Frame = 0.8 })
	local stroke = Kit.outline(panel, Theme.white, 3)
	local title = Kit.text(panel, { Position = UDim2.fromScale(0.07, 0.13), Size = UDim2.fromScale(0.86, 0.34) })
	local signal = Kit.box(panel, { Position = UDim2.fromScale(0.14, 0.51), Size = UDim2.fromScale(0.2, 0.34) })
	local hp = Kit.text(panel, { Position = UDim2.fromScale(0.36, 0.5), Size = UDim2.fromScale(0.5, 0.36) })

	local key = Kit.text(tag, {
		Position = UDim2.fromScale(0, 0.3),
		Size = UDim2.fromScale(0.14, 0.45),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.panel,
		Visible = false,
	})
	Kit.corner(key, 6)
	return {
		anchor = anchor,
		tag = tag,
		panel = panel,
		stroke = stroke,
		title = title,
		signal = signal,
		hp = hp,
		key = key,
		target = nil,
		shown = nil,
	}
end

local function showKey(slot: Slot)
	local show = slot.target ~= nil and slot.target.id == keyId and keyText ~= nil
	slot.key.Visible = show
	if show then
		slot.key.Text = keyText :: string
	end
end

local function paintSlot(slot: Slot)
	local target = slot.target
	Tags.setHidden(slot.tag, target == nil)
	showKey(slot)
	if not target then
		return
	end
	local icon, color = signalFor(target)
	local entry = Data.species(target.species)
	local painted = `{target.id}:{icon}:{entry.hp}`
	if slot.shown == painted then
		return
	end
	slot.shown = painted
	local rare = target.rare
	local stars = if rare and rare.size > 1 then `{string.rep("★", rare.size - 1)} ` else ""
	slot.title.Text = stars .. entry.name
	slot.hp.Text = Format.short(entry.hp)

	slot.signal:ClearAllChildren()
	Icons.make(slot.signal, icon, { Size = UDim2.fromScale(1, 1) }, if icon == "check" then color else Theme.white)

	-- a rare wears its rarity, everything else the colour of the signal
	Theme.paint(slot.stroke, "Color", 1)
	Theme.paint(slot.title, "TextColor3", 1)
	if rare then
		Theme.paint(slot.stroke, "Color", rare.rarity)
		Theme.paint(slot.title, "TextColor3", rare.rarity)
	else
		slot.title.TextColor3 = Theme.white
	end
	slot.stroke.Enabled = rare ~= nil
	Kit.skin(slot.panel, TONE[icon])
end

-- Tags go to the few closest creatures, the one the player would hit, the one being struck and the rare.
local function assignTags(playerFeet: Vector3)
	local within = Tune.get("tagDistance")
	local close: { { target: Target, away: number } } = {}
	local wanted: { [Target]: boolean } = {}
	local hit: Target? = nil
	local hitAway = Tune.get("keyReach")
	for _, target in byId do
		if target.alive then
			local away = (target.position - playerFeet).Magnitude - radiusOf(target)
			if target.rare or target.engaged then
				wanted[target] = true
			elseif away <= within then
				table.insert(close, { target = target, away = away })
			end
			if away < hitAway then
				hit, hitAway = target, away
			end
		end
	end
	table.sort(close, function(a, b)
		return a.away < b.away
	end)
	for index = 1, math.min(#close, math.floor(Tune.get("tagCount") + 0.5)) do
		wanted[close[index].target] = true
	end
	if hit then
		wanted[hit] = true
	end

	local free: { Slot } = {}
	for _, slot in slots do
		local target = slot.target
		if target and wanted[target] then
			wanted[target] = nil
		else
			if target then
				slot.target = nil
				paintSlot(slot)
			end
			table.insert(free, slot)
		end
	end
	for target in wanted do
		local spare = table.remove(free)
		local slot: Slot = spare or newSlot()
		if not spare then
			table.insert(slots, slot)
		end
		slot.target = target
		paintSlot(slot)
	end
end

local function placeTags()
	for _, slot in slots do
		local target = slot.target
		if target and target.alive then
			Tags.place(slot.tag, slot.anchor, target.position, heightOf(target) + 0.8)
		end
	end
end

function Targets.start()
	for _, region in Data.Config.regions do
		-- a region Config lists before the road to it has been laid out
		if not pcall(Data.Layout.region, region.id) then
			continue
		end
		for index, species in region.species do
			local center, half = Data.Layout.herd(region.id, index)
			table.insert(herds, {
				species = species,
				region = region.id,
				boss = false,
				center = center,
				half = half,
				members = {},
				active = false,
			})
		end
		table.insert(herds, {
			species = region.boss,
			region = region.id,
			boss = true,
			center = Data.Layout.boss(region.id).Position,
			half = Vector3.zero,
			members = {},
			active = false,
		})
	end

	task.spawn(function()
		while true do
			task.wait()
			local budget = math.floor(Tune.get("herdBuildPerFrame") + 0.5)
			while not frozen and budget > 0 and #queue > 0 do
				local target = table.remove(queue, 1) :: Target
				if not target.removed then
					budget -= 1
					local ok, problem = pcall(build, target)
					if not ok then
						warn(`[BossHunt] could not build {target.species}: {problem}`)
					end
				end
			end
		end
	end)

	local sinceSlow = SLOW_EVERY
	RunService.Heartbeat:Connect(function(dt)
		-- nothing moves during a show: play() would bring back creatures the strike has put out of the shot
		if frozen then
			return
		end
		local playerFeet = feet()
		for _, target in byId do
			if target.alive then
				step(target, dt, playerFeet)
			end
		end
		sinceSlow += dt
		if sinceSlow >= SLOW_EVERY and playerFeet then
			sinceSlow = 0
			for _, herd in herds do
				updateHerd(herd, playerFeet)
			end
			assignTags(playerFeet)
		end
	end)

	-- after the camera has moved for this frame, or a lowered tag would lag behind it
	RunService:BindToRenderStep("BossHuntCreatureTags", Enum.RenderPriority.Camera.Value + 1, placeTags)
end

-- The live record, so position and alive stay current while the caller holds it.
function Targets.get(id: string): Target?
	return byId[id]
end

function Targets.setFrozen(value: boolean)
	frozen = value
end

function Targets.refresh(nextState: any)
	state = nextState
	for _, slot in slots do
		paintSlot(slot)
	end
end

function Targets.box(id: string): (Project.Box?, number)
	local target = byId[id]
	if not target or not target.alive then
		return nil, math.huge
	end
	return Project.box(target.position, heightOf(target), radiusOf(target))
end

-- How far the player is from the creature's side, not its middle.
function Targets.distance(id: string, position: Vector3): number
	local target = byId[id]
	return if target then (target.position - position).Magnitude - radiusOf(target) else math.huge
end

-- The nearest living creature under a screen point. Its billboard counts as part of it.
function Targets.pick(point: Vector2): (string?, number)
	local tagHeights: { [Target]: number } = {}
	for _, slot in slots do
		if slot.target then
			tagHeights[slot.target] = slot.tag.AbsoluteSize.Y
		end
	end
	local best: string?, depth = nil, math.huge
	for id, target in byId do
		local box, distance = Targets.box(id)
		if box and distance < depth and Project.hit(box, point, tagHeights[target] or 0) then
			best, depth = id, distance
		end
	end
	return best, depth
end

function Targets.nearest(position: Vector3, limit: number): string?
	local best: string?, distance = nil, limit
	for id, target in byId do
		if target.alive then
			local away = Targets.distance(id, position)
			if away < distance then
				best, distance = id, away
			end
		end
	end
	return best
end

-- Shows the keyboard or gamepad key on one creature's billboard.
function Targets.setKey(id: string?, text: string?)
	keyId, keyText = id, text
	for _, slot in slots do
		showKey(slot)
	end
end

-- Stands still and turns to the player until release or resetAll.
function Targets.engage(id: string)
	local target = byId[id]
	if target and target.alive then
		target.engaged = true
		target.looking = false
		stop(target, restFor())
	end
end

function Targets.release(id: string)
	local target = byId[id]
	if target and target.engaged then
		target.engaged = false
		if target.expired then
			discard(target)
		end
	end
end

-- Finishes the turn at once, so the strike starts face to face.
function Targets.face(id: string)
	local target = byId[id]
	local playerFeet = feet()
	if target and playerFeet then
		target.facing = flat(playerFeet - target.position) or target.facing
		apply(target)
	end
end

function Targets.defeat(id: string)
	local target = byId[id]
	if not target then
		return
	end
	target.alive = false
	target.engaged = false
	target.goal = nil
	if target.creature then
		Fx.creature(target.creature, "play", "hidden")
	end
	local herd = target.herd
	if not herd then
		discard(target)
		return
	end
	target.respawnAt = os.clock() + Tune.get(if herd.boss then "bossRespawn" else "herdRespawn")
	dropTag(target)
end

-- Puts every surviving creature back on its spot, after a loss or an interrupted strike.
function Targets.resetAll()
	local gone = {}
	for _, target in byId do
		if target.engaged and target.expired then
			table.insert(gone, target)
		elseif target.alive then
			target.engaged = false
			stop(target, restFor())
			apply(target)
		end
	end
	for _, target in gone do
		discard(target)
	end
end

function Targets.addRare(rare: any, position: Vector3)
	local target = newTarget(rare.species, nil, rare)
	target.position = position
	table.insert(queue, 1, target)
end

-- One that is being struck stays until the strike lets go of it.
function Targets.removeRare(id: string)
	local target = byId[id]
	if not target or not target.rare then
		return
	end
	if target.engaged then
		target.expired = true
		return
	end
	discard(target)
end

return Targets
