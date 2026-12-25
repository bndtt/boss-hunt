#!/usr/bin/env python3
"""A rough contact sheet of one strike without Studio: framing and timing only. No particles, bloom, faces or avatar pose.
   tools/film.py CloudFan WildBoar full 0.25 out.png"""
import base64, math, pathlib, re, struct, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parent.parent
weapon, species, mode, step, out = sys.argv[1:6]
W, H = 480, 270
MESH = {}
args = []
for pattern in ('src/client/fx/*.luau', 'src/client/fx/strikes/*.luau', 'src/shared/*.luau'):
    for f in sorted(ROOT.glob(pattern)):
        args += [str(f.relative_to(ROOT / 'src')).removesuffix('.luau').removesuffix('.client'), f.read_text()]
WANT = {weapon, species, 'Fx', 'DragonSpirit', 'SunBird', 'Scarab'} | set(re.findall(r'"(Soul\w*)"', (ROOT / 'src/client/fx/Palette.luau').read_text()))
for f in sorted((ROOT / 'src/client/fx/meshes').glob('*.luau')):
    name = re.sub(r'_\d+$', '', f.stem)
    if name not in WANT: continue
    text = f.read_text()
    data = re.findall(r'"([A-Za-z0-9+/=]{60,})"', text)
    MESH.setdefault(name, []).append((int(f.stem[len(name) + 1:] or 1), data))
    args += [f'client/fx/meshes/{f.stem}', re.sub(r'"[A-Za-z0-9+/=]{60,}"', '"A"', text)]
def read(d):
    b = base64.b64decode(d); nv, nf, npal = struct.unpack_from('<3H', b)
    pal = np.frombuffer(b, np.uint8, npal * 3, 6).reshape(-1, 3) / 255; at = 6 + npal * 3
    v = np.frombuffer(b, '<i2', nv * 3, at).reshape(-1, 3).astype(float); at += nv * 6
    f = np.frombuffer(b, '<u2', nf * 3, at).reshape(-1, 3); at += nf * 6
    c = pal[np.frombuffer(b, np.uint8, nf * 3, at).reshape(-1, 3)].mean(1)
    lo, hi = v.min(0), v.max(0); return (v - (lo + hi) / 2) / np.maximum(hi - lo, 1), f, c
SHAPE = {}
for name, files in MESH.items():
    for i, d in enumerate(d for _, ds in sorted(files) for d in ds): SHAPE[f'{name}#{i + 1}'] = d
def cube():
    v = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]); f = []
    for a, b, c, d in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): f += [(a, b, c), (a, c, d)]
    return v, np.array(f), np.ones((12, 3))
def sphere(n=10, m=6):
    v = [(.5 * math.sin(math.pi * j / m) * math.cos(math.tau * i / n), .5 * math.cos(math.pi * j / m), .5 * math.sin(math.pi * j / m) * math.sin(math.tau * i / n)) for j in range(m + 1) for i in range(n)]; f = []
    for j in range(m):
        for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; f += [(a, b, a + n), (b, b + n, a + n)]
    return np.array(v), np.array(f), np.ones((len(f), 3))
CACHE = {'box': cube(), 'ball': sphere()}
def shape(k):
    if k not in CACHE: CACHE[k] = read(SHAPE[k])
    return CACHE[k]
text = subprocess.run([str(ROOT / 'tools/bin/luau'), 'tools/film.luau', '-a', weapon, species, mode, step, *args], cwd=ROOT, capture_output=True, text=True)
print(text.stderr[-1500:])
frames = []
for line in text.stdout.splitlines():
    if line[0] == 'F': frames.append((np.array(line.split()[1:], float), []))
    elif line[0] == 'P': w = line.split(); frames[-1][1].append((w[1], np.array(w[2:], float)))
    else: print(line)
SUN = np.array([.4, .8, .45])
def paint(cam, parts):
    t, fov = cam[:2]; eye = cam[2:5]; axes = np.stack([cam[5:8], cam[8:11], cam[11:14]]); k = H / 2 / math.tan(math.radians(fov / 2))
    img = Image.new('RGB', (W, H), (26, 26, 66)); d = ImageDraw.Draw(img, 'RGBA'); near = .3
    # ground rings every 10 studs and the edge of a boss arena
    base = np.array([parts_mid[0], 0, parts_mid[2]]); y0 = parts_mid[1]
    for rad in (10, 20, 30, 40, 50, 60, 74):
        pts = [(base + (rad * math.cos(a), y0, rad * math.sin(a)) - eye) @ axes.T for a in np.linspace(0, math.tau, 60)]
        for p, q in zip(pts, pts[1:]):
            if p[2] > near and q[2] > near: d.line([(W / 2 + p[0] / p[2] * k, H / 2 - p[1] / p[2] * k), (W / 2 + q[0] / q[2] * k, H / 2 - q[1] / q[2] * k)], fill=(90, 90, 150) if rad < 74 else (255, 80, 80))
    P, D, C = [], [], []
    for key, a in parts:
        v, f, c = shape(key); neon, tr = a[0], a[1]; m = np.stack([a[11:14], a[14:17], -a[17:20]])
        w = (v * a[5:8]) @ m + a[8:11]; tri = w[f]; n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
        s = (tri - eye) @ axes.T; ok = (s[:, :, 2] > near).all(1)
        if not ok.any(): continue
        s, n, cc = s[ok], n[ok], c[ok] * a[2:5]
        lit = np.ones(len(s)) if neon else .5 + .5 * np.abs(n @ SUN)
        xy = np.stack([W / 2 + s[:, :, 0] / s[:, :, 2] * k, H / 2 - s[:, :, 1] / s[:, :, 2] * k], 2)
        P.append(xy); D.append(s[:, :, 2].mean(1)); C.append(np.concatenate([np.clip(cc * lit[:, None], 0, 1) * 255, np.full((len(s), 1), (1 - tr) * 255)], 1))
    if P:
        P, D, C = np.concatenate(P), np.concatenate(D), np.concatenate(C).astype(int)
        for i in np.argsort(-D):
            if np.abs(P[i]).max() < 4000: d.polygon([tuple(q) for q in P[i]], fill=tuple(C[i]))
    d.text((6, 4), f'{t:.2f}s fov {fov:.0f}', fill='white'); return img
import collections
mid = [a[8:11] for k, a in frames[0][1] if k.startswith(species + '#')]
parts_mid = np.mean(mid, 0); parts_mid[1] = 0
sheet = Image.new('RGB', (W * 4, H * math.ceil(len(frames) / 4)))
for i, (cam, parts) in enumerate(frames): sheet.paste(paint(cam, parts), (i % 4 * W, i // 4 * H))
sheet.save(out); print(len(frames), 'frames', out)
