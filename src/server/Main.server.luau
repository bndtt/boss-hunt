--!strict
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local HttpService = game:GetService("HttpService")
local RunService = game:GetService("RunService")
local AnalyticsService = game:GetService("AnalyticsService")

local Net = require(script.Parent.Net)
local remotes = Net.create()

local modules = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared")
local Config = require(modules:WaitForChild("Config")) :: any
local Rules = require(modules:WaitForChild("Rules")) :: any
local Layout = require(modules:WaitForChild("Layout")) :: any
local Daily = require(modules:WaitForChild("Daily")) :: any
local Attachments = require(modules:WaitForChild("Attachments")) :: any
local Session = require(script.Parent.Session)
local Save = require(script.Parent.Save)
local Vault = require(script.Parent.Vault)
local RealStore = require(script.Parent.RealStore)
local Analytics = require(script.Parent.Analytics)
local WorldBoss = require(script.Parent.WorldBoss)

local rng = Random.new()
local ctx = {
	cfg = Config,
	rules = Rules,
	session = Session,
	daily = Daily,
	attachments = Attachments,
	random = function(): number
		return rng:NextNumber()
	end,
}

-- Exists only once the player's save has been read; until then every request is answered "busy".
type Record = {
	player: Player,
	profile: Session.Profile,
	-- what the farm earned before this session, for the client's welcome card
	away: any,
	paidAt: number,
	-- the same moment in Unix seconds, for the save
	paidOn: number,
	hold: { species: string, at: number, letGo: number? }?,
	struckAt: number,
	wonAt: number,
	slotBoughtAt: number,
	-- when each region boss was last beaten, by id
	bossWonAt: { [string]: number },
	allowance: { left: number, at: number },
}

local records: { [Player]: Record } = {}
local plots: { [Player]: number } = {}

local analytics = Analytics.new({
	service = if RunService:IsStudio() then nil else AnalyticsService,
	source = Enum.AnalyticsEconomyFlowType.Source,
	sink = Enum.AnalyticsEconomyFlowType.Sink,
	now = os.clock,
	players = function(): number
		return #Players:GetPlayers()
	end,
})

local vaultSessions: { [Player]: Vault.Session } = {}
local LOAD_PROBLEMS: { [string]: string } = {
	locked = "Your farm is still open on another server. Please join again in a minute.",
	newer = "This server is out of date. Please join again.",
}

-- Shutting down has 30 seconds in all.
local SHUTDOWN_SECONDS = 25

-- In this server's memory, unless Artemis has turned RealStore.ENABLED on.
local store = RealStore.choose({
	enabled = RealStore.ENABLED,
	studio = RunService:IsStudio(),
	service = function()
		return game:GetService("DataStoreService")
	end,
	updateRequest = function()
		return Enum.DataStoreRequestType.UpdateAsync
	end,
	memory = Vault.memory,
	now = os.clock,
	wait = function(seconds)
		task.wait(seconds)
	end,
	spawn = function(body)
		task.spawn(body)
	end,
})

local vault = Vault.new({
	store = store,
	server = if game.JobId ~= "" then game.JobId else HttpService:GenerateGUID(false),
	unpack = function(data)
		return Save.unpack(ctx, data, os.time())
	end,
	now = os.time,
	wait = function(seconds)
		task.wait(seconds)
	end,
	spawn = function(body)
		task.spawn(body)
	end,
	onLost = function(session)
		for player, own in vaultSessions do
			if own == session then
				player:Kick("Your farm was opened on another server.")
			end
		end
	end,
	-- the player's own client says it on screen
	onTrouble = function(session, troubled)
		for player, own in vaultSessions do
			if own == session then
				player:SetAttribute("SaveTrouble", troubled or nil)
			end
		end
	end,
	warn = function(problem)
		warn(`[BossHunt] {problem}`)
	end,
})

-- one rare spawn at a time in each region, by region id, shared by everyone
local rares: { [string]: any } = {}
-- counted across all regions, so an id is never used twice
local rareCount = 0

