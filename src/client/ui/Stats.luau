--!strict
-- The player's own numbers: who they are, what a hit does, the farm, the catches and the bosses.
local Players = game:GetService("Players")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Data = require(script.Parent.Parent.Game.Data)
local Store = require(script.Parent.Parent.Game.Store)
local Fx = require(script.Parent.Parent.Game.Fx)
local Music = require(script.Parent.Parent.Game.Music)

local Stats = {}

local WIDTH, HEIGHT = 640, 306
local SHADOW = Color3.fromRGB(8, 6, 14)
local EXACT_UNTIL = 1e7 -- longer numbers are shortened to stay readable
-- left edge and width of everything right of the avatar
local LEFT, SPAN = 186, 436
local BOSS_TOP, BOSS_SIZE = 146, 92
local BOSSES_WIDTH = 296

local gui = Screen.gui("BossHuntStats", 30)
gui.ClipToDeviceSafeArea = false

local root: TextButton? = nil
local updaters: { (any) -> () } = {}

function Stats.isOpen(): boolean
	return root ~= nil
end

function Stats.close()
	local open = root
	if not open then
		return
	end
	root = nil
	table.clear(updaters)
	Modal.focus(nil)
	Modal.set("stats", false)
	open:Destroy()
end

local function number(value: number): string
	return if value < EXACT_UNTIL then Format.exact(value) else Format.short(value)
end

-- Writes a text only when it changes: the State comes every second.
local function live(label: TextLabel, read: (any) -> string)
	table.insert(updaters, function(state)
		local text = read(state)
		if label.Text ~= text then
			label.Text = text
		end
	end)
end

local function musicSwitch(parent: Frame)
	local button: TextButton
	local slash: Frame
	local function paint()
		Kit.skin(button, if Music.isOn() then "jade" else "night")
		slash.Visible = not Music.isOn()
	end
	button = Kit.button(parent, {
		Position = UDim2.fromOffset(8, 154),
		Size = UDim2.fromOffset(46, 46),
		Reach = { 8, 8, 8 },
		Tone = "night",
		Frame = 0.8,
		ZIndex = 4,
		Selectable = true,
	}, function()
		Music.setOn(not Music.isOn())
		paint()
	end)
	Icons.make(button, "music", { Position = UDim2.fromScale(0.2, 0.18), Size = UDim2.fromScale(0.6, 0.6), ZIndex = 5 })
	slash = Kit.box(button, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.48),
		Size = UDim2.fromScale(0.12, 0.86),
		Rotation = 45,
		BackgroundTransparency = 0,
		BackgroundColor3 = Theme.red,
		ZIndex = 7,
	})
	Kit.corner(slash, 3)
	paint()
end

local function avatar(panel: Frame)
	local frame = Kit.panel(panel, {
		Position = UDim2.fromOffset(18, 18),
		Size = UDim2.fromOffset(152, 208),
		Tone = "jade",
	})
	Kit.frets(frame, 14, 8, { 1, 2, 3, 4 })
	-- test players have negative ids and no picture
	local id = math.max(Players.LocalPlayer.UserId, 1)
	Kit.new("ImageLabel", {
		BackgroundTransparency = 1,
		AnchorPoint = Vector2.new(0.5, 1),
		Position = UDim2.new(0.5, 0, 1, -8),
		Size = UDim2.fromOffset(196, 196),
		ScaleType = Enum.ScaleType.Fit,
		Image = `rbxthumb://type=Avatar&id={id}&w=352&h=352`,
		ZIndex = 2,
	}, frame)
	-- a switch that does nothing would only confuse
	if Music.available() then
		musicSwitch(frame)
	end

	local power = Kit.panel(panel, {
		Position = UDim2.fromOffset(18, 240),
		Size = UDim2.fromOffset(152, 48),
		Tone = "night",
		Frame = 0.8,
	})
	Icons.make(power, "power", { Position = UDim2.fromOffset(-5, -7), Size = UDim2.fromOffset(56, 56) })
	live(Kit.text(power, { Position = UDim2.fromOffset(52, 10), Size = UDim2.fromOffset(92, 28) }), function(state)
		return number(state.power)
	end)
end

