"""Draws the shots printed by tests/storyboard.luau into one sheet. Used by tools/storyboard.sh."""
import base64, math, pathlib, re, sys
import numpy as np
from PIL import Image, ImageDraw

W, H, COLS, NEAR = 480, 270, 4, 0.3
MESHES = pathlib.Path(__file__).resolve().parent.parent / 'src/client/fx/meshes'
ROW = re.compile(r'\{ "(\w+)", "(\w)", ([-\d., ]+), "([A-Za-z0-9+/=]+)" \}')
cache = {}

def asset(name):
    rows = []
    for f in [MESHES / f'{name}.luau'] + [MESHES / f'{name}_{i}.luau' for i in range(2, 10)]:
        if f.exists(): rows += ROW.findall(f.read_text())
    out = []
    for _, _, _, data in rows:
        b = base64.b64decode(data); nv, nf, n = map(int, np.frombuffer(b, '<u2', 3)); at = 6
        pal = np.frombuffer(b, 'u1', n * 3, at).reshape(-1, 3) / 255; at += n * 3
        v = np.frombuffer(b, '<i2', nv * 3, at).reshape(-1, 3) / 64000; at += nv * 6
        f = np.frombuffer(b, '<u2', nf * 3, at).reshape(-1, 3); at += nf * 6
        c = np.frombuffer(b, 'u1', nf * 3, at).reshape(-1, 3); out.append((v, f.astype(int), pal[c].mean(1)))
    return out

def ball():
    n, m = 24, 14; v = [(math.sin(j / m * math.pi) * math.cos(i / n * math.tau) / 2, math.cos(j / m * math.pi) / 2, math.sin(j / m * math.pi) * math.sin(i / n * math.tau) / 2) for j in range(m + 1) for i in range(n)]
    f = [t for j in range(m) for i in range(n) for a, b, c, d in [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)] for t in ((a, b, c), (a, c, d))]
    return np.array(v), np.array(f), np.ones((len(f), 3))

def box():
    v = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]); q = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    f = np.array([t for a, b, c, d in q for t in ((a, b, c), (a, c, d))]); return v, f, np.ones((len(f), 3))

def mesh(key):
    if key not in cache:
        if key in ('ball', 'box'): cache[key] = ball() if key == 'ball' else box()
        else:
            name = key.split(':')[0]
            for i, m in enumerate(asset(name), 1): cache[f'{name}:{i}'] = m
    return cache[key]

def matrix(n): return np.array(n[3:]).reshape(3, 3).T, np.array(n[:3])
SUN = np.array([-.45, .8, -.4]); SUN = SUN / np.linalg.norm(SUN)

def draw(shot):
    t, fov, floor, cam, parts = shot; R, P = matrix(cam); k = H / 2 / math.tan(math.radians(fov) / 2)
    img = Image.new('RGB', (W, H), (40, 34, 74)); d = ImageDraw.Draw(img, 'RGBA'); tris = []
    def add(v, f, col, alpha, cull=True, bias=0.0):
        c = (v - P) @ R; p = c[f]; z = -p[:, :, 2]; keep = z.min(1) > NEAR
        crossing = (~keep) & (z.max(1) > NEAR)
        for tri, co in zip(p[crossing], col[crossing]):
            poly = []
            for a, b in zip(tri, np.roll(tri, -1, 0)):
                za, zb = -a[2] - NEAR, -b[2] - NEAR
                if za > 0: poly.append(a)
                if za * zb < 0: poly.append(a + (b - a) * za / (za - zb))
            if len(poly) > 2: poly = np.array(poly); emit(poly, co, alpha, cull, bias)
        p, z, co = p[keep], z[keep], col[keep]
        if not len(p): return
        x, y = W / 2 + p[:, :, 0] / z * k, H / 2 - p[:, :, 1] / z * k
        area = (x[:, 1] - x[:, 0]) * (y[:, 2] - y[:, 0]) - (x[:, 2] - x[:, 0]) * (y[:, 1] - y[:, 0])
        on = (x.max(1) > 0) & (x.min(1) < W) & (y.max(1) > 0) & (y.min(1) < H) & ((area < 0) | (not cull))
        for xx, yy, zz, cc in zip(x[on], y[on], z[on].mean(1) + bias, co[on]): tris.append((zz, tuple(zip(xx, yy)), (*(int(q) for q in cc), alpha)))
    def emit(poly, co, alpha, cull, bias):
        z = -poly[:, 2]; x, y = W / 2 + poly[:, 0] / z * k, H / 2 - poly[:, 1] / z * k
        area = sum(x[i - 1] * y[i] - x[i] * y[i - 1] for i in range(len(x)))
        if area < 0 or not cull: tris.append((z.mean() + bias, tuple(zip(x, y)), (*(int(q) for q in co), alpha)))
    n = 26; s = 12.0; cx, cz = round(P[0] / s) * s, round(P[2] / s) * s
    g = np.array([(cx + (i - n) * s, floor, cz + (j - n) * s) for i in range(2 * n + 1) for j in range(2 * n + 1)]); w = 2 * n + 1
    q = [(i * w + j, i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j, (i + j) % 2) for i in range(2 * n) for j in range(2 * n)]
    f = np.array([t for a, b, c_, e, _ in q for t in ((a, b, c_), (a, c_, e))]); col = np.array([(120, 116, 130) if o else (104, 100, 116) for *_, o in q for _ in (0, 1)], float)
    add(g, f, col, 255, bias=0)
    ground = sorted(tris, key=lambda t: -t[0]); tris = []
    for key, trans, neon, rgb, size, cf in parts:
        if key.startswith('Fx:') and max(size) > 300: continue
        v, f, col = mesh(key); r, p = matrix(cf); v = (v * np.array(size)) @ r.T + p
        # what is under the ground is hidden, as in the game
        under = v[f][:, :, 1].max(1) < floor
        c = col * np.array(rgb) * 255
        if neon: c = c * .75 + 60 * np.array(rgb)
        else:
            nrm = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); nrm = nrm / np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-9)
            c = c * (.62 + .5 * np.maximum(0, nrm @ SUN))[:, None]
        add(v, f[~under], np.minimum(255, c)[~under], int(255 * (1 - trans)))
    for _, pts, c in ground + sorted(tris, key=lambda t: -t[0]): d.polygon(pts, fill=c)
    d.text((6, 4), f'{t}s  fov {fov:.0f}', fill=(255, 255, 255, 255)); return img

shots = []
for line in open(sys.argv[1]):
    w = line.split()
    if not w: continue
    if w[0] == 'shot': n = list(map(float, w[2:])); shots.append((w[1], n[0], n[1], n[2:], []))
    elif w[0] == 'part': n = list(map(float, w[2:])); shots[-1][4].append((w[1], n[0], n[1] > 0, n[2:5], n[5:8], n[8:]))
    elif w[0] == 'end': print('scene ends at', w[1], 's')
rows = math.ceil(len(shots) / COLS); sheet = Image.new('RGB', (W * COLS, H * rows))
for i, s in enumerate(shots): sheet.paste(draw(s), (i % COLS * W, i // COLS * H))
sheet.save(sys.argv[2]); print(sys.argv[2], len(shots), 'pictures')
