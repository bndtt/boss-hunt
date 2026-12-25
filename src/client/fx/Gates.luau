-- Boss gates. Each has a stone socket per creature of its region; the first win against a creature lights its socket,
-- and with all of them lit the doors swing open for this player only.
local Players = game:GetService("Players")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Config = require(shared:WaitForChild("Config")) :: any
local Tune = require(shared:WaitForChild("Tune"))
local Clock = require(script.Parent.Clock)
local Creatures = require(script.Parent.Creatures)
local Mesh = require(script.Parent.Mesh)
local Snd = require(script.Parent.Snd)
local Stage = require(script.Parent.Stage)
local Vfx = require(script.Parent.Vfx)

local Gates = {}
local V = Vector3.new
local LIT = Color3.fromRGB(150, 255, 110)
local ASSET = { Forest = "ForestGate" }

type Socket = { species: string, at: CFrame, glow: MeshPart, statue: any, lit: boolean? }
type Gate = { id: string, cf: CFrame, puppet: any, block: Part, sockets: { Socket }, open: boolean }
local gates: { Gate } = {}
local building = false
local listeners: { (string) -> () } = {}

local function build(entry: any)
	local cf = Layout.gate(entry.id)
	local puppet = Mesh.puppet(ASSET[entry.id])
	puppet.cf = cf
	local gate: Gate = { id = entry.id, cf = cf, puppet = puppet, block = Instance.new("Part"), sockets = {}, open = false }
	local socketParts = {}
	for i, piece in puppet.asset.pieces do
		if piece.seg:sub(1, 6) == "socket" then
			socketParts[piece.seg] = { part = puppet.parts[i], piece = piece }
			puppet.parts[i].Parent = nil
		end
	end
	puppet:apply()

	local block = gate.block
	block.Name = "GateBlock"
	block.Anchored, block.Transparency, block.CanQuery, block.CastShadow = true, 1, false, false
	block.Size, block.CFrame = V(28, 60, 5), cf * CFrame.new(0, 30, 0)
	block.Parent = workspace

	local n = #entry.species
	for i, species in entry.species do
		-- read left to right by someone looking at the gate, whose right is the gate's own -X side
		local u = (i - (n + 1) / 2)
		local at = cf * CFrame.new(-u * 5.9, 28.6 + math.abs(u) * 0.9, -5.4)
		for _, name in { "socket", "socketGlow" } do
			local s = socketParts[name]
			local p = if i == 1 then s.part else s.part:Clone()
			p.Size = s.piece.size * 1.05
			p.CFrame = at * CFrame.new(s.piece.center)
			p.Parent = puppet.model
			if name == "socketGlow" then
				-- a little statue in each socket: a black shape until its creature has been beaten
				local info = Creatures.info[species]
				local statue = Mesh.puppet(species, puppet.model)
				statue.scale = 4.3 / math.max(info.height, info.radius * 2)
				statue.cf = at * CFrame.new(0, -info.height * statue.scale / 2, -0.9 - info.radius * statue.scale * 0.35) * CFrame.Angles(0, math.rad(-22), 0)
				statue:apply()
				table.insert(gate.sockets, { species = species, at = at, glow = p, statue = statue, lit = nil })
			end
		end
	end
	table.insert(gates, gate)
end

local function near(gate: Gate): boolean
	local character = Players.LocalPlayer.Character
	return character ~= nil and (character:GetPivot().Position - gate.cf.Position).Magnitude < 150
end

local function paint(socket: Socket, lit: boolean)
	socket.glow.Color = if lit then Vfx.tone(LIT) else Color3.fromRGB(40, 36, 58)
	socket.glow.Material = if lit then Enum.Material.Neon else Enum.Material.SmoothPlastic
	socket.statue:light(if lit then nil else Color3.fromRGB(16, 13, 28), Enum.Material.SmoothPlastic)
	if lit and socket.lit == false then
		Vfx.star(socket.at.Position + socket.at.LookVector * 2, 9, 0.5, LIT, 8)
		Vfx.ring(socket.at * CFrame.new(0, 0, -1) * CFrame.Angles(math.rad(90), 0, 0), 1, 8, 0.6, LIT)
	end
	socket.lit = lit
end

local function swing(gate: Gate, animate: boolean)
	gate.open = true
	gate.block.CanCollide = false
	local p = gate.puppet
	local function pose(a: number)
		p.pose.doorR, p.pose.doorL = CFrame.Angles(0, math.rad(104 * a), 0), CFrame.Angles(0, math.rad(-104 * a), 0)
		for i, piece in p.asset.pieces do
			if piece.seg == "doorL" or piece.seg == "doorR" then
				local s = p.asset.segs[piece.seg]
				p.parts[i].CFrame = gate.cf * CFrame.new(s.pivot) * p.pose[piece.seg] * CFrame.new(piece.center - s.pivot)
			end
		end
	end
	if not animate then
		pose(1)
		return
	end
	Snd.play("boom", 0.55, 0.9)
	Stage.shake(0.7)
	Vfx.burst(gate.cf.Position + V(0, 3, 0), "dust", 40, Color3.fromRGB(230, 214, 190), 3)
	Clock.go(Tune.get("gateSeconds"), function(a)
		pose(Clock.Ease.back(a))
	end)
end

function Gates.update(seals: { [string]: boolean })
	if building then
		return
	end
	if #gates == 0 then
		building = true
		for _, entry in Config.regions or {} do
			if ASSET[entry.id] then
				build(entry)
			end
		end
		building = false
	end
	for _, gate in gates do
		local all, first = true, gate.sockets[1].lit == nil
		for _, socket in gate.sockets do
			local lit = seals[socket.species] == true
			all = all and lit
			if socket.lit ~= lit then
				paint(socket, lit)
			end
		end
		if all and not gate.open then
			swing(gate, not first and near(gate))
			if not first then
				for _, listener in listeners do
					task.spawn(listener, gate.id)
				end
			end
		end
	end
end

function Gates.onOpen(listener: (string) -> ())
	table.insert(listeners, listener)
end

return Gates