local function damageRow(panel: Frame)
	local held = Kit.panel(panel, {
		Position = UDim2.fromOffset(LEFT, 18),
		Size = UDim2.fromOffset(118, 62),
		Tone = "jade",
		Frame = 0.85,
	})
	local art = Kit.box(held, { Position = UDim2.fromOffset(-4, -8), Size = UDim2.fromOffset(74, 74) })
	local times = Kit.text(held, { Position = UDim2.fromOffset(62, 17), Size = UDim2.fromOffset(48, 27), ZIndex = 4 })
	local weaponShown: string? = nil
	table.insert(updaters, function(state)
		if weaponShown ~= state.weapon then
			weaponShown = state.weapon
			art:ClearAllChildren()
			Fx.weaponIcon(state.weapon, art)
		end
		times.Text = `x{Data.weapon(state.weapon).damage}`
	end)

	-- the stars the timing bar gives for each kind of hit
	local hits = { { "tap", "", Theme.white }, { "good", "★", Theme.gold }, { "perfect", "★★", Theme.accent } }
	for index, hit in hits do
		local quality, stars, color = hit[1] :: string, hit[2] :: string, hit[3] :: Color3
		local tile = Kit.panel(panel, {
			Position = UDim2.fromOffset(LEFT + 126 + (index - 1) * 88, 18),
			Size = UDim2.fromOffset(82, 62),
			Tone = "night",
			Frame = 0.85,
		})
		Icons.make(tile, "sword", { Position = UDim2.fromOffset(if stars == "" then 29 else 12, 7), Size = UDim2.fromOffset(23, 23) })
		if stars ~= "" then
			Kit.text(tile, {
				Position = UDim2.fromOffset(36, 8),
				Size = UDim2.fromOffset(38, 21),
				Text = stars,
				TextColor3 = color,
			})
		end
		live(Kit.text(tile, { Position = UDim2.fromOffset(8, 32), Size = UDim2.fromOffset(66, 21), TextColor3 = color }), function(state)
			return Format.short(Data.Rules.damage(Data.Config, state.power, state.weapon, quality, state.attachments))
		end)
	end
end

