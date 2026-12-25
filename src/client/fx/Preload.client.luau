-- Builds every model while the player looks around, so the first dragon or phoenix never causes a hitch.
local Mesh = require(script.Parent:WaitForChild("Mesh"))
Mesh.preload({ "Scenery", "Landmarks", "ForestGate", "Fx", "JadeSaber", "JellySpirit", "Soul", "DragonSpirit", "WildBoar", "SoulAcorn", "SoulBamboo", "SoulMoon", "SoulStar", "SoulHeart", "SoulLotus", "SunBird", "SunSpear", "ThunderHammer", "JinguBang", "MoonWolf", "BambooBear", "JadeGolem", "BullDemon", "ForestKing", "DesertScenery", "DesertGate", "Scarab", "Scorpion", "Cobra", "JackalGuard", "StoneSphinx", "SandColossus", "ScarabSickle", "StormRing", "SoulSun", "SoulJar", "SoulPyramid", "LavaScenery", "LavaGate", "FireLizard", "MagmaTurtle", "LavaHound", "ObsidianKnight", "VolcanoDragon", "Dragonmaw", "DragonScythe", "SoulEmber", "SoulObsidian", "SoulFangs", "NineTails", "SoulFox" })
workspace:SetAttribute("FxReady", true)
-- Underwater Palace: after the flag, so the closed region never keeps anyone waiting.
Mesh.preload({ "TideTrident", "AbyssAnchor", "SoulClam", "SoulLantern", "SoulClaw" })
