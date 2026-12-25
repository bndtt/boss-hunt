--!strict
-- The moment an attachment does its trick: its picture bursts in, large, and is gone again.
local TweenService = game:GetService("TweenService")

local Kit = require(script.Parent.Kit)
local Screen = require(script.Parent.Screen)
local Sfx = require(script.Parent.Sfx)
local Theme = require(script.Parent.Theme)
local Data = require(script.Parent.Parent.Game.Data)

local Sparks = {}

local gui: ScreenGui? = nil

-- index moves a second one of the same hit to the side.
function Sparks.show(id: string, index: number?)
	local screen = gui or Screen.gui("BossHuntSparks", 40)
	gui = screen
	local look = Data.Config.attachments.show
	local size, seconds = look.size, look.seconds
	local holder = Kit.box(screen, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.new(0.5, ((index or 1) - 1) * size, 0.3, 0),
		Size = UDim2.fromOffset(size, size),
	})
	Screen.fit(screen, holder, 800, 400, 0.7, 1.7)
	local ring = Kit.box(holder, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(0.5, 0.5) })
	Kit.new("UICorner", { CornerRadius = UDim.new(0.5, 0) }, ring)
	local stroke = Kit.stroke(ring, Theme.gold, 6)
	local inner = Kit.box(holder, { Size = UDim2.fromScale(1, 1) })
	local picture = Kit.picture(inner, id, { Size = UDim2.fromScale(1, 1), ZIndex = 2 })
	Kit.pop(inner)
	Sfx.play("perfect")
	local info = TweenInfo.new(seconds * 0.6, Enum.EasingStyle.Quad)
	TweenService:Create(ring, info, { Size = UDim2.fromScale(1.6, 1.6) }):Play()
	TweenService:Create(stroke, info, { Transparency = 1 }):Play()
	task.delay(seconds * 0.7, function()
		TweenService:Create(picture, TweenInfo.new(seconds * 0.3), { ImageTransparency = 1 }):Play()
	end)
	task.delay(seconds, holder.Destroy, holder)
end

return Sparks
