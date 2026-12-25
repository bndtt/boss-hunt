-- The feeling of being under water: rays of light, rising bubbles and schools of fish. A small, fixed number of them
-- goes along with the player through every region whose look has `water`; nothing exists anywhere else.
local Players = game:GetService("Players")
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local Clock = require(script.Parent:WaitForChild("Clock"))
local Mesh = require(script.Parent:WaitForChild("Mesh"))
local Stage = require(script.Parent:WaitForChild("Stage"))

type Water = { ray: Color3, bubble: Color3, fish: string }
type Wet = { region: Layout.Region, asset: string, water: Water }
type Bubble = { part: Part, column: number, rise: number, clear: number }
type Ray = { beam: Beam, top: Attachment, foot: Attachment, x: number, z: number, lean: Vector3, beat: number }
type School = { part: BasePart, center: Vector3, side: number, z: number, turn: number }
type Column = { x: number, z: number, at: Vector3 }

local V = Vector3.new
local COLUMN, TOP = 4, 26 -- bubbles in a column, and how high they rise
local BOX, ROAD = 84, 220 -- bubbles repeat every BOX studs around the player, rays and fish every ROAD studs along the road

local wet: { Wet } = {}
local looks = script.Parent:FindFirstChild("regions")
for _, r in Layout.REGIONS do
	local file = looks and looks:FindFirstChild(r.id)
	local look = file and (require :: any)(file)
	if look and look.water then
		table.insert(wet, { region = r, asset = look.asset, water = look.water })
	end
end
if #wet == 0 then
	return
end

local function near(base: number, to: number, period: number): number
	return base + math.round((to - base) / period) * period
end

