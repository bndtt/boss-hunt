--!strict
-- What a gain in power looks like once the player is back in control: soul drops fly into the power panel, the number
-- counts up with them, then the bar at the top fills. It only moves pictures and never holds the player up.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Sfx = require(script.Parent.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Gain = {}

-- The parts of the HUD it moves. setPower and setBar draw one value; mood says what a bar value means to the player.
export type Parts = {
	power: GuiObject,
	goal: GuiObject,
	track: Frame,
	setPower: (number) -> (),
	setBar: (number) -> (),
	mood: (number) -> string, -- "no", "timed" or "yes"
}
export type Bar = { from: number, to: number, max: number, icon: string }
export type Show = {
	rarity: number,
	boss: boolean,
	from: number,
	to: number,
	bar: Bar?, -- nil when every boss is beaten and there is no bar
	done: (() -> ())?,
}

type Drop = { frame: Frame, wait: number, age: number, life: number, from: Vector2, bend: Vector2, landed: number? }
type Run = {
	show: Show,
	age: number,
	fly: number,
	stagger: number,
	fill: number,
	base: number, -- the damage before the first of several gains that ran into each other
	mood: string,
	landed: boolean,
	filling: boolean,
}

local gui = Screen.gui("BossHuntGain", 17)

local parts: Parts
local edge: Frame
local drops: { Drop } = {}
local current: Run? = nil
local connection: RBXScriptConnection? = nil

local function middle(target: GuiObject): Vector2
	return Screen.localPoint(gui, target.AbsolutePosition + target.AbsoluteSize / 2)
end

-- Where the player stands on screen, or the middle of it.
local function origin(): Vector2
	local size = gui.AbsoluteSize
	local character = Players.LocalPlayer.Character
	local camera = workspace.CurrentCamera
	if character and camera then
		local point = camera:WorldToScreenPoint(character:GetPivot().Position)
		local at = Screen.localPoint(gui, Vector2.new(point.X, point.Y))
		if point.Z > 0 and at.X > 0 and at.Y > 0 and at.X < size.X and at.Y < size.Y then
			return at
		end
	end
	return size / 2
end

local function screenScale(): number
	return math.clamp(math.min(gui.AbsoluteSize.X / 800, gui.AbsoluteSize.Y / 400), 0.8, 1.7)
end

-- A small swell; Kit.pop's bounce from half size would blank out a number that is being read.
local function bump(target: GuiObject, amount: number)
	local scale = target:FindFirstChildOfClass("UIScale") or Kit.new("UIScale", {}, target)
	local rest = scale:GetAttribute("Rest")
	if not rest then
		rest = scale.Scale
		scale:SetAttribute("Rest", rest)
	end
	scale.Scale = rest * amount
	TweenService:Create(scale, TweenInfo.new(0.3, Enum.EasingStyle.Back), { Scale = rest }):Play()
end

local function round(target: Instance)
	Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, target)
end

local function newDrop(rarity: number, size: number): Frame
	local frame = Kit.box(gui, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Size = UDim2.fromOffset(size, size),
		Visible = false,
	})
	local tail = Kit.box(frame, {
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(3.2, 0.62),
		BackgroundTransparency = 0,
	})
	round(tail)
	Kit.new("UIGradient", { Transparency = NumberSequence.new(1, 0.25) }, tail)
	Theme.paint(tail, "BackgroundColor3", rarity)
	for _, layer in { { 2.1, 0.8 }, { 1.45, 0.6 }, { 1, 0 } } do
		local glow = Kit.box(frame, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.fromScale(layer[1], layer[1]),
			BackgroundTransparency = layer[2],
		})
		round(glow)
		Theme.paint(glow, "BackgroundColor3", rarity)
	end
	local core = Kit.box(frame, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(0.56, 0.56),
		BackgroundTransparency = 0,
		BackgroundColor3 = Color3.new(1, 1, 1),
	})
	round(core)
	return frame
end

local function ringAt(at: Vector2, size: number, color: Color3, seconds: number)
	local ring = Kit.box(gui, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromOffset(at.X, at.Y),
		Size = UDim2.fromOffset(size * 0.3, size * 0.3),
	})
	round(ring)
	local stroke = Kit.stroke(ring, color, 5)
	local info = TweenInfo.new(seconds, Enum.EasingStyle.Quad)
	TweenService:Create(ring, info, { Size = UDim2.fromOffset(size, size) }):Play()
	TweenService:Create(stroke, info, { Transparency = 1, Thickness = 1 }):Play()
	task.delay(seconds, ring.Destroy, ring)
