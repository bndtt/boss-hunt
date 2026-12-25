--!strict
-- The latest State from the server. A partial one only carries what changed; in a full one, a missing field is nil.
local Store = {}

local state: any = nil
local listeners: { (any) -> () } = {}

function Store.get(): any
	return state
end

function Store.set(nextState: any)
	if type(nextState) ~= "table" then
		return
	end
	if nextState.partial then
		if not state then
			return
		end
		-- a new table: a listener may still hold the one before
		local merged = table.clone(state)
		for key, value in nextState do
			merged[key] = value
		end
		merged.partial = nil
		nextState = merged
	end
	state = nextState
	for _, listener in listeners do
		task.spawn(listener, nextState)
	end
end

function Store.changed(listener: (any) -> ())
	table.insert(listeners, listener)
end

return Store
