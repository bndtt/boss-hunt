--!strict
-- Power (tap it for the stats menu), gold, the shop and travel buttons, the next goal and the region's seals. Nothing else.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Shop = require(script.Parent.Shop)
local Attach = require(script.Parent.Attach)
local Stats = require(script.Parent.Stats)
local Modal = require(script.Parent.Modal)
local Daily = require(script.Parent.Daily)
local Tags = require(script.Parent.Tags)
local Sfx = require(script.Parent.Sfx)
local RareNotice = require(script.Parent.RareNotice)
local WorldBar = require(script.Parent.WorldBar)
local Gain = require(script.Parent.Gain)
local Data = require(script.Parent.Parent.Game.Data)
local Fx = require(script.Parent.Parent.Game.Fx)

local Hud = {}

local gui = Screen.gui("BossHuntHud", 5)

local state: any = nil
local shownPower = 0
local shownGold = 0
local shownBar = 0
local started = false

local powerText: TextLabel
local goldText: TextLabel
local rateText: TextLabel
local powerRow: TextButton
local goalHolder: Frame
local goalArt: Frame
local goalFill: Frame
local goalMark: Frame
local goalText: TextLabel
local goalSign: Frame
local weaponArt: Frame
local badge: Frame

-- what the bar shows now (see Rules.goal), and what is drawn of it
local goal: any = nil
local goalKey: string? = nil
local signShown: string? = nil
-- the soul behind a rise in power that the player has not been shown yet
local waiting: { rarity: number, boss: boolean }? = nil
-- the bar is still on a region's power, which has just been reached
local holding = false
local weaponShown: string? = nil

local SEAL_SIZE, SEAL_GAP = 31, 6

type Seal = { species: string, box: Frame, art: Frame, lit: boolean }

local sealRow: Frame
local seals: { Seal } = {}
local sealRegion: string? = nil
local homeButton: TextButton
local gateButton: TextButton
local gateRegion: string? = nil
-- nil until the server has given tasks (Config.daily.on)
local dailyButton: TextButton? = nil
local dailyBadge: Frame
local fighting = false
local goalAside = false -- the world boss's bar stands in its place
local travel: ((string?) -> ())? = nil

local function setPower(value: number)
	shownPower = value
	local text = Format.short(value)
	if powerText.Text ~= text then
		powerText.Text = text
	end
end

-- What a bar at this value says: "yes" wins, "timed" wins with a perfect hit. The same answers as Rules.hint.
local function moodOf(value: number): string
	if not goal then
		return "no"
	elseif value >= goal.max then
		return "yes"
	end
	-- what attachments add to a perfect hit alone
	local kit = state and state.attachments
	local more = if kit
		then Data.Rules.boost(Data.Config, kit, state.weapon, "perfect", goal.species) / Data.Rules.boost(Data.Config, kit, state.weapon, "tap", goal.species)
		else 1
	return if goal.species and value * Data.Config.timing.perfectBonus * more >= goal.max then "timed" else "no"
end

local MOODS = { no = Theme.accent, timed = Theme.gold, yes = Theme.green }
local SIGNS: { [string]: string } = { timed = "timing", yes = "check" }

local function setBar(value: number)
	shownBar = value
	if not goal then
		return
	end
	local mood = moodOf(value)
	goalFill.Size = UDim2.fromScale(math.clamp(value / math.max(goal.max, 1), 0, 1), 1)
	goalFill.BackgroundColor3 = MOODS[mood]
	goalText.Text = `{Format.short(value)} / {Format.short(goal.max)}`
	if signShown ~= mood then
		signShown = mood
		goalSign:ClearAllChildren()
		if SIGNS[mood] then
			Icons.make(goalSign, SIGNS[mood], { Size = UDim2.fromScale(1, 1), ZIndex = 7 })
		end
	end
end

-- The reward and welcome cards leave the HUD in reach, a gamepad's selection reaches it behind any menu, and a strike
-- waits here for the server's answer: a menu opened then would lie over another one, or over the scene.
local function openMenu(open: () -> ())
	if fighting or Modal.isOpen() then
		Sfx.play("deny")
	else
		open()
	end
end

local newSquare: (x: number, icon: string, tone: string, onActivate: () -> ()) -> TextButton