end

local function flash(color: Color3, seconds: number)
	local light = Kit.box(parts.track, {
		Size = UDim2.fromScale(1, 1),
		BackgroundTransparency = 0.1,
		BackgroundColor3 = color,
		ZIndex = 5,
	})
	Kit.corner(light, 7)
	TweenService:Create(light, TweenInfo.new(seconds), { BackgroundTransparency = 1 }):Play()
	task.delay(seconds, light.Destroy, light)
end

local function onTrack(fraction: number): Vector2
	local at, size = parts.track.AbsolutePosition, parts.track.AbsoluteSize
	return Screen.localPoint(gui, at + Vector2.new(size.X * math.clamp(fraction, 0, 1), size.Y / 2))
end

local function celebrate(mood: string)
	local scale = screenScale()
	if mood == "yes" then
		flash(Theme.white, 0.7)
		ringAt(onTrack(0.5), 330 * scale, Theme.green, 0.6)
		ringAt(onTrack(1), 120 * scale, Theme.gold, 0.45)
		bump(parts.goal, 1.16)
		for index, speed in { 1.5, 1.9, 2.4 } do
			task.delay((index - 1) * 0.08, Sfx.play, "perfect", speed, "ready", index > 1)
		end
	else
		flash(Theme.gold, 0.4)
		ringAt(onTrack(edge.Position.X.Scale), 110 * scale, Theme.gold, 0.45)
		Sfx.play("good", 1.6)
	end
end

