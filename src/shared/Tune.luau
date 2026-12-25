--!strict
-- Dev settings: every look or feel constant that can be changed while playing. Read values at the moment of use with
-- Tune.get(id), never once at load, or a change will not show. The live values are attributes on one folder.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

export type Spec = { id: string, group: string, name: string, default: number, min: number, max: number, step: number }
local Tune = {}

local PHONE = UserInputService.TouchEnabled and not UserInputService.MouseEnabled

-- `phone` is the default on a touch device without a mouse, for what costs too much there. The dev menu shows whichever
-- of the two this device uses, and a line it saves on a phone is about the phone's number.
local function spec(group: string, id: string, name: string, default: number, min: number, max: number, step: number, phone: number?): Spec
	return { id = id, group = group, name = name, default = if PHONE and phone then phone else default, min = min, max = max, step = step }
end

Tune.specs = {
	spec("Glow", "glowPower", "Glow strength", 0.6, 0.1, 1.5, 0.05),
	spec("Glow", "glowDepth", "Glow colour depth", 1.3, 0.8, 3, 0.1),
	spec("Glow", "rayDepth", "See-through colour depth", 1.15, 0.8, 3, 0.05),
	spec("Glow", "bloom", "Bloom", 0.4, 0, 2, 0.05),
	spec("Soul", "soulLamp", "Light on the soul", 1, 0, 6, 0.1),
	spec("Soul", "soulExposure", "Scene brightness", -0.5, -2, 1, 0.05),
	spec("Soul", "soulRays", "Ray visibility", 0.75, 0, 1.6, 0.05),
	spec("Soul", "soulSpin", "Spin speed", 1, 0, 3, 0.05),
	spec("Soul", "soulClimb", "Climb speed", 1, 0.3, 3, 0.05),
	spec("Soul", "soulAutoTap", "Seconds before it taps itself", 2.4, 0.5, 3, 0.1),
	spec("Soul", "talonOpen", "How far a dragon talon opens (degrees)", 62, 20, 110, 1),
	spec("Soul", "revealDistance", "Camera distance at the reveal", 1.3, 0.7, 2, 0.05),
	spec("Soul", "soulRingSnap", "Astrolabe: how fast a ring falls into line", 9, 2, 30, 1),
	spec("Soul", "soulStarRays", "Astrolabe: how far the star's rays reach", 1.1, 0.4, 2, 0.05),
	spec("Absorb", "absorbSeconds", "How long the soul pours in", 1.15, 0.4, 3, 0.05),
	spec("Absorb", "absorbDistance", "Camera distance", 1, 0.6, 2, 0.05),
	spec("Gain", "gainDrops", "Soul drops", 9, 1, 30, 1),
	spec("Gain", "gainDropSize", "Drop size", 15, 6, 40, 1),
	spec("Gain", "gainFly", "Seconds a drop flies", 0.45, 0.1, 2, 0.05),
	spec("Gain", "gainCount", "Seconds the power counts up", 0.4, 0.05, 2, 0.05),
	spec("Gain", "gainFill", "Seconds the bar fills", 0.5, 0.05, 2, 0.05),
	spec("Gain", "gainStay", "Seconds the damage gained stays", 1.2, 0.3, 4, 0.1),
	spec("Gain", "gainBossTime", "A boss takes this many times longer", 1.4, 1, 3, 0.1),
	spec("Gain", "gainBossDrops", "A boss gives this many times the drops", 2, 1, 4, 0.25),
	spec("Weapons", "heavenWeaponLife", "How much the Cloud Fan and Star Bow move", 1, 0, 3, 0.1),
	spec("Strikes", "cameraClearance", "Lowest camera height above the ground", 0.8, 0.2, 6, 0.1),
	spec("Strikes", "cameraClears", "Lanterns this near the camera vanish", 26, 0, 60, 1),
	spec("Strikes", "cameraWallGap", "Camera stays this far from the cliffs", 14, 2, 40, 1),
	spec("Weapons", "tridentWater", "Speed of the trident's water", 1.6, 0, 6, 0.1),
	spec("Weapons", "anchorChain", "How far the anchor's chain swings", 0.35, 0, 1.5, 0.05),
	spec("Weapons", "anchorLean", "How far the anchor leans over the shoulder", 18, 0, 60, 1),
	spec("Heaven weapons", "cloudWhite", "Cloud brightness", 0.82, 0.3, 1, 0.02),
	spec("Heaven weapons", "cloudCount", "Clouds in a scene", 14, 4, 24, 1, 8),
	spec("Heaven weapons", "fanSize", "Cloud Fan: biggest size", 4, 1.4, 8, 0.2),
	spec("Heaven weapons", "fanHeight", "Cloud Fan: height of the clouds", 26, 10, 60, 1),
	spec("Heaven weapons", "fanLiftSeconds", "Cloud Fan: seconds up", 0.75, 0.3, 2, 0.05),
	spec("Heaven weapons", "fanTumble", "Cloud Fan: how much the prey turns", 1, 0, 3, 0.1),
	spec("Heaven weapons", "fanHang", "Cloud Fan: seconds above the clouds", 1.1, 0.4, 3, 0.05),
	spec("Heaven weapons", "fanSlamSeconds", "Cloud Fan: seconds down", 0.36, 0.15, 1, 0.02),
	spec("Heaven weapons", "starSize", "Star Bow: size of the stars", 0.16, 0.05, 0.4, 0.01),
	spec("Heaven weapons", "bowStarEvery", "Star Bow: seconds between stars", 0.1, 0.03, 0.4, 0.01),
	spec("Heaven weapons", "bowDrawSeconds", "Star Bow: seconds to draw", 0.65, 0.2, 2, 0.05),
	spec("Heaven weapons", "bowHush", "Star Bow: silence before the shot", 0.2, 0, 1, 0.05),
	spec("Heaven weapons", "bowStarScale", "Star Bow: biggest falling star", 3.4, 1, 6, 0.2),
	spec("Heaven weapons", "bowFallSeconds", "Star Bow: seconds the star falls", 0.5, 0.2, 1.5, 0.05),
	spec("World", "moodSeconds", "Light change between regions", 3, 0, 12, 0.5),
	spec("World", "gateSeconds", "Boss gate opening time", 1.8, 0.4, 5, 0.1),
	spec("Regions", "regionNear", "Models of a region load within", 360, 100, 4000, 20, 300),
	spec("Regions", "regionScenery", "Its scenery is placed within", 640, 200, 4000, 20, 480),
	spec("Regions", "regionLeave", "Its scenery is cleared beyond (0 = never)", 0, 0, 4000, 20, 760),
	spec("Regions", "regionTravelWait", "Longest wait before a shrine jump", 6, 0, 20, 0.5),
	spec("Regions", "travelFade", "Fade before and after such a jump", 0.25, 0, 1.5, 0.05),
	spec("World boss", "worldDark", "Darkness of the sky", 1, 0, 2, 0.1),
	spec("World boss", "thunderBeat", "Thunder God: seconds between drum beats", 4, 2, 12, 0.5),
	spec("World boss", "thunderBolts", "Thunder God: how much lightning", 1, 0, 3, 0.5),
	spec("World boss", "thunderDrop", "Thunder God: seconds it falls from the sky", 0.8, 0.3, 3, 0.1),
	spec("World boss", "thunderRoll", "Thunder God: seconds between drums lighting up", 0.13, 0.03, 0.6, 0.01),
	spec("World", "veilFill", "Veil sign fills up before it opens", 0.6, 0.1, 3, 0.1),
	spec("World", "rareBeamWidth", "Rare spawn beam width", 4, 1, 14, 0.5),
	spec("Herds", "herdSize", "Creatures in a herd", 6, 2, 8, 1, 4),
	spec("Herds", "herdWalkSpeed", "Walking speed", 5, 0, 14, 0.5),
	spec("Herds", "herdStroll", "How far one walk goes", 22, 6, 60, 1),
	spec("Herds", "herdSpacing", "Room they leave each other", 10, 0, 30, 1),
	spec("Herds", "herdRestMin", "Shortest rest (seconds)", 1.5, 0, 10, 0.5),
	spec("Herds", "herdRestMax", "Longest rest (seconds)", 5, 0.5, 20, 0.5),
	spec("Herds", "herdLookDistance", "Notices you from", 30, 0, 80, 1),
	spec("Herds", "herdLookChance", "Chance it turns to look", 0.5, 0, 1, 0.05),
	spec("Herds", "herdRespawn", "Seconds before another walks in", 6, 1, 30, 1),
	spec("Herds", "herdBuildDistance", "Herd appears within", 130, 60, 400, 10),
	spec("Herds", "herdRemoveDistance", "Herd leaves beyond", 170, 80, 480, 10),
	spec("Herds", "herdBuildPerFrame", "Creatures built per frame", 1, 1, 6, 1),
	spec("Herds", "bossBuildDistance", "Boss appears within", 260, 100, 600, 10),
	spec("Herds", "bossRespawn", "Seconds before the boss returns", 8, 2, 60, 1),
	spec("Walking", "walkSwing", "How far the legs swing", 1, 0.3, 1.6, 0.05),
	spec("Walking", "walkTempo", "Step speed (1 = feet match the ground)", 1, 0.3, 2.5, 0.05),
	spec("Walking", "walkFastest", "Most double steps per second", 1.7, 0.5, 4, 0.1),
	spec("Walking", "walkBlend", "Seconds to start and stop stepping", 0.3, 0.05, 1.5, 0.05),
	spec("Village", "villagePetals", "Falling petals", 34, 0, 120, 1, 10),
	spec("Village", "villagePetalFall", "Petal falling speed", 2.6, 0.5, 8, 0.1),
	spec("Village", "villageSmoke", "Puffs of smoke per second", 1.4, 0, 6, 0.1, 0.6),
	spec("Village", "villageWheel", "Water wheel turns per minute", 5, 0, 30, 0.5),
	spec("Village", "villageSway", "How far banners sway (degrees)", 6, 0, 25, 1),
	spec("Village", "villageMoves", "Village moves within", 320, 60, 700, 10, 160),
	spec("Village", "villageRate", "Movements per second", 60, 5, 60, 5, 25),
	spec("Village", "villageStone", "Farm gold per second for stone", 50, 1, 5000, 5),
	spec("Village", "villageGold", "Farm gold per second for gold", 800, 10, 50000, 10),
	spec("Village", "villageRise", "Seconds a new fence takes to rise", 0.8, 0, 4, 0.1),
	spec("Tags", "tagCount", "Name tags shown", 3, 1, 10, 1),
	spec("Tags", "tagDistance", "Name tags shown within", 70, 20, 200, 5),
	spec("Pictures", "livePictureSize", "Pictures move from this many pixels", 90, 0, 400, 10),
	spec("Reach", "tapReach", "Tap or click reach", 70, 20, 200, 5),
	spec("Reach", "keyReach", "E or gamepad reach", 22, 8, 80, 2),
	spec("Reach", "retireReach", "Retire key reach", 40, 10, 100, 5),
	spec("Farm", "farmWalkSpeed", "Resident walking speed", 5, 0, 16, 0.5),
	spec("Farm", "farmTurnSpeed", "Resident turning speed (degrees a second)", 150, 30, 600, 10),
	spec("Farm", "farmRestMin", "Shortest rest (seconds)", 1, 0, 10, 0.5),
	spec("Farm", "farmRestMax", "Longest rest (seconds)", 3.5, 0.5, 20, 0.5),
	spec("Farm", "farmCoinEvery", "Seconds between coin pops", 2.5, 0.5, 10, 0.5),
	spec("Farm", "farmCoinRange", "Coins heard within", 120, 20, 300, 10),
	spec("Neighbours", "neighbourAppear", "Giants appear within", 340, 60, 600, 10),
	spec("Neighbours", "neighbourLeave", "Giants leave beyond", 400, 80, 700, 10),
	spec("Neighbours", "neighbourMax", "Most giants drawn at once", 18, 0, 42, 1, 8),
	spec("Neighbours", "neighbourBuildPerFrame", "Giants built per frame", 1, 1, 6, 1),
	spec("Neighbours", "neighbourFar", "Stand still beyond", 220, 0, 700, 10, 100),
	spec("Neighbours", "neighbourSwap", "Walk this far before the pick changes", 16, 0, 80, 2),
	spec("Neighbours", "neighbourTagDistance", "Stars shown within", 120, 20, 300, 10),
	spec("Travel", "shrineStandOff", "Shrine jump: distance from the gate", 14, 6, 60, 1),
	spec("Travel", "travelCameraDistance", "Camera distance after a jump", 16, 8, 40, 1),
	spec("Places", "placeNear", "Icon over a spot appears within", 24, 4, 60, 1),
	spec("Places", "placeReach", "E or gamepad reach", 14, 2, 40, 1),
	spec("Places", "placeTapReach", "Tap or click reach", 60, 10, 200, 5),
	spec("Places", "placeIconSize", "Icon size", 52, 28, 90, 2),
	spec("Places", "placeBookIconHeight", "Book icon height", 11, 5, 30, 1),
	spec("Places", "placeSmithIconHeight", "Smith icon height", 9, 4, 34, 1),
	spec("Board", "boardEvery", "Seconds between updates", 1.5, 1, 5, 0.5),
	spec("Board", "boardRows", "Rows", 8, 1, 8, 1),
	spec("Board", "boardDistance", "Readable from", 220, 40, 500, 10),
	spec("Controller", "padCardWait", "Seconds before A closes a card that came by itself", 0.8, 0, 3, 0.1),
	spec("Welcome back", "welcomeWait", "Seconds before the card", 1.5, 0, 10, 0.5),
	spec("Welcome back", "welcomeCount", "Seconds the gold counts up", 1.4, 0, 5, 0.1),
	spec("Guide", "guideIdle", "Seconds lost before arrows appear", 8, 1, 60, 1),
	spec("Guide", "guideProgress", "Studs nearer that counts as on the way", 10, 2, 40, 1),
	spec("Guide", "guideArrive", "Arrows end this close to the goal", 22, 6, 60, 1),
	spec("Guide", "guideArrows", "Ground arrows", 10, 2, 24, 1),
	spec("Guide", "guideSpacing", "Space between arrows", 9, 3, 16, 0.5),
	spec("Guide", "guideArrowSize", "Ground arrow size", 1.9, 0.5, 4, 0.1),
	spec("Guide", "guideClear", "Arrows this near the camera hide", 13, 0, 40, 1),
	spec("Guide", "guideStart", "First arrow ahead of the player", 6, 2, 20, 1),
	spec("Guide", "guideFlow", "Arrow flow speed", 8, 0, 30, 1),
	spec("Guide", "guideLift", "Arrow height above the ground", 0.5, 0.1, 3, 0.1),
	spec("Guide", "guideBounce", "Bounces per second", 1.4, 0.3, 4, 0.1),
	spec("Guide", "guidePulse", "Ring pulses per second", 1.2, 0.3, 4, 0.1),
	-- a touch device without a mouse gets the second number; the first ones leave a PC as it was
	spec("Power saving", "powerSmall", "30 poses a second below this % of the screen", 0, 0, 100, 1, 26),
	spec("Power saving", "powerTiny", "15 poses a second below this % of the screen", 0, 0, 100, 1, 9),
	spec("Power saving", "powerFar", "10 poses a second beyond (times its size)", 260, 60, 600, 10),
	spec("Power saving", "powerUnseen", "Poses a second out of view (0 = none)", 10, 0, 60, 1, 0),
	spec("Power saving", "powerMargin", "Out of view starts this far past the edge", 3, 1, 8, 0.1, 1.5),
	spec("Power saving", "powerMenu", "Poses a second behind an open menu", 60, 1, 60, 1, 12),
	spec("Power saving", "powerSquash", "Smallest change that resizes a creature", 0, 0, 0.1, 0.005, 0.015),
	spec("Power saving", "powerShadow", "Smallest part with a shadow (studs)", 0, 0, 20, 0.5, 4),
	spec("Power saving", "powerOutlines", "Most glowing outlines at once", 48, 0, 48, 1, 3),
	spec("Power saving", "powerSparks", "Share of the sparks and shards", 1, 0.2, 1, 0.05, 0.6),
	spec("Power saving", "powerScenery", "Scenery thinner than this hides (0 = none)", 0, 0, 40, 1, 7),
	spec("Power saving", "powerStatues", "Gate statues shown within", 2000, 40, 2000, 20, 180),
	spec("Pictures", "livePictures", "Most pictures moving at once", 60, 0, 60, 1, 1),
	spec("World boss", "worldStandOff", "Jump: distance from its feet", 58, 10, 100, 1),
	spec("World boss", "worldLookUp", "Jump: how far the view tilts up", 4, 0, 8, 0.5),
	spec("World boss", "worldBarDistance", "Health bar takes the goal's place within", 640, 0, 3000, 20),
	spec("World boss", "worldHurry", "Seconds left that turn red", 15, 0, 60, 1),
	spec("World boss", "worldSoulAhead", "Soul opens this far ahead, when you are not there", 12, 4, 40, 1),
	spec("Phoenix", "phoenixEmbers", "Fire around it", 1, 0, 3, 0.1),
	spec("Phoenix", "phoenixDive", "Seconds it dives from the sky", 1.3, 0.6, 3, 0.1),
	spec("Phoenix", "phoenixAsh", "Seconds it lies in ash", 1.1, 0.3, 4, 0.1),
	spec("Phoenix", "phoenixReborn", "Size when it rises again", 0.45, 0.1, 1, 0.05),
	spec("Phoenix", "phoenixFlight", "Seconds of the flight away", 2, 1, 4, 0.1),
	spec("Phoenix", "phoenixBlaze", "Soul: seconds the screen burns", 0.7, 0.2, 2, 0.1),
	spec("Tide Trident", "tideQuiet", "Seconds the water gathers", 0.75, 0.2, 2, 0.05),
	spec("Tide Trident", "tideRise", "Seconds the great wave rises", 0.9, 0.3, 2.5, 0.05),
	spec("Tide Trident", "tideRide", "Seconds the ride takes", 0.7, 0.3, 2, 0.05),
	spec("Tide Trident", "tideHang", "Seconds everything hangs still", 0.55, 0.2, 1.5, 0.05),
	spec("Tide Trident", "tideBeat", "Seconds between the pillars", 0.15, 0.05, 0.5, 0.01),
	spec("Tide Trident", "tideAfter", "Seconds shown after the hit", 0.75, 0.2, 2, 0.05),
	spec("Tide Trident", "tideShort", "Short scene: time against the full one", 0.32, 0.15, 1, 0.01),
	spec("Tide Trident", "tideWave", "Wave height against the creature", 1.2, 0.6, 1.8, 0.05),
	spec("Tide Trident", "tidePillar", "Pillar thickness", 1, 0.5, 1.6, 0.05),
	spec("Tide Trident", "tideTilt", "Outer pillars lean out (degrees)", 16, 0, 30, 1),
	spec("Tide Trident", "tideDrops", "Water drops", 40, 0, 80, 2, 18),
	spec("Abyss Anchor", "anchorWhirl", "Seconds it is whirled round", 0.95, 0.3, 2, 0.05),
	spec("Abyss Anchor", "anchorFly", "Seconds it flies up", 0.42, 0.15, 1.5, 0.02),
	spec("Abyss Anchor", "anchorSlack", "Seconds the chain hangs slack", 0.5, 0.1, 1.5, 0.05),
	spec("Abyss Anchor", "anchorTight", "Seconds the chain holds tight", 0.4, 0.1, 1.5, 0.05),
	spec("Abyss Anchor", "anchorFall", "Seconds it falls", 0.34, 0.15, 1.2, 0.02),
	spec("Abyss Anchor", "anchorHeave", "Seconds for each pull", 0.32, 0.12, 1, 0.02),
	spec("Abyss Anchor", "anchorHeaves", "Pulls until it is under", 3, 1, 5, 1),
	spec("Abyss Anchor", "anchorAfter", "Seconds shown after the hit", 0.8, 0.2, 2, 0.05),
	spec("Abyss Anchor", "anchorShort", "Short scene: time against the full one", 0.37, 0.2, 1, 0.01),
	spec("Abyss Anchor", "anchorSize", "Anchor size in the sky", 1, 0.5, 1.6, 0.05),
	spec("Abyss Anchor", "anchorSink", "How deep it is dragged (share of its height)", 0.62, 0.2, 0.95, 0.02),
	spec("Abyss Anchor", "anchorPool", "Whirlpool size", 1, 0.5, 1.4, 0.05),
	spec("Abyss Anchor", "anchorLinks", "Most chain links", 80, 20, 120, 2, 44),
	spec("Abyss Anchor", "anchorDrops", "Water drops", 40, 0, 80, 2, 18),
	spec("Wind-up", "windWater", "Water: size round the feet", 1, 0.4, 2, 0.05),
	spec("Wind-up", "windSpin", "Water and chain: turning speed", 1, 0.2, 3, 0.05),
	spec("Wind-up", "windLinks", "Chain links round the hunter", 16, 6, 30, 1, 12),
	spec("Wind-up", "windDrops", "Drops round the hunter", 9, 0, 24, 1, 6),
} :: { Spec }

local byId: { [string]: Spec } = {}
for _, s in Tune.specs do
	byId[s.id] = s
end

local store = Instance.new("Folder")
store.Name = "BossHuntTune"
store.Parent = ReplicatedStorage

function Tune.get(id: string): number
	local live = store:GetAttribute(id)
	return if type(live) == "number" then live else byId[id].default
end

-- nil puts the default back.
function Tune.set(id: string, value: number?)
	local s = byId[id]
	store:SetAttribute(id, if value then math.clamp(value, s.min, s.max) else nil)
end

function Tune.changed(id: string, listener: () -> ()): RBXScriptConnection
	return store:GetAttributeChangedSignal(id):Connect(listener)
end

return Tune
