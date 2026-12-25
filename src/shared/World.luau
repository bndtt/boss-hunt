-- Ground, walls and light, built once by the server from plain parts. Everything decorative is drawn by fx/Scenery.
local Lighting = game:GetService("Lighting")
local Layout = require(script.Parent.Layout)

local World = {}
local V = Vector3.new
local root: Instance

local GRASS, DARK, MOSS = Color3.fromRGB(118, 198, 88), Color3.fromRGB(66, 150, 94), Color3.fromRGB(88, 168, 108)
local STONE, STONE2, INK = Color3.fromRGB(222, 208, 206), Color3.fromRGB(168, 146, 168), Color3.fromRGB(44, 38, 60)
local PATH, PATH2 = Color3.fromRGB(236, 206, 164), Color3.fromRGB(204, 164, 124)
local rnd = Random.new(5)
local WILD = 700 -- ground runs on past the cliffs so the woods behind them stand on something

local function part(size: Vector3, cf: CFrame, color: Color3, o: { [string]: any }?): Part
	local p = Instance.new("Part")
	p.Anchored = true
	-- smooth plastic mirrors the low sun as a blinding white patch; plaster does not, but shows colours a little darker
	p.Material = Enum.Material.Plaster
	p.Size, p.CFrame, p.Color = size, cf, Color3.new(math.min(1, color.R * 1.12), math.min(1, color.G * 1.12), math.min(1, color.B * 1.12))
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	for k, v in o or {} do
		(p :: any)[k] = v
	end
	p.Parent = root
	return p
end
-- A block whose top face is at `top`.
local function slab(x: number, top: number, z: number, w: number, l: number, color: Color3, o: { [string]: any }?, deep: number?)
	local d = deep or 24
	return part(V(w, d, l), CFrame.new(x, top - d / 2, z), color, o)
end
local function disc(radius: number, top: number, x: number, z: number, color: Color3)
	return part(V(2, radius * 2, radius * 2), CFrame.new(x, top - 1, z) * CFrame.Angles(0, 0, math.rad(90)), color, { Shape = Enum.PartType.Cylinder })
end
local function wall(x: number, y: number, z: number, w: number, l: number)
	part(V(w, 140, l), CFrame.new(x, y + 50, z), INK, { Transparency = 1, CanQuery = false, CastShadow = false })
end
local GRASSY = {}

local function light()
	Lighting.ClockTime = 16.4
	Lighting.GeographicLatitude = 24
	Lighting.Brightness = 2.6
	Lighting.Ambient = Color3.fromRGB(118, 104, 130)
	Lighting.OutdoorAmbient = Color3.fromRGB(146, 128, 152)
	Lighting.EnvironmentDiffuseScale = 0.6
	Lighting.EnvironmentSpecularScale = 0.4
	Lighting.ExposureCompensation = 0.1
	local air = Lighting:FindFirstChildOfClass("Atmosphere") or Instance.new("Atmosphere")
	air.Density, air.Offset, air.Glare, air.Haze = 0.24, 0.2, 0.35, 1.4
	air.Color, air.Decay = Color3.fromRGB(255, 208, 206), Color3.fromRGB(190, 120, 170)
	air.Parent = Lighting
end

