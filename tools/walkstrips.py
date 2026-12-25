"""Draws and measures the walk without Studio: sh tests/strips.sh all > poses.txt; python3 tools/walkstrips.py poses.txt [Species ...]

Each strip: standing, then 8 moments of one stride, from the side and from the front. The marks on the ground stay where
they are in the world, so a planted foot must keep its place against them.
"""
import base64
import re
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
MESHES = ROOT / "src/client/fx/meshes"
OUT = ROOT / "assets/preview/walk"
CELL = 230
SS = 2


def load(name):
    parents, parts = {}, []
    files = sorted(MESHES.glob(f"{name}.luau")) + sorted(MESHES.glob(f"{name}_[0-9].luau"))
    for file in files:
        text = file.read_text()
        for seg, parent in re.findall(r'\{ "(\w+)", (false|"\w+"), [-\d.]+, [-\d.]+, [-\d.]+ \}', text):
            parents[seg] = None if parent == "false" else parent.strip('"')
        for m in re.finditer(r'\{ "(\w+)", "(\w)", ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), ([-\d.]+), "([^"]+)"', text):
            data = base64.b64decode(m[9])
            nv, nf, npal = struct.unpack_from("<3H", data)
            at = 6
            pal = np.frombuffer(data, np.uint8, npal * 3, at).reshape(-1, 3)
            at += npal * 3
            v = np.frombuffer(data, "<i2", nv * 3, at).reshape(-1, 3).astype(float)
            at += nv * 6
            f = np.frombuffer(data, "<u2", nf * 3, at).reshape(-1, 3)
            at += nf * 6
            c = np.frombuffer(data, np.uint8, nf * 3, at).reshape(-1, 3)
            low, high = v.min(0), v.max(0)
            size = np.array([float(m[i]) for i in (6, 7, 8)])
            center = np.array([float(m[i]) for i in (3, 4, 5)])
            v = (v - (low + high) / 2) / np.maximum(high - low, 1) * size + center
            parts.append((m[1], m[2], v, f, pal[c].mean(1)))
    return parents, parts


def read(path):
    runs, run, frame = [], None, None
    for line in open(path):
        w = line.split()
        if w[0] == "C":
            run = dict(name=w[1], size=int(w[2]), scale=float(w[3]), speed=float(w[4]), height=float(w[5]), frames=[])
            runs.append(run)
        elif w[0] == "M":
            frame = dict(label=w[1], walk=float(w[2]), z=float(w[3]), gait=float(w[4]), segs={})
            run["frames"].append(frame)
        elif w[0] == "S":
            n = np.array([float(x) for x in w[2:]])
            frame["segs"][w[1]] = (n[:3], n[3:].reshape(3, 3))
        elif w[0] == "P":
            n = np.array([float(x) for x in w[1:]])
            frame["at"], frame["stretch"] = n[:3], n[3:]
        elif w[0] == "E":
            run["seconds"] = float(w[1])
    return runs


def world(run, frame, seg, v):
    move, axes = frame["segs"][seg]
    return (v @ axes + move) * frame["stretch"] * run["scale"] + frame["at"]


def draw(run, parts, frame, view, span):
    side = CELL * SS
    image = Image.new("RGB", (side, side), (206, 224, 236))
    pen = ImageDraw.Draw(image)
    unit = side / span
    ground = side * 0.9
    light = np.array([-0.45, 0.75, -0.5])
    pen.rectangle([0, ground, side, side], fill=(134, 168, 104))
    faces = []
    for seg, mat, v, f, color in parts:
        p = world(run, frame, seg, v)
        tri = p[f]
        normal = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
        normal /= np.linalg.norm(normal, axis=1, keepdims=True) + 1e-9
        shade = np.ones(len(f)) if mat == "g" else 0.62 + 0.42 * np.clip(normal @ light, -0.6, 1)
        if view == "side":
            x, depth, toward = -(tri[:, :, 2] - frame["z"]), tri[:, :, 0], normal[:, 0]
        else:
            x, depth, toward = -tri[:, :, 0], -tri[:, :, 2], -normal[:, 2]
        keep = toward > -0.02
        xy = np.stack([side / 2 + x * unit, ground - tri[:, :, 1] * unit], 2)[keep]
        rgb = np.clip(color * shade[:, None], 0, 255).astype(int)[keep]
        faces += zip(depth.mean(1)[keep], xy.reshape(-1, 6).tolist(), map(tuple, rgb.tolist()))
    faces.sort(key=lambda item: item[0])
    for _, xy, rgb in faces:
        pen.polygon(xy, fill=rgb)
    pen.line([0, ground, side, ground], fill=(60, 90, 50), width=1)
    if view == "side":
        step = 2 * run["scale"] if run["height"] / run["scale"] < 30 else 6
        first = int(np.floor((frame["z"] - span) / step))
        for i in range(first, first + int(2 * span / step) + 2):
            x = side / 2 - (i * step - frame["z"]) * unit
            pen.rectangle([x - 2, ground, x + 2, ground + (22 if i % 4 == 0 else 12)], fill=(190, 40, 40) if i % 4 == 0 else (40, 60, 30))
    return image.resize((CELL, CELL), Image.LANCZOS)


