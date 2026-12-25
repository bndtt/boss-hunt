--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Net = {}

local function child(parent: Instance, className: string, name: string): any
	local existing = parent:FindFirstChild(name)
	if existing then
		return existing
	end
	local created = Instance.new(className)
	created.Name = name
	created.Parent = parent
	return created
end

export type Remotes = {
	Hold: RemoteEvent,
	State: RemoteEvent,
	Rare: RemoteEvent,
	World: RemoteEvent,
	WorldStrike: RemoteFunction,
	Strike: RemoteFunction,
	Choose: RemoteFunction,
	Retire: RemoteFunction,
	Buy: RemoteFunction,
	Equip: RemoteFunction,
	Fit: RemoteFunction,
	GetState: RemoteFunction,
	Dev: RemoteFunction,
	Daily: RemoteFunction,
}

function Net.create(): Remotes
	local root = child(ReplicatedStorage, "Folder", "BossHunt")
	local folder = Instance.new("Folder")
	folder.Name = "Net"
	local remotes = {
		Hold = child(folder, "RemoteEvent", "Hold"),
		State = child(folder, "RemoteEvent", "State"),
		Rare = child(folder, "RemoteEvent", "Rare"),
		World = child(folder, "RemoteEvent", "World"),
		WorldStrike = child(folder, "RemoteFunction", "WorldStrike"),
		Strike = child(folder, "RemoteFunction", "Strike"),
		Choose = child(folder, "RemoteFunction", "Choose"),
		Retire = child(folder, "RemoteFunction", "Retire"),
		Buy = child(folder, "RemoteFunction", "Buy"),
		Equip = child(folder, "RemoteFunction", "Equip"),
		Fit = child(folder, "RemoteFunction", "Fit"),
		GetState = child(folder, "RemoteFunction", "GetState"),
		Dev = child(folder, "RemoteFunction", "Dev"),
		Daily = child(folder, "RemoteFunction", "Daily"),
	}
	-- parented last, so a client that finds Net also finds every remote in it
	folder.Parent = root
	return remotes
end

return Net
