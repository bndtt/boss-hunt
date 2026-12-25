-- One clock for every effect, so a hit can freeze or slow the whole show at once.
local RunService = game:GetService("RunService")

local Clock = { t = 0, dt = 0, scale = 1 }
local frozenUntil = 0
local jobs: { [any]: (number) -> boolean? } = {}

RunService:BindToRenderStep("BossHuntClock", Enum.RenderPriority.Camera.Value - 2, function(dt)
	dt = math.min(dt, 0.05)
	Clock.dt = if os.clock() < frozenUntil then 0 else dt * Clock.scale
	Clock.t += Clock.dt
	for key, job in jobs do
		local ok, stop = pcall(job, Clock.dt)
		if not ok or stop then
			jobs[key] = nil
			if not ok then
				warn("[BossHunt fx]", stop)
			end
		end
	end
end)

-- Runs every frame until it returns true.
function Clock.each(job: (number) -> boolean?): () -> ()
	local key = {}
	jobs[key] = job
	return function()
		jobs[key] = nil
	end
end

function Clock.freeze(seconds: number)
	frozenUntil = math.max(frozenUntil, os.clock() + seconds / math.max(1, Clock.scale))
end

function Clock.wait(seconds: number)
	local goal = Clock.t + seconds
	while Clock.t < goal do
		RunService.RenderStepped:Wait()
	end
end

-- Calls step(0..1) each frame. Yields until finished.
function Clock.run(seconds: number, step: (number) -> ())
	local start = Clock.t
	repeat
		step(math.clamp((Clock.t - start) / seconds, 0, 1))
		RunService.RenderStepped:Wait()
	until Clock.t - start >= seconds
	step(1)
end

function Clock.go(seconds: number, step: (number) -> (), done: (() -> ())?)
	local start = Clock.t
	Clock.each(function()
		local a = math.clamp((Clock.t - start) / seconds, 0, 1)
		step(a)
		if a >= 1 then
			if done then
				done()
			end
			return true
		end
		return
	end)
end

function Clock.later(seconds: number, fn: () -> ())
	Clock.go(seconds, function() end, fn)
end

local Ease = {}
function Ease.out(a: number) return 1 - (1 - a) ^ 3 end
function Ease.out5(a: number) return 1 - (1 - a) ^ 5 end
function Ease.inn(a: number) return a ^ 3 end
function Ease.in5(a: number) return a ^ 5 end
function Ease.both(a: number) return if a < 0.5 then 4 * a ^ 3 else 1 - (-2 * a + 2) ^ 3 / 2 end
function Ease.back(a: number) return 1 + 2.7 * (a - 1) ^ 3 + 1.7 * (a - 1) ^ 2 end
function Ease.elastic(a: number) return if a <= 0 then 0 elseif a >= 1 then 1 else 2 ^ (-9 * a) * math.sin((a * 9 - 0.75) * 2.0944) + 1 end
function Ease.linear(a: number) return a end
Clock.Ease = Ease

return Clock
