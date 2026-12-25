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
	return {
		catch = catch,
		creature = creature,
		position = position,
		facing = facing,
		goal = nil,
		rest = random:NextNumber(0.8, 2.5),
	}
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
	local length = Tune.get("farmWalkSpeed") * math.sqrt(scaleOf(walker.catch)) * dt
	if offset.Magnitude <= length then
		walker.goal = nil
		walker.rest = restFor()
		Fx.creature(walker.creature, "play", "idle")
		return
	end
	local direction = offset.Unit
	walker.facing = walker.facing:Lerp(direction, math.min(1, dt * 6))
	walker.position += direction * length
	Fx.creature(walker.creature, "setCFrame", CFrame.lookAt(walker.position, walker.position + walker.facing))
end

-- Stops where it is, for a giant that is no longer going to be moved.
function Wander.stand(walker: Walker)
	walker.goal = nil
	walker.rest = restFor()
	Fx.creature(walker.creature, "play", "idle")
end

return Wander