local function build()
	local stats = Kit.box(gui, {
		AnchorPoint = Vector2.new(0, 0.5),
		Position = UDim2.new(0, 8, 0.4, 0),
		Size = UDim2.fromOffset(166, 88),
	})
	Screen.fit(gui, stats, 800, 400, 0.8, 1.7)

	-- jade and an arrow, like everything here that opens something
	powerRow = Kit.button(stats, { Size = UDim2.fromOffset(152, 38), Reach = { 4, 7, 4 }, Frame = 0.8, Tone = "jade", Selectable = true }, function()
		openMenu(Stats.open)
	end)
	local rest = powerRow:FindFirstChildOfClass("UIScale")
	if rest then
		-- a gain that lands in the middle of a press must not keep the pressed size
		rest:SetAttribute("Rest", 1)
	end
	Icons.make(powerRow, "up", {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromOffset(139, 19),
		Size = UDim2.fromOffset(14, 14),
		Rotation = 90,
	}, Theme.white)
	Icons.make(powerRow, "power", { Position = UDim2.fromOffset(-5, -9), Size = UDim2.fromOffset(48, 48) })
	powerText = Kit.text(powerRow, {
		Position = UDim2.fromOffset(46, 8),
		Size = UDim2.fromOffset(84, 23),
		TextXAlignment = Enum.TextXAlignment.Left,
	})

	local goldRow = Kit.panel(stats, { Position = UDim2.fromOffset(0, 48), Size = UDim2.fromOffset(152, 38), Frame = 0.8 })
	Kit.tassel(goldRow, 0.9, 26)
	Icons.make(goldRow, "coin", { Position = UDim2.fromOffset(-3, -2), Size = UDim2.fromOffset(42, 42) })
	goldText = Kit.text(goldRow, {
		Position = UDim2.fromOffset(46, 8),
		Size = UDim2.fromOffset(54, 23),
		TextColor3 = Theme.gold,
		TextXAlignment = Enum.TextXAlignment.Left,
	})
	rateText = Kit.text(goldRow, {
		Position = UDim2.fromOffset(100, 12),
		Size = UDim2.fromOffset(43, 15),
		TextColor3 = Theme.green,
		TextXAlignment = Enum.TextXAlignment.Right,
	})

	goalHolder = Kit.box(gui, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 2),
		Size = UDim2.fromOffset(258, 66),
		Visible = false,
	})
	Screen.fit(gui, goalHolder, 800, 400, 0.8, 1.7)
	local panel = Kit.panel(goalHolder, { Position = UDim2.fromOffset(0, 21), Size = UDim2.new(1, 0, 0, 42), Frame = 0.8 })
	Kit.roof(panel, 290, 29, 7)
	goalArt = Kit.box(panel, { Position = UDim2.fromOffset(7, 7), Size = UDim2.fromOffset(32, 32) })
	goalSign = Kit.box(panel, { Position = UDim2.fromOffset(28, 23), Size = UDim2.fromOffset(17, 17), ZIndex = 7 })
	local well = Kit.well(panel, { Position = UDim2.fromOffset(43, 12), Size = UDim2.fromOffset(204, 21) })
	local track = Kit.box(well, { Position = UDim2.fromOffset(2, 2), Size = UDim2.new(1, -4, 1, -4) })
	goalFill = Kit.box(track, { Size = UDim2.fromScale(0, 1), BackgroundTransparency = 0 })
	Kit.corner(goalFill, 7)
	Kit.new("UIGradient", {
		Rotation = 90,
		Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, Color3.new(1, 1, 1)),
			ColorSequenceKeypoint.new(0.45, Color3.fromRGB(225, 225, 225)),
			ColorSequenceKeypoint.new(1, Color3.fromRGB(135, 135, 150)),
		}),
	}, goalFill)
	-- past this mark a perfectly timed hit already wins
	goalMark = Kit.box(track, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Size = UDim2.new(0, 3, 1, 6),
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.gold,
		ZIndex = 2,
	})
	goalText = Kit.text(track, { Position = UDim2.fromScale(0, 0.04), Size = UDim2.fromScale(1, 0.96), ZIndex = 3 })
	sealRow = Kit.box(goalHolder, {
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 75),
		Size = UDim2.fromOffset(5 * SEAL_SIZE + 4 * SEAL_GAP, SEAL_SIZE),
	})

	Gain.build({
		power = powerRow,
		goal = goalHolder,
		track = track,
		setPower = setPower,
		setBar = setBar,
		mood = moodOf,
	})

	-- children of the stats block, so they scale and move with it
	newSquare = function(x: number, icon: string, tone: string, onActivate: () -> ()): TextButton
		local button = Kit.button(stats, {
			Position = UDim2.fromOffset(x, 98),
			Size = UDim2.fromOffset(52, 52),
			Tone = tone,
			Frame = 0.85,
			Selectable = true,
		}, onActivate)
		Icons.make(button, icon, { Position = UDim2.fromScale(0.06, 0.04), Size = UDim2.fromScale(0.88, 0.88) })
		return button
	end
	homeButton = newSquare(0, "home", "night", function()
		if travel then
			travel(nil)
		end
	end)
	gateButton = newSquare(60, "shrine", "jade", function()
		if travel and gateRegion then
			travel(gateRegion)
		end
	end)
	gateButton.Visible = false

	Tags.setCeiling(function(): number
		if goalAside then
			return WorldBar.bottom() + 4
		end
		if not goalHolder.Visible then
			return gui.AbsolutePosition.Y + 4
		end
		return sealRow.AbsolutePosition.Y + sealRow.AbsoluteSize.Y + 4
	end)
	RareNotice.build(gui)
	WorldBar.build(gui)

	local shopHolder = Kit.box(gui, {
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -10, 0.34, 0),
		Size = UDim2.fromOffset(76, 76),
	})
	Screen.fit(gui, shopHolder, 800, 400, 0.8, 1.7)
	local shopButton = Kit.button(shopHolder, { Size = UDim2.fromScale(1, 1), Selectable = true, Tone = "jade", Frame = 0.9 }, function()
		openMenu(Shop.open)
	end)
	Kit.frets(shopButton, 14, 7, { 1, 2, 3, 4 })
	Kit.tassel(shopButton, 0.5, 26)
	weaponArt = Kit.box(shopButton, { Position = UDim2.fromScale(-0.06, -0.1), Size = UDim2.fromScale(1.12, 1.12) })
	badge = Kit.panel(shopButton, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.06, 0.08),
		Size = UDim2.fromScale(0.34, 0.34),
		Tone = "gold",
		Frame = 0.55,
		ZIndex = 4,
		Visible = false,
	})
	Icons.make(badge, "up", { Position = UDim2.fromScale(0.18, 0.16), Size = UDim2.fromScale(0.64, 0.64) }, Theme.white)
