--!strict
-- "Send this one off?" with the exact power it gives.
local Kit = require(script.Parent.Kit)
local Icons = require(script.Parent.Icons)
local Theme = require(script.Parent.Theme)
local Format = require(script.Parent.Format)
local Screen = require(script.Parent.Screen)
local Modal = require(script.Parent.Modal)
local Popup = require(script.Parent.Popup)
local Sfx = require(script.Parent.Sfx)
local Net = require(script.Parent.Parent.Game.Net)
local Fx = require(script.Parent.Parent.Game.Fx)

local RetireCard = {}

local gui = Screen.gui("BossHuntRetire", 25)

local root: TextButton? = nil

function RetireCard.close()
	Modal.focus(nil)
	Modal.set("retire", false)
	if root then
		root:Destroy()
	end
	root = nil
end

-- creatureX is where the resident is on screen, so the card can open on the other side of it.
function RetireCard.open(catch: any, creatureX: number?)
	RetireCard.close()
	Modal.set("retire", true)

	local backdrop: TextButton = Kit.new("TextButton", {
		Text = "",
		BackgroundTransparency = 1,
		Size = UDim2.fromScale(1, 1),
		Selectable = false,
	}, gui)
	backdrop.Activated:Connect(RetireCard.close)
	root = backdrop

	local onRight = creatureX == nil or creatureX - gui.AbsolutePosition.X < gui.AbsoluteSize.X / 2
	local holder = Kit.box(backdrop, {
		AnchorPoint = Vector2.new(if onRight then 1 else 0, 0.5),
		Position = UDim2.new(if onRight then 1 else 0, if onRight then -14 else 14, 0.45, 0),
		Size = UDim2.fromOffset(190, 236),
	})
	Screen.fit(gui, holder, 760, 360, 0.7, 1.8)
	local panel = Kit.panel(holder, { Size = UDim2.fromScale(1, 1) })
	Kit.blocker(panel)
	local stroke = panel:FindFirstChildOfClass("UIStroke") :: UIStroke
	stroke.Thickness = 4
	Theme.paint(stroke, "Color", catch.rarity)

	local art = Kit.box(panel, { Position = UDim2.fromOffset(35, 6), Size = UDim2.fromOffset(120, 108) })
	Fx.picture(art, catch.species, catch.rarity, catch.size)

	Icons.make(panel, "power", { Position = UDim2.fromOffset(16, 118), Size = UDim2.fromOffset(40, 40) })
	Kit.text(panel, {
		Position = UDim2.fromOffset(60, 118),
		Size = UDim2.fromOffset(118, 40),
		Text = `+{Format.exact(catch.retire)}`,
		TextColor3 = Theme.accent,
	})

	local cancel = Kit.button(panel, {
		Position = UDim2.fromOffset(10, 166),
		Size = UDim2.fromOffset(80, 62),
	}, RetireCard.close)
	Icons.make(cancel, "cross", { Position = UDim2.fromScale(0.3, 0.22), Size = UDim2.fromScale(0.4, 0.56) })

	local sending = false
	local confirm = Kit.button(panel, {
		Position = UDim2.fromOffset(100, 166),
		Size = UDim2.fromOffset(80, 62),
	}, function()
		if sending then
			return
		end
		sending = true
		local mine = root
		local ok = Net.retire(catch.id)
		sending = false
		if ok then
			Sfx.play("absorb")
			local center = gui.AbsolutePosition + gui.AbsoluteSize * Vector2.new(0.5, 0.45)
			Popup.screen(center, { "power" }, `+{Format.exact(catch.retire)}`, Theme.accent, true)
		else
			Sfx.play("deny")
		end
		if root == mine then
			RetireCard.close()
		end
	end)
	local confirmStroke = confirm:FindFirstChildOfClass("UIStroke") :: UIStroke
	confirmStroke.Color = Theme.green
	Icons.make(confirm, "check", { Position = UDim2.fromScale(0.26, 0.16), Size = UDim2.fromScale(0.48, 0.68) })

	Kit.pop(panel)
	Modal.focus(cancel)
end

return RetireCard
