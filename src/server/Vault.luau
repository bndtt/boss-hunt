--!strict
-- Loading and saving through a store that can fail, be slow, or already be in use by another server. Pure Luau: the
-- store, the clock and waiting are handed in. One stored record is { lock = { id, at }?, data = what pack returned? }.
-- Every write goes through store.update, which must run the transform on the newest record and write what it returns,
-- or nothing when that is nil; it may run the transform more than once.
local Vault = {}

export type Store = {
	get: (key: string) -> any,
	update: (key: string, transform: (old: any) -> any) -> any,
}
export type Options = {
	store: Store,
	-- unique to this server
	server: string,
	-- (profile, away, reason) from stored data; no profile means the record must not be touched
	unpack: (data: any) -> (any, any, string?),
	-- Unix seconds, on the same clock in every server
	now: () -> number,
	wait: (seconds: number) -> (),
	spawn: (body: () -> ()) -> (),
	-- another server took this session's record over: nothing it does can be saved any more
	onLost: ((Session) -> ())?,
	warn: ((string) -> ())?,
	every: number?,
	lockLife: number?,
	patience: number?,
}
export type Session = {
	key: string,
	id: string,
	pack: (profile: any) -> any,
	state: "loading" | "ready" | "failed" | "lost" | "closed",
	-- set once it is on its way out; from then on only the last write may happen
	closing: boolean,
	profile: any,
	away: any,
	-- why loading failed: "newer", "broken", "locked" or "error"
	reason: string?,
}

-- seconds
local EVERY = 60
-- a lock this old belongs to a server that crashed; far more than EVERY, so a few failed autosaves do not free it
local LOCK_LIFE = 150
-- longer than LOCK_LIFE, so that a player whose last server crashed gets in without rejoining
local PATIENCE = 170
local LONGEST_WAIT = 8
local AUTOSAVE_TRIES = 3

-- What a store does to data on the way in and out: nobody ends up holding the same table.
local function copy(value: any): any
	if type(value) ~= "table" then
		return value
	end
	local result = {}
	for key, child in value do
		result[key] = copy(child)
	end
	return result
end

-- Lasts as long as the server does.
function Vault.memory(): Store
	local records: { [string]: any } = {}
	return {
		get = function(key)
			return copy(records[key])
		end,
		update = function(key, transform)
			local new = transform(copy(records[key]))
			if new ~= nil then
				records[key] = copy(new)
			end
			return copy(new)
		end,
	}
end

