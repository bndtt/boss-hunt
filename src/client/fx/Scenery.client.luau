-- Dresses the world with the Blender scenery. Nothing here can be touched, so it stays on this client.
local Players = game:GetService("Players")
local ui = script.Parent.Parent:WaitForChild("ui")
local Art, Format = require(ui:WaitForChild("Art")), require(ui:WaitForChild("Format"))
local Layout = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Layout"))
local Mesh = require(script.Parent:WaitForChild("Mesh"))
local RegionExtras = require(script.Parent:WaitForChild("RegionExtras"))

local V = Vector3.new
local rnd = Random.new(11)
local root = Instance.new("Folder")
root.Name = "Scenery"
root.Parent = workspace
local placed = 0
local signs: { [number]: { picture: ImageLabel, name: TextLabel, owner: Player? } } = {}

local SMALL = { grass = true, flowerA = true, flowerB = true, fern = true, shroom = true, fence = true, ashgrass = true, fireflower = true, drygrass = true, bloom = true, cloud = true, peak1 = true, peak2 = true, palace = true }
local function put(asset: string, seg: string, cf: CFrame, scale: number?, parent: Instance?)
	local k = scale or 1
	for _, piece in Mesh.get(asset).pieces do
		if piece.seg == seg then
			local p = piece.part:Clone()
			p.Size = piece.size * k
			p.CFrame = cf * CFrame.new(piece.center * k)
			p.CastShadow = piece.mat ~= "g" and not SMALL[seg]
			p.Parent = parent or root
		end
	end
	placed += 1
	if placed % 60 == 0 then
		task.wait()
	end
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
	local face = Instance.new("Part")
	face.Name = "BoardFace"
	face.Anchored, face.CanCollide, face.CanQuery, face.CanTouch, face.Transparency = true, false, false, false, 1
	face.Size, face.CFrame = V(13, 6.4, 0.1), Layout.BOARD * CFrame.new(0, 6.6, -0.45)
	face.Parent = root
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
local function sign(index: number, cf: CFrame)
	put("Landmarks", "board", cf, 0.62)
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

-- Every step of the Forest has its own trees, so you can tell where you are without a sign.
local FOREST = {
	{ tall = { "blossom", "blossom", "pine2" }, low = { "grass", "grass", "flowerA", "flowerB", "flowerB" }, big = { "bush", "rock1" } },
	{ tall = { "maple", "maple", "pine2" }, low = { "grass", "fern", "shroom", "shroom" }, big = { "bush", "rock1" } },
	{ tall = { "pine1", "pine1", "pine2" }, low = { "fern", "fern", "grass", "shroom" }, big = { "rock1", "rock2" } },
	{ tall = { "bamboo", "bamboo", "bamboo", "pine2" }, low = { "grass", "fern", "flowerA" }, big = { "bush", "rock1" } },
	{ tall = { "pine1", "rock2", "rock2" }, low = { "fern", "grass", "shroom" }, big = { "rock2", "rock1" } },
}

local DESERT = {
	{ tall = { "palm1", "palm2", "rockD2" }, low = { "drygrass", "drygrass", "drygrass", "bloom" }, big = { "rockD1", "cactus" } },
	{ tall = { "cactus", "rockD2", "rockD2" }, low = { "drygrass" }, big = { "rockD1", "bones", "cactus" } },
	{ tall = { "palm1", "palm1", "palm2" }, low = { "bloom", "bloom", "drygrass" }, big = { "palm2", "pot" } },
	{ tall = { "obelisk", "column", "broken" }, low = { "drygrass", "pot", "drygrass" }, big = { "ruin", "broken" } },
	{ tall = { "column", "obelisk", "column" }, low = { "pot", "drygrass", "drygrass" }, big = { "ruin", "bones" } },
}
local LAVA = {
	{ tall = { "dead1", "dead2", "basalt2" }, low = { "ashgrass", "ashgrass", "fireflower" }, big = { "basalt2", "vent" } },
	{ tall = { "basalt1", "basalt1", "dead2" }, low = { "ashgrass" }, big = { "vent", "vent", "basalt2" } },
	{ tall = { "dead1", "dead1", "dead2" }, low = { "fireflower", "fireflower", "ashgrass" }, big = { "skull", "basalt2" } },
	{ tall = { "crystal", "crystal", "basalt1" }, low = { "ashgrass", "ashgrass", "fireflower" }, big = { "crystal", "skull" } },
	{ tall = { "basalt1", "dead1", "crystal" }, low = { "ashgrass" }, big = { "vent", "skull", "vent" } },
}
-- What a region is dressed in. small = how many of the low plants a step gets.
local SET = {
	Forest = { asset = "Scenery", steps = FOREST, cliffs = { "cliff1", "cliff2" }, ledge = "ledge", lamp = "lantern", far = { "pine1", "pine2" }, small = 46 },
	Desert = { asset = "DesertScenery", steps = DESERT, cliffs = { "cliffD1", "cliffD2" }, ledge = "ledgeD", lamp = "brazier", far = { "palm1", "rockD2", "rockD2", "obelisk" }, small = 26 },
	Lava = { asset = "LavaScenery", steps = LAVA, cliffs = { "cliffL1", "cliffL2" }, ledge = "ledgeL", lamp = "firepot", far = { "basalt1", "basalt1", "dead1" }, small = 24 },
	Heaven = require(script.Parent:WaitForChild("regions"):WaitForChild("Heaven")) :: any,
} :: { [string]: any }
for _, set in SET do
	for _, seg in set.flat or {} do
		SMALL[seg] = true
	end
