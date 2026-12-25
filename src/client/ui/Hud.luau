--!strict
-- Power, gold, the shop and travel buttons, the next goal and the region's seals. Nothing else.
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Shop = require(script.Parent.Shop)
local Tags = require(script.Parent.Tags)
local Sfx = require(script.Parent.Sfx)
local RareNotice = require(script.Parent.RareNotice)
local WorldBar = require(script.Parent.WorldBar)
local Data = require(script.Parent.Parent.Game.Data)
local Fx = require(script.Parent.Parent.Game.Fx)

local Hud = {}

local gui = Screen.gui("BossHuntHud", 5)

local state: any = nil
local shownPower = 0
local shownGold = 0
local started = false

local powerText: TextLabel
local goldText: TextLabel
local rateText: TextLabel
local powerRow: Frame
local goalHolder: Frame
local goalArt: Frame
local goalFill: Frame
local goalMark: Frame
local goalText: TextLabel
local weaponArt: Frame
local badge: Frame

local goalSpecies: string? = nil
local weaponShown: string? = nil

local SEAL_SIZE, SEAL_GAP = 31, 6

type Seal = { species: string, box: Frame, art: Frame, lit: boolean }

local sealRow: Frame
local seals: { Seal } = {}
local sealRegion: string? = nil
local homeButton: TextButton
local gateButton: TextButton
local gateRegion: string? = nil
local fighting = false
local goalAside = false -- the world boss's bar stands in its place
local travel: ((string?) -> ())? = nil

local function build()
	local stats = Kit.box(gui, {
		AnchorPoint = Vector2.new(0, 0.5),
		Position = UDim2.new(0, 8, 0.4, 0),
		Size = UDim2.fromOffset(166, 88),
	})
	Screen.fit(gui, stats, 800, 400, 0.8, 1.7)

	powerRow = Kit.panel(stats, { Size = UDim2.fromOffset(152, 38), Frame = 0.8 })
	Icons.make(powerRow, "power", { Position = UDim2.fromOffset(-5, -9), Size = UDim2.fromOffset(48, 48) })
	powerText = Kit.text(powerRow, {
		Position = UDim2.fromOffset(46, 8),
		Size = UDim2.fromOffset(98, 23),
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
	local goal = Kit.panel(goalHolder, { Position = UDim2.fromOffset(0, 21), Size = UDim2.new(1, 0, 0, 42), Frame = 0.8 })
	Kit.roof(goal, 290, 29, 7)
	goalArt = Kit.box(goal, { Position = UDim2.fromOffset(7, 7), Size = UDim2.fromOffset(32, 32) })
	local well = Kit.well(goal, { Position = UDim2.fromOffset(43, 12), Size = UDim2.fromOffset(204, 21) })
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

	-- children of the stats block, so they scale and move with it
	local function travelButton(x: number, icon: string, tone: string, onActivate: () -> ()): TextButton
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
	homeButton = travelButton(0, "home", "night", function()
		if travel then
			travel(nil)
		end
	end)
	gateButton = travelButton(60, "shrine", "jade", function()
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
		Shop.open()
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
		if weapon.price and not state.owned[weapon.id] and state.gold >= weapon.price then
			return true
		end
	end
	local slot = Data.Rules.slotPrice(Data.Config, state.slots)
	return slot ~= nil and state.gold >= slot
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
		Sfx.play("perfect")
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

local function updateGoal()
	local region = Data.Rules.currentRegion(Data.Config, state.seals)
	local nextId = Data.Rules.nextGoal(Data.Config, region.id, state.seals)
	local nextEntry = if nextId then Data.species(nextId) else nil
	goalHolder.Visible = nextEntry ~= nil and not goalAside
	if not nextEntry then
		return
	end
	if goalSpecies ~= nextEntry.id then
		goalSpecies = nextEntry.id
		goalArt:ClearAllChildren()
		Fx.picture(goalArt, nextEntry.id, 1, 1)
	end
	local damage = Data.Rules.damage(Data.Config, state.power, state.weapon, "tap")
	local hint = Data.Rules.hint(Data.Config, state.power, state.weapon, nextEntry.id)
	goalFill.Size = UDim2.fromScale(math.clamp(damage / nextEntry.hp, 0, 1), 1)
	goalMark.Position = UDim2.fromScale(1 / Data.Config.timing.perfectBonus, 0.5)
	goalFill.BackgroundColor3 = if hint == "no" then Theme.accent else Theme.gold
	goalText.Text = `{Format.short(damage)} / {Format.short(nextEntry.hp)}`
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
		shownPower = approach(shownPower, state.power, dt)
		shownGold = approach(shownGold, state.gold, dt)
		local power = Format.short(shownPower)
		if powerText.Text ~= power then
			powerText.Text = power
		end
		local gold = Format.short(shownGold)
		if goldText.Text ~= gold then
			goldText.Text = gold
		end
	end)
end

function Hud.update(nextState: any)
	local first = state == nil
	local gained = not first and nextState.power > state.power
	state = nextState
	if first then
		shownPower, shownGold = state.power, state.gold
		powerText.Text = Format.short(shownPower)
		goldText.Text = Format.short(shownGold)
	end
	if gained and gui.Enabled then
		Kit.pop(powerRow)
	end
	rateText.Text = if state.goldPerSec > 0 then `+{Format.short(state.goldPerSec)}/s` else ""
	badge.Visible = canAfford()
	-- during a fight these wait, so the next goal and a new seal are not given away early
	if not fighting then
		updateGoal()
		updateSeals()
		updateGate()
	end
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
	if not value and state then
		updateGoal()
		updateSeals()
		updateGate()
	end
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
	local returning = visible and not gui.Enabled
	gui.Enabled = visible
	if returning and state and state.power > shownPower + 0.5 then
		Kit.pop(powerRow)
	end
end

-- Where bonus gold should pop up, in screen coordinates.
function Hud.goldPoint(): Vector2
	return goldText.AbsolutePosition + Vector2.new(goldText.AbsoluteSize.X / 2 + 40, goldText.AbsoluteSize.Y + 34)
end

return Hud
