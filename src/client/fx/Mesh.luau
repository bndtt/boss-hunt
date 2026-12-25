-- Turns the Blender mesh data in fx/meshes into MeshParts at runtime, so nothing has to be uploaded.
local AssetService = game:GetService("AssetService")
local EncodingService = game:GetService("EncodingService")

local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local folder = script.Parent:WaitForChild("meshes")
local Mesh = {}

export type Piece = { seg: string, mat: string, center: Vector3, size: Vector3, part: MeshPart }
export type Asset = { segs: { [string]: { parent: string | false, pivot: Vector3 } }, order: { string }, pieces: { Piece } }

local function fill(em: EditableMesh, buf: buffer)
	local nv, nf, np = buffer.readu16(buf, 0), buffer.readu16(buf, 2), buffer.readu16(buf, 4)
	local at = 6
	local colors = table.create(np)
	for i = 1, np do
		colors[i] = em:AddColor(Color3.fromRGB(buffer.readu8(buf, at), buffer.readu8(buf, at + 1), buffer.readu8(buf, at + 2)), 1)
		at += 3
	end
	local verts = table.create(nv)
	for i = 1, nv do
		verts[i] = em:AddVertex(Vector3.new(buffer.readi16(buf, at), buffer.readi16(buf, at + 2), buffer.readi16(buf, at + 4)) / 32000)
		at += 6
	end
	local ca = at + nf * 6
	for _ = 1, nf do
		local a, b, c = buffer.readu16(buf, at) + 1, buffer.readu16(buf, at + 2) + 1, buffer.readu16(buf, at + 4) + 1
		local ok, face = pcall(em.AddTriangle, em, verts[a], verts[b], verts[c])
		if ok and face then
			em:SetFaceColors(face, { colors[buffer.readu8(buf, ca) + 1], colors[buffer.readu8(buf, ca + 1) + 1], colors[buffer.readu8(buf, ca + 2) + 1] })
		end
		at += 6
		ca += 3
	end
end

local function make(data: string): MeshPart
	local buf = EncodingService:Base64Decode(buffer.fromstring(data))
	local em = AssetService:CreateEditableMesh()
	assert(em, "no memory for an editable mesh")
	-- freed on failure too, or every failed try would leave less memory for the next
	local ok, result = pcall(function()
		fill(em, buf)
		local state, content = AssetService:CreateDataModelContentAsync(Content.fromObject(em))
		assert(state == Enum.CreateContentResult.Success, tostring(state))
		return content
	end)
	em:Destroy()
	if not ok then
		error(result, 0)
	end
	return AssetService:CreateMeshPartAsync(result, { CollisionFidelity = Enum.CollisionFidelity.Box })
end

-- Phones only have memory for a few editable meshes at once: build one, bake it to fixed content, free it, then the next.
local building = false
local TRIES = 5
local function bake(data: string): MeshPart
	local problem: any
	for try = 1, TRIES do
		while building do
			task.wait()
		end
		building = true
		local ok, result = pcall(make, data)
		building = false
		if ok then
			return result
		end
		problem = result
		-- waits outside the lock, so other models can go ahead meanwhile
		if try < TRIES then
			task.wait(0.5 * try)
		end
	end
	error(problem, 0)
end

local LOOK = {
	m = function(p: MeshPart) p.Material = Enum.Material.SmoothPlastic end,
	c = function(p: MeshPart) p.Material = Enum.Material.SmoothPlastic; p.Reflectance = 0.12 end,
	t = function(p: MeshPart) p.Material = Enum.Material.SmoothPlastic; p.Transparency = 0.22; p.Reflectance = 0.06 end,
	g = function(p: MeshPart) p.Material = Enum.Material.Neon; p.CastShadow = false end,
}

local cache: { [string]: Asset } = {}
local loading: { [string]: { problem: any } } = {}

