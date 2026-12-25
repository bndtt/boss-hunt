--!strict
-- Which Config numbers the dev menu may change, and how. Pure Luau: the server, the client and tests share it.
-- Rarity and size odds are deliberately not listed.
local DevSpecs = {}

export type Spec = {
	path: string,
	group: string,
	name: string,
	default: number,
	min: number,
	max: number,
	step: number,
}

local TIMING_ORDER = {
	"goodMin",
	"perfectMin",
	"perfectMax",
	"goodMax",
	"goodBonus",
	"perfectBonus",
	"tolerance",
	"strikeCooldown",
	"winCooldown",
	"slotBuyCooldown",
}

local TIMING_NAMES: { [string]: string } = {
	goodMin = "Good from (s)",
	perfectMin = "Perfect from (s)",
	perfectMax = "Perfect until (s)",
	goodMax = "Good until (s)",
	goodBonus = "Good bonus",
	perfectBonus = "Perfect bonus",
	tolerance = "Lag allowance (s)",
	strikeCooldown = "Between strikes (s)",
	winCooldown = "Between wins (s)",
	slotBuyCooldown = "Between slot buys (s)",
}

-- min, max, step
local TIMING_RANGES: { [string]: { number } } = {
	goodMin = { 0, 1, 0.01 },
	perfectMin = { 0, 1, 0.01 },
	perfectMax = { 0, 1, 0.01 },
	goodMax = { 0, 1, 0.01 },
	goodBonus = { 1, 3, 0.05 },
	perfectBonus = { 1, 5, 0.05 },
	tolerance = { 0, 1, 0.01 },
	strikeCooldown = { 0, 5, 0.05 },
	winCooldown = { 0, 10, 0.1 },
	slotBuyCooldown = { 0, 5, 0.05 },
}

-- values that must stay in this order
local CHAINS: { { strict: boolean, paths: { string } } } = {
	{ strict = false, paths = { "rare.minEvery", "rare.maxEvery" } },
	{
		strict = true,
		paths = { "timing.goodMin", "timing.perfectMin", "timing.perfectMax", "timing.goodMax" },
	},
}

local function whole(value: number): boolean
	return value % 1 == 0
end

-- rounded up to two significant digits
local function niceCeil(value: number): number
	if value <= 0 then
		return 1
	end
	local unit = 10 ^ (math.floor(math.log10(value)) - 1)
	return math.ceil(value / unit - 1e-9) * unit
end

-- the largest 1, 2 or 5 step that still gives the slider about 200 stops
local function niceStep(span: number): number
	local raw = span / 200
	if raw < 1 then
		return 1
	end
	local unit = 10 ^ math.floor(math.log10(raw))
	for _, multiple in { 5, 2 } do
		if multiple * unit <= raw then
			return multiple * unit
		end
	end
	return unit
end

