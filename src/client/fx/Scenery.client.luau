-- Dresses the world with the Blender scenery. Nothing here can be touched, so it stays on this client.
local Players = game:GetService("Players")
local ui = script.Parent.Parent:WaitForChild("ui")
local Art, Format = require(ui:WaitForChild("Art")), require(ui:WaitForChild("Format"))
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))
local Mesh = require(script.Parent:WaitForChild("Mesh"))
local RegionExtras = require(script.Parent:WaitForChild("RegionExtras"))
local RegionLook = require(script.Parent:WaitForChild("RegionLook"))
local Regions = require(script.Parent:WaitForChild("Regions"))

local V = Vector3.new
local rnd = Random.new(11)
local root = Instance.new("Folder")
root.Name = "Scenery"
root.Parent = workspace
local summit = Instance.new("Folder")
summit.Name = "Summit"
summit.Parent = root
local signs: { [number]: { picture: ImageLabel, name: TextLabel, owner: Player? } } = {}

-- Pieces that cast no shadow.
local FLAT = { ["Landmarks/peak1"] = true, ["Landmarks/peak2"] = true, ["Landmarks/palace"] = true, ["Scenery/fence"] = true, ["Scenery/cloud"] = true }
for _, r in Layout.REGIONS do
	local look = RegionLook.of(r.id)
	for _, seg in look and look.flat or {} do
		FLAT[(look :: any).asset .. "/" .. seg] = true
	end
end

-- Everything is first worked out as a list, in a fixed order, and put in place when its models are there. So the world
-- looks the same whichever region loads first, and a region that was cleared comes back exactly as it was.
type Put = { asset: string, seg: string, cf: CFrame, scale: number, parent: Instance }
type Plan = { Put | () -> () }
local plan: Plan = {}
local function put(asset: string, seg: string, cf: CFrame, scale: number?, parent: Instance?)
	table.insert(plan, { asset = asset, seg = seg, cf = cf, scale = scale or 1, parent = parent or root })
end
local function deco(seg: string, at: Vector3, scale: number?, yaw: number?)
	put("Scenery", seg, CFrame.new(at) * CFrame.Angles(0, yaw or rnd:NextNumber(0, 6.28), 0), scale)
