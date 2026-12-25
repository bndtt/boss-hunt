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

return Layout