local function findRare(rareId: string): any
	for _, rare in rares do
		if rare.id == rareId then
			return rare
		end
	end
	return nil
end

-- For messages that carry a number of seconds: a client that is still loading reads them late, and has to know how late.
local function stamped(message: any): any
	message.sentAt = workspace:GetServerTimeNow()
	return message
end

local function rarePayload(rare: any): any
	local payload = table.clone(rare)
	payload.endsIn = math.max(0, rare.expiresAt - os.clock())
	payload.expiresAt = nil
	payload.beatenBy = nil
	return stamped(payload)
end

local function pay(record: Record)
	local now = os.clock()
	local profile = record.profile
	local before = profile.gold
	Session.accrue(ctx, profile, now - record.paidAt)
	record.paidAt, record.paidOn = now, os.time()
	analytics.earned(record.player, "Farm", profile.gold - before, profile.gold)
	Daily.earned(ctx, profile, profile.gold - before)
end

-- Hands out the day's tasks when a new day has begun. True when the client has to hear of it.
local function newDay(record: Record): boolean
	local profile = record.profile
	local new, paid = Daily.today(ctx, profile, os.time(), record.player.UserId)
	analytics.earned(record.player, "Daily", paid, profile.gold)
	return new
end

local function fullState(record: Record): any
	local state = Session.snapshot(ctx, record.profile)
	state.away = record.away
	state.daily = Daily.view(ctx, record.profile)
	return state
end

local function sendState(player: Player, record: Record)
	-- for the other players, who draw it in this one's hand
	player:SetAttribute("Weapon", record.profile.weapon)
	remotes.State:FireClient(player, fullState(record))
end

-- What the other players see of this farm. Attributes also reach those who join later.
local function publish(player: Player, record: Record)
	local residents = record.profile.residents
	player:SetAttribute("Farm", HttpService:JSONEncode(Rules.publicFarm(residents)))
	player:SetAttribute("FarmGold", Rules.farmGold(residents))
end

local function freePlot(): number?
	for index = 1, Layout.PLOT_COUNT do
		local taken = false
		for _, plot in plots do
			if plot == index then
				taken = true
				break
			end
		end
		if not taken then
			return index
		end
	end
	return nil
end

local function givePlot(player: Player): boolean
	local plot = freePlot()
	if plot then
		plots[player] = plot
		player:SetAttribute("Plot", plot)
	end
	return plot ~= nil
end

local function placeAtSpawn(character: Model)
	if character:WaitForChild("HumanoidRootPart", 10) then
		-- one frame so that Roblox's own spawn placement does not overwrite this
		task.wait()
		if character.Parent then
			character:PivotTo(Layout.SPAWN)
		end
	end
end

-- For answering a request. nil while the save is still being read, for good when that failed, and for a player who sends
-- more than any hand can: every request then reads as "busy".
local function getRecord(player: Player): Record?
	local record = records[player]
	return if record and Rules.allow(Config, record.allowance, os.clock()) then record else nil
end

-- Where a living player stands; nil when there is nobody to strike.
local function standing(player: Player): Vector3?
	local character = player.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if humanoid and humanoid.Health > 0 and root then root.Position else nil
end

-- Herds exist only on each client, so this knows the area a creature lives in and not where it stands.
local function canReach(player: Player, region: any, step: number?): boolean
	local at = standing(player)
	if not at or not pcall(Layout.region, region.id) then
		return false
	end
	local centre, half
	if step then
		centre, half = Layout.herd(region.id, step)
	else
		centre, half = Layout.boss(region.id).Position, Vector3.zero
	end
	return Rules.inReach(Config, at.X, at.Z, { x = centre.X, z = centre.Z }, { x = half.X, z = half.Z })
end

