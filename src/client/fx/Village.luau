-- The farm village: homes, gate, stream, stalls, everything that moves there, and farms that look better as they earn
-- more. Drawn on each client and never solid: giants and players walk through the middle of it.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout, Tune = require(Shared:WaitForChild("Layout")), require(Shared:WaitForChild("Tune"))
local Mesh = require(script.Parent:WaitForChild("Mesh"))

local Village = {}
local V = Vector3.new
local ASSET = "VillageScenery"
local rnd = Random.new(23)
local root: Instance

type Piece = { part: BasePart, off: CFrame }
type Swing = { pieces: { Piece }, at: CFrame, phase: number }

-- Behind the farms, on the borders between them, so that they show between two giants. Beyond the invisible wall.
local HOMES = {
	{ seg = "homeB", x = -107, z = 62 }, { seg = "homeA", x = 107, z = 62 },
	{ seg = "homeA", x = -107, z = 133 }, { seg = "homeB", x = 107, z = 133 },
	{ seg = "homeA", x = 107, z = 207 },
	{ seg = "homeB", x = -107, z = 281 }, { seg = "homeA", x = 107, z = 281 },
	{ seg = "homeA", x = -107, z = 352 }, { seg = "homeB", x = 107, z = 352 },
	{ seg = "homeA", x = -106, z = 8 }, { seg = "homeB", x = 106, z = 8 },
}
local CHIMNEY = { homeA = V(8.4, 22.4, 3), homeB = V(-6.2, 25.2, 3.4) }
local STREAM = 207 -- between the second and the third pair of farms
local MILL = V(-107, 0, STREAM - 6)
local CHERRIES = { { at = V(-64, 0, -26), scale = 1.1 }, { at = V(64, 0, -26), scale = 1.1 }, { at = V(-58, 0, 42), scale = 0.85 }, { at = V(58, 0, 42), scale = 0.85 } }

-- Is this spot taken by a building? Then no tree goes there.
function Village.taken(at: Vector3): boolean
	if ((at - MILL) * V(1, 0, 1)).Magnitude < 24 then
		return true
	end
	for _, home in HOMES do
		if ((at - V(home.x, 0, home.z)) * V(1, 0, 1)).Magnitude < 24 then
			return true
		end
	end
	return false
end

local FLAT = { petal = true, bankA = true, bankB = true, bridge = true, trough = true, bannerA = true, bannerB = true }
local function put(seg: string, cf: CFrame, scale: number?): { BasePart }
	local k, made = scale or 1, {}
	for _, piece in Mesh.get(ASSET).pieces do
		if piece.seg == seg then
			local p = piece.part:Clone()
			p.Size = piece.size * k
			p.CFrame = cf * CFrame.new(piece.center * k)
			p.CastShadow = piece.mat ~= "g" and not FLAT[seg]
			p.Parent = root
			table.insert(made, p)
		end
	end
	return made
end
-- For what turns: every piece with its place seen from the segment's pivot.
local function hinge(seg: string, cf: CFrame, phase: number?): Swing
	local pivot = Mesh.get(ASSET).segs[seg].pivot
	local at = cf * CFrame.new(pivot)
	local pieces = {}
	for _, p in put(seg, cf) do
		table.insert(pieces, { part = p, off = at:ToObjectSpace(p.CFrame) })
	end
	return { pieces = pieces, at = at, phase = phase or 0 }
end
local function plain(size: Vector3, cf: CFrame, color: Color3): Part
	local p = Instance.new("Part")
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Material, p.Size, p.CFrame, p.Color = Enum.Material.SmoothPlastic, size, cf, color
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	p.Parent = root
	return p
end

-- ---------------------------------------------------------------- farms
local STAGES = { "wood", "stone", "gold" }
local farms: { { stage: number, owner: Player?, best: number, parts: { BasePart } } } = {}

local function dressFarm(index: number, stage: number, rise: boolean)
	local farm = farms[index]
	for _, p in farm.parts do
		p:Destroy()
	end
	farm.stage, farm.parts = stage, {}
	local look, cf, s = STAGES[stage], Layout.plot(index), Layout.PLOT_SIZE.X / 2
	local turn = CFrame.Angles(0, math.pi / 2, 0)
	local front = cf * CFrame.new(0, 0, -s)
	for _, item in {
		{ "side", cf * CFrame.new(0, 0, s) }, { "side", cf * CFrame.new(s, 0, 0) * turn }, { "side", cf * CFrame.new(-s, 0, 0) * turn },
		{ "front", front * CFrame.new(20, 0, 0) }, { "front", front * CFrame.new(-20, 0, 0) },
		{ "gate", front }, { "sign", Village.sign(index) },
	} :: { { any } } do
		for _, p in put(look .. item[1], item[2]) do
			table.insert(farm.parts, p)
		end
	end
	local seconds = Tune.get("villageRise")
	if rise and seconds > 0 then
		for _, p in farm.parts do
			local up = p.CFrame
			p.CFrame = up - V(0, 6, 0)
			TweenService:Create(p, TweenInfo.new(seconds * rnd:NextNumber(0.7, 1), Enum.EasingStyle.Back, Enum.EasingDirection.Out), { CFrame = up }):Play()
		end
	end
