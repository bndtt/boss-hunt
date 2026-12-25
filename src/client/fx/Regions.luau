-- Decides when each model is loaded: first what every place needs, then region by region, nearest first, only as far as
-- the player can get in time. Nobody has to ask first: Mesh.get loads whatever is missing at once, ahead of this queue,
-- so a farm resident, a picture or a rare spawn from a far region only appears a moment later.
-- Everything a region needs is worked out from its look, Config and Palette; there is no list to keep.
local Players = game:GetService("Players")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Config = require(shared:WaitForChild("Config")) :: any
local Tune = require(shared:WaitForChild("Tune"))
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local RegionLook = require(script.Parent.RegionLook)

local Regions = {}

-- z = where on the road it is seen. first = seen from afar. late = only on buttons and in the hand, so it can wait.
type Item = { asset: string, z: number, first: boolean?, late: boolean? }
-- A place the player is at, looks at or may jump to. later = by how many studs it stands back behind the others.
export type View = { z: number, later: number? }

local CORE = { "Scenery", "Landmarks", "Fx" }
local LATE, RETRY = 5000, 5

local items: { [string]: { Item } } = {}
for number, entry in Config.regions do
	local id, look = entry.id, RegionLook.of(entry.id)
	if not look then
		warn(`[BossHunt] {id} has no fx/regions/{id}`)
		continue
	end
	local list: { Item } = {}
	local function add(asset: string?, z: number, o: { [string]: boolean }?)
		if asset then
			local item: any = { asset = asset, z = z }
			for k, v in o or {} do
				item[k] = v
			end
			table.insert(list, item)
		end
	end
	local function creature(species: string, z: number)
		add(species, z)
		-- opened a few seconds after the fight with it began
		add(Palette.soul[species] and Palette.soul[species].asset, z)
	end
	local gate = Layout.gate(id).Position.Z
	add(look.asset, Layout.region(id).z, { first = true })
	add(look.gate.asset, gate)
	for step, species in entry.species do
		creature(species, (Layout.herd(id, step)).Z)
	end
	creature(entry.boss, Layout.boss(id).Position.Z)
	add(entry.reward, Layout.boss(id).Position.Z, { late = true })
	for _, weapon in Config.weapons do
		if weapon.price and (weapon.region or Config.regions[1].id) == id then
			add(weapon.id, Layout.region(id).z, { late = true })
		end
	end
	items[id] = list
end

-- How far a place on the road is from a region; 0 inside it.
function Regions.distance(id: string, z: number): number
	local from = Layout.region(id).z
	return math.max(z - from, from - Layout.REGION_LENGTH - z, 0)
end

local function closest(id: string, views: { View }): number
	local best = math.huge
	for _, view in views do
		best = math.min(best, Regions.distance(id, view.z))
	end
	return best
end

-- The region the player is in or nearest to. The first view is the player.
local function home(views: { View }): string
	local best, least = Config.regions[1].id, math.huge
	for _, entry in Config.regions do
		local far = Regions.distance(entry.id, views[1].z)
		if far < least then
			best, least = entry.id, far
		end
	end
	return best
end

-- What to load next, or nil when everything these views need is there or was tried a moment ago.
function Regions.next(views: { View }, missing: (string) -> boolean): string?
	for _, asset in CORE do
		if missing(asset) then
			return asset
		end
	end
	local nearest = home(views)
	local best: string?, least = nil, math.huge
	for id, list in items do
		for _, view in views do
			local far = Regions.distance(id, view.z)
			local near = far <= Tune.get("regionNear") or id == nearest and view == views[1]
			local seen = near or far <= Tune.get("regionScenery")
			for _, item in list do
				if not (if item.first then seen else near) then
					continue
				end
				local score = (if item.first then far - 1 else math.abs(item.z - view.z)) + (view.later or 0) + (if item.late then LATE else 0)
				if score < least and missing(item.asset) then
					best, least = item.asset, score
				end
			end
		end
	end
	return best
end

