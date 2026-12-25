--!strict
-- Where everything stands. The road climbs towards -Z: village (+Z), plaza (0), then the regions, five steps each.
-- Every step, plot and arena is flat, because the fight scenes assume level ground around the creature.
local Layout = {}
local V = Vector3.new

Layout.SPAWN = CFrame.lookAt(V(0, 4, 12), V(0, 4, -100))
Layout.PLAZA_RADIUS = 46

-- Farm village, behind the plaza: four plots on each side of the lantern road, all facing it.
Layout.PLOT_COUNT = 8
Layout.PLOT_SIZE = V(64, 1, 64)
Layout.ROAD_WIDTH = 28
Layout.VILLAGE_END = 372
function Layout.plot(i: number): CFrame
	local side = if i % 2 == 1 then -1 else 1
	local z = 96 + math.floor((i - 1) / 2) * 74
	return CFrame.lookAt(V(side * 52, 0, z), V(0, 0, z))
end

Layout.SHOP = CFrame.lookAt(V(-32, 0, -8), V(0, 0, 4))
Layout.BOOK = CFrame.lookAt(V(32, 0, -8), V(0, 0, 4))
Layout.BELL = CFrame.lookAt(V(31, 0, 22), V(0, 0, 8))
Layout.BOARD = CFrame.lookAt(V(-31, 0, 22), V(0, 0, 8))

-- Regions
Layout.HALF_WIDTH = 100 -- cliffs stand here on both sides
Layout.STEPS = 5
Layout.STEP_LENGTH = 78
Layout.RAMP_LENGTH = 16
Layout.RAMP_WIDTH = 34
Layout.RISE = 6
Layout.ARENA_RADIUS = 74
local PITCH = Layout.STEP_LENGTH + Layout.RAMP_LENGTH
Layout.REGION_LENGTH = PITCH * Layout.STEPS + Layout.RAMP_LENGTH + Layout.ARENA_RADIUS * 2 + 20
Layout.REGION_RISE = Layout.RISE * (Layout.STEPS + 1)

export type Region = { id: string, z: number, y: number }
-- z, y = where the region's first ramp starts.
Layout.REGIONS = {
	{ id = "Forest", z = -Layout.PLAZA_RADIUS, y = 0 },
} :: { Region }

function Layout.region(id: string): Region
	for _, r in Layout.REGIONS do
		if r.id == id then
			return r
		end
	end
	error(`no region {id}`)
end

-- The flat ground of step k (1 = nearest the plaza): centre at ground height, and half extents.
function Layout.step(regionId: string, k: number): (Vector3, Vector3)
	local r = Layout.region(regionId)
	return V(0, r.y + Layout.RISE * k, r.z - Layout.RAMP_LENGTH - Layout.STEP_LENGTH / 2 - (k - 1) * PITCH), V(Layout.HALF_WIDTH, 0, Layout.STEP_LENGTH / 2)
end

-- Where the herd of step k may walk: clear of the cliffs, the ramps and the trees along the edge.
function Layout.herd(regionId: string, k: number): (Vector3, Vector3)
	local at = Layout.step(regionId, k)
	return at, V(66, 0, 24)
end

-- The gate in front of the boss arena, facing the players who walk up to it.
function Layout.gate(regionId: string): CFrame
	local r = Layout.region(regionId)
	return CFrame.new(0, r.y + Layout.REGION_RISE, r.z - PITCH * Layout.STEPS - Layout.RAMP_LENGTH - 4) * CFrame.Angles(0, math.pi, 0)
end

function Layout.arena(regionId: string): Vector3
	return Layout.gate(regionId).Position - V(0, 0, 6 + Layout.ARENA_RADIUS)
end

-- Feet of the boss, looking at the gate.
function Layout.boss(regionId: string): CFrame
	local at = Layout.arena(regionId) - V(0, 0, 18)
	return CFrame.lookAt(at, at + V(0, 0, 1))
end

-- Ground height under a point on the road, ramps included.
function Layout.ground(at: Vector3): number
	for _, r in Layout.REGIONS do
		local into = r.z - at.Z
		if into > 0 then
			local k = math.min(math.floor(into / PITCH), Layout.STEPS)
			local along = into - k * PITCH
			if along >= Layout.RAMP_LENGTH then
				return r.y + (k + 1) * Layout.RISE
			end
			local climbed = if math.abs(at.X) <= Layout.RAMP_WIDTH / 2 then along / Layout.RAMP_LENGTH else 0
			return r.y + (k + climbed) * Layout.RISE
		end
	end
	return 0
end

-- The level rectangle a fight at `at` has to stay in: centre and half extents, clear of ramps, drops and the trees
-- along the cliffs. nil off the road.
function Layout.fightRoom(at: Vector3): (Vector3?, Vector3?)
	for _, r in Layout.REGIONS do
		for k = 1, Layout.STEPS do
			local centre, half = Layout.step(r.id, k)
			if math.abs(at.Z - centre.Z) <= half.Z then
				return centre, V(82, 0, half.Z - 1.5)
			end
		end
		local arena = Layout.arena(r.id)
		if math.abs(at.Z - arena.Z) <= Layout.ARENA_RADIUS then
			return arena, V(66, 0, 66)
		end
	end
	return nil, nil
end

-- The direction nearest to `wanted` in which a fight around `at` has `ahead` studs of level ground in front of the
-- creature and `behind` studs at its back.
function Layout.fightFacing(at: Vector3, wanted: Vector3, ahead: number, behind: number): Vector3
	local centre, half = Layout.fightRoom(at)
	if not centre or not half then
		return wanted
	end
	local function outside(p: Vector3): number
		return math.max(0, math.abs(p.X - centre.X) - half.X) + math.max(0, math.abs(p.Z - centre.Z) - half.Z)
	end
	local best, least = wanted, math.huge
	for turn = 0, 180, 10 do
		for _, side in { 1, -1 } do
			local dir = CFrame.Angles(0, math.rad(turn * side), 0) * wanted
			local over = outside(at + dir * ahead) + outside(at - dir * behind)
			if over < least - 0.01 then
				best, least = dir, over
			end
		end
		if least <= 0 then
			break
		end
	end
	return best
end

return Layout