local function read(name: string): Asset
	local main = require(folder:WaitForChild(name)) :: any
	local asset: Asset = { segs = {}, order = {}, pieces = {} }
	for _, s in main.segs do
		asset.segs[s[1]] = { parent = s[2], pivot = Vector3.new(s[3], s[4], s[5]) }
		table.insert(asset.order, s[1])
	end
	for i = 1, main.parts do
		local file = if i == 1 then main else require(folder:WaitForChild(name .. "_" .. i)) :: any
		for _, m in file.meshes do
			-- The text is megabytes for the whole game and never needed again. The part stays with it, so that a load
			-- that fails halfway can be tried again.
			local part = m.part or bake(m[9])
			m.part, m[9] = part, nil
			part.Name = m[1]
			part.Anchored, part.CanCollide, part.CanTouch, part.CanQuery = true, false, false, false
			part.Color = Color3.new(1, 1, 1)
			LOOK[m[2]](part)
			table.insert(asset.pieces, { seg = m[1], mat = m[2], center = Vector3.new(m[3], m[4], m[5]), size = Vector3.new(m[6], m[7], m[8]), part = part })
		end
	end
	return asset
end

function Mesh.ready(name: string): boolean
	return cache[name] ~= nil
end

function Mesh.get(name: string): Asset
	if cache[name] then
		return cache[name]
	end
	local job = loading[name]
	if not job then
		job = { problem = nil }
		loading[name] = job
		-- Its own thread: a show that is cut off while it waits here must not take the loader down with it.
		task.spawn(function()
			local ok, result = pcall(read, name)
			if ok then
				cache[name] = result
			else
				job.problem = result
			end
			loading[name] = nil
		end)
	end
	while loading[name] == job do
		task.wait()
	end
	if not cache[name] then
		error(`mesh {name}: {job.problem}`)
	end
	return cache[name]
end

-- A posable copy of an asset. `pose` maps a segment to a CFrame applied around that segment's pivot.
local Puppet = {}
Puppet.__index = Puppet