local function village()
	local front, back = Layout.PLAZA_RADIUS + Layout.RAMP_LENGTH, Layout.VILLAGE_END + 260
	slab(0, 0, (back - front) / 2, WILD, back + front, GRASS, GRASSY)
	disc(Layout.PLAZA_RADIUS, 0.12, 0, 0, STONE2)
	disc(Layout.PLAZA_RADIUS - 3, 0.16, 0, 0, STONE)
	disc(15, 0.2, 0, 0, STONE2)
	disc(13.6, 0.24, 0, 0, STONE)
	local length = Layout.VILLAGE_END - Layout.PLAZA_RADIUS
	slab(0, 0.1, Layout.PLAZA_RADIUS + length / 2, Layout.ROAD_WIDTH, length + 8, STONE2, nil, 2)
	slab(0, 0.14, Layout.PLAZA_RADIUS + length / 2, Layout.ROAD_WIDTH - 3, length + 8, STONE, nil, 2)
	for z = Layout.PLAZA_RADIUS + 10, Layout.VILLAGE_END, 12.3 do
		slab(0, 0.18, z, Layout.ROAD_WIDTH - 3, 0.7, STONE2, nil, 2)
	end
	for i = 0, 11 do
		local a = i / 12 * math.pi * 2 + math.pi / 12
		part(V(0.8, 2, 27), CFrame.new(math.sin(a) * 28.5, -0.78, math.cos(a) * 28.5) * CFrame.Angles(0, a, 0), STONE2)
	end
	disc(6.4, 0.3, 0, 0, Color3.fromRGB(196, 58, 62))
	disc(5.6, 0.34, 0, 0, Color3.fromRGB(255, 214, 120))
	for i = 1, Layout.PLOT_COUNT do
		local cf, s = Layout.plot(i), Layout.PLOT_SIZE
		part(V(s.X, 2, s.Z), cf * CFrame.new(0, -0.9, 0), if math.floor((i + 1) / 2) % 2 == 0 then DARK else Color3.fromRGB(148, 214, 102), { Name = "Plot" .. i })
		part(V(12, 2, 12), cf * CFrame.new(0, -0.88, -s.Z / 2 - 1), STONE)
	end
	for _, side in { -1, 1 } do
		wall(side * 96, 0, back / 2, 4, back + front)
	end
	-- the world boss's ground, behind the last farm: a pale ring on night-blue stone
	local arena = Layout.WORLD_BOSS.Position
	local z = arena.Z - 14
	slab(0, 0.1, (Layout.VILLAGE_END + z) / 2, Layout.ROAD_WIDTH, z - Layout.VILLAGE_END, STONE2, nil, 2)
	disc(Layout.WORLD_ARENA, 0.14, 0, z, STONE2)
	disc(Layout.WORLD_ARENA - 3, 0.18, 0, z, STONE)
	for i = 0, 8 do
		local a = i / 9 * math.pi * 2
		part(V(1, 2, 46), CFrame.new(math.sin(a) * 34, -0.76, z + math.cos(a) * 34) * CFrame.Angles(0, a, 0), STONE2)
	end
	disc(27, 0.26, arena.X, arena.Z, Color3.fromRGB(196, 58, 62))
	disc(24, 0.32, arena.X, arena.Z, INK)
	wall(0, 0, arena.Z + Layout.WORLD_ARENA - 8, 200, 4)
end

-- Colours of a region: its five steps, the patches on them, and the arena. pools = water or lava along the edges of a step.
local MAGMA = Color3.fromRGB(255, 112, 30)
local LOOK = {
	Forest = { steps = { GRASS, Color3.fromRGB(186, 186, 78), DARK, Color3.fromRGB(142, 200, 78), MOSS }, patch = Color3.fromRGB(255, 250, 170), wild = DARK, stone = STONE, stone2 = STONE2, path = PATH, path2 = PATH2, seat = Color3.fromRGB(86, 74, 112) },
	Desert = {
		steps = { Color3.fromRGB(246, 206, 128), Color3.fromRGB(236, 172, 104), Color3.fromRGB(176, 202, 108), Color3.fromRGB(240, 198, 140), Color3.fromRGB(226, 160, 100) },
		patch = Color3.fromRGB(255, 240, 190), wild = Color3.fromRGB(238, 190, 116), stone = Color3.fromRGB(226, 190, 132), stone2 = Color3.fromRGB(186, 134, 82), path = Color3.fromRGB(232, 200, 142), path2 = Color3.fromRGB(196, 142, 84), seat = Color3.fromRGB(38, 72, 150),
		pools = { [3] = Color3.fromRGB(70, 200, 226) },
	},
	Lava = {
		steps = { Color3.fromRGB(104, 78, 104), Color3.fromRGB(84, 62, 92), Color3.fromRGB(116, 72, 80), Color3.fromRGB(72, 58, 92), Color3.fromRGB(96, 56, 70) },
		patch = Color3.fromRGB(190, 110, 96), wild = Color3.fromRGB(70, 48, 66), stone = Color3.fromRGB(142, 116, 136), stone2 = Color3.fromRGB(86, 66, 92), path = Color3.fromRGB(150, 122, 132), path2 = Color3.fromRGB(96, 72, 92), seat = Color3.fromRGB(196, 62, 34),
		pools = { MAGMA, MAGMA, MAGMA, MAGMA, MAGMA },
	},
	Heaven = require(script.Parent:WaitForChild("regions"):WaitForChild("Heaven")),
} :: { [string]: any }

