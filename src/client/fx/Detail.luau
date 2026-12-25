-- How much work each creature is worth right now: a big one near the camera is posed every frame, a small or unseen one
-- less often. Everything here is set in the dev settings under "Power saving", with its own numbers for phones.
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Tune = require(shared:WaitForChild("Tune"))
local Modal = require(script.Parent.Parent:WaitForChild("ui"):WaitForChild("Modal")) :: any
local Stage = require(script.Parent.Stage)

local Detail = {}

local eye, look = Vector3.zero, -Vector3.zAxis
-- half the angle from the middle of the picture to its corner, and how tall the picture is one stud away
local cosHalf, sinHalf, tall = 0, 1, 1.4
local small, tiny, unseen, menu, margin, far = 0, 0, 0, 0, 3, 260
local show = false

local function seconds(id: string): number
	local rate = Tune.get(id)
	return if rate > 0 then 1 / rate else math.huge
end

-- Once a frame, before any gap().
function Detail.look()
	local camera = workspace.CurrentCamera
	eye, look = camera.CFrame.Position, camera.CFrame.LookVector
	tall = 2 * math.tan(math.rad(camera.FieldOfView) / 2)
	local view = camera.ViewportSize
	local wide = tall * view.X / math.max(1, view.Y)
	local corner = math.sqrt(tall * tall + wide * wide) / 2
	cosHalf = 1 / math.sqrt(1 + corner * corner)
	sinHalf = corner * cosHalf
	small, tiny = Tune.get("powerSmall") / 100, Tune.get("powerTiny") / 100
	margin, far = Tune.get("powerMargin"), Tune.get("powerFar")
	show = Stage.active == true
	-- a scene may cut to a creature at any moment, so none of them stands still during one
	unseen = if show then 0.1 else seconds("powerUnseen")
	menu = if not show and Modal.isOpen() then seconds("powerMenu") else 0
end

local function seen(at: Vector3, reach: number): boolean
	local to = at - eye
	local along = to:Dot(look)
	local aside = math.sqrt(math.max(0, to:Dot(to) - along * along))
	return aside * cosHalf - along * sinHalf < reach
end

-- Seconds a creature may keep the pose it has. 0 = every frame, math.huge = until it comes into view.
-- at = its feet, size = its longest side.
function Detail.gap(at: Vector3, drawnAt: Vector3, size: number, scale: number): number
	local middle, reach = Vector3.yAxis * (size / 2), size / 2 * margin
	-- where it was last drawn counts too, or it would be left standing there
	if not seen(at + middle, reach) and not seen(drawnAt + middle, reach) then
		return unseen
	end
	local to = at - eye
	local away = to.Magnitude
	local share = size / (math.max(1, away) * tall)
	local gap = if show and share >= tiny then 0 elseif share < tiny then 1 / 15 elseif share < small then 1 / 30 else 0
	-- behind the camera only its edge can still reach into the picture
	if away > far * scale or to:Dot(look) < -20 * scale then
		gap = math.max(gap, 0.1)
	end
	return math.max(gap, menu)
end

return Detail
