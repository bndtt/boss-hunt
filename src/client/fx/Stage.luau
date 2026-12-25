-- Camera shots, screen effects and the lock on player controls while a show plays.
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Clock = require(script.Parent.Clock)
local Mesh = require(script.Parent.Mesh)
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Tune = require(shared:WaitForChild("Tune"))
local Layout = require(shared:WaitForChild("Layout"))

-- subject: what the camera is filming on the road, set while a strike plays
local Stage = { active = false, subject = nil :: Vector3? }
local camera = workspace.CurrentCamera
local player = Players.LocalPlayer
local rnd = Random.new()

local grade = Instance.new("ColorCorrectionEffect")
grade.Name = "FxGrade"
grade.Parent = Lighting
local bloom = Instance.new("BloomEffect")
bloom.Name = "FxBloom"
bloom.Intensity, bloom.Size, bloom.Threshold = Tune.get("bloom"), 24, 1.5
bloom.Parent = Lighting
Tune.changed("bloom", function()
	bloom.Intensity = Tune.get("bloom")
end)
local blur = Instance.new("BlurEffect")
blur.Name = "FxBlur"
blur.Size = 0
blur.Parent = Lighting

local gui = Instance.new("ScreenGui")
gui.Name = "FxScreen"
gui.ScreenInsets = Enum.ScreenInsets.None -- the cinema bars and flashes also cover a phone's notch
gui.ResetOnSpawn = false
gui.DisplayOrder = 40
gui.Parent = player:WaitForChild("PlayerGui")
Stage.gui = gui

local function fill(name: string, color: Color3, z: number): Frame
	local f = Instance.new("Frame")
	f.Name = name
	f.BorderSizePixel = 0
	f.BackgroundColor3 = color
	f.BackgroundTransparency = 1
	f.Size = UDim2.fromScale(1, 1)
	f.ZIndex = z
	f.Active = false
	f.Parent = gui
	return f
end
local flash = fill("Flash", Color3.new(1, 1, 1), 20)
local barTop, barBottom = fill("BarTop", Color3.new(), 10), fill("BarBottom", Color3.new(), 10)
barTop.Size, barBottom.Size = UDim2.fromScale(1, 0), UDim2.fromScale(1, 0)
barTop.BackgroundTransparency, barBottom.BackgroundTransparency = 0, 0
barBottom.AnchorPoint, barBottom.Position = Vector2.new(0, 1), UDim2.fromScale(0, 1)

local lineBox = Instance.new("Frame")
lineBox.Name = "Lines"
lineBox.BackgroundTransparency = 1
lineBox.AnchorPoint = Vector2.new(0.5, 0.5)
lineBox.Position = UDim2.fromScale(0.5, 0.5)
lineBox.Size = UDim2.fromScale(1, 1)
lineBox.SizeConstraint = Enum.SizeConstraint.RelativeXX
lineBox.ZIndex = 9
lineBox.Visible = false
lineBox.Parent = gui
local lines = {}
for i = 1, 56 do
	local pivot = Instance.new("Frame")
	pivot.BackgroundTransparency = 1
	pivot.AnchorPoint = Vector2.new(0.5, 0.5)
	pivot.Position = UDim2.fromScale(0.5, 0.5)
	pivot.Size = UDim2.fromScale(1.4, 0)
	pivot.Parent = lineBox
	local f = Instance.new("Frame")
	f.BorderSizePixel = 0
	f.AnchorPoint = Vector2.new(1, 0.5)
	f.Position = UDim2.fromScale(1, 0.5)
	f.BackgroundColor3 = Color3.new(1, 1, 1)
	f.ZIndex = 9
	f.Parent = pivot
	local g = Instance.new("UIGradient")
	g.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 1), NumberSequenceKeypoint.new(0.55, 0.35), NumberSequenceKeypoint.new(1, 0) })
	g.Parent = f
	lines[i] = { pivot = pivot, bar = f }
end

-- ---------------------------------------------------------------- camera
local shot: { fn: (number) -> (CFrame, number?), t0: number }? = nil
local trauma, punch = 0, 0
local saved: any = nil
local restoreToken = 0

