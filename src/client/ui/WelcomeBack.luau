--!strict
-- What the farm earned while its owner was away, shown once after joining. The gold is already paid: this only tells.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Popup = require(script.Parent.Popup)
local Hud = require(script.Parent.Hud)
local Sfx = require(script.Parent.Sfx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local WelcomeBack = {}

export type Away = { seconds: number, gold: number }

local gui = Screen.gui("BossHuntWelcomeBack", 35)

local root: Frame? = nil
local offered = false

function WelcomeBack.close()
	if not root then
		return
	end
	Modal.focus(nil)
	Modal.set("welcome", false)
	root:Destroy()
	root = nil
end

local function duration(seconds: number): string
	local minutes = math.floor(seconds / 60)
	if minutes < 60 then
		return `{math.max(1, minutes)}m`
	end
	return `{math.floor(minutes / 60)}h`
end

local function clock(parent: Instance, props: { [string]: any })
	local face = Kit.box(parent, props)
	Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, face)
	Kit.stroke(face, Theme.white, 3)
	local function hand(length: number, turn: number)
		-- turns about its middle, so half of it is left empty to make it pivot on the clock's centre
		local pivot = Kit.box(face, {
			AnchorPoint = Vector2.new(0.5, 0.5),
			Position = UDim2.fromScale(0.5, 0.5),
			Size = UDim2.new(0, 3, length * 2, 0),
			Rotation = turn,
		})
		Kit.box(pivot, { Size = UDim2.fromScale(1, 0.5), BackgroundTransparency = 0, BackgroundColor3 = Theme.gold })
	end
	hand(0.36, 0)
	hand(0.26, 120)
end

function WelcomeBack.show(away: Away)
	WelcomeBack.close()
	Modal.set("welcome", true)

	local holder = Kit.box(gui, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromOffset(230, 260),
	})
	root = holder
	Screen.fit(gui, holder, 720, 352, 0.7, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1), Active = true })
	Kit.outline(panel, Theme.gold, 4)
	Kit.roof(panel, 266, 38, 7)
	Kit.tassel(panel, 0.1, 36)
	Kit.tassel(panel, 0.9, 36)

	Icons.make(panel, "coin", { Position = UDim2.fromOffset(68, 10), Size = UDim2.fromOffset(94, 94) })
	local number = Kit.text(panel, {
		Position = UDim2.fromOffset(14, 106),
		Size = UDim2.fromOffset(202, 42),
		Text = "+0",
		TextColor3 = Theme.gold,
	})
	clock(panel, { Position = UDim2.fromOffset(70, 154), Size = UDim2.fromOffset(26, 26) })
	Kit.text(panel, {
		Position = UDim2.fromOffset(104, 152),
		Size = UDim2.fromOffset(70, 30),
		Text = duration(away.seconds),
		TextXAlignment = Enum.TextXAlignment.Left,
	})

	local take = Kit.button(panel, { Position = UDim2.fromOffset(20, 190), Size = UDim2.fromOffset(190, 58), Tone = "jade" }, function()
		WelcomeBack.close()
		Popup.screen(Hud.goldPoint(), { "coin" }, `+{Format.short(away.gold)}`, Theme.gold)
		Sfx.play("coin", 1, "coins")
	end)
	Icons.make(take, "check", { Position = UDim2.fromScale(0.39, 0.16), Size = UDim2.fromScale(0.22, 0.68) })

	local started, length = os.clock(), Tune.get("welcomeCount")
	local counting: RBXScriptConnection
	counting = RunService.Heartbeat:Connect(function()
		if root ~= holder then
			counting:Disconnect()
			return
		end
		local t = if length > 0 then math.min(1, (os.clock() - started) / length) else 1
		-- quick at first, slowing towards the end
		number.Text = `+{Format.short(math.floor(away.gold * (1 - (1 - t) ^ 3)))}`
		if t >= 1 then
			number.Text = `+{Format.short(away.gold)}`
			counting:Disconnect()
		end
	end)

	Kit.pop(panel)
	Sfx.play("perfect", 1, "welcome")
	Modal.focus(take, Tune.get("padCardWait"))
end

-- Call with every State. The first one that carries `away` is shown, once isFree has been true for a moment.
function WelcomeBack.offer(away: Away?, isFree: () -> boolean)
	if offered or not away or away.gold <= 0 then
		return
	end
	offered = true
	task.spawn(function()
		local free = 0
		while free < Tune.get("welcomeWait") do
			local passed = task.wait(0.1)
			free = if isFree() and not Modal.isOpen() then free + passed else 0
		end
		WelcomeBack.show(away)
	end)
end

return WelcomeBack
