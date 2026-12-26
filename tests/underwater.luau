-- sh tests/underwater.sh
local Roblox = require("./roblox")
local arguments = require("./handed")(...)
for i = 1, #arguments, 2 do
	Roblox.source(arguments[i], arguments[i + 1])
end
local passed, failed = 0, 0
local function test(name: string, body: () -> ())
	local ok, problem = xpcall(body, debug.traceback)
	if ok then
		passed += 1
	else
		failed += 1
		print(`FAIL {name}: {problem}`)
	end
end
local function equal(actual: any, expected: any, label: string?)
	if actual ~= expected then
		error(`{label or "value"}: expected {expected}, got {actual}`, 2)
	end
end

local workspace, Vector3, CFrame = Roblox.workspace, Roblox.Vector3, Roblox.CFrame
local Layout = Roblox.require("shared/Layout")
local Tune = Roblox.require("shared/Tune")
local Clock = Roblox.require("client/fx/Clock")
local look = Roblox.require("client/fx/regions/Underwater")
local ground = Roblox.require("shared/regions/Underwater")

test("every piece the look names was modelled", function()
	local made = {}
	for _, s in Roblox.require("client/fx/meshes/UnderwaterScenery").segs do
		made[s[1]] = true
	end
	local function known(list: { string })
		for _, name in list do
			assert(made[name], `no model {name}`)
		end
	end
	equal(#look.steps, Layout.STEPS)
	for _, step in look.steps do
		known(step.tall)
		known(step.low)
		known(step.big)
	end
	known(look.cliffs)
	known(look.far)
	known(look.flat)
	known({ look.ledge, look.lamp, look.water.fish })
	for _, far in look.skyline do
		known({ far.seg })
	end
end)

test("no two steps share a tall or a big plant's first choice, or their ground", function()
	local seen = {}
	for k, step in look.steps do
		for _, name in { step.tall[1], step.big[1], tostring(ground.steps[k].R) .. tostring(ground.steps[k].G) } do
			assert(not seen[name], `{name} twice`)
			seen[name] = true
		end
	end
	equal(#ground.steps, Layout.STEPS)
end)

test("the gate has the parts Gates needs", function()
	local made = {}
	for _, s in Roblox.require(`client/fx/meshes/{look.gate.asset}`).segs do
		made[s[1]] = s
	end
	assert(made.doorL and made.doorR and made.socket and made.socketGlow, "missing part")
	equal(made.doorR[3], 13)
	equal(made.doorL[3], -13)
end)

local character = Roblox.new("Model")
character.Parent = workspace
Roblox.player.Character = character
local function walk(z: number)
	character.CFrame = CFrame.new(Vector3.new(0, 40, z))
	Roblox.run(3)
end
local function count(): (number, number, number)
	local folder = workspace:FindFirstChild("Water")
	local balls, beams, fish = 0, 0, 0
	for _, item in if folder then folder:GetDescendants() else {} do
		if item.ClassName == "Beam" then
			beams += 1
		elseif item.ClassName == "MeshPart" then
			fish += 1
		elseif item.Shape then
			balls += 1
		end
	end
	return balls, beams, fish
end

if Layout.REGIONS[4] == nil then
	test("closed: no water, no model loaded", function()
		Roblox.task.spawn(Roblox.require, "client/fx/Water")
		walk(-300)
		equal(workspace:FindFirstChild("Water"), nil)
		equal(Roblox.require("client/fx/Mesh").ready("UnderwaterScenery"), false)
		Roblox.forget("client/fx/Water")
	end)
	Layout.REGIONS[4] = { id = "Underwater", z = -Layout.PLAZA_RADIUS - 3 * Layout.REGION_LENGTH, y = 3 * Layout.REGION_RISE }
end

test("open: water inside the region only", function()
	Roblox.task.spawn(Roblox.require, "client/fx/Water")
	local from = Layout.region("Underwater").z
	walk(from + 60)
	equal(workspace:FindFirstChild("Water"), nil, "in front of it")
	walk(from - 200)
	local balls, beams, fish = count()
	equal(balls, Tune.get("waterBubbles"), "bubbles")
	equal(beams, Tune.get("waterRays"), "rays")
	equal(fish, Tune.get("waterSchools"), "schools")
	for z = from - 210, from - Layout.REGION_LENGTH + 5, -40 do
		walk(z)
		equal((count()), balls, "still there")
	end
	walk(from + 60)
	equal(workspace:FindFirstChild("Water"), nil, "behind it")
end)

test("nothing floats near the path or in a scene", function()
	local from = Layout.region("Underwater").z
	walk(from - 200)
	for _, item in workspace.Water:GetDescendants() do
		if item.ClassName == "Attachment" then
			assert(math.abs(item.Position.X) > 10, "a ray over the path")
		end
	end
	local Stage = Roblox.require("client/fx/Stage")
	Stage.active = true
	Roblox.run(0.2)
	equal(workspace:FindFirstChild("Water"), nil, "during a scene")
	Stage.active = false
	Roblox.run(0.2)
	assert(workspace:FindFirstChild("Water"), "back afterwards")
	Tune.set("waterBubbles", 8)
	Roblox.run(1)
	equal((count()), 8, "changed in the dev menu")
	equal(#Roblox.errors, 0, "errors")
end)

print(`{passed} passed, {failed} failed`)
if failed > 0 then
	error("failed")
end