function Vault.new(options: Options)
	local every = options.every or EVERY
	local lockLife = options.lockLife or LOCK_LIFE
	local patience = options.patience or PATIENCE
	local store, now, wait = options.store, options.now, options.wait
	local report: (string) -> () = options.warn or function() end
	local onLost: (Session) -> () = options.onLost or function() end

	local vault = {}
	local sessions: { [Session]: boolean } = {}
	local opened = 0
	local stopping = false

	local function finish(session: Session, state: any)
		session.state = state
		sessions[session] = nil
	end

	local function heldByOther(session: Session, lock: any): boolean
		if type(lock) ~= "table" or lock.id == session.id or type(lock.at) ~= "number" then
			return false
		end
		-- a time far in the future is as wrong as one far in the past
		return math.abs(now() - lock.at) <= lockLife
	end

	-- One write of the profile. "saved", "lost" (the record is not this session's) or "error" (worth another try).
	local function write(session: Session, release: boolean): string
		local packed, data = pcall(session.pack, session.profile)
		if not packed then
			report(`could not pack {session.key}: {data}`)
		end
		local outcome = "error"
		local ok, problem = pcall(store.update, session.key, function(old: any): any
			if type(old) ~= "table" or type(old.lock) ~= "table" or old.lock.id ~= session.id then
				outcome = "lost"
				return nil
			end
			outcome = "saved"
			return {
				lock = if release then nil else { id = session.id, at = now() },
				data = if packed then data else old.data,
			}
		end)
		if not ok then
			report(`could not save {session.key}: {problem}`)
			return "error"
		end
		return outcome
	end

	local function autosave(session: Session)
		while true do
			wait(every)
			if session.state ~= "ready" or session.closing then
				return
			end
			vault.save(session)
		end
	end

	-- Starts nothing yet. pack turns the profile into data at the moment of each save.
	function vault.open(key: string, pack: (profile: any) -> any): Session
		opened += 1
		local session: Session = {
			key = key,
			id = `{options.server}:{opened}`,
			pack = pack,
			state = "loading",
			closing = stopping,
			profile = nil,
			away = nil,
			reason = nil,
		}
		sessions[session] = true
		return session
	end

	-- Yields until the session is ready (true) or never will be. A failed one has no profile and is never written.
	function vault.load(session: Session): boolean
		local deadline = now() + patience
		local delay = 1
		while not session.closing do
			local outcome = "error"
			local profile, away
			local ok, problem = pcall(store.update, session.key, function(old: any): any
				if old ~= nil and type(old) ~= "table" then
					outcome = "broken"
					return nil
				end
				local record = old or {}
				if heldByOther(session, record.lock) then
					outcome = "locked"
					return nil
				end
				if record.lock == nil and record.data == nil and next(record) ~= nil then
					outcome = "broken"
					return nil
				end
				local read, unpacked, earned, reason = pcall(options.unpack, record.data)
				if not read or not unpacked then
					outcome = if read and reason then reason else "broken"
					return nil
				end
				outcome, profile, away = "ready", unpacked, earned
				return { lock = { id = session.id, at = now() }, data = record.data }
			end)
			if not ok then
				outcome = "error"
				report(`could not load {session.key}: {problem}`)
			end

			if outcome == "ready" then
				session.profile, session.away = profile, away
				session.state = "ready"
				if session.closing then
					-- the player left while the store was answering
					vault.release(session)
					return false
				end
				options.spawn(function()
					autosave(session)
				end)
				return true
			end
			if outcome == "newer" or outcome == "broken" or now() >= deadline then
				session.reason = outcome
				finish(session, "failed")
				return false
			end
			wait(delay)
			delay = math.min(delay * 2, LONGEST_WAIT)
		end
		finish(session, "closed")
		return false
	end

	-- Yields. True once it is written.
	function vault.save(session: Session): boolean
		local delay = 1
		for try = 1, AUTOSAVE_TRIES do
			if session.state ~= "ready" or session.closing then
				return false
			end
			local outcome = write(session, false)
			if outcome == "saved" then
				return true
			elseif outcome == "lost" then
				-- closing has already let go of the record: that is not a loss
				if not session.closing then
					finish(session, "lost")
					onLost(session)
				end
				return false
			end
			if try < AUTOSAVE_TRIES then
				wait(delay)
				delay *= 2
			end
		end
		return false
	end

	-- The last write. After lockLife another server may have the record, so there is no point in trying longer.
	function vault.release(session: Session)
		local deadline = now() + lockLife
		local delay = 1
		while write(session, true) == "error" and now() < deadline do
			wait(delay)
			delay = math.min(delay * 2, LONGEST_WAIT)
		end
		finish(session, "closed")
	end

	-- The player is leaving. Safe to call in any state and more than once; yields until the last write is done.
	function vault.close(session: Session)
		if session.closing then
			return
		end
		session.closing = true
		if session.state == "ready" then
			vault.release(session)
		end
	end

	-- The server is going down: saves everyone at once and yields until that is done, or for this many seconds.
	function vault.shutdown(seconds: number)
		stopping = true
		for session in table.clone(sessions) do
			options.spawn(function()
				vault.close(session)
			end)
		end
		local deadline = now() + seconds
		while next(sessions) ~= nil and now() < deadline do
			wait(0.25)
		end
	end

	return vault
end

return Vault
