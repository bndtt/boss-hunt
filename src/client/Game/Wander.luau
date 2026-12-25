--!strict
-- Walking about a farm plot, shared by the local farm and the neighbours' farms.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local Fx = require(script.Parent.Fx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Wander = {}

-- the farm size cap on a resident's radius, as in fx/Creatures
local MAX_RADIUS = 24

local random = Random.new()

export type Walker = {
	catch: any,
	creature: any,
	position: Vector3, -- feet
	facing: Vector3,
	goal: Vector3?,
	rest: number,
	pace: number, -- grows with its real size
}

local function scaleOf(catch: any): number
	local size = Data.Config.sizes[catch.size]
	return if size then size.scale else 1
end

-- The radius a resident will have, for choosing its spot before it is built.
function Wander.radius(catch: any): number
	local scale = scaleOf(catch)
	return math.min(MAX_RADIUS, Fx.expectedRadius(catch.species, scale) or 3 * scale)
end

local function restFor(): number
	local low = Tune.get("farmRestMin")
	return random:NextNumber(low, math.max(low, Tune.get("farmRestMax")))
end

local function randomPoint(plot: CFrame, radius: number): Vector3
	local size = Data.Layout.PLOT_SIZE
	local reachX = math.max(0, size.X / 2 - radius - 2)
	local reachZ = math.max(0, size.Z / 2 - radius - 2)
	return plot.Position + Vector3.new(random:NextNumber(-reachX, reachX), 0, random:NextNumber(-reachZ, reachZ))
end

-- The roomiest of a few random points, so that giants do not stand inside each other.
function Wander.openPoint(plot: CFrame, radius: number, walkers: { [any]: any }, self: any): Vector3
	local best, room = plot.Position, -math.huge
	for _ = 1, 8 do
		local point = randomPoint(plot, radius)
		local closest = math.huge
		for _, other in walkers do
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

-- Builds the resident at real size and stands it there. Building can yield.
function Wander.create(catch: any, position: Vector3, facing: Vector3): Walker
	local creature = Fx.buildCreature(catch.species, catch.rarity, catch.size, true)
	Fx.creature(creature, "setCFrame", CFrame.lookAt(position, position + facing))
	Fx.creature(creature, "play", "idle")
	-- the real size, not the caught one: a boss is capped to fit its plot, and would trip along at a Colossal's speed
	local usual = Fx.expectedRadius(catch.species, 1)
	local size = if usual then math.min(scaleOf(catch), Fx.radius(creature) / usual) else scaleOf(catch)
	return {
		catch = catch,
		creature = creature,
		pace = math.sqrt(size),
		position = position,
		facing = facing,
		goal = nil,
		rest = random:NextNumber(0.8, 2.5),
	}
end

-- Turns a level direction towards another by at most this angle.
local function turned(from: Vector3, to: Vector3, most: number): Vector3
	local angle = math.atan2(from.Z * to.X - from.X * to.Z, from:Dot(to))
	local by = math.clamp(angle, -most, most)
	local c, s = math.cos(by), math.sin(by)
	return Vector3.new(from.X * c + from.Z * s, 0, from.Z * c - from.X * s).Unit
end

-- One frame of resting or walking. walkers are the others on the same plot.
function Wander.step(walker: Walker, dt: number, plot: CFrame?, walkers: { [any]: any })
	if walker.rest > 0 then
		walker.rest -= dt
		if walker.rest <= 0 then
			walker.goal = if plot then Wander.openPoint(plot, Fx.radius(walker.creature), walkers, walker) else nil
			Fx.creature(walker.creature, "play", "walk")
		end
		return
	end
	local goal = walker.goal
	local offset = if goal then goal - walker.position else Vector3.zero
	local size = walker.pace
	local speed = Tune.get("farmWalkSpeed") * size
	if offset.Magnitude <= math.max(speed * dt, 0.05) then
		Wander.stand(walker)
		return
	end
	local direction = offset.Unit
	walker.facing = turned(walker.facing, direction, math.rad(Tune.get("farmTurnSpeed")) / size * dt)
	-- it turns first and walks once it faces the way it goes, or it would slide sideways; and it slows down to stop
	local along = math.clamp(walker.facing:Dot(direction) * 5 - 4, 0, 1)
	local pace = math.clamp(offset.Magnitude / (speed * 0.5 + 0.01), 0.3, 1)
	walker.position += direction * math.min(speed * along * pace * dt, offset.Magnitude)
	Fx.creature(walker.creature, "setCFrame", CFrame.lookAt(walker.position, walker.position + walker.facing))
end

-- Stops where it is, for a giant that is no longer going to be moved.
function Wander.stand(walker: Walker)
	walker.goal = nil
	walker.rest = restFor()
	Fx.creature(walker.creature, "play", "idle")
end

return Wander