end

local function canAfford(): boolean
	for _, weapon in Data.Config.weapons do
		if not state.owned[weapon.id] and Data.Rules.weaponSold(Data.Config, weapon.id, state) and state.gold >= weapon.price then
			return true
		end
	end
	local slot = Data.Rules.slotPrice(Data.Config, state.slots)
	return (slot ~= nil and state.gold >= slot) or Attach.canFill(state)
end

local function paintSeal(seal: Seal)
	Kit.skin(seal.box, if seal.lit then "jade" else "night")
	-- unlit is only the creature's outline, like the sockets on the gate
	local picture = seal.art:FindFirstChildWhichIsA("ViewportFrame")
	if picture then
		picture.ImageColor3 = if seal.lit then Color3.new(1, 1, 1) else Color3.fromRGB(8, 6, 14)
	end
end

local function celebrate(seal: Seal)
	-- a beat after the HUD returns, so the eye is there for it
	seal.lit = true
	task.delay(0.25, function()
		if not seal.box.Parent then
			return
		end
		paintSeal(seal)
		Kit.pop(seal.box)
		Sfx.play("perfect", 1, "seal")
		local ring = Kit.box(sealRow, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = seal.box.Position,
			Size = seal.box.Size,
			ZIndex = 6,
		})
		Kit.corner(ring, 8)
		local stroke = Kit.stroke(ring, Theme.gold, 4)
		local info = TweenInfo.new(0.6, Enum.EasingStyle.Quad)
		TweenService:Create(ring, info, { Size = UDim2.fromOffset(SEAL_SIZE * 2.6, SEAL_SIZE * 2.6) }):Play()
		TweenService:Create(stroke, info, { Transparency = 1 }):Play()
		task.delay(0.65, ring.Destroy, ring)
	end)
end

