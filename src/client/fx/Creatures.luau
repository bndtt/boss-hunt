-- The creatures: posed from code, so there is no animation upload.
local Clock = require(script.Parent.Clock)
local Detail = require(script.Parent.Detail)
local Mesh = require(script.Parent.Mesh)
local Palette = require(script.Parent.Palette)
local Soles = require(script.Parent.Soles) :: { [string]: { [string]: { { number } } } }
local Vfx = require(script.Parent.Vfx)
local Tune = require(game:GetService("ReplicatedStorage"):WaitForChild("BossHunt"):WaitForChild("Shared"):WaitForChild("Tune")) :: any

local Creatures = {}
-- long = nose to tail, span = middle to wing tip, where that is much more than the radius says
local INFO: { [string]: { height: number, radius: number, burst: Color3, base: number?, long: number?, span: number? } } = {
	JellySpirit = { height = 5.9, radius = 2.4, burst = Color3.fromRGB(90, 240, 230) },
	WildBoar = { height = 8.8, radius = 3.4, base = 0.84, burst = Color3.fromRGB(255, 150, 80) },
	BambooBear = { height = 14.3, radius = 4.6, base = 0.86, burst = Color3.fromRGB(170, 235, 110) },
	MoonWolf = { height = 8.8, radius = 3.4, burst = Color3.fromRGB(130, 160, 255) },
	JadeGolem = { height = 14.4, radius = 5.2, burst = Color3.fromRGB(110, 255, 184) },
	BullDemon = { height = 19, radius = 5, burst = Color3.fromRGB(255, 96, 50) },
	ForestKing = { height = 46, radius = 9, burst = Color3.fromRGB(150, 255, 110) },
	Scarab = { height = 7.7, radius = 3.6, burst = Color3.fromRGB(80, 140, 255) },
	Scorpion = { height = 9.6, radius = 4.6, long = 14, burst = Color3.fromRGB(255, 140, 80) },
	Cobra = { height = 12.2, radius = 3.8, burst = Color3.fromRGB(80, 235, 210) },
	JackalGuard = { height = 14.6, radius = 4, burst = Color3.fromRGB(130, 120, 255) },
	StoneSphinx = { height = 14.4, radius = 6, base = 1.1, burst = Color3.fromRGB(255, 220, 140) },
	FireLizard = { height = 8, radius = 3.8, long = 15, burst = Color3.fromRGB(255, 120, 50) },
	MagmaTurtle = { height = 9.4, radius = 6, long = 16, burst = Color3.fromRGB(255, 170, 60) },
	LavaHound = { height = 11, radius = 4, long = 15, burst = Color3.fromRGB(255, 110, 40) },
	ObsidianKnight = { height = 17.6, radius = 4.4, burst = Color3.fromRGB(150, 110, 255) },
	VolcanoDragon = { height = 57, radius = 15, span = 37, burst = Color3.fromRGB(255, 130, 40) },
	CloudRam = { height = 9, radius = 3.3, long = 11, burst = Color3.fromRGB(150, 170, 255) },
	JadeRabbit = { height = 11, radius = 3.4, span = 5.1, burst = Color3.fromRGB(110, 255, 190) },
	StormCrane = { height = 14.7, radius = 3.4, long = 14, span = 9.4, burst = Color3.fromRGB(255, 232, 90) },
	NineTails = { height = 62, radius = 11, span = 43, base = 1.2, burst = Color3.fromRGB(90, 200, 255) },
	ThunderGod = { height = 62, radius = 12, span = 28, base = 1.1, burst = Color3.fromRGB(255, 220, 70) },
	Phoenix = { height = 64, radius = 10, long = 34, span = 40, burst = Color3.fromRGB(255, 120, 40) },
	SandColossus = { height = 50, radius = 12, burst = Color3.fromRGB(255, 214, 130) },
	SharkGuard = { height = 16, radius = 4.6, long = 15, burst = Color3.fromRGB(110, 215, 255) },
	TideKraken = { height = 19.5, radius = 7, span = 9.5, burst = Color3.fromRGB(255, 120, 160) },
	SeaDragonKing = { height = 56, radius = 15, burst = Color3.fromRGB(90, 235, 255) },
	PearlCrab = { height = 8.9, radius = 4.8, burst = Color3.fromRGB(110, 245, 230) },
	LanternFish = { height = 11.7, radius = 4.2, long = 17, burst = Color3.fromRGB(255, 176, 70) },
	SeaHorse = { height = 14, radius = 4.4, span = 6.2, burst = Color3.fromRGB(125, 255, 224) },
	LionDog = { height = 16, radius = 5.2, long = 19, burst = Color3.fromRGB(255, 200, 90) },
	HeavenGuard = { height = 20, radius = 4.8, span = 8.7, burst = Color3.fromRGB(130, 215, 255) },
	StarEmperor = { height = 58, radius = 12, span = 15, burst = Color3.fromRGB(150, 130, 255) },
	CandleImp = { height = 9.4, radius = 3.4, span = 4.2, burst = Color3.fromRGB(90, 245, 225) },
	GraveToad = { height = 10, radius = 4.8, span = 6.8, burst = Color3.fromRGB(120, 235, 215) },
	Ferryman = { height = 14, radius = 4.4, long = 17, span = 6, burst = Color3.fromRGB(110, 200, 255) },
	SkullSpider = { height = 16.4, radius = 7, long = 21, span = 13, base = 0.92, burst = Color3.fromRGB(190, 110, 255) },
	SoulWarden = { height = 24.4, radius = 5, span = 7, burst = Color3.fromRGB(110, 250, 230) },
	SoulJudge = { height = 61, radius = 16, span = 21.5, burst = Color3.fromRGB(80, 245, 225) },
	PlanetSnail = { height = 8.5, radius = 4.6, long = 13, burst = Color3.fromRGB(255, 170, 110) },
	MoonMoth = { height = 12, radius = 4, span = 9, burst = Color3.fromRGB(255, 150, 200) },
	StarStag = { height = 21, radius = 4.6, long = 19, span = 7, base = 0.82, burst = Color3.fromRGB(150, 220, 255) },
	EclipseKeeper = { height = 19, radius = 5, span = 9.2, burst = Color3.fromRGB(255, 200, 90) },
	NovaSamurai = { height = 23.6, radius = 5.2, span = 8, burst = Color3.fromRGB(255, 130, 80) },
	StarWhale = { height = 61, radius = 16, long = 50, span = 45, burst = Color3.fromRGB(255, 130, 200) },
	SnowMonkey = { height = 9.6, radius = 3.4, span = 3.9, burst = Color3.fromRGB(150, 235, 255) },
	TuskSeal = { height = 10.6, radius = 4.6, long = 15, span = 6.4, burst = Color3.fromRGB(120, 190, 255) },
	FrostOwl = { height = 15.8, radius = 4.4, span = 5.5, burst = Color3.fromRGB(110, 220, 255) },
	LanternYeti = { height = 18, radius = 5.6, span = 7.5, burst = Color3.fromRGB(255, 200, 110) },
	SnowMaiden = { height = 21, radius = 4.6, span = 9.5, burst = Color3.fromRGB(190, 235, 255) },
	GlacierMammoth = { height = 63, radius = 17, long = 74, burst = Color3.fromRGB(110, 235, 255) },
	UmbrellaImp = { height = 11.7, radius = 3.5, span = 5.2, burst = Color3.fromRGB(190, 120, 255) },
	DrumTanuki = { height = 11.8, radius = 4.2, long = 12, burst = Color3.fromRGB(255, 170, 90) },
	KoiKite = { height = 13, radius = 5, long = 24, span = 7.4, burst = Color3.fromRGB(255, 110, 90) },
	MaskDancer = { height = 16.2, radius = 4.6, span = 8.2, burst = Color3.fromRGB(255, 110, 190) },
	FireworkOni = { height = 19.4, radius = 5.4, span = 6.6, burst = Color3.fromRGB(110, 255, 190) },
	FortuneCat = { height = 63, radius = 18, long = 55, span = 21.5, burst = Color3.fromRGB(255, 210, 90) },
	TeaPage = { height = 10.7, radius = 3, burst = Color3.fromRGB(255, 140, 110) },
	WoodenOx = { height = 12, radius = 4, long = 15.3, burst = Color3.fromRGB(255, 190, 110) },
	CogPeacock = { height = 15.6, radius = 4.4, span = 8.9, burst = Color3.fromRGB(80, 235, 210) },
	StringRonin = { height = 20, radius = 4.6, span = 7.8, burst = Color3.fromRGB(90, 240, 210) },
	HourGolem = { height = 22, radius = 6, span = 10, burst = Color3.fromRGB(255, 200, 90) },
	ClockworkEmpress = { height = 62, radius = 17, span = 22, burst = Color3.fromRGB(255, 140, 120) },
	Blot = { height = 9.4, radius = 3.4, span = 5, burst = Color3.fromRGB(150, 146, 170) },
	PaperTiger = { height = 11.4, radius = 3.6, long = 17, burst = Color3.fromRGB(255, 244, 224) },
	StampLion = { height = 13.6, radius = 4.4, burst = Color3.fromRGB(255, 86, 60) },
	ScrollSerpent = { height = 21, radius = 4.8, long = 12, burst = Color3.fromRGB(255, 236, 206) },
	MountainElder = { height = 24, radius = 7.4, span = 11, burst = Color3.fromRGB(190, 186, 200) },
	InkQilin = { height = 63, radius = 16, long = 57, burst = Color3.fromRGB(255, 70, 50) },
	DewLadybug = { height = 10, radius = 3.4, burst = Color3.fromRGB(110, 226, 255) },
	ToadCaterpillar = { height = 9.4, radius = 3.6, long = 18, burst = Color3.fromRGB(190, 240, 100) },
	ThornBee = { height = 14, radius = 4.2, long = 18, span = 6.7, burst = Color3.fromRGB(255, 200, 80) },
	PeonySnapper = { height = 18, radius = 5.4, span = 7.6, burst = Color3.fromRGB(255, 130, 180) },
	OrchidMantis = { height = 19, radius = 6, long = 19, span = 7.3, burst = Color3.fromRGB(255, 196, 226) },
	ScarecrowKing = { height = 60, radius = 15, long = 40, span = 27, burst = Color3.fromRGB(255, 206, 90) },
	BottleImp = { height = 12, radius = 3.2, span = 4.3, burst = Color3.fromRGB(120, 255, 210) },
	CaptainGull = { height = 14, radius = 3.6, long = 13, burst = Color3.fromRGB(230, 240, 255) },
	ThunderRay = { height = 11, radius = 5, long = 22, span = 10.2, burst = Color3.fromRGB(255, 220, 80) },
	HollowDiver = { height = 21, radius = 5, span = 8.6, burst = Color3.fromRGB(180, 250, 80) },
	LighthouseCrab = { height = 26, radius = 7, long = 26, span = 9.7, burst = Color3.fromRGB(255, 220, 110) },
	DrownedJunk = { height = 65, radius = 18, long = 55, span = 25.5, burst = Color3.fromRGB(180, 250, 80) },
	DangoTrio = { height = 11.6, radius = 2.2, burst = Color3.fromRGB(255, 160, 196) },
	BurntTaiyaki = { height = 11.4, radius = 3.4, long = 14.6, burst = Color3.fromRGB(255, 200, 90) },
	BobaTortoise = { height = 15.6, radius = 4.6, long = 13, burst = Color3.fromRGB(255, 190, 150) },
	CaneFlamingo = { height = 21, radius = 3.6, long = 15, burst = Color3.fromRGB(255, 130, 190) },
	CookieShogun = { height = 26, radius = 6.4, span = 9.8, burst = Color3.fromRGB(255, 196, 120) },
	BirthdayBehemoth = { height = 60, radius = 18, long = 40, span = 23, burst = Color3.fromRGB(255, 140, 190) },
	EggRaptor = { height = 11.6, radius = 2.8, long = 17, burst = Color3.fromRGB(255, 150, 100) },
	MossAnkylo = { height = 9.4, radius = 4.8, long = 21, span = 6.3, burst = Color3.fromRGB(190, 230, 90) },
	AmberPtero = { height = 12, radius = 4, long = 14.4, span = 13, burst = Color3.fromRGB(255, 190, 70) },
	BloomTops = { height = 17.4, radius = 5, long = 26.6, burst = Color3.fromRGB(255, 130, 180) },
	Cloudneck = { height = 27, radius = 5.2, long = 30, burst = Color3.fromRGB(170, 150, 255) },
	FossilTyrant = { height = 55, radius = 16, long = 70, burst = Color3.fromRGB(255, 176, 60) },
	LuckyToken = { height = 8.6, radius = 3.4, span = 5.1, burst = Color3.fromRGB(255, 214, 90) },
	BitHound = { height = 13.4, radius = 3, long = 17, burst = Color3.fromRGB(90, 210, 255) },
	PrizeCrane = { height = 21.6, radius = 3.6, long = 14, burst = Color3.fromRGB(255, 120, 190) },
	BassGorilla = { height = 19, radius = 6, long = 14, span = 7.8, burst = Color3.fromRGB(150, 120, 255) },
	VendingGolem = { height = 27, radius = 5.4, span = 8.7, base = 0.9, burst = Color3.fromRGB(150, 255, 110) },
	FinalBoss = { height = 60, radius = 16, long = 50, span = 25, burst = Color3.fromRGB(255, 90, 150) },
	BunnySlippers = { height = 8.4, radius = 3.4, long = 11, span = 4.6, burst = Color3.fromRGB(255, 176, 210) },
	OddSock = { height = 12.4, radius = 3.8, long = 13, burst = Color3.fromRGB(130, 240, 210) },
	SheetGhost = { height = 15, radius = 4.2, burst = Color3.fromRGB(225, 232, 255) },
	QuiltHippo = { height = 17.6, radius = 5, long = 22, burst = Color3.fromRGB(190, 170, 255) },
	TeddyKnight = { height = 23.6, radius = 5.4, span = 10, burst = Color3.fromRGB(255, 200, 130) },
	UnderBed = { height = 63, radius = 17, long = 58, span = 21, burst = Color3.fromRGB(120, 180, 255) },
	MaracaMeerkat = { height = 9.4, radius = 2.6, span = 3.7, burst = Color3.fromRGB(255, 120, 110) },
	SqueezeCroc = { height = 7, radius = 3.6, long = 29, span = 5.8, burst = Color3.fromRGB(120, 235, 150) },
	HarpGazelle = { height = 20.6, radius = 2.8, long = 13, burst = Color3.fromRGB(255, 224, 150) },
	TimpaniRhino = { height = 15.4, radius = 4.9, long = 24, burst = Color3.fromRGB(255, 160, 100) },
	CelloGiraffe = { height = 30.6, radius = 4.6, long = 20, burst = Color3.fromRGB(255, 170, 80) },
	GrandMaestro = { height = 61, radius = 16, long = 53, span = 20, burst = Color3.fromRGB(255, 206, 90) },
	TrickBucket = { height = 11, radius = 3.2, burst = Color3.fromRGB(255, 160, 60) },
	BroomBandit = { height = 14.6, radius = 3, long = 17, burst = Color3.fromRGB(170, 120, 255) },
	TwoPlyMummy = { height = 18.4, radius = 3.8, long = 11, burst = Color3.fromRGB(240, 236, 255) },
	RunawayCoach = { height = 18.6, radius = 5.6, long = 18, burst = Color3.fromRGB(255, 150, 60) },
	WillowWitch = { height = 27.6, radius = 5.4, span = 8.4, burst = Color3.fromRGB(170, 255, 90) },
	CrookedManor = { height = 63, radius = 17, long = 40, span = 20, burst = Color3.fromRGB(190, 120, 255) },
	RainyPig = { height = 8.4, radius = 3.2, long = 10.5, burst = Color3.fromRGB(255, 222, 120) },
	NestingPanda = { height = 12.5, radius = 4.1, burst = Color3.fromRGB(150, 200, 255) },
	ChinaBull = { height = 17.4, radius = 3.8, long = 17, span = 6.2, burst = Color3.fromRGB(255, 226, 130) },
	BlossomJar = { height = 27.6, radius = 6.8, span = 9.4, burst = Color3.fromRGB(255, 190, 220) },
	TeeterTower = { height = 28, radius = 4.6, span = 11.3, burst = Color3.fromRGB(255, 160, 130) },
	DragonTeapot = { height = 54, radius = 18, long = 72, span = 24, burst = Color3.fromRGB(120, 180, 255) },
	Geodehog = { height = 7.6, radius = 3.2, long = 10.5, burst = Color3.fromRGB(200, 120, 255) },
	MinecartMole = { height = 11.4, radius = 3.2, burst = Color3.fromRGB(255, 220, 100) },
	GlassBat = { height = 14.4, radius = 3, span = 11.1, burst = Color3.fromRGB(255, 110, 170) },
	DrillBeetle = { height = 13.8, radius = 5, long = 25, span = 7.7, burst = Color3.fromRGB(110, 255, 180) },
	OpalAxolotl = { height = 19.6, radius = 5.2, long = 37, span = 12.4, burst = Color3.fromRGB(255, 170, 215) },
	Motherlode = { height = 56, radius = 17, long = 80, span = 20, burst = Color3.fromRGB(230, 120, 255) },
	Chatterfrog = { height = 8, radius = 3.6, long = 12, span = 5.6, burst = Color3.fromRGB(180, 240, 100) },
	Chainipede = { height = 13.6, radius = 3.4, long = 27, span = 4.8, base = 0.9, burst = Color3.fromRGB(255, 200, 90) },
	HomeworkHawk = { height = 14.4, radius = 3, span = 12.6, burst = Color3.fromRGB(255, 90, 90) },
	Boxadillo = { height = 14.6, radius = 5.4, long = 28, span = 7, burst = Color3.fromRGB(240, 190, 120) },
	Flockephant = { height = 25, radius = 6.4, long = 34, span = 13.6, burst = Color3.fromRGB(130, 200, 255) },
	OnceDragon = { height = 61, radius = 20, long = 44, span = 38, burst = Color3.fromRGB(255, 120, 100) },
	Baggage = { height = 9.6, radius = 3.8, burst = Color3.fromRGB(255, 190, 110) },
	Punchpecker = { height = 13.4, radius = 2.8, span = 9.5, burst = Color3.fromRGB(255, 215, 90) },
	PorterCamel = { height = 19, radius = 3.4, long = 19, burst = Color3.fromRGB(255, 90, 110) },
	LevelCroc = { height = 18, radius = 5.4, long = 39, span = 8, burst = Color3.fromRGB(80, 220, 150) },
	RushHour = { height = 24, radius = 6.2, span = 8.8, burst = Color3.fromRGB(255, 220, 150) },
	IronHorse = { height = 60, radius = 16, long = 74, burst = Color3.fromRGB(255, 226, 170) },
	Tarsier = { height = 9.4, radius = 3, long = 9, burst = Color3.fromRGB(255, 200, 60) },
	Toucant = { height = 12, radius = 3.2, long = 19.6, burst = Color3.fromRGB(255, 140, 50) },
	Seedcopter = { height = 16, radius = 3.4, span = 9.6, burst = Color3.fromRGB(255, 120, 130) },
	TouchUp = { height = 18.6, radius = 5, long = 24.4, span = 5.9, burst = Color3.fromRGB(150, 240, 80) },
	Rosette = { height = 15, radius = 4.4, long = 38, burst = Color3.fromRGB(255, 110, 190) },
	LongNap = { height = 63, radius = 18, long = 39, span = 31, burst = Color3.fromRGB(170, 240, 110) },
	PopcornPoodle = { height = 13, radius = 2.7, long = 11, burst = Color3.fromRGB(255, 226, 140) },
	LooseCannon = { height = 13.8, radius = 4.4, long = 16.4, burst = Color3.fromRGB(255, 120, 90) },
	TrapezeLemur = { height = 24.6, radius = 3.8, span = 8.4, burst = Color3.fromRGB(120, 235, 215) },
	CarouselHare = { height = 24.2, radius = 3.6, long = 22, burst = Color3.fromRGB(255, 220, 160) },
	FirehoopLion = { height = 23.6, radius = 5.2, long = 26, span = 9.8, burst = Color3.fromRGB(255, 150, 60) },
	BigTop = { height = 62, radius = 25, span = 38, burst = Color3.fromRGB(255, 110, 90) },
	Potsnapper = { height = 8.6, radius = 4.6, span = 6.4, burst = Color3.fromRGB(255, 206, 140) },
	ChopstickInsect = { height = 13, radius = 5, long = 24, span = 8.5, burst = Color3.fromRGB(255, 130, 90) },
	SunnySideUp = { height = 18.6, radius = 5, span = 8.4, burst = Color3.fromRGB(255, 196, 60) },
	DimSumo = { height = 21, radius = 5.6, span = 8.9, burst = Color3.fromRGB(255, 236, 206) },
	Yakitori = { height = 25, radius = 6, long = 30, span = 13.5, burst = Color3.fromRGB(255, 150, 60) },
	NoodleDoo = { height = 63, radius = 19, long = 71, span = 37, burst = Color3.fromRGB(255, 220, 120) },
	Skipstone = { height = 11.4, radius = 2.7, long = 12.6, burst = Color3.fromRGB(150, 214, 240) },
	EarlyRiser = { height = 12, radius = 5.4, long = 26, burst = Color3.fromRGB(255, 176, 84) },
	SwanAnother = { height = 20.6, radius = 4.6, span = 6.6, burst = Color3.fromRGB(214, 200, 255) },
	NobodysReflection = { height = 23.8, radius = 4, span = 6, burst = Color3.fromRGB(255, 176, 170) },
	MolaMola = { height = 25.6, radius = 4.6, long = 19.4, burst = Color3.fromRGB(255, 196, 150) },
	FataMorgana = { height = 61.5, radius = 22, long = 56, span = 25, burst = Color3.fromRGB(255, 214, 140) },
	UsualSuspects = { height = 9.8, radius = 4.6, span = 9.6, burst = Color3.fromRGB(255, 176, 100) },
	DominoEffect = { height = 12.6, radius = 4.4, long = 25.4, burst = Color3.fromRGB(255, 244, 214) },
	CardShark = { height = 17, radius = 4.6, long = 34, span = 9, burst = Color3.fromRGB(120, 160, 255) },
	Knightmare = { height = 23, radius = 5.6, long = 21, burst = Color3.fromRGB(170, 255, 214) },
	Kangaroll = { height = 25.6, radius = 6, long = 32, burst = Color3.fromRGB(255, 110, 96) },
	Nobody = { height = 65, radius = 20, long = 50, span = 26.5, burst = Color3.fromRGB(255, 206, 120) },
	WateringGander = { height = 10.7, radius = 3, long = 14, burst = Color3.fromRGB(150, 214, 255) },
	LightningBug = { height = 17.8, radius = 3.6, span = 8, burst = Color3.fromRGB(255, 226, 110) },
	Windbag = { height = 14.4, radius = 5, long = 27, burst = Color3.fromRGB(226, 240, 255) },
	RainbowsEnd = { height = 19.3, radius = 5, span = 9.8, burst = Color3.fromRGB(255, 206, 90) },
	ColdDraft = { height = 27, radius = 5.4, long = 34, burst = Color3.fromRGB(196, 232, 255) },
	Thunderhead = { height = 62.4, radius = 23, long = 66, span = 39, burst = Color3.fromRGB(255, 226, 90) },
	SnailMail = { height = 11.9, radius = 4, long = 27.2, burst = Color3.fromRGB(130, 236, 200) },
	PostScript = { height = 12.4, radius = 5, span = 12, burst = Color3.fromRGB(255, 226, 170) },
	SealApproval = { height = 17.1, radius = 6, long = 22.4, span = 6.8, burst = Color3.fromRGB(255, 84, 84) },
	OverdueBill = { height = 21, radius = 4.4, long = 19.6, span = 17.6, burst = Color3.fromRGB(255, 196, 90) },
	GuessWho = { height = 26.4, radius = 5.4, long = 26.6, span = 11.4, burst = Color3.fromRGB(236, 184, 120) },
	ReturnSender = { height = 65, radius = 14, long = 25, span = 45, burst = Color3.fromRGB(255, 200, 110) },
	WildHaggis = { height = 9.5, radius = 3.2, long = 11, burst = Color3.fromRGB(236, 158, 92) },
	WoollyJumper = { height = 14.8, radius = 3, long = 16, burst = Color3.fromRGB(250, 236, 204) },
	ItsyPiper = { height = 20.3, radius = 5, long = 20, span = 9.7, burst = Color3.fromRGB(190, 132, 220) },
	Moohair = { height = 20.6, radius = 5, long = 25, span = 11.4, burst = Color3.fromRGB(250, 160, 80) },
	PlaidEagle = { height = 28.8, radius = 4, long = 14, span = 21, base = 0.82, burst = Color3.fromRGB(240, 130, 80) },
	LochMess = { height = 63.6, radius = 23, long = 65, span = 42, burst = Color3.fromRGB(110, 214, 190) },
	HareDryer = { height = 15.7, radius = 4, base = 0.76, long = 16, burst = Color3.fromRGB(255, 120, 170) },
	TapDancer = { height = 18.6, radius = 4.2, base = 0.84, span = 7.4, burst = Color3.fromRGB(150, 230, 255) },
	CombJelly = { height = 18.5, radius = 5.6, base = 0.96, burst = Color3.fromRGB(206, 160, 255) },
	TerryDactyl = { height = 19.7, radius = 5, base = 1.06, long = 24.3, span = 19.6, burst = Color3.fromRGB(255, 176, 120) },
	MolarBear = { height = 21.7, radius = 7.4, base = 1.14, long = 28, span = 10.7, burst = Color3.fromRGB(200, 255, 236) },
	RubberDuchess = { height = 64.2, radius = 19, long = 61, span = 36, burst = Color3.fromRGB(255, 226, 110) },
}
Creatures.info = INFO

