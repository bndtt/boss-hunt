--!strict
-- The permanent store for Vault, on Roblox's DataStoreService. Pure Luau: the service, the clock and waiting are handed
-- in. Each update is one attempt that either answers or errors; trying again, with growing pauses, is Vault's job.
local RealStore = {}

-- THE SWITCH. Only Artemis turns this on, and only after docs/saving_switch_on.md. While it is false the game keeps
-- every farm in the server's memory and never even asks for DataStoreService.
RealStore.ENABLED = false

-- Every save lives under this name. Another name is another, empty set of saves: never change it once players have farms.
RealStore.NAME = "BossHuntFarms_v1"
-- In front of the user id. Roblox's deletion template for this game must say the same.
RealStore.PREFIX = "Player_"

export type Store = {
	get: (key: string) -> any,
	update: (key: string, transform: (old: any) -> any) -> any,
}
export type Options = {
	enabled: boolean,
	-- Studio always plays in memory, so that a test can never touch a real player's farm
	studio: boolean,
	-- called only when the real store is used
	service: () -> any,
	updateRequest: () -> any,
	memory: () -> Store,
	-- seconds; any steady clock
	now: () -> number,
	wait: (seconds: number) -> (),
	spawn: (body: () -> ()) -> (),
}

-- Roblox refuses a longer value.
local MOST_CHARACTERS = 4194304
local DEEPEST = 100
-- seconds
local BUDGET_PATIENCE = 10
local BUDGET_PAUSE = 0.5
local ANSWER_PATIENCE = 12
local LONGEST_ANSWER_PATIENCE = 60
local ANSWER_PAUSE = 0.1

-- The most characters this text can take in JSON, or nil when a store would refuse it.
local function textSize(text: string): number?
	if not utf8.len(text) then
		return nil
	end
	local size = 2
	for index = 1, #text do
		local byte = string.byte(text, index)
		size += if byte < 32 or byte > 126 then 6 elseif byte == 34 or byte == 47 or byte == 92 then 2 else 1
	end
	return size
end

-- Roblox changes some values without a word (mixed tables, NaN), so they are refused here. Returns the size in JSON,
-- never too low, or nil and what is wrong.
function RealStore.measure(value: any, depth: number?): (number?, string?)
	local level = depth or 1
	local kind = type(value)
	if kind == "boolean" then
		return 5, nil
	elseif kind == "number" then
		if value ~= value or math.abs(value) == math.huge then
			return nil, "a number that is not finite"
		end
		return 26, nil
	elseif kind == "string" then
		local size = textSize(value)
		if not size then
			return nil, "text that is not UTF-8"
		end
		return size, nil
	elseif kind ~= "table" then
		return nil, `a {kind}`
	elseif level > DEEPEST then
		return nil, "tables nested too deep"
	end

	local total, entries, length = 2, 0, #value
	for key, child in value do
		entries += 1
		if type(key) == "string" and length == 0 then
			local size = textSize(key)
			if not size then
				return nil, "a name that is not UTF-8"
			end
			total += size + 1
		elseif not (type(key) == "number" and key % 1 == 0 and key >= 1 and key <= length) then
			return nil, "a table that is neither a list nor a set of names"
		end
		local size, problem = RealStore.measure(child, level + 1)
		if not size then
			return nil, problem
		end
		total += size + 1
	end
	if length > 0 and entries ~= length then
		return nil, "a list with holes"
	end
	return total, nil
end

local function open(options: Options): Store
	local now, wait = options.now, options.wait
	local service: any = nil
	local dataStore: any = nil
	-- by key: how long the next call may take. It doubles after each silence, or a slow day would never let one through.
	local patience: { [string]: number } = {}

	local function connect()
		if not dataStore then
			service = options.service()
			dataStore = service:GetDataStore(RealStore.NAME)
		end
	end

	-- Asking over budget fills a queue of 30, and Roblox drops whatever comes after that.
	local function waitForBudget()
		local deadline = now() + BUDGET_PATIENCE
		while true do
			local ok, budget = pcall(function()
				return service:GetRequestBudgetForRequestType(options.updateRequest())
			end)
			if not ok or budget > 0 then
				return
			elseif now() >= deadline then
				error("no request budget left", 0)
			end
			wait(BUDGET_PAUSE)
		end
	end

	local function update(key: string, transform: (any) -> any): any
		connect()
		waitForBudget()

		local abandoned = false
		local problem: string? = nil
		local function change(old: any, info: any): (any, any, any)
			-- An abandoned call can still get its turn, after a newer save. Then it must write nothing.
			if abandoned then
				return nil
			end
			problem = nil
			local ok, new = pcall(transform, old)
			if not ok then
				problem = `the change failed: {new}`
				return nil
			elseif new == nil then
				return nil
			end
			local size, wrong = RealStore.measure(new)
			if not size then
				problem = `it holds {wrong}`
				return nil
			elseif size > MOST_CHARACTERS then
				problem = `it is too large ({size} characters)`
				return nil
			end
			-- whatever is not handed back here is wiped
			local ids = if info then info:GetUserIds() else {}
			local id = tonumber(key)
			if id and not table.find(ids, id) then
				ids = table.clone(ids)
				table.insert(ids, id)
			end
			return new, ids, if info then info:GetMetadata() else {}
		end

		local answered, ok, result = false, false, nil :: any
		options.spawn(function()
			ok, result = pcall(function()
				local value = dataStore:UpdateAsync(RealStore.PREFIX .. key, change)
				return value
			end)
			answered = true
		end)
		local allowed = patience[key] or ANSWER_PATIENCE
		local deadline = now() + allowed
		while not answered and now() < deadline do
			wait(ANSWER_PAUSE)
		end
		if not answered then
			abandoned = true
			patience[key] = math.min(allowed * 2, LONGEST_ANSWER_PATIENCE)
			error(`no answer in {allowed} seconds`, 0)
		end
		patience[key] = nil
		if not ok then
			error(result, 0)
		elseif problem then
			error(problem, 0)
		end
		return result
	end

	return {
		update = update,
		-- GetAsync may answer from a cache; an update that writes nothing always sees the newest record
		get = function(key: string): any
			local found: any = nil
			update(key, function(old)
				found = old
				return nil
			end)
			return found
		end,
	}
end

-- The store this server uses. With the switch off, or in Studio, nothing here goes near DataStoreService.
function RealStore.choose(options: Options): Store
	if options.enabled ~= true or options.studio then
		return options.memory()
	end
	return open(options)
end

return RealStore