-- Yields until the player's save has been read.
local function loadRecord(player: Player)
	local record: Record? = nil
	local session = vault.open(tostring(player.UserId), function(profile)
		-- The last save may be tried for half an hour. The farm was paid in the first try, while its owner was still here;
		-- from that moment on they are away.
		if record and records[player] == record then
			pay(record)
		end
		return Save.pack(ctx, profile, if record then record.paidOn else os.time())
	end)
	vaultSessions[player] = session
	if not vault.load(session) then
		-- playing on without the save would end in losing either the save or this session
		if session.state == "failed" and player.Parent == Players then
			player:Kick(LOAD_PROBLEMS[session.reason or ""] or "Your farm could not be loaded. Please join again.")
		end
		return
	end
	local loaded: Record = {
		player = player,
		profile = session.profile,
		away = session.away,
		paidAt = os.clock(),
		paidOn = os.time(),
		hold = nil,
		struckAt = -math.huge,
		wonAt = -math.huge,
		slotBoughtAt = -math.huge,
		bossWonAt = {},
		allowance = { left = Config.limits.burst, at = os.clock() },
	}
	record = loaded
	records[player] = loaded
	analytics.join(player, Config, loaded.profile, if loaded.away then loaded.away.gold else 0)
	newDay(loaded)
	publish(player, loaded)
	sendState(player, loaded)
end

local function addPlayer(player: Player)
	if vaultSessions[player] or player.Parent ~= Players then
		return
	end
	task.spawn(loadRecord, player)

	if not givePlot(player) then
		warn(`[BossHunt] no free farm plot for {player.Name}; set the server size to {Layout.PLOT_COUNT}`)
	end
	for _, rare in rares do
		if os.clock() < rare.expiresAt and not rare.beatenBy[player.UserId] then
			remotes.Rare:FireClient(player, rarePayload(rare))
		end
	end
	player.CharacterAdded:Connect(placeAtSpawn)
	if player.Character then
		task.spawn(placeAtSpawn, player.Character)
	end
end

local function removePlayer(player: Player)
	local session = vaultSessions[player]
	vaultSessions[player] = nil
	plots[player] = nil
	if session then
		-- packs the profile before anything below takes it apart
		task.spawn(vault.close, session)
	end
	records[player] = nil
	analytics.leave(player)
	-- somebody may have come in before the last of a full server was gone
	for _, other in Players:GetPlayers() do
		if other ~= player and vaultSessions[other] and not plots[other] then
			givePlot(other)
			break
		end
	end
end

remotes.Hold.OnServerEvent:Connect(function(player: Player, species: unknown)
	local record = getRecord(player)
	if record and type(species) == "string" and Rules.creature(Config, species) then
		record.hold = { species = species, at = os.clock() }
	end
end)

remotes.Strike.OnServerInvoke = function(player: Player, species: unknown, heldSeconds: unknown, rareId: unknown)
	local record = getRecord(player)
	-- the self comparison rejects NaN
	local validHeld = type(heldSeconds) == "number" and heldSeconds == heldSeconds and heldSeconds >= 0
	local validRare = rareId == nil or type(rareId) == "string"
	if type(species) ~= "string" or not validHeld or not validRare then
		return false, "bad"
	elseif not record then
		return false, "busy"
	end
	local now = os.clock()
	local serverHeld = Rules.serverHeld(record.hold, species, now)
	if Rules.strikeWait(Config, now, record.struckAt, record.wonAt, record.bossWonAt[species]) > 0 then
		return false, "busy"
	end
	record.hold = nil
	local region, step = Rules.place(Config, species)
	if region and not canReach(player, region, step) then
		return false, "far"
	end
	local held = Rules.verifiedHeld(Config, heldSeconds :: number, serverHeld)

	pay(record)
	local attempt = if rareId ~= nil
		then { id = rareId, rare = findRare(rareId :: string), now = os.clock(), player = player.UserId }
		else nil
	local ok, result = Session.strike(ctx, record.profile, species, held, attempt)
	if ok then
		record.struckAt = now
		analytics.struck(player, Config, record.profile, result)
		Daily.struck(ctx, record.profile, result)
		if (result :: any).win then
			record.wonAt = now
			if region.boss == species then
				record.bossWonAt[species] = now
			end
		end
		sendState(player, record)
		-- beating something new raises what a resident world boss earns
		if (result :: any).firstWin then
			publish(player, record)
		end
	end
	return ok, result
