-- Run by tools/count_cost.py, never alone. Plays the real client modules in the fake Roblox of tests/roblox.luau, puts the
-- player at the busiest places, and prints every part that stands there and every property written while it runs.
local Roblox = require("../tests/roblox")
local arguments = { ... }
local phone = arguments[1] == "phone"
local BUILD, MEASURE, FPS = tonumber(arguments[2]) :: number, tonumber(arguments[3]) :: number, 30
for i = 4, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
Roblox.UserInputService.TouchEnabled, Roblox.UserInputService.MouseEnabled = phone, not phone

Roblox.source("probe", "return { game = game, workspace = workspace, Instance = Instance, CFrame = CFrame, os = os }")
local probe = Roblox.require("probe")
local workspace, CFrame, Vector3 = Roblox.workspace, Roblox.CFrame, Roblox.Vector3
local service = probe.game.GetService

-- real turns: the fake's own leave everything unturned, which would put the farm fences in the wrong place
local function turn(x: number, y: number, z: number): any
	local a, b, c, d, e, f = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
	local right = Vector3.new(c * e, a * f + b * d * e, b * f - a * d * e)
	local up = Vector3.new(-c * f, a * e - b * d * f, b * e + a * d * f)
	return CFrame.fromMatrix(Vector3.zero, right, up)
end
CFrame.Angles = function(x, y, z) return turn(x or 0, y or 0, z or 0) end
CFrame.fromOrientation = function(x, y, z) return turn(0, y or 0, 0) * turn(x or 0, 0, 0) * turn(0, 0, z or 0) end

-- ---------------------------------------------------------------- services the fake has no need for
local function signal()
	return { Connect = function() return { Disconnect = function() end } end, Once = function() end }
end
local beats = {}
local RunService = service(nil, "RunService")
RunService.Heartbeat = { Connect = function(_, f)
	table.insert(beats, f)
	return { Disconnect = function() end }
end }
RunService.IsStudio = function() return true end
service(nil, "EncodingService").Base64Decode = function(_, data) return data end
local made = ""
buffer = setmetatable({ fromstring = function(s) made = s return s end, readu16 = function() return 0 end }, { __index = buffer }) :: any
service(nil, "AssetService").CreateMeshPartAsync = function()
	local part = Roblox.new("MeshPart")
	part.MeshId, part.CastShadow = made, true
	return part
end
local farms = {}
local http = Roblox.new("HttpService")
http.JSONDecode = function(_, id) return farms[id] end
local Players = service(nil, "Players")
Players.PlayerAdded, Players.PlayerRemoving = signal(), signal()
probe.game.GetService = function(self, name)
	return if name == "HttpService" then http else service(self, name)
end
workspace.GetPropertyChangedSignal = signal
local camera = workspace.CurrentCamera
camera.GetPropertyChangedSignal = signal
camera.ViewportSize = { X = 800, Y = 370 }
camera.WorldToScreenPoint = function(self, p)
	local o = self.CFrame:PointToObjectSpace(p)
	local k = 185 / math.tan(math.rad(35)) / math.max(0.1, -o.Z)
	return Vector3.new(400 + o.X * k, 185 - o.Y * k, -o.Z)
end

-- ---------------------------------------------------------------- an interface that only has to exist
local nothing = function() end
local function frame(): any
	local f = Roblox.new("Frame")
	f.AbsoluteSize = { X = 60, Y = 20 }
	Roblox.new("UIStroke").Parent = f
	return f
end
local Kit = setmetatable({}, { __index = function() return frame end })
function Kit.new(class, props, parent)
	local it = Roblox.new(class)
	it.AbsoluteSize = { X = 60, Y = 20 }
	for k, v in props do
		it[k] = v
	end
	if parent then
		it.Parent = parent
	end
	return it
