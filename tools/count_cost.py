#!/usr/bin/env python3
"""Counts what the game costs to draw and to move, without Studio: triangles, parts, draw calls, moved parts and memory.

    nice -n 19 python3 tools/count_cost.py            everything, for a phone
    nice -n 19 python3 tools/count_cost.py --pc       with a PC's settings
    nice -n 19 python3 tools/count_cost.py --models   only the table of models (fast)
    nice -n 19 python3 tools/count_cost.py --root DIR count another copy of the project (before and after)

These are counts and estimates, not measurements. See docs/performance.md for what they leave out.
"""
import argparse
import base64
import collections
import math
import pathlib
import re
import struct
import subprocess

HERE = pathlib.Path(__file__).resolve().parent.parent
PIECE = re.compile(r'\{ "([^"]+)", "([a-z])", ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), "([A-Za-z0-9+/=]*)" \}')

# Assumed sizes, for the estimates only. Roblox does not publish them.
VERTEX_BYTES = 40
INDEX_BYTES = 2
VIEW_TALL, VIEW_WIDE = 70, 20 / 9
# "at least 500 studs" at the lowest quality, says Roblox
LOW_DISTANCE = 500


def models(root):
    """asset -> pieces: seg, look, triangles, vertices as the graphics chip sees them"""
    found = {}
    for path in sorted((root / "src/client/fx/meshes").glob("*.luau")):
        asset = re.sub(r"_\d+$", "", path.stem)
        for m in PIECE.finditer(path.read_text()):
            raw = base64.b64decode(m[9])
            nv, nf, np = struct.unpack_from("<HHH", raw)
            at = 6 + np * 3 + nv * 6
            index = struct.unpack_from(f"<{nf * 3}H", raw, at)
            colour = raw[at + nf * 6 : at + nf * 9]
            # a corner shared by two colours is stored twice
            corners = len(set(zip(index, colour)))
            found.setdefault(asset, []).append(
                {"file": path.stem, "seg": m[1], "look": m[2], "tris": nf, "verts": corners}
            )
    return found


def group(asset):
    if asset.startswith("Soul") or asset == "DragonSpirit" or asset == "SunBird":
        return "soul"
    if asset.endswith("Gate"):
        return "gate"
    if "Scenery" in asset or asset == "Landmarks":
        return "scenery"
    return "other"


def play(root, phone, build, measure):
    """Runs the client in the fake Roblox and returns its lines, split at the tabs."""
    arguments = ["phone" if phone else "pc", str(build), str(measure)]
    code = [p for p in (root / "src/client/fx").rglob("*.luau") if p.parent.name != "meshes"] + list((root / "src/shared").rglob("*.luau"))
    code += [root / "src/client/Game" / f"{n}.luau" for n in ("Fx", "Safety", "Data", "Targets", "Farm", "Neighbours", "Wander")]
    code += [root / "src/client/ui/Tags.luau"]
    for path in code:
        name = str(path.relative_to(root / "src"))[: -len(".luau")]
        arguments += [re.sub(r"\.client$", "", name), path.read_text()]
    for path in (root / "src/client/fx/meshes").glob("*.luau"):
        count = iter(range(10**6))
        text = re.sub(r'"[A-Za-z0-9+/=]{40,}"', lambda _: f'"{path.stem}#{next(count)}"', path.read_text())
        arguments += [f"client/fx/meshes/{path.stem}", text]
    done = subprocess.run(
        [HERE / "tools/bin/luau", "tools/count_cost.luau", "-a", *arguments], cwd=HERE, capture_output=True, text=True
    )
    if done.returncode:
        raise SystemExit(done.stdout[-1500:] + done.stderr[-3000:])
    return [line.split("\t") for line in done.stdout.splitlines()]


def in_view(part, eye, look):
    x, y, z, r = part
    d = (x - eye[0], y - eye[1], z - eye[2])
    right = (-look[2], 0, look[0])
    n = math.hypot(right[0], right[2]) or 1
    right = (right[0] / n, 0, right[2] / n)
    up = (right[1] * look[2] - right[2] * look[1], right[2] * look[0] - right[0] * look[2], right[0] * look[1] - right[1] * look[0])
    ahead = sum(a * b for a, b in zip(d, look))
    if ahead < -r:
        return False
    tall = math.radians(VIEW_TALL / 2)
    wide = math.atan(math.tan(tall) * VIEW_WIDE)
    for axis, half in ((right, wide), (up, tall)):
        side = abs(sum(a * b for a, b in zip(d, axis)))
        if side * math.cos(half) - ahead * math.sin(half) > r:
            return False
    return True


