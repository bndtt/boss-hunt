--!strict
-- Every server call returns (ok, value or reason) and never errors or hangs forever.
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Store = require(script.Parent.Store)

local Net = {}

local TIMEOUT = 10

local folder = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Net")

local function remote(name: string): any
	return folder:WaitForChild(name)
end

local holdRemote = remote("Hold")
local stateRemote = remote("State")
local rareRemote = remote("Rare")
local worldRemote = remote("World")

local function call(name: string, ...: any): (boolean, any, any)
	local target = remote(name)
	local arguments = table.pack(...)
	local thread = coroutine.running()
	local response: any = nil
	local waiting = false

	local function finish(packed: any)
		if response then
			return
		end
		response = packed
		if waiting then
			task.spawn(thread)
		end
	end

	task.spawn(function()
		finish(table.pack(pcall(function()
			return target:InvokeServer(table.unpack(arguments, 1, arguments.n))
		end)))
	end)
	if not response then
		local timer = task.delay(TIMEOUT, finish, table.pack(false, "timeout"))
		waiting = true
		coroutine.yield()
		waiting = false
		pcall(task.cancel, timer)
	end

	if not response[1] then
		warn(`[BossHunt] {name} failed: {response[2]}`)
		return false, nil, nil
	end
	return true, response[2], response[3]
end

-- For the calls that answer (ok, resultOrReason).
local function action(name: string, ...: any): (boolean, any)
	local reached, ok, value = call(name, ...)
	if not reached then
		return false, "error"
	end
	return ok == true, value
end

function Net.hold(species: string)
	holdRemote:FireServer(species)
end

-- Takes off the seconds a message has waited for this client to finish loading.
local function aged(message: any): any
	if type(message) == "table" and type(message.sentAt) == "number" then
		local late = math.max(0, workspace:GetServerTimeNow() - message.sentAt)
		for _, key in { "endsIn", "startsIn" } do
			if message[key] then
				message[key] = math.max(0, message[key] - late)
			end
		end
	end
	return message
end

-- Called with the rare spawn when one appears, and with nil and its id when it leaves.
function Net.onRare(listener: (any, string?) -> ())
	rareRemote.OnClientEvent:Connect(function(rare, gone)
		listener(aged(rare), gone)
	end)
end

function Net.strike(species: string, heldSeconds: number, rareId: string?): (boolean, any)
	local ok, result = action("Strike", species, heldSeconds, rareId)
	if ok and type(result) ~= "table" then
		return false, "error"
	end
	return ok, result
end

-- Called with every message about the world boss, see docs/CONTRACT.md.
function Net.onWorld(listener: (any) -> ())
	worldRemote.OnClientEvent:Connect(function(message)
		listener(aged(message))
	end)
end

function Net.worldStrike(key: string, heldSeconds: number): (boolean, any)
	local ok, result = action("WorldStrike", key, heldSeconds)
	if ok and type(result) ~= "table" then
		return false, "error"
	end
	return ok, result
end

function Net.choose(catchId: string, mode: string, replaceId: string?): (boolean, any)
	return action("Choose", catchId, mode, replaceId)
end

function Net.retire(residentId: string): (boolean, any)
	return action("Retire", residentId)
end

function Net.buy(kind: string, id: string?): (boolean, any)
	return action("Buy", kind, id)
end

function Net.equip(weaponId: string): (boolean, any)
	return action("Equip", weaponId)
end

-- Collects a finished daily task.
function Net.daily(taskId: string): (boolean, any)
	return action("Daily", taskId)
end

-- attachmentId nil empties the socket.
function Net.fit(weaponId: string, socket: number, attachmentId: string?): (boolean, any)
	return action("Fit", weaponId, socket, attachmentId)
end

-- value nil puts the default back.
function Net.dev(path: string, value: number?): (boolean, any)
	return action("Dev", path, value)
end

-- Fetches the State and stores it. False when the server could not be reached.
function Net.refresh(): boolean
	local reached, state = call("GetState")
	if reached and type(state) == "table" then
		Store.set(state)
		return true
	end
	return false
end

stateRemote.OnClientEvent:Connect(Store.set)

return Net