local sin, cos = math.sin, math.cos
local function A(x: number?, y: number?, z: number?): CFrame
	return CFrame.fromOrientation(math.rad(x or 0), math.rad(y or 0), math.rad(z or 0))
end
local function T(x: number, y: number, z: number): CFrame
	return CFrame.new(x, y, z)
end

-- The Thunder God beats a drum every so many seconds; its stick lands at this part of each beat.
Creatures.BEAT_HIT = 0.62
function Creatures.beat(): number
	return Tune.get("thunderBeat")
end

type Pose = { [string]: CFrame }
-- How each one gets about, at scale 1. stride = studs covered in one full cycle (both steps), so the feet keep up with
-- the ground. With legs it follows from leg = hip height (or reach, for legs that sweep sideways) and swing = degrees
-- either way. bend = -1 where the joint of a two-legged creature points back, as a bird's does.
local GAIT: { [string]: { leg: number?, swing: number?, stride: number?, bend: number? } } = {
	JellySpirit = { stride = 8 },
	WildBoar = { leg = 3, swing = 26 },
	BambooBear = { leg = 3.6, swing = 26 },
	MoonWolf = { leg = 4.4, swing = 28 },
	JadeGolem = { leg = 4.4, swing = 23 },
	BullDemon = { leg = 7.9, swing = 24 },
	ForestKing = { stride = 15 },
	Scarab = { leg = 2.2, swing = 22 },
	Scorpion = { leg = 2.9, swing = 18 },
	Cobra = { stride = 7 },
	JackalGuard = { leg = 5.7, swing = 27 },
	StoneSphinx = { leg = 5.7, swing = 23 },
	FireLizard = { leg = 1.5, swing = 34 },
	MagmaTurtle = { leg = 2.6, swing = 26 },
	LavaHound = { leg = 5.5, swing = 27 },
	ObsidianKnight = { leg = 6.9, swing = 24 },
	VolcanoDragon = { stride = 14 },
	CloudRam = { leg = 3.7, swing = 26 },
	JadeRabbit = { stride = 6 },
	StormCrane = { leg = 6.3, swing = 21, bend = -1 },
	NineTails = { leg = 17, swing = 13 },
	ThunderGod = { leg = 16.5, swing = 20 },
	Phoenix = { leg = 13.9, swing = 20 },
	LionDog = { leg = 7.4, swing = 22 },
	HeavenGuard = { leg = 7.9, swing = 24 },
	StarEmperor = { stride = 12 },
	CandleImp = { leg = 2.1, swing = 28 },
	GraveToad = { leg = 2.4, swing = 24 },
	Ferryman = { stride = 13 },
	SkullSpider = { leg = 9.3, swing = 14 },
	SoulWarden = { stride = 12 },
	-- he walks on his hands: his arms are the legs, and an elbow points back
	SoulJudge = { leg = 34, swing = 11, bend = -1 },
	PlanetSnail = { stride = 5 },
	MoonMoth = { stride = 11 },
	StarStag = { leg = 7, swing = 24 },
	EclipseKeeper = { stride = 14 },
	NovaSamurai = { leg = 8.3, swing = 24 },
	StarWhale = { stride = 26 },
	SnowMonkey = { leg = 1.9, swing = 30 },
	TuskSeal = { leg = 3, swing = 23 },
	FrostOwl = { leg = 2.6, swing = 25 },
	LanternYeti = { leg = 6, swing = 22 },
	SnowMaiden = { stride = 12 },
	GlacierMammoth = { leg = 22, swing = 14 },
	UmbrellaImp = { stride = 5.5 },
	DrumTanuki = { leg = 2.6, swing = 27 },
	KoiKite = { stride = 14 },
	MaskDancer = { stride = 9 },
	FireworkOni = { leg = 7.2, swing = 22 },
	-- once round its wheels, 5.2 high in the middle
	FortuneCat = { stride = 32.7 },
	-- once round its wheels, 0.95 high in the middle
	TeaPage = { stride = 5.97 },
	WoodenOx = { leg = 4.6, swing = 22 },
	CogPeacock = { leg = 5.4, swing = 21, bend = -1 },
	StringRonin = { stride = 10 },
	HourGolem = { leg = 7.4, swing = 20 },
	ClockworkEmpress = { leg = 12.1, swing = 15 },
	Blot = { stride = 6 },
	PaperTiger = { leg = 5.8, swing = 20 },
	StampLion = { stride = 7 },
	-- once round its roller, 1.75 high in the middle
	ScrollSerpent = { stride = 11 },
	MountainElder = { stride = 11 },
	InkQilin = { leg = 27, swing = 13 },
	-- once round the dewdrop, 3.15 high in the middle
	DewLadybug = { stride = 19.8 },
	ToadCaterpillar = { stride = 7 },
	ThornBee = { stride = 12 },
	PeonySnapper = { leg = 3.6, swing = 20 },
	OrchidMantis = { leg = 5.2, swing = 16 },
	ScarecrowKing = { stride = 24 },
	BottleImp = { leg = 2.4, swing = 27 },
	CaptainGull = { leg = 4.4, swing = 22, bend = -1 },
	ThunderRay = { stride = 16 },
	HollowDiver = { leg = 7.8, swing = 20 },
	LighthouseCrab = { leg = 6.6, swing = 15 },
	-- it rows: the blades of its oars are its feet
	DrownedJunk = { leg = 15.4, swing = 11 },
	DangoTrio = { stride = 7.4 },
	BurntTaiyaki = { stride = 12 },
	BobaTortoise = { leg = 3, swing = 17 },
	CaneFlamingo = { leg = 8.2, swing = 19, bend = -1 },
	CookieShogun = { leg = 7, swing = 20 },
	BirthdayBehemoth = { leg = 12.5, swing = 9 },
	EggRaptor = { leg = 4.3, swing = 22 },
	MossAnkylo = { leg = 3, swing = 16 },
	AmberPtero = { stride = 17 },
	BloomTops = { leg = 7, swing = 17 },
	Cloudneck = { leg = 8.2, swing = 16 },
	FossilTyrant = { leg = 29, swing = 12 },
	LuckyToken = { leg = 1.9, swing = 30 },
	BitHound = { leg = 3.7, swing = 22 },
	PrizeCrane = { leg = 7.8, swing = 19, bend = -1 },
	BassGorilla = { leg = 6.8, swing = 17 },
	VendingGolem = { leg = 7.4, swing = 18 },
	FinalBoss = { leg = 18.5, swing = 14 },
	BunnySlippers = { stride = 9 },
	OddSock = { stride = 9 },
	SheetGhost = { stride = 11 },
	QuiltHippo = { leg = 6.2, swing = 15 },
	TeddyKnight = { leg = 6.8, swing = 19 },
	UnderBed = { leg = 18.5, swing = 13 },
	MaracaMeerkat = { leg = 2.5, swing = 27 },
	SqueezeCroc = { leg = 4.2, swing = 21 },
	HarpGazelle = { leg = 7, swing = 25 },
	TimpaniRhino = { leg = 5.6, swing = 16 },
	CelloGiraffe = { leg = 9.4, swing = 18 },
	GrandMaestro = { leg = 18.8, swing = 14 },
	TrickBucket = { leg = 2.3, swing = 27 },
	BroomBandit = { stride = 14 },
	TwoPlyMummy = { leg = 6, swing = 15 },
	-- once round its back wheels, 4.4 high in the middle; the front ones are half as large
	RunawayCoach = { stride = 27.6 },
	WillowWitch = { leg = 6.2, swing = 19 },
	CrookedManor = { leg = 20, swing = 12 },
	RainyPig = { leg = 2.6, swing = 24 },
	NestingPanda = { stride = 8 },
	ChinaBull = { leg = 7.2, swing = 16 },
	BlossomJar = { leg = 6, swing = 15 },
	TeeterTower = { leg = 2.4, swing = 26 },
	DragonTeapot = { leg = 19, swing = 12 },
	Geodehog = { leg = 2, swing = 25 },
	-- once round its wheels, 1 high in the middle
	MinecartMole = { stride = 6.3 },
	GlassBat = { stride = 13 },
	DrillBeetle = { leg = 6, swing = 15 },
	OpalAxolotl = { leg = 5.1, swing = 18 },
	Motherlode = { leg = 18.6, swing = 12 },
	Chatterfrog = { stride = 9 },
	Chainipede = { leg = 3.5, swing = 20 },
	HomeworkHawk = { stride = 14 },
	Boxadillo = { leg = 4.4, swing = 21 },
	Flockephant = { leg = 11, swing = 14 },
	OnceDragon = { leg = 25, swing = 8, bend = -1 },
	Baggage = { leg = 3.5, swing = 24 },
	Punchpecker = { stride = 12 },
	PorterCamel = { leg = 8.8, swing = 17 },
	LevelCroc = { leg = 4.2, swing = 20 },
	RushHour = { leg = 11.4, swing = 15, bend = -1 },
	IronHorse = { leg = 26, swing = 10 },
	Tarsier = { stride = 8 },
	Toucant = { leg = 2.6, swing = 27 },
	Seedcopter = { stride = 15 },
	TouchUp = { leg = 3.9, swing = 22 },
	Rosette = { leg = 9, swing = 19 },
	LongNap = { leg = 12, swing = 12 },
	PopcornPoodle = { leg = 4.3, swing = 19 },
	-- once round its wheels, 4.3 high in the middle
	LooseCannon = { stride = 27 },
	TrapezeLemur = { stride = 17 },
	CarouselHare = { stride = 18 },
	FirehoopLion = { leg = 9.2, swing = 17 },
	BigTop = { stride = 34 },
	Potsnapper = { stride = 9 },
	ChopstickInsect = { leg = 7.4, swing = 15 },
	SunnySideUp = { stride = 16 },
	DimSumo = { leg = 5.8, swing = 18 },
	Yakitori = { leg = 8.4, swing = 17 },
	NoodleDoo = { leg = 22.5, swing = 12, bend = -1 },
	-- one skip of the stone
	Skipstone = { stride = 11 },
	EarlyRiser = { leg = 3.4, swing = 20 },
	SwanAnother = { stride = 22 },
	NobodysReflection = { stride = 11.5 },
	MolaMola = { stride = 24 },
	FataMorgana = { leg = 33, swing = 11 },
	UsualSuspects = { stride = 8 },
	DominoEffect = { stride = 9 },
	CardShark = { stride = 24 },
	Knightmare = { stride = 13 },
	Kangaroll = { stride = 17 },
	Nobody = { leg = 15.4, swing = 13 },
	WateringGander = { leg = 3.2, swing = 22, bend = -1 },
	LightningBug = { stride = 15 },
	Windbag = { stride = 17 },
	RainbowsEnd = { leg = 3.6, swing = 20 },
	ColdDraft = { leg = 12.4, swing = 15 },
	Thunderhead = { stride = 46 },
	SnailMail = { stride = 7 },
	PostScript = { leg = 5, swing = 23 },
	SealApproval = { stride = 15 },
	OverdueBill = { stride = 20 },
	GuessWho = { leg = 10.4, swing = 17 },
	ReturnSender = { stride = 34 },
	WildHaggis = { leg = 3.1, swing = 21 },
	WoollyJumper = { stride = 8 },
	ItsyPiper = { leg = 8, swing = 14 },
	Moohair = { leg = 8, swing = 18 },
	PlaidEagle = { stride = 22 },
	LochMess = { stride = 40 },
	PearlCrab = { leg = 2.8, swing = 18 },
	LanternFish = { stride = 12 },
	SeaHorse = { stride = 9 },
	SandColossus = { stride = 18 },
	SharkGuard = { leg = 5.2, swing = 22 },
	TideKraken = { leg = 6.6, swing = 17 },
	SeaDragonKing = { stride = 20 },
	HareDryer = { stride = 9 },
	TapDancer = { leg = 6, swing = 21 },
	CombJelly = { stride = 15 },
	TerryDactyl = { stride = 21 },
	MolarBear = { leg = 9.4, swing = 17 },
	RubberDuchess = { stride = 34 },
}
Creatures.gait = GAIT

local function strideOf(species: string): number
	local gait = GAIT[species]
	if gait and gait.leg and gait.swing then
		return 4 * gait.leg * sin(math.rad(gait.swing * Tune.get("walkSwing")))
	end
	return if gait and gait.stride then gait.stride else 8
end

-- -1..1, nearly straight lines: a planted foot has to travel at the steady speed of the ground.
local function sweep(g: number): number
	return math.asin(0.96 * sin(g)) / 1.287
end
-- 1 halfway through bringing the foot forward, 0 while it carries weight.
local function raised(g: number): number
	local up = math.max(0, cos(g))
	return up * math.sqrt(up) ^ 1.5
end
local PAIRS = { { "legFL", 0 }, { "legBR", 0 }, { "legFR", math.pi }, { "legBL", math.pi } }

-- Hip, knee and foot of every leg with a knee, seen from the side: angles as A() turns them, taken from the model once.
type Limb = { hip: Vector3, foot: Vector3, thigh: number, shin: number, hipAngle: number, shinAngle: number, side: number }
local limbs: { [string]: { [string]: Limb } } = {}
local function angleOf(v: Vector3): number
	return math.atan2(v.Z, v.Y)
end
local function wrap(a: number): number
	return (a + math.pi) % (2 * math.pi) - math.pi
end
local function limbsOf(species: string): { [string]: Limb }
	if limbs[species] then
		return limbs[species]
	end
	local list: { [string]: Limb } = {}
	local asset = Mesh.get(species)
	for name, seg in asset.segs do
		local shin = asset.segs[(name:gsub("^leg", "shin"))]
		if shin and shin ~= seg then
			for _, piece in asset.pieces do
				if piece.seg == name:gsub("^leg", "shin") and not list[name] then
					local flat = Vector3.new(0, 1, 1)
					local hip, knee = seg.pivot * flat, shin.pivot * flat
					local foot = piece.center * flat - Vector3.new(0, piece.size.Y / 2, 0)
					local lean = wrap(angleOf(knee - hip) - angleOf(foot - hip))
					-- on two legs the knee goes forward; the long foot in front of it would say the opposite
					local upright = name == "legL" or name == "legR"
					list[name] = {
						hip = hip, foot = foot, thigh = (knee - hip).Magnitude, shin = (foot - knee).Magnitude,
						hipAngle = angleOf(knee - hip), shinAngle = angleOf(foot - knee), side = GAIT[species].bend or if lean < 0 and not upright then -1 else 1,
					}
				end
			end
		end
	end
	limbs[species] = list
	return list
end

-- Turns of thigh and shin, in radians, that put the foot this far up and back from where it stands.
local function reach(limb: Limb, up: number, back: number): (number, number)
	local goal = limb.foot + Vector3.new(0, up, back) - limb.hip
	local a, b = limb.thigh, limb.shin
	local d = math.clamp(goal.Magnitude, math.abs(a - b) + 0.01, a + b - 0.001)
	local bend = math.acos(math.clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1))
	local thigh = angleOf(goal) + limb.side * bend
	local knee = Vector3.new(0, cos(thigh), sin(thigh)) * a
	local turn = wrap(thigh - limb.hipAngle)
	return turn, wrap(angleOf(goal.Unit * d - knee) - limb.shinAngle - turn)
end

-- Height of the lowest point of a foot after its thigh and shin are turned. Without a knee: pass the hip as the knee.
local function lowest(points: { { number } }, hip: Vector3, knee: Vector3, thigh: number, shin: number): number
	local both = thigh + shin
	local ct, st, cb, sb = cos(thigh), sin(thigh), cos(both), sin(both)
	local kneeY = hip.Y + (knee.Y - hip.Y) * ct - (knee.Z - hip.Z) * st
	local low = math.huge
	for _, point in points do
		low = math.min(low, kneeY + (point[1] - knee.Y) * cb - (point[2] - knee.Z) * sb)
	end
	return low
end

local SOFT = 0.03
-- Steps the legs that hang down. Returns the bob that keeps the standing foot on the ground.
local function legs(species: string, list: { { any } }, w: number, g: number, p: Pose): number
	local gait = GAIT[species] :: any
	local swing = gait.swing * Tune.get("walkSwing")
	local bob = -gait.leg * (1 - cos(math.rad(sweep(g) * swing)))
	if w <= 0 then
		for _, item in list do
			p[item[1]] = CFrame.identity
		end
		return 0
	end
	local knees, segs = limbsOf(species), Mesh.get(species).segs
	-- soft knees: a leg that gets quite straight snaps when it bends again
	if next(knees) then
		bob -= gait.leg * SOFT
	end
	for _, item in list do
		local name, at = item[1], g + item[2]
		local lift, limb = raised(at) * gait.leg, knees[name]
		local hip = segs[name].pivot
		-- a foot is long: turned with its leg, its toes or heel would go into the ground, so the leg slides up into the hip by as much
		local points = Soles[species] and Soles[species][name] or { { 0, hip.Z } }
		local rest = lowest(points, hip, hip, 0, 0)
		if not limb then
			local turn = math.rad(sweep(at) * swing * w)
			local up = rest + lift * 0.08 * w - bob * w - lowest(points, hip, hip, turn, 0)
			p[name] = T(0, up, 0) * CFrame.fromOrientation(turn, 0, 0)
		else
			local knee = segs[(name:gsub("^leg", "shin"))].pivot
			local thigh, shin = reach(limb, lift * 0.13 - bob, -sweep(at) * gait.leg * sin(math.rad(swing)))
			-- the angles are blended, not the goal: a leg that stands almost straight would snap at the first bit of bend
			thigh, shin = thigh * w, shin * w
			local up = rest + (lift * 0.13 - bob) * w - lowest(points, hip, knee, thigh, shin)
			p[name] = T(0, up, 0) * CFrame.fromOrientation(thigh, 0, 0)
			p[(name:gsub("leg", "shin"))] = CFrame.fromOrientation(shin, 0, 0)
		end
	end
	return bob * w
end
local FRONT = { { "legFL", 0 }, { "legFR", math.pi } }
local HOP = 0.7 -- share of the rabbit's step spent in the air
local TWO = { { "legL", 0 }, { "legR", math.pi } }

-- Legs that stick out sideways: they sweep round and lift at the tip.
local function crawl(species: string, list: { { any } }, w: number, g: number, p: Pose)
	local swing = (GAIT[species] :: any).swing * Tune.get("walkSwing") * w
	for _, item in list do
		local name, at = item[1], g + item[2]
		local side = if name:sub(-1) == "R" then 1 else -1
		p[name] = A(0, side * sweep(at) * swing, side * raised(at) * w * 13)
	end
end
local SIX = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi } }
local SPRAWL = { { "legFR", 0 }, { "legBL", 0 }, { "legFL", math.pi }, { "legBR", math.pi } }
local FOUR = { { "legAR", 0 }, { "legBL", 0 }, { "legAL", math.pi }, { "legBR", math.pi } }
local EIGHT = { { "legAR", 0 }, { "legBL", 0 }, { "legCR", 0 }, { "legDL", 0 }, { "legAL", math.pi }, { "legBR", math.pi }, { "legCL", math.pi }, { "legDR", math.pi } }