end

-- Where the owner's board stands, right beside the entrance.
function Village.sign(index: number): CFrame
	return Layout.plot(index) * CFrame.new(-19, 0, -Layout.PLOT_SIZE.X / 2 - 1.5)
end

-- A farm keeps its best look while its owner is here: absorbing a resident must not tear the fence down again.
function Village.farm(index: number, owner: Player?, rate: number)
	local farm = farms[index]
	if not farm then
		return
	end
	local moved = farm.owner ~= owner
	if moved then
		farm.owner, farm.best = owner, 0
	end
	farm.best = math.max(farm.best, rate)
	local stage = if farm.best >= Tune.get("villageGold") then 3 elseif farm.best >= Tune.get("villageStone") then 2 else 1
	if stage ~= farm.stage then
		dressFarm(index, stage, not moved and stage > farm.stage)
	end
end

-- ---------------------------------------------------------------- what moves
local wheel: Swing, bell: Swing
local banners: { Swing } = {}
local smoke: { ParticleEmitter } = {}
local ripples: { { part: BasePart, x: number, z: number, speed: number } } = {}
type Petal = { part: BasePart, at: Vector3, drift: Vector3, fall: number, phase: number }
local petals: { Petal } = {}
local rang = -100

-- The bell swings once for every stroke.
function Village.ring()
	rang = os.clock()
end

-- Studio and players on "automatic" report 0, which counts as good enough.
local function lowQuality(): boolean
	local ok, level = pcall(function()
		return (UserSettings() :: any):GetService("UserGameSettings").SavedQualityLevel.Value
	end)
	return ok and level >= 1 and level <= 3
end

