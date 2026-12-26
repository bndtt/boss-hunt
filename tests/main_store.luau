-- sh tests/store.sh
-- Starts the real Main.server.luau in a stand-in for Roblox and lists every service it asks for.
local arguments = require("./handed")(...)
local Vault = require("../src/server/Vault")
local RealStore = require("../src/server/RealStore")

local asked: { [string]: boolean } = {}
local kicked: { string } = {}
local seen: any = {}
local closing: any = nil

-- Answers everything: any field, any call, any sum.
local anything: any
anything = setmetatable({}, {
	__index = function()
		return anything
	end,
	__newindex = function() end,
	__call = function()
		return anything
	end,
	__iter = function()
		return function() end
	end,
})

local function remotes(): any
	local list = {}
	for _, name in { "Hold", "State", "Rare", "World", "WorldStrike", "Strike", "Choose", "Retire", "Buy", "Equip", "Fit", "Daily", "GetState" } do
		list[name] = {
			OnServerEvent = anything,
			FireClient = function(_, player, message)
				seen[name] = { player = player, message = message }
			end,
			FireAllClients = function() end,
		}
	end
	return list
end
local net = remotes()

local Players: any = { PlayerAdded = anything, PlayerRemoving = {} }
function Players.PlayerRemoving:Connect(handler)
	Players.remove = handler
end
local player: any = { UserId = 7, Name = "p", Parent = Players, CharacterAdded = anything, attributes = {} }
function player:SetAttribute(name, value)
	player.attributes[name] = value
end
function player:Kick(why)
	table.insert(kicked, why)
end
function Players:GetPlayers()
	return { player }
end

local studio = false
local services: any = {
	Players = Players,
	ReplicatedStorage = anything,
	HttpService = {
		GenerateGUID = function()
			return "guid"
		end,
		JSONEncode = function()
			return "[]"
		end,
	},
	RunService = {
		IsStudio = function()
			return studio
		end,
	},
	AnalyticsService = anything,
}
local game: any = { JobId = "job" }
function game:GetService(name)
	asked[name] = true
	return services[name] or error(`{name} is not here`)
end
function game:BindToClose(body)
	closing = body
end

local modules: any = {
	Net = {
		create = function()
			return net
		end,
	},
	Vault = Vault,
	RealStore = RealStore,
	Session = require("../src/server/Session"),
	Save = require("../src/server/Save"),
	Analytics = require("../src/server/Analytics"),
	WorldBoss = require("../src/server/WorldBoss"),
	Config = require("../src/shared/Config"),
	Rules = require("../src/shared/Rules"),
	Daily = require("../src/shared/Daily"),
	Attachments = require("../src/shared/Attachments"),
	Layout = {
		PLOT_COUNT = 8,
		region = function()
			error("no road here")
		end,
	},
	World = { build = function() end },
}
local function named(): any
	return setmetatable({}, {
		__index = function(_, key)
			if key == "WaitForChild" then
				return function(_, name)
					return modules[name] and { name = name } or named()
				end
			end
			return { name = key }
		end,
	})
end
services.ReplicatedStorage = named()

local task: any = {
	wait = function()
		coroutine.yield()
	end,
	spawn = function(body, ...)
		local thread = coroutine.create(body)
		local ok, problem = coroutine.resume(thread, ...)
		assert(ok, problem)
		return thread
	end,
}
task.delay = function() end

local env = setmetatable({
	game = game,
	script = { Parent = named() },
	task = task,
	Enum = anything,
	Random = {
		new = function()
			return {
				NextNumber = function(_, a, b)
					return a or b or 0
				end,
			}
		end,
	},
	warn = function(problem)
		print("warn", problem)
	end,
	require = function(module)
		return assert(modules[module.name], module.name)
	end,
}, { __index = getfenv(0) })

local function start()
	table.clear(asked)
	seen.State = nil
	local chunk = assert(loadstring(arguments[2], "Main"))
	setfenv(chunk, env :: any)
	task.spawn(chunk)
	assert(closing, "Main did not reach BindToClose")
end

start()
assert(seen.State and seen.State.message.gold, "the player got no farm: this test proves nothing")
Players.remove(player)
task.spawn(closing)
assert(not asked.DataStoreService, "DataStoreService was fetched with the switch off")
assert(#kicked == 0, kicked[1])

-- The same start with the switch forced on, against a service that does not exist, shows that the check above can fail.
-- Studio stays in memory even then.
RealStore.ENABLED = true
studio = true
start()
assert(seen.State and not asked.DataStoreService, "Studio went for DataStoreService")
studio = false
start()
assert(asked.DataStoreService, "the switch does nothing")
assert(not seen.State, "a store that cannot be reached must not give an empty farm")
RealStore.ENABLED = false

print("Main never fetches DataStoreService with the switch off")