def table(rows, head):
    rows = [head] + [[f"{c:,}" if isinstance(c, int) else str(c) for c in r] for r in rows]
    wide = [max(len(r[i]) for r in rows) for i in range(len(head))]
    for i, r in enumerate(rows):
        print("| " + " | ".join(c.ljust(w) if j == 0 else c.rjust(w) for j, (c, w) in enumerate(zip(r, wide))) + " |")
        if i == 0:
            print("|" + "|".join("-" * (w + 1) + (" " if j == 0 else ":") for j, w in enumerate(wide)) + "|")


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("--pc", action="store_true")
    ask.add_argument("--models", action="store_true")
    ask.add_argument("--root", type=pathlib.Path, default=HERE)
    ask.add_argument("--build", type=float, default=8, help="seconds to let each place fill up")
    ask.add_argument("--measure", type=float, default=6, help="seconds to count at each place")
    o = ask.parse_args()

    found = models(o.root)
    info = "".join((o.root / "src/client/fx" / f).read_text() for f in ("Creatures.luau", "CreatureData.luau"))
    creatures = set(re.findall(r"^\t(\w+) = \{ height", info, re.M))
    kinds = collections.defaultdict(list)
    for asset, pieces in found.items():
        kind = "creature" if asset in creatures else group(asset)
        tris, verts = sum(p["tris"] for p in pieces), sum(p["verts"] for p in pieces)
        kinds[kind].append([asset, len(pieces), tris, verts, round((verts * VERTEX_BYTES + tris * 3 * INDEX_BYTES) / 1024)])
    for kind in ("creature", "soul", "gate", "scenery", "other"):
        print(f"\n### {kind}\n")
        table(sorted(kinds[kind], key=lambda r: -r[2]), ["model", "parts", "triangles", "vertices", "mesh KB (est.)"])
    total = sum(r[4] for rows in kinds.values() for r in rows)
    print(f"\nAll {len(found)} models are kept: {sum(r[2] for v in kinds.values() for r in v):,} triangles, about {total / 1024:.0f} MB of mesh.")
    art = sum(p.stat().st_size for p in (o.root / "src/client/ui/art").glob("*.luau")) if (o.root / "src/client/ui/art").exists() else 0
    print(f"Models use no textures. The packed interface pictures are {art / 1024 / 1024:.1f} MB of text.")
    if o.models:
        return

    by_id = {}
    for asset, pieces in found.items():
        n = collections.Counter()
        for p in pieces:
            by_id[f"{p['file']}#{n[p['file']]}"] = p
            n[p["file"]] += 1

    parts, cameras, writes, extras = collections.defaultdict(list), {}, collections.defaultdict(dict), collections.defaultdict(collections.Counter)
    for line in play(o.root, not o.pc, o.build, o.measure):
        if line[0] == "part":
            _, name, mesh, shadow, clear, x, y, z, r = line
            parts[name].append((mesh, shadow == "1", clear == "1", (float(x), float(y), float(z), float(r))))
        elif line[0] == "camera":
            cameras[line[1]] = [float(v) for v in line[2:]]
        elif line[0] == "write":
            writes[line[1]][line[2]] = float(line[3])
        elif line[0] == "extra":
            extras[line[1]][line[2]] += 1
            if line[2] == "ParticleEmitter":
                extras[line[1]]["particles/s"] += float(line[3])
        else:
            print("  ".join(line))

    print(f"\n### standing in the world ({'PC' if o.pc else 'phone'} settings)\n")
    rows = []
    for name in cameras:
        here = parts[name + "/scenery"] + parts[name + "/gates"]
        rows.append([name, len(parts[name + "/scenery"]), len(parts[name + "/gates"]), sum(by_id[p[0]]["tris"] if p[0] in by_id else 12 for p in here), sum(p[1] for p in here)])
    table(rows, ["place", "scenery parts", "gate parts", "triangles", "with shadow"])

    print("\n### on screen (nothing hidden behind something else is left out)\n")
    rows, moves = [], []
    for name, cam in cameras.items():
        eye, look = cam[:3], cam[3:]
        near, seen = [], []
        for p in parts[name + "/scenery"] + parts[name + "/gates"] + parts[name]:
            if in_view(p[3], eye, look):
                seen.append(p)
                if math.dist(p[3][:3], eye) - p[3][3] <= LOW_DISTANCE:
                    near.append(p)
        tris = lambda list: sum(by_id[p[0]]["tris"] if p[0] in by_id else 12 for p in list)
        own = [p for p in parts[name]]
        rows.append([name, len(seen), tris(seen), len({(p[0], p[1], p[2]) for p in seen}), tris(near), len({(p[0], p[1], p[2]) for p in near}), len(own), tris(own), int(extras[name]["ParticleEmitter"]), int(extras[name]["Highlight"])])
        w = writes[name]
        single = sum(v for k, v in w.items() if "." in k)
        moves.append([name, round(w.get("BulkMoveTo calls", 0), 1), round(w.get("BulkMoveTo parts", 0)), round(single, 1), round(w.get("MeshPart.Size", 0), 1), round(w["CFrame products"])])
    table(rows, ["place", "parts", "triangles", "draw calls", "tri <500", "calls <500", "creature parts", "creature tri", "emitters", "highlights"])
    print("\n### every frame\n")
    table(moves, ["place", "bulk moves", "parts moved", "single writes", "of these Size", "CFrame products"])


if __name__ == "__main__":
    main()