-- The jump by the shrine button is one tap away, so its region is loaded once everything nearer is there.
local shrine: string? = nil
-- Where a jump that is waiting will land.
local visiting: string? = nil

local function views(): { View }
	local character = Players.LocalPlayer.Character
	local at = if character then character:GetPivot().Position else Layout.SPAWN.Position
	local list: { View } = { { z = at.Z } }
	local eye = workspace.CurrentCamera and workspace.CurrentCamera.CFrame.Position
	-- the camera of a photo or a far shot; souls are opened high above the world, which is no place on the road
	if eye and eye.Y < 1000 then
		table.insert(list, { z = eye.Z })
	end
	if visiting then
		table.insert(list, { z = Layout.gate(visiting).Position.Z })
	end
	if shrine then
		table.insert(list, { z = Layout.gate(shrine).Position.Z, later = 3000 })
	end
	return list
end

function Regions.setShrine(id: string?)
	shrine = if id and items[id] then id else nil
end

-- Whether the scenery of a region should stand, given whether it does now. Only the placed copies are ever taken away
-- again (thousands of parts; on phones). The models stay: all of a region's are a few megabytes, making them again would
-- cost a phone a hitch each time, and farms, the book and the shop go on using them.
function Regions.shows(id: string, now: boolean): boolean
	local at = views()
	local far = closest(id, at)
	if far <= Tune.get("regionScenery") or id == home(at) then
		return true
	end
	local leave = Tune.get("regionLeave")
	return now and (leave == 0 or far < math.max(leave, Tune.get("regionScenery") + 60))
end

-- Whether all models are there that a gate shows: its own and its five creatures.
function Regions.gateReady(id: string): boolean
	for _, asset in Regions.gateNeeds(id) do
		if not Mesh.ready(asset) then
			return false
		end
	end
	return true
end
function Regions.gateNeeds(id: string): { string }
	for _, entry in Config.regions do
		local look = RegionLook.of(id)
		if entry.id == id and look then
			return { look.gate.asset, table.unpack(entry.species) }
		end
	end
	return { "Scenery" }
end

-- Set by the scenery and the gates when they have been placed.
local dressed: { [string]: boolean } = {}
local gated: { [string]: boolean } = {}
function Regions.setDressed(id: string, value: boolean)
	dressed[id] = value
end
function Regions.setGated(id: string)
	gated[id] = true
end

-- Whether the player would find a region's gate complete.
function Regions.ready(id: string): boolean
	return items[id] == nil or dressed[id] == true and gated[id] == true
end

-- Before a jump there. Yields until the region stands, at most `limit` seconds: what is still missing then appears later.
function Regions.visit(id: string, limit: number)
	if not items[id] then
		return
	end
	visiting = id
	local deadline = os.clock() + limit
	while not Regions.ready(id) and visiting == id and os.clock() < deadline do
		task.wait()
	end
	if visiting == id then
		visiting = nil
	end
end

-- For a creature that is about to be needed, wherever it lives. Does not yield.
function Regions.prepare(species: string)
	local soul = Palette.soul[species]
	for _, asset in { species, if soul then soul.asset else species } do
		if not Mesh.ready(asset) then
			task.spawn(pcall, Mesh.get, asset)
		end
	end
end

local started = false
local retryAt: { [string]: number } = {}
local function missing(asset: string): boolean
	return not Mesh.ready(asset) and (retryAt[asset] or 0) <= os.clock()
end

function Regions.start()
	if started then
		return
	end
	started = true
	task.spawn(function()
		while true do
			local at = views()
			local asset = Regions.next(at, missing)
			if asset then
				local ok, problem = pcall(Mesh.get, asset, true)
				if not ok then
					retryAt[asset] = os.clock() + RETRY
					warn("[BossHunt]", problem)
				end
				task.wait()
			else
				-- the Studio tools wait for this
				workspace:SetAttribute("FxReady", true)
				task.wait(0.25)
			end
		end
	end)
end

return Regions