-- Returns a step for every frame and a function that takes everything away.
local function fill(place: Wet, rays: number, bubbles: number, schools: number): ((Vector3) -> (), () -> ())
	local rnd = Random.new(4)
	local folder = Instance.new("Folder")
	folder.Name = "Water"
	local holder = Instance.new("Part")
	holder.Anchored, holder.CanCollide, holder.CanQuery, holder.CanTouch, holder.Transparency = true, false, false, false, 1
	holder.Size, holder.CFrame = V(1, 1, 1), CFrame.new()
	holder.Parent = folder

	local shafts: { Ray } = {}
	for i = 1, rays do
		local beam, top, foot = Instance.new("Beam"), Instance.new("Attachment"), Instance.new("Attachment")
		top.Parent, foot.Parent = holder, holder
		beam.Attachment0, beam.Attachment1 = top, foot
		beam.FaceCamera, beam.Segments, beam.LightEmission, beam.LightInfluence = true, 1, 1, 0
		beam.Color = ColorSequence.new(place.water.ray)
		beam.Parent = holder
		-- beside the path: straight in front of the player they would veil the creatures
		local side = if i % 2 == 0 then 1 else -1
		table.insert(shafts, { beam = beam, top = top, foot = foot, x = side * rnd:NextNumber(34, 92), z = (i - 0.5) / rays * ROAD, lean = V(rnd:NextNumber(18, 34), 96, rnd:NextNumber(-12, 12)), beat = rnd:NextNumber(0, 6.28) })
	end

	local columns: { Column } = {}
	local pearls: { Bubble } = {}
	for i = 1, bubbles do
		local c = math.ceil(i / COLUMN)
		if not columns[c] then
			columns[c] = { x = rnd:NextNumber(0, BOX), z = rnd:NextNumber(0, BOX), at = Vector3.zero }
		end
		local p = Instance.new("Part")
		p.Shape, p.Material, p.Color, p.Transparency = Enum.PartType.Ball, Enum.Material.SmoothPlastic, place.water.bubble, 0.45
		p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
		local size = rnd:NextNumber(0.3, 1)
		p.Size = V(size, size, size)
		p.Parent = folder
		table.insert(pearls, { part = p, column = c, rise = (i % COLUMN + rnd:NextNumber(0, 0.7)) / COLUMN * TOP, clear = 0.45 })
	end

	local shoal: { School } = {}
	if schools > 0 then
		local ok, asset = pcall(Mesh.get, place.asset)
		for _, piece in if ok then (asset :: any).pieces else {} do
			if piece.seg == place.water.fish then
				for i = 1, schools do
					local p = piece.part:Clone()
					p.CastShadow = false
					p.Parent = folder
					table.insert(shoal, { part = p, center = piece.center, side = if i % 2 == 0 then 1 else -1, z = (i - 0.5) / schools * ROAD, turn = i * 1.9 })
				end
			end
		end
	end
	folder.Parent = workspace

	local parts: { BasePart }, frames: { CFrame } = {}, {}
	for i, b in pearls do
		parts[i] = b.part
	end
	for i, s in shoal do
		parts[#pearls + i] = s.part
	end
	local light, bright = -1, NumberSequence.new(1)
	local function step(at: Vector3)
		-- a scene has its own light and its cameras stand anywhere, so nothing may hang in front of them
		local parent = if Stage.active then nil else workspace
		if folder.Parent ~= parent then
			folder.Parent = parent
		end
		if not parent then
			return
		end
		local want = Tune.get("waterRayLight")
		if want ~= light then
			light = want
			bright = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.3, 1 - want), NumberSequenceKeypoint.new(1, 1) })
			for _, r in shafts do
				r.beam.Transparency = bright
			end
		end
		local width = Tune.get("waterRayWidth")
		for _, r in shafts do
			local z = near(r.z, at.Z, ROAD)
			local foot = V(r.x, at.Y - 4, z)
			r.foot.Position, r.top.Position = foot, foot + r.lean
			-- narrow at both ends of its stretch of road, where it jumps ahead of the player
			local k = math.min(1, (1 - math.abs(z - at.Z) / (ROAD / 2)) * 4) * (0.72 + 0.28 * math.sin(Clock.t * 0.7 + r.beat))
			r.beam.Width0, r.beam.Width1 = width * 0.45 * k, width * k
		end
		for _, c in columns do
			local x, z = near(c.x, at.X, BOX), near(c.z, at.Z, BOX)
			if x ~= c.at.X or z ~= c.at.Z then
				c.at = V(x, Layout.ground(V(x, 0, z)), z)
			end
		end
		local climb = Tune.get("waterBubbleSpeed") * Clock.dt
		for i, b in pearls do
			b.rise = (b.rise + climb * (0.8 + i % 3 * 0.2)) % TOP
			local foot = columns[b.column].at
			frames[i] = CFrame.new(foot.X + math.sin(b.rise * 0.5 + i) * 0.9, foot.Y + b.rise, foot.Z + math.cos(b.rise * 0.4 + i) * 0.9)
			local clear = if b.rise > TOP - 6 then 0.45 + math.floor((b.rise - TOP + 6) * 2) / 12 * 0.55 else 0.45
			if clear ~= b.clear then
				b.clear, b.part.Transparency = clear, clear
			end
		end
		local swim = Tune.get("waterFishSpeed") * Clock.dt / 30
		for i, s in shoal do
			s.turn += swim
			local a = s.turn * s.side
			local z = near(s.z, at.Z, ROAD)
			local pos = V(s.side * 70 + math.cos(a) * 20, at.Y + 15 + math.sin(s.turn * 1.7) * 3, z + math.sin(a) * 34)
			local ahead = V(-math.sin(a) * 20, 0, math.cos(a) * 34) * s.side
			frames[#pearls + i] = CFrame.lookAt(pos, pos + ahead) * CFrame.new(s.center)
		end
		workspace:BulkMoveTo(parts, frames, Enum.BulkMoveMode.FireCFrameChanged)
	end
	return step, function()
		folder:Destroy()
	end
end

local function here(): (Wet?, Vector3)
	local character = Players.LocalPlayer.Character
	local at = if character then character:GetPivot().Position else Vector3.zero
	for _, place in wet do
		if character and at.Z < place.region.z and at.Z > place.region.z - Layout.REGION_LENGTH then
			return place, at
		end
	end
	return nil, at
end

local now, stop: (() -> ())? = "", nil
while true do
	local place = here()
	local rays, bubbles, schools = Tune.get("waterRays"), Tune.get("waterBubbles"), Tune.get("waterSchools")
	local want = if place then `{place.region.id} {rays} {bubbles} {schools}` else ""
	if want ~= now then
		now = want
		if stop then
			stop()
			stop = nil
		end
		if place then
			local step, clear = fill(place, rays, bubbles, schools)
			local running = Clock.each(function()
				local inside, at = here()
				if inside then
					step(at)
				end
				return nil
			end)
			stop = function()
				running()
				clear()
			end
		end
	end
	task.wait(0.5)
end