local function region(id: string, last: boolean)
	local r, look = Layout.region(id), LOOK[id]
	local STONE, STONE2, PATH, PATH2 = look.stone, look.stone2, look.path, look.path2
	local ramp, rise, pitch = Layout.RAMP_LENGTH, Layout.RISE, Layout.STEP_LENGTH + Layout.RAMP_LENGTH
	local tint = look.steps
	local function climb(k: number)
		-- slope from level k - 1 up to level k; its foot stands on the ground of the step below
		local z0, y0 = r.z - (k - 1) * pitch, r.y + (k - 1) * rise
		local a = math.atan2(rise, ramp)
		local len = math.sqrt(rise * rise + ramp * ramp)
		local mid = CFrame.new(0, y0 + rise / 2, z0 - ramp / 2) * CFrame.Angles(a, 0, 0)
		part(V(Layout.RAMP_WIDTH, 4, len + 0.3), mid * CFrame.new(0, -2, 0), STONE2)
		for i = 0, 4 do
			part(V(Layout.RAMP_WIDTH - 4, 0.5, len / 5 - 0.5), mid * CFrame.new(0, 0.02, len / 2 - (i + 0.5) * len / 5), STONE)
		end
	end
	for k = 1, Layout.STEPS do
		local at = Layout.step(id, k)
		-- each level runs on under the next ramp
		slab(0, at.Y, at.Z - ramp / 2, WILD, pitch, tint[k], GRASSY)
		slab(0, at.Y + 0.06, at.Z, 21, Layout.STEP_LENGTH + 2, PATH2, nil, 2)
		slab(0, at.Y + 0.1, at.Z, 18, Layout.STEP_LENGTH + 2, PATH, nil, 2)
		-- worn stepping stones, and patches of lighter grass so the meadow is not one flat colour
		for i = 0, 8 do
			local z = at.Z + Layout.STEP_LENGTH / 2 - 5 - i * 8.5
			disc(rnd:NextNumber(2.2, 3.4), at.Y + 0.16, rnd:NextNumber(-4.5, 4.5), z, if i % 2 == 0 then STONE else STONE2)
		end
		for _ = 1, 12 do
			local x = rnd:NextNumber(20, 88) * (if rnd:NextNumber() < 0.5 then -1 else 1)
			disc(rnd:NextNumber(4, 11), at.Y + 0.04 + rnd:NextNumber(0, 0.02), x, at.Z + rnd:NextNumber(-30, 30), tint[k]:Lerp(look.patch, rnd:NextNumber(0.1, 0.24)))
		end
		local pool = look.pools and look.pools[k]
		if pool then
			for i = 0, 5 do
				local x, z = (if i % 2 == 0 then -1 else 1) * rnd:NextNumber(74, 88), at.Z - 26 + i * 10
				local size = rnd:NextNumber(5, 9)
				disc(size + 1, at.Y + 0.1, x, z, STONE2)
				local p = disc(size, at.Y + 0.16, x, z, if typeof(pool) == "Color3" then pool else pool.color)
				if pool == MAGMA then
					p.Material = Enum.Material.Neon
				else
					p.Reflectance = 0.15
				end
			end
		end
		climb(k)
	end
	climb(Layout.STEPS + 1)
	local a, gate = Layout.arena(id), Layout.gate(id)
	-- the arena's ground runs on under the first ramp of the next region
	local depth = Layout.ARENA_RADIUS * 2 + (if last then 300 else 40)
	slab(0, a.Y, gate.Z + 4 - depth / 2, WILD, depth, look.wild, GRASSY)
	slab(0, a.Y + 0.08, gate.Z - 6, 26, 24, STONE2, nil, 2)
	disc(Layout.ARENA_RADIUS - 6, a.Y + 0.12, a.X, a.Z, STONE2)
	disc(Layout.ARENA_RADIUS - 9, a.Y + 0.16, a.X, a.Z, STONE)
	local boss = Layout.boss(id).Position
	disc(24, a.Y + 0.22, boss.X, boss.Z, INK)
	for i = 0, 15 do
		local t = i / 16 * math.pi * 2
		part(V(0.9, 2, 38), CFrame.new(a.X + math.sin(t) * 44, a.Y - 0.78, a.Z + math.cos(t) * 44) * CFrame.Angles(0, t, 0), STONE2)
	end
	disc(22.6, a.Y + 0.28, boss.X, boss.Z, look.seat)

	local length = pitch * Layout.STEPS + ramp + Layout.ARENA_RADIUS * 2 + 20
	for _, side in { -1, 1 } do
		wall(side * (Layout.HALF_WIDTH + 1), r.y + 20, r.z - length / 2, 4, length)
		-- beside the boss gate
		wall(side * (13 + (Layout.HALF_WIDTH - 13) / 2), a.Y, gate.Z, Layout.HALF_WIDTH - 13, 6)
	end
	local back = a.Z - Layout.ARENA_RADIUS - 2
	if last then
		wall(0, a.Y, back, Layout.HALF_WIDTH * 2, 4)
	else
		local open = Layout.EXIT_WIDTH / 2
		for _, side in { -1, 1 } do
			wall(side * (open + (Layout.HALF_WIDTH - open) / 2), a.Y, back, Layout.HALF_WIDTH - open, 4)
		end
		slab(0, a.Y + 0.08, back - 4, Layout.EXIT_WIDTH - 2, 48, STONE2, nil, 2)
		slab(0, a.Y + 0.12, back - 4, Layout.EXIT_WIDTH - 5, 48, STONE, nil, 2)
	end
end

function World.build()
	if workspace:FindFirstChild("World") then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "World"
	root = folder
	light()
	village()
	for i, r in Layout.REGIONS do
		region(r.id, i == #Layout.REGIONS)
	end
	folder.Parent = workspace
end

return World