end

-- Pays the farm, applies one change, and tells the client if it worked.
local function act(player: Player, change: (Record) -> (boolean, string?)): (boolean, string?)
	local record = getRecord(player)
	if not record then
		return false, "busy"
	end
	pay(record)
	local ok, reason = change(record)
	if ok then
		sendState(player, record)
	end
	return ok, reason
end

remotes.Choose.OnServerInvoke = function(player: Player, catchId: unknown, mode: unknown, replaceId: unknown)
	return act(player, function(record)
		local catch = record.profile.pending
		local ok, reason = Session.choose(ctx, record.profile, catchId, mode, replaceId)
		if ok then
			Daily.chose(ctx, record.profile, catch, mode :: string)
			analytics.chose(player)
		end
		if ok and mode == "farm" then
			publish(player, record)
		end
		return ok, reason
	end)
end

remotes.Retire.OnServerInvoke = function(player: Player, residentId: unknown)
	return act(player, function(record)
		local ok, reason = Session.retire(ctx, record.profile, residentId)
		if ok then
			publish(player, record)
		end
		return ok, reason
	end)
end

remotes.Buy.OnServerInvoke = function(player: Player, kind: unknown, id: unknown)
	return act(player, function(record)
		local now = os.clock()
		-- slot prices rise per purchase, so a double tap must not buy two
		if kind == "slot" and now - record.slotBoughtAt < Config.timing.slotBuyCooldown then
			return false, "busy"
		end
		local profile = record.profile
		local before = profile.gold
		local ok, reason = Session.buy(ctx, profile, kind, id)
		if ok and kind == "slot" then
			record.slotBoughtAt = now
		end
		if ok then
			local item = if kind == "slot" then `Slot{profile.slots}` else id :: string
			analytics.spent(player, item, before - profile.gold, profile.gold, kind == "weapon")
		end
		return ok, reason
	end)
end

remotes.Equip.OnServerInvoke = function(player: Player, weaponId: unknown)
	return act(player, function(record)
		return Session.equip(ctx, record.profile, weaponId)
	end)
end

remotes.Daily.OnServerInvoke = function(player: Player, taskId: unknown)
	return act(player, function(record)
		local ok, value = Daily.claim(ctx, record.profile, taskId)
		if ok then
			analytics.earned(player, "Daily", value, record.profile.gold)
			return true, nil
		end
		return false, value
	end)
end

remotes.Fit.OnServerInvoke = function(player: Player, weaponId: unknown, socket: unknown, id: unknown)
	return act(player, function(record)
		return Session.fit(ctx, record.profile, weaponId, socket, id)
	end)
end

remotes.GetState.OnServerInvoke = function(player: Player)
	local record = getRecord(player)
	if not record then
		return nil
	end
	pay(record)
	return fullState(record)
end

local built, problem = pcall(function()
	local World = require(modules:WaitForChild("World", 10) :: any) :: any
	World.build()
end)
if not built then
	warn(`[BossHunt] World.build failed: {problem}`)
end

Players.PlayerAdded:Connect(addPlayer)
Players.PlayerRemoving:Connect(removePlayer)
for _, player in Players:GetPlayers() do
	task.spawn(addPlayer, player)
end

task.spawn(function()
	while true do
		task.wait(1)
		for player, record in records do
			if newDay(record) then
				pay(record)
				sendState(player, record)
			elseif Rules.farmGold(record.profile.residents) > 0 then
				local earning = Daily.isEarning(ctx, record.profile)
				pay(record)
				local tick = Session.tick(ctx, record.profile)
				tick.daily = if earning then Daily.view(ctx, record.profile) else nil
				remotes.State:FireClient(player, tick)
			end
		end
	end
end)

task.spawn(function()
	while true do
		task.wait(60)
		analytics.flush()
	end
end)

game:BindToClose(function()
	vault.shutdown(SHUTDOWN_SECONDS)
end)

