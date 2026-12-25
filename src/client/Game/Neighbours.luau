--!strict
-- The other players' residents on their plots, to look at only: no coins, no retiring, never picked by a tap.
-- What they are comes from the attributes the server puts on each player; where they walk is made up here.
local Players = game:GetService("Players")
local HttpService = game:GetService("HttpService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Data = require(script.Parent.Data)
local Fx = require(script.Parent.Fx)
local Flow = require(script.Parent.Flow)
local Wander = require(script.Parent.Wander)
local Kit = require(script.Parent.Parent.ui.Kit)
local Tags = require(script.Parent.Parent.ui.Tags)
local Theme = require(script.Parent.Parent.ui.Theme)
local Tune = require(ReplicatedStorage:WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Neighbours = {}

local SLOW_EVERY = 0.2
local TAG_SIZE, TAG_RARITY = 3, 5 -- Giant, Legendary

local player = Players.LocalPlayer

type Giant = Wander.Walker & { still: boolean, anchor: Part?, tag: BillboardGui? }

type Neighbour = {
	source: Instance, -- the Player, or a stand-in with the same attributes
	order: number,
	index: number?,
	plot: CFrame?,
	farm: { any },
	catches: { [string]: any },
	giants: { [string]: Giant },
	wanted: { [string]: boolean },
	near: boolean,
	distance: number?, -- only follows once the player has moved enough, so the pick does not flicker
	connections: { RBXScriptConnection },
}

local neighbours: { [Instance]: Neighbour } = {}
local queue: { { neighbour: Neighbour, catch: any } } = {}
local joined = 0

local function destroy(neighbour: Neighbour, id: string)
	local giant = neighbour.giants[id]
	if not giant then
		return
	end
	neighbour.giants[id] = nil
	Fx.creature(giant.creature, "destroy", nil)
	if giant.tag then
		giant.tag:Destroy()
	end
	if giant.anchor then
		giant.anchor:Destroy()
	end
end

local function clear(neighbour: Neighbour)
	local ids = {}
	for id in neighbour.giants do
		table.insert(ids, id)
	end
	for _, id in ids do
		destroy(neighbour, id)
	end
end

local function readPlot(neighbour: Neighbour)
	local value = neighbour.source:GetAttribute("Plot")
	local index: number? = nil
	if type(value) == "number" and value % 1 == 0 and value >= 1 and value <= Data.Layout.PLOT_COUNT then
		index = value
	end
	if index == neighbour.index then
		return
	end
	clear(neighbour)
	neighbour.index = index
	neighbour.plot = if index then Data.Layout.plot(index) else nil
	neighbour.near = false
	neighbour.distance = nil
end

local function readFarm(neighbour: Neighbour)
	local text = neighbour.source:GetAttribute("Farm")
	local decoded: any = nil
	if type(text) == "string" then
		local ok, result = pcall(HttpService.JSONDecode, HttpService, text)
		decoded = if ok then result else nil
	end
	neighbour.farm = Data.Rules.readFarm(Data.Config, decoded)
	table.clear(neighbour.catches)
	for _, catch in neighbour.farm do
		neighbour.catches[catch.id] = catch
	end

	local gone = {}
	for id, giant in neighbour.giants do
		local old, new = giant.catch, neighbour.catches[id]
		if new and new.species == old.species and new.rarity == old.rarity and new.size == old.size then
			giant.catch = new
		else
			table.insert(gone, id)
		end
	end
	for _, id in gone do
		destroy(neighbour, id)
	end
end

local function add(source: Instance)
	if source == player or neighbours[source] then
		return
	end
	joined += 1
	local neighbour: Neighbour = {
		source = source,
		order = joined,
		index = nil,
		plot = nil,
		farm = {},
		catches = {},
		giants = {},
		wanted = {},
		near = false,
		distance = nil,
		connections = {},
	}
	neighbours[source] = neighbour
	table.insert(neighbour.connections, source:GetAttributeChangedSignal("Plot"):Connect(function()
		readPlot(neighbour)
	end))
	table.insert(neighbour.connections, source:GetAttributeChangedSignal("Farm"):Connect(function()
		readFarm(neighbour)
	end))
	readPlot(neighbour)
	readFarm(neighbour)
end

local function remove(source: Instance)
	local neighbour = neighbours[source]
	if not neighbour then
		return
	end
	neighbours[source] = nil
	for _, connection in neighbour.connections do
		connection:Disconnect()
	end
	clear(neighbour)
end

local function here(): Vector3
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if root then
		return (root :: BasePart).Position
	end
	local camera = workspace.CurrentCamera
	return if camera then camera.Focus.Position else Vector3.zero
end

-- Which giants should be standing there now: nearest plots first, then the biggest, then the rarest.
local function pick()
	local at = here()
	local appear = Tune.get("neighbourAppear")
	local leave = math.max(Tune.get("neighbourLeave"), appear + 20)
	local slack = Tune.get("neighbourSwap")

	local candidates: { { neighbour: Neighbour, catch: any, distance: number } } = {}
	for _, neighbour in neighbours do
		table.clear(neighbour.wanted)
		local plot = neighbour.plot
		if not plot then
			continue
		end
		local away = (plot.Position - at).Magnitude
		neighbour.near = away <= (if neighbour.near then leave else appear)
		local distance = neighbour.distance
		if not distance or math.abs(away - distance) > slack then
			distance = away
			neighbour.distance = away
		end
		if neighbour.near then
			for _, catch in neighbour.farm do
				table.insert(candidates, { neighbour = neighbour, catch = catch, distance = distance :: number })
			end
		end
	end
	table.sort(candidates, function(a, b)
		if a.distance ~= b.distance then
			return a.distance < b.distance
		elseif a.catch.size ~= b.catch.size then
			return a.catch.size > b.catch.size
		elseif a.catch.rarity ~= b.catch.rarity then
			return a.catch.rarity > b.catch.rarity
		elseif a.neighbour.order ~= b.neighbour.order then
			return a.neighbour.order < b.neighbour.order
		end
		return a.catch.id < b.catch.id
	end)

	table.clear(queue)
	local most = math.floor(Tune.get("neighbourMax") + 0.5)
	for index = 1, math.min(#candidates, most) do
		local candidate = candidates[index]
		candidate.neighbour.wanted[candidate.catch.id] = true
		if not candidate.neighbour.giants[candidate.catch.id] then
			table.insert(queue, { neighbour = candidate.neighbour, catch = candidate.catch })
		end
	end

	local tagDistance = Tune.get("neighbourTagDistance")
	for _, neighbour in neighbours do
		local gone = {}
		for id, giant in neighbour.giants do
			if not neighbour.wanted[id] then
				table.insert(gone, id)
			elseif giant.tag then
				giant.tag.MaxDistance = tagDistance
			end
		end
		for _, id in gone do
			destroy(neighbour, id)
		end
	end
end

local function addTag(giant: Giant)
	local catch = giant.catch
	if catch.size < TAG_SIZE and catch.rarity < TAG_RARITY then
		return
	end
	local anchor = Tags.anchor(giant.position + Vector3.new(0, Fx.height(giant.creature) + 0.6, 0))
	local tag = Tags.create(anchor, Vector2.new(84, 28), 0)
	tag.MaxDistance = Tune.get("neighbourTagDistance")
	local panel = Kit.panel(tag, { Position = UDim2.fromScale(0.04, 0.05), Size = UDim2.fromScale(0.92, 0.82), Tone = "night", Frame = 0.65 })
	local stroke = Kit.outline(panel, Theme.white, 3)
	Theme.paint(stroke, "Color", catch.rarity)
	-- a rare one of normal size still gets its one star
	local label = Kit.text(panel, {
		Position = UDim2.fromScale(0.04, 0.1),
		Size = UDim2.fromScale(0.92, 0.8),
		Text = string.rep("★", math.max(1, catch.size - 1)),
	})
	Theme.paint(label, "TextColor3", catch.rarity)
	giant.anchor, giant.tag = anchor, tag
end

local function build(neighbour: Neighbour, catch: any)
	local plot = neighbour.plot
	local function stillWanted(): boolean
		return neighbours[neighbour.source] == neighbour
			and neighbour.plot == plot
			and neighbour.catches[catch.id] == catch
			and neighbour.wanted[catch.id] == true
			and neighbour.giants[catch.id] == nil
			and not Flow.isBusy()
	end
	if not plot or not stillWanted() then
		return
	end
	local position = Wander.openPoint(plot, Wander.radius(catch), neighbour.giants, nil)
	local giant = Wander.create(catch, position, plot.LookVector) :: any
	-- building can yield, and the player may have left or changed the farm meanwhile
	if not stillWanted() then
		Fx.creature(giant.creature, "destroy", nil)
		return
	end
	giant.still = false
	neighbour.giants[catch.id] = giant
	addTag(giant)
end

local function walk(dt: number)
	local far = Tune.get("neighbourFar")
	for _, neighbour in neighbours do
		local still = (neighbour.distance or math.huge) > far
		for _, giant in neighbour.giants do
			if not still then
				if giant.still then
					giant.still = false
					Fx.creature(giant.creature, "rest", false)
				end
				Wander.step(giant, dt, neighbour.plot, neighbour.giants)
			elseif not giant.still then
				giant.still = true
				Wander.stand(giant)
				Fx.creature(giant.creature, "rest", true)
			end
		end
	end
end

local function placeTags()
	for _, neighbour in neighbours do
		for _, giant in neighbour.giants do
			if giant.tag and giant.anchor then
				Tags.place(giant.tag, giant.anchor, giant.position, Fx.height(giant.creature) + 0.6)
			end
		end
	end
end

-- Studio only: a stand-in player, for testing alone. Set its Plot or Farm attribute to change it, Destroy() it to
-- make it leave. Without residents it gets six that cover the sizes and both kinds of tag.
function Neighbours.fake(plot: number?, residents: { any }?): Folder?
	if not RunService:IsStudio() then
		return nil
	end
	local own = player:GetAttribute("Plot")
	local list = residents
	if not list then
		list = {}
		local samples = {
			{ "JellySpirit", 1, 4 },
			{ "WildBoar", 5, 1 },
			{ "MoonWolf", 3, 3 },
			{ "BambooBear", 1, 2 },
			{ "JadeGolem", 7, 2 },
			{ "ForestKing", 6, 4 },
		}
		for index, sample in samples do
			table.insert(list :: any, { id = `fake{index}`, species = sample[1], rarity = sample[2], size = sample[3], gold = 1 })
		end
	end
	local folder = Instance.new("Folder")
	folder.Name = "FakeNeighbour"
	folder:SetAttribute("Plot", plot or (if type(own) == "number" then own else 0) % Data.Layout.PLOT_COUNT + 1)
	folder:SetAttribute("Farm", HttpService:JSONEncode(list))
	add(folder)
	folder.Destroying:Once(function()
		remove(folder)
	end)
	return folder
end

function Neighbours.start()
	Players.PlayerAdded:Connect(add)
	Players.PlayerRemoving:Connect(remove)
	for _, other in Players:GetPlayers() do
		add(other)
	end

	task.spawn(function()
		while true do
			task.wait()
			local budget = math.floor(Tune.get("neighbourBuildPerFrame") + 0.5)
			-- nothing is built during a show: a new giant would stand in the shot
			while budget > 0 and #queue > 0 and not Flow.isBusy() do
				local entry = table.remove(queue, 1) :: any
				budget -= 1
				local ok, problem = pcall(build, entry.neighbour, entry.catch)
				if not ok then
					warn(`[BossHunt] could not place a neighbour's resident: {problem}`)
				end
			end
		end
	end)

	local sinceSlow = SLOW_EVERY
	RunService.Heartbeat:Connect(function(dt)
		-- nothing moves during a show: play() would bring back creatures the strike has put out of the shot
		if Flow.isBusy() then
			return
		end
		sinceSlow += dt
		if sinceSlow >= SLOW_EVERY then
			sinceSlow = 0
			pick()
		end
		walk(dt)
	end)
	RunService:BindToRenderStep("BossHuntNeighbourTags", Enum.RenderPriority.Camera.Value + 1, placeTags)
end

return Neighbours
