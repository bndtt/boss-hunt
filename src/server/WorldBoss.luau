--!strict
-- The world boss everyone on the server fights together: when it comes, its health and who has earned its soul. No
-- Roblox globals: time, random and rules are given, so it is testable outside Studio.
local WorldBoss = {}

export type Context = { cfg: any, rules: any, random: () -> number }
export type Fighter = {
	strikes: number,
	points: number,
	share: number, -- the health this player brought
	struckAt: number,
	here: boolean,
}
export type Machine = {
	ctx: Context,
	phase: "wait" | "warn" | "here",
	since: number, -- the last arrival, which the next one is counted from
	called: number?, -- somebody asked for it now, with this many seconds of bell
	arrivesAt: number,
	endsAt: number,
	id: string,
	key: string,
	count: number,
	max: number,
	damage: number,
	fighters: { [any]: Fighter },
}
-- What everyone has to be told. earned lists who gets a soul, on "fallen" only.
export type Event = {
	phase: "warn" | "here" | "fallen" | "left",
	id: string,
	key: string,
	earned: { [any]: boolean }?,
}
export type Attempt = {
	who: any,
	key: any,
	held: any,
	serverHeld: number?,
	distance: number?, -- nil for a player with no living character
	pending: boolean,
}

-- The machine this server runs, for the dev menu's "call it now".
WorldBoss.live = nil :: Machine?

function WorldBoss.new(ctx: Context, now: number): Machine
	return {
		ctx = ctx,
		phase = "wait" :: any,
		since = now,
		called = nil,
		arrivesAt = 0,
		endsAt = 0,
		id = "",
		key = "",
		count = 0,
		max = 0,
		damage = 0,
		fighters = {},
	}
end

local function event(machine: Machine, phase: any): Event
	return { phase = phase, id = machine.id, key = machine.key, earned = nil }
end

local function warn(machine: Machine, now: number, seconds: number): Event
	local bosses = machine.ctx.cfg.world.bosses
	-- in list order, so nobody meets the same one twice in a row
	machine.id = bosses[machine.count % #bosses + 1].id
	machine.count += 1
	machine.key = `world{machine.count}`
	machine.phase = "warn"
	machine.called = nil
	machine.arrivesAt = now + seconds
	return event(machine, "warn")
end

local function finish(machine: Machine, phase: any): Event
	local ending = event(machine, phase)
	machine.phase = "wait"
	machine.fighters = {}
	return ending
end

local function fallen(machine: Machine): Event
	local earned: { [any]: boolean } = {}
	for who, fighter in machine.fighters do
		if fighter.here and fighter.strikes >= machine.ctx.cfg.world.minStrikes then
			earned[who] = true
		end
	end
	local ending = finish(machine, "fallen")
	ending.earned = earned
	return ending
end

-- Call a few times a second. players is how many are on the server; while it is 0 nothing comes and the clock starts over.
function WorldBoss.step(machine: Machine, now: number, players: number): Event?
	local world = machine.ctx.cfg.world
	if players <= 0 then
		machine.since = now
		return if machine.phase == "wait" then nil else finish(machine, "left")
	end
	if machine.phase == "wait" then
		if machine.called or now >= machine.since + world.every - world.warn then
			return warn(machine, now, machine.called or world.warn)
		end
	elseif machine.phase == "warn" then
		if now >= machine.arrivesAt then
			machine.phase = "here"
			machine.since = now
			machine.endsAt = now + world.life
			machine.damage = 0
			-- one player's worth to show before anyone has struck
			machine.max = world.hpPerPlayer
			return event(machine, "here")
		end
	elseif now >= machine.endsAt + world.grace then
		return finish(machine, "left")
	end
	return nil
end

-- Rings the bell at the next step. False while one is already on its way or here.
function WorldBoss.ring(machine: Machine, seconds: number?): boolean
	if machine.phase ~= "wait" then
		return false
	end
	machine.called = seconds or machine.ctx.cfg.world.warn
	return true
end

local function fighterCount(machine: Machine): number
	local count = 0
	for _, fighter in machine.fighters do
		if fighter.here then
			count += 1
		end
	end
	return count
end

local function remaining(machine: Machine): number
	return math.max(0, machine.max - machine.damage)
end

-- (true, result, event) or (false, reason). The event is the new health, or the fall when this strike was the last.
function WorldBoss.strike(machine: Machine, now: number, attempt: Attempt): (boolean, any, Event?)
	local cfg, rules = machine.ctx.cfg, machine.ctx.rules
	local world = cfg.world
	local held = attempt.held
	-- the self comparison rejects NaN
	if type(attempt.key) ~= "string" or type(held) ~= "number" or held ~= held or held < 0 then
		return false, "bad", nil
	end
	if machine.phase ~= "here" or attempt.key ~= machine.key or now > machine.endsAt + world.grace then
		return false, "gone", nil
	end
	-- written this way round because a client can put its character at a position that is no number
	if not attempt.distance or not (attempt.distance <= world.reach) then
		return false, "far", nil
	end
	if attempt.pending then
		return false, "pending", nil
	end
	local fighter = machine.fighters[attempt.who]
	if fighter and now - fighter.struckAt < world.strikeEvery then
		return false, "busy", nil
	end

	if not fighter then
		fighter = { strikes = 0, points = 0, share = world.hpPerPlayer, struckAt = now, here = false }
		-- the bar already shows one share
		if next(machine.fighters) == nil then
			machine.max = 0
		end
		machine.fighters[attempt.who] = fighter
	end
	if not fighter.here then
		fighter.here = true
		machine.max += math.max(0, fighter.share - fighter.points)
	end
	local quality = rules.quality(cfg, rules.verifiedHeld(cfg, held, attempt.serverHeld))
	local points = world.points[quality]
	fighter.struckAt = now
	fighter.strikes += 1
	fighter.points += points
	machine.damage += points

	local result = {
		quality = quality,
		points = points,
		hp = remaining(machine),
		max = machine.max,
		yours = fighter.strikes,
	}
	return true, result, if result.hp <= 0 then fallen(machine) else event(machine, "here")
end

-- What this player had still to do goes with them, so nobody is left with a share that was not theirs. What they have
-- done stays, and is theirs again if they come back in time.
function WorldBoss.leave(machine: Machine, who: any): Event?
	local fighter = machine.fighters[who]
	if machine.phase ~= "here" or not fighter or not fighter.here then
		return nil
	end
	fighter.here = false
	machine.max -= math.max(0, fighter.share - fighter.points)
	if fighterCount(machine) == 0 then
		-- nobody left who fought it: fresh for the next one, or it would stand there with an empty bar
		machine.fighters = {}
		machine.damage = 0
		machine.max = machine.ctx.cfg.world.hpPerPlayer
		return event(machine, "here")
	end
	return if remaining(machine) <= 0 then fallen(machine) else event(machine, "here")
end

-- What one player is sent about the phase it is in now; nil between two bosses.
function WorldBoss.message(machine: Machine, now: number, who: any): any
	if machine.phase == "warn" then
		return { phase = "warn", id = machine.id, startsIn = math.max(0, machine.arrivesAt - now) }
	elseif machine.phase == "here" then
		local fighter = machine.fighters[who]
		return {
			phase = "here",
			id = machine.id,
			key = machine.key,
			endsIn = math.max(0, machine.endsAt - now),
			hp = remaining(machine),
			max = machine.max,
			players = fighterCount(machine),
			yours = if fighter then fighter.strikes else 0,
		}
	end
	return nil
end

return WorldBoss
