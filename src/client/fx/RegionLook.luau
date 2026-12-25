--!strict
-- How each region looks, one plain table per region in fx/regions/<Region>.luau. The ground the server lays is in
-- shared/regions/<Region>.luau. Nothing here loads a model: fx/Regions decides when that happens.
local folder = script.Parent:WaitForChild("regions")

-- One step of the road. low = small plants, spread over the ground; a name listed twice is picked twice as often.
export type Step = { tall: { string }, low: { string }, big: { string } }
-- clock and brightness: only for a region with a time of day of its own.
-- Roblox ignores air, decay, haze and density unless Lighting holds a Sky. sky puts one there: "paper" = plain white,
-- "day" = the usual blue. Without it the air stays perfectly clear, which is how every other region was made to look.
export type Mood = { sky: string?, ambient: Color3, outdoor: Color3, air: Color3, decay: Color3, haze: number, density: number, clock: number?, brightness: number? }
-- Something far off beside the road that is seen from the plaza on. ahead and up count from where the region begins.
export type Far = { seg: string, x: number, up: number, ahead: number, yaw: number, scale: number }
export type Look = {
	asset: string, -- the mesh file every name below is a piece of
	steps: { Step }, -- five, nearest the plaza first
	cliffs: { string }, -- two
	ledge: string, -- the face of a step, 26 studs wide
	lamp: string,
	far: { string }, -- behind the cliffs
	small: number, -- how many low plants a step gets
	flat: { string }?, -- pieces that cast no shadow
	skyline: { Far }?,
	gate: { asset: string, lit: Color3 }, -- lit = the colour of a lit seal and of the veil that leads into this region
	mood: Mood,
	stairs: string?, -- laid over every ramp
	behind: { seg: string, back: number, up: number, scale: number }?, -- a building past the boss arena, see fx/RegionExtras
	water: any?, -- see fx/Water
}

local RegionLook = {}
local known: { [string]: Look } = {}

-- nil for a region nobody has drawn yet.
function RegionLook.of(id: string): Look?
	if not known[id] then
		local file = folder:FindFirstChild(id)
		if file then
			known[id] = (require :: any)(file)
		end
	end
	return known[id]
end

return RegionLook