RunService:BindToRenderStep("BossHuntCamera", Enum.RenderPriority.Camera.Value + 1, function(dt)
	trauma = math.max(0, trauma - dt * 1.9)
	punch *= math.exp(-dt * 9)
	if not shot then
		return
	end
	camera = workspace.CurrentCamera
	camera.CameraType = Enum.CameraType.Scriptable
	local cf, fov = shot.fn(Clock.t - shot.t0)
	-- A shot from inside the cliffs moves in along the line to its subject, and widens to keep the same framing.
	local subject, limit = Stage.subject, Layout.HALF_WIDTH - Tune.get("cameraWallGap")
	if subject and math.abs(cf.X) > limit and math.abs(subject.X) < limit then
		local side = if cf.X > 0 then limit else -limit
		local k = (side - subject.X) / (cf.X - subject.X)
		cf += (subject - cf.Position) * (1 - k)
		fov = math.deg(2 * math.atan(math.tan(math.rad((fov or 60) / 2)) / math.max(k, 0.3)))
	end
	-- low shots near an edge would end up inside the next step
	local sunk = Layout.ground(cf.Position) + Tune.get("cameraClearance") - cf.Position.Y
	if sunk > 0 then
		cf += Vector3.new(0, sunk, 0)
	end
	local s, t = trauma * trauma, os.clock() * 27
	cf *= CFrame.new(math.noise(t, 1) * s * 1.6, math.noise(t, 7) * s * 1.6, 0) * CFrame.Angles(math.noise(t, 3) * s * 0.09, math.noise(t, 5) * s * 0.09, math.noise(t, 9) * s * 0.16)
	camera.CFrame = cf
	camera.FieldOfView = math.clamp((fov or 60) + punch, 12, 118)
	-- Keep the avatar inside the streaming/animation focus while the camera is elsewhere.
	camera.Focus = cf * CFrame.new(0, 0, -20)
end)

function Stage.shot(fn: (number) -> (CFrame, number?))
	shot = { fn = fn, t0 = Clock.t }
end
function Stage.look(from: Vector3, at: Vector3, fov: number?, roll: number?)
	Stage.shot(function()
		return CFrame.lookAt(from, at) * CFrame.Angles(0, 0, math.rad(roll or 0)), fov
	end)
end
-- A dolly: from -> to while looking from atA -> atB.
function Stage.dolly(a: Vector3, b: Vector3, atA: Vector3, atB: Vector3, seconds: number, fovA: number, fovB: number, ease: ((number) -> number)?, roll: number?)
	local e = ease or Clock.Ease.out
	Stage.shot(function(t)
		local k = e(math.clamp(t / seconds, 0, 1))
		return CFrame.lookAt(a:Lerp(b, k), atA:Lerp(atB, k)) * CFrame.Angles(0, 0, math.rad((roll or 0) * (1 - k))), fovA + (fovB - fovA) * k
	end)
end
function Stage.shake(amount: number)
	trauma = math.min(1.25, math.max(trauma, amount))
end
function Stage.punch(amount: number)
	punch += amount
end

local function controls()
	local ok, module = pcall(function()
		return (require(player.PlayerScripts:WaitForChild("PlayerModule", 2)) :: any):GetControls()
	end)
	return if ok then module else nil
end

function Stage.begin()
	restoreToken += 1
	if Stage.active then
		return
	end
	Stage.active = true
	camera = workspace.CurrentCamera
	saved = { fov = camera.FieldOfView, controls = controls(), rel = nil }
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if root then
		saved.rel = root.CFrame:ToObjectSpace(camera.CFrame)
	end
	if saved.controls then
		pcall(saved.controls.Disable, saved.controls)
	end
	Stage.look(camera.CFrame.Position, camera.CFrame.Position + camera.CFrame.LookVector, camera.FieldOfView)
end

