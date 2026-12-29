--!strict
local Format = {}

local SUFFIXES = { "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No", "Dc", "Ud", "Dd", "Td", "Qad", "Qid", "Sxd", "Spd", "Ocd", "Nod", "Vg", "Uvg", "Dvg", "Tvg", "Qavg", "Qivg", "Sxvg", "Spvg", "Ocvg", "Novg", "Tg", "Utg", "Dtg", "Ttg", "Qatg", "Qitg", "Sxtg", "Sptg" }

-- Rounds down, so a number on screen never promises more than the player has.
function Format.short(value: number): string
	local n = math.max(0, value)
	if n < 1000 then
		local tenths = math.floor(n * 10 + 1e-6) / 10
		if tenths < 100 and tenths % 1 ~= 0 then
			return string.format("%.1f", tenths)
		end
		return tostring(math.floor(n + 1e-6))
	end
	local tier = 0
	while n >= 1000 and tier < #SUFFIXES do
		n /= 1000
		tier += 1
	end
	if n < 100 then
		local tenths = math.floor(n * 10 + 1e-6) / 10
		if tenths % 1 ~= 0 then
			return string.format("%.1f%s", tenths, SUFFIXES[tier])
		end
	end
	return string.format("%d%s", math.floor(n + 1e-6), SUFFIXES[tier])
end

-- Every digit, grouped with commas.
function Format.exact(value: number): string
	local text = tostring(math.floor(value + 1e-6))
	local grouped = string.reverse((string.gsub(string.reverse(text), "(%d%d%d)", "%1,")))
	return (string.gsub(grouped, "^,", ""))
end

return Format
