--!strict
-- The latest State from the server.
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
	state = nextState
	for _, listener in listeners do
		task.spawn(listener, nextState)
	end
end

function Store.changed(listener: (any) -> ())
	table.insert(listeners, listener)
end

return Store
