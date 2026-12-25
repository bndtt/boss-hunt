--!strict
-- The golden or giant creature the server announces: put on the road with its beam and notice until it leaves.
local Players = game:GetService("Players")

local Data = require(script.Parent.Data)
local Net = require(script.Parent.Net)
local Fx = require(script.Parent.Fx)
local Targets = require(script.Parent.Targets)
local ui = script.Parent.Parent.ui
local RareNotice = require(ui.RareNotice)
local Sfx = require(ui.Sfx)

local RareSpawns = {}

local UPDATE_EVERY = 0.1

local player = Players.LocalPlayer

type Out = { id: string, position: Vector3, endsAt: number, removeBeam: () -> () }

local out: Out? = nil
local beaten: { [string]: boolean } = {}

local function leave()
	local current = out
	if not current then
		return
	end
	out = nil
	current.removeBeam()
	Targets.removeRare(current.id)
	RareNotice.hide()
end

local function arrive(rare: any)
	if beaten[rare.id] then
		return
	end
	local current = out
	if current and current.id == rare.id then
		current.endsAt = os.clock() + rare.endsIn
		return
	end
	leave()
	local center = Data.Layout.herd(rare.region, rare.step)
	local position = center + Vector3.new(rare.x, 0, rare.z)
	Targets.addRare(rare, position)
	out = {
		id = rare.id,
		position = position,
		endsAt = os.clock() + rare.endsIn,
		removeBeam = Fx.rareBeam(position, rare.rarity),
	}
	RareNotice.show(rare.species, rare.rarity, rare.size)
	Sfx.play("perfect")
end

-- This player has had it, or the server says it is over: it goes for them only.
function RareSpawns.done(id: string)
	beaten[id] = true
	if out and out.id == id then
		leave()
	end
end

local function update()
	local current = out
	if not current then
		return
	end
	local left = current.endsAt - os.clock()
	if left <= 0 then
		leave()
		return
	end
	local character = player.Character
	local camera = workspace.CurrentCamera
	if not character or not camera then
		return
	end
	local away = current.position - character:GetPivot().Position
	local look = camera.CFrame.LookVector
	local ahead = Vector3.new(look.X, 0, look.Z)
	local right = camera.CFrame.RightVector
	local turn = math.deg(math.atan2(away:Dot(right), away:Dot(if ahead.Magnitude > 0.05 then ahead.Unit else look)))
	RareNotice.update(left, away.Magnitude, turn)
end

function RareSpawns.start()
	Net.onRare(function(rare)
		if type(rare) == "table" then
			arrive(rare)
		else
			leave()
		end
	end)
	task.spawn(function()
		while true do
			task.wait(UPDATE_EVERY)
			update()
		end
	end)
end

return RareSpawns
