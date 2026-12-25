--!strict
-- The card shown when a first win over a boss hands over a new weapon.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Sfx = require(script.Parent.Sfx)
local Data = require(script.Parent.Parent.Game.Data)
local Net = require(script.Parent.Parent.Game.Net)
local Fx = require(script.Parent.Parent.Game.Fx)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Reward = {}

local gui = Screen.gui("BossHuntReward", 35)

local root: Frame? = nil

function Reward.close()
	if not root then
		return
	end
	Modal.focus(nil)
	Modal.set("reward", false)
	root:Destroy()
	root = nil
end

function Reward.show(weaponId: string)
	Reward.close()
	local weapon = Data.weapon(weaponId)
	if not weapon then
		return
	end
	Modal.set("reward", true)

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

	local art = Kit.box(panel, { Position = UDim2.fromOffset(30, 8), Size = UDim2.fromOffset(170, 134) })
	Fx.weaponIcon(weaponId, art)
	Icons.make(panel, "power", { Position = UDim2.fromOffset(62, 148), Size = UDim2.fromOffset(34, 34) })
	Kit.text(panel, {
		Position = UDim2.fromOffset(100, 146),
		Size = UDim2.fromOffset(80, 38),
		Text = `x{weapon.damage}`,
		TextColor3 = Theme.gold,
	})

	local later = Kit.button(panel, { Position = UDim2.fromOffset(12, 190), Size = UDim2.fromOffset(98, 58) }, Reward.close)
	Icons.make(later, "cross", { Position = UDim2.fromScale(0.36, 0.25), Size = UDim2.fromScale(0.28, 0.48) }, Theme.white)
	local equip = Kit.button(panel, { Position = UDim2.fromOffset(120, 190), Size = UDim2.fromOffset(98, 58), Tone = "jade" }, function()
		Reward.close()
		if Net.equip(weaponId) then
			Sfx.play("buy", 1, "equip")
		end
	end)
	Icons.make(equip, "check", { Position = UDim2.fromScale(0.3, 0.16), Size = UDim2.fromScale(0.4, 0.68) })

	Kit.pop(panel)
	Sfx.play("perfect", 1, "reward")
	Modal.focus(equip, Tune.get("padCardWait"))
end

return Reward