-- Gives control back. With `keep` seconds, another Stage.begin inside that time carries on without a visible jump.
function Stage.finish(keep: number?)
	restoreToken += 1
	local token = restoreToken
	task.delay(keep or 0, function()
		if token ~= restoreToken or not Stage.active then
			return
		end
		Stage.bars(false)
		Stage.night(nil)
		Stage.grade({})
		Stage.lines(0)
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		local from, fromFov = camera.CFrame, camera.FieldOfView
		if root and saved.rel and (from.Position - root.Position).Magnitude < 400 then
			local goal = root.CFrame * saved.rel
			local t0 = os.clock()
			while os.clock() - t0 < 0.3 and token == restoreToken do
				local k = Clock.Ease.both((os.clock() - t0) / 0.3)
				Stage.shot(function()
					return from:Lerp(goal, k), fromFov + (saved.fov - fromFov) * k
				end)
				RunService.RenderStepped:Wait()
			end
			if token ~= restoreToken then
				return
			end
		end
		shot = nil
		camera.CameraType = Enum.CameraType.Custom
		camera.FieldOfView = saved.fov
		if saved.controls then
			pcall(saved.controls.Enable, saved.controls)
		end
		Stage.active = false
	end)
end

-- Darkens or brightens everything, on top of the place's own light. nil puts it back.
local ownExposure: number? = nil
function Stage.exposure(offset: number?)
	if offset then
		ownExposure = ownExposure or Lighting.ExposureCompensation
		Lighting.ExposureCompensation = ownExposure :: number + offset
	elseif ownExposure then
		Lighting.ExposureCompensation = ownExposure
		ownExposure = nil
	end
end

-- What a running cover or impact frame would leave on the screen if its scene were cut off.
local covering: Tween? = nil
local endImpact: (() -> ())? = nil

-- Emergency exit used when an effect fails: everything back to normal at once.
function Stage.reset()
	if covering then
		covering:Cancel()
		covering = nil
	end
	if endImpact then
		endImpact()
	end
	restoreToken += 1
	Stage.subject = nil
	shot = nil
	Clock.scale = 1
	flash.BackgroundTransparency = 1
	Stage.bars(false)
	Stage.night(nil, 0)
	Stage.grade({}, 0)
	Stage.lines(0)
	Stage.exposure(nil)
	blur.Size = 0
	workspace.CurrentCamera.CameraType = Enum.CameraType.Custom
	if saved then
		workspace.CurrentCamera.FieldOfView = saved.fov
		if saved.controls then
			pcall(saved.controls.Enable, saved.controls)
		end
	end
	Stage.active = false
end

-- ---------------------------------------------------------------- screen
function Stage.bars(on: boolean)
	local size = UDim2.fromScale(1, if on then 0.095 else 0)
	for _, b in { barTop, barBottom } do
		TweenService:Create(b, TweenInfo.new(0.28, Enum.EasingStyle.Quint), { Size = size }):Play()
	end
end

function Stage.grade(g: { b: number?, c: number?, s: number?, tint: Color3? }, seconds: number?)
	TweenService:Create(grade, TweenInfo.new(seconds or 0.25, Enum.EasingStyle.Quad), {
		Brightness = g.b or 0, Contrast = g.c or 0, Saturation = g.s or 0, TintColor = g.tint or Color3.new(1, 1, 1),
	}):Play()
end

function Stage.flash(color: Color3, hold: number, fade: number)
	flash.BackgroundColor3 = color
	flash.BackgroundTransparency = 0
	task.delay(hold, function()
		TweenService:Create(flash, TweenInfo.new(fade, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 }):Play()
	end)
end
-- Yields until the colour covers the screen.
function Stage.cover(color: Color3, seconds: number)
	flash.BackgroundColor3 = color
	flash.BackgroundTransparency = 1
	local tw = TweenService:Create(flash, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { BackgroundTransparency = 0 })
	covering = tw
	tw:Play()
	tw.Completed:Wait()
	covering = nil
end

function Stage.blur(size: number, seconds: number)
	TweenService:Create(blur, TweenInfo.new(seconds), { Size = size }):Play()
end

