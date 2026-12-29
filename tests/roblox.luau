-- Just enough of Roblox to run the effect modules outside Studio: instances, a clock that moves only when told to, and
-- vectors. Rotations are mostly ignored, so this says what a scene leaves behind and nothing about how it looks.
local Roblox = {}

local V3 = {}
local function vec(x: number, y: number, z: number): any
	return setmetatable({ X = x, Y = y, Z = z }, V3)
end
local vecMethods = {
	Dot = function(a, b) return a.X * b.X + a.Y * b.Y + a.Z * b.Z end,
	Cross = function(a, b) return vec(a.Y * b.Z - a.Z * b.Y, a.Z * b.X - a.X * b.Z, a.X * b.Y - a.Y * b.X) end,
	Lerp = function(a, b, t) return a + (b - a) * t end,
	Abs = function(a) return vec(math.abs(a.X), math.abs(a.Y), math.abs(a.Z)) end,
	Max = function(a, b) return vec(math.max(a.X, b.X), math.max(a.Y, b.Y), math.max(a.Z, b.Z)) end,
}
V3.__index = function(v, key)
	if key == "Magnitude" then
		return math.sqrt(v.X ^ 2 + v.Y ^ 2 + v.Z ^ 2)
	elseif key == "Unit" then
		return v / math.max(v.Magnitude, 1e-9)
	end
	return vecMethods[key]
