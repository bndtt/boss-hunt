-- How long after a jump the server lets the player strike there:   python3 tools/check.py jump_reach --fresh
local RS = game:GetService("ReplicatedStorage").BossHunt
local N, Layout = RS.Net, require(RS.Shared.Layout)
local log = {}
local char = game.Players.LocalPlayer.Character
for i = 1, 4 do
	char:PivotTo(CFrame.new(Vector3.new(0, 6, 60)))
	task.wait(1)
	char:PivotTo(CFrame.new(Layout.herd("Forest", 4) + Vector3.new(0, 4, 0)))
	local t = os.clock()
	local answer
	repeat
		answer = select(2, N.Strike:InvokeServer("BambooBear", 0))
		if answer == "far" then task.wait(0.1) end
	until answer ~= "far" or os.clock() - t > 5
	log[#log + 1] = `jump {i}: accepted after {math.floor((os.clock() - t) * 1000)} ms, {typeof(answer) == "table" and "strike" or answer}`
	task.wait(1)
end
return table.concat(log, "\n")
