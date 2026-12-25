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
	-- true when a player's saves have been failing for a while, false once one has worked again
	onTrouble: ((Session, boolean) -> ())?,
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
	-- when the store last had everything
	savedAt: number,
	troubled: boolean,
}

-- seconds
local EVERY = 60
-- a lock this old belongs to a server that crashed; far more than EVERY, so a few failed autosaves do not free it
local LOCK_LIFE = 150
-- longer than LOCK_LIFE, so that a player whose last server crashed gets in without rejoining
local PATIENCE = 170
local LONGEST_WAIT = 8
-- After a store was down, a living server may still have to write under a lock that ran out meanwhile. So a lock that
-- ran out recently is only taken after it was seen unchanged for this long, which covers that server's next try.
local STALE_PATIENCE = 20
local STALE_RECENT = 3600
-- how long a server that stays up keeps trying to write for a player who has left
local RELEASE_PATIENCE = 1800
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
	local onTrouble: (Session, boolean) -> () = options.onTrouble or function() end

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

	-- An older session of this player on this server that still has something to write: the store's copy is out of date.
	local function heldHere(session: Session): boolean
		for other in sessions do
			if other ~= session and other.key == session.key and other.state == "ready" then
				return true
			end
		end
		return false
	end

	local function setTrouble(session: Session, troubled: boolean)
		if session.troubled ~= troubled then
			session.troubled = troubled
			onTrouble(session, troubled)
		end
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
		if outcome == "saved" and packed then
			session.savedAt = now()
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
			savedAt = 0,
			troubled = false,
		}
		sessions[session] = true
		return session
	end

	-- A load that answered with an error may have locked the record all the same. One try: the lock also runs out by itself.
	local function letGo(session: Session)
		pcall(store.update, session.key, function(old: any): any
			if type(old) == "table" and type(old.lock) == "table" and old.lock.id == session.id then
				return { data = old.data }
			end
			return nil
		end)
	end

	-- Yields until the session is ready (true) or never will be. A failed one has no profile and is never written.
	function vault.load(session: Session): boolean
		local deadline = now() + patience
		local delay = 1
		local mayHold = false
		local staleId, staleAt, staleSince = nil :: any, nil :: any, 0
		local function justRanOut(lock: any): boolean
			if type(lock) ~= "table" or lock.id == session.id or type(lock.at) ~= "number" then
				return false
			elseif math.abs(now() - lock.at) > STALE_RECENT then
				return false
			end
			if lock.id ~= staleId or lock.at ~= staleAt then
				staleId, staleAt, staleSince = lock.id, lock.at, now()
			end
			return now() - staleSince < STALE_PATIENCE
		end

		while not session.closing do
			local outcome = "error"
			local profile, away
			local ok, problem = true, nil :: any
			if heldHere(session) then
				outcome = "locked"
			else
				ok, problem = pcall(store.update, session.key, function(old: any): any
					if old ~= nil and type(old) ~= "table" then
						outcome = "broken"
						return nil
					end
					local record = old or {}
					-- justRanOut comes first because it has to see the lock at every try
					if justRanOut(record.lock) or heldByOther(session, record.lock) then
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
			end
			if not ok then
				outcome = "error"
				mayHold = true
				report(`could not load {session.key}: {problem}`)
			end

			if outcome == "ready" then
				session.profile, session.away = profile, away
				session.state = "ready"
				session.savedAt = now()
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
				if mayHold then
					options.spawn(function()
						letGo(session)
					end)
				end
				return false
			end
			wait(delay)
			delay = math.min(delay * 2, LONGEST_WAIT)
		end
		if mayHold then
			letGo(session)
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
				setTrouble(session, now() - session.savedAt > lockLife)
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
		if session.state == "ready" and not session.closing and now() - session.savedAt > lockLife then
			setTrouble(session, true)
		end
		return false
	end

	-- The last write. Trying long after the lock ran out is safe: the write is refused once another server has the record.
	function vault.release(session: Session)
		local deadline = now() + RELEASE_PATIENCE
		local delay = 1
		local failedBefore = false
		local outcome = write(session, true)
		while outcome == "error" and now() < deadline do
			failedBefore = true
			wait(delay)
			delay = math.min(delay * 2, LONGEST_WAIT)
			outcome = write(session, true)
		end
		if outcome == "error" then
			report(`gave up on {session.key}: nothing since {session.savedAt} is saved`)
		elseif outcome == "lost" and not failedBefore then
			report(`the last save of {session.key} was refused: the record is not this server's any more`)
		elseif outcome == "lost" then
			-- a write can work and still answer with an error
			report(`cannot tell whether the last save of {session.key} worked; the one before is from {session.savedAt}`)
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
		for session in sessions do
			if session.state == "ready" then
				report(`going down without saving {session.key}: nothing since {session.savedAt} is saved`)
			end
		end
	end

	return vault
end

return Vault