local function newPetal(old: BasePart?): Petal
	local tree = CHERRIES[rnd:NextInteger(1, #CHERRIES)]
	local k, a, far = tree.scale, rnd:NextNumber(0, 6.28), rnd:NextNumber(3, 19)
	return {
		part = old or put("petal", CFrame.identity, 1.5)[1],
		at = tree.at + V(math.cos(a) * far, rnd:NextNumber(14, 22), math.sin(a) * far) * k,
		drift = V(rnd:NextNumber(-1.4, 1.4), 0, rnd:NextNumber(0.4, 2.2)),
		fall = rnd:NextNumber(0.7, 1.3),
		phase = rnd:NextNumber(0, 6.28),
	}
end

local function settle()
	local low = lowQuality()
	local want = math.floor(Tune.get("villagePetals") * (if low then 0.35 else 1))
	while #petals > want do
		(table.remove(petals) :: Petal).part:Destroy()
	end
	while #petals < want do
		local petal = newPetal()
		-- the first ones are already on their way down
		petal.at -= V(0, rnd:NextNumber(0, petal.at.Y), 0)
		table.insert(petals, petal)
	end
	for _, puff in smoke do
		puff.Rate = Tune.get("villageSmoke") * (if low then 0.4 else 1)
	end
end

local function move(dt: number, t: number)
	local parts, cfs = {}, {}
	local function swing(s: Swing, turn: CFrame)
		local at = s.at * turn
		for _, piece in s.pieces do
			table.insert(parts, piece.part)
			table.insert(cfs, at * piece.off)
		end
	end
	swing(wheel, CFrame.Angles(t * Tune.get("villageWheel") * math.pi / 30, 0, 0))
	local sway = math.rad(Tune.get("villageSway"))
	for _, b in banners do
		swing(b, CFrame.Angles(math.sin(t * 1.3 + b.phase) * sway, math.sin(t * 0.9 + b.phase * 2) * sway * 0.6, 0))
	end
	local since = t - rang
	if since < 8 then
		swing(bell, CFrame.Angles(math.sin(since * 2.6) * math.rad(16) * math.max(0, 1 - since / 7) ^ 1.5, 0, 0))
	end
	local fall = Tune.get("villagePetalFall")
	for i, petal in petals do
		petal.at += (petal.drift - V(0, petal.fall * fall, 0)) * dt
		if petal.at.Y < 0.2 then
			petals[i] = newPetal(petal.part)
			petal = petals[i]
		end
		local a = t * 1.7 + petal.phase
		table.insert(parts, petal.part)
		table.insert(cfs, CFrame.new(petal.at + V(math.sin(a) * 0.9, 0, math.cos(a * 0.8) * 0.6)) * CFrame.Angles(a, a * 0.7, 0.6))
	end
	for _, r in ripples do
		-- down from the mill, under the bridge and away
		r.x += r.speed * dt
		if r.x > 165 then
			r.x -= 258
		end
		table.insert(parts, r.part)
		table.insert(cfs, CFrame.new(r.x, 0.16, r.z))
	end
	workspace:BulkMoveTo(parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
end

local function start()
	local checked, slept = -100, 0
	RunService.RenderStepped:Connect(function(dt)
		local t = os.clock()
		if t - checked > 2 then
			checked = t
			settle()
		end
		-- Nobody on the road sees any of it: the village then costs nothing.
		local eye = workspace.CurrentCamera.CFrame.Position
		local far = math.max(0, Layout.BELL.Position.Z - eye.Z, eye.Z - Layout.VILLAGE_END)
		if far > Tune.get("villageMoves") then
			return
		end
		slept += dt
		if slept >= 1 / Tune.get("villageRate") then
			move(math.min(slept, 0.1), t)
			slept = 0
		end
	end)
end

-- ---------------------------------------------------------------- everything in its place
local function banner(name: string, x: number, z: number)
	-- the cloth points away from the road
	local cf = CFrame.new(x, 0, z) * CFrame.Angles(0, if x > 0 then 0 else math.pi, 0)
	put(name .. "pole", cf)
	table.insert(banners, hinge(name, cf, rnd:NextNumber(0, 6.28)))
end

local function stream()
	local water = Color3.fromRGB(84, 196, 222)
	for _, side in { -1, 1 } do
		-- the left end stops under the wheel
		local from, to = 14, if side < 0 then 104 else 170
		plain(V(to - from, 0.2, 6), CFrame.new(side * (from + to) / 2, 0.04, STREAM), water).Reflectance = 0.12
		for i = 0, math.floor((to - from) / 16) - 1 do
			put(if i % 2 == 0 then "bankA" else "bankB", CFrame.new(side * (from + 9 + i * 16), 0, STREAM) * CFrame.Angles(0, if side < 0 then math.pi else 0, 0))
		end
	end
	put("bridge", CFrame.new(0, 0, STREAM))
	for i = 1, 14 do
		local part = plain(V(rnd:NextNumber(1.6, 4), 0.06, 0.24), CFrame.new(0, 0.16, STREAM), Color3.fromRGB(214, 248, 255))
		table.insert(ripples, { part = part, x = -93 + i * 18, z = STREAM + rnd:NextNumber(-2, 2), speed = rnd:NextNumber(5, 7) })
	end
end

function Village.build(folder: Instance)
	root = folder
	put("greatgate", CFrame.new(0, 0, 53))
	put("belltower", Layout.BELL)
	bell = hinge("towerbell", Layout.BELL)
	put("stallA", CFrame.lookAt(V(-56, 0, 8), V(0, 0, 0)))
	put("stallB", CFrame.lookAt(V(56, 0, 8), V(0, 0, 0)))
	for _, tree in CHERRIES do
		put("cherry", CFrame.new(tree.at) * CFrame.Angles(0, rnd:NextNumber(0, 6.28), 0), tree.scale)
	end
	for _, side in { -1, 1 } do
		put("guardian", CFrame.new(side * 26, 0, 43) * CFrame.Angles(0, side * 0.25, 0))
		put("guardian", CFrame.new(side * 21, 0, Layout.VILLAGE_END - 6), 1.2)
		banner("bannerA", side * 25, -40)
		banner(if side < 0 then "bannerA" else "bannerB", side * 15.6, 66)
		for i, z in { 133, STREAM + 74, Layout.VILLAGE_END - 17 } do
			banner(if (i + (side + 1) / 2) % 2 == 0 then "bannerB" else "bannerA", side * 15.6, z - 4)
		end
	end
	for _, z in { 133, STREAM + 74, Layout.VILLAGE_END - 17 } do
		put("lanternline", CFrame.new(0, 0, z))
	end
	stream()

	for _, home in HOMES do
		local cf = CFrame.lookAt(V(home.x, 0, home.z), V(0, 0, home.z))
		put(home.seg, cf)
		local top = plain(Vector3.one, cf * CFrame.new(CHIMNEY[home.seg]), Color3.new(1, 1, 1))
		top.Transparency = 1
		local puff = Instance.new("ParticleEmitter")
		puff.Texture = "rbxasset://textures/particles/smoke_main.dds"
		puff.Color = ColorSequence.new(Color3.fromRGB(255, 236, 232))
		puff.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1.4), NumberSequenceKeypoint.new(1, 6) })
		puff.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.15, 0.62), NumberSequenceKeypoint.new(1, 1) })
		puff.Lifetime, puff.Speed = NumberRange.new(5, 7), NumberRange.new(2.4, 3.4)
		puff.Acceleration, puff.LightInfluence = V(0.5, 0, 0.3), 0.6
		puff.Rate = 0
		puff.Parent = top
		table.insert(smoke, puff)
	end
	-- its wheel looks at the road and stands in the stream
	local mill = CFrame.new(MILL) * CFrame.Angles(0, math.pi, 0)
	put("mill", mill)
	wheel = hinge("wheel", mill)

	for i = 1, Layout.PLOT_COUNT do
		farms[i] = { stage = 0, owner = nil, best = 0, parts = {} }
		dressFarm(i, 1, false)
		put("trough", Layout.plot(i) * CFrame.new(23, 0, -Layout.PLOT_SIZE.X / 2 + 3.4))
	end
	start()
end

return Village
