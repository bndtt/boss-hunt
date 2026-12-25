-- Boss gates. Each has a stone socket per creature of its region; the first win against a creature lights its socket,
-- and with all of them lit the doors swing open for this player only.
local Players = game:GetService("Players")
local shared = game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared")
local Layout = require(shared:WaitForChild("Layout"))
local Config = require(shared:WaitForChild("Config")) :: any
local Rules = require(shared:WaitForChild("Rules")) :: any
local Tune = require(shared:WaitForChild("Tune"))
local Clock = require(script.Parent.Clock)
local Creatures = require(script.Parent.Creatures)
local Mesh = require(script.Parent.Mesh)
local Snd = require(script.Parent.Snd)
local Stage = require(script.Parent.Stage)
local Vfx = require(script.Parent.Vfx)
local ui = script.Parent.Parent:WaitForChild("ui")
local Kit = require(ui:WaitForChild("Kit")) :: any
local Icons = require(ui:WaitForChild("Icons")) :: any
local Theme = require(ui:WaitForChild("Theme")) :: any
local Format = require(ui:WaitForChild("Format")) :: any

local Gates = {}
local V = Vector3.new
local LOOK = {
	Forest = { asset = "ForestGate", lit = Color3.fromRGB(150, 255, 110) },
	Desert = { asset = "DesertGate", lit = Color3.fromRGB(110, 250, 255) },
	Lava = { asset = "LavaGate", lit = Color3.fromRGB(255, 150, 60) },
}

type Socket = { species: string, at: CFrame, glow: MeshPart, statue: any, lit: boolean? }
type Gate = { id: string, lit: Color3, cf: CFrame, puppet: any, block: Part, sockets: { Socket }, open: boolean }
local gates: { Gate } = {}
local building = false
local listeners: { (string) -> () } = {}

local function build(entry: any)
	local cf = Layout.gate(entry.id)
	local puppet = Mesh.puppet(LOOK[entry.id].asset)
	puppet.cf = cf
	local gate: Gate = { id = entry.id, lit = LOOK[entry.id].lit, cf = cf, puppet = puppet, block = Instance.new("Part"), sockets = {}, open = false }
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
				statue.scale = 4.3 / math.max(info.height, info.radius * 2, info.long or 0)
				statue.cf = at * CFrame.new(0, -info.height * statue.scale / 2, -0.9 - info.radius * statue.scale * 0.35) * CFrame.Angles(0, math.rad(-22), 0)
				statue:apply()
				table.insert(gate.sockets, { species = species, at = at, glow = p, statue = statue, lit = nil })
			end
		end
	end
	table.insert(gates, gate)
end

-- The way out of a boss arena: a veil of light between two pillars until that boss is beaten and the player has the
-- power the next region asks for, which a sign on the veil shows.
type Sign = { part: Part, scale: UIScale, fill: Frame, number: TextLabel, shown: number }
type Exit = { region: string, cf: CFrame, color: Color3, veil: Model, block: Part, sheets: { Part }, sign: Sign?, open: boolean }
local exits: { Exit } = {}
local SIGN = Vector2.new(640, 330)