-- Each returns the pose, a vertical bob and a squash amount. w = how much it walks, 0..1, blended when it starts and
-- stops. g = the walk cycle in radians: it only advances with the ground covered, so use it, not t, for steps.
-- Any squash but 0 resizes every part every frame, so only the jelly breathes that way.
local MOVES: { [string]: (number, number, Pose, number) -> (number, number) } = {
	JellySpirit = function(t, w, p, g)
		local hop = math.abs(sin(g)) * w
		p.tip = A(sin(t * 2.1) * 12 - w * 10, 0, sin(t * 1.6) * 14)
		p.armL, p.armR = A(0, 0, -14 + sin(t * 3) * 16 - hop * 25), A(0, 0, 14 - sin(t * 3) * 16 + hop * 25)
		p.body = A(sin(t * 1.3) * 3, sin(t * 0.7) * 6, 0)
		return hop * 1.6, sin(t * 3) * 0.045 + (hop - 0.5 * w) * 0.16
	end,
	MoonWolf = function(t, w, p, g)
		p.tail = A(sin(t * 1.7) * 8, sin(t * 2.3) * 24, 0)
		local calm = 1 - w
		p.head = A(sin(t * 1.1) * 5 * calm + w * (sin(g * 2) * 3 - 5), sin(t * 0.55) * 22 * calm, 0)
		p.jaw = A(-5 - 5 * math.max(0, sin(t * 6)))
		return legs("MoonWolf", PAIRS, w, g, p), 0
	end,
	WildBoar = function(t, w, p, g)
		p.tail = A(sin(t * 5) * 10, sin(t * 7) * 24, 0)
		-- pawing the ground, about to charge
		local calm = 1 - w
		local paw = math.max(0, sin(t * 0.8)) ^ 3 * calm
		local bob = legs("WildBoar", PAIRS, w, g, p)
		p.legFR *= A(-paw * 22 + paw * sin(t * 9) * 15)
		p.head = A(paw * 14 + sin(t * 1.3) * 3 * calm + w * (6 + sin(g * 2) * 4), sin(t * 0.6) * 16 * (1 - paw) * calm, 0)
		p.body = A(0, 0, w * sin(g) * 2)
		return bob, 0
	end,
	BambooBear = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.4) * 2, w * s * 8, w * s * 6 + (1 - w) * sin(t * 0.9) * 2)
		p.head = A(sin(t * 1.4 + 1) * 3, sin(t * 0.5) * 18, w * -s * 5)
		p.armL, p.armR = A(-w * s * 26 + sin(t * 1.4) * 3, 0, -4), A(w * s * 26 + sin(t * 1.4 + 0.7) * 3, 0, 4)
		p.foreL, p.foreR = A(26 + sin(t * 1.4) * 5), A(26 + sin(t * 1.4 + 1.2) * 5)
		return legs("BambooBear", TWO, w, g, p), 0
	end,
	JadeGolem = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.2) * 2, w * s * 7, w * s * 5)
		p.head = A(sin(t * 1.2 + 1) * 3, sin(t * 0.6) * 16, 0)
		p.armL, p.armR = A(-w * s * 24 + sin(t * 1.2) * 4, 0, -4), A(w * s * 24 + sin(t * 1.2 + 0.6) * 4, 0, 4)
		p.fistL, p.fistR = A(12 + sin(t * 1.4) * 5) * T(0, sin(t * 1.8) * 0.25, 0), A(12 + sin(t * 1.4 + 1) * 5) * T(0, sin(t * 1.8 + 2) * 0.25, 0)
		return legs("JadeGolem", TWO, w, g, p), 0
	end,
	BullDemon = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(-5 + sin(t * 1.8) * 2.5, w * s * 9, 0)
		p.head = A(5 + sin(t * 1.8 + 1) * 4, sin(t * 0.7) * 18, 0)
		p.armL, p.armR = A(-w * s * 24 + 6, 0, -9 - sin(t * 1.8) * 2), A(w * s * 24 + 6, 0, 9 + sin(t * 1.8) * 2)
		p.foreL, p.foreR = A(24 + sin(t * 1.8) * 4), A(24 + sin(t * 1.8 + 0.7) * 4)
		local bob = legs("BullDemon", TWO, w, g, p)
		p.legL *= A(0, 0, -3)
		p.legR *= A(0, 0, 3)
		return bob, 0
	end,
	ForestKing = function(t, w, p, g)
		-- no feet to see under the robe: he strides by turning and rocking it from one side to the other
		local s = sin(g) * w
		p.robe = A(-w * 3, s * 9, sin(t * 0.7) * 1.2 + cos(g) * w * 3.5)
		p.torso = A(sin(t * 0.9) * 2 - w * 2, sin(t * 0.45) * 7 * (1 - w) - s * 15, -cos(g) * w * 2.5)
		p.head = A(-8 + sin(t * 0.9 + 1) * 4 + w * 4, sin(t * 0.5) * 14 * (1 - w) + s * 6, sin(t * 0.7) * 3)
		p.armL, p.armR = A(8 + sin(t * 0.9) * 6 + s * 20, 0, -10 - sin(t * 0.8) * 5), A(8 + sin(t * 0.9 + 1) * 6 - s * 20, 0, 10 + sin(t * 0.8) * 5)
		p.foreL, p.foreR = A(16 + sin(t * 1.1) * 9, 0, 0), A(16 + sin(t * 1.1 + 2) * 9, 0, 0)
		return sin(t * 0.9) * 0.5 + 0.4 + w * math.abs(cos(g)) * 0.7, 0
	end,
	Scarab = function(t, w, p, g)
		crawl("Scarab", SIX, w, g, p)
		for i, item in SIX do
			p[item[1]] *= A(0, 0, (1 - w) * sin(t * 1.5 + i) * 2)
		end
		-- now and then the wing cases lift and the light inside shows
		local open = math.max(0, sin(t * 0.7)) ^ 6 * (1 - w)
		p.shellR, p.shellL = A(-open * 16, open * 30, -open * 14), A(-open * 16, -open * 30, open * 14)
		p.sun = A(0, 0, t * 26)
		p.head = A(sin(t * 1.3) * 4, sin(t * 0.7) * 12, 0)
		p.body = A(0, 0, w * sin(g) * 1)
		return open * 0.3, 0
	end,
	Scorpion = function(t, w, p, g)
		crawl("Scorpion", FOUR, w, g, p)
		p.body = A(0, w * sin(g) * 1.5, 0)
		-- the tail coils back, then jabs
		local jab = math.max(0, sin(t * 0.9)) ^ 12 * (1 - w)
		p.tailA = A(-6 + sin(t * 1.1) * 4 + jab * 12, sin(t * 0.8) * 9, 0)
		p.tailB = A(-4 + sin(t * 1.1 + 0.6) * 5 + jab * 18, sin(t * 0.8 + 0.7) * 10, 0)
		p.sting = A(sin(t * 1.1 + 1.2) * 6 - jab * 20, 0, 0)
		p.armR, p.armL = A(0, 6 + sin(t * 1.3) * 7, 0), A(0, -6 - sin(t * 1.3 + 0.8) * 7, 0)
		p.clawR, p.clawL = A(0, sin(t * 2.6) * 9, 0), A(0, -sin(t * 2.6 + 1) * 9, 0)
		return 0, 0
	end,
	Cobra = function(t, w, p, g)
		local sway = sin(t * 1.2)
		-- slithers: the coil swings from side to side and the raised neck answers a little later
		p.coil = T(sin(g) * w * 0.7, 0, 0) * A(0, w * cos(g) * 20 + sin(t * 0.5) * 5, 0)
		p.neck = A(w * -4 + sin(t * 0.9) * 3, sway * 10 * (1 - w) - w * cos(g - 0.5) * 16, sway * 7 * (1 - w) + w * sin(g - 0.9) * 9)
		p.head = A(4 + sin(t * 0.9 + 0.8) * 5 + w * 3, sin(t * 1.2 + 0.7) * 12 * (1 - w), -sway * 9 * (1 - w) - w * sin(g - 0.9) * 8)
		p.jaw = A(-7 - 9 * math.max(0, sin(t * 2.3)) ^ 3)
		return 0, 0
	end,
	JackalGuard = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.3) * 2 - w * 5, w * s * 9, 0)
		p.head = A(sin(t * 1.3 + 1) * 3 + w * 4, sin(t * 0.5) * 24 * (1 - w), 0)
		p.armL, p.armR = A(-w * s * 28 + sin(t * 1.3) * 3, 0, -5), A(w * s * 9 + sin(t * 1.3 + 0.6) * 2, 0, 5)
		p.foreL, p.foreR = A(18 + w * 16), A(6 - w * s * 9)
		-- the arm with the staff stays up when the body dips, or the staff would stab the ground
		local bob = legs("JackalGuard", TWO, w, g, p)
		p.armR = T(0, -bob * 0.6, 0) * p.armR
		p.foreR = T(0, -bob * 0.6, 0) * p.foreR
		return bob, 0
	end,
	StoneSphinx = function(t, w, p, g)
		local beat = sin(t * 1.1)
		p.wingR, p.wingL = A(0, 0, beat * 9), A(0, 0, -beat * 9)
		p.head = A(sin(t * 0.8) * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.tail = A(sin(t * 0.9) * 6, sin(t * 1.4) * 22, 0)
		p.body = A(0, 0, w * sin(g) * 2)
		return legs("StoneSphinx", PAIRS, w, g, p), 0
	end,
	FireLizard = function(t, w, p, g)
		crawl("FireLizard", SPRAWL, w, g, p)
		p.body = A(0, w * sin(g) * 2, 0)
		p.head = A(sin(t * 1.6) * 4, sin(t * 0.7) * 16 * (1 - w) - w * sin(g) * 5, 0)
		p.jaw = A(-5 - 9 * math.max(0, sin(t * 1.9)) ^ 3)
		p.tailA, p.tailB = A(0, sin(t * 2.1) * 14 + w * sin(g - 0.8) * 10, 0), A(0, sin(t * 2.1 - 0.9) * 18 + w * sin(g - 1.6) * 12, 0)
		return 0, 0
	end,
	MagmaTurtle = function(t, w, p, g)
		p.head = A(sin(t * 0.9) * 6, sin(t * 0.5) * 18, 0) * T(0, 0, sin(t * 0.6) * 0.35)
		p.tail = A(0, sin(t * 1.8) * 20, 0)
		p.body = A(0, 0, w * sin(g))
		return legs("MagmaTurtle", PAIRS, w, g, p) + sin(t * 1.1) * 0.06, 0
	end,
	LavaHound = function(t, w, p, g)
		p.tail = A(sin(t * 1.9) * 9, sin(t * 2.6) * 26, 0)
		p.head = A(-3 + sin(t * 1.2) * 5 + w * sin(g * 2) * 3, sin(t * 0.6) * 20 * (1 - w), 0)
		p.jaw = A(-6 - 6 * math.max(0, sin(t * 7)))
		return legs("LavaHound", PAIRS, w, g, p), 0
	end,
	ObsidianKnight = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.1) * 1.5 - w * 4, w * s * 8, 0)
		p.head = A(sin(t * 1.1 + 1) * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.cape = A(-5 + sin(t * 1.4) * 5 - w * 14, sin(t * 0.9) * 4, 0)
		p.armL, p.armR = A(-w * s * 24 + sin(t * 1.1) * 3, 0, -5), A(w * s * 12 + sin(t * 1.1 + 0.6) * 3, 0, 5)
		p.foreL, p.foreR = A(14 + w * 14), A(10 + sin(t * 1.1) * 3)
		return legs("ObsidianKnight", TWO, w, g, p), 0
	end,
	VolcanoDragon = function(t, w, p, g)
		-- two slow beats, then the wings are held wide for a moment
		-- its legs are one piece with the body, so it does not walk: it leaves its rock and flies low over the ground
		local beat = sin(t * 1.5) * (0.55 + 0.45 * sin(t * 0.35)) * (1 - w) + sin(g) * w * 1.2
		local tip = sin(t * 1.5 - 0.7) * (1 - w) + sin(g - 0.8) * w
		p.wingR, p.wingL = A(0, beat * 8, beat * 22), A(0, -beat * 8, -beat * 22)
		p.wingBR, p.wingBL = A(0, 0, tip * 20), A(0, 0, -tip * 20)
		p.body = A(sin(t * 0.8) * 1.5 - w * 7, sin(t * 0.4) * 4 * (1 - w), 0)
		p.mount = T(0, -12 * w, 0)
		p.neckA = A(sin(t * 0.8) * 5, sin(t * 0.5) * 9, sin(t * 0.6) * 3)
		p.neckB = A(-sin(t * 0.8 + 0.6) * 6, sin(t * 0.5 + 0.7) * 10, 0)
		p.head = A(4 + sin(t * 0.8 + 1.1) * 6, sin(t * 0.5 + 1.3) * 12, sin(t * 0.7) * 4)
		p.jaw = A(-4 - 13 * math.max(0, sin(t * 0.55)) ^ 4)
		p.tail = A(0, sin(t * 0.7) * 7 + w * sin(g - 1.2) * 6, 0)
		p.armL, p.armR = A(sin(t * 0.9) * 8 - w * 18), A(sin(t * 0.9 + 1) * 8 - w * 18)
		return -w * sin(g - 0.5) * 1.3, 0
	end,
	CloudRam = function(t, w, p, g)
		-- now and then it lowers the horns and scrapes a hoof; the flashes wait inside the wool and strike out of the belly
		local calm = 1 - w
		local butt = math.max(0, sin(t * 0.75)) ^ 4 * calm
		local bob = legs("CloudRam", PAIRS, w, g, p)
		p.legFR *= A(butt * (8 + sin(t * 8) * 9))
		p.head = A(sin(t * 1.3) * 3 * calm - butt * 24 + w * sin(g * 2) * 4, sin(t * 0.55) * 18 * (1 - butt) * calm, 0)
		p.jaw = A(-4 * math.max(0, sin(t * 2.1)) ^ 3)
		p.tail = A(sin(t * 3) * 6, sin(t * 6) * 18, 0)
		p.body = A(-butt * 3, 0, w * sin(g) * 2)
		p.boltA = T(0, 3 * (1 - math.min(1, 3 * math.max(0, sin(t * 2.3)))), 0)
		p.boltB = T(0, 3 * (1 - math.min(1, 3 * math.max(0, sin(t * 2.9 + 2)))), 0)
		return bob, 0
	end,
	JadeRabbit = function(t, w, p, g)
		-- standing: three quick pounds, then a look around; lift runs along the slanted pestle
		local calm = 1 - w
		local round = t * 0.32 % 1
		local lift = if round < 0.6 then math.abs(sin(round / 0.6 * math.pi * 3)) * calm else 0
		local look = if round > 0.6 then sin((round - 0.6) / 0.4 * math.pi * 2) * 24 * calm else 0
		-- walking: a hop, then a short rest; the ears and the scarf come down later than the rabbit
		local step = g / (2 * math.pi) % 1
		local flying = step < HOP
		local air = if flying then sin(step / HOP * math.pi) * w else 0
		local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
		local low = (w - air) * 6
		-- while the feet are down the rabbit is carried back with the ground, in the air it catches up
		local slide = (1 - HOP) / 2 * (GAIT.JadeRabbit.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP))
		p.body = T(0, 0, slide * w) * A(push * 9 * air - low + lift * 3 - 1.5 * calm)
		p.head = A(-push * 7 * air + low * 0.8 - lift * 5 + sin(t * 1.4) * 2 * calm, look, 0)
		local twitchL, twitchR = math.max(0, sin(t * 2.3)) ^ 10 * calm, math.max(0, sin(t * 1.9 + 2)) ^ 10 * calm
		local ears = -10 * w - push * 20 - lift * 7
		p.earL = A(ears + sin(t * 1.4) * 4 * calm, 0, twitchL * 16 + w * 4)
		p.earR = A(ears + sin(t * 1.4 + 0.5) * 4 * calm, 0, -twitchR * 16 - w * 4)
		-- the soles stay level while the body crouches
		local leg, foot = -(push + 0.35) * 16 * air, -(push + 0.4) * 14 * air
		p.legL, p.legR = A(leg + low), A(leg + low)
		p.footL, p.footR = A(foot), A(foot)
		p.scarf = A(-14 * w - push * 22 + sin(t * 2.2) * 8 * calm, sin(t * 1.6) * 8, 0)
		p.pestle = T(0.58 * lift + 0.2 * air, 0.8 * lift + 0.3 * air, 0)
		p.mortar = T(0, -0.08 * (1 - lift), 0)
		p.armR = A(lift * 20 + air * 7, 0, lift * 5)
		p.armL = A(sin(t * 1.4) * 2)
		p.tail = A(0, sin(t * 9) * 12 * twitchL, 0)
		return air * 1.9, 0
	end,
	StormCrane = function(t, w, p, g)
		-- standing: on one leg for a while; now and then the wings snap open and the beak claps
		local calm = 1 - w
		local tuck = math.clamp(sin(t * 0.45) * 2.5 + 0.4, 0, 1)
		tuck = tuck * tuck * (3 - 2 * tuck) * calm
		local flare = math.max(0, sin(t * 0.9 - 1)) ^ 8 * calm
		local shut = calm - flare
		local bob = legs("StormCrane", TWO, w, g, p)
		-- a crane lifts its feet much higher than the others
		local highL, highR = raised(g) * w, raised(g + math.pi) * w
		p.legL *= A(-highL * 8 - flare * 5, 0, tuck * 3)
		p.legR *= A(-highR * 8 - tuck * 22)
		p.shinL = (p.shinL or CFrame.identity) * A(highL * 24)
		p.shinR = (p.shinR or CFrame.identity) * A(highR * 24 + tuck * 48)
		p.body = A(flare * 5, 0, -tuck * 3)
		-- walking: half-folded wings; the head stays back, then darts ahead with each step
		local dart, beat, late = sin(g * 2) * w, sin(t * 1.3) * calm, sin(t * 1.3 - 0.7) * calm
		local back, up = -10 * shut - 26 * w, beat * 4 - 12 * shut + flare * 8 - 14 * w + dart * 2
		p.wingR, p.wingL = A(0, back, up), A(0, -back, -up)
		back, up = -8 * shut - 20 * w, late * 6 - 10 * shut + flare * 8 - 16 * w + dart * 3
		p.wingBR, p.wingBL = A(0, back, up), A(0, -back, -up)
		p.neckA = A(sin(t * 0.8) * 4 * calm + flare * 8 + dart * 7 - w * 4, sin(t * 0.5) * 12 * shut, 0)
		p.neckB = A(-sin(t * 0.8 + 0.6) * 4 * calm - dart * 4, sin(t * 0.5 + 0.6) * 14 * shut, 0)
		p.head = A(sin(t * 0.8 + 1) * 4 * calm + flare * 8 - dart * 3 + w * 4, sin(t * 0.5 + 1.1) * 18 * shut, 0)
		p.jaw = A(-flare * 14 * math.abs(sin(t * 12)))
		p.tail = A(sin(t * 1.3) * 5, sin(t * 0.9) * 5 * calm + w * sin(g) * 6, 0)
		return bob, 0
	end,
	NineTails = function(t, w, p, g)
		-- the tails move as one wave through the fan, each joint a little later than the one before it
		for i = 1, 9 do
			local late = i * 0.55
			local out = (i - 5) * 0.7
			p["tail" .. i .. "a"] = A(sin(t * 0.9 + late) * 3, 0, sin(t * 0.7 + late) * 3 - out * sin(t * 0.35))
			p["tail" .. i .. "b"] = A(sin(t * 0.9 + late - 0.8) * 5, 0, sin(t * 0.7 + late - 0.7) * 6)
			p["tail" .. i .. "c"] = A(sin(t * 0.9 + late - 1.6) * 7, 0, sin(t * 0.7 + late - 1.4) * 9)
			p["flame" .. i] = T(0, sin(t * 2.6 + i) * 0.5, 0) * A(0, t * 70 + i * 40, sin(t * 3 + i) * 8)
		end
		local breath = sin(t * 1.1) * 1.2
		p.chest = A(breath)
		-- a low prowl: the haunches stay folded and only shuffle, the front legs do the walking
		local bob = legs("NineTails", FRONT, w, g, p)
		-- the front legs hang on the chest, and its paws stay where they are
		p.legFR *= A(-breath)
		p.legFL *= A(-breath)