function Mesh.puppet(name: string, parent: Instance?)
	local asset = Mesh.get(name)
	local model = Instance.new("Model")
	model.Name = name
	local parts, base = {}, {}
	for i, piece in asset.pieces do
		local p = piece.part:Clone()
		p.Size = piece.size
		p.Parent = model
		parts[i] = p
		base[i] = p.Transparency
	end
	model.Parent = parent or workspace
	return setmetatable({ asset = asset, model = model, parts = parts, base = base, cf = CFrame.identity, scale = 1, stretch = Vector3.one, pose = {}, shown = nil, frames = {}, cfs = table.create(#parts) }, Puppet)
end

-- What never changes between frames: each segment's step from its parent's pivot, each part's from its segment's pivot.
type Plan = { names: { string }, parents: { number }, steps: { Vector3 }, segs: { number }, offsets: { Vector3 } }
local plans: { [Asset]: Plan } = {}
local function planOf(asset: Asset): Plan
	local plan = plans[asset]
	if not plan then
		plan = { names = asset.order, parents = {}, steps = {}, segs = {}, offsets = {} }
		local at: { [string]: number } = {}
		for i, name in asset.order do
			local s = asset.segs[name]
			at[name] = i
			plan.parents[i] = if s.parent then at[s.parent] else 0
			plan.steps[i] = if s.parent then s.pivot - asset.segs[s.parent].pivot else s.pivot
		end
		for i, piece in asset.pieces do
			plan.segs[i] = at[piece.seg]
			plan.offsets[i] = piece.center - asset.segs[piece.seg].pivot
		end
		plans[asset] = plan
	end
	return plan
end

local function scaled(list: { Vector3 }, k: number): { CFrame }
	local out = table.create(#list)
	for i, v in list do
		out[i] = CFrame.new(v * k)
	end
	return out
end

function Puppet:place()
	local plan, k, pose = planOf(self.asset), self.scale, self.pose
	if self.placedAt ~= k then
		self.steps, self.offsets, self.placedAt = scaled(plan.steps, k), scaled(plan.offsets, k), k
	end
	local frames, cfs, steps, offsets, parents, segs = self.frames, self.cfs, self.steps, self.offsets, plan.parents, plan.segs
	for i, name in plan.names do
		local up = parents[i]
		local frame = (if up == 0 then self.cf else frames[up]) * steps[i]
		local turn = pose[name]
		if turn then
			local slide = turn.Position
			frame *= if k == 1 or slide == Vector3.zero then turn else turn + slide * (k - 1)
		end
		frames[i] = frame
	end
	for i, offset in offsets do
		cfs[i] = frames[segs[i]] * offset
	end
	workspace:BulkMoveTo(self.parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
end

function Puppet:apply()
	local asset, k, stretch = self.asset, self.scale, self.stretch
	if stretch == Vector3.one then
		if self.sized ~= k or self.stretched then
			for i, piece in asset.pieces do
				self.parts[i].Size = (piece.size * k):Max(Vector3.one * 0.002)
			end
			self.sized, self.stretched = k, nil
		end
		self:place()
		return
	end
	local world: { [string]: CFrame } = {}
	for _, name in asset.order do
		local s = asset.segs[name]
		local up = if s.parent then world[s.parent] else CFrame.identity
		local pose = self.pose[name]
		world[name] = if pose then up * CFrame.new(s.pivot) * pose * CFrame.new(-s.pivot) else up
	end
	local cfs, size, last = self.cfs, k * stretch, self.stretched
	-- resizing is the dearest thing to do to a part, so a change nobody would see waits
	local resize = self.sized ~= k or not last or (stretch - last).Magnitude >= Tune.get("powerSquash")
	for i, piece in asset.pieces do
		local l = world[piece.seg] * CFrame.new(piece.center)
		cfs[i] = self.cf * (l.Rotation + l.Position * size)
		if resize then
			-- Stretch is given in the model's axes; map it onto the part's own axes so a turned limb squashes the right way.
			local rx, ry, rz = l.RightVector, l.UpVector, l.LookVector
			local s = Vector3.new((rx * stretch).Magnitude, (ry * stretch).Magnitude, (rz * stretch).Magnitude)
			self.parts[i].Size = (piece.size * k * s):Max(Vector3.one * 0.002)
		end
	end
	if resize then
		self.sized, self.stretched = k, stretch
	end
	workspace:BulkMoveTo(self.parts, cfs, Enum.BulkMoveMode.FireCFrameChanged)
end

function Puppet:fade(t: number)
	for i, p in self.parts do
		p.Transparency = self.base[i] + (1 - self.base[i]) * t
	end
end

-- Draws the whole puppet as one flat colour of light (spirits, silhouettes). nil restores the painted look.
function Puppet:light(color: Color3?, material: Enum.Material?)
	for i, p in self.parts do
		if color then
			p.Material = material or Enum.Material.Neon
			p.Color = color
		else
			p.Material = self.asset.pieces[i].part.Material
			p.Color = Color3.new(1, 1, 1)
		end
	end
end

function Puppet:tint(color: Color3, amount: number, glow: Color3?)
	for i, p in self.parts do
		p.Color = if self.asset.pieces[i].mat == "g" then glow or Color3.new(1, 1, 1) else Color3.new(1, 1, 1):Lerp(color, amount)
	end
end

function Puppet:destroy()
	self.dead = true
	self.model:Destroy()
end

function Mesh.piece(assetName: string, seg: string): MeshPart
	for _, piece in Mesh.get(assetName).pieces do
		if piece.seg == seg then
			local p = piece.part:Clone()
			p:SetAttribute("Base", piece.size)
			p:SetAttribute("Center", piece.center)
			return p
		end
	end
	error(`no piece {seg} in {assetName}`)
end

function Mesh.preload(names: { string })
	for _, n in names do
		local ok, err = pcall(Mesh.get, n)
		if not ok then
			warn("[BossHunt]", err)
		end
		task.wait()
	end
end

return Mesh