end
local quiet = setmetatable({}, { __index = function() return nothing end })
Roblox.source("client/ui/Kit", Kit)
Roblox.source("client/ui/Screen", { playerGui = function() return Roblox.player.PlayerGui end })
Roblox.source("client/ui/Theme", setmetatable({ rarity = {}, paint = nothing }, { __index = function() return {} end }))
Roblox.source("client/ui/Icons", { make = frame })
Roblox.source("client/ui/Art", { set = nothing })
Roblox.source("client/ui/Modal", { apply = nothing, isOpen = function() return false end, covers = function() return false end })
Roblox.source("client/ui/Format", { short = tostring })
Roblox.source("client/ui/Popup", quiet)
Roblox.source("client/ui/Sfx", quiet)
Roblox.source("client/Game/Flow", { isBusy = function() return false end })
Roblox.source("client/Game/Project", quiet)

-- ---------------------------------------------------------------- counting
local counting, writes = false, {} :: { [string]: number }
local function note(what: string, n: number?)
	if counting then
		writes[what] = (writes[what] or 0) + (n or 1)
	end
end
local Inst = getmetatable(workspace) :: any
local write = Inst.__newindex
Inst.__newindex = function(self, key, value)
	note(`{self.ClassName}.{key}`)
	write(self, key, value)