for name, at in { legBR = g, legBL = g + math.pi } do
			p[name] = T(0, raised(at) * w * 0.8 - bob, sweep(at) * w * -3) * A(raised(at) * w * -4)
		end
		p.body = A(0, w * sin(g) * 3, w * sin(g) * 0.7)
		p.neck = A(sin(t * 0.6) * 3, sin(t * 0.37) * 9, 0)
		p.head = A(sin(t * 0.8) * 4, sin(t * 0.37 + 0.5) * 12, sin(t * 0.5) * 7)
		p.jaw = A(-10 * math.max(0, sin(t * 0.6)) ^ 5)
		local twitch = math.max(0, sin(t * 1.7)) ^ 12
		p.earR, p.earL = A(0, 0, -twitch * 14), A(0, 0, math.max(0, sin(t * 1.3 + 1)) ^ 12 * 14)
		p.bell = A(sin(t * 1.9) * 6, 0, sin(t * 1.4) * 8)
		p.shideR, p.shideL = A(sin(t * 1.6) * 7, 0, 4), A(sin(t * 1.6 + 1) * 7, 0, -4)
		return bob, 0
	end,
	ThunderGod = function(t, w, p, g)
		local s = sweep(g)
		-- right and left take turns: the stick goes up in front, waits, and lands on a drum behind the shoulder
		local beat = t / Creatures.beat()
		local u, hit = beat % 1, Creatures.BEAT_HIT
		local up = (1 - w) * math.clamp((u - 0.25) / 0.25, 0, 1) * math.clamp((1 - u) / 0.26, 0, 1)
		up = up * up * (3 - 2 * up)
		local land = (1 - w) * math.clamp((u - hit + 0.05) / 0.05, 0, 1) * math.clamp((0.8 - u) / 0.1, 0, 1)
		local ring = if u > hit then (1 - w) * math.exp((hit - u) * 16) * sin((u - hit) * 70) else 0
		local right = beat % 2 < 1
		local armR, armL = if right then up else 0, if right then 0 else up
		local sway = sin(t * 1.1)
		p.torso = A(sway * 1.5 + up * 4 - land * 3, w * s * 8 + (armR - armL) * 9 + (1 - w) * sin(t * 0.4) * 4, w * s * 4)
		p.head = A(sin(t * 0.8) * 3 - w * 2, (1 - w) * sin(t * 0.45) * 13 - w * s * 6, sin(t * 0.6) * 4)
		p.hair = A(sin(t * 1.3) * 2, 0, sin(t * 0.9) * 3)
		p.jaw = A(-3 - 9 * up - 4 * math.max(0, sin(t * 0.7)) ^ 5)
		p.armR = A(armR * (100 + 38 * land) - w * -s * 20 + sway * 3, 0, 3 + sway * 2 - armR * 4)
		p.armL = A(armL * (100 + 38 * land) - w * s * 20 + sway * 3, 0, -3 - sway * 2 + armL * 4)
		p.foreR, p.foreL = A(sin(t * 1.1 + 0.8) * 5 + w * 6), A(sin(t * 1.1 + 1.6) * 5 + w * 6)
		p.hoop = A(sin(t * 0.9) * 1.5 + ring * 2, 0, sin(t * 0.7) * 2 - w * s * 3)
		for i = 1, 8 do
			local struck = if i == (if right then 7 else 2) then ring else 0
			p["drum" .. i] = A(struck * 9 + sin(t * 1.4 + i * 0.8) * 2.5, sin(t * 1.1 + i * 1.3) * 3, 0)
		end
		p.shide = A(4 + sin(t * 1.7) * 5 + w * math.abs(s) * 9, 0, sin(t * 1.2) * 4)
		return legs("ThunderGod", TWO, w, g, p), 0
	end,
	Phoenix = function(t, w, p, g)
		local s, c = sweep(g), cos(g)
		-- slow beats, held high for a moment every now and then; walking, the wings hang lower and keep its balance
		local beat = sin(t * 1.3) * (0.6 + 0.4 * sin(t * 0.31))
		local low = w * 16
		p.wingR, p.wingL = A(beat * 4, -beat * 5, beat * 10 - low + w * s * 6), A(beat * 4, beat * 5, -beat * 10 + low + w * s * 6)
		local fold = sin(t * 1.3 - 0.8) * 9 - w * 8
		p.wingBR, p.wingBL = A(0, 0, fold), A(0, 0, -fold)
		for i = 1, 5 do
			local spread = sin(t * 1.3 - 1.2) * (i - 3) * 2.4 + sin(t * 2.7 + i * 0.9) * 1.6
			p["quill" .. i .. "R"], p["quill" .. i .. "L"] = A(sin(t * 2.1 + i) * 3, 0, -spread), A(sin(t * 2.1 + i) * 3, 0, spread)
		end
		-- the train follows as one wave, each half a little later
		for i = 1, 7 do
			local late = i * 0.5
			p["tail" .. i .. "a"] = A(sin(t * 0.9 + late) * 3, sin(t * 0.6 + late) * 4 - w * c * 5, 0)
			p["tail" .. i .. "b"] = A(sin(t * 0.9 + late - 0.9) * 7, sin(t * 0.6 + late - 0.8) * 5, 0)
		end
		-- a bird looks around in quick turns, not in a sway
		local glance = math.clamp(sin(t * 0.7) * 5, -1, 1) * (1 - w)
		p.body = A(sin(t * 1.3) * 1.5 * (1 - w))
		p.neckA = A(sin(t * 1.3 + 0.5) * 3 - w * c * 4, glance * 8, 0)
		p.neckB = A(-sin(t * 1.3 + 0.9) * 4 + w * c * 6, glance * 10, 0)
		p.head = A(3 + sin(t * 1.3 + 1.2) * 3 - w * c * 3, glance * 14, math.clamp(sin(t * 0.43) * 4, -1, 1) * 7)
		p.jaw = A(-16 * math.max(0, sin(t * 0.5)) ^ 10)
		p.crest = A(sin(t * 1.7) * 3 - 9 * math.max(0, sin(t * 0.5)) ^ 6, 0, 0)
		p.gem = A(sin(t * 1.9) * 5, 0, sin(t * 1.4) * 6)
		-- the lifted leg swings ahead with its claws hanging, the other one stays flat. The legs hang on the body: at rest
		-- its breathing must not move the claws
		local still = -sin(t * 1.3) * 1.5 * (1 - w)
		local swing = (GAIT.Phoenix :: any).swing * Tune.get("walkSwing") * w
		for side, at in { R = g, L = g + math.pi } do
			local turn, up = sweep(at) * swing, raised(at) * w
			-- the foot stands a little before the hip, so the leg slides in the hip to keep the claws level
			local slide = -1.1 * sin(math.rad(turn))
			p["leg" .. side], p["shin" .. side], p["foot" .. side] = T(0, slide, 0) * A(turn + up * 14 + still), A(up * 26), A(-turn - up * 58)
		end
		return -13.9 * (1 - cos(math.rad(s * swing))), 0
	end,
	SandColossus = function(t, w, p, g)
		-- rides its whirl, which spins up, and pulls itself along with one arm after the other
		local s, spin = sin(g) * w, math.deg(g)
		p.storm, p.storm2 = A(0, (-t * 46 - spin) % 360, 0), A(0, (-t * 34 - spin * 0.6) % 360, 0)
		p.ruins = A(0, t * 17 % 360, 0) * T(0, sin(t * 0.8) * 0.8, 0)
		p.torso = A(sin(t * 0.7) * 2 - w * 7, sin(t * 0.4) * 8 * (1 - w) - s * 9, sin(t * 0.55) * 1.5 + cos(g) * w * 3)
		p.head = T(0, sin(t * 1.1) * 0.7, 0) * A(5 + sin(t * 0.7) * 3, sin(t * 0.33) * 16, 0)
		p.halo = A(0, 0, t * 9)
		p.armL, p.armR = A(sin(t * 0.8) * 7 + w * 8 + s * 24, 0, -4 - sin(t * 0.7) * 5), A(sin(t * 0.8 + 1.1) * 7 + w * 8 - s * 24, 0, 4 + sin(t * 0.7) * 5)
		p.handL, p.handR = T(0, sin(t * 1.2) * 0.6, 0) * A(8 + sin(t) * 8), T(0, sin(t * 1.2 + 1.6) * 0.6, 0) * A(8 + sin(t + 1.4) * 8)
		return sin(t * 0.8) * 0.5 + 0.3 + w * 0.5 * math.abs(cos(g)), 0
	end,
	SharkGuard = function(t, w, p, g)
		-- a guard's march: heavy steps, the shield held still, the tail swinging against the shoulders
		local s, calm = sweep(g) * w, 1 - w
		p.torso = A(sin(t * 1.2) * 1.5 - w * 5, s * 9, sin(g) * w * 3)
		p.head = A(sin(t * 1.2 + 1) * 3 + w * 4, -s * 7 + sin(t * 0.5) * 24 * calm, -sin(g) * w * 3)
		p.jaw = A(5 - 10 * math.max(0, sin(t * 0.8)) ^ 6)
		p.tail = A(sin(t * 1.1) * 4, sin(t * 1.5) * 12 * calm - sin(g) * w * 16, 0)
		p.tailB = A(0, sin(t * 1.5 - 0.8) * 16 * calm - sin(g - 0.8) * w * 20, 0)
		local bob = legs("SharkGuard", TWO, w, g, p)
		-- the lance stays upright while the arm moves, and is carried just clear of the ground
		p.armR = T(0, w * 0.4 - bob * 0.5, 0) * A(s * 10 + sin(t * 1.2 + 0.5) * 2, 0, 4)
		p.foreR = T(0, w * 0.5 - bob * 0.5, 0) * A(-s * 10 - sin(t * 1.2 + 0.5) * 2 + w * 5, 0, -4)
		p.armL, p.foreL = A(-s * 8 + sin(t * 1.2) * 3, 0, -4), A(w * 8 + sin(t * 1.2 + 0.4) * 3)
		p.shield = A(sin(t * 1.2 + 0.8) * 3, 0, sin(t * 0.9) * 3)
		return bob, 0
	end,
	TideKraken = function(t, w, p, g)
		-- three arms reach while the other three pull
		local calm = 1 - w
		crawl("TideKraken", SIX, w, g, p)
		for i, item in SIX do
			local side = if item[1]:sub(-1) == "R" then 1 else -1
			local late = g + item[2] - 0.6
			p[item[1]] *= A(0, 0, side * calm * sin(t * 1.3 + i * 1.7) * 2)
			p[(item[1]:gsub("leg", "tip"))] = A(0, side * (w * sin(late) * 5 + calm * sin(t * 1.1 + i * 2.1) * 9), side * (w * raised(late) * 12 + calm * (3 + sin(t * 1.3 + i * 1.7 - 0.8) * 3)))
		end
		p.body = A(sin(t * 1.2) * calm * 1.5, sin(t * 0.6) * 5 * calm, 0)
		p.mantle = A(sin(t * 1.2 - 0.6) * 5 - w * 6, sin(t * 0.8) * 5, sin(t * 0.9) * 4 * calm - sin(g - 0.6) * w * 6)
		p.finR, p.finL = A(0, sin(t * 2.2) * 12, sin(t * 2.2 + 0.6) * 14), A(0, -sin(t * 2.2) * 12, -sin(t * 2.2 + 0.6) * 14)
		-- the carrying arms stay close to the ball: small turns only, or they would let go of it
		p.liftR, p.liftL = A(sin(t * 1.1) * 2, 0, sin(t * 1.4) * 2.5), A(sin(t * 1.1 + 0.4) * 2, 0, -sin(t * 1.4) * 2.5)
		p.liftBR, p.liftBL = A(0, 0, -sin(t * 1.4) * 3), A(0, 0, sin(t * 1.4) * 3)
		p.liftCR, p.liftCL = A(sin(t * 1.7) * 3, 0, sin(t * 1.4 + 0.5) * 3), A(sin(t * 1.7 + 0.8) * 3, 0, -sin(t * 1.4 + 0.5) * 3)
		p.orb = T(sin(g) * w * 0.3, sin(t * 1.4) * 0.25, 0) * A(sin(t * 0.7) * 8, t * 30 % 360, 0)
		p.fish = A(0, t * 45 % 360, 0)
		return sin(t * 1.2) * 0.06 * calm, 0
	end,
	SeaDragonKing = function(t, w, p, g)
		-- He rides his whirlpool. A turn runs up the coils, each a little later than the one below, so the body seems to
		-- wind through them; walking makes the same wave stronger and spins the pool up.
		local calm, spin = 1 - w, math.deg(g)
		local function wind(late: number): number
			return sin(t * 0.9 - late) * 4 * calm + sin(g - late) * 9 * w
		end
		p.pool, p.waves = A(0, (-t * 14 - spin * 0.3) % 360, 0), T(0, sin(t * 1.6) * 0.35, 0) * A(0, (-t * 22 - spin * 0.4) % 360, 0)
		p.pearl = T(0, sin(t * 1.1) * 0.35, 0) * A(0, t * 24 % 360, 0)
		p.coilA, p.coilB, p.coilC = A(0, wind(0), 0), A(0, wind(0.9), 0), A(0, wind(1.8), 0)
		p.tail = A(sin(t * 1.3) * 5, 0, sin(t * 1.3 + 0.8) * 7 * calm + sin(g + 0.9) * w * 12)
		-- the head keeps looking ahead whatever the coils do
		local turned = wind(0) + wind(0.9) + wind(1.8)
		p.chest = A(sin(t * 0.8) * 2 - w * 5, -turned * 0.4, sin(t * 0.9 - 2.4) * 2 * calm + sin(g - 2.4) * w * 4)
		p.neck = A(sin(t * 0.8 + 0.7) * 4, -turned * 0.3 + sin(t * 0.45) * 6 * calm, sin(t * 0.6) * 3 - sin(g - 2.4) * w * 3)
		p.head = A(3 + sin(t * 0.8 + 1.4) * 5 + w * 4, -turned * 0.3 + sin(t * 0.45 + 0.6) * 9 * calm, sin(t * 0.7) * 4)
		-- modelled roaring, so at rest it is held half shut
		p.jaw = A(7 + sin(t * 0.8) * 2 - 14 * math.max(0, sin(t * 0.55)) ^ 4)
		p.mane = A(sin(t * 1.2) * 4 - w * 4, sin(t * 0.9) * 4, 0)
		p.whiskR, p.whiskL = A(sin(t * 1.4) * 6, sin(t * 1.1) * 7, sin(t * 1.4) * 7), A(sin(t * 1.4 + 0.5) * 6, -sin(t * 1.1 + 0.5) * 7, -sin(t * 1.4 + 0.5) * 7)
		local flick = math.max(0, sin(t * 1.5)) ^ 8
		p.earR, p.earL = A(0, -6 - flick * 16, 0), A(0, 6 + flick * 16, 0)
		local pull = sin(g) * w * 14
		p.armR, p.armL = A(sin(t * 0.9) * 6 + pull, 0, 4 + sin(t * 0.8) * 5), A(sin(t * 0.9 + 1) * 6 - pull, 0, -4 - sin(t * 0.8 + 1) * 5)
		p.foreR, p.foreL = A(sin(t * 1.1) * 8, 0, sin(t * 0.9 + 0.5) * 6), A(sin(t * 1.1 + 1.6) * 8, 0, -sin(t * 0.9 + 1.5) * 6)
		return 0, 0
	end,
	PearlCrab = function(t, w, p, g)
		crawl("PearlCrab", SIX, w, g, p)
		for i, item in SIX do
			p[item[1]] *= A(0, 0, (1 - w) * sin(t * 1.4 + i) * 1.5)
		end
		p.body = A(sin(t * 1.4) * 1.5 * (1 - w))
		p.house = A(0, 0, -w * sin(g - 0.5) * 5 + sin(t * 1.1) * 1.5)
		p.pearl = T(0, sin(t * 1.8) * 0.12, 0) * A(0, t * 40 % 360, 0)
		-- two quick snaps, then a pause
		local snap = math.max(0, sin(t * 0.9)) ^ 4 * math.max(0, sin(t * 9)) * (1 - w)
		p.armR, p.armL = A(sin(t * 1.4) * 5 + w * sin(g) * 5, sin(t * 0.8) * 6, 0), A(sin(t * 1.4 + 1) * 6 - w * sin(g) * 5, -sin(t * 0.8 + 0.6) * 6, 0)
		p.clawR, p.clawL = A(0, 0, 10 + sin(t * 1.4) * 5 - snap * 26), A(0, 0, -10 - sin(t * 1.4 + 1) * 5 + snap * 26)
		p.eyeR, p.eyeL = A(sin(t * 1.2) * 7, sin(t * 0.6) * 14, -sin(t * 0.9) * 6), A(sin(t * 1.2 + 0.8) * 7, sin(t * 0.6) * 14, sin(t * 0.9) * 6)
		return 0, 0
	end,
	LanternFish = function(t, w, p, g)
		-- the swing starts at the nose and runs back to the tail fin
		local function wave(late: number): number
			return (1 - w) * 0.45 * sin(t * 1.8 - late) + w * sin(g - late)
		end
		local row = (1 - w) * sin(t * 2.2) + w * sin(g)
		p.body = A(sin(t * 1.1) * 2 - w * 3, wave(0) * 6, sin(t * 0.8) * 2)
		p.tailA = A(0, wave(0.9) * 20, 0)
		p.tailB = A(0, wave(1.8) * 30, 0)
		p.sail = A(0, 0, wave(0.6) * 7)
		p.finR, p.finL = A(0, -w * 14, row * 18 - 4), A(0, w * 14, -row * 18 + 4)
		p.footR, p.footL = A(sin(t * 2.6) * 12 - w * 18, 0, 5), A(sin(t * 2.6 + 1.4) * 12 - w * 18, 0, -5)
		p.rod = A(sin(t * 1.3) * 3 - w * 4, wave(0.5) * -4, 0)
		p.lamp = A(sin(t * 1.3 + 0.9) * 8 + w * 10, 0, wave(1) * 10)
		p.fry = A(0, t * 70 % 360, 0)
		-- a slow gape, then a snap shut
		p.jaw = A(-3 - 15 * math.max(0, sin(t * 0.8)) ^ 3 * (1 - w) - w * 2 * sin(t * 3))
		return sin(t * 1.5) * 0.35 + 0.15, 0
	end,
	SeaHorse = function(t, w, p, g)
		-- it swims upright: the back fin whirs, the wings row, and the wound tail follows
		local row = (1 - w) * sin(t * 1.6) + w * sin(g)
		p.body = A(sin(t * 1.2) * 2 - w * 13, sin(t * 0.8) * 4, sin(t * 0.9) * 2 + w * row * 2)
		p.neck = A(sin(t * 1.2 + 0.6) * 4 + w * 6, sin(t * 0.6) * 8 * (1 - w), 0)
		-- a proud toss of the head now and then
		local toss = math.max(0, sin(t * 0.7)) ^ 8 * (1 - w)
		p.head = A(sin(t * 1.2 + 1.2) * 4 + toss * 16 + w * 5, sin(t * 0.6 + 0.4) * 12 * (1 - w), sin(t * 0.75) * 4)
		p.earR, p.earL = A(0, sin(t * 2.4) * 10, 0), A(0, -sin(t * 2.4 + 0.5) * 10, 0)
		p.wingR, p.wingL = A(0, -row * (10 + w * 14), row * (10 + w * 12)), A(0, row * (10 + w * 14), -row * (10 + w * 12))
		p.sail = A(0, sin(t * 9) * (6 + w * 8), 0)
		p.tailA = A(sin(t * 1.2 - 0.7) * 5 - w * (8 - row * 6), 0, sin(t * 0.9 - 0.6) * 4)
		p.tailB = A(sin(t * 1.2 - 1.4) * 6 - w * (6 - row * 7), 0, sin(t * 0.9 - 1.2) * 5)
		p.pearl = A(0, t * 30 % 360, 0)
		return sin(t * 1.6) * 0.3 + 0.3 + w * (0.4 + row * 0.25), 0
	end,
	LionDog = function(t, w, p, g)
		local bob = legs("LionDog", PAIRS, w, g, p)
		-- at rest one paw lies on the ball and rocks it; walking, he pushes it along in front of that paw
		local rock = sin(t * 1.1) * 4
		p.legFR *= A((1 - w) * (82 + rock))
		p.shinFR = (p.shinFR or CFrame.identity) * A(-(1 - w) * (74 + rock))
		p.ball = T(0, 0, -w * (2.6 + sin(g) * 0.3)) * A(-math.deg(g * 1.2) - (1 - w) * rock * 3)
		p.body = A(w * sin(g * 2) * 1.5, 0, w * sin(g) * 2)
		p.head = A(sin(t * 1.1) * 3 + w * sin(g * 2) * 2, sin(t * 0.5) * 16 * (1 - w), sin(t * 0.7) * 5 * (1 - w))
		p.jaw = A(-4 - 7 * math.max(0, sin(t * 1.6)) ^ 2)
		p.tail = A(sin(t * 1.7) * 5, sin(t * 2.4) * 16, 0)
		return bob, 0
	end,
	HeavenGuard = function(t, w, p, g)
		local s = sweep(g)
		p.torso = A(sin(t * 1.1) * 1.5 - w * 3, w * s * 6, 0)
		p.head = A(sin(t * 1.1 + 1) * 2 + w * 3, sin(t * 0.45) * 20 * (1 - w), 0)
		p.plume = A(sin(t * 1.5) * 5 + w * 6, 0, sin(t * 1.1) * 5)
		-- the forearms turn back what the arms do, so that the halberd and the gate stay upright
		local lift = math.max(0, sin(t * 0.8)) ^ 10 * (1 - w)
		p.armR, p.armL = T(0, lift * 0.9 + w * 0.5, 0) * A(w * s * 10, 0, 3), A(sin(t * 1.1) * 2 - w * s * 6, 0, -3)
		p.foreR, p.foreL = A(-w * s * 10, 0, -3), A(-sin(t * 1.1) * 2 + w * s * 6, 0, 3)
		p.gate = A(0, sin(t * 0.7) * 3, w * s * 2)
		p.ribbonR, p.ribbonL = A(sin(t * 1.4) * 6 - w * 10, sin(t * 0.9) * 8, 0), A(sin(t * 1.4 + 1) * 6 - w * 10, -sin(t * 0.9 + 1) * 8, 0)
		return legs("HeavenGuard", TWO, w, g, p), 0
	end,
	StarEmperor = function(t, w, p, g)
		-- the sky in his robe turns, the near stars faster than the far ones
		p.starsA, p.starsB = A(0, t * 9 % 360, 0), A(0, -t * 5 % 360, 0)
		p.ringA, p.ringB = A(0, 0, t * 12 % 360), A(0, sin(t * 0.5) * 14, 0) * A(0, 24, 0) * A(0, 0, -t * 20 % 360) * A(0, -24, 0)
		p.crownStar = T(0, sin(t * 1.4) * 0.5, 0) * A(0, t * 40 % 360, 0)
		p.galaxy = T(0, sin(t * 1.2) * 0.5, 0) * A(-50) * A(0, -t * 50 % 360, 0) * A(50)
		p.moons = T(0, sin(t * 1.2 + 1.5) * 0.5, 0) * A(0, t * 34 % 360, 0)
		local s = sweep(g)
		-- the feet slide under the hem: legs that swing would come through the robe
		local up = cos(g)
		p.legL, p.legR = T(0, w * math.max(0, -up) * 0.9, w * s * 3), T(0, w * math.max(0, up) * 0.9, -w * s * 3)
		p.robe = A(-w * 0.6, w * s * 3, sin(t * 0.7) * 0.8 + w * s * 1.2)
		p.tabard = A(sin(t * 0.9) * 1 + w * (1 + math.abs(s) * 2), 0, sin(t * 0.7) * 1.5 - w * s * 2)
		p.torso = A(sin(t * 0.8) * 1.2, sin(t * 0.4) * 5 - w * s * 5, 0)
		p.head = A(-4 + sin(t * 0.8 + 1) * 3, sin(t * 0.45) * 12 * (1 - w * 0.6), sin(t * 0.6) * 2)
		p.beard = A(sin(t * 1.1) * 3 + 2 - w * 5, 0, sin(t * 0.9) * 4)
		-- one hand rises while the other sinks, as if weighing two skies
		local weigh = sin(t * 0.65)
		p.armR, p.armL = A(4 + weigh * 7 - w * s * 5, 0, 3 + weigh * 5), A(4 - weigh * 7 + w * s * 5, 0, -3 + weigh * 5)
		p.handR, p.handL = A(-4 - weigh * 7), A(-4 + weigh * 7)
		p.sashR, p.sashL = A(sin(t * 1.3) * 5 - w * 8, sin(t * 0.9) * 8, 0), A(sin(t * 1.3 + 1) * 5 - w * 8, -sin(t * 0.9 + 1) * 8, 0)
		return w * math.abs(s) * 0.4, 0
	end,
	CandleImp = function(t, w, p, g)
		-- a waddle: the wide dish swings from side to side, and the flame leans away from where he goes
		local s = sweep(g)
		p.body = A(sin(t * 1.6) * 2 * (1 - w) - w * 3, w * s * 9, sin(t * 0.9) * 2 * (1 - w) + w * sin(g) * 7)
		p.flame = A(sin(t * 5.3) * 5 + w * 14, 0, sin(t * 4.1) * 7 - w * sin(g) * 8)
		-- now and then he thumps the snuffer on the ground
		local thump = math.max(0, sin(t * 0.9)) ^ 6 * (1 - w)
		p.armR = T(0, thump * 1.1 * math.abs(sin(t * 7)), 0) * A(w * s * 10, 0, 3 + sin(t * 1.6) * 3)
		p.armL = A(sin(t * 1.6 + 1) * 8 - w * s * 18, 0, -6 - sin(t * 1.3) * 7)
		p.spark = T(0, sin(t * 2.3) * 0.3 + 0.2, 0) * A(sin(t * 6) * 6, 0, sin(t * 4.7) * 8)
		local bob = legs("CandleImp", TWO, w, g, p)
		-- his legs are so short that the usual lift would not show
		p.legL, p.legR = T(0, raised(g) * 0.4 * w, 0) * p.legL, T(0, raised(g + math.pi) * 0.4 * w, 0) * p.legR
		return bob, 0
	end,
	GraveToad = function(t, w, p, g)
		-- the wide feet stay flat: a leg moves along the belly instead of turning
		local half = (GAIT.GraveToad :: any).leg * sin(math.rad((GAIT.GraveToad :: any).swing * Tune.get("walkSwing")))
		for _, item in SPRAWL do
			local at = g + item[2]
			p[item[1]] = T(0, raised(at) * 0.8 * w, -sweep(at) * half * w) * A(raised(at) * w * 9)
		end
		local calm, breath = 1 - w, sin(t * 1.5)
		p.body = A(breath * calm * 1.5 - w * 2, w * sin(g) * 3, w * sin(g) * 2.5)
		-- the throat fills, then he croaks and everything on his back rattles
		local croak = math.max(0, sin(t * 0.75)) ^ 8 * calm
		p.sac = T(0, -croak * 0.35 - breath * 0.12, -croak * 0.75 - breath * 0.2)
		p.jaw = A(-croak * 13 * (0.6 + 0.4 * sin(t * 17)) - 1)
		p.graves = A(croak * sin(t * 19) * 1.6, 0, sin(t * 1.5 - 0.6) * 1 - w * sin(g - 0.5) * 3)
		p.lamp = A(sin(t * 1.9) * 9 + w * 8, 0, sin(t * 1.4) * 9 - w * sin(g - 0.8) * 13)
		return 0, 0
	end,
	Ferryman = function(t, w, p, g)
		-- the boat rides a swell nobody else can see; each stroke of the oar is one stride
		local calm = 1 - w
		local stroke = calm * 0.3 * sin(t * 1.1) + w * sin(g)
		p.boat = A(sin(t * 1.2) * 2.5 + w * cos(g) * 3, sin(t * 0.7) * 3 * calm + w * sin(g) * 2, sin(t * 0.9) * 3 - w * sin(g) * 3)
		p.mist = A(0, sin(t * 0.8) * 7, 0) * T(0, sin(t * 1.7) * 0.12, w * sin(g) * 0.4)
		p.robe = A(-w * 4 - stroke * 5, stroke * 9, sin(t * 0.9 + 1) * 1.5)
		p.head = A(sin(t * 1.0) * 3 + stroke * 4, -stroke * 7 + sin(t * 0.45) * 16 * calm, sin(t * 0.7) * 2)
		p.hem = A(sin(t * 1.6) * 4 - w * 5, sin(t * 1.1) * 5, sin(t * 1.3) * 3)
		p.oar = A(stroke * 13, stroke * 5, 0) * T(0, math.max(0, -cos(g)) * w * 0.8, 0)
		p.lamp = A(sin(t * 1.7) * 9 - w * cos(g) * 9, 0, sin(t * 1.3) * 11)
		p.jaw = A(-4 - 12 * math.max(0, sin(t * 0.8)) ^ 6 * (0.6 + 0.4 * sin(t * 14)))
		p.wispR, p.wispL = T(0, sin(t * 2.1) * 0.35, 0) * A(sin(t * 4) * 6 + w * 12, 0, sin(t * 3.1) * 7), T(0, sin(t * 2.1 + 2) * 0.35, 0) * A(sin(t * 4 + 1) * 6 + w * 12, 0, sin(t * 3.1 + 1) * 7)
		return 0.5 + sin(t * 1.2) * 0.3, 0
	end,
	SkullSpider = function(t, w, p, g)
		crawl("SkullSpider", EIGHT, w, g, p)
		local calm = 1 - w
		for i, item in EIGHT do
			-- standing, one leg after another feels about
			p[item[1]] *= A(0, 0, (if item[1]:sub(-1) == "R" then 1 else -1) * calm * math.max(0, sin(t * 0.9 + i * 2.4)) ^ 10 * 9)
		end
		p.body = T(0, sin(t * 1.4) * 0.25 * calm, 0) * A(sin(t * 1.1) * 2 * calm + w * sin(g * 2) * 1.5, sin(t * 0.5) * 7 * calm, sin(t * 0.8) * 1.5)
		p.jaw = A(-3 - 9 * math.max(0, sin(t * 0.7)) ^ 4 - math.max(0, sin(t * 0.7)) ^ 4 * sin(t * 21) * 3)
		p.abdomen = A(sin(t * 1.4 + 1) * 4 - w * 3, sin(t * 0.8) * 5 - w * sin(g) * 5, 0)
		p.cocoon = A(sin(t * 1.5) * 8 + w * 8, 0, sin(t * 1.2) * 9 + w * sin(g - 1) * 9)
		return 0, 0
	end,
	SoulWarden = function(t, w, p, g)
		-- no feet and no steps: he slides, and everything loose on him comes after
		local calm, sway = 1 - w, w * sin(g)
		p.robe = A(-w * 7 + sin(t * 1.0) * 1.2, sway * 4, sin(t * 0.8) * 1.5)
		p.trailR, p.trailL = A(sin(t * 1.5) * 7 - w * 14, sin(t * 1.1) * 6, 0), A(sin(t * 1.5 + 1) * 7 - w * 14, -sin(t * 1.1 + 1) * 6, 0)
		p.torso = A(sin(t * 1.0 + 0.5) * 2 - w * 3, sin(t * 0.5) * 6 * calm - sway * 5, 0)
		-- the head tips to one side, slowly, much too far
		local tip = math.max(0, sin(t * 0.55)) ^ 6 * calm
		p.head = A(w * 7 + sin(t * 1.0 + 1) * 2, sin(t * 0.5 + 0.6) * 9 * calm, tip * 24 + sin(t * 0.7) * 2)
		p.hat = A(sin(t * 1.1) * 1.5 + w * 3, 0, -tip * 7)
		p.charm = A(-math.abs(sin(t * 1.7)) * 6 - w * 9, 0, sin(t * 1.3) * 3)
		p.tongue = A(sin(t * 1.8) * 5 + w * 8, 0, sin(t * 1.4) * 9 - tip * 20)
		p.armR, p.armL = A(6 + sin(t * 1.0) * 5 + sway * 6, 0, 2 + sin(t * 0.9) * 3), A(8 + sin(t * 1.0 + 1.4) * 5 - sway * 6, 0, -2 - sin(t * 0.9 + 1) * 3)
		p.handR, p.handL = A(-4 - sin(t * 1.0) * 5), A(-6 - sin(t * 1.0 + 1.4) * 5)
		p.chainA, p.chainB = A(sin(t * 1.3) * 8 - w * 9 + sway * 7, 0, sin(t * 1.0) * 8), A(sin(t * 1.3 - 0.8) * 10 - w * 8 + w * sin(g - 0.8) * 8, 0, sin(t * 1.0 - 0.8) * 9)
		p.lamp = A(sin(t * 1.2) * 7 - w * 10, sin(t * 0.7) * 14, sin(t * 1.5) * 7)
		p.wisps = T(0, sin(t * 1.4) * 0.6, 0) * A(0, t * 38 % 360, 0)
		return sin(t * 1.3) * 0.35 + 0.5, 0
	end,
	SoulJudge = function(t, w, p, g)
		local calm, s = 1 - w, sweep(g)
		local bob = legs("SoulJudge", TWO, w, g, p)
		-- each hand that comes down pulls the rest of him over to its side
		p.root = A(sin(t * 0.8) * 0.8 - w * 1.5, w * s * 1.6, w * sin(g) * 1.2)
		p.smoke = A(sin(t * 1.1) * 2 - w * 5, sin(t * 0.7) * 9, sin(t * 0.9) * 2) * T(0, sin(t * 1.9) * 0.3, 0)
		p.spine = A(sin(t * 0.8 + 0.4) * 1.5, sin(t * 0.35) * 3 * calm + w * s * 2.5, w * sin(g) * 1.5)
		p.soulsA, p.soulsB = T(0, sin(t * 0.9) * 1, 0) * A(0, t * 32 % 360, 0), T(0, sin(t * 1.2 + 1) * 1.2, 0) * A(0, -t * 47 % 360, 0)
		p.robe = A(sin(t * 0.8 - 0.4) * 1 - w * 1.5, -w * s * 1.5, 0)
		p.drapeR, p.drapeL = A(sin(t * 1.1) * 6 - w * 9, sin(t * 0.8) * 6, 0), A(sin(t * 1.1 + 1) * 6 - w * 9, -sin(t * 0.8 + 1) * 6, 0)
		p.neck = A(sin(t * 0.7) * 2, sin(t * 0.38) * 9 * calm - w * s * 3, 0)
		p.head = A(sin(t * 0.7 + 0.8) * 3 - 2, sin(t * 0.38 + 0.4) * 12 * calm - w * s * 3, sin(t * 0.5) * 4)
		-- the verdict: the jaw drops, then rattles shut
		local verdict = math.max(0, sin(t * 0.6)) ^ 5
		p.jaw = A(-3 - verdict * 13 - verdict * sin(t * 18) * 2)
		p.hat = A(sin(t * 0.7 + 1.4) * 1, 0, 0)
		p.wingR, p.wingL = A(0, 0, sin(t * 1.3) * 4 + w * sin(g * 2) * 3), A(0, 0, -sin(t * 1.3) * 4 - w * sin(g * 2) * 3)
		p.beads = A(sin(t * 0.8 - 0.8) * 2 + w * sin(g * 2) * 1.5, 0, sin(t * 0.6) * 1.5)
		p.scroll = T(0, sin(t * 0.7) * 0.8, 0) * A(sin(t * 0.5) * 1.5, sin(t * 0.4) * 12, sin(t * 0.6) * 1.5)
		return bob, 0
	end,
	PlanetSnail = function(t, w, p, g)
		-- it pulls itself along: the neck reaches out, the world on its back rolls after it
		local reaching = w * sin(g) + (1 - w) * 0.35 * sin(t * 1.1)
		p.neck = T(0, -reaching * 0.12, -reaching * 0.5) * A(-reaching * 7 - w * 3, sin(t * 0.55) * 16 * (1 - w), sin(t * 0.8) * 3)
		p.shell = T(0, 0, reaching * 0.25) * A(sin(t * 1.1 - 0.5) * 2 - w * cos(g) * 4, 0, sin(t * 0.9) * 2)
		-- turning about the leaning axis of the planet
		local lean = A(16, 0, -20)
		p.planet, p.ring = lean * A(0, t * 26 % 360, 0) * lean:Inverse(), lean * A(0, -t * 40 % 360, 0) * lean:Inverse()
		p.moon = A(-28, 0, 14) * A(0, t * 55 % 360, 0) * A(-28, 0, 14):Inverse()
		-- now and then an eye goes for a look round by itself
		local peek = math.max(0, sin(t * 0.7)) ^ 4 * (1 - w)
		p.eyeR = A(sin(t * 1.3) * 7 - peek * 16, sin(t * 0.9) * 14, -6 * sin(t * 1.1) - peek * 12)
		p.eyeL = A(sin(t * 1.3 + 1.4) * 7, sin(t * 0.9 + 1) * 14, 6 * sin(t * 1.1 + 0.8))
		return 0, 0
	end,
	MoonMoth = function(t, w, p, g)
		local rate = t * 5.2
		local beat = sin(rate)
		p.wingR, p.wingL = A(0, beat * 27 + 8, beat * 7), A(0, -beat * 27 - 8, -beat * 7)
		p.lowR, p.lowL = A(0, sin(rate - 0.7) * 20 + 6, sin(rate - 0.7) * 6), A(0, -sin(rate - 0.7) * 20 - 6, -sin(rate - 0.7) * 6)
		p.body = A(-w * 14 + sin(t * 1.1) * 3, sin(t * 0.7) * 8 * (1 - w), sin(t * 0.9) * 4 + w * sin(g) * 6)
		p.head = A(w * 9 + sin(t * 1.4) * 4, sin(t * 0.8) * 14 * (1 - w), 0)
		p.antR, p.antL = A(sin(t * 2.6) * 6, 0, sin(t * 2.1) * 7), A(sin(t * 2.6 + 0.8) * 6, 0, -sin(t * 2.1 + 0.8) * 7)
		p.tail = A(w * 22 + sin(t * 1.7) * 7, 0, sin(t * 1.2) * 5)
		p.legs = A(sin(t * 3.1) * 6 + w * 16, 0, 0)
		return 1.4 + sin(t * 1.5) * 0.6 - beat * 0.28, 0
	end,
	StarStag = function(t, w, p, g)
		local calm = 1 - w
		local bob = legs("StarStag", PAIRS, w, g, p)
		p.body = A(w * sin(g * 2) * 1.2, 0, 0)
		-- it lowers its head to the ground it once came from, then looks up again
		local graze = math.max(0, sin(t * 0.5)) ^ 5 * calm
		p.neck = A(-graze * 52 + sin(t * 0.9) * 2 + w * (sin(g * 2) * 3 - 5), sin(t * 0.4) * 8 * calm, 0)
		p.head = A(graze * 18 + sin(t * 0.9 + 0.7) * 3 - w * sin(g * 2) * 3, sin(t * 0.4 + 0.3) * 14 * calm * (1 - graze), sin(t * 0.6) * 3)
		p.hornR, p.hornL = A(0, 0, sin(t * 1.3) * 1.2), A(0, 0, -sin(t * 1.3) * 1.2)
		local flick = math.max(0, sin(t * 1.7)) ^ 10
		p.earR, p.earL = A(0, -flick * 24, sin(t * 0.9) * 6), A(0, flick * 24, -sin(t * 0.9) * 6)
		p.mane = A(sin(t * 1.6) * 3 - w * 5, sin(t * 1.9) * 5, 0)
		p.tail = A(sin(t * 1.4) * 6 + w * 8, sin(t * 1.8) * 15, 0)
		local tilt = A(-16)
		p.halo = tilt * A(0, 0, t * 24 % 360) * tilt:Inverse()
		return bob, 0
	end,
	EclipseKeeper = function(t, w, p, g)
		-- nothing about him hurries; only the fire behind his head does
		local calm, sway = 1 - w, w * sin(g)
		p.body = A(sin(t * 0.9) * 1.5 - w * 9, sin(t * 0.35) * 6 * calm, sin(t * 0.6) * 1.5 + sway * 2)
		p.hem = A(sin(t * 1.3) * 5 - w * 13, sin(t * 0.8) * 6, sin(t * 1.0) * 4)
		p.head = A(sin(t * 0.9 + 0.6) * 2 + w * 7, sin(t * 0.4) * 10 * calm, sin(t * 0.5) * 3)
		p.corona = A(0, 0, t * 14 % 360)
		-- the sun goes up as the moon goes down
		local weigh = sin(t * 0.7)
		p.upR, p.upL = A(-w * 4, 0, weigh * 8), A(-w * 4, 0, weigh * 8)
		p.sleeveR, p.sleeveL = A(sin(t * 1.2) * 5 - w * 14, 0, -weigh * 7), A(sin(t * 1.2 + 1) * 5 - w * 14, 0, -weigh * 7)
		p.sun = T(0, sin(t * 1.6) * 0.25, 0) * A(0, 0, sin(t * 0.8) * 20)
		p.moonE = T(0, sin(t * 1.6 + 1.8) * 0.25, 0) * A(0, 0, sin(t * 0.9) * 16)
		p.sashR, p.sashL = A(sin(t * 1.3) * 6 - w * 12, sin(t * 0.9) * 7, 0), A(sin(t * 1.3 + 1) * 6 - w * 12, -sin(t * 0.9 + 1) * 7, 0)
		p.orbit = A(sin(t * 0.6) * 6, t * 26 % 360, sin(t * 0.5) * 5)
		p.rock = T(0, sin(t * 1.1) * 0.3, 0) * A(0, -t * 17 % 360, 0)
		return 0.9 + sin(t * 0.9) * 0.4, 0
	end,
	NovaSamurai = function(t, w, p, g)
		local s, calm = sweep(g), 1 - w
		p.torso = A(sin(t * 1.2) * 1.5 - w * 4, w * s * 7, 0)
		p.head = A(sin(t * 1.2 + 1) * 2 + w * 4, sin(t * 0.45) * 18 * calm, 0)
		-- the star that fell in still turns
		local face = A(66, 0, 18)
		p.disc = face * A(0, t * 160 % 360, 0) * face:Inverse()
		p.halo = A(0, 0, t * 18 % 360)
		p.capeR, p.capeL = A(sin(t * 1.3) * 3 - w * (11 + sin(g * 2) * 4), sin(t * 0.9) * 3, 0), A(sin(t * 1.3 + 0.8) * 3 - w * (11 + sin(g * 2) * 4), -sin(t * 0.9 + 0.8) * 3, 0)
		-- standing, he crosses the blades once in a while and lets them ring
		local cross = math.max(0, sin(t * 0.6)) ^ 8 * calm
		p.armR, p.armL = A(w * s * 16 + sin(t * 1.2) * 3 + cross * 22, 0, 7 - cross * 6), A(-w * s * 16 + sin(t * 1.2 + 0.6) * 3 + cross * 22, 0, -7 + cross * 6)
		p.foreR, p.foreL = A(8 + sin(t * 1.2) * 3 + cross * 14, cross * 34, 0), A(8 + sin(t * 1.2 + 0.6) * 3 + cross * 14, -cross * 34, 0)
		return legs("NovaSamurai", TWO, w, g, p), 0
	end,
	StarWhale = function(t, w, p, g)
		-- one slow wave runs from the sea of stars up to the brow, and the wings answer it
		local calm = 1 - w
		local function wave(late: number): number
			return calm * sin(t * 0.8 - late) + w * sin(g - late)
		end
		p.pool, p.spray = A(0, -t * 16 % 360, 0), T(0, sin(t * 1.1) * 1, 0) * A(0, t * 11 % 360, 0)
		p.low = A(wave(0) * 1.6, 0, sin(t * 0.5) * 1.2)
		p.mid = A(wave(0.6) * 2.4 - w * 2, sin(t * 0.33) * 5 * calm, sin(t * 0.5 - 0.6) * 1.6)
		p.head = A(wave(1.2) * 3.4 - w * 3, sin(t * 0.33 + 0.5) * 9 * calm, sin(t * 0.5 - 1.2) * 2.2)
		p.crown = T(0, sin(t * 0.9) * 0.6, 0) * A(-24, 0, 0) * A(0, t * 22 % 360, 0) * A(24, 0, 0)
		local beat = wave(1.6)
		p.wingAR, p.wingAL = A(beat * 5, beat * -7, beat * 11), A(beat * 5, beat * 7, -beat * 11)
		local tip = wave(2.4)
		p.wingBR, p.wingBL = A(tip * 4, tip * -9, tip * 15), A(tip * 4, tip * 9, -tip * 15)
		p.finR, p.finL = A(wave(1) * 12, 0, 6 + wave(1.8) * 9), A(wave(1.3) * 12, 0, -6 - wave(2.1) * 9)
		p.fluke = A(wave(3) * 11, sin(t * 0.7) * 6, sin(t * 0.6) * 4)
		p.calfA = T(0, sin(t * 0.9) * 2, 0) * A(0, -t * 23 % 360, 0)
		p.calfB = T(0, sin(t * 0.8 + 2) * 2, 0) * A(0, -t * 31 % 360, 0)
		return 0, 0
	end,
	SnowMonkey = function(t, w, p, g)
		-- he would rather not get out, so the tub waddles
		local calm = 1 - w
		p.tub = A(-w * 3, w * sweep(g) * 8, sin(t * 0.9) * 1.5 * calm + w * sin(g) * 6)
		p.body = T(0, sin(t * 1.3) * 0.12 - 0.05, 0) * A(sin(t * 1.3) * 2, 0, sin(t * 0.8) * 3 * calm - w * sin(g) * 5)
		p.head = A(sin(t * 1.3 + 0.6) * 4 - 3 * calm, sin(t * 0.5) * 14 * calm, sin(t * 0.7) * 5)
		p.towel = A(sin(t * 1.3 + 1) * 2, sin(t * 0.7) * 5, -sin(t * 0.7) * 4)
		-- a ladle of hot water over the head, once in a while
		local pour = math.max(0, sin(t * 0.55)) ^ 6 * calm
		p.armR = A(sin(t * 1.3) * 4 + pour * 42, pour * 16, 0)
		p.ladle = A(pour * 24, 0, -pour * 18)
		p.armL = A(sin(t * 1.1 + 1) * 5, 0, -4 - sin(t * 1.4) * 6)
		p.steam = T(0, sin(t * 1.2) * 0.25, 0) * A(w * 12, sin(t * 0.6) * 9, sin(t * 0.9) * 4)
		p.duck = T(0, sin(t * 2.1) * 0.08, 0) * A(0, sin(t * 0.7) * 26, sin(t * 2.1 + 0.5) * 7)
		local bob = legs("SnowMonkey", TWO, w, g, p)
		p.legL, p.legR = T(0, raised(g) * 0.35 * w, 0) * p.legL, T(0, raised(g + math.pi) * 0.35 * w, 0) * p.legR
		return bob, 0
	end,
	TuskSeal = function(t, w, p, g)
		-- the flippers row him along on his belly, the rest of him rolls after
		local calm = 1 - w
		local half = (GAIT.TuskSeal :: any).leg * sin(math.rad((GAIT.TuskSeal :: any).swing * Tune.get("walkSwing")))
		for _, item in FRONT do
			local at = g + item[2]
			p[item[1]] = T(0, raised(at) * 0.9 * w, -sweep(at) * half * w) * A(0, 0, (if item[1]:sub(-1) == "R" then 1 else -1) * raised(at) * w * 8)
		end
		p.body = A(sin(t * 1.1) * 1 * calm + w * sin(g * 2) * 2, w * sin(g) * 4, w * sin(g) * 5)
		-- he throws his head back and barks
		local bark = math.max(0, sin(t * 0.7)) ^ 8 * calm
		p.chest = A(sin(t * 1.1 + 0.4) * 2 + bark * 9, sin(t * 0.5) * 6 * calm, 0)
		p.head = A(sin(t * 1.1 + 0.9) * 3 + bark * 16 + w * sin(g * 2 - 0.6) * 4, sin(t * 0.5 + 0.4) * 13 * calm, sin(t * 0.8) * 3)
		p.jaw = A(-2 - bark * 17 * (0.6 + 0.4 * sin(t * 15)))
		p.bell = A(sin(t * 2.4) * 7 + w * sin(g * 2 - 1) * 14, 0, sin(t * 2.0) * 7 + w * sin(g - 0.8) * 12)
		p.tail = A(sin(t * 1.4) * 5, sin(t * 1.0) * 11 + w * sin(g - 1.2) * 14, 0)
		p.pack = A(0, 0, -w * sin(g - 0.5) * 3)
		return 0, 0
	end,
	FrostOwl = function(t, w, p, g)
		local calm = 1 - w
		p.body = A(w * -4 + sin(t * 1.1) * 1, w * sweep(g) * 6, w * sin(g) * 7)
		-- an owl turns its head, holds it there, and turns it back
		local look = math.clamp(sin(t * 0.5) * 2.4, -1, 1)
		p.head = A(sin(t * 1.1 + 0.5) * 2 + w * 3, look * 52 * calm, math.max(0, sin(t * 0.37)) ^ 6 * 24 * calm - w * sin(g) * 4)
		p.mask = T(0, 0, sin(t * 1.1) * -0.05)
		local ruffle = math.max(0, sin(t * 0.62)) ^ 10 * calm
		p.wingR, p.wingL = A(w * 8, ruffle * 14, 3 + sin(t * 1.1) * 2 + ruffle * 26 + w * 9), A(w * 8, -ruffle * 14, -3 - sin(t * 1.1) * 2 - ruffle * 26 - w * 9)
		p.tipR, p.tipL = A(0, 0, sin(t * 1.1 - 0.5) * 2 + ruffle * 16), A(0, 0, -sin(t * 1.1 - 0.5) * 2 - ruffle * 16)
		p.tail = A(sin(t * 1.3) * 4 + w * sin(g * 2) * 5, 0, 0)
		return legs("FrostOwl", TWO, w, g, p), 0
	end,
	LanternYeti = function(t, w, p, g)
		local s, calm = sweep(g), 1 - w
		p.torso = A(sin(t * 1.1) * 2 - w * 5, w * s * 8, w * s * 3)
		p.head = A(sin(t * 1.1 + 0.8) * 3 + w * 4, sin(t * 0.42) * 22 * calm, sin(t * 0.6) * 3)
		p.jaw = A(-2 - 12 * math.max(0, sin(t * 0.65)) ^ 6 * (0.7 + 0.3 * sin(t * 13)))
		-- the arm with the lamp keeps it upright; now and then he lifts it to see who is there
		local lift = math.max(0, sin(t * 0.52)) ^ 6 * calm
		p.armR = T(0, lift * 0.7 + w * 0.5, 0) * A(w * s * 9 + lift * 12, 0, 3)
		p.foreR = A(-w * s * 9 - lift * 12, 0, -3)
		p.lamp = A(sin(t * 1.7) * 8 - w * 7 + w * sin(g * 2) * 8, sin(t * 0.8) * 18, sin(t * 1.4) * 8)
		p.armL, p.foreL = A(-w * s * 24 + sin(t * 1.1 + 1) * 3, 0, -5 - sin(t * 1.1) * 2), A(14 + sin(t * 1.1 + 1.4) * 5)
		p.cloak = A(sin(t * 1.2) * 2 - w * (7 + sin(g * 2) * 3), 0, sin(t * 0.9) * 1.5)
		return legs("LanternYeti", TWO, w, g, p), 0
	end,
	SnowMaiden = function(t, w, p, g)
		local calm, sway = 1 - w, w * sin(g)
		p.robe = A(-w * 8 + sin(t * 0.9) * 1, sway * 4, sin(t * 0.7) * 1.5)
		p.hem = A(sin(t * 1.3) * 5 - w * 12, sin(t * 0.9) * 6, sin(t * 1.1) * 4)
		p.torso = A(sin(t * 0.9 + 0.5) * 1.5 + w * 2, sin(t * 0.45) * 7 * calm - sway * 4, sin(t * 0.7 + 0.5) * 2)
		p.head = A(sin(t * 0.9 + 1) * 3 + w * 5, sin(t * 0.45 + 0.5) * 12 * calm, sin(t * 0.55) * 7)
		p.hair = A(-math.abs(sin(t * 0.8)) * 4 - w * 16, sin(t * 1.1) * 6, sin(t * 0.9) * 5)
		p.lockR, p.lockL = A(sin(t * 1.4) * 4 - w * 9, 0, sin(t * 1.2) * 4), A(sin(t * 1.4 + 0.8) * 4 - w * 9, 0, sin(t * 1.2 + 0.8) * 4)
		-- she turns the parasol, and the fringe of ice swings out
		p.armR = A(sin(t * 0.9) * 3, 0, sin(t * 0.8) * 2)
		local lean = A(6, 0, -7)
		p.shade = lean * A(0, t * 34 % 360, 0) * lean:Inverse()
		p.fringe = T(0, sin(t * 2.2) * 0.06, 0)
		p.armL = A(8 + sin(t * 0.7) * 8, sin(t * 0.6) * 7, -5 - sin(t * 0.7 + 0.6) * 6)
		p.sleeveR, p.sleeveL = A(sin(t * 1.2) * 6 - w * 14, 0, sin(t * 1.0) * 5), A(sin(t * 1.2 + 1) * 6 - w * 14, 0, -sin(t * 1.0 + 1) * 5)
		p.bow = A(sin(t * 1.3) * 4 - w * 8, 0, sin(t * 0.9) * 3)
		p.flakes = T(0, sin(t * 0.6) * 0.8, 0) * A(sin(t * 0.5) * 6, -t * 32 % 360, 0)
		return sin(t * 1.1) * 0.35 + 0.35, 0
	end,
	GlacierMammoth = function(t, w, p, g)
		local calm, s = 1 - w, sweep(g)
		local bob = legs("GlacierMammoth", PAIRS, w, g, p)
		p.body = A(w * sin(g * 2) * 0.8, 0, w * sin(g) * 1.2)
		p.head = A(sin(t * 0.6) * 2 + w * sin(g * 2 - 0.5) * 2.5, sin(t * 0.33) * 8 * calm - w * s * 2, sin(t * 0.45) * 2 - w * sin(g) * 1.5)
		-- the trunk swings low, then goes up for a long call
		local call = math.max(0, sin(t * 0.42)) ^ 6 * calm
		local swing = sin(t * 0.7) * 6 + w * sin(g) * 6
		p.trunkA = A(sin(t * 0.8) * 3 + call * 38, swing * 0.4, swing)
		p.trunkB = A(sin(t * 0.8 - 0.6) * 4 + call * 44, 0, swing * 1.1)
		p.trunkC = A(sin(t * 0.8 - 1.2) * 6 + call * 40, 0, swing * 1.2)
		p.earR, p.earL = A(0, -math.max(0, sin(t * 0.9)) ^ 3 * 26 - w * 6, 0), A(0, math.max(0, sin(t * 0.9 + 0.3)) ^ 3 * 26 + w * 6, 0)
		p.skirt = A(-w * 1.5, w * sin(g - 0.6) * 1.5, sin(t * 0.8) * 0.8 - w * sin(g - 0.6) * 2)
		p.tail = A(sin(t * 0.9) * 4 + w * 5, 0, sin(t * 1.1) * 13)
		p.palace = A(0, 0, -w * sin(g - 0.3) * 0.8)
		p.aurora = A(sin(t * 0.8) * 4, sin(t * 0.55) * 11, sin(t * 0.7) * 5)
		return bob, 0
	end,
	UmbrellaImp = function(t, w, p, g)
		-- one foot, so it hops; the canopy opens a little in the air and shuts when it lands
		local calm = 1 - w
		local step = g / (2 * math.pi) % 1
		local flying = step < HOP
		local air = if flying then sin(step / HOP * math.pi) * w else 0
		local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
		local slide = (1 - HOP) / 2 * (GAIT.UmbrellaImp.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
		p.leg = T(0, 0, slide) * A(-push * 13 * air + sin(t * 1.2) * 1.5 * calm, 0, sin(t * 0.9) * 2 * calm)
		p.canopy = T(0, air * 0.5 - (w - air) * 0.25 + sin(t * 2.0) * 0.06 * calm, slide) * A(push * 9 - w * 5 + sin(t * 1.2) * 2 * calm, sin(t * 0.7) * 12 * calm, sin(t * 0.9 + 0.5) * 4 * calm)
		-- the eye wanders, and blinks when it has seen enough
		p.eye = A(sin(t * 0.8) * 9, sin(t * 0.55) * 16, 0)
		local blink = math.max(0, sin(t * 1.1)) ^ 24
		p.lid = T(0, -blink * 1.3, -blink * 0.25)
		p.tongue = A(sin(t * 2.3) * 7 - push * 26 - w * 8, 0, sin(t * 1.7) * 9)
		p.armR, p.armL = A(sin(t * 1.4) * 6, 0, 6 + sin(t * 1.6) * 8 + air * 22), A(sin(t * 1.4 + 1) * 6, 0, -6 - sin(t * 1.6 + 1) * 8 - air * 22)
		p.lamp = A(sin(t * 1.9) * 9 - push * 20, 0, sin(t * 1.5) * 10 - air * 14)
		p.charms = T(0, sin(t * 2.6) * 0.05 + air * 0.35, 0)
		return air * 2.4, 0
	end,
	DrumTanuki = function(t, w, p, g)
		-- three beats and a rest, walking or not
		local calm = 1 - w
		local bar = t * 0.46 % 1
		local on = if bar < 0.75 then bar * 4 % 1 else 1
		local hit = if bar < 0.75 then math.max(0, 1 - on * 3.2) else 0
		local right = math.floor(bar * 4) % 2 == 0
		local wind = if bar < 0.75 then math.max(0, sin((on - 0.35) / 0.65 * math.pi)) else 0
		p.body = A(sin(t * 1.1) * 1.5 - w * 3, w * sweep(g) * 7, sin(t * 0.9) * 2 * calm + w * sin(g) * 5)
		p.drum = T(0, 0, hit * 0.14)
		local nextRight = not right
		p.armR = A((if nextRight then wind * 20 else 0) + sin(t * 1.1) * 2, -(if nextRight then wind * 18 else 0), 0)
		p.armL = A((if right then wind * 20 else 0) + sin(t * 1.1) * 2, if right then wind * 18 else 0, 0)
		p.head = A(sin(t * 1.1 + 0.6) * 3 - hit * 4, sin(t * 0.5) * 12 * calm, (if right then 1 else -1) * hit * 3 + sin(t * 0.8) * 4)
		p.earR, p.earL = A(0, 0, -hit * 5 - math.max(0, sin(t * 2.1)) ^ 12 * 16), A(0, 0, hit * 5 + math.max(0, sin(t * 1.8 + 1)) ^ 12 * 16)
		p.leaf = A(sin(t * 1.6) * 5 + hit * 5, sin(t * 0.8) * 8, 0)
		p.tail, p.tailB = A(sin(t * 1.5) * 5, sin(t * 1.9) * 12, 0), A(sin(t * 1.5 - 0.7) * 7, sin(t * 1.9 - 0.7) * 13, 0)
		p.hat = A(sin(t * 1.3) * 3 + w * sin(g * 2) * 5, 0, sin(t * 1.0) * 3)
		return legs("DrumTanuki", TWO, w, g, p), 0
	end,
	KoiKite = function(t, w, p, g)
		-- cloth in the wind: the wave starts at the ring and grows on its way to the tail
		local function wave(late: number): number
			return (1 - w) * 0.6 * sin(t * 2.0 - late) + w * sin(g * 2 - late)
		end
		p.head = A(sin(t * 0.9) * 3 - w * 4, wave(0) * 7, sin(t * 0.7) * 4)
		p.bodyA = A(wave(1.2) * 2, wave(0.9) * -10, 0)
		p.bodyB = A(wave(2.0) * 3, wave(1.8) * -15, 0)
		p.bodyC = A(wave(2.8) * 4, wave(2.7) * -19, 0)
		p.tail = A(wave(3.4) * 6, wave(3.6) * -24, sin(t * 1.3) * 6)
		p.sail = A(0, 0, wave(1.4) * 9)
		p.finR, p.finL = A(sin(t * 2.2) * 6, -8 + wave(0.6) * 12, 0), A(sin(t * 2.2) * 6, 8 + wave(0.6) * 12, 0)
		p.ribbon = A(sin(t * 1.8) * 4 - w * 5, 0, sin(t * 1.4) * 6)
		p.fry = T(0, sin(t * 0.8) * 0.8, 0) * A(0, -t * 40 % 360, 0)
		return sin(t * 1.1) * 0.7 + 0.4, 0
	end,
	MaskDancer = function(t, w, p, g)
		-- a dance with a turn in it: the skirt goes first, the faces go round the other way
		local calm, s = 1 - w, w * sin(g)
		local turn = t * 0.12 % 1
		local spin = if turn > 0.6 then (1 - cos((turn - 0.6) / 0.4 * math.pi)) * 180 else 0
		p.robe = A(-w * 5, (spin + sin(t * 1.3) * 10 * calm + s * 10) % 360, sin(t * 1.3) * 3 * calm + s * 4)
		p.hem = A(sin(t * 2.0) * 3 - w * 6, sin(t * 1.3 - 0.6) * 8, sin(t * 1.3 - 0.4) * 3)
		p.torso = A(sin(t * 1.3 + 0.5) * 3 + w * 2, sin(t * 1.3 + 0.8) * -9 * calm - s * 8, sin(t * 1.3 + 0.4) * -5 * calm - s * 3)
		p.head = A(sin(t * 2.6) * 3 + w * 3, sin(t * 1.3 + 0.3) * 11 * calm, sin(t * 1.3 + 1.0) * 9 * calm + s * 4)
		-- the mask slides down for a moment, but there is nothing behind it to see
		local slip = math.max(0, sin(t * 0.63)) ^ 14 * calm
		p.mask = T(slip * 0.9, -slip * 0.9, -slip * 0.5) * A(0, slip * 24, slip * -22)
		p.mane = A(-math.abs(sin(t * 1.3)) * 5 - w * 13, sin(t * 1.3 - 0.8) * 8, sin(t * 1.3 - 0.5) * 6)
		p.armR, p.armL = A(sin(t * 1.3) * 14, 0, 6 + sin(t * 1.3 + 0.4) * 17), A(-sin(t * 1.3) * 14, 0, -6 + sin(t * 1.3 + 0.4) * 17)
		p.fanR, p.fanL = A(sin(t * 2.6) * 11, sin(t * 1.3 + 1) * 18, sin(t * 1.3) * 12), A(sin(t * 2.6 + 1) * 11, sin(t * 1.3 + 1) * 18, sin(t * 1.3) * 12)
		p.sleeveR, p.sleeveL = A(sin(t * 1.3 - 0.8) * 12 - w * 9, 0, sin(t * 1.3 - 0.5) * 12), A(-sin(t * 1.3 - 0.8) * 12 - w * 9, 0, sin(t * 1.3 - 0.5) * 12)
		p.masks = T(0, sin(t * 0.9) * 0.6, 0) * A(sin(t * 0.7) * 5, -t * 30 % 360, sin(t * 0.6) * 5)
		p.petals = T(0, sin(t * 0.7) * 1, 0) * A(0, t * 25 % 360, 0)
		p.sashR, p.sashL = A(sin(t * 1.4) * 8 - w * 12, sin(t * 1.0) * 8, 0), A(sin(t * 1.4 + 1) * 8 - w * 12, -sin(t * 1.0 + 1) * 8, 0)
		-- quick small steps in tall sandals
		p.footR = T(0, math.max(0, sin(g * 2)) * 0.5 * w + math.max(0, sin(t * 2.6)) * 0.35 * calm, cos(g * 2) * 0.8 * w)
		p.footL = T(0, math.max(0, -sin(g * 2)) * 0.5 * w + math.max(0, -sin(t * 2.6)) * 0.35 * calm, -cos(g * 2) * 0.8 * w)
		return math.abs(sin(t * 2.6)) * 0.12 * calm, 0
	end,
	FireworkOni = function(t, w, p, g)
		local s, calm = sweep(g), 1 - w
		-- a laugh that shakes the whole of him
		local laugh = math.max(0, sin(t * 0.55)) ^ 6 * calm
		local ha = laugh * sin(t * 16)
		p.torso = A(sin(t * 1.2) * 2 - w * 5 + laugh * 5 + ha * 1.5, w * s * 6, w * s * 2)
		p.head = A(sin(t * 1.2 + 0.8) * 3 + w * 4 + laugh * 10 + ha * 2, sin(t * 0.45) * 17 * calm * (1 - laugh), sin(t * 0.7) * 4)
		p.jaw = A(-2 - laugh * 17 - ha * 4)
		p.hair = A(sin(t * 2.1) * 4 + w * 6, 0, sin(t * 1.7) * 4)
		-- one hand stays on the cannon, the other shows off the sparkler
		p.armR, p.foreR = A(sin(t * 1.2) * 1.5, 0, 0), A(-sin(t * 1.2) * 1.5, 0, 0)
		p.cannon = A(sin(t * 1.2) * 1.5 + ha * 0.8 + w * sin(g * 2) * 1.5, 0, 0)
		p.armL, p.foreL = A(-w * s * 20 + sin(t * 1.0) * 7 + laugh * 26, 0, -5 - sin(t * 1.1) * 4), A(12 + sin(t * 1.3) * 9 + laugh * 20, sin(t * 1.0) * 14, 0)
		p.spark = A(0, 0, t * 240 % 360)
		p.rockets = A(w * sin(g * 2) * 2 + ha, 0, -w * s * 2)
		p.coat = A(-w * (4 + sin(g * 2) * 2), w * -s * 2, 0)
		return legs("FireworkOni", TWO, w, g, p), 0
	end,
	FortuneCat = function(t, w, p, g)
		-- the wheels turn with the ground; everything on the float follows a little late
		local calm = 1 - w
		local roll = -math.deg(g) % 360
		p.wheelFR, p.wheelFL, p.wheelBR, p.wheelBL = A(roll), A(roll), A(roll), A(roll)
		p.float = A(w * sin(g * 4) * 0.5, 0, w * sin(g * 2) * 0.8 + sin(t * 0.7) * 0.3)
		p.body = A(sin(t * 0.9) * 0.8 - w * 1, sin(t * 0.4) * 3 * calm, sin(t * 0.7) * 1 - w * sin(g * 2 - 0.5) * 1.5)
		p.head = A(sin(t * 0.9 + 0.7) * 2, sin(t * 0.4 + 0.5) * 9 * calm, sin(t * 0.62) * 6)
		-- come here, come here: two waves, then a wait
		local beat = t * 0.4 % 1
		local call = if beat < 0.6 then (1 - cos(beat / 0.6 * math.pi * 4)) / 2 else 0
		p.arm, p.paw = A(call * -7 + sin(t * 0.9) * 1.5, 0, -call * 2), A(call * -40)
		p.coin = A(sin(t * 0.9) * 1.5, sin(t * 0.8) * 5, sin(t * 0.7) * 2)
		p.collar = A(sin(t * 0.9 + 0.3) * 1, 0, 0)
		p.bell = A(sin(t * 1.6) * 5 + w * sin(g * 4 - 0.6) * 4, 0, sin(t * 1.3) * 7 + w * sin(g * 2 - 0.8) * 5)
		local flick = math.max(0, sin(t * 1.3)) ^ 12
		p.earR, p.earL = A(0, -flick * 18, -flick * 6), A(0, math.max(0, sin(t * 1.1 + 2)) ^ 12 * 18, 0)
		p.whiskR, p.whiskL = A(0, sin(t * 1.9) * 3, sin(t * 2.3) * 3), A(0, -sin(t * 1.9 + 0.7) * 3, -sin(t * 2.3 + 0.7) * 3)
		p.crown = A(sin(t * 0.9 - 0.3) * 1.5, 0, -sin(t * 0.62 - 0.4) * 3) * A(0, t * 14 % 360, 0)
		p.tailR, p.tailL = A(sin(t * 0.9) * 4, sin(t * 0.8) * 8, sin(t * 0.7) * 6), A(sin(t * 0.9 + 1.2) * 4, -sin(t * 0.8 + 1.2) * 8, -sin(t * 0.7 + 1.2) * 6)
		p.tipR, p.tipL = A(sin(t * 0.9 - 0.8) * 7, 0, sin(t * 0.7 - 0.8) * 11), A(sin(t * 0.9 + 0.4) * 7, 0, -sin(t * 0.7 + 0.4) * 11)
		p.lamps = A(sin(t * 1.1) * 0.8 + w * sin(g * 4 - 1) * 1, 0, sin(t * 0.9) * 0.8 + w * sin(g * 2 - 0.7) * 1.2)
		p.gold = T(0, w * math.abs(sin(g * 4)) * 0.12, 0)
		p.coins = T(0, sin(t * 0.7) * 1.4, 0) * A(0, t * 24 % 360, 0)
		p.banners = A(sin(t * 1.6) * 5 + w * 4, sin(t * 1.2) * 9, 0)
		return w * math.abs(sin(g * 4)) * 0.15, 0
	end,
	TeaPage = function(t, w, p, g)
		-- the kind face, and every ten seconds or so the other one
		local calm = 1 - w
		local roll = -math.deg(g) % 360
		p.wheelR, p.wheelL = A(roll), A(roll)
		local turn = t * 0.1 % 1
		local ease = function(from: number): number
			return (1 - cos(math.clamp((turn - from) / 0.12, 0, 1) * math.pi)) * 90
		end
		local angry = if turn > 0.6 and turn < 0.88 then sin((turn - 0.6) / 0.28 * math.pi) else 0
		p.robe = A(sin(t * 1.3) * 1.5 * calm - w * 5 + angry * 3, 0, sin(t * 1.0) * 2 * calm + w * sin(g * 2) * 3)
		p.head = A(sin(t * 1.3 + 0.5) * 3 * (1 - angry), (ease(0.5) + ease(0.86) + sin(t * 0.6) * 10 * calm) % 360, sin(t * 0.8) * 5 + angry * sin(t * 23) * 2)
		p.lid = T(0, angry * (0.35 + 0.3 * math.abs(sin(t * 11))), 0) * A(angry * sin(t * 13) * 7, 0, angry * sin(t * 17) * 7)
		p.tray = T(0, sin(t * 1.3) * 0.05, 0) * A(-sin(t * 1.3) * 1.5 + w * 4, 0, angry * sin(t * 19) * 3)
		p.steam = T(0, sin(t * 1.9) * 0.08 + angry * 0.3, 0) * A(-w * 10, sin(t * 1.1) * 12, sin(t * 1.5) * 5)
		p.key = A(0, 0, t * 55 % 360)
		p.sleeveR, p.sleeveL = A(sin(t * 1.3) * 1.5), A(sin(t * 1.3) * 1.5)
		return 0, 0
	end,
	WoodenOx = function(t, w, p, g)
		local calm = 1 - w
		local bob = legs("WoodenOx", PAIRS, w, g, p)
		-- wood does not bend: everything moves in small stiff nods
		p.body = A(w * sin(g * 2) * 1.6, 0, w * sin(g) * 2.2 + sin(t * 0.9) * 0.5 * calm)
		p.gearR, p.gearL = A((math.deg(g) + t * 14) % 360), A((math.deg(g) + t * 14) % 360)
		local nod = math.max(0, sin(t * 0.8)) ^ 4 * calm
		p.neck = A(-nod * 16 + sin(t * 0.7) * 1.5 + w * sin(g * 2 - 0.5) * 4, sin(t * 0.45) * 12 * calm, 0)
		p.head = A(nod * 9 + w * sin(g * 2 - 1) * 4, sin(t * 0.45 + 0.4) * 10 * calm, sin(t * 0.6) * 3)
		p.jaw = A(-3 - math.abs(sin(t * 1.9)) * 7)
		local flick = math.max(0, sin(t * 1.5)) ^ 10
		p.earR, p.earL = A(0, 0, -8 - flick * 26), A(0, 0, 8 + math.max(0, sin(t * 1.3 + 1)) ^ 10 * 26)
		p.load = A(w * sin(g * 2 - 0.6) * 1.2, 0, -w * sin(g - 0.5) * 2)
		p.lamp = A(sin(t * 1.7) * 8 + w * sin(g * 2 - 1) * 12, 0, sin(t * 1.3) * 8 - w * sin(g - 0.8) * 12)
		p.tail = A(sin(t * 1.2) * 5 + w * 6, 0, sin(t * 1.6) * 18)
		p.key = A(0, 0, t * 48 % 360)
		return bob, 0
	end,
	CogPeacock = function(t, w, p, g)
		-- standing it shows everything it has; walking it folds most of it away
		local calm, s = 1 - w, sweep(g)
		local show = math.max(0, sin(t * 0.6)) ^ 2 * calm
		local shut = 0.4 * w + (0.24 - show * 0.24) * calm
		local rattle = show * sin(t * 24) * 1.1
		local tilt = A(w * 34 - 16 - show * 3)
		p.body = A(sin(t * 1.0) * 1.2 - w * 2, w * s * 3, w * sin(g) * 2)
		p.fanM = tilt * A(16) * A(0, 0, rattle)
		for i = 1, 4 do
			local turn = i * 22 * shut + rattle * i * 0.5
			p["fanR" .. i], p["fanL" .. i] = tilt * A(0, 0, turn) * A(16), tilt * A(0, 0, -turn) * A(16)
		end
		p.wingR, p.wingL = A(0, 0, 3 + show * 16 + sin(t * 1.0) * 2), A(0, 0, -3 - show * 16 - sin(t * 1.0) * 2)
		-- a head that waits at every step, then catches up
		p.neck = A(sin(t * 0.9) * 2 + w * sin(g * 2) * 7 + show * 5, sin(t * 0.5) * 14 * calm, 0)
		p.head = A(-sin(t * 0.9) * 2 - w * sin(g * 2) * 7 - show * 3, sin(t * 0.5 + 0.4) * 18 * calm, sin(t * 0.8) * 4)
		p.crest = A(sin(t * 2.2) * 3 + w * sin(g * 2 - 0.6) * 5, 0, sin(t * 1.7) * 3)
		return legs("CogPeacock", TWO, w, g, p), 0
	end,
	StringRonin = function(t, w, p, g)
		-- the cross tips from side to side and everything below it follows a moment later
		local calm, sway = 1 - w, w * sin(g)
		p.cross = T(0, sin(t * 1.2) * 0.15 + math.abs(sway) * 0.25, 0) * A(w * cos(g * 2) * 3, sway * 6, sin(t * 0.9) * 3 * calm + sway * 9)
		local torso = A(sin(t * 1.0) * 2 - w * 7, sin(t * 0.5) * 9 * calm - sway * 7, sin(t * 0.9 - 0.5) * 2.5 * calm + sway * 4)
		p.torso = T(0, math.abs(sway) * 0.3, 0) * torso
		-- now and then someone up there lets go of the head
		local drop = math.max(0, sin(t * 0.47)) ^ 14 * calm
		p.head = A(sin(t * 1.0 + 0.7) * 3 - drop * 34 + w * 4, sin(t * 0.5 + 0.5) * 14 * calm * (1 - drop), sin(t * 0.7) * 5 + drop * 12)
		p.jaw = A(-3 - drop * 20 - math.max(0, sin(t * 0.9)) ^ 6 * 13)
		p.knot = A(sin(t * 1.3) * 5 - w * 12, 0, sin(t * 1.1) * 5 - sway * 8)
		p.hips = A(sin(t * 1.0 - 0.6) * 2 + w * 4, sway * 9, -sway * 3)
		p.thighR, p.thighL = A(4 + sin(t * 1.1) * 4 * calm + sway * 32 + w * 6), A(2 + sin(t * 1.1 + 1.3) * 4 * calm - sway * 32 + w * 6)
		p.calfR = A(-8 - sin(t * 1.1 - 0.8) * 5 * calm - w * (18 + math.max(0, cos(g)) * 34))
		p.calfL = A(-6 - sin(t * 1.1 + 0.5) * 5 * calm - w * (18 + math.max(0, -cos(g)) * 34))
		p.plateR, p.plateL = A(sway * 14 + w * 6, 0, 2 + math.abs(sway) * 7), A(-sway * 14 + w * 6, 0, -2 - math.abs(sway) * 7)
		p.sash = A(sin(t * 1.4) * 6 - w * 14, 0, sin(t * 1.1) * 6)
		p.padR, p.padL = A(0, 0, sin(t * 1.0) * 2), A(0, 0, -sin(t * 1.0) * 2)
		-- one blade up, one down, then the other way round
		local guard = sin(t * 0.55)
		local armR, armL = A(guard * 9 * calm - sway * 14, 0, 4 + guard * 9), A(-guard * 9 * calm + sway * 14, 0, -4 + guard * 9)
		local foreR, foreL = A(guard * 15 * calm - sway * 9, 0, 0), A(-guard * 15 * calm + sway * 9, 0, 0)
		p.armR, p.armL, p.foreR, p.foreL = armR, armL, foreR, foreL
		-- a string always hangs straight
		p.stringAR, p.stringAL = (torso * armR * foreR):Inverse(), (torso * armL * foreL):Inverse()
		p.stringH = torso:Inverse()
		return sin(t * 1.2) * 0.15 + math.abs(sway) * 0.35, 0
	end,
	HourGolem = function(t, w, p, g)
		-- three strokes on his own head, a rest, and then the lid goes up to see where he is walking
		local calm, s = 1 - w, sweep(g)
		local round = t * 0.09 % 1
		local stroke, ring = 0, 0
		for i = 0, 2 do
			local u = (round - 0.12 - i * 0.075) / 0.075
			if u >= 0 and u < 1 then
				stroke = if u < 0.38 then -(1 - cos(u / 0.38 * math.pi)) * 5
					elseif u < 0.68 then -10 + (1 - cos((u - 0.38) / 0.3 * math.pi)) * 17
					else (1 + cos((u - 0.68) / 0.32 * math.pi)) * 12
			end
			if u >= 0.66 then
				ring = math.max(ring, math.exp(-(u - 0.66) * 2.4))
			end
		end
		stroke, ring = stroke * calm, ring * calm
		local open = math.clamp(math.min((round - 0.52) / 0.08, (0.92 - round) / 0.08), 0, 1)
		open = (1 - cos(open * math.pi)) / 2 * calm
		p.torso = A(sin(t * 1.0) * 1 - w * 3, w * s * 6, w * s * 3 + ring * sin(t * 22) * 0.8)
		p.minH, p.hourH = A(0, 0, -t * 30 % 360), A(0, 0, -t * 2.5 % 360)
		p.pendulum = A(0, 0, sin(t * 2.6) * 17)
		p.key = A(0, 0, t * 40 % 360)
		p.deck = A(0, sin(t * 0.5) * 9 * calm - w * s * 5, 0)
		p.bell = A(open * 58 + ring * sin(t * 19) * 1.5, 0, ring * sin(t * 22) * 4)
		p.bird = T(0, open * 0.35 + open * math.abs(sin(t * 5)) * 0.15, 0) * A(0, open * sin(t * 1.9) * 42, 0)
		p.armR, p.foreR = A(-w * s * 9 + sin(t * 1.0) * 1.5, 0, stroke * 0.25), A(sin(t * 1.0 + 0.7) * 1.5, 0, stroke)
		p.armL, p.foreL = A(w * s * 16 + sin(t * 1.0 + 1) * 3, 0, -4 - sin(t * 1.0) * 2), A(8 + sin(t * 1.0 + 1.5) * 4 + w * s * 6, 0, 0)
		p.shield = A(0, 0, t * 35 % 360)
		return legs("HourGolem", TWO, w, g, p), 0
	end,
	ClockworkEmpress = function(t, w, p, g)
		crawl("ClockworkEmpress", SIX, w, g, p)
		local calm = 1 - w
		for i, item in SIX do
			-- standing, the shoes keep time with the music
			p[item[1]] *= A(0, 0, (if item[1]:sub(-1) == "R" then 1 else -1) * calm * math.max(0, sin(t * 2.2 + i * 2.1)) ^ 6 * 4)
		end
		p.base = T(0, sin(t * 1.1) * 0.25 * calm + w * sin(g * 2) * 0.3, 0) * A(w * sin(g * 2) * 0.8, 0, sin(t * 0.8) * 0.8 + w * sin(g) * 1.2)
		p.carousel = A(0, t * 20 % 360, 0)
		p.canopy = A(sin(t * 0.9) * 0.6, sin(t * 0.6) * 3, 0)
		p.drapeR, p.drapeL = A(sin(t * 1.2) * 4 - w * 6, sin(t * 0.9) * 5, 0), A(sin(t * 1.2 + 1) * 4 - w * 6, -sin(t * 0.9 + 1) * 5, 0)
		-- the smile parts in the middle, and what winds the music looks out
		local round = t * 0.065 % 1
		local open = math.clamp(math.min((round - 0.62) / 0.05, (0.92 - round) / 0.06), 0, 1)
		open = (1 - cos(open * math.pi)) / 2
		p.torso = A(sin(t * 0.8) * 1.2 - open * 5, sin(t * 0.55) * 7 * calm, sin(t * 0.8 + 0.6) * 2)
		p.neck = A(sin(t * 0.8 + 0.5) * 1.5 - open * 6, sin(t * 0.55 + 0.4) * 6 * calm, 0)
		p.head = A(sin(t * 0.8 + 0.8) * 2 + open * 4, sin(t * 0.55 + 0.7) * 9 * calm * (1 - open), sin(t * 0.7) * 6 * (1 - open) + open * sin(t * 21) * 1)
		p.faceR, p.faceL = A(0, -82 * open, 0), A(0, 82 * open, 0)
		p.jaw = A(-open * (12 + 9 * sin(t * 12)))
		p.hair = A(sin(t * 0.8) * 0.6, 0, 0)
		p.pinR, p.pinL = A(0, 0, sin(t * 1.1) * 3 - open * 9), A(0, 0, -sin(t * 1.1) * 3 + open * 9)
		p.orb = A(0, t * 32 % 360, 0)
		p.key = A(0, 0, t * 45 % 360)
		-- one hand up, one hand down, and two little people dance below
		local lift = sin(t * 1.6)
		local armR, armL = A(lift * 4, 0, lift * 6), A(-lift * 4, 0, lift * 6)
		local handR, handL = A(sin(t * 1.6 - 0.5) * 6, 0, sin(t * 3.2) * 4), A(-sin(t * 1.6 - 0.5) * 6, 0, sin(t * 3.2 + 1) * 4)
		p.armR, p.armL, p.handR, p.handL = armR, armL, handR, handL
		p.sleeveR, p.sleeveL = A(sin(t * 1.3) * 5 - w * 8, 0, -lift * 5), A(sin(t * 1.3 + 1) * 5 - w * 8, 0, -lift * 5)
		p.dollR = (armR * handR):Inverse() * A(sin(t * 3.2) * 4 - w * 7, sin(t * 1.6) * 34, sin(t * 3.2 + 0.8) * 7)
		p.dollL = (armL * handL):Inverse() * A(sin(t * 3.2 + 2) * 4 - w * 7, -sin(t * 1.6 + 0.6) * 34, sin(t * 3.2 + 2.4) * 7)
		return 0, 0
	end,
	Blot = function(t, w, p, g)
		-- it hops in one piece, and every part it borrowed arrives a little later
		local calm = 1 - w
		local step = g / (2 * math.pi) % 1
		local flying = step < HOP
		local air = if flying then sin(step / HOP * math.pi) * w else 0
		local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
		local slide = (1 - HOP) / 2 * (GAIT.Blot.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
		local wobble = sin(t * 2.3) * calm
		p.puddle = T(0, -air * 0.3, slide) * A(0, t * 6 % 360, 0)
		p.body = T(0, air * 2.6 + math.abs(wobble) * 0.12, slide) * A(push * 10 - w * 3 + wobble * 2, sin(t * 0.6) * 9 * calm, sin(t * 1.4) * 4 * calm)
		p.top = A(sin(t * 2.1) * 8 - push * 22, 0, sin(t * 1.7) * 12)
		p.earR, p.earL = A(-push * 20 + sin(t * 1.9) * 4, 0, -math.max(0, sin(t * 1.1)) ^ 8 * 26 - air * 10), A(-push * 14, 0, math.max(0, sin(t * 1.3 + 1)) ^ 8 * 18 + air * 8)
		p.wing = A(0, 0, -sin(t * 9) * (6 + 16 * air) - 6)
		p.hand = A(0, 0, sin(t * 4.2) * 10 * calm + air * 24)
		p.tail = A(sin(t * 2) * 6 - push * 18, sin(t * 5) * 14, 0)
		-- the eyes go their own way
		p.eyeR, p.eyeL = A(sin(t * 0.9) * 7, sin(t * 0.7) * 13, 0), A(sin(t * 1.1 + 2) * 8, sin(t * 0.8 + 2.4) * 15, 0)
		p.jaw = T(0, sin(t * 1.6) * 0.06, 0) * A(0, 0, sin(t * 0.9) * 6)
		p.drops = T(0, sin(t * 1.1) * 0.5, slide * 0.5) * A(0, t * 48 % 360, 0)
		return 0, 0
	end,
	PaperTiger = function(t, w, p, g)
		local calm, s = 1 - w, sweep(g)
		local bob = legs("PaperTiger", PAIRS, w, g, p)
		p.body = A(sin(t * 1.0) * 1 * calm + w * sin(g * 2) * 1.5, w * s * 3, w * sin(g) * 2.5)
		-- it hears something, freezes, and rustles
		local roar = math.max(0, sin(t * 0.6)) ^ 8 * calm
		p.head = A(sin(t * 1.0 + 0.6) * 3 + roar * 13 + w * sin(g * 2 - 0.7) * 4, sin(t * 0.45) * 20 * calm * (1 - roar), sin(t * 0.7) * 4 + roar * sin(t * 26) * 1.2)
		p.jaw = A(-3 - roar * 24 - math.abs(sin(t * 1.2)) * 3)
		local flick = math.max(0, sin(t * 1.6)) ^ 12
		p.earR, p.earL = A(0, -flick * 26, 0), A(0, math.max(0, sin(t * 1.4 + 1)) ^ 12 * 26, 0)
		p.tail, p.tailB = A(sin(t * 1.3) * 7, 0, sin(t * 1.7) * 13 + w * sin(g) * 6), A(sin(t * 1.3 - 0.8) * 13, 0, sin(t * 1.7 - 0.8) * 18)
		return bob, 0
	end,
	StampLion = function(t, w, p, g)
		-- up, over, down: every landing is a decision
		local calm = 1 - w
		local step = g / (2 * math.pi) % 1
		local flying = step < HOP
		local air = if flying then sin(step / HOP * math.pi) * w else 0
		local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
		local slide = (1 - HOP) / 2 * (GAIT.StampLion.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
		local round = t * 0.15 % 1
		local stamp = if round > 0.82 then sin((round - 0.82) / 0.18 * math.pi) * calm else 0
		local high = math.max(air * 2.2, stamp * 1.8)
		p.print = T(0, 0, slide)
		p.block = T(0, high, slide) * A(push * air * 16 + stamp * 7, 0, stamp * 5)
		p.lion = A(-push * 6 - stamp * 5 + sin(t * 1.2) * 1.5 * calm, 0, sin(t * 0.9) * 2 * calm)
		p.head = A(sin(t * 1.2 + 0.6) * 4 - push * 9 + stamp * 8, sin(t * 0.5) * 24 * calm * (1 - stamp), sin(t * 0.8) * 6)
		p.jaw = A(-2 - math.abs(sin(t * 2.4)) * 7 - air * 9)
		p.mittR = T(0, math.max(0, sin(t * 0.7)) ^ 10 * 0.9 * calm, 0) * A(math.max(0, sin(t * 0.7)) ^ 10 * 34 * calm, 0, 0)
		p.mittL = A(sin(t * 1.2) * 1.5 + air * 10, 0, 0)
		p.tail = A(-push * 16 + sin(t * 1.5) * 4, sin(t * 2.2) * 9, sin(t * 1.8) * 9)
		p.cord = A(-push * 24 + sin(t * 1.7) * 6, 0, sin(t * 1.3) * 6 + air * 16)
		return 0, 0
	end,
	ScrollSerpent = function(t, w, p, g)
		-- the end of the story rolls along behind, still rolled up
		local calm = 1 - w
		local function wave(late: number): number
			return calm * 0.6 * sin(t * 1.3 - late) + w * sin(g * 2 - late)
		end
		p.roller = A(-math.deg(g) % 360)
		p.a = A(wave(0) * 1.5 - w * 2, wave(0) * 5, 0)
		p.b = A(wave(0.8) * 5 - w * 3, wave(0.7) * 9, wave(0.9) * 3)
		p.c = A(wave(1.6) * 7 - w * 3, wave(1.4) * -13, wave(1.6) * 4)
		p.d = A(wave(2.4) * 8 + w * 4, wave(2.1) * -13, wave(2.3) * -5)
		-- it reads whoever stands in front of it
		p.head = A(wave(3.1) * -8 + w * 6, sin(t * 0.55) * 20 * calm + wave(2.8) * 8, sin(t * 0.7) * 6)
		p.jaw = A(-3 - math.max(0, sin(t * 0.9)) ^ 3 * 17 - w * 4)
		p.mane = A(sin(t * 1.9) * 5 - w * 9, sin(t * 1.4) * 5, 0)
		p.clawR, p.clawL = A(sin(t * 1.5) * 12 - w * 8, sin(t * 1.1) * 8, 5 + sin(t * 1.3) * 7), A(sin(t * 1.5 + 1.6) * 12 - w * 8, -sin(t * 1.1 + 1) * 8, -5 - sin(t * 1.3 + 1) * 7)
		p.tasselR, p.tasselL = A(sin(t * 1.8) * 10 - w * 14, 0, sin(t * 1.4) * 10), A(sin(t * 1.8 + 1) * 10 - w * 14, 0, sin(t * 1.4 + 1) * 10)
		return 0, 0
	end,
	MountainElder = function(t, w, p, g)
		-- moved the way one moves a wardrobe: one corner, then the other
		local calm, s = 1 - w, sin(g)
		p.mist = T(0, sin(t * 0.9) * 0.15, 0) * A(0, t * 9 % 360, 0)
		p.body = T(0, w * math.abs(s) * 0.4, 0) * A(-w * 2, w * cos(g) * 7, w * s * 4.5 + sin(t * 0.5) * 0.6 * calm)
		p.head = A(sin(t * 0.6) * 2 + w * 3, sin(t * 0.3) * 15 * calm - w * cos(g) * 5, -w * s * 3 + sin(t * 0.5) * 1.5)
		p.brow = T(0, math.max(0, sin(t * 0.55)) ^ 5 * 0.7, 0) * A(sin(t * 0.8) * 2, 0, sin(t * 0.7) * 2)
		p.beardA = T(0, sin(t * 3.4) * 0.05, 0) * A(sin(t * 0.9) * 2 - w * 2, 0, sin(t * 0.8) * 2 - w * s * 4)
		p.beardB = T(0, sin(t * 3.4 + 1) * 0.08, 0) * A(sin(t * 0.9 - 0.7) * 4 - w * 5, 0, sin(t * 0.8 - 0.7) * 4 - w * s * 7)
		p.armR, p.armL = A(sin(t * 0.6) * 3 + w * s * 13, 0, 3 + sin(t * 0.5) * 2), A(sin(t * 0.6 + 1) * 2 - w * s * 10, 0, -2 - sin(t * 0.5 + 1) * 1.5)
		p.foreR, p.foreL = A(7 + sin(t * 0.6 - 0.6) * 5 + w * s * 7, 0, 0), A(-w * s * 4, 0, 0)
		p.staff = A(sin(t * 0.6) * 1.5 + w * s * 13, 0, sin(t * 0.5) * 1.5)
		p.house = A(0, 0, -w * s * 4)
		p.moon = T(0, sin(t * 0.5) * 0.3, 0) * A(0, 0, -t * 7 % 360)
		p.birds = T(0, sin(t * 0.7) * 1.2, 0) * A(0, -t * 27 % 360, 0)
		return 0, 0
	end,
	InkQilin = function(t, w, p, g)
		local calm, s = 1 - w, sweep(g)
		local bob = legs("InkQilin", PAIRS, w, g, p)
		p.body = A(w * sin(g * 2) * 1 + sin(t * 0.8) * 0.5 * calm, 0, w * sin(g) * 1.4)
		-- a drawing never quite holds still: its lines jump a little, eight times a second
		local frame = math.floor(t * 8)
		p.sketch = A(sin(frame * 12.9) * 0.5, sin(frame * 78.2) * 0.8, sin(frame * 37.7) * 0.7)
		local rear = math.max(0, sin(t * 0.4)) ^ 6 * calm
		p.neck = A(sin(t * 0.7) * 2 + rear * 9 + w * (sin(g * 2) * 2.5 - 3), sin(t * 0.35) * 7 * calm - w * s * 2, 0)
		p.head = A(sin(t * 0.7 + 0.7) * 3 - rear * 5 - w * sin(g * 2 - 0.6) * 3, sin(t * 0.35 + 0.4) * 12 * calm, sin(t * 0.5) * 4)
		p.jaw = A(-3 - rear * 16 * (0.7 + 0.3 * sin(t * 12)) - math.max(0, sin(t * 0.9)) * 3)
		p.hornR, p.hornL = A(0, 0, sin(t * 0.9) * 1), A(0, 0, -sin(t * 0.9) * 1)
		local flick = math.max(0, sin(t * 1.3)) ^ 10
		p.earR, p.earL = A(0, -flick * 22, -4), A(0, math.max(0, sin(t * 1.1 + 1)) ^ 10 * 22, 4)
		p.maneA = A(sin(t * 1.7) * 3 - w * 5, sin(t * 1.3) * 4, sin(t * 1.5) * 3)
		p.beardR, p.beardL = A(sin(t * 1.4) * 5 - w * 7, 0, sin(t * 1.1) * 5), A(sin(t * 1.4 + 0.8) * 5 - w * 7, 0, sin(t * 1.1 + 0.8) * 5)
		p.tail, p.tailB = A(sin(t * 0.9) * 5 + w * 6, sin(t * 0.8) * 10, 0), A(sin(t * 0.9 - 0.8) * 8, sin(t * 0.8 - 0.8) * 13, 0)
		-- the brush works its way along the back and keeps coming round to where it began
		local along = sin(t * 0.45)
		p.brush = T(sin(t * 1.9) * 3.2 - 1.5, 0.9 - math.abs(sin(t * 1.9)) * 0.7 + bob, along * 6 + 1) * A(sin(t * 1.9 + 1.2) * 7 + along * 6, t * 20 % 360, sin(t * 1.9 + 0.4) * 9)
		p.dropsA = T(0, sin(t * 0.6) * 1.6, 0) * A(0, t * 13 % 360, 0)
		p.petals = A(0, -t * 21 % 360, 0) * T(0, sin(t * 0.8) * 1, 0)
		return bob, 0
	end,
	DewLadybug = function(t, w, p, g)
		-- the drop rolls forwards, so whoever stands on it has to walk backwards
		local calm = 1 - w
		p.ball = A(-math.deg(g) % 360)
		local tip = sin(t * 1.5) * calm * 0.5 + w * sin(g * 3)
		p.bug = T(tip * 0.35, 0, 0) * A(w * sin(g * 6) * 3 + sin(t * 1.2) * 2 * calm, sin(t * 0.6) * 14 * calm, tip * -8)
		for i, name in { "toeAR", "toeBL", "toeCR", "toeAL", "toeBR", "toeCL" } do
			local side = if name:sub(-1) == "R" then 1 else -1
			local at = g * 6 + (if i > 3 then math.pi else 0)
			p[name] = A(0, side * -sin(at) * 17 * w, side * math.max(0, cos(at)) * 11 * w + side * math.max(0, sin(t * 1.1 + i * 1.9)) ^ 8 * 9 * calm)
		end
		-- when it nearly falls off, it remembers that it can fly
		local help = math.max(0, sin(t * 0.7)) ^ 6
		p.caseR, p.caseL = A(-help * 22, help * 34, 0), A(-help * 22, -help * 34, 0)
		p.wingR, p.wingL = A(help * (sin(t * 11) * 9 - 14), help * 24, 0), A(help * (sin(t * 11) * 9 - 14), -help * 24, 0)
		p.head = A(sin(t * 1.2 + 0.7) * 5, sin(t * 0.6 + 0.4) * 14 * calm, tip * 9)
		p.antR, p.antL = A(sin(t * 2.4) * 8 - w * 8, 0, sin(t * 1.9) * 8), A(sin(t * 2.4 + 1) * 8 - w * 8, 0, -sin(t * 1.9 + 1) * 8)
		p.hat = A(sin(t * 1.5) * 2, 0, tip * 6)
		return 0, 0
	end,
	ToadCaterpillar = function(t, w, p, g)
		-- one wave from the tail to the head, and every guest on its back nods as it passes
		local calm = 1 - w
		for i, name in { "e", "d", "c", "b", "a" } do
			local at = g * 2 - i * 0.95
			local lift = math.max(0, sin(at)) * w
			p[name] = T(0, lift * 1.25 + math.max(0, sin(t * 1.2 - i * 0.7)) * 0.18 * calm, -cos(at) * 0.35 * w) * A(cos(at) * 7 * w, sin(t * 0.7 - i * 0.5) * 4 * calm, sin(t * 1.0 - i * 0.6) * 3)
		end
		local at = g * 2 - 5.7
		p.head = T(0, math.max(0, sin(at)) * 0.8 * w, -cos(at) * 0.35 * w) * A(sin(t * 1.1) * 3 * calm + cos(at) * 5 * w, sin(t * 0.6) * 15 * calm, sin(t * 0.8) * 5)
		-- never stops chewing
		local chew = sin(t * 5.2)
		p.jaw = T(0, chew * 0.1, 0)
		p.leaf = T(0, chew * 0.07, 0) * A(chew * 3, sin(t * 0.9) * 8, sin(t * 1.3) * 6)
		p.feelR, p.feelL = A(sin(t * 2) * 7 - w * 8, 0, sin(t * 1.6) * 8), A(sin(t * 2 + 0.9) * 7 - w * 8, 0, -sin(t * 1.6 + 0.9) * 8)
		return 0, 0
	end,
	ThornBee = function(t, w, p, g)
		local calm, s = 1 - w, w * sin(g)
		local buzz = sin(t * 9)
		p.wingR, p.wingL = A(buzz * 6, buzz * 16, buzz * 12), A(buzz * 6, -buzz * 16, -buzz * 12)
		p.backR, p.backL = A(-buzz * 5, -buzz * 13, -buzz * 10), A(-buzz * 5, buzz * 13, buzz * 10)
		p.body = A(-w * 13 + sin(t * 1.3) * 3, sin(t * 0.7) * 12 * calm + s * 6, sin(t * 1.0) * 4 + s * 8)
		p.tailA, p.tailB = A(sin(t * 1.6) * 5 + w * 9, sin(t * 1.2) * 4, 0), A(sin(t * 1.6 - 0.6) * 8 + w * 8, sin(t * 1.2 - 0.6) * 6, 0)
		p.skirt = A(sin(t * 1.8) * 5 + w * 14, sin(t * 0.9) * 10, sin(t * 1.4) * 5)
		p.head = A(w * 9 + sin(t * 1.3 + 0.6) * 4, sin(t * 0.7 + 0.5) * 16 * calm, sin(t * 0.9) * 5)
		p.feelR, p.feelL = A(sin(t * 3) * 7, 0, sin(t * 2.3) * 7), A(sin(t * 3 + 1) * 7, 0, -sin(t * 2.3 + 1) * 7)
		-- on guard: a thrust at nothing, then back
		local thrust = math.max(0, sin(t * 0.8)) ^ 10 * calm
		p.armR = T(0, 0, -thrust * 1.3) * A(sin(t * 1.3) * 5 + thrust * 6, thrust * 8, 0)
		p.lance = A(sin(t * 1.3 + 0.5) * 4 - w * 4, 0, sin(t * 1.1) * 3)
		p.armL = A(sin(t * 1.3 + 1.2) * 6, -4 - sin(t * 0.8) * 6, 0)
		p.shield = A(sin(t * 1.1) * 5, sin(t * 0.8) * 8, sin(t * 0.7) * 14)
		p.footR, p.footL = A(sin(t * 2.1) * 8 + w * 20, 0, 0), A(sin(t * 2.1 + 1) * 8 + w * 20, 0, 0)
		return 0.8 + sin(t * 1.9) * 0.6, 0
	end,
	PeonySnapper = function(t, w, p, g)
		crawl("PeonySnapper", FOUR, w, g, p)
		local calm = 1 - w
		p.pot = T(0, w * math.abs(sin(g)) * 0.25, 0) * A(sin(t * 0.8) * 1.2 * calm + w * sin(g * 2) * 2.5, 0, w * sin(g) * 5 + sin(t * 0.7) * 1.5 * calm)
		-- it follows the butterflies with its whole neck, then snaps
		local turn = t * 0.8
		local snap = math.max(0, sin(t * 0.9)) ^ 12
		p.stemA = A(sin(t * 0.8) * 5 - snap * 12, sin(turn) * 10 * calm, sin(t * 0.9) * 6 - w * sin(g - 0.6) * 6)
		p.stemB = A(sin(t * 0.8 - 0.6) * 6 - snap * 9, 0, sin(t * 0.9 - 0.6) * 7 - w * sin(g - 1.1) * 7)
		p.head = A(sin(t * 0.8 + 1) * 5 + snap * 12, sin(turn + 0.4) * 24 * calm, sin(t * 0.7) * 6)
		local open = 11 + sin(t * 1.4) * 4 + math.max(0, sin(t * 0.9 - 0.5)) ^ 5 * 15 - snap * 11
		p.jawU, p.jawD = A(math.max(1, open)), A(-math.max(1, open) * 0.8)
		p.tongue = A(sin(t * 2.6) * 6, sin(t * 1.9) * 12, 0)
		p.leafAR, p.leafAL = A(sin(t * 1.2) * 5, 0, 4 + sin(t * 1.0) * 7 + w * sin(g) * 6), A(sin(t * 1.2 + 1) * 5, 0, -4 - sin(t * 1.0 + 1) * 7 + w * sin(g) * 6)
		p.fly = T(0, sin(t * 1.7) * 0.9, 0) * A(0, -t * 55 % 360, 0)
		p.ribbon = A(sin(t * 1.6) * 5 + w * 7, 0, sin(t * 1.3) * 7)
		return 0, 0
	end,
	OrchidMantis = function(t, w, p, g)
		crawl("OrchidMantis", FOUR, w, g, p)
		local calm = 1 - w
		-- the bow, and what comes after it
		local round = t * 0.1 % 1
		local bow = if round < 0.3 then sin(round / 0.3 * math.pi) ^ 2 * calm else 0
		local cut = if round > 0.55 and round < 0.85 then sin((round - 0.55) / 0.3 * math.pi) ^ 3 * calm else 0
		p.body = T(0, sin(t * 1.0) * 0.15 * calm - bow * 0.4, 0) * A(sin(t * 0.9) * 1.5 * calm + w * sin(g * 2) * 2, w * sin(g) * 3, 0)
		p.tail = A(sin(t * 0.9 - 0.6) * 5 + bow * 8, sin(t * 0.7) * 5, 0)
		p.coatR, p.coatL = A(-sin(t * 1.1) * 3 - cut * 12, 3 + sin(t * 0.8) * 3 + cut * 22, 0), A(-sin(t * 1.1) * 3 - cut * 12, -3 - sin(t * 0.8) * 3 - cut * 22, 0)
		p.chest = A(sin(t * 0.9) * 2 - bow * 32 - w * 5, sin(t * 0.5) * 9 * calm * (1 - bow), sin(t * 0.7) * 2)
		p.head = A(-bow * 16 + sin(t * 1.1) * 3 + w * 4, sin(t * 0.5 + 0.6) * 18 * calm * (1 - bow), math.max(0, sin(t * 0.43)) ^ 8 * 20 * calm)
		p.hat = A(sin(t * 1.1 + 0.4) * 2, 0, 0)
		p.feelR, p.feelL = A(sin(t * 1.8) * 9 - w * 7, 0, sin(t * 1.4) * 8), A(sin(t * 1.8 + 1.1) * 9 - w * 7, 0, -sin(t * 1.4 + 1.1) * 8)
		p.scarf = A(sin(t * 1.7) * 6 - w * 6, sin(t * 1.3) * 9, 0)
		p.armR, p.armL = A(sin(t * 0.9 + 0.4) * 4 + cut * 18, -cut * 14, 0), A(sin(t * 0.9 + 1.1) * 4 + cut * 9, cut * 8, 0)
		p.foreR, p.foreL = A(sin(t * 0.9 + 0.9) * 5 - cut * 40, 0, 0), A(sin(t * 0.9 + 1.6) * 5 - cut * 20, 0, 0)
		p.clawR, p.clawL = A(sin(t * 1.3) * 4 + cut * 34, 0, 0), A(sin(t * 1.3 + 0.8) * 4 + cut * 16, 0, 0)
		return 0, 0
	end,
	ScarecrowKing = function(t, w, p, g)
		-- one pole, one slow jump at a time; everything stuffed with straw swings along
		local calm = 1 - w
		local step = g / (2 * math.pi) % 1
		local flying = step < HOP
		local air = if flying then sin(step / HOP * math.pi) * w else 0
		local push = (if flying then cos(step / HOP * math.pi) else math.min(1, -1 + (step - HOP) * 2 / (1 - HOP))) * w
		local slide = (1 - HOP) / 2 * (GAIT.ScarecrowKing.stride or 0) * (if flying then cos(step / HOP * math.pi) else -1 + (step - HOP) * 2 / (1 - HOP)) * w
		local root = T(0, air * 5, slide) * A(-push * air * 9 + sin(t * 0.6) * 0.7 * calm, 0, sin(t * 0.5) * 1.2 * calm)
		p.mound, p.pole = root, root
		p.hips = A(sin(t * 0.9) * 1.5, sin(t * 0.45) * 4 * calm, sin(t * 0.7) * 1.5)
		p.dangleR, p.dangleL = A(sin(t * 1.2) * 7 - push * 16 + air * 8, 0, 2 + air * 5), A(sin(t * 1.2 + 1.4) * 7 - push * 16 + air * 8, 0, -2 - air * 5)
		p.bootR, p.bootL = A(sin(t * 1.2 - 0.7) * 8 - air * 12), A(sin(t * 1.2 + 0.7) * 8 - air * 12)
		local laugh = math.max(0, sin(t * 0.45)) ^ 6 * calm
		p.chest = A(sin(t * 0.8) * 1.5 - push * 3 + laugh * sin(t * 9) * 1.2, sin(t * 0.45 + 0.4) * 6 * calm, sin(t * 0.6) * 2)
		p.head = A(sin(t * 0.8 + 0.6) * 3 - push * 5 + laugh * 9, sin(t * 0.45 + 0.8) * 14 * calm, sin(t * 0.52) * 11 + laugh * sin(t * 9) * 2)
		p.jaw = T(0, -laugh * 0.7 * (0.6 + 0.4 * sin(t * 12)), 0)
		p.hat = A(-push * 3 + sin(t * 0.9) * 1.5, 0, sin(t * 0.7) * 1.5) * T(0, math.max(0, -push) * 0.5, 0)
		p.sun = A(sin(t * 0.7) * 5, sin(t * 0.5) * 16, sin(t * 0.8) * 5)
		p.armR, p.armL = A(sin(t * 0.9) * 3, 0, 2 + sin(t * 0.8) * 4 - push * 6), A(sin(t * 0.9 + 1) * 3, 0, -2 - sin(t * 0.8 + 1) * 4 + push * 6)
		p.nestR, p.nestL = A(0, 0, -sin(t * 0.8) * 3), A(0, 0, sin(t * 0.8 + 1) * 3)
		-- snip, snip
		local snip = math.abs(sin(t * 1.7)) * math.max(0, sin(t * 0.6 + 2)) ^ 2
		p.shears = A(sin(t * 0.9 + 0.5) * 4, 0, -snip * 5)
		p.bladeA = A(0, 0, snip * 16)
		p.can = A(-9 + sin(t * 0.7) * 11, 0, sin(t * 0.9) * 5 - push * 8)
		p.pour = A(9 - sin(t * 0.7) * 11, 0, 0) * T(0, sin(t * 5) * 0.15, 0)
		p.cape = A(-math.abs(sin(t * 0.9)) * 4 - air * 14 - w * 5, sin(t * 0.7) * 4, sin(t * 0.8) * 2)
		p.crows = T(0, sin(t * 0.6) * 2.5, slide) * A(0, t * 26 % 360, 0)
		return 0, 0
	end,
}
-- the regions from the Storm Isles and from Simmerwater on have files of their own: a test hands every file over as one argument, 128 KB at most
for _, file in { script.Parent.MovesFar, script.Parent.MovesFarther } do
	for name, move in require(file)({ A = A, T = T, legs = legs, crawl = crawl, sweep = sweep, raised = raised, gait = GAIT, HOP = HOP }) do
		MOVES[name] = move
	end
end

local Creature = {}
Creature.__index = Creature
local live = {}
local rnd = Random.new()

-- Biggest a farm resident may get, so a Colossal boss still fits its plot.
local MAX_HEIGHT, MAX_RADIUS, MAX_SPAN = 70, 24, 38

function Creatures.build(species: string, opts: { rarity: number?, size: number?, limit: boolean? }?)
	local info = INFO[species]
	local o = opts or {}
	local scale = Palette.scale[(o :: any).size or 1] * (info.base or 1)
	if (o :: any).limit then
		scale = math.min(scale, MAX_HEIGHT / info.height, MAX_RADIUS / info.radius, MAX_SPAN / (info.span or info.radius))
	end
	local self = setmetatable({
		species = species, puppet = Mesh.puppet(species), cf = CFrame.identity, mode = "idle", t = rnd:NextNumber(0, 20),
		scale = scale, grow = 1, walk = 0, gait = rnd:NextNumber(0, 6), squash = Vector3.one, still = false, shake = 0, lift = 0, extra = nil,
		owed = 0, reach = math.max(info.height, info.radius * 2, (info.span or 0) * 2, info.long or 0) * scale, drawn = nil :: Vector3?, pose = {} :: Pose,
		height = info.height * scale, radius = info.radius * scale, burst = info.burst, rarity = (o :: any).rarity or 1,
	}, Creature)
	self.model = self.puppet.model
	local least = Tune.get("powerShadow")
	if least > 0 then
		for i, piece in self.puppet.asset.pieces do
			if piece.size.Magnitude * scale < least then
				self.puppet.parts[i].CastShadow = false
			end
		end
	end
	if self.rarity >= 2 then
		local c = Palette.of(self.rarity)
		self.puppet:tint(c, 0.12 + 0.05 * self.rarity, c)
		self:aura(c)
	end
	live[self] = true
	return self
end

function Creature:aura(color: Color3)
	local core = self.puppet.parts[1]
	local e = Instance.new("ParticleEmitter")
	e.Texture = "rbxasset://textures/particles/sparkles_main.dds"
	e.Color = ColorSequence.new(Color3.new(1, 1, 1), color)
	e.LightEmission, e.LightInfluence = 1, 0
	e.Rate = (3 + self.rarity * 2) * Tune.get("powerSparks")
	e.Lifetime = NumberRange.new(0.8, 1.6)
	e.Speed = NumberRange.new(1 * self.scale, 3 * self.scale)
	e.Acceleration = Vector3.new(0, 4 * self.scale, 0)
	e.SpreadAngle = Vector2.new(180, 180)
	e.Size = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0), NumberSequenceKeypoint.new(0.3, 0.35 * self.scale + 0.25), NumberSequenceKeypoint.new(1, 0) })
	e.Parent = core
	if self.rarity >= 5 then
		local h = Instance.new("Highlight")
		h.FillTransparency = 1
		h.OutlineColor = color
		h.OutlineTransparency = 0.25
		h.DepthMode = Enum.HighlightDepthMode.Occluded
		h.Parent = self.model
		self.outline = h
	end
