--!strict
-- Pieces only some regions have: stairs over the plain ramps, and a great building behind the boss arena.
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))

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
		put(behind.seg, CFrame.new(Layout.arena(id) + Vector3.new(0, behind.up, -behind.back)) * CFrame.Angles(0, math.pi, 0), behind.scale)
	end
end

-- True when a player at world position z stands in front of the real palace, so the one in the far skyline must go.
function RegionExtras.hidesSummit(look: Extras, id: string, z: number): boolean
	return look.behind ~= nil and z < Layout.region(id).z
end

return RegionExtras
