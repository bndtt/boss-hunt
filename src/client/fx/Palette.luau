local Palette = {}
Palette.rarity = {
	Color3.fromRGB(214, 224, 240), Color3.fromRGB(72, 232, 118), Color3.fromRGB(58, 150, 255), Color3.fromRGB(178, 78, 255),
	Color3.fromRGB(255, 142, 14), Color3.fromRGB(255, 40, 84), Color3.fromRGB(150, 250, 255),
}
Palette.names = { "NORMAL", "UNCOMMON", "RARE", "EPIC", "LEGENDARY", "MYTHICAL", "CELESTIAL" }
Palette.sizes = { "", "BIG", "GIANT", "COLOSSAL" }
Palette.scale = { 1, 1.6, 2.6, 4 }

local SHIFT = { Color3.fromRGB(120, 245, 255), Color3.fromRGB(255, 255, 255), Color3.fromRGB(255, 150, 235) }
function Palette.of(rarity: number, t: number?): Color3
	if rarity < 7 then
		return Palette.rarity[rarity]
	end
	local x = ((t or os.clock()) * 1.4) % 3
	local i = math.floor(x)
	return SHIFT[i + 1]:Lerp(SHIFT[(i + 1) % 3 + 1], x - i)
end
-- Which shell each creature's soul is sealed in. Bosses must not share theirs (wiki: boss-hunt-souls).
Palette.soul = {
	JellySpirit = { asset = "Soul", scale = 1 },
	MoonWolf = { asset = "SoulMoon", scale = 1 },
	WildBoar = { asset = "SoulAcorn", scale = 0.95 },
	BambooBear = { asset = "SoulBamboo", scale = 0.95 },
	JadeGolem = { asset = "SoulStar", scale = 0.95 },
	BullDemon = { asset = "SoulHeart", scale = 0.95 },
	ForestKing = { asset = "SoulLotus", scale = 0.92 },
	FireLizard = { asset = "SoulEmber", scale = 0.95 },
	LavaHound = { asset = "SoulEmber", scale = 0.95 },
	MagmaTurtle = { asset = "SoulObsidian", scale = 1 },
	ObsidianKnight = { asset = "SoulObsidian", scale = 1 },
	VolcanoDragon = { asset = "SoulFangs", scale = 0.8 },
	Scarab = { asset = "SoulSun", scale = 0.95 },
	Cobra = { asset = "SoulSun", scale = 0.95 },
	Scorpion = { asset = "SoulJar", scale = 1 },
	JackalGuard = { asset = "SoulJar", scale = 1 },
	StoneSphinx = { asset = "SoulJar", scale = 1 },
	SandColossus = { asset = "SoulPyramid", scale = 0.85 },
	PearlCrab = { asset = "SoulClam", scale = 0.95, sway = true },
	SeaHorse = { asset = "SoulClam", scale = 0.95, sway = true },
	LanternFish = { asset = "SoulLantern", scale = 0.85, sway = true },
	SharkGuard = { asset = "SoulLantern", scale = 0.85, sway = true },
	TideKraken = { asset = "SoulLantern", scale = 0.85, sway = true },
	SeaDragonKing = { asset = "SoulClaw", scale = 0.78, sway = true },
	CloudRam = { asset = "SoulGourd", scale = 0.85 },
	JadeRabbit = { asset = "SoulGourd", scale = 0.85 },
	StormCrane = { asset = "SoulGourd", scale = 0.85 },
	LionDog = { asset = "SoulPagoda", scale = 0.85 },
	HeavenGuard = { asset = "SoulPagoda", scale = 0.85 },
	StarEmperor = { asset = "SoulAstrolabe", scale = 0.72, sway = true },
	CandleImp = { asset = "SoulBoneLamp", scale = 0.8, sway = true },
	GraveToad = { asset = "SoulBoneLamp", scale = 0.8, sway = true },
	Ferryman = { asset = "SoulBoneLamp", scale = 0.8, sway = true },
	SkullSpider = { asset = "SoulBoneLamp", scale = 0.8, sway = true },
	SoulWarden = { asset = "SoulBoneLamp", scale = 0.8, sway = true },
	SoulJudge = { asset = "SoulVerdict", scale = 0.72, sway = true },
	PlanetSnail = { asset = "SoulPlanet", scale = 0.8, sway = true },
	MoonMoth = { asset = "SoulPlanet", scale = 0.8, sway = true },
	StarStag = { asset = "SoulPlanet", scale = 0.8, sway = true },
	EclipseKeeper = { asset = "SoulPlanet", scale = 0.8, sway = true },
	NovaSamurai = { asset = "SoulPlanet", scale = 0.8, sway = true },
	StarWhale = { asset = "SoulEclipse", scale = 0.72, sway = true },
	SnowMonkey = { asset = "SoulSnowGlobe", scale = 0.82, sway = true },
	TuskSeal = { asset = "SoulSnowGlobe", scale = 0.82, sway = true },
	FrostOwl = { asset = "SoulSnowGlobe", scale = 0.82, sway = true },
	LanternYeti = { asset = "SoulSnowGlobe", scale = 0.82, sway = true },
	SnowMaiden = { asset = "SoulSnowGlobe", scale = 0.82, sway = true },
	GlacierMammoth = { asset = "SoulIceHeart", scale = 0.7, sway = true },
	UmbrellaImp = { asset = "SoulTemari", scale = 0.82, sway = true },
	DrumTanuki = { asset = "SoulTemari", scale = 0.82, sway = true },
	KoiKite = { asset = "SoulTemari", scale = 0.82, sway = true },
	MaskDancer = { asset = "SoulTemari", scale = 0.82, sway = true },
	FireworkOni = { asset = "SoulTemari", scale = 0.82, sway = true },
	FortuneCat = { asset = "SoulFortune", scale = 0.72, sway = true },
	TeaPage = { asset = "SoulWindup", scale = 0.8, sway = true },
	WoodenOx = { asset = "SoulWindup", scale = 0.8, sway = true },
	CogPeacock = { asset = "SoulWindup", scale = 0.8, sway = true },
	StringRonin = { asset = "SoulWindup", scale = 0.8, sway = true },
	HourGolem = { asset = "SoulWindup", scale = 0.8, sway = true },
	ClockworkEmpress = { asset = "SoulEmpress", scale = 0.72, sway = true },
	NineTails = { asset = "SoulFox", scale = 0.8, sway = true },
	ThunderGod = { asset = "SoulThunder", scale = 0.82, sway = true },
	Phoenix = { asset = "SoulPhoenix", scale = 0.8, sway = true },
	Blot = { asset = "SoulInkdrop", scale = 0.8, sway = true },
	PaperTiger = { asset = "SoulInkdrop", scale = 0.8, sway = true },
	StampLion = { asset = "SoulInkdrop", scale = 0.8, sway = true },
	ScrollSerpent = { asset = "SoulInkdrop", scale = 0.8, sway = true },
	MountainElder = { asset = "SoulInkdrop", scale = 0.8, sway = true },
	InkQilin = { asset = "SoulQilin", scale = 0.72, sway = true },
	DewLadybug = { asset = "SoulBud", scale = 0.8, sway = true },
	ToadCaterpillar = { asset = "SoulBud", scale = 0.8, sway = true },
	ThornBee = { asset = "SoulBud", scale = 0.8, sway = true },
	PeonySnapper = { asset = "SoulBud", scale = 0.8, sway = true },
	OrchidMantis = { asset = "SoulBud", scale = 0.8, sway = true },
	ScarecrowKing = { asset = "SoulPumpkin", scale = 0.72, sway = true },
	BottleImp = { asset = "SoulFloat", scale = 0.8, sway = true },
	CaptainGull = { asset = "SoulFloat", scale = 0.8, sway = true },
	ThunderRay = { asset = "SoulFloat", scale = 0.8, sway = true },
	HollowDiver = { asset = "SoulFloat", scale = 0.8, sway = true },
	LighthouseCrab = { asset = "SoulFloat", scale = 0.8, sway = true },
	DrownedJunk = { asset = "SoulBell", scale = 0.72, sway = true },
} :: { [string]: { asset: string, scale: number, sway: boolean? } }
return Palette
