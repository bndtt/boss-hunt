--!strict
-- Pieces only some regions have: stairs over the plain ramps, and a great building behind the boss arena.
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))
local RegionLook = require(script.Parent:WaitForChild("RegionLook"))

export type Extras = { stairs: string?, behind: { seg: string, back: number, up: number, scale: number }? }
local RegionExtras = {}

-- put(seg, at, scale) places one piece of the region's own mesh file.
function RegionExtras.place(look: Extras, id: string, put: (string, CFrame, number) -> ())
	local r = Layout.region(id)
	if look.stairs then
		for k = 0, Layout.STEPS do
			put(look.stairs, CFrame.new(0, r.y + k * Layout.RISE, r.z - k * (Layout.STEP_LENGTH + Layout.RAMP_LENGTH)), 1)
		end
	end
	local behind = look.behind
	if behind then
		local arena = Layout.arena(id)
		if id == Layout.REGIONS[#Layout.REGIONS].id then
			put(behind.seg, CFrame.new(arena + Vector3.new(0, behind.up, -behind.back)) * CFrame.Angles(0, math.pi, 0), behind.scale)
		else
			-- the road goes on where it would stand, so it stands beside the arena and looks down on it
			local at = arena + Vector3.new(-behind.back - 110, behind.up, 0)
			put(behind.seg, CFrame.lookAt(at, Vector3.new(arena.X, at.Y, arena.Z)), behind.scale)
		end
	end
end

-- True when the palace and its white mountain in the far skyline must go: a player at world position z stands in front of
-- the real one, or in a region that has a sky of its own. look and id are those of the last region.
function RegionExtras.hidesSummit(look: Extras, id: string, z: number): boolean
	for i = #Layout.REGIONS, 1, -1 do
		if z < Layout.REGIONS[i].z then
			local here = RegionLook.of(Layout.REGIONS[i].id)
			if here and here.mood.clock then
				return true
			end
			break
		end
	end
	return look.behind ~= nil and z < Layout.region(id).z
end

return RegionExtras