local lineToken = 0
-- Hand-drawn speed lines around the screen edge; they jump to new places about 20 times a second like drawn frames.
function Stage.lines(strength: number, color: Color3?)
	lineToken += 1
	local token = lineToken
	lineBox.Visible = strength > 0
	if strength <= 0 then
		return
	end
	task.spawn(function()
		while lineToken == token do
			for i, l in lines do
				l.pivot.Rotation = i / #lines * 360 + rnd:NextNumber(-4, 4)
				l.bar.BackgroundColor3 = color or Color3.new(1, 1, 1)
				local len = rnd:NextNumber(0.08, 0.2) * (0.55 + strength * 0.6)
				l.bar.Size = UDim2.new(len, 0, 0, rnd:NextInteger(2, math.ceil(3 + 9 * strength)))
				l.bar.Visible = rnd:NextNumber() < 0.35 + 0.6 * strength
			end
			task.wait(0.045)
		end
	end)
end

-- Night falls around the fight, so every light in the scene reads. Radius keeps the arena floor inside.
local night: MeshPart? = nil
function Stage.night(at: Vector3?, seconds: number?, tint: Color3?)
	local n = night
	if at then
		if not n then
			n = Mesh.piece("Fx", "night")
			night = n
			local stars = Mesh.piece("Fx", "stars")
			stars.Size = (stars:GetAttribute("Base") :: Vector3) * 278
			stars.Parent = n
		end
		assert(n)
		n.Material = Enum.Material.Neon
		n.Size = Vector3.one * 560
		n.CFrame = CFrame.new(at)
		n.Color = tint or Color3.new(1, 1, 1)
		;(n:FindFirstChildOfClass("MeshPart") :: MeshPart).CFrame = CFrame.new(at + (n:FindFirstChildOfClass("MeshPart") :: MeshPart):GetAttribute("Center") * 278)
		n.Transparency = 1
		n.Parent = workspace
		TweenService:Create(n, TweenInfo.new(seconds or 0.3), { Transparency = 0 }):Play()
	elseif n and n.Parent then
		local tw = TweenService:Create(n, TweenInfo.new(seconds or 0.35), { Transparency = 1 })
		tw:Play()
		tw.Completed:Once(function(state)
			if state == Enum.PlaybackState.Completed then
				n.Parent = nil
			end
		end)
	end
end

-- ---------------------------------------------------------------- impact frame
-- Two-tone drawn frame: a flat sheet hides the world and highlights draw the actors on top of it as pure silhouettes.
local sheet: MeshPart? = nil
function Stage.impactFrame(actors: { Instance }, steps: { { Color3 | number } })
	local s = sheet
	if not s then
		s = Mesh.piece("Fx", "sheet")
		sheet = s
	end
	assert(s)
	local marks = {}
	for _, a in actors do
		local h = Instance.new("Highlight")
		h.DepthMode = Enum.HighlightDepthMode.AlwaysOnTop
		h.FillTransparency, h.OutlineTransparency = 0, 0
		h.Adornee = a
		h.Parent = gui
		table.insert(marks, h)
	end
	local total = 0
	for _, step in steps do
		total += step[3] :: number
	end
	Clock.freeze(total)
	s.Parent = workspace
	local place = RunService.RenderStepped:Connect(function()
		local cam = workspace.CurrentCamera
		s.CFrame = cam.CFrame * CFrame.new(0, 0, -1.2) * CFrame.Angles(math.rad(90), 0, 0)
		s.Size = Vector3.new(14, 0.02, 10)
	end)
	local function done()
		endImpact = nil
		place:Disconnect()
		s.Parent = nil
		for _, h in marks do
			h:Destroy()
		end
	end
	endImpact = done
	for _, step in steps do
		s.Color = step[1] :: Color3
		for _, h in marks do
			h.FillColor = step[2] :: Color3
			h.OutlineColor = step[2] :: Color3
		end
		Stage.lines(1, step[2] :: Color3)
		local t0 = os.clock()
		while os.clock() - t0 < (step[3] :: number) / math.max(1, Clock.scale) do
			RunService.RenderStepped:Wait()
		end
	end
	done()
	Stage.lines(0)
end

return Stage
