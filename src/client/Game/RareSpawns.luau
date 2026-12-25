--!strict
-- The golden or giant creatures the server announces, one at most per region: each is put on the road with its beam
-- while its region is open to this player. The notice card follows the nearest one.
local Players = game:GetService("Players")

local Data = require(script.Parent.Data)
local Net = require(script.Parent.Net)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Targets = require(script.Parent.Targets)
local ui = script.Parent.Parent.ui
local RareNotice = require(ui.RareNotice)
local Sfx = require(ui.Sfx)

local RareSpawns = {}

local UPDATE_EVERY = 0.1

local player = Players.LocalPlayer

type Out = {
	rare: any,
	position: Vector3,
	endsAt: number,
	placed: boolean, -- false while its region is closed
	removeBeam: (() -> ())?,
}

local out: { [string]: Out } = {}
local beaten: { [string]: boolean } = {}
local noticed: string? = nil

local function forget(id: string)
	local entry = out[id]
	if not entry then
		return
	end
	out[id] = nil
	if entry.placed then
		Targets.removeRare(id)
	end
	if entry.removeBeam then
		entry.removeBeam()
	end
end

local function place(entry: Out)
	entry.placed = true
	Targets.addRare(entry.rare, entry.position)
	Sfx.play("perfect", 1, "rare_spawn", true)
	-- right after joining the beam waits for its models, and the rare may be gone before it is there
	task.spawn(function()
		local remove = Fx.rareBeam(entry.position, entry.rare.rarity)
		if out[entry.rare.id] == entry then
			entry.removeBeam = remove
		else
			remove()
		end
	end)
end

-- Places those whose region has opened, drops those whose time is up, and points the notice at the nearest.
local function update()
	local now = os.clock()
	local state = Store.get()
	local character = player.Character
	local from = if character then character:GetPivot().Position else nil
	local nearest: Out? = nil
	local nearestAway = math.huge
	for id, entry in out do
		if entry.endsAt <= now then
			forget(id)
			continue
		end
		if not entry.placed then
			if not state or not Data.Rules.regionOpen(Data.Config, entry.rare.region, state) then
				continue
			end
			place(entry)
		end
		local away = if from then (entry.position - from).Magnitude else 0
		if away < nearestAway then
			nearest, nearestAway = entry, away
		end
	end

	if not nearest then
		if noticed then
			noticed = nil
			RareNotice.hide()
		end
		return
	end
	local rare = nearest.rare
	if noticed ~= rare.id then
		noticed = rare.id
		RareNotice.show(rare.species, rare.rarity, rare.size)
	end
	local camera = workspace.CurrentCamera
	if not from or not camera then
		return
	end
	local away = nearest.position - from
	local look = camera.CFrame.LookVector
	local ahead = Vector3.new(look.X, 0, look.Z)
	local right = camera.CFrame.RightVector
	local turn = math.deg(math.atan2(away:Dot(right), away:Dot(if ahead.Magnitude > 0.05 then ahead.Unit else look)))
	RareNotice.update(nearest.endsAt - now, away.Magnitude, turn)
end

local function arrive(rare: any)
	if beaten[rare.id] then
		return
	end
	local current = out[rare.id]
	if current then
		current.endsAt = os.clock() + rare.endsIn
		return
	end
	-- nowhere to put it until the road to its region has been laid out
	if not pcall(Data.Layout.region, rare.region) then
		return
	end
	out[rare.id] = {
		rare = rare,
		position = Data.Layout.herd(rare.region, rare.step) + Vector3.new(rare.x, 0, rare.z),
		endsAt = os.clock() + rare.endsIn,
		placed = false,
		removeBeam = nil,
	}
	update()
end

-- This player has had it, or the server says it is over: it goes for them only.
function RareSpawns.done(id: string)
	beaten[id] = true
	forget(id)
	update()
end

function RareSpawns.start()
	Net.onRare(function(rare, gone)
		if type(rare) == "table" then
			arrive(rare)
		elseif type(gone) == "string" then
			forget(gone)
			update()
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