end

function Creature:setCFrame(cf: CFrame)
	self.cf = cf
end

function Creature:center(): Vector3
	return (self.cf * CFrame.new(0, self.height * 0.5, 0)).Position
end

function Creature:play(mode: string)
	if mode == "shrug" then
		self.flinch = 0.45
		return
	end
	self.mode = mode
	self.model.Parent = if mode == "hidden" then nil else workspace
end

-- How far it walked since the last update, turning on the spot included. A jump to another place is not walking.
local function walked(self, dt: number): number
	local old, new = self.seen, self.cf
	self.seen = new
	if self.mode == "march" then
		return 5 * math.sqrt(self.scale) * dt
	elseif not old then
		return 0
	end
	local step = (new.Position - old.Position) * Vector3.new(1, 0, 1)
	local turned = math.acos(math.clamp(old.LookVector:Dot(new.LookVector), -1, 1))
	local far = step.Magnitude
	if far > 60 * dt + 0.5 or turned > 14 * dt + 0.1 then
		return 0
	end
	return math.max(far, turned * self.radius * 0.6)
end

-- Holds its pose and costs nothing until rest(false): for giants far away.
function Creature:rest(on: boolean)
	self.resting = on
	self.posed = false
end

-- Clears the stage: everything except `star` steps out of the shot until it is called with nil.
function Creatures.solo(star: any?)
	for c in live do
		if star and c ~= star then
			c.model.Parent = nil
		elseif c.mode ~= "hidden" then
			c.model.Parent = workspace
		end
	end