local function buildSign(part: Part, color: Color3): Sign
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Sign"
	gui.ZIndexBehavior, gui.Face, gui.LightInfluence, gui.MaxDistance = Enum.ZIndexBehavior.Sibling, Enum.NormalId.Front, 0, 260
	gui.SizingMode, gui.CanvasSize = Enum.SurfaceGuiSizingMode.FixedSize, SIGN
	gui.Parent = part
	local panel = Kit.panel(gui, {
		AnchorPoint = Vector2.new(0.5, 0.5),
		Position = UDim2.fromScale(0.5, 0.5),
		Size = UDim2.fromScale(0.96, 0.92),
		Tone = "night",
		Frame = 2.4,
	})
	local scale = Kit.new("UIScale", {}, panel)
	Icons.make(panel, "power", { Position = UDim2.fromScale(0.06, 0.02), Size = UDim2.fromScale(0.32, 0.62) })
	local number = Kit.text(panel, { Position = UDim2.fromScale(0.38, 0.1), Size = UDim2.fromScale(0.54, 0.5) })
	local line = number:FindFirstChildOfClass("UIStroke")
	line.Thickness = 9
	local well = Kit.box(panel, { Position = UDim2.fromScale(0.08, 0.66), Size = UDim2.fromScale(0.84, 0.2), BackgroundTransparency = 0, BackgroundColor3 = Theme.ink })
	Kit.corner(well, 18)
	Kit.stroke(well, Theme.gold, 6)
	local fill = Kit.box(well, { Size = UDim2.fromScale(0, 1), BackgroundTransparency = 0, BackgroundColor3 = color })
	Kit.corner(fill, 18)
	return { part = part, scale = scale, fill = fill, number = number, shown = 0 }
end

local function paintSign(sign: Sign, fraction: number)
	sign.shown = fraction
	sign.fill.Size = UDim2.fromScale(math.clamp(fraction, 0, 1), 1)
	sign.number.TextColor3 = if fraction >= 1 then Theme.green else Theme.white
end

local function buildExit(entry: any, beyond: any, color: Color3)
	local cf = Layout.exit(entry.id)
	local model = Instance.new("Model")
	model.Name = "Exit" .. entry.id
	local function part(size: Vector3, at: CFrame, look: Color3, o: { [string]: any }): Part
		local p = Instance.new("Part")
		p.Anchored, p.CanCollide, p.CanQuery, p.CastShadow = true, false, false, false
		p.Size, p.CFrame, p.Color = size, cf * at, look
		for k, v in o do
			(p :: any)[k] = v
		end
		p.Parent = model
		return p
	end
	local exit: Exit = { region = beyond.id, cf = cf, color = color, veil = model, block = Instance.new("Part"), sheets = {}, sign = nil, open = false }
	for i = 0, 5 do
		local w = Layout.EXIT_WIDTH / 6
		table.insert(exit.sheets, part(V(w - 0.3, 30, 0.6), CFrame.new((i - 2.5) * w, 15, (i % 2) * 0.8), Vfx.tone(color, true), { Material = Enum.Material.Neon, Transparency = 0.74 }))
	end
	if beyond.power then
		exit.sign = buildSign(part(V(14, 14 * SIGN.Y / SIGN.X, 0.2), CFrame.new(0, 6.2, -1.6), color, { Transparency = 1 }), color)
	end
	local block = exit.block
	block.Name, block.Anchored, block.Transparency, block.CanQuery, block.CastShadow = "ExitBlock", true, 1, false, false
	block.Size, block.CFrame = V(Layout.EXIT_WIDTH + 2, 60, 4), cf * CFrame.new(0, 30, 0)
	block.Parent = model
	model.Parent = workspace
	for _, p in Mesh.get("Scenery").pieces do
		if p.seg == "torii" then
			local q = p.part:Clone()
			q.Size, q.CFrame = p.size * 1.55, cf * CFrame.new(p.center * 1.55)
			q.Parent = workspace
		end
	end
	table.insert(exits, exit)
end

local function dissolve(exit: Exit)
	Snd.play("boom", 0.7, 0.7)
	Vfx.shards(exit.cf.Position + V(0, 12, 0), { count = 40, color = exit.color, color2 = Color3.new(1, 1, 1), speed = 30, up = 14, gravity = 30, size = 1.6, life = 1.6, spread = 10 })
	Clock.go(0.8, function(a)
		for i, sheet in exit.sheets do
			sheet.CFrame = exit.cf * CFrame.new((i - 3.5) * Layout.EXIT_WIDTH / 6, 15 + a * 26 * (1 + i % 3 * 0.3), 0)
			sheet.Transparency = 0.74 + 0.26 * a
		end
		if exit.sign then
			exit.sign.scale.Scale = 1 - Clock.Ease.inn(a)
		end
	end, function()
		exit.veil:Destroy()
	end)
