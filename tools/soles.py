"""Writes src/client/fx/Soles.luau: the points of each foot that can touch the ground when its leg is turned.

The game bakes and frees the mesh data, so the walk cannot look them up itself. Run again after a creature with legs that
hang down is added or remodelled: python3 tools/soles.py
"""
import re

import numpy as np

from walkmesh import ROOT, load

creatures = "".join((ROOT / "src/client/fx" / f).read_text() for f in ("Creatures.luau", "CreatureData.luau"))
SPRAWL = {"Scarab", "NewtsCradle", "StillAlive", "WaterStrider", "PearlCrab", "Scorpion", "FireLizard", "TideKraken", "GraveToad", "SkullSpider", "SilkWidow", "TuskSeal", "ClockworkEmpress", "PeonySnapper", "OrchidMantis", "LighthouseCrab", "DrownedJunk", "BirthdayBehemoth", "SqueezeCroc", "DrillBeetle", "OpalAxolotl", "Chainipede", "LevelCroc", "TouchUp", "ChopstickInsect", "EarlyRiser", "ItsyPiper", "Siegetail", "Emberfist", "Faultmaw", "Venomlash", "Dirge", "Hundredhand", "HollowKing", "Worldbearer", "Vitriol", "Taotie"}
names = [n for n in re.findall(r"^\t(\w+) = \{ leg = ", creatures, re.M) if n not in SPRAWL]

lines = [
    "-- Made by tools/soles.py from the meshes: per leg the points of its foot that can touch the ground, { y, z } at scale 1.",
    "return {",
]
for name in sorted(names):
    parents, parts = load(name)
    lines.append(f"\t{name} = {{")
    for leg in sorted(s for s in parents if s.startswith("leg")):
        end = leg.replace("leg", "shin")
        end = end if end in parents else leg
        v = np.vstack([p[2] for p in parts if p[0] == end])[:, 1:]
        points = []
        for angle in np.radians(np.arange(-60, 61, 5)):
            low = v[np.argmin(v[:, 0] * np.cos(angle) - v[:, 1] * np.sin(angle))]
            if all(np.hypot(*(low - p)) > 0.012 * np.ptp(v[:, 0]) for p in points):
                points.append(low)
        text = ", ".join(f"{{ {y:.2f}, {z:.2f} }}" for y, z in points)
        lines.append(f"\t\t{leg} = {{ {text} }},")
    lines.append("\t},")
lines.append("} :: { [string]: { [string]: { { number } } } }")
(ROOT / "src/client/fx/Soles.luau").write_text("\n".join(lines) + "\n")