local function runRares(regionId: string)
	local nextAt = os.clock() + rng:NextNumber(Config.rare.minEvery, Config.rare.maxEvery)
	while true do
		task.wait(math.max(0, nextAt - os.clock()))
		nextAt = os.clock() + rng:NextNumber(Config.rare.minEvery, Config.rare.maxEvery)

		-- every herd area is the same size, so the first one stands for all; kept away from its edges
		local _, half = Layout.herd(regionId, 1)
		local spawned = Rules.rollRare(Config, regionId, ctx.random, half.X * 0.8, half.Z * 0.6)
		rareCount += 1
		spawned.id = `rare{rareCount}`
		spawned.expiresAt = os.clock() + Config.rare.life
		spawned.beatenBy = {}
		rares[regionId] = spawned
		remotes.Rare:FireAllClients(rarePayload(spawned))

		task.wait(Config.rare.life)
		remotes.Rare:FireAllClients(nil, spawned.id)
		task.wait(Config.rare.grace)
		rares[regionId] = nil
	end
end

for _, region in Config.regions do
	-- a region the road has not been built for yet gets no rares
	if pcall(Layout.region, region.id) then
		task.spawn(runRares, region.id)
	end
end

-- World boss: one for the whole server. WorldBoss holds the rules, this block only gives it the time and carries messages.
do
	local world = WorldBoss.new(ctx, os.clock())
	WorldBoss.live = world

	local function tell(event: WorldBoss.Event)
		-- everyone hears of it, also those whose save is still being read: they were greeted with the boss as well
		for _, player in Players:GetPlayers() do
			local record = records[player]
			local earned = record ~= nil and event.earned ~= nil and event.earned[player.UserId] == true
			if event.phase == "fallen" then
				remotes.World:FireClient(player, { phase = "fallen", id = event.id, key = event.key, earned = earned })
			elseif event.phase == "left" then
				remotes.World:FireClient(player, { phase = "left", id = event.id })
			else
				remotes.World:FireClient(player, stamped(WorldBoss.message(world, os.clock(), player.UserId)))
			end
			-- after the news that it fell, so the client shows the fall before the soul
			if record and earned then
				pay(record)
				Session.earnWorld(ctx, record.profile, event.id)
				sendState(player, record)
			end
		end
	end

	-- how far from the boss's feet; nil when there is nobody to strike
	local function distance(player: Player): number?
		local at = standing(player)
		return if at then (at - Layout.WORLD_BOSS.Position).Magnitude else nil
	end

	remotes.WorldStrike.OnServerInvoke = function(player: Player, key: unknown, heldSeconds: unknown)
		local record = getRecord(player)
		if not record then
			return false, "busy"
		end
		local now = os.clock()
		local serverHeld = Rules.serverHeld(record.hold, world.id, now)
		local ok, result, event = WorldBoss.strike(world, now, {
			who = player.UserId,
			key = key,
			held = heldSeconds,
			serverHeld = serverHeld,
			distance = distance(player),
			pending = record.profile.pending ~= nil,
		})
		-- one that came a little early is asked again, and keeps its timing
		if ok or result ~= "busy" then
			record.hold = nil
		end
		if ok and Daily.worldStruck(ctx, record.profile, result) then
			pay(record)
			sendState(player, record)
		end
		if event then
			tell(event)
		end
		return ok, result
	end

	local function greet(player: Player)
		local message = WorldBoss.message(world, os.clock(), player.UserId)
		if message then
			remotes.World:FireClient(player, stamped(message))
		end
	end
	Players.PlayerAdded:Connect(greet)
	for _, player in Players:GetPlayers() do
		greet(player)
	end
	Players.PlayerRemoving:Connect(function(player)
		local event = WorldBoss.leave(world, player.UserId)
		if event then
			tell(event)
		end
	end)

	task.spawn(function()
		while true do
			task.wait(0.2)
			local event = WorldBoss.step(world, os.clock(), #Players:GetPlayers())
			if event then
				tell(event)
			end
		end
	end)
end