local function buildSeals(region: any)
	sealRegion = region.id
	sealRow:ClearAllChildren()
	table.clear(seals)
	for index, species in region.species do
		local centre = (index - 1) * (SEAL_SIZE + SEAL_GAP) + SEAL_SIZE / 2
		Kit.box(sealRow, {
			AnchorPoint = Vector2.new(0.5, 1),
			Position = UDim2.fromOffset(centre, 1),
			Size = UDim2.fromOffset(2, 9),
			BackgroundTransparency = 0,
			BackgroundColor3 = Theme.gold,
		})
		local box = Kit.panel(sealRow, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromOffset(centre, SEAL_SIZE / 2),
			Size = UDim2.fromOffset(SEAL_SIZE, SEAL_SIZE),
			Tone = "night",
			Frame = 0.6,
		})
		local art = Kit.box(box, { Position = UDim2.fromScale(0.08, 0.06), Size = UDim2.fromScale(0.84, 0.84) })
		Fx.picture(art, species, 1, 1)
		local seal: Seal = {
			species = species,
			box = box,
			art = art,
			lit = state.seals[species] == true,
		}
		table.insert(seals, seal)
		paintSeal(seal)
	end
end

local function updateSeals()
	local region = Data.Rules.currentRegion(Data.Config, state.seals)
	if region.id ~= sealRegion then
		buildSeals(region)
		return
	end
	for _, seal in seals do
		if not seal.lit and state.seals[seal.species] then
			celebrate(seal)
		end
	end
end

local function updateGate()
	local open = Data.Rules.openGate(Data.Config, state.seals)
	gateRegion = open
	if open and not gateButton.Visible then
		gateButton.Visible = true
		Kit.pop(gateButton)
	elseif not open then
		gateButton.Visible = false
	end
end

-- The day's tasks: a third square, next to the travel buttons.
local function updateDaily()
	local tasks = state.daily
	if tasks and not dailyButton then
		local button = newSquare(60, "tasks", "night", function()
			openMenu(Daily.open)
		end)
		dailyButton = button
		local rest = button:FindFirstChildOfClass("UIScale")
		if rest then
			rest:SetAttribute("Rest", 1)
		end
		dailyBadge = Kit.panel(button, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.94, 0.08),
			Size = UDim2.fromScale(0.44, 0.44),
			Tone = "gold",
			Frame = 0.55,
			ZIndex = 4,
			Visible = false,
		})
		Icons.make(dailyBadge, "check", { Position = UDim2.fromScale(0.18, 0.16), Size = UDim2.fromScale(0.64, 0.64) }, Theme.white)
	end
	local button = dailyButton
	if not button then
		return
	end
	button.Visible = tasks ~= nil
	-- the shrine button only appears once a gate is open
	button.Position = UDim2.fromOffset(if gateButton.Visible then 120 else 60, 98)
	local ready = Daily.isReady(tasks)
	if ready and not dailyBadge.Visible then
		Kit.pop(button)
	end
	dailyBadge.Visible = ready
end

local function drawGoalArt()
	goalArt:ClearAllChildren()
	if goal.species then
		Fx.picture(goalArt, goal.species, 1, 1)
	else
		Icons.make(goalArt, "power", { Position = UDim2.fromScale(-0.12, -0.16), Size = UDim2.fromScale(1.24, 1.24) })
		Icons.make(goalArt, "lock", { Position = UDim2.fromScale(0.52, 0.42), Size = UDim2.fromScale(0.5, 0.56), ZIndex = 5 })
	end
	-- past this mark a perfectly timed hit wins; there is no such thing for power
	goalMark.Visible = goal.species ~= nil
end

local function keyOf(value: any): string?
	return if value then value.species or `{value.region} power` else nil
end

local refresh: () -> ()

local function updateGoal()
	if holding and Gain.isRunning() and not waiting then
		return
	end
	local nextGoal = Data.Rules.goal(Data.Config, state)
	local gained = waiting
	waiting = nil
	-- a region's power is seen to fill up before the bar turns to the first creature behind it
	holding = gained ~= nil and goal ~= nil and goal.species == nil and keyOf(nextGoal) ~= goalKey
	if holding then
		nextGoal = { region = goal.region, species = nil, value = state.power, max = goal.max }
	end

	local before = goal
	local key = keyOf(nextGoal)
	local changed = key ~= goalKey
	goal, goalKey = nextGoal, key
	goalHolder.Visible = goal ~= nil and not goalAside
	goalMark.Position = UDim2.fromScale(1 / Data.Config.timing.perfectBonus, 0.5)
	if changed and goal then
		drawGoalArt()
		if before then
			Kit.pop(goalArt)
		end
	end

	if gained then
		if changed and goal then
			-- the old strength, measured against the new goal
			shownBar = if goal.species
				then Data.Rules.damage(Data.Config, shownPower, state.weapon, "tap", state.attachments, goal.species)
				else shownPower
			setBar(shownBar)
		end
		Gain.play({
			rarity = gained.rarity,
			boss = gained.boss,
			from = shownPower,
			to = state.power,
			bar = if goal
				then { from = shownBar, to = goal.value, max = goal.max, icon = if goal.species then "sword" else "power" }
				else nil,
			done = function()
				refresh()
			end,
		})
		return
	end
	local same = not changed and (not goal or (goal.value == before.value and goal.max == before.max))
	if Gain.isRunning() then
		if same then
			return
		end
		-- another weapon or goal in the middle of it
		Gain.finish()
	end
	setPower(state.power)
	if goal then
		-- a new goal starts where it is; the same goal glides there in the render step
		setBar(if changed then goal.value else shownBar)
	end
