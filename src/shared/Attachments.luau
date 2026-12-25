--!strict
-- Weapon attachments: what may be bought and fitted, and what each one does to a strike. Pure Luau, takes Config and
-- Rules as arguments. How much harder a hit lands is Rules.boost, because every damage number on screen needs it.
-- A Kit exists on a profile from its first purchase on; with cfg.attachments.on = false it is kept but does nothing.
local Attachments = {}

export type Kit = {
	owned: { [string]: boolean },
	-- by weapon id: one attachment id per socket, "" for an empty socket
	fitted: { [string]: { string } },
	-- wins towards the next time a charged attachment works, by attachment id
	charge: { [string]: number },
}

-- What the attachments made of one strike. saved: a hit that was too weak wins after all.
export type Outcome = { saved: boolean, gold: number, fired: { string } }

function Attachments.on(cfg: any): boolean
	return cfg.attachments ~= nil and cfg.attachments.on == true
end

function Attachments.find(cfg: any, id: any): any
	if cfg.attachments then
		for _, entry in cfg.attachments.list do
			if entry.id == id then
				return entry
			end
		end
	end
	return nil
end

function Attachments.new(): Kit
	return { owned = {}, fitted = {}, charge = {} }
end

function Attachments.copy(kit: Kit?): Kit
	if not kit then
		return Attachments.new()
	end
	local fitted = {}
	for weaponId, sockets in kit.fitted do
		fitted[weaponId] = table.clone(sockets)
	end
	return { owned = table.clone(kit.owned), fitted = fitted, charge = table.clone(kit.charge) }
end

-- The sockets of a weapon, always as many as there are.
function Attachments.sockets(cfg: any, kit: Kit?, weaponId: string): { string }
	local held = kit and kit.fitted[weaponId]
	local list = {}
	for index = 1, cfg.attachments.sockets do
		list[index] = if held then held[index] or "" else ""
	end
	return list
end

function Attachments.emptySocket(cfg: any, kit: Kit?, weaponId: string): number?
	return table.find(Attachments.sockets(cfg, kit, weaponId), "")
end

function Attachments.isReady(entry: any, kit: Kit): boolean
	return entry.charge ~= nil and (kit.charge[entry.id] or 0) >= entry.charge
end

-- who is a server profile or a client State.
function Attachments.sold(cfg: any, rules: any, id: any, who: any): boolean
	local entry = Attachments.find(cfg, id)
	return Attachments.on(cfg)
		and entry ~= nil
		and (not entry.region or rules.regionOpen(cfg, entry.region, who))
end

-- Whether the smith shows attachments to this player at all: from the first one that is sold, or owned.
function Attachments.shown(cfg: any, rules: any, who: any): boolean
	if not Attachments.on(cfg) then
		return false
	end
	for _, entry in cfg.attachments.list do
		if (who.attachments and who.attachments.owned[entry.id]) or Attachments.sold(cfg, rules, entry.id, who) then
			return true
		end
	end
	return false
end

-- Goes straight into an empty socket of the weapon in hand, like a bought weapon goes into the hand.
function Attachments.buy(cfg: any, rules: any, profile: any, id: any): (boolean, string?)
	local entry = if type(id) == "string" then Attachments.find(cfg, id) else nil
	if not Attachments.on(cfg) or not entry then
		return false, "bad"
	elseif profile.attachments and profile.attachments.owned[id] then
		return false, "owned"
	elseif not Attachments.sold(cfg, rules, id, profile) then
		return false, "sealed"
	elseif rules.spendable(profile.gold) < entry.price then
		return false, "poor"
	end
	profile.gold -= entry.price
	local kit: Kit = profile.attachments or Attachments.new()
	profile.attachments = kit
	kit.owned[id] = true
	if entry.charge then
		kit.charge[id] = entry.starts or 0
	end
	local socket = Attachments.emptySocket(cfg, kit, profile.weapon)
	if socket then
		Attachments.fit(cfg, profile, profile.weapon, socket, id)
	end
	return true, nil
end

-- id nil empties the socket. One attachment serves every weapon its owner has, but only one socket of each.
function Attachments.fit(cfg: any, profile: any, weaponId: any, socket: any, id: any): (boolean, string?)
	local kit: Kit? = profile.attachments
	if not Attachments.on(cfg) or not kit or type(weaponId) ~= "string" or not profile.owned[weaponId] then
		return false, "bad"
	elseif type(socket) ~= "number" or socket % 1 ~= 0 or socket < 1 or socket > cfg.attachments.sockets then
		return false, "bad"
	elseif id ~= nil and (type(id) ~= "string" or not kit.owned[id] or not Attachments.find(cfg, id)) then
		return false, "bad"
	end
	local sockets = Attachments.sockets(cfg, kit, weaponId)
	local twin = if id then table.find(sockets, id) else nil
	if twin then
		sockets[twin] = ""
	end
	sockets[socket] = id or ""
	local empty = true
	for _, held in sockets do
		empty = empty and held == ""
	end
	kit.fitted[weaponId] = if empty then nil :: any else sockets
	return true, nil
end

-- Call once for every strike that counts, with the damage it did. Moves the charges, so only the server may.
function Attachments.settle(cfg: any, rules: any, profile: any, speciesId: string, quality: string, damage: number): Outcome?
	local kit: Kit? = profile.attachments
	if not Attachments.on(cfg) or not kit then
		return nil
	end
	local species = rules.species(cfg, speciesId)
	local outcome: Outcome = { saved = false, gold = 0, fired = {} }
	local fitted = {}
	for _, id in Attachments.sockets(cfg, kit, profile.weapon) do
		local entry = Attachments.find(cfg, id)
		if entry and kit.owned[id] then
			table.insert(fitted, entry)
		end
	end

	local win = rules.isWin(damage, species.hp)
	if not win then
		for _, entry in fitted do
			if entry.kind == "second" and Attachments.isReady(entry, kit) and damage >= species.hp * (1 - entry.value) then
				outcome.saved, win = true, true
				kit.charge[entry.id] = 0
				table.insert(outcome.fired, entry.id)
				break
			end
		end
	end
	-- a loss never uses up a charge, and never adds to one: weak hits on a giant would fill them for free
	if not win then
		return outcome
	end

	for _, entry in fitted do
		local fires = false
		if entry.kind == "overkill" then
			local more = math.floor(rules.bonusGold(cfg, speciesId, damage) * (entry.value - 1) + 1e-6)
			outcome.gold += more
			fires = more > 0
		elseif entry.charge and not (entry.kind == "second" and outcome.saved) then
			local counts = entry.kind ~= "drum" or quality == "perfect"
			if counts and entry.kind ~= "second" and Attachments.isReady(entry, kit) then
				kit.charge[entry.id] = 0
				fires = true
				if entry.kind == "jackpot" then
					-- an empty farm still pays what the beaten creature would earn on it
					local rate = math.max(rules.farmGold(profile.residents), species.gold)
					outcome.gold += math.floor(rate * entry.value + 1e-6)
				end
			elseif counts then
				kit.charge[entry.id] = math.min(entry.charge, (kit.charge[entry.id] or 0) + 1)
			end
		end
		if fires then
			table.insert(outcome.fired, entry.id)
		end
	end
	return outcome
end

return Attachments