end

-- One flat colour over the whole body (hit flash, silhouette). nil removes it.
function Creature:flood(color: Color3?, transparency: number?)
	if not color then
		if self.mask then
			self.mask:Destroy()
			self.mask = nil
		end
		return
	end
	local h = self.mask
	if not h then
		h = Instance.new("Highlight")
		h.DepthMode = Enum.HighlightDepthMode.Occluded
		h.OutlineTransparency = 1
		h.Parent = self.model
		self.mask = h
	end
	h.FillColor = color
	h.FillTransparency = transparency or 0
end

function Creature:destroy()
	live[self] = nil
	self.puppet:destroy()
end

local function update(self, dt: number)
	if self.mode == "hidden" or self.resting and self.posed then
		return
	end
	self.posed = true
	-- the pose follows the real movement, not what play() was told: whatever carries it over the ground makes it step
	local far = walked(self, dt)
	if self.resting then
		self.walk = 0
	elseif not self.still then
		self.t += dt
		local wanted = if far > 0.3 * dt then 1 else 0
		local blend = dt / math.max(0.01, Tune.get("walkBlend"))
		self.walk += math.clamp(wanted - self.walk, -blend, blend)
		local turn = far / (strideOf(self.species) * self.scale * self.grow) * Tune.get("walkTempo")
		self.gait += math.min(turn, Tune.get("walkFastest") * dt) * 2 * math.pi
	end
	local pose: Pose = self.pose
	table.clear(pose)
	local bob, sq = MOVES[self.species](self.t, self.walk, pose, self.gait)
	if self.extra then
		self.extra(pose)
	end
	local tilt = CFrame.identity
	if self.flinch then
		self.flinch -= dt
		if self.flinch <= 0 then
			self.flinch = nil
		else
			local k = sin(self.flinch / 0.45 * math.pi)
			tilt = A(k * 9)
			sq -= k * 0.05
		end
	end
	local p = self.puppet
	p.pose = pose
	p.scale = self.scale * self.grow
	p.stretch = if sq == 0 and self.squash == Vector3.one then Vector3.one else Vector3.new(1 - sq * 0.5, 1 + sq, 1 - sq * 0.5) * self.squash
	local s = self.shake * self.scale
	p.cf = self.cf * T(rnd:NextNumber(-s, s), (bob * self.scale + self.lift) * self.squash.Y, rnd:NextNumber(-s, s)) * tilt
	p:apply()
