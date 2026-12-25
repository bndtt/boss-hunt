--!strict
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local HttpService = game:GetService("HttpService")

local Net = require(script.Parent.Net)
local remotes = Net.create()

local modules = ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared")
local Config = require(modules:WaitForChild("Config")) :: any
local Rules = require(modules:WaitForChild("Rules")) :: any
local Layout = require(modules:WaitForChild("Layout")) :: any
local Session = require(script.Parent.Session)
local WorldBoss = require(script.Parent.WorldBoss)

local rng = Random.new()
local ctx = {
	cfg = Config,
	rules = Rules,
	random = function(): number
		return rng:NextNumber()
	end,
}

-- Session only: nothing is saved when a player leaves.
type Record = {
	profile: Session.Profile,
	paidAt: number,
	plot: number?,
	hold: { species: string, at: number }?,
	struckAt: number,
	slotBoughtAt: number,
}

local records: { [Player]: Record } = {}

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

local function rarePayload(rare: any): any
	local payload = table.clone(rare)
	payload.endsIn = math.max(0, rare.expiresAt - os.clock())
	payload.expiresAt = nil
	return payload
end

local function pay(record: Record)
	local now = os.clock()
	Session.accrue(ctx, record.profile, now - record.paidAt)
	record.paidAt = now
end

local function sendState(player: Player, record: Record)
	remotes.State:FireClient(player, Session.snapshot(ctx, record.profile))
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
		for _, record in records do
			if record.plot == index then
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

local function placeAtSpawn(character: Model)
	if character:WaitForChild("HumanoidRootPart", 10) then
		-- one frame so that Roblox's own spawn placement does not overwrite this
		task.wait()
		if character.Parent then
			character:PivotTo(Layout.SPAWN)
		end
	end
end

local function getRecord(player: Player): Record?
	local existing = records[player]
	if existing then
		return existing
	end
	if player.Parent ~= Players then
		return nil
	end
	local record: Record = {
		profile = Session.new(ctx),
		paidAt = os.clock(),
		plot = freePlot(),
		hold = nil,
		struckAt = -math.huge,
		slotBoughtAt = -math.huge,
	}
	records[player] = record
	publish(player, record)
	if record.plot then
		player:SetAttribute("Plot", record.plot)
	else
		warn(`[BossHunt] no free farm plot for {player.Name}; set the server size to {Layout.PLOT_COUNT}`)
	end
	return record
end

local function addPlayer(player: Player)
	if not getRecord(player) then
		return
	end
	for _, rare in rares do
		if os.clock() < rare.expiresAt then
			remotes.Rare:FireClient(player, rarePayload(rare))
		end
	end
	player.CharacterAdded:Connect(placeAtSpawn)
	if player.Character then
		task.spawn(placeAtSpawn, player.Character)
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
	if not record or type(species) ~= "string" or not validHeld or not validRare then
		return false, "bad"
	end
	local now = os.clock()
	if now - record.struckAt < Config.timing.strikeCooldown then
		return false, "busy"
	end

	local hold = record.hold
	record.hold = nil
	local serverHeld = if hold and hold.species == species then now - hold.at else nil
	local held = Rules.verifiedHeld(Config, heldSeconds :: number, serverHeld)

	pay(record)
	local attempt = if rareId ~= nil
		then { id = rareId, rare = findRare(rareId :: string), now = os.clock() }
		else nil
	local ok, result = Session.strike(ctx, record.profile, species, held, attempt)
	if ok then
		record.struckAt = now
		sendState(player, record)
		-- the first win over a boss can raise what a resident world boss earns
		if (result :: any).firstKing then
			publish(player, record)
		end
	end
	return ok, result
end

-- Pays the farm, applies one change, and tells the client if it worked.
local function act(player: Player, change: (Record) -> (boolean, string?)): (boolean, string?)
	local record = getRecord(player)
	if not record then
		return false, "bad"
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
		local ok, reason = Session.choose(ctx, record.profile, catchId, mode, replaceId)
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
		local ok, reason = Session.buy(ctx, record.profile, kind, id)
		if ok and kind == "slot" then
			record.slotBoughtAt = now
		end
		return ok, reason
	end)
end

remotes.Equip.OnServerInvoke = function(player: Player, weaponId: unknown)
	return act(player, function(record)
		return Session.equip(ctx, record.profile, weaponId)
	end)
end

remotes.GetState.OnServerInvoke = function(player: Player)
	local record = getRecord(player)
	if not record then
		return nil
	end
	pay(record)
	return Session.snapshot(ctx, record.profile)
end

local built, problem = pcall(function()
	local World = require(modules:WaitForChild("World", 10) :: any) :: any
	World.build()
end)
if not built then
	warn(`[BossHunt] World.build failed: {problem}`)
end

Players.PlayerAdded:Connect(addPlayer)
Players.PlayerRemoving:Connect(function(player)
	records[player] = nil
end)
for _, player in Players:GetPlayers() do
	task.spawn(addPlayer, player)
end

task.spawn(function()
	while true do
		task.wait(1)
		for player, record in records do
			if Rules.farmGold(record.profile.residents) > 0 then
				pay(record)
				sendState(player, record)
			end
		end
	end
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
		for player, record in records do
			local earned = event.earned ~= nil and event.earned[player.UserId] == true
			if event.phase == "fallen" then
				remotes.World:FireClient(player, { phase = "fallen", id = event.id, key = event.key, earned = earned })
			elseif event.phase == "left" then
				remotes.World:FireClient(player, { phase = "left", id = event.id })
			else
				remotes.World:FireClient(player, WorldBoss.message(world, os.clock(), player.UserId))
			end
			-- after the news that it fell, so the client shows the fall before the soul
			if earned then
				pay(record)
				Session.earnWorld(ctx, record.profile, event.id)
				sendState(player, record)
			end
		end
	end

	-- alive, and how far from the boss's feet; nil when there is nobody to strike
	local function distance(player: Player): number?
		local character = player.Character
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if not humanoid or humanoid.Health <= 0 or not root then
			return nil
		end
		return (root.Position - Layout.WORLD_BOSS.Position).Magnitude
	end

	remotes.WorldStrike.OnServerInvoke = function(player: Player, key: unknown, heldSeconds: unknown)
		local record = getRecord(player)
		if not record then
			return false, "bad"
		end
		local now = os.clock()
		local hold = record.hold
		record.hold = nil
		local ok, result, event = WorldBoss.strike(world, now, {
			who = player.UserId,
			key = key,
			held = heldSeconds,
			serverHeld = if hold and hold.species == world.id then now - hold.at else nil,
			distance = distance(player),
			pending = record.profile.pending ~= nil,
		})
		if event then
			tell(event)
		end
		return ok, result
	end

	local function greet(player: Player)
		local message = WorldBoss.message(world, os.clock(), player.UserId)
		if message then
			remotes.World:FireClient(player, message)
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