local function countRow(panel: Frame)
	local counts: { { icon: string, color: Color3?, read: (any) -> string } } = {
		{ icon = "coin", color = Theme.gold, read = function(state)
			return `{Format.short(state.goldPerSec)}/s`
		end },
		{ icon = "home", read = function(state)
			return `{#state.residents}/{state.slots}`
		end },
		{ icon = "paw", read = function(state)
			return Format.short(state.catches)
		end },
		{ icon = "book", read = function(state)
			local _, found, total = Data.Rules.book(Data.Config, state.seen)
			return `{found}/{total}`
		end },
	}
	local gap = 8
	local width = (SPAN - gap * (#counts - 1)) / #counts
	for index, count in counts do
		local tile = Kit.panel(panel, {
			Position = UDim2.fromOffset(LEFT + (index - 1) * (width + gap), 92),
			Size = UDim2.fromOffset(width, 38),
			Tone = "night",
			Frame = 0.75,
		})
		Icons.make(tile, count.icon, { Position = UDim2.fromOffset(5, 4), Size = UDim2.fromOffset(30, 30) })
		live(Kit.text(tile, {
			Position = UDim2.fromOffset(38, 9),
			Size = UDim2.fromOffset(width - 46, 21),
			TextColor3 = count.color or Theme.white,
		}), count.read)
	end
end

local function bossRow(panel: Frame)
	local regions = Data.Config.regions
	local step = BOSSES_WIDTH / #regions
	local size = math.min(BOSS_SIZE, step - 6)
	for index, region in regions do
		local tile = Kit.panel(panel, {
			Position = UDim2.fromOffset(LEFT + (index - 1) * step, BOSS_TOP),
			Size = UDim2.fromOffset(size, size),
			Tone = "night",
			Frame = 0.8,
		})
		Kit.roof(tile, size + 14, size * 0.17, 4)
		local art = Kit.box(tile, { Position = UDim2.fromScale(0.04, 0.05), Size = UDim2.fromScale(0.92, 0.88) })
		Fx.picture(art, region.boss, 1, 1)
		local sign: Frame = Icons.make(tile, "check", { Position = UDim2.fromScale(0.7, 0.68), Size = UDim2.fromScale(0.3, 0.3), ZIndex = 5 })
		table.insert(updaters, function(state)
			local beaten = state.seals[region.boss] == true
			Kit.skin(tile, if beaten then "jade" else "night")
			sign.Visible = beaten
			local picture = art:FindFirstChildWhichIsA("ViewportFrame")
			if picture then
				picture.ImageColor3 = if beaten then Color3.new(1, 1, 1) else SHADOW
			end
		end)
	end
	-- the strip under the bosses, 44 high, is kept free for a "train" button
end

local function bestSoul(panel: Frame)
	local tile = Kit.panel(panel, {
		Position = UDim2.fromOffset(LEFT + BOSSES_WIDTH + 6, BOSS_TOP),
		Size = UDim2.fromOffset(SPAN - BOSSES_WIDTH - 6, 142),
		Tone = "night",
		Frame = 0.85,
	})
	local stroke = Kit.outline(tile, Theme.white, 4)
	local holds = Kit.box(tile, { Size = UDim2.fromScale(1, 1) })
	local shown: string? = nil
	table.insert(updaters, function(state)
		local best: any = nil
		for _, resident in state.residents do
			if not best or resident.gold > best.gold then
				best = resident
			end
		end
		local id = if best then best.id else ""
		if id == shown then
			return
		end
		shown = id
		holds:ClearAllChildren()
		stroke.Enabled = best ~= nil
		if not best then
			Icons.make(holds, "home", { Position = UDim2.fromScale(0.24, 0.2), Size = UDim2.fromScale(0.52, 0.6) })
			return
		end
		Theme.paint(stroke, "Color", best.rarity)
		local art = Kit.box(holds, { Position = UDim2.fromOffset(12, 4), Size = UDim2.fromOffset(110, 98) })
		Fx.picture(art, best.species, best.rarity, best.size)
		if best.size > 1 then
			Kit.text(holds, {
				Position = UDim2.fromOffset(8, 7),
				Size = UDim2.fromOffset(56, 18),
				Text = string.rep("★", best.size - 1),
				TextColor3 = Theme.gold,
				TextXAlignment = Enum.TextXAlignment.Left,
				ZIndex = 5,
			})
		end
		Icons.make(holds, "coin", { Position = UDim2.fromOffset(12, 104), Size = UDim2.fromOffset(28, 28) })
		Kit.text(holds, {
			Position = UDim2.fromOffset(42, 107),
			Size = UDim2.fromOffset(82, 22),
			Text = `{Format.short(best.gold)}/s`,
			TextColor3 = Theme.gold,
			ZIndex = 4,
		})
	end)
end

function Stats.open()
	if root then
		return
	end
	Modal.set("stats", true)
	local backdrop: TextButton = Kit.new("TextButton", {
		Text = "",
		AutoButtonColor = false,
		BorderSizePixel = 0,
		BackgroundColor3 = Color3.new(0, 0, 0),
		BackgroundTransparency = 0.5,
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(3, 3),
		Selectable = false,
	}, gui)
	backdrop.Activated:Connect(Stats.close)
	root = backdrop

	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, 0, 0.5, 8),
		Size = UDim2.fromOffset(WIDTH, HEIGHT),
	})
	Screen.fit(gui, holder, 714, 400, 0.55, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.roof(panel, 700, 52, 9)
	Kit.tassel(panel, 0.04, 34)
	Kit.tassel(panel, 0.96, 34)
	Kit.blocker(panel)

	avatar(panel)
	damageRow(panel)
	countRow(panel)
	bossRow(panel)
	bestSoul(panel)

	local close = Kit.button(panel, {
		Position = UDim2.fromOffset(WIDTH - 60, 24),
		Size = UDim2.fromOffset(46, 46),
		Reach = { 10, 10, 10 },
		Tone = "red",
		ZIndex = 7,
	}, Stats.close)
	Icons.make(close, "cross", { Position = UDim2.fromScale(0.27, 0.27), Size = UDim2.fromScale(0.46, 0.46) }, Theme.white)

	Stats.refresh(Store.get())
	Kit.pop(panel)
	Modal.focus(close)
end

function Stats.refresh(state: any)
	if root and state then
		for _, updater in updaters do
			updater(state)
		end
	end
end

return Stats