end
workspace.BulkMoveTo = function(_, parts, cfs)
	note("BulkMoveTo calls")
	note("BulkMoveTo parts", #parts)
	for i, p in parts do
		write(p, "CFrame", cfs[i])
	end
end
local cframes = 0
local multiply = getmetatable(CFrame.identity) :: any
local plainMultiply = multiply.__mul
multiply.__mul = function(a, b)
	if counting then
		cframes += 1
	end
	return plainMultiply(a, b)
end

local function run(seconds: number)
	for _ = 1, math.floor(seconds * FPS + 0.5) do
		for _, f in beats do
			f(1 / FPS)
		end
		Roblox.run(1 / FPS)
	end
end

local function list(name: string, roots: { any })
	local seen = 0
	for _, root in roots do
		for _, d in root:GetDescendants() do
			if d:IsA("BasePart") and (d.Transparency or 0) < 1 and d.LocalTransparencyModifier ~= 1 then
				local p = d.CFrame.Position
				local s = d.Size
				seen += 1
				print(`part\t{name}\t{d.MeshId or "Part"}\t{if d.CastShadow == false then 0 else 1}\t{if d.Transparency > 0 then 1 else 0}\t{p.X}\t{p.Y}\t{p.Z}\t{s.Magnitude / 2}`)
			elseif d.ClassName == "ParticleEmitter" or d.ClassName == "Highlight" and d.Enabled ~= false or d.ClassName == "PointLight" then
				print(`extra\t{name}\t{d.ClassName}\t{d.Rate or 1}`)
			end
		end
	end
	return seen
end

-- ---------------------------------------------------------------- the world
local Layout = Roblox.require("shared/Layout")
local Config = Roblox.require("shared/Config")
local Tune = Roblox.require("shared/Tune")
local player = Roblox.player
local character = Roblox.new("Model")
local root = Roblox.new("Part")
root.Name, root.Parent = "HumanoidRootPart", character
character.Parent = workspace
player.Character = character

local function ignoreErrors()
	for _, e in Roblox.errors do
		print(`error\t{e:gsub("\n", " | ")}`)
	end
	Roblox.errors = {}
end

local kinds = {}
for _, region in Config.regions do
	for _, species in region.species do
		table.insert(kinds, species)
	end
	table.insert(kinds, region.boss)
end
table.insert(kinds, "NineTails")
-- a rich server: every farm full, every kind of creature, sizes and rarities as a week of play leaves them
local function farm(plot: number): { any }
	local residents = {}
	for i = 1, Config.maxSlots do
		local at = (plot - 1) * Config.maxSlots + i
		table.insert(residents, { id = `p{plot}r{i}`, species = kinds[(at * 7) % #kinds + 1], rarity = at % 7 + 1, size = at % 4 + 1, gold = 1 })
	end
	return residents
end

player:SetAttribute("Plot", 1)
for plot = 2, Layout.PLOT_COUNT do
	local other = Roblox.new("Player")
	farms[`farm{plot}`] = farm(plot)
	other:SetAttribute("Plot", plot)
	other:SetAttribute("Farm", `farm{plot}`)
	other.UserId, other.DisplayName = plot, "x"
	other.Parent = Players
end
Roblox.source("client/Game/Store", { get = function() return { residents = farm(1), power = 1e9, weapon = "DragonScythe", seals = {}, opened = {} } end })

local task = Roblox.task
-- a branch that loads regions by distance starts this itself
pcall(function()
	Roblox.require("client/fx/Regions").start()
end)
task.spawn(Roblox.require, "client/fx/Scenery")
pcall(function()
	task.spawn(Roblox.require, "client/fx/Thin")
end)
run(20)
Roblox.require("client/fx/Creatures")
local gates = Roblox.require("client/fx/Gates")
local before = {}
for _, item in workspace:GetChildren() do
	before[item] = true
end
task.spawn(gates.update, { seals = {}, power = 0, opened = {} })
run(5)
for _, item in workspace:GetChildren() do
	before[item] = true
end
ignoreErrors()

local Targets = Roblox.require("client/Game/Targets")
local Farm = Roblox.require("client/Game/Farm")
local Neighbours = Roblox.require("client/Game/Neighbours")
Targets.start()
Farm.start()
Neighbours.start()
-- syncs in its own thread: building waits for models
task.spawn(Farm.sync, Roblox.require("client/Game/Store").get())

local function scene(name: string, at: any, look: any)
	root.CFrame = CFrame.lookAt(at + Vector3.new(0, 3, 0), look + Vector3.new(0, 3, 0))
	root.Position = root.CFrame.Position
	character.CFrame = root.CFrame
	local back = (look - at).Unit
	camera.CFrame = CFrame.lookAt(at - back * 14 + Vector3.new(0, 9, 0), at + back * 20 + Vector3.new(0, 5, 0))
	camera.Focus = root.CFrame
	run(BUILD)
	writes, cframes, counting = {}, 0, true
	local started = os.clock()
	run(MEASURE)
	local spent = os.clock() - started
	counting = false
	local frames = MEASURE * FPS
	for what, n in writes do
		print(`write\t{name}\t{what}\t{n / frames}`)
	end
	print(`write\t{name}\tCFrame products\t{cframes / frames}`)
	print(`write\t{name}\tms of script in this harness\t{spent * 1000 / frames}`)
	local moving, gateRoots = {}, {}
	for _, item in workspace:GetChildren() do
		if item.Name:match("Gate$") or item.Name:match("^Exit") or item.Name == "torii" then
			table.insert(gateRoots, item)
		elseif not before[item] and item ~= character and item.Name ~= "BossHuntAnchor" then
			table.insert(moving, item)
		end
	end
	list(name, moving)
	list(name .. "/scenery", { workspace.Scenery })
	list(name .. "/gates", gateRoots)
	local c = camera.CFrame
	print(`camera\t{name}\t{c.X}\t{c.Y}\t{c.Z}\t{c.LookVector.X}\t{c.LookVector.Y}\t{c.LookVector.Z}`)
	ignoreErrors()
end

local V = Vector3.new
scene("village, looking out", V(0, 0, 100), V(0, 0, 300))
scene("village, middle", V(0, 0, 207), V(0, 0, 400))
scene("village, looking home", V(0, 0, 330), V(0, 0, 100))
scene("own farm", V(-14, 0, 96), V(-60, 0, 96))
for _, region in Config.regions do
	for _, k in { 1, 3, 5 } do
		local at, half = Layout.step(region.id, k)
		scene(`{region.id} herd {k}`, at + V(0, 0, half.Z - 6), at - V(0, 0, half.Z))
	end
	local at = Layout.arena(region.id)
	scene(`{region.id} boss`, at + V(0, 0, 60), at)
end
local boss = Roblox.require("client/fx/WorldBoss")
task.spawn(boss.show, "NineTails", Layout.WORLD_BOSS)
scene("world boss", Layout.WORLD_BOSS.Position - V(0, 0, 58), Layout.WORLD_BOSS.Position)