end

local function region(id: string)
	local set = SET[id]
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
	RegionExtras.place(set, id, function(seg, cf, scale)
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

local summit = Instance.new("Folder")
summit.Name = "Summit"
summit.Parent = root

-- The road goes on: peaks around, and the palace glowing at the summit from the first minute.
local function skyline()
	-- the summit always stands beyond the last region, and grows with the distance so it looks the same from the plaza
	local far = Layout.ROAD_END - 480
	local grow = far / -1180
	put("Landmarks", "palace", CFrame.new(0, 250 * grow, far) * CFrame.Angles(0, math.pi, 0), 1.9 * grow, summit)
	put("Landmarks", "peak1", CFrame.new(0, -20, far - 50 * grow), 1.75 * grow, summit)
	for i, q in { { -430, -930, 1.05 }, { 470, -1060, 1.3 }, { -520, -1330, 1.4 }, { 440, -1420, 1 } } do
		put("DesertScenery", "pyramid", CFrame.new(q[1], 10, q[2]) * CFrame.Angles(0, i * 0.4, 0), q[3])
	end
	for i, q in { { -470, -1620, 1.15 }, { 500, -1760, 1.4 }, { -540, -2020, 1.5 }, { 480, -2120, 1.2 } } do
		put("LavaScenery", "volcano", CFrame.new(q[1], 20, q[2]) * CFrame.Angles(0, i * 1.3, 0), q[3])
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

-- Each part of the world is placed once all its models are there. One whose models could not be made is tried again later,
-- and does not keep the others waiting.
type Job = { needs: { string }, place: () -> () }
local function dress(job: Job): boolean
	for _, name in job.needs do
		local ok, problem = pcall(Mesh.get, name)
		if not ok then
			warn("[BossHunt]", problem)
			return false
		end
	end
	local ok, problem = pcall(job.place)
	if not ok then
		warn("[BossHunt] scenery:", problem)
	end
	return true
end

local jobs: { Job } = { { needs = { "Landmarks", "Scenery" }, place = plaza } }
for _, r in Layout.REGIONS do
	table.insert(jobs, {
		needs = { SET[r.id].asset },
		place = function()
			region(r.id)
		end,
	})
end
table.insert(jobs, { needs = { "Landmarks", "Scenery", "DesertScenery", "LavaScenery" }, place = skyline })
table.insert(jobs, { needs = { "Landmarks", "Scenery" }, place = village })

local missing: { Job } = {}
for _, job in jobs do
	if not dress(job) then
		table.insert(missing, job)
	end
end
workspace:SetAttribute("SceneryReady", placed)
local top = Layout.REGIONS[#Layout.REGIONS].id
while true do
	label()
	local character = Players.LocalPlayer.Character
	if character then
		summit.Parent = if RegionExtras.hidesSummit(SET[top], top, character:GetPivot().Position.Z) then nil else root
	end
	local job = table.remove(missing, 1)
	if job and not dress(job) then
		table.insert(missing, job)
	end
	task.wait(2)
end
