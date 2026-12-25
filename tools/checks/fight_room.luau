-- Every creature, size, weapon and direction, on every step and in the arena: do both ends of the fight stand on the
-- creature's own level, away from cliffs? Counts the same thing without Layout.fightFacing for comparison.
--use Layout = src/shared/Layout.luau
local BODY = { JellySpirit = { 5.9, 2.4 }, WildBoar = { 7.4, 2.9 }, MoonWolf = { 8.8, 3.4 }, BambooBear = { 12.3, 4 }, JadeGolem = { 14.4, 5.2 } }
local STEP = { "JellySpirit", "WildBoar", "MoonWolf", "BambooBear", "JadeGolem" }
local function room(weapon, h, r) -- as Strikes.room
	if weapon == "bounce" then return r + 17, 0
	elseif weapon == "JadeSaber" then return r + 13, r + 11
	elseif weapon == "SunSpear" then return r + math.max(20, h * 0.9), 0
	elseif weapon == "JinguBang" then return r + math.max(16, h * 0.55), 0 end
	return r + 12, 0
end
local total, before, after, turned, worst = 0, 0, 0, 0, ""
local function level(p, y) return math.abs(Layout.ground(p) - y) < 0.01 and math.abs(p.X) < 90 end
local function try(name, at, h, r)
	for _, weapon in { "JadeSaber", "SunSpear", "ThunderHammer", "JinguBang", "bounce" } do
		local ahead, behind = room(weapon, h, r)
		for turn = 0, 330, 30 do
			local f = CFrame.Angles(0, math.rad(turn), 0).LookVector
			total += 1
			if not (level(at + f * ahead, at.Y) and level(at - f * behind, at.Y)) then before += 1 end
			local g = Layout.fightFacing(at, f, ahead, behind, math.max(26, h * 1.35) * 0.8)
			if g:Dot(f) < 0.99 then turned += 1 end
			if not (level(at + g * ahead, at.Y) and level(at - g * behind, at.Y)) then
				after += 1
				worst = `{name} {weapon} at {at} facing {f} -> {g} ahead {ahead}`
			end
		end
	end
end
for k, id in STEP do
	local centre, half = Layout.herd("Forest", k)
	for sx = -1, 1, 0.5 do for sz = -1, 1, 0.5 do
		try(id, centre + Vector3.new(half.X * sx, 0, half.Z * sz), BODY[id][1], BODY[id][2])
		for _, big in { 1.6, 2.6, 4 } do -- a rare spawn stands a little further in
			try(id .. big, centre + Vector3.new(half.X * 0.8 * sx, 0, half.Z * 0.6 * sz), BODY[id][1] * big, BODY[id][2] * big)
		end
	end end
end
try("ForestKing", Layout.boss("Forest").Position, 46, 9)
local steps = {}
for k = 1, 5 do local at = Layout.step("Forest", k); steps[k] = `{Layout.ground(at)}={at.Y}` end
return `{total} fights: {before} off level before, {after} after, {turned} turned. {worst}\nground at steps {table.concat(steps, " ")}, arena {Layout.ground(Layout.arena("Forest"))}={Layout.arena("Forest").Y}, plaza {Layout.ground(Vector3.zero)}`