end

refresh = function()
	-- during a fight these wait, so the next goal and a new seal are not given away early
	if state and not fighting and gui.Enabled then
		updateGoal()
		updateSeals()
		updateGate()
		updateDaily()
	end
end

local function approach(shown: number, target: number, dt: number): number
	local value = shown + (target - shown) * (1 - math.exp(-6 * dt))
	return if math.abs(target - value) < 0.6 then target else value
end

function Hud.start()
	if started then
		return
	end
	started = true
	build()
	RunService.RenderStepped:Connect(function(dt)
		-- counting pauses while hidden, so the gain is seen arriving when the HUD returns
		if not state or not gui.Enabled then
			return
		end
		-- power has no easing of its own: a rise is always the Gain show
		if goal and shownBar ~= goal.value and not Gain.isRunning() then
			setBar(approach(shownBar, goal.value, dt))
		end
		shownGold = approach(shownGold, state.gold, dt)
		local gold = Format.short(shownGold)
		if goldText.Text ~= gold then
			goldText.Text = gold
		end
	end)
end

function Hud.update(nextState: any)
	local before = state
	local first = before == nil
	state = nextState
	if before and state.power > before.power then
		local soul = Data.Rules.gainedFrom(before, state)
		local _, step = Data.Rules.place(Data.Config, if soul then soul.species else nil)
		waiting = {
			rarity = if soul then soul.rarity else 1,
			boss = (soul ~= nil and step == nil) or (waiting ~= nil and waiting.boss),
		}
	end
	if first then
		setPower(state.power)
		shownGold = state.gold
		goldText.Text = Format.short(shownGold)
	end
	rateText.Text = if state.goldPerSec > 0 then `+{Format.short(state.goldPerSec)}/s` else ""
	badge.Visible = canAfford()
	refresh()
	if weaponShown ~= state.weapon then
		weaponShown = state.weapon
		weaponArt:ClearAllChildren()
		Fx.weaponIcon(state.weapon, weaponArt)
	end
end

-- Called with nil for Home, or the region whose gate to jump to.
function Hud.onTravel(handler: (string?) -> ())
	travel = handler
end

-- While a fight runs the travel buttons are off and seals do not change.
function Hud.setFighting(value: boolean)
	fighting = value
	if not homeButton then
		return
	end
	for _, button in { homeButton, gateButton } do
		button.Interactable = not value
		Kit.skin(button, if value then "dim" elseif button == gateButton then "jade" else "night")
	end
	if dailyButton then
		dailyButton.Interactable = not value
		Kit.skin(dailyButton, if value then "dim" else "night")
	end
	refresh()
end

-- True until a rise in power has been shown to the end.
function Hud.isGaining(): boolean
	return waiting ~= nil or Gain.isRunning()
end

-- The next goal and its seals make room at the top of the screen.
function Hud.setGoalAside(value: boolean)
	if goalAside == value then
		return
	end
	goalAside = value
	if state and goalHolder and not fighting then
		updateGoal()
	elseif goalHolder and value then
		goalHolder.Visible = false
	end
end

function Hud.setVisible(visible: boolean)
	if not visible then
		Gain.finish()
	end
	gui.Enabled = visible
	Gain.setVisible(visible)
	refresh()
end

-- Where bonus gold should pop up, in screen coordinates.
function Hud.goldPoint(): Vector2
	return goldText.AbsolutePosition + Vector2.new(goldText.AbsoluteSize.X / 2 + 40, goldText.AbsoluteSize.Y + 34)
end

return Hud