end
local putFrom = put
local function pick(list: { string }): string
	return list[rnd:NextInteger(1, #list)]
end

local function plaza()
	put("Landmarks", "smith", Layout.SHOP)
	put("Landmarks", "book", Layout.BOOK)
	put("Landmarks", "bell", Layout.BELL)
	put("Landmarks", "board", Layout.BOARD)
	-- the list of the richest farms is drawn on this by Game/Board
	table.insert(plan, function()
		local face = Instance.new("Part")
		face.Name = "BoardFace"
		face.Anchored, face.CanCollide, face.CanQuery, face.CanTouch, face.Transparency = true, false, false, false, 1
		face.Size, face.CFrame = V(13, 6.4, 0.1), Layout.BOARD * CFrame.new(0, 6.6, -0.45)
		face.Parent = root
	end)
	deco("torii", V(0, 0, -44), 1, 0)
	deco("torii", V(0, 0, 50), 0.9, math.pi)
	for _, s in { -1, 1 } do
		deco("lantern", V(s * 20, 0.1, -42), 1.1, 0)
		deco("lantern", V(s * 19, 0.1, 47), 1, 0)
		deco("blossom", V(s * 54, 0, -30), 1.35)
		deco("blossom", V(s * 58, 0, 14), 1.15)
		deco("maple", V(s * 72, 0, -14), 1.2)
		deco("bush", V(s * 48, 0, -8), 1)
		deco("rock1", V(s * 66, 0, 34), 1.1)
	end
end

-- Whose farm this is: their picture and name on a board by the gate.
local function signFace(index: number, cf: CFrame)
	local face = Instance.new("Part")
	face.Anchored, face.CanCollide, face.CanQuery, face.CanTouch, face.Transparency = true, false, false, false, 1
	face.Size, face.CFrame = V(8.2, 4.4, 0.1), cf * CFrame.new(0, 4.1, -0.32)
	face.Parent = root
	local gui = Instance.new("SurfaceGui")
	gui.Face, gui.LightInfluence, gui.MaxDistance = Enum.NormalId.Front, 0.4, 160
	gui.SizingMode, gui.CanvasSize = Enum.SurfaceGuiSizingMode.FixedSize, Vector2.new(410, 220)
	gui.Parent = face
	local picture = Instance.new("ImageLabel")
	picture.BackgroundTransparency, picture.Position, picture.Size = 1, UDim2.fromScale(0.03, 0.1), UDim2.fromScale(0.42, 0.8)
	picture.Parent = gui
	local name = Instance.new("TextLabel")
	name.BackgroundTransparency, name.Position, name.Size = 1, UDim2.fromScale(0.47, 0.12), UDim2.fromScale(0.5, 0.42)
	name.Font, name.Text, name.TextScaled, name.TextColor3 = Enum.Font.FredokaOne, "", true, Color3.fromRGB(255, 232, 190)
	name.Parent = gui
	local coin = Instance.new("ImageLabel")
	coin.BackgroundTransparency, coin.Position, coin.Size, coin.Visible = 1, UDim2.fromScale(0.47, 0.56), UDim2.fromScale(0.16, 0.3), false
	Art.set(coin, "coin")
	coin.Parent = gui
	local gold = name:Clone()
	gold.Position, gold.Size, gold.TextColor3 = UDim2.fromScale(0.64, 0.58), UDim2.fromScale(0.34, 0.26), Color3.fromRGB(255, 200, 56)
	gold.TextXAlignment = Enum.TextXAlignment.Left
	gold.Parent = gui
	signs[index] = { picture = picture, name = name, coin = coin, gold = gold, owner = nil }
end
local function sign(index: number, cf: CFrame)
	put("Landmarks", "board", cf, 0.62)
	table.insert(plan, function()
		signFace(index, cf)
	end)
end

local function label()
	local owners = {}
	for _, p in Players:GetPlayers() do
		local plot = p:GetAttribute("Plot")
		if plot then
			owners[plot] = p
		end
	end
	for index, s in signs do
		local p = owners[index]
		if s.owner ~= p then
			s.owner = p
			s.name.Text = if p then p.DisplayName else ""
			s.picture.Image = if p then `rbxthumb://type=AvatarHeadShot&id={p.UserId}&w=150&h=150` else ""
		end
		local rate = p and p:GetAttribute("FarmGold") or 0
		s.coin.Visible = rate > 0
		s.gold.Text = if rate > 0 then `{Format.short(rate)}/s` else ""
	end
end

local function village()
	for i = 1, Layout.PLOT_COUNT do
		local cf, s = Layout.plot(i), Layout.PLOT_SIZE.X / 2
		for e = -s + 4, s - 4, 8 do
			put("Scenery", "fence", cf * CFrame.new(e, 0, s))
			put("Scenery", "fence", cf * CFrame.new(s, 0, e) * CFrame.Angles(0, math.pi / 2, 0))
			put("Scenery", "fence", cf * CFrame.new(-s, 0, e) * CFrame.Angles(0, math.pi / 2, 0))
			if math.abs(e) > 8 then
				put("Scenery", "fence", cf * CFrame.new(e, 0, -s))
			end
		end
		-- a lamp on each side of the farm's entrance and one on the border to the next farm
		for _, z in { -10, 10, 37 } do
			local x = if cf.X > 0 then 1 else -1
			put("Scenery", "paperlamp", CFrame.new(x * 15.5, 0, cf.Z + z) * CFrame.Angles(0, if x == 1 then math.pi else 0, 0), 1.1)
		end
		sign(i, cf * CFrame.new(-19, 0, -s - 1.5))
		local out = if cf.X > 0 then 1 else -1
		for j = -1, 1 do
			deco(pick({ "blossom", "blossom", "maple", "pine2" }), V(out * rnd:NextNumber(102, 122), 0, cf.Z + j * 26 + rnd:NextNumber(-6, 6)), rnd:NextNumber(1, 1.5))
			deco(pick({ "pine1", "pine2" }), V(out * rnd:NextNumber(136, 190), 0, cf.Z + j * 26 + rnd:NextNumber(-8, 8)), rnd:NextNumber(1, 1.6))
		end
	end
	-- round the world boss's ground, never on it: everyone fights there with the camera behind them
	local edge = Layout.WORLD_BOSS.Position.Z + Layout.WORLD_ARENA
	for z = Layout.VILLAGE_END + 14, edge, 17 do
		for _, side in { -1, 1 } do
			deco(pick({ "pine1", "pine2", "blossom", "maple" }), V(side * rnd:NextNumber(84, 104), 0, z + rnd:NextNumber(-5, 5)), rnd:NextNumber(1.1, 1.7))
			deco(pick({ "pine1", "pine2" }), V(side * rnd:NextNumber(118, 170), 0, z + rnd:NextNumber(-8, 8)), rnd:NextNumber(1.2, 1.8))
		end
	end
	for x = -100, 100, 18 do
		deco(pick({ "pine1", "pine2", "blossom" }), V(x + rnd:NextNumber(-5, 5), 0, edge + rnd:NextNumber(8, 40)), rnd:NextNumber(1.2, 1.9))
	end
	deco("torii", V(0, 0, Layout.VILLAGE_END - 2), 1, 0)
end

local function region(id: string)
	local set = assert(RegionLook.of(id), id)
	local function put(_: string, seg: string, cf: CFrame, scale: number?)
		return putFrom(set.asset, seg, cf, scale)
	end
	local function deco(seg: string, at: Vector3, scale: number?, yaw: number?)
		putFrom(set.asset, seg, CFrame.new(at) * CFrame.Angles(0, yaw or rnd:NextNumber(0, 6.28), 0), scale)
	end
	local w = Layout.HALF_WIDTH
	for k = 1, Layout.STEPS do
		local at, half = Layout.step(id, k)
		local theme = set.steps[k]
		for _, s in { -1, 1 } do
			for j = -1, 1 do
				local z = at.Z - 8 + j * 32 + rnd:NextNumber(-3, 3)
				local pos = V(s * (w + 11), at.Y - 1, z)
				put("Scenery", set.cliffs[(j + k) % 2 + 1], CFrame.lookAt(pos, pos - V(s, 0, 0)), rnd:NextNumber(0.85, 1.1))
				deco(pick(set.far), V(s * rnd:NextNumber(136, 200), at.Y, z), rnd:NextNumber(1.3, 1.9))
			end
			for j = 0, 3 do
				deco(pick(theme.tall), V(s * rnd:NextNumber(76, 92), at.Y, at.Z + half.Z - 8 - j * 21 + rnd:NextNumber(-5, 5)), rnd:NextNumber(0.85, 1.25))
			end
			-- the face of the step, with the ramp left open
			for x = 31, w, 26 do
				put("Scenery", set.ledge, CFrame.new(s * x, at.Y - Layout.RISE - 0.15, at.Z + half.Z + 0.6) * CFrame.Angles(0, math.pi, 0), 0.98)
			end
			deco(set.lamp, V(s * 20, at.Y, at.Z + half.Z - 3), 0.95, 0)
			deco(pick(theme.big), V(s * rnd:NextNumber(66, 78), at.Y, at.Z + rnd:NextNumber(-30, 30)), rnd:NextNumber(0.8, 1.2))
		end
		for _ = 1, set.small do
			local x = rnd:NextNumber(13, 97) * (if rnd:NextNumber() < 0.5 then -1 else 1)
			deco(pick(theme.low), V(x, at.Y, at.Z + rnd:NextNumber(-half.Z, half.Z)), rnd:NextNumber(0.7, 1.25))
		end
	end
	local a, gate = Layout.arena(id), Layout.gate(id)
	-- the ring round the arena stays open for whatever follows it: the next region, or the region's own palace
	local closed = id == Layout.REGIONS[#Layout.REGIONS].id and not set.behind
	RegionExtras.place(set :: any, id, function(seg, cf, scale)
		put("Scenery", seg, cf, scale)
	end)
	for _, s in { -1, 1 } do
		for x = 31, w, 26 do
			put("Scenery", set.ledge, CFrame.new(s * x, a.Y - Layout.RISE - 0.15, gate.Z + 4.6) * CFrame.Angles(0, math.pi, 0), 0.98)
		end
		for i, x in { 52, 88 } do
			put("Scenery", set.cliffs[i], CFrame.new(s * x, a.Y - 1, gate.Z - 8) * CFrame.Angles(0, math.pi, 0), 1)
		end
	end
	for i = 0, 15 do
		local t = i / 16 * math.pi * 2
		local dir = V(math.cos(t), 0, math.sin(t))
		-- open towards the gate, and towards the next region if there is one
		if dir.Z < 0.86 and (dir.Z > -0.95 or closed) then
			local pos = a + dir * (Layout.ARENA_RADIUS + 20) - V(0, 1, 0)
			put("Scenery", set.cliffs[i % 2 + 1], CFrame.lookAt(pos, V(a.X, pos.Y, a.Z)), 0.95)
			deco(set.lamp, a + dir * (Layout.ARENA_RADIUS - 8), 1.2)
			-- not where the next region begins
			if dir.Z > -0.6 or closed then
				deco(pick(set.far), a + dir * (Layout.ARENA_RADIUS + rnd:NextNumber(46, 90)), rnd:NextNumber(1.5, 2.1))
			end
		end
	end
end

-- The road goes on: peaks around, and the palace glowing at the summit from the first minute.
local function skyline()
	-- the summit always stands beyond the last region, and grows with the distance so it looks the same from the plaza
	local far = Layout.ROAD_END - 480
	local grow = far / -1180
	put("Landmarks", "palace", CFrame.new(0, 250 * grow, far) * CFrame.Angles(0, math.pi, 0), 1.9 * grow, summit)
	put("Landmarks", "peak1", CFrame.new(0, -20, far - 50 * grow), 1.75 * grow, summit)
	for _, r in Layout.REGIONS do
		local look = RegionLook.of(r.id)
		for _, f in look and look.skyline or {} do
			put((look :: any).asset, f.seg, CFrame.new(f.x, r.y + f.up, r.z - f.ahead) * CFrame.Angles(0, f.yaw, 0), f.scale)
		end
	end
	for i, q in { { -620, -700, 1.7 }, { 640, -640, 1.5 }, { -700, -160, 1.3 }, { 720, -80, 1.4 }, { -640, 420, 1.4 }, { 660, 480, 1.2 }, { -260, 880, 1.5 }, { 280, 900, 1.6 } } do
		put("Landmarks", if i % 2 == 0 then "peak1" else "peak2", CFrame.new(q[1], -20, q[2]) * CFrame.Angles(0, i * 1.7, 0), q[3])
	end
	for i = 1, 16 do
		local t = i / 16 * math.pi * 2
		deco("cloud", V(math.cos(t) * rnd:NextNumber(420, 620), rnd:NextNumber(120, 240), -260 + math.sin(t) * rnd:NextNumber(620, 820)), rnd:NextNumber(2, 4))
	end
	for i = 1, 5 do
		deco("cloud", V(rnd:NextNumber(-170, 170) * grow, rnd:NextNumber(205, 260) * grow, far + 120 * grow + rnd:NextNumber(-30, 30)), rnd:NextNumber(1.6, 2.8) * grow)
	end
end

-- Each part of the world is placed once all its models are there, whatever the others are waiting for. region = placed only
-- while the player is near enough, see fx/Regions.
type Job = { plan: Plan, needs: { string }, region: string?, items: { Instance }?, retryAt: number }
local jobs: { Job } = {}
local function draw(needs: { string }, make: () -> (), region: string?)
	plan = {}
	make()
	table.insert(jobs, { plan = plan, needs = needs, region = region, items = nil, retryAt = 0 })
end
-- In this order, which decides every random number.
draw({ "Landmarks", "Scenery" }, plaza)
for _, r in Layout.REGIONS do
	local look = RegionLook.of(r.id)
	if look then
		draw({ "Scenery", look.asset }, function()
			region(r.id)
		end, r.id)
	end
end
draw({ "Landmarks", "Scenery" }, skyline)
draw({ "Landmarks", "Scenery" }, village)
-- the skyline is placed last: it waits for pieces of regions that are not loaded yet
table.insert(jobs, table.remove(jobs, #jobs - 1) :: Job)

local placed = 0
local function ready(job: Job): boolean
	for _, name in job.needs do
		if not Mesh.ready(name) then
			return false
		end
	end
	return true
end

local function place(job: Job)
	local items: { Instance } = {}
	local pieces: { [string]: { any } } = {}
	-- all of them before the first is placed, so a failed load leaves nothing half built
	for _, item in job.plan do
		if type(item) == "table" then
			local key = item.asset .. "/" .. item.seg
			pieces[key] = pieces[key] or Mesh.segment(item.asset, item.seg)
		end
	end
	for index, item in job.plan do
		if type(item) == "function" then
			item()
		else
			local key = item.asset .. "/" .. item.seg
			for _, piece in pieces[key] do
				local p = piece.part:Clone()
				p.Size = piece.size * item.scale
				p.CFrame = item.cf * CFrame.new(piece.center * item.scale)
				p.CastShadow = piece.mat ~= "g" and not FLAT[key]
				p.Parent = item.parent
				table.insert(items, p)
			end
		end
		if index % 60 == 0 then
			task.wait()
		end
	end
	job.items = items
	placed += #job.plan
end

local function clear(job: Job)
	for index, item in job.items or {} do
		item:Destroy()
		if index % 60 == 0 then
			task.wait()
		end
	end
	job.items = nil
	placed -= #job.plan
end

local top = Layout.REGIONS[#Layout.REGIONS].id
local topLook = RegionLook.of(top)
local labelled = -math.huge
while true do
	local waiting = false
	for _, job in jobs do
		local wanted = job.region == nil or Regions.shows(job.region, job.items ~= nil)
		if job.items then
			if not wanted then
				Regions.setDressed(job.region :: string, false)
				clear(job)
			end
		elseif wanted then
			waiting = true
			if ready(job) and os.clock() >= job.retryAt then
				local ok, problem = pcall(place, job)
				if not ok then
					job.retryAt = os.clock() + 2
					warn("[BossHunt] scenery:", problem)
				elseif job.region then
					Regions.setDressed(job.region, true)
				end
			end
		end
	end
	-- nil while something is still to come: the Studio tools wait for it
	workspace:SetAttribute("SceneryReady", if waiting then nil else placed)
	local character = Players.LocalPlayer.Character
	if topLook and character then
		summit.Parent = if RegionExtras.hidesSummit(topLook :: any, top, character:GetPivot().Position.Z) then nil else root
	end
	if os.clock() - labelled >= 2 then
		labelled = os.clock()
		label()
	end
	task.wait(0.2)
end
