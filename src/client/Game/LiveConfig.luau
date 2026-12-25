--!strict
-- Copies the server's changed numbers (attributes on BossHunt.LiveConfig) into this client's Config and redraws.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Data = require(script.Parent.Data)
local Store = require(script.Parent.Store)
local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)
local Targets = require(script.Parent.Targets)
local Hud = require(script.Parent.Parent.ui.Hud)
local Shop = require(script.Parent.Parent.ui.Shop)
local Stats = require(script.Parent.Parent.ui.Stats)
local DevSpecs = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("DevSpecs")) :: any

local LiveConfig = {}

-- made before anything is written into Config, so these defaults are the files' own numbers
LiveConfig.specs = DevSpecs.list(Data.Config)

local listeners: { [(string) -> ()]: boolean } = {}
local redrawQueued = false
local changes = 0

function LiveConfig.value(path: string): number
	return DevSpecs.read(Data.Config, path) :: number
end

-- Returns the function that stops listening.
function LiveConfig.changed(listener: (string) -> ()): () -> ()
	listeners[listener] = true
	return function()
		listeners[listener] = nil
	end
end

local function redraw()
	local state = Store.get()
	if not state then
		return
	end
	Hud.update(state)
	Stats.refresh(state)
	Targets.refresh(state)
	if not Flow.isBusy() then
		Fx.gates(state)
	end
end

local function scheduleRedraw()
	if not redrawQueued then
		redrawQueued = true
		task.delay(0.1, function()
			redrawQueued = false
			redraw()
		end)
	end
	-- the shop writes prices and damage when it is built, so it is rebuilt, once the dragging has stopped
	changes += 1
	local mine = changes
	task.delay(0.35, function()
		if mine == changes and Shop.isOpen() then
			Shop.close()
			Shop.open()
		end
	end)
end

function LiveConfig.start()
	task.spawn(function()
		local folder = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("LiveConfig")
		local byName: { [string]: any } = {}

		local function apply(spec: any)
			local value = folder:GetAttribute(DevSpecs.attribute(spec.path))
			DevSpecs.write(Data.Config, spec.path, if type(value) == "number" then value else spec.default)
			for listener in listeners do
				task.spawn(listener, spec.path)
			end
			scheduleRedraw()
		end

		for _, spec in LiveConfig.specs do
			byName[DevSpecs.attribute(spec.path)] = spec
		end
		folder.AttributeChanged:Connect(function(name)
			local spec = byName[name]
			if spec then
				apply(spec)
			end
		end)
		for name in folder:GetAttributes() do
			local spec = byName[name]
			if spec then
				apply(spec)
			end
		end
	end)
end

return LiveConfig
