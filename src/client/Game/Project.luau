--!strict
-- Where an upright thing in the world appears on screen, for tapping on it and placing UI beside it.
local Project = {}

export type Box = { left: number, right: number, top: number, bottom: number }

-- Coordinates match InputObject.Position. Returns nil when behind the camera.
function Project.box(feet: Vector3, height: number, radius: number): (Box?, number)
	local camera = workspace.CurrentCamera
	if not camera then
		return nil, math.huge
	end
	local middle = feet + Vector3.new(0, height / 2, 0)
	local center = camera:WorldToScreenPoint(middle)
	if center.Z <= 0 then
		return nil, math.huge
	end
	local side = camera:WorldToScreenPoint(middle + camera.CFrame.RightVector * radius)
	local base = camera:WorldToScreenPoint(feet)
	local head = camera:WorldToScreenPoint(feet + Vector3.new(0, height, 0))
	local halfWidth = math.abs(side.X - center.X)
	return {
		left = center.X - halfWidth,
		right = center.X + halfWidth,
		top = math.min(head.Y, base.Y),
		bottom = math.max(head.Y, base.Y),
	},
		center.Z
end

-- Padded generously: these are small fingers on small screens.
function Project.hit(box: Box, point: Vector2, extraTop: number): boolean
	local half = math.max((box.right - box.left) / 2, 28) + 10
	local centerX = (box.left + box.right) / 2
	return math.abs(point.X - centerX) <= half and point.Y >= box.top - extraTop - 10 and point.Y <= box.bottom + 16
end

return Project