local function chip(show: Show, base: number)
	local bar = show.bar
	local amount = if bar then bar.to - base else show.to - show.from
	if amount < 1 then
		return
	end
	local scale = screenScale()
	local beside = if bar then parts.goal else parts.power
	local width, height = 116, 36
	local corner = Screen.localPoint(gui, beside.AbsolutePosition)
	local x = math.min(corner.X + beside.AbsoluteSize.X + 14 * scale, gui.AbsoluteSize.X - (width + 6) * scale)
	-- the row under the bar's roof, where the bar itself is
	local y = if bar then middle(parts.track).Y else middle(beside).Y
	local holder = Kit.box(gui, {
		AnchorPoint = Vector2.new(0, 0.5),
		Position = UDim2.fromOffset(x, y),
		Size = UDim2.fromOffset(width, height),
	})
	Kit.new("UIScale", { Scale = scale }, holder)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), Tone = "night", Frame = 0.75 })
	Icons.make(panel, if bar then bar.icon else "power", { Position = UDim2.fromOffset(5, 3), Size = UDim2.fromOffset(30, 30) })
	Kit.text(panel, {
		Position = UDim2.fromOffset(38, 6),
		Size = UDim2.fromOffset(72, 24),
		Text = `+{Format.short(amount)}`,
		TextColor3 = Theme.green,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	Kit.pop(panel)
	local stay = Tune.get("gainStay")
	task.delay(stay, function()
		local shrink = panel:FindFirstChildOfClass("UIScale")
		if shrink then
			TweenService:Create(shrink, TweenInfo.new(0.18, Enum.EasingStyle.Back, Enum.EasingDirection.In), { Scale = 0 }):Play()
		end
		task.delay(0.2, holder.Destroy, holder)
	end)
end

local function ease(a: number): number
	return 1 - (1 - a) ^ 3
end

local function flyDrops(dt: number)
	local target: Vector2? = nil
	for index = #drops, 1, -1 do
		local drop = drops[index]
		drop.age += dt
		local a = (drop.age - drop.wait) / drop.life
		if a >= 1 then
			drop.frame:Destroy()
			table.remove(drops, index)
			if drop.landed then
				bump(parts.power, 1.1)
				Sfx.play("tick", 1 + 1.4 * drop.landed)
			end
			continue
		elseif a < 0 then
			continue
		end
		local goal = target or middle(parts.power)
		target = goal
		-- hangs for a moment, then is sucked in
		local t = a * a * (1.6 - 0.6 * a)
		local at = drop.from:Lerp(drop.bend, t):Lerp(drop.bend:Lerp(goal, t), t)
		local way = drop.from:Lerp(drop.bend, t) - drop.bend:Lerp(goal, t)
		drop.frame.Position = UDim2.fromOffset(at.X, at.Y)
		drop.frame.Rotation = math.deg(math.atan2(-way.Y, -way.X))
		drop.frame.Visible = true
	end
end

local function advance(run: Run, dt: number)
	local show, bar = run.show, run.show.bar
	run.age += dt
	local counted = math.clamp((run.age - run.fly) / run.stagger, 0, 1)
	if counted > 0 and not run.landed then
		run.landed = counted >= 1
		parts.setPower(show.from + (show.to - show.from) * counted)
	end
	if counted < 1 then
		return
	end
	local filled = if bar then math.clamp((run.age - run.fly - run.stagger) / run.fill, 0, 1) else 1
	if bar then
		if not run.filling then
			run.filling = true
			Sfx.play("absorb", 1.5, "bar_fill")
		end
		local value = bar.from + (bar.to - bar.from) * ease(filled)
		parts.setBar(value)
		local fraction = if bar.max > 0 then value / bar.max else 1
		edge.Position = UDim2.fromScale(math.min(fraction, 1), 0.5)
		edge.Visible = filled < 1 and fraction < 1
		local mood = parts.mood(value)
		if mood ~= run.mood then
			run.mood = mood
			celebrate(mood)
		end
	end
	if filled >= 1 then
		current = nil
		edge.Visible = false
		chip(show, run.base)
		bump(parts.goal, 1.08)
		if show.done then
			show.done()
		end
	end
end

local function step(dt: number)
	flyDrops(dt)
	if current then
		advance(current, dt)
	end
	if not current and #drops == 0 and connection then
		connection:Disconnect()
		connection = nil
	end
end

function Gain.build(hud: Parts)
	parts = hud
	edge = Kit.box(hud.track, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Size = UDim2.new(0, 5, 1, 8),
		BackgroundTransparency = 0,
		BackgroundColor3 = Color3.new(1, 1, 1),
		ZIndex = 4,
		Visible = false,
	})
	Kit.corner(edge, 3)
	for index, width in { 14, 26 } do
		local glow = Kit.box(edge, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.new(0, width, 1, 0),
			BackgroundTransparency = 0.45 + 0.2 * index,
			BackgroundColor3 = Color3.new(1, 1, 1),
			ZIndex = 0,
		})
		Kit.corner(glow, width // 2)
	end
end

function Gain.isRunning(): boolean
	return current ~= nil
end

-- A gain that arrives while one runs takes over from what is on screen; the drops already in the air still land.
function Gain.play(show: Show)
	local before = current
	local slow = if show.boss then Tune.get("gainBossTime") else 1
	local bar = show.bar
	local run: Run = {
		show = show,
		age = 0,
		fly = Tune.get("gainFly") * slow,
		stagger = math.max(0.01, Tune.get("gainCount") * slow),
		fill = math.max(0.01, Tune.get("gainFill") * slow),
		base = if before and before.show.bar and bar and before.show.bar.icon == bar.icon then before.base elseif bar then bar.from else 0,
		mood = if bar then parts.mood(bar.from) else "no",
		landed = false,
		filling = false,
	}
	current = run
	edge.Visible = false

	local count = math.floor(Tune.get("gainDrops") * (if show.boss then Tune.get("gainBossDrops") else 1) + 0.5)
	local size = Tune.get("gainDropSize") * screenScale() * (if show.boss then 1.4 else 1)
	local from, goal = origin(), middle(parts.power)
	local along = goal - from
	local across = Vector2.new(-along.Y, along.X)
	for index = 1, count do
		local late = if count > 1 then (index - 1) / (count - 1) else 0
		local start = from + Vector2.new(math.random() - 0.5, math.random() - 0.5) * 60 * screenScale()
		local side = if index % 2 == 0 then 1 else -1
		table.insert(drops, {
			frame = newDrop(show.rarity, size * (0.75 + 0.5 * math.random())),
			wait = run.stagger * late,
			age = 0,
			life = run.fly,
			from = start,
			-- first away from the panel, so that they swing round into it
			bend = start - along * (0.1 + 0.25 * math.random()) + across * side * (0.25 + 0.4 * math.random()),
			landed = late,
		})
	end
	if not connection then
		connection = RunService.RenderStepped:Connect(step)
	end
end

-- Straight to the end without a show, for when the HUD goes away. done is not called.
function Gain.finish()
	for _, drop in drops do
		drop.frame:Destroy()
	end
	table.clear(drops)
	local run = current
	if run then
		current = nil
		edge.Visible = false
		parts.setPower(run.show.to)
		if run.show.bar then
			parts.setBar(run.show.bar.to)
		end
	end
end

function Gain.setVisible(visible: boolean)
	gui.Enabled = visible
end

return Gain