end

local function openExit(exit: Exit, animate: boolean)
	exit.open = true
	exit.block:Destroy()
	local sign = exit.sign
	if not animate then
		exit.veil:Destroy()
	elseif sign and sign.shown < 1 then
		-- its bar is seen to fill up first
		local from = sign.shown
		Clock.go(Tune.get("veilFill"), function(a)
			paintSign(sign, from + (1 - from) * Clock.Ease.out(a))
		end, function()
			dissolve(exit)
		end)
	else
		dissolve(exit)
	end
end

local function near(gate: { cf: CFrame }): boolean
	local character = Players.LocalPlayer.Character
	return character ~= nil and (character:GetPivot().Position - gate.cf.Position).Magnitude < 150
end

local function paint(socket: Socket, lit: boolean, LIT: Color3)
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

-- Everything it is made of is loaded before any of it is placed, so a failed load leaves nothing half built and the next
-- State can try again.
local built: { [string]: boolean } = {}
local function buildOnce(key: string, needs: { string }, make: () -> ())
	if built[key] then
		return
	end
	local ok, problem = pcall(function()
		for _, name in needs do
			Mesh.get(name)
		end
		make()
	end)
	built[key] = ok
	if not ok then
		warn("[BossHunt]", problem)
	end
end

-- state is the latest State, or anything with its seals, power and opened regions.
function Gates.update(state: any)
	local seals: { [string]: boolean } = state.seals
	if building then
		return
	end
	building = true
	for _, entry in Config.regions do
		if LOOK[entry.id] then
			buildOnce(entry.id, { LOOK[entry.id].asset, table.unpack(entry.species) }, function()
				build(entry)
			end)
		end
	end
	for i, entry in Config.regions do
		local after = Config.regions[i + 1]
		if after and LOOK[after.id] then
			buildOnce("exit" .. entry.id, { "Scenery" }, function()
				buildExit(entry, after, LOOK[after.id].lit)
			end)
		end
	end
	building = false
	for _, exit in exits do
		if exit.open then
			continue
		end
		local sign, need = exit.sign, Rules.region(Config, exit.region).power
		if sign and need then
			-- the number can be changed while playing
			sign.number.Text = Format.short(need)
		end
		if Rules.regionOpen(Config, exit.region, state) then
			openExit(exit, near(exit))
		elseif sign and need then
			paintSign(sign, if need > 0 then state.power / need else 1)
		end
	end
	for _, gate in gates do
		local all, first = true, gate.sockets[1].lit == nil
		for _, socket in gate.sockets do
			local lit = seals[socket.species] == true
			all = all and lit
			if socket.lit ~= lit then
				paint(socket, lit, gate.lit)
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

-- Every frame would be wasted on it from far away, so it only stirs while the player can see it.
local statuesAt = 0
Clock.each(function(dt)
	statuesAt += dt
	if statuesAt >= 0.5 then
		statuesAt = 0
		-- five whole creatures no bigger than a hand: from afar they cost as much as a herd and cannot be made out
		local from, within = workspace.CurrentCamera.CFrame.Position, Tune.get("powerStatues")
		for _, gate in gates do
			local home = if (gate.cf.Position - from).Magnitude <= within then gate.puppet.model else nil
			for _, socket in gate.sockets do
				if socket.statue.model.Parent ~= home then
					socket.statue.model.Parent = home
				end
			end
		end
	end
	for _, exit in exits do
		if exit.veil.Parent and near(exit) then
			for i, sheet in exit.sheets do
				sheet.Transparency = 0.74 + 0.12 * math.sin(Clock.t * 1.7 + i * 1.3)
			end
		end
	end
	return nil
end)

function Gates.onOpen(listener: (string) -> ())
	table.insert(listeners, listener)
end

return Gates
