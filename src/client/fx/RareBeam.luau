-- The pillar of light that shows where a rare creature stands, visible from anywhere on the road.
local Clock = require(script.Parent.Clock)
local Palette = require(script.Parent.Palette)
local Snd = require(script.Parent.Snd)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune"))
local Vfx = require(script.Parent.Vfx)

local RareBeam = {}
local V = Vector3.new

function RareBeam.show(position: Vector3, rarity: number): () -> ()
	-- a Normal rare is a giant one: gold says "special" where its own colour would not
	local color = if rarity >= 2 then Palette.of(rarity) else Color3.fromRGB(255, 200, 70)
	local foot = CFrame.new(position)
	local beam = Vfx.shape("beam", foot, 0.1, { color = color, trans = 0.5 })
	local core = Vfx.shape("beam", foot, 0.1, { color = Color3.new(1, 1, 1), trans = 0.5 })
	local circle = Vfx.shape("circle", foot + V(0, 0.4, 0), 0.1, { color = color, trans = 0.1 })
	local motes, stopMotes = Vfx.stream(foot + V(0, 4, 0), "mote", 22, color, 1.4, V(16, 8, 16))
	for _, p in { beam, core, circle, motes } do
		p.Parent = Vfx.lasting
	end
	Vfx.ring(foot + V(0, 0.5, 0), 2, 34, 0.9, color, "ringFat", 1)
	Snd.at("rare_spawn", "rush", 0.8, 0.5, 1.4)
	local alive, born = true, Clock.t
	Clock.each(function()
		if not alive then
			return true
		end
		local age = Clock.t - born
		local grow = Clock.Ease.out5(math.min(1, age / 0.7))
		local w = Tune.get("rareBeamWidth") * (1 + 0.12 * math.sin(age * 3)) * grow
		Vfx.set(beam, foot, V(w, 190, w), 0.62)
		Vfx.set(core, foot, V(w * 0.35, 190, w * 0.35), 0.35)
		Vfx.set(circle, foot * CFrame.new(0, 0.4, 0) * CFrame.Angles(0, age * 0.8, 0), 9 * grow, 0.1)
		return
	end)
	return function()
		if not alive then
			return
		end
		alive = false
		stopMotes()
		for _, p in { beam, core, circle, motes } do
			p:Destroy()
		end
	end
end

return RareBeam
