-- Builds every model while the player looks around, so the first dragon or phoenix never causes a hitch.
local Mesh = require(script.Parent:WaitForChild("Mesh"))
Mesh.preload({ "Scenery", "Landmarks", "ForestGate", "Fx", "JadeSaber", "JellySpirit", "WildBoar", "Soul", "SoulBamboo", "SoulMoon", "SoulStar", "SoulHeart", "SoulLotus", "DragonSpirit", "SunBird", "SunSpear", "ThunderHammer", "JinguBang", "MoonWolf", "BambooBear", "JadeGolem", "BullDemon", "ForestKing", "DesertScenery", "DesertGate", "Scarab", "Scorpion", "Cobra", "JackalGuard", "StoneSphinx", "SandColossus", "SoulSun", "SoulJar", "SoulPyramid" })
workspace:SetAttribute("FxReady", true)