function DevSpecs.list(cfg: any): { Spec }
	local specs: { Spec } = {}
	local function add(path: string, group: string, name: string, value: any, min: number, max: number, step: number)
		if type(value) ~= "number" then
			return
		end
		table.insert(specs, {
			path = path,
			group = group,
			name = name,
			default = value,
			min = math.min(min, value),
			max = math.max(max, value),
			step = step,
		})
	end
	-- an open-ended amount: up to five times what it is now, and never less room than `room`
	local function amount(path: string, group: string, name: string, value: any, min: number, room: number)
		if type(value) ~= "number" then
			return
		end
		local max = math.ceil(niceCeil(math.max(value * 5, room)))
		add(path, group, name, value, min, max, if whole(value) then niceStep(max) else 0.1)
	end

	for _, species in cfg.species or {} do
		local path = `species.{species.id}`
		amount(`{path}.hp`, "Creatures", `{species.name} health`, species.hp, 1, 100)
		amount(`{path}.absorb`, "Creatures", `{species.name} power`, species.absorb, 0, 20)
		amount(`{path}.gold`, "Creatures", `{species.name} gold`, species.gold, 0, 20)
	end

	for _, weapon in cfg.weapons or {} do
		local path = `weapons.{weapon.id}`
		if type(weapon.damage) == "number" then
			local max = niceCeil(math.max(weapon.damage * 4, 10))
			add(`{path}.damage`, "Weapons", `{weapon.name} damage`, weapon.damage, 0.1, max, 0.05)
		end
		amount(`{path}.price`, "Weapons", `{weapon.name} price`, weapon.price, 0, 1000)
	end

	for _, region in cfg.regions or {} do
		amount(`regions.{region.id}.power`, "Regions", `{region.id} opens at power`, region.power, 0, 1000)
	end

	local startSlots = if cfg.start then cfg.start.slots else 0
	for index, price in cfg.slotPrices or {} do
		amount(`slotPrices.{index}`, "Farm slots", `Slot {startSlots + index} price`, price, 0, 1000)
	end

	if cfg.attachments and cfg.attachments.on then
		for _, entry in cfg.attachments.list do
			local path = `attachments.list.{entry.id}`
			local fine = entry.value < 1
			add(`{path}.value`, "Attachments", `{entry.name} strength`, entry.value, 0, if fine then 2 else entry.value * 5, if fine then 0.05 else 1)
			add(`{path}.charge`, "Attachments", `{entry.name} wins to charge`, entry.charge, 1, 20, 1)
			amount(`{path}.price`, "Attachments", `{entry.name} price`, entry.price, 0, 1000)
		end
		local show = cfg.attachments.show
		add("attachments.show.size", "Attachments", "Picture size when one works", show.size, 40, 260, 5)
		add("attachments.show.seconds", "Attachments", "Picture stays for (s)", show.seconds, 0.4, 3, 0.1)
		add("attachments.show.secondWait", "Attachments", "Pause before the second hit (s)", show.secondWait, 0, 2, 0.05)
	end

	local rare = cfg.rare or {}
	local function seconds(key: string, name: string, min: number, room: number)
		local value = rare[key]
		if type(value) == "number" then
			local max = math.ceil(niceCeil(math.max(value * 5, room)))
			add(`rare.{key}`, "Rare spawns", name, value, min, max, if whole(value) then 1 else 0.1)
		end
	end
	seconds("minEvery", "Shortest wait (s)", 5, 300)
	seconds("maxEvery", "Longest wait (s)", 5, 300)
	seconds("life", "Stays for (s)", 5, 120)
	if type(rare.grace) == "number" then
		add("rare.grace", "Rare spawns", "Late hit grace (s)", rare.grace, 0, niceCeil(math.max(rare.grace * 4, 10)), 0.1)
	end

	local offline = cfg.offline or {}
	add("offline.rate", "Offline gold", "Share of the farm's gold", offline.rate, 0, 1, 0.05)
	add("offline.hours", "Offline gold", "Most hours paid", offline.hours, 0, 48, 1)
	add("offline.notice", "Offline gold", "Card after (s) away", offline.notice, 0, 600, 5)
	local daily = cfg.daily or {}
	if daily.on then
		add("daily.rewardSeconds", "Daily tasks", "Reward (s of farm gold)", daily.rewardSeconds, 0, 600, 5)
		add("daily.floorSeconds", "Daily tasks", "Least reward (s of best beaten)", daily.floorSeconds, 0, 600, 5)
		add("daily.goldSeconds", "Daily tasks", "Gold task takes (s)", daily.goldSeconds, 30, 1200, 10)
		add("daily.overkill", "Daily tasks", "Strong hit, times health", daily.overkill, 1.5, 10, 0.5)
	end
	local world = cfg.world or {}
	local points = world.points or {}
	local function giant(key: string, name: string, min: number, max: number, step: number)
		add(`world.{key}`, "World boss", name, world[key], min, max, step)
	end
	giant("every", "One arrives every (s)", 30, 1800, 10)
	giant("warn", "Bell rings before (s)", 0, 60, 1)
	giant("life", "Stays for (s)", 10, 300, 5)
	giant("grace", "Late hit grace (s)", 0, 10, 0.1)
	giant("hpPerPlayer", "Health per player", 1, 40, 1)
	add("world.points.tap", "World boss", "Points for a tap", points.tap, 0.5, 5, 0.5)
	add("world.points.good", "World boss", "Points for a good hit", points.good, 0.5, 5, 0.5)
	add("world.points.perfect", "World boss", "Points for a perfect hit", points.perfect, 0.5, 5, 0.5)
	giant("minStrikes", "Strikes that earn the soul", 1, 8, 1)
	giant("strikeEvery", "Between strikes (s)", 0.5, 10, 0.1)
	giant("reach", "Strike reach (studs)", 20, 300, 5)
	giant("worth", "Gold, times the best beaten", 0.5, 10, 0.5)
	giant("worthPower", "Power, times the best beaten", 0.5, 10, 0.5)
	giant("size", "Size, for looks", 1, #(cfg.sizes or {}), 1)

	local timing = cfg.timing or {}
	local keys = table.clone(TIMING_ORDER)
	local extra = {}
	for key in timing do
		if not table.find(TIMING_ORDER, key) then
			table.insert(extra, key)
		end
	end
	table.sort(extra)
	for _, key in extra do
		table.insert(keys, key)
	end
	for _, key in keys do
		local value = timing[key]
		if type(value) == "number" then
			local range = TIMING_RANGES[key] or { 0, niceCeil(math.max(math.abs(value) * 5, 1)), 0.01 }
			add(`timing.{key}`, "Timing", TIMING_NAMES[key] or key, value, range[1], range[2], range[3])
		end
	end

	return specs
end

function DevSpecs.index(specs: { Spec }): { [string]: Spec }
	local byPath: { [string]: Spec } = {}
	for _, spec in specs do
		byPath[spec.path] = spec
	end
	return byPath
end

-- Attribute names may not hold every character a path does.
function DevSpecs.attribute(path: string): string
	return (string.gsub(path, "%.", "_"))
end

-- The table and key a path ends at. Lists are walked by their entries' ids.
local function locate(cfg: any, path: string): (any, any)
	local parts = string.split(path, ".")
	local node = cfg
	for index = 1, #parts - 1 do
		local part = parts[index]
		local child = node[tonumber(part) or part]
		if child == nil then
			for _, entry in node do
				if type(entry) == "table" and entry.id == part then
					child = entry
					break
				end
			end
		end
		if type(child) ~= "table" then
			return nil, nil
		end
		node = child
	end
	local key = parts[#parts]
	return node, tonumber(key) or key
end

function DevSpecs.read(cfg: any, path: string): number?
	local node, key = locate(cfg, path)
	return if node then node[key] else nil
end

-- No checks: for values the server has already accepted.
function DevSpecs.write(cfg: any, path: string, value: number)
	local node, key = locate(cfg, path)
	if node then
		node[key] = value
	end
end

local function inOrder(cfg: any, path: string, value: number): boolean
	for _, chain in CHAINS do
		local at = table.find(chain.paths, path)
		if at then
			local below = chain.paths[at - 1]
			local low = if below then DevSpecs.read(cfg, below) else nil
			if low and (value < low or (chain.strict and value == low)) then
				return false
			end
			local above = chain.paths[at + 1]
			local high = if above then DevSpecs.read(cfg, above) else nil
			if high and (value > high or (chain.strict and value == high)) then
				return false
			end
		end
	end
	return true
end

-- A number that was typed or sent: inside the range, and whole where the steps are whole. nil when not a real number.
function DevSpecs.typed(spec: any, value: any): number?
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge then
		return nil
	end
	local number = math.clamp(value, spec.min, spec.max)
	if whole(spec.step) then
		number = math.clamp(math.floor(number + 0.5), spec.min, spec.max)
	end
	return number
end

-- A number from a slider: on the step grid, or exactly the default when that is the nearest stop.
function DevSpecs.snap(spec: any, value: number): number
	if math.abs(value - spec.default) <= spec.step / 2 then
		return spec.default
	end
	local stepped = math.floor(value / spec.step + 0.5) * spec.step
	-- drops float noise such as 0.6000000000000001
	stepped = math.floor(stepped * 10000 + 0.5) / 10000
	return math.clamp(stepped, spec.min, spec.max)
end

function DevSpecs.format(value: number): string
	local text = string.format("%.4f", value)
	text = string.gsub(text, "0+$", "")
	text = string.gsub(text, "%.$", "")
	return if text == "-0" then "0" else text
end

-- value nil puts the default back. Returns (ok, reason, the value written).
function DevSpecs.apply(cfg: any, byPath: { [string]: Spec }, path: any, value: any): (boolean, string?, number?)
	local spec = if type(path) == "string" then byPath[path] else nil
	if not spec then
		return false, "bad", nil
	end
	local number = if value == nil then spec.default else DevSpecs.typed(spec, value)
	if not number then
		return false, "bad", nil
	end
	if not inOrder(cfg, spec.path, number) then
		return false, "range", nil
	end
	DevSpecs.write(cfg, spec.path, number)
	return true, nil, number
end

-- The line the save button prints, for an agent to read out of the log.
function DevSpecs.line(changes: { { key: string, value: number } }): string
	if #changes == 0 then
		return "[BossHunt tune] nothing changed"
	end
	local parts = {}
	for _, change in changes do
		table.insert(parts, `{change.key}={DevSpecs.format(change.value)}`)
	end
	return `[BossHunt tune] {table.concat(parts, ", ")}`
end

return DevSpecs