def measure(run, parents, parts):
    """The soles over one stride: how low and how high the standing foot is, how far it slides, how high feet lift."""
    leg = lambda n: re.match(r"^(leg|shin|paw|foot)", n)
    ends = {}
    for seg, mat, v, *_ in parts:
        if leg(seg) and not any(leg(o) and parents[o] == seg for o in parents):
            ends.setdefault(seg, []).append(v)
    if not ends:
        return "no legs"
    frames = run["frames"][1:]
    scale = run["scale"]
    out, best = [], np.full(len(frames), np.inf)
    travel = abs(frames[-1]["z"] - frames[0]["z"]) / (len(frames) - 1)
    for seg, vs in ends.items():
        v = np.vstack(vs)
        stand = world(run, run["frames"][0], seg, v)
        sole = v[stand[:, 1] < stand[:, 1].min() + 0.25 * scale]
        paths = np.array([world(run, f, seg, sole) for f in frames])
        allv = np.array([world(run, f, seg, v)[:, 1].min() for f in frames])
        best = np.minimum(best, allv)
        mid = paths.mean(1)
        down = allv < min(allv.min() + 0.06 * scale, 0.15 * scale)
        both = down[1:] & down[:-1]
        slide = np.abs(np.diff(mid[:, 2]))[both].mean() / travel if both.any() else float("nan")
        out.append(f"{seg}: stand {stand[:,1].min()/scale:+.2f} low {allv.min()/scale:+.2f} lift {allv.max()/scale:.2f} down {down.mean():.0%} slides {slide:.0%} sideways {np.ptp(mid[:,0])/scale:.2f}")
    return f"stride {run['seconds']:.1f}s; lowest foot {best.min()/scale:+.2f}..{best.max()/scale:+.2f}\n   " + "\n   ".join(out)


def main():
    runs = read(sys.argv[1])
    wanted = [a for a in sys.argv[2:] if not a.startswith("-")]
    OUT.mkdir(parents=True, exist_ok=True)
    cache = {}
    for run in runs:
        name = run["name"]
        if wanted and name not in wanted:
            continue
        if name not in cache:
            cache = {name: load(name)}
        parents, parts = cache[name]
        print(f"{name} size {run['size']} x{run['scale']:.2f}: {measure(run, parents, parts)}", flush=True)
        if "-n" in sys.argv:
            continue
        stand = run["frames"][0]
        points = np.vstack([world(run, stand, seg, v) for seg, _, v, *_ in parts])
        extent = max(points[:, 1].max() * 1.2, np.ptp(points[:, 2]) * 1.12, np.ptp(points[:, 0]) * 1.12)
        chosen = [stand] + [run["frames"][1 + k * 4] for k in range(8)]
        sheet = Image.new("RGB", (CELL * 9, CELL * 2 + 18), "white")
        for row, view in enumerate(("side", "front")):
            for k, frame in enumerate(chosen):
                sheet.paste(draw(run, parts, frame, view, extent), (k * CELL, 18 + row * CELL))
        ImageDraw.Draw(sheet).text((6, 3), f"{name}  size {run['size']}  {run['speed']:.0f} studs/s  stride {run['seconds']:.1f} s   (stand, then 8 moments; ground marks stay put)", fill="black")
        sheet.save(OUT / f"{name}_{'normal' if run['size'] == 1 else 'colossal'}.png")


main()