end

-- Only the nearest few keep their outline where outlines are dear: each one draws its creature again.
local function outlines()
	local eye, list = workspace.CurrentCamera.CFrame.Position, {}
	for c in live do
		if c.outline and c.model.Parent then
			table.insert(list, { c = c, away = (c.cf.Position - eye).Magnitude / c.scale })
		end
	end
	table.sort(list, function(a, b)
		return a.away < b.away
	end)
	local most = Tune.get("powerOutlines")
	for i, entry in list do
		if entry.c.outline.Enabled ~= (i <= most) then
			entry.c.outline.Enabled = i <= most
		end
	end
end

local outlinedAt = 0
Clock.each(function(dt)
	if dt == 0 then
		return
	end
	Detail.look()
	for c in live do
		c.owed += dt
		local at = c.cf.Position
		-- one that was never drawn still lies at the middle of the world. Those outside the world wait until they are back.
		if not c.drawn and c.mode ~= "hidden" or c.drawn and c.model.Parent and c.owed + dt / 2 >= Detail.gap(at, c.drawn, c.reach * c.grow, c.scale) then
			c.drawn = if c.mode == "hidden" then nil else at
			-- the frames left out count too, or small ones would move in slow motion
			update(c, c.owed)
			c.owed = 0
		end
	end
	outlinedAt += dt
	if outlinedAt >= 0.5 then
		outlinedAt = 0
		outlines()
	end
	return
end)

return Creatures