end
V3.__add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
V3.__sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
V3.__unm = function(a) return vec(-a.X, -a.Y, -a.Z) end
V3.__mul = function(a, b)
	if type(a) == "number" then
		return vec(a * b.X, a * b.Y, a * b.Z)
	elseif type(b) == "number" then
		return vec(a.X * b, a.Y * b, a.Z * b)
	end
	return vec(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
V3.__div = function(a, b) return a * (1 / b) end
V3.__eq = function(a, b) return a.X == b.X and a.Y == b.Y and a.Z == b.Z end
local Vector3 = { new = function(x, y, z) return vec(x or 0, y or 0, z or 0) end, zero = vec(0, 0, 0), one = vec(1, 1, 1), xAxis = vec(1, 0, 0), yAxis = vec(0, 1, 0), zAxis = vec(0, 0, 1) }

local V2 = {}
local function flat(x: number?, y: number?): any
	return setmetatable({ X = x or 0, Y = y or 0 }, V2)
end
V2.__index = function(v, key)
	if key == "Magnitude" then
		return math.sqrt(v.X ^ 2 + v.Y ^ 2)
	end
	return if key == "Lerp" then function(a, b, t) return a + (b - a) * t end else nil
end
V2.__add = function(a, b) return flat(a.X + b.X, a.Y + b.Y) end
V2.__sub = function(a, b) return flat(a.X - b.X, a.Y - b.Y) end
V2.__mul = function(a, b)
	if type(b) == "number" then
		return flat(a.X * b, a.Y * b)
	end
	return if type(a) == "number" then b * a else flat(a.X * b.X, a.Y * b.Y)
end
V2.__div = function(a, b) return a * (1 / b) end

local CF = {}
local function cframe(p, r, u, l): any
	return setmetatable({ Position = p, RightVector = r, UpVector = u, LookVector = l, X = p.X, Y = p.Y, Z = p.Z }, CF)
end
local function plain(p) return cframe(p, Vector3.xAxis, Vector3.yAxis, -Vector3.zAxis) end
local function turned(c, v) return c.RightVector * v.X + c.UpVector * v.Y - c.LookVector * v.Z end
local function undone(c, v) return vec(c.RightVector:Dot(v), c.UpVector:Dot(v), -c.LookVector:Dot(v)) end
local cfMethods = {
	Lerp = function(a, b, t) return cframe(a.Position:Lerp(b.Position, t), b.RightVector, b.UpVector, b.LookVector) end,
	VectorToObjectSpace = undone,
	VectorToWorldSpace = turned,
	PointToObjectSpace = function(c, v) return undone(c, v - c.Position) end,
	Inverse = function(c) return cframe(-undone(c, c.Position), undone(c, Vector3.xAxis), undone(c, Vector3.yAxis), undone(c, -Vector3.zAxis)) end,
	ToObjectSpace = function(c, o) return cframe(undone(c, o.Position - c.Position), undone(c, o.RightVector), undone(c, o.UpVector), undone(c, o.LookVector)) end,
}
CF.__index = function(c, key)
	if key == "Rotation" then
		return cframe(Vector3.zero, c.RightVector, c.UpVector, c.LookVector)
	end
	return cfMethods[key]
end
CF.__mul = function(a, b)
	if getmetatable(b) == V3 then
		return a.Position + turned(a, b)
	end
	return cframe(a.Position + turned(a, b.Position), turned(a, b.RightVector), turned(a, b.UpVector), turned(a, b.LookVector))
end
CF.__add = function(a, v) return cframe(a.Position + v, a.RightVector, a.UpVector, a.LookVector) end
CF.__sub = function(a, v) return a + -v end
CF.__eq = function(a, b) return a.Position == b.Position and a.LookVector == b.LookVector and a.UpVector == b.UpVector end
local IDENTITY = plain(Vector3.zero)
local function noTurn() return IDENTITY end
local CFrame = {
	identity = IDENTITY,
	new = function(x, y, z) return plain(if type(x) == "table" then x else vec(x or 0, y or 0, z or 0)) end,
	lookAt = function(from, to)
		local l = (to - from).Unit
		local r = l:Cross(Vector3.yAxis)
		r = if r.Magnitude < 1e-6 then Vector3.xAxis else r.Unit
		return cframe(from, r, r:Cross(l), l)
	end,
	fromMatrix = function(p, r, u) return cframe(p, r, u, -r:Cross(u)) end,
	Angles = noTurn,
	fromOrientation = noTurn,
	fromAxisAngle = noTurn,
}

local C3 = {}
C3.__index = { Lerp = function(a, b, t) return setmetatable({ R = a.R + (b.R - a.R) * t, G = a.G + (b.G - a.G) * t, B = a.B + (b.B - a.B) * t }, C3) end }
local function color(r, g, b) return setmetatable({ R = r or 0, G = g or 0, B = b or 0 }, C3) end

local enums = {}
local Enum = setmetatable({}, { __index = function(_, kind)
	enums[kind] = enums[kind] or setmetatable({}, { __index = function(self, name)
		local item = { Name = name, Value = 200 }
		rawset(self, name, item)
		return item
	end })
	return enums[kind]
end })

-- ---------------------------------------------------------------- time
local now, timers, frameWaits, steps = 0, {}, {}, {}
Roblox.errors = {}
local closed = {}
local function resume(co, ...)
	if closed[co] or coroutine.status(co) == "dead" then
		return
	end
	local ok, problem = coroutine.resume(co, ...)
	if not ok then
		table.insert(Roblox.errors, `{problem}\n{debug.traceback(co)}`)
	end
end
local task = {}
function task.spawn(f, ...)
	local co = if type(f) == "thread" then f else coroutine.create(f)
	resume(co, ...)
	return co
end
function task.delay(seconds, f, ...)
	local co = if type(f) == "thread" then f else coroutine.create(f)
	table.insert(timers, { at = now + (seconds or 0), co = co, args = table.pack(...) })
	return co
end
function task.defer(f, ...) return task.delay(0, f, ...) end
function task.wait(seconds)
	local from = now
	task.delay(seconds or 0, coroutine.running())
	coroutine.yield()
	return now - from
end
function task.cancel(co)
	closed[co] = true
	coroutine.close(co)
end

local function signal(): any
	local list = {}
	local s = { count = 0 }
	function s:Connect(f)
		local link = { Connected = true }
		list[link] = f
		s.count += 1
		function link:Disconnect()
			if list[link] then
				list[link] = nil
				s.count -= 1
				link.Connected = false
			end
		end
		return link
	end
	function s:Once(f)
		local link
		link = s:Connect(function(...)
			link:Disconnect()
			f(...)
		end)
		return link
	end
	function s:Wait()
		local co = coroutine.running()
		s:Once(function(...) task.spawn(co, ...) end)
		return coroutine.yield()
	end
	function s:Fire(...)
		for _, f in table.clone(list) do
			task.spawn(f, ...)
		end
	end
	return s
end
local RenderStepped, PreSimulation = signal(), signal()
function RenderStepped:Wait()
	table.insert(frameWaits, coroutine.running())
	return coroutine.yield()
end
Roblox.PreSimulation = PreSimulation

local STEP = 1 / 30
function Roblox.run(seconds: number)
	local goal = now + seconds
	while now < goal - 1e-6 do
		now += STEP
		local due = {}
		for i = #timers, 1, -1 do
			if timers[i].at <= now then
				table.insert(due, 1, table.remove(timers, i))
			end
		end
		for _, t in due do
			resume(t.co, table.unpack(t.args, 1, t.args.n))
		end
		PreSimulation:Fire(STEP)
		for _, f in steps do
			f(STEP)
		end
		RenderStepped:Fire(STEP)
		local waits = frameWaits
		frameWaits = {}
		for _, co in waits do
			resume(co, STEP)
		end
	end
end

-- ---------------------------------------------------------------- instances
local raw = setmetatable({}, { __mode = "k" }) :: any
local methods, Inst = {}, {}
local PARTS = { Part = true, MeshPart = true }
local GUI = { Frame = true, TextLabel = true, TextButton = true, ImageLabel = true, ViewportFrame = true }
local SIGNALS = { Destroying = true, Changed = true, AncestryChanged = true, Activated = true, InputBegan = true, InputEnded = true, MouseEnter = true, MouseLeave = true }
local function new(class: string): any
	local self = setmetatable({}, Inst)
	raw[self] = { props = { ClassName = class, Name = class, Transparency = 0, Size = Vector3.one, CFrame = IDENTITY, Position = Vector3.zero, Anchored = false }, kids = {}, attributes = {}, signals = {} }
	if class == "UIScale" then
		self.Scale = 1
	end
	return self
end
Roblox.new = new
local function detach(self)
	local parent = raw[self].props.Parent
	local at = parent and table.find(raw[parent].kids, self)
	if at then
		table.remove(raw[parent].kids, at)
	end
end
Inst.__index = function(self, key)
	local data = raw[self]
	if data.props[key] ~= nil then
		return data.props[key]
	elseif methods[key] then
		return methods[key]
	elseif key == "AbsoluteSize" or key == "AbsolutePosition" then
		return Roblox.absolute(self)[key]
	elseif SIGNALS[key] then
		data.signals[key] = data.signals[key] or signal()
		return data.signals[key]
	end
	for _, kid in data.kids do
		if kid.Name == key then
			return kid
		end
	end
	return nil
end
Inst.__newindex = function(self, key, value)
	local data = raw[self]
	if key == "Parent" then
		if data.dead and value ~= nil then
			error(`the Parent of {data.props.Name} is locked`, 2)
		end
		detach(self)
		data.props.Parent = value
		if value then
			table.insert(raw[value].kids, self)
		end
		return
	end
	data.props[key] = value
end
function methods:GetChildren() return table.clone(raw[self].kids) end
function methods:GetDescendants()
	local all = {}
	local function walk(i)
		for _, kid in raw[i].kids do
			table.insert(all, kid)
			walk(kid)
		end
	end
	walk(self)
	return all
end
function methods:Destroy()
	local data = raw[self]
	if data.dead then
		return
	end
	if data.signals.Destroying then
		data.signals.Destroying:Fire()
	end
	detach(self)
	data.props.Parent = nil
	data.dead = true
	for _, kid in table.clone(data.kids) do
		kid:Destroy()
	end
end
function methods:ClearAllChildren()
	for _, kid in self:GetChildren() do
		kid:Destroy()
	end
end
function methods:IsA(class)
	local own = raw[self].props.ClassName
	return own == class or class == "BasePart" and PARTS[own] == true or class == "GuiObject" and GUI[own] == true
end
function methods:FindFirstChildWhichIsA(class, deep)
	for _, kid in if deep then self:GetDescendants() else raw[self].kids do
		if kid:IsA(class) then
			return kid
		end
	end
	return nil
end
function methods:GetPropertyChangedSignal(name)
	local signals = raw[self].signals
	signals[name] = signals[name] or signal()
	return signals[name]
end
function methods:FindFirstChild(name)
	for _, kid in raw[self].kids do
		if kid.Name == name then
			return kid
		end
	end
	return nil
end
methods.WaitForChild = methods.FindFirstChild
function methods:FindFirstAncestorOfClass(class)
	local at = raw[self].props.Parent
	while at and at.ClassName ~= class do
		at = raw[at].props.Parent
	end
	return at
end
-- Of `game`, which is no instance here, is everything whose topmost parent is a service.
function methods:IsDescendantOf(other)
	local at = raw[self].props.Parent
	while at and at ~= other do
		if raw[at].props.Parent == nil then
			return at == Roblox.player.Parent or at == Roblox.workspace
		end
		at = raw[at].props.Parent
	end
	return at ~= nil
end
function methods:FindFirstChildOfClass(class)
	for _, kid in raw[self].kids do
		if kid.ClassName == class then
			return kid
		end
	end
	return nil
end
function methods:Clone()
	local copy = new(self.ClassName)
	for k, v in raw[self].props do
		if k ~= "Parent" then
			raw[copy].props[k] = v
		end
	end
	raw[copy].attributes = table.clone(raw[self].attributes)
	for _, kid in raw[self].kids do
		kid:Clone().Parent = copy
	end
	return copy
end
function methods:GetAttribute(name) return raw[self].attributes[name] end
function methods:SetAttribute(name, value)
	local data = raw[self]
	local before = data.attributes[name]
	data.attributes[name] = value
	local listeners = data.signals[`attribute {name}`]
	if before ~= value and listeners then
		listeners:Fire()
	end
end
function methods:GetAttributeChangedSignal(name)
	local signals, key = raw[self].signals, `attribute {name}`
	signals[key] = signals[key] or signal()
	return signals[key]
end
function methods:PivotTo(cf) self.CFrame = cf end
function methods:GetPivot() return self.CFrame end
function methods:Emit() end
function methods:Play() self.IsPlaying = true end
function methods:Stop() self.IsPlaying, self.TimePosition = false, 0 end
function methods:GetPlayingAnimationTracks() return {} end
function methods:GetPlayers() return self:GetChildren() end

-- ---------------------------------------------------------------- where things are on screen
-- The screen inside Roblox's safe area. Its corner is at 0, 0 here.
Roblox.screen = flat(1920, 1022)
local function udim2(value: any): any
	return if type(value) == "table" and #value == 4 then value else { 0, 0, 0, 0 }
end
-- Scales, offsets, anchors, UIScale and square icons, as Roblox lays them out. Rotation is ignored.
function Roblox.absolute(self): any
	local props = raw[self].props
	if props.ClassName == "ScreenGui" then
		return { AbsoluteSize = Roblox.screen, AbsolutePosition = flat(0, 0), factor = 1 }
	end
	assert(GUI[props.ClassName] and props.Parent, `{props.ClassName} {props.Name} is not on the screen`)
	local parent = Roblox.absolute(props.Parent)
	local scale = self:FindFirstChildOfClass("UIScale")
	local own = if scale then scale.Scale or 1 else 1
	local factor = parent.factor * own
	local s, p, a = udim2(props.Size), udim2(props.Position), props.AnchorPoint or flat(0, 0)
	local size = flat(parent.AbsoluteSize.X * s[1] * own + s[2] * factor, parent.AbsoluteSize.Y * s[3] * own + s[4] * factor)
	if self:FindFirstChildOfClass("UIAspectRatioConstraint") then
		local side = math.min(size.X, size.Y)
		size = flat(side, side)
	end
	local at = parent.AbsolutePosition
		+ flat(parent.AbsoluteSize.X * p[1] + p[2] * parent.factor, parent.AbsoluteSize.Y * p[3] + p[4] * parent.factor)
		- size * a
	return { AbsoluteSize = size, AbsolutePosition = at, factor = factor }
end

-- ---------------------------------------------------------------- services
local workspace = new("Workspace")
-- the clock servers and clients share
workspace.GetServerTimeNow = function() return 1_800_000_000 + now end
local camera = new("Camera")
camera.FieldOfView, camera.CameraType = 70, Enum.CameraType.Custom
camera.ViewportSize = { X = 800, Y = 370 }
workspace.CurrentCamera = camera
function methods:BulkMoveTo(parts, cfs)
	for i, p in parts do
		p.CFrame = cfs[i]
	end
end

local running: { [any]: { [string]: any } } = setmetatable({}, { __mode = "k" }) :: any
local TweenService = {}
function TweenService:Create(target, info, goal): any
	local tween = { Completed = signal() }
	local thread: any
	function tween:Play()
		running[target] = running[target] or {}
		for key in goal do
			running[target][key] = tween
		end
		thread = task.delay(info.seconds, function()
			for key, value in goal do
				if running[target][key] == tween then
					target[key] = value
				end
			end
			thread = nil
			tween.Completed:Fire(Enum.PlaybackState.Completed)
		end)
	end
	function tween:Cancel()
		if thread then
			task.cancel(thread)
			tween.Completed:Fire(Enum.PlaybackState.Cancelled)
		end
	end
	return tween
end

-- How often making a mesh still has to fail, as Roblox does when memory is short.
Roblox.failures = 0
Roblox.bakes = 0
Roblox.bakeSeconds = 0
Roblox.openMeshes = 0
local AssetService = {}
function AssetService:CreateEditableMesh()
	Roblox.openMeshes += 1
	return { Destroy = function() Roblox.openMeshes -= 1 end }
end
function AssetService:CreateDataModelContentAsync()
	if Roblox.bakeSeconds > 0 then
		task.wait(Roblox.bakeSeconds)
	end
	if Roblox.failures > 0 then
		Roblox.failures -= 1
		error("out of memory")
	end
	Roblox.bakes += 1
	return Enum.CreateContentResult.Success, "content"
end
function AssetService:CreateMeshPartAsync() return new("MeshPart") end

local StarterGui = { reset = true }
function StarterGui:SetCore(_, value) StarterGui.reset = value end
Roblox.StarterGui = StarterGui

local Players = new("Players")
local player = new("Player")
player.Parent = Players
Players.LocalPlayer = player
local playerGui, playerScripts = new("PlayerGui"), new("PlayerScripts")
playerGui.Name, playerScripts.Name = "PlayerGui", "PlayerScripts"
playerGui.Parent, playerScripts.Parent = player, player
player.PlayerScripts = playerScripts
Roblox.player = player

local Lighting = new("Lighting")
Lighting.ExposureCompensation = 0.1
Roblox.Lighting, Roblox.workspace = Lighting, workspace

local ReplicatedStorage = new("ReplicatedStorage")
-- A service whose properties tell when they change.
local function watched(props: { [string]: any }): any
	local signals: { [string]: any } = {}
	local service = {}
	function service:GetPropertyChangedSignal(name)
		signals[name] = signals[name] or signal()
		return signals[name]
	end
	return setmetatable(service, {
		__index = props,
		__newindex = function(_, key, value)
			local before = props[key]
			props[key] = value
			if before ~= value and signals[key] then
				signals[key]:Fire()
			end
		end,
	})
end
Roblox.UserInputService = watched({ TouchEnabled = false, MouseEnabled = true })
Roblox.UserInputService.GetStringForKeyCode = function(_, key) return key.Name end
Roblox.GuiService = watched({})
-- the actions bound now, by name, with their keys
Roblox.actions = {}
local ContextActionService = {}
function ContextActionService:BindActionAtPriority(name, act, _, _, ...)
	Roblox.actions[name] = { act = act, keys = { ... } }
end
function ContextActionService:UnbindAction(name) Roblox.actions[name] = nil end
local services = {
	Lighting = Lighting, Players = Players, TweenService = TweenService, AssetService = AssetService, StarterGui = StarterGui,
	ReplicatedStorage = ReplicatedStorage, UserInputService = Roblox.UserInputService,
	GuiService = Roblox.GuiService, ContextActionService = ContextActionService,
	RunService = { RenderStepped = RenderStepped, Heartbeat = RenderStepped, PreSimulation = PreSimulation, BindToRenderStep = function(_, _, _, f) table.insert(steps, f) end },
	-- zeros: as many empty meshes as a file can hold
	EncodingService = { Base64Decode = function() return buffer.create(6) end, DecompressBuffer = function() return buffer.create(6000) end },
	SoundService = new("SoundService"), Debris = { AddItem = function() end },
}

local function holder(name: string)
	return { new = function(...) return { kind = name, ... } end }
end
local keys = holder("keypoint")
local env = {
	game = { GetService = function(_, name)
		services[name] = services[name] or new(name)
		return services[name]
	end },
	workspace = workspace, task = task, Enum = Enum, Vector3 = Vector3, CFrame = CFrame,
	Color3 = { new = color, fromRGB = function(r, g, b) return color(r / 255, g / 255, b / 255) end },
	Vector2 = { new = flat, zero = flat(0, 0), one = flat(1, 1) }, UDim = holder("UDim"), ColorSequenceKeypoint = keys, ColorSequence = holder("ColorSequence"),
	UDim2 = { new = function(...) return { ... } end, fromScale = function(x, y) return { x, 0, y, 0 } end, fromOffset = function(x, y) return { 0, x, 0, y } end },
	TweenInfo = { new = function(seconds) return { seconds = seconds or 1 } end },
	NumberRange = { new = function(a, b) return { Min = a, Max = b or a } end },
	NumberSequenceKeypoint = { new = function(t, v) return { Time = t, Value = v } end },
	NumberSequence = { new = function(list) return { Keypoints = if type(list) == "table" then list else {} } end },
	Font = { new = function(name) return name end },
	Content = { fromObject = function(o) return o end },
	Instance = { new = new },
	Random = { new = function()
		return {
			NextNumber = function(_, a, b) return (a or 0) + math.random() * ((b or 1) - (a or 0)) end,
			NextInteger = function(_, a, b) return math.random(a, b) end,
			NextUnitVector = function() return (vec(math.random() - 0.5, math.random() - 0.5, math.random() + 0.01)).Unit end,
		}
	end },
	os = { clock = function() return now end },
	warn = function() end,
}

-- ---------------------------------------------------------------- modules
local modules, loaded, sources = {}, {}, {}
local function folder(path: string): any
	if not modules[path] then
		local up, name = path:match("^(.*)/([^/]+)$")
		local item = new("ModuleScript")
		item.Name = name or path
		modules[path] = item
		if up then
			item.Parent = folder(up)
		end
	end
	return modules[path]
end
local shared = new("Folder")
shared.Name = "BossHunt"
shared.Parent = ReplicatedStorage

function Roblox.source(path: string, text: any)
	sources[folder(path)] = { path = path, text = text }
	if path:sub(1, 7) == "shared/" then
		folder("shared").Name = "Shared"
		folder("shared").Parent = shared
	end
end

function env.require(item: any): any
	if not loaded[item] then
		local source = assert(sources[item], `no source for {item and item.Name}`)
		if type(source.text) ~= "string" then
			loaded[item] = source.text
			return source.text
		end
		local chunk, problem = loadstring(source.text, source.path)
		assert(chunk, problem)
		setfenv(chunk, setmetatable({ script = item }, { __index = function(_, key)
			local mine = env[key]
			return if mine ~= nil then mine else getfenv(0)[key]
		end }) :: any)
		loaded[item] = chunk()
	end
	return loaded[item]
end
function Roblox.require(path: string): any
	return env.require(folder(path))
end
-- The instance behind a path, to hang it somewhere else in the tree.
function Roblox.item(path: string): any
	return folder(path)
end
function Roblox.service(name: string): any
	return env.game:GetService(name)
end
-- Forgets a loaded module, to run it again under other circumstances.
function Roblox.forget(path: string)
	loaded[folder(path)] = nil
end

function Roblox.dead(instance: any): boolean
	return raw[instance].dead == true
end
Roblox.Vector2 = env.Vector2
Roblox.sound = services.SoundService
Roblox.new = new
Roblox.task, Roblox.Vector3, Roblox.CFrame, Roblox.Enum = task, Vector3, CFrame, Enum
return Roblox
