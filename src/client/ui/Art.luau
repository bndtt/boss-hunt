--!strict
-- The interface's pictures. They live in the code (art/*, made by assets/ui/build.py) and are unpacked once when first
-- shown, then baked: only a baked copy is free of the client's small budget for editable images.
local AssetService = game:GetService("AssetService")
local EncodingService = game:GetService("EncodingService")

local Art = {}

type Source = { w: number, h: number, slice: { number }?, data: string }
type Waiter = (Content) -> ()

local folder = script.Parent:WaitForChild("art")
local ready: { [string]: Content } = {}
local waiting: { [string]: { Waiter } } = {}

local function source(name: string): Source
	-- the attachments' pictures lie apart: they are unpacked when shown, never by preload
	local apart = script.Parent:FindFirstChild("attachart")
	local module = apart and apart:FindFirstChild(name) or folder:WaitForChild(name)
	return require(module :: ModuleScript) :: any
end

local function bake(name: string): Content
	local art = source(name)
	local packed = EncodingService:Base64Decode(buffer.fromstring(art.data))
	local size = Vector2.new(art.w, art.h)
	local image = AssetService:CreateEditableImage({ Size = size })
	image:WritePixelsBuffer(Vector2.zero, size, EncodingService:DecompressBuffer(packed, Enum.CompressionAlgorithm.Zstd))
	local result, content = AssetService:CreateDataModelContentAsync(Content.fromObject(image))
	image:Destroy()
	assert(result == Enum.CreateContentResult.Success, tostring(result))
	return content
end

local function whenReady(name: string, use: Waiter)
	if ready[name] then
		use(ready[name])
		return
	end
	local queue = waiting[name]
	if queue then
		table.insert(queue, use)
		return
	end
	waiting[name] = { use }
	task.spawn(function()
		local ok, content = pcall(bake, name)
		local list = waiting[name]
		waiting[name] = nil
		if not ok then
			warn(`[BossHunt] picture {name} failed: {content}`)
			return
		end
		ready[name] = content
		for _, waiter in list do
			waiter(content)
		end
	end)
end

-- Shows a picture in an ImageLabel, now or as soon as it is unpacked. The label may be given another one later.
function Art.set(label: ImageLabel, name: string, onShown: (() -> ())?)
	label:SetAttribute("Art", name)
	whenReady(name, function(content)
		if label:GetAttribute("Art") ~= name then
			return
		end
		local slice = source(name).slice
		if slice then
			label.ScaleType = Enum.ScaleType.Slice
			label.SliceCenter = Rect.new(slice[1], slice[2], slice[3], slice[4])
		end
		label.ImageContent = content
		if onShown then
			onShown()
		end
	end)
end

function Art.preload()
	for _, module in folder:GetChildren() do
		whenReady(module.Name, function() end)
	end
end

return Art
