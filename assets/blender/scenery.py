"""Scenery kit: trees, rocks, buildings and the boss gate. Every piece stands on y = 0 at the origin and faces -z.
Placed by src/client/fx/Scenery.client.luau; collision is plain invisible parts from src/shared/World.luau."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
fresh()
RED, INK, STONE = ('#8e1f2c', '#d8443c'), ('#1c1a30', '#4a4470'), ('#6f6a86', '#d2cbdc')
def two(lo, hi, k=.5): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1])
def grad(lo, hi, y0, y1, k=.18): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, smooth(y0, y1, p[1]) + k * n[1])
def moss(lo, hi, m='#6fb84e', at=.55): lo, hi, m = rgb(lo), rgb(hi), rgb(m); return lambda p, n: mix(mix(lo, hi, .5 + .5 * n[1]), m, smooth(at, at + .25, n[1]))
wood = lambda p, n: mix(rgb('#4a2c2c'), rgb('#9a6244'), .45 + .35 * n[1] + .2 * math.sin(p[1] * 2.1 + p[0] * 3))
gold = two('#a8661a', '#ffd766')
S = Asset('Scenery'); T = Asset('Landmarks')

def leafcone(y0, y1, r, col, seed, seg=11, droop=.55):
    """One ragged skirt of a pine: a cone whose rim hangs in uneven points."""
    rnd = random.Random(seed); bm = bmesh.new(); top = bm.verts.new(B((0, y1, 0))); rim = []; mid = []; n = seg * 2
    for i in range(n):
        a = i / n * math.tau + rnd.uniform(-.06, .06); k = (1.0 if i % 2 == 0 else .72) * rnd.uniform(.9, 1.1); rim.append(bm.verts.new(B((math.cos(a) * r * k, y0 - (droop if i % 2 == 0 else -droop * .5) * rnd.uniform(.7, 1.2), math.sin(a) * r * k)))); mid.append(bm.verts.new(B((math.cos(a) * r * .5, y0 + (y1 - y0) * .42, math.sin(a) * r * .5))))
    inn = bm.verts.new(B((0, y0 + (y1 - y0) * .22, 0)))
    for i in range(n):
        j = (i + 1) % n; bm.faces.new((top, mid[j], mid[i])); bm.faces.new((mid[i], mid[j], rim[j], rim[i])); bm.faces.new((inn, rim[i], rim[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col, 24)
def pine(name, H, layers, seed, lo, hi):
    S.seg(name, (0, 0, 0)); S.add(name, tube([(0, -.5, 0), (.15, H * .3, .1), (0, H * .7, 0)], [H * .035, H * .026, H * .012], wood, 7, 4)); r0 = H * .27
    for i in range(layers):
        t = i / (layers - 1); y = H * (.2 + .58 * t); S.add(name, leafcone(y, y + H * (.3 - .06 * t), r0 * (1 - .74 * t), (lambda yy, rr: lambda p, n: mix(rgb(lo), rgb(hi), smooth(.25, 1.05, math.hypot(p[0], p[2]) / rr) * .75 + .3 * n[1] + .2 * (yy / H)))(y, r0 * (1 - .74 * t)), seed + i, 9 - i // 2))
pine('pine1', 34, 5, 1, '#0d3f3f', '#5fbf5a'); pine('pine2', 25, 4, 9, '#10484a', '#86cf5c')

def clump(c, r, seed, lo, hi):
    b = ball(c, r, None, sub=2, hard=24); rnd = random.Random(seed); cc = Vector(B(c))
    for v in b.bm.verts: v.co = cc + (v.co - cc) * rnd.uniform(.86, 1.12)
    top, R0 = c[1], (r if isinstance(r, (int, float)) else r[1]); b.color = lambda p, n: mix(rgb(lo), rgb(hi), .45 + .4 * n[1] + .3 * (p[1] - top) / R0); return b
def blossom(name, H, seed, lo, hi):
    rnd = random.Random(seed); S.seg(name, (0, 0, 0)); S.add(name, tube([(0, -.5, 0), (.6, H * .25, .2), (-.3, H * .48, 0), (.4, H * .66, .3)], [H * .062, H * .045, H * .036, H * .02], wood, 8, 9))
    for s, a in ((1, .4), (-1, 2.4), (1, 4.2)): S.add(name, tube([(0, H * .4, 0), (math.cos(a) * H * .16, H * .55, math.sin(a) * H * .16), (math.cos(a) * H * .27, H * .64, math.sin(a) * H * .27)], [H * .03, H * .02, H * .01], wood, 6, 4))
    for i in range(7):
        a = i / 6 * math.tau; d = 0 if i == 6 else H * .27; S.add(name, clump((math.cos(a) * d, H * (.68 + rnd.uniform(-.03, .08) + (.13 if i == 6 else 0)), math.sin(a) * d), (H * rnd.uniform(.17, .22), H * rnd.uniform(.12, .15), H * rnd.uniform(.17, .22)), seed * 10 + i, lo, hi))
blossom('blossom', 22, 3, '#c9508e', '#ffd9e8'); blossom('maple', 24, 6, '#b2331f', '#ffb347')

S.seg('bamboo', (0, 0, 0)); rnd = random.Random(12); cane = lambda p, n: mix(rgb('#2f7a3e'), rgb('#b6df6a'), .5 + .3 * n[0] + .25 * (1 if (p[1] % 3.4) < .35 else 0) * 1.6)
for i in range(7):
    x, z, h = rnd.uniform(-3, 3), rnd.uniform(-2.4, 2.4), rnd.uniform(20, 31); lx, lz = rnd.uniform(-3, 3), rnd.uniform(-2, 2); S.add('bamboo', tube([(x, -.4, z), (x + lx * .2, h * .5, z + lz * .2), (x + lx, h, z + lz)], [.42, .36, .16], cane, 6, 9))
    for k in range(5):
        t = .55 + k * .1; a = rnd.uniform(0, 6.28); q = Vector((x + lx * t * t, h * t, z + lz * t * t)); d = Vector((math.cos(a), .15, math.sin(a)))
        for e in (-.5, .2): dd = (d + Vector((-math.sin(a) * e, -.35, math.cos(a) * e))).normalized(); S.add('bamboo', tube([q, q + dd * 1.9 + Vector((0, .3, 0)), q + dd * 4.2 - Vector((0, .5, 0))], [.1, .62, .02], grad('#2f8a48', '#c9ea6c', 10, 30, .3), 4, 3, .16))

S.seg('bush', (0, 0, 0))
for i, (x, z, r) in enumerate(((0, 0, 2.1), (1.9, .5, 1.5), (-1.7, .4, 1.6), (.4, -1.5, 1.4))): S.add('bush', clump((x, r * .62, z), (r, r * .85, r), 40 + i, '#185a45', '#8ed45e'))
S.seg('fern', (0, 0, 0))
for i in range(9): a = i / 9 * math.tau + .2; L = 2.6 + .5 * (i % 3); S.add('fern', tube([(0, 0, 0), (math.cos(a) * L * .5, 1.7, math.sin(a) * L * .5), (math.cos(a) * L, .7, math.sin(a) * L)], [.12, .5, .02], grad('#1c6b46', '#a8e06a', 0, 2), 4, 4, .15))
S.seg('grass', (0, 0, 0)); rnd = random.Random(5)
for i in range(11): a = rnd.uniform(0, 6.28); d = rnd.uniform(0, 1.3); x, z = math.cos(a) * d, math.sin(a) * d; h = rnd.uniform(1.1, 2.2); S.add('grass', tube([(x, -.1, z), (x * 1.2, h * .6, z * 1.2), (x * 1.7, h, z * 1.7)], [.16, .12, .01], grad('#3f9a52', '#c8ee7a', 0, 2, .1), 3, 2, .4))
for nm, c1, c2 in (('flowerA', '#ffd24a', '#fff6c8'), ('flowerB', '#e86aa8', '#ffe0f0')):
    S.seg(nm, (0, 0, 0)); rnd = random.Random(7)
    for i in range(6):
        a = i * 1.05; d = .4 + .22 * i; x, z = math.cos(a) * d, math.sin(a) * d; h = rnd.uniform(.9, 1.7); S.add(nm, tube([(x, -.1, z), (x, h, z)], [.07, .05], '#3f9a52', 3, 1)); S.add(nm, lathe([(.05, -.05), (.42, .16), (.36, .24), (.06, .12)], lambda p, n, a1=c1, a2=c2: mix(rgb(a1), rgb(a2), .5 + .5 * n[1]), 5, (x, h, z), rot(12, i * 40, 8), hard=10))
S.seg('shroom', (0, 0, 0))
for x, z, h, r in ((0, 0, 2.7, 1.5), (1.5, .7, 1.5, .9), (-1.2, .9, 1.1, .7)):
    S.add('shroom', lathe([(.34 * r, -.2), (.24 * r, h * .6), (.3 * r, h)], '#f4e8d4', 7, (x, 0, z))); S.add('shroom', lathe([(r * .95, h - .12), (r, h + .1), (r * .75, h + .55 * r), (r * .3, h + .85 * r), (.02, h + .9 * r)], grad('#1f8fb0', '#7ff0e0', h - .2, h + r), 9, (x, 0, z))); S.add('shroom', lathe([(.3 * r, h - .02), (r * .88, h - .16), (r * .9, h - .05), (.3 * r, h + .06)], '#9dfff0', 9, (x, 0, z)), 'g')
ston = moss('#54506e', '#a9a3bd'); S.seg('rock1', (0, 0, 0)); S.add('rock1', rock((0, 1.6, 0), (6, 4.4, 5), ston, 3, 18)); S.add('rock1', rock((3.2, .8, 1), (3, 2.4, 3), ston, 4, 14))
S.seg('rock2', (0, 0, 0)); S.add('rock2', rock((0, 3.6, 0), (6.5, 9, 5.5), ston, 14, 20)); S.add('rock2', rock((-3, 1.2, -1), (4, 3.4, 4), ston, 15, 14)); S.add('rock2', rock((2.8, .8, -1.6), (2.6, 2, 2.6), ston, 16, 12))

cl = lambda p, n: mix(mix(rgb('#4b4668'), rgb('#9d93b4'), .45 + .3 * n[1] - .3 * n[2] + .1 * math.sin(p[1] * .55)), rgb('#5cab50'), smooth(.5, .75, n[1]))
for nm, sd in (('cliff1', 1), ('cliff2', 2)):
    S.seg(nm, (0, 0, 0)); rnd = random.Random(sd)
    for i in range(6): x = -20 + i * 8; h = rnd.uniform(34, 56); S.add(nm, rock((x, h / 2 - 5, rnd.uniform(-1, 5)), (rnd.uniform(11, 15), h, rnd.uniform(14, 20)), cl, sd * 20 + i, 22))
    for i in range(5): x = -18 + i * 9 + rnd.uniform(-2, 2); h = rnd.uniform(9, 20); S.add(nm, rock((x, h / 2 - 2, -7 + rnd.uniform(-1, 1)), (rnd.uniform(7, 11), h, rnd.uniform(7, 10)), cl, sd * 50 + i, 16))
S.seg('ledge', (0, 0, 0)); rnd = random.Random(33)
for i in range(6): x = -13.5 + i * 5.4; S.add('ledge', rock((x, 2.6 + rnd.uniform(-.2, .15), rnd.uniform(-.3, .3)), (rnd.uniform(6, 7.4), 7, rnd.uniform(3.4, 4.6)), cl, 80 + i, 16))

# ---- made things
def roof(at, w, d, h, over=.0, lift=1.2, col=None, ridge=.45, m=None):
    """Curved temple roof: eaves w x d, corners swept up, a ridge along x."""
    bm = bmesh.new(); at = Vector(at); N, K = 6, 5; rows = []
    for k in range(K + 1):
        t = k / K; hw, hd = w / 2 * (1 - t * (1 - ridge)), d / 2 * (1 - t) + .15 * t; y = h * (t ** 1.55); ring = []
        for sx, sz, ex, ez in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            for i in range(N): u = i / N; c = abs(2 * u - 1); ring.append(bm.verts.new(B(at + Vector(((sx + (ex - sx) * u) * hw, y + lift * (1 - t) ** 2.4 * c ** 3, (sz + (ez - sz) * u) * hd)))))
        rows.append(ring)
    M = N * 4; low = [bm.verts.new(v.co + B((0, -.55, 0))) for v in rows[0]]
    for a, b in [(low, rows[0])] + list(zip(rows, rows[1:])):
        for j in range(M): bm.faces.new((a[j], a[(j + 1) % M], b[(j + 1) % M], b[j]))
    bm.faces.new(rows[-1]); bm.faces.new(low); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col or two(*INK), 32)
S.seg('lantern', (0, 0, 0)); st = two(*STONE); S.add('lantern', lathe([(1.5, 0), (1.35, .6), (.7, .9), (.6, 3.4), (1.2, 4.0), (1.25, 4.4)], st, 6, hard=20)); S.add('lantern', lathe([(.85, 4.4), (.85, 6.0)], '#ffd98a', 6, hard=20), 'g')
for a in range(6): t = a / 6 * math.tau; S.add('lantern', box((math.cos(t) * .95, 5.2, math.sin(t) * .95), (.22, 1.7, .22), rgb('#4a4470'), rot(0, -math.degrees(t), 0)))
S.add('lantern', lathe([(2.0, 6.0), (1.9, 6.3), (.9, 6.9), (.25, 7.3), (.4, 7.7), (.02, 8.2)], two(*INK), 6, hard=20))
S.seg('paperlamp', (0, 0, 0)); S.add('paperlamp', tube([(0, 0, 0), (0, 7, 0), (.2, 9, 0), (1.6, 9.8, 0), (2.4, 9.6, 0)], [.28, .24, .22, .18, .1], two(*RED), 7, 8)); S.add('paperlamp', lathe([(.4, 7.0), (.95, 7.4), (1.1, 8.0), (.95, 8.7), (.4, 9.0)], '#ff9a52', 8, (2.3, 0, 0)), 'g'); S.add('paperlamp', lathe([(.5, 6.8), (.5, 7.05)], gold, 8, (2.3, 0, 0))); S.add('paperlamp', lathe([(.5, 9.0), (.45, 9.3)], gold, 8, (2.3, 0, 0)))
def torii(a, sg, k, at=(0, 0, 0)):
    q = lambda x, y, z=0: (at[0] + x * k, at[1] + y * k, at[2] + z * k)
    for s in (-1, 1): a.add(sg, tube([q(14 * s, 0), q(13.4 * s, 14), q(12.8 * s, 27)], [1.7 * k, 1.5 * k, 1.35 * k], two(*RED), 10, 3)); a.add(sg, lathe([(2.3 * k, 0), (2.2 * k, 2.6 * k), (1.8 * k, 3 * k)], two(*INK), 10, q(14 * s, 0)))
    a.add(sg, box(q(0, 20.6), (31 * k, 2 * k, 1.8 * k), two(*RED), None, .2 * k)); a.add(sg, box(q(0, 23.8, -.3), (3.4 * k, 4.6 * k, 1.4 * k), gold, None, .3 * k))
    pts = [q(-21, 30.4), q(-12, 27.9), q(0, 27.2), q(12, 27.9), q(21, 30.4)]; a.add(sg, tube(pts, [1.35 * k] * 3, two(*RED), 4, 12, 1, hard=20, twist=0)); a.add(sg, tube([(x * 1.06, y + 1.7 * k, z) for x, y, z in pts], [1.55 * k] * 3, two(*INK), 4, 12, .7, hard=20))
S.seg('torii', (0, 0, 0)); torii(S, 'torii', 1)
S.seg('fence', (0, 0, 0))
for x in (-4, 4): S.add('fence', box((x, 1.7, 0), (.9, 3.8, .9), two(*INK), None, .1)); S.add('fence', lathe([(.7, 3.6), (.55, 3.9), (.02, 4.6)], gold, 4, (x, 0, 0), rot(0, 45, 0), hard=20))
for y in (1.2, 2.6): S.add('fence', box((0, y, 0), (8, .5, .45), two(*RED), None, .08))
S.seg('cloud', (0, 0, 0))
for i, (x, y, z, r) in enumerate(((0, 0, 0, 9), (9, -1.5, 1, 7), (-9, -1, -1, 7.5), (16, -3, 0, 4.5), (-16, -3, 1, 4.6), (3, 3, 2, 6))): S.add('cloud', ball((x, y, z), (r, r * .62, r * .8), grad('#d9b9e6', '#fffaf6', -5, 5, .3), sub=2, hard=70))

# ---- landmarks
T.seg('smith', (0, 0, 0)); T.add('smith', box((0, .5, 2), (22, 1, 16), two(*STONE), None, .2)); T.add('smith', box((0, 7, 8.6), (19, 12, 1), wood, None, .1))
for s in (-1, 1): T.add('smith', box((9 * s, 7, 5), (1, 12, 8), wood, None, .1)); T.add('smith', tube([(9 * s, 1, -4), (9 * s, 13.4, -4)], [.7, .6], two(*RED), 8, 1)); T.add('smith', tube([(9.2 * s, 11.6, -4.2), (9.2 * s, 11.2, -4.2), (9.2 * s, 9.2, -4.2)], [.5, .9, .5], '#ffb45a', 8, 3), 'g')
T.add('smith', roof((0, 13, 2), 28, 21, 7.5, lift=2.6)); T.add('smith', roof((0, 19.4, 2), 15, 10, 5, lift=1.8)); T.add('smith', box((0, 24.4, 2), (8, .8, .9), gold, None, .2))
T.add('smith', box((0, 2.6, -2.2), (13, 3.2, 2.6), wood, None, .2)); T.add('smith', box((0, 4.4, -2.2), (14, .5, 3.4), two(*RED), None, .1))
for x, c in ((-3.6, '#b5283a'), (0, '#1f3f7a'), (3.6, '#b5283a')): T.add('smith', plate([(-1.6, 0), (1.6, 0), (1.6, -3.6), (0, -4.4), (-1.6, -3.6)], .14, c, rot(-6, 0, 0), (x, 13, -4.4)))
T.add('smith', plate([(-.35, -1.3), (.35, -1.3), (.35, -.7), (.9, -.7), (.9, -.45), (-.9, -.45), (-.9, -.7), (-.35, -.7)][::-1] + [(-.28, -.4), (0, 1.5), (.28, -.4)], .16, gold, rot(-6, 0, 0), (0, 11, -4.75), center=(0, -.55)))
T.add('smith', box((-14, 1, -3), (3, 2, 2.4), wood, None, .2)); T.add('smith', box((-14, 2.6, -3), (3.8, 1.2, 1.6), two('#2b2d3c', '#8b93a8'), None, .25)); T.add('smith', box((14, 1.8, -2), (4.4, 3.6, 4.4), two('#3a3348', '#786f8c'), None, .4)); T.add('smith', box((14, 1.7, -4.3), (2.4, 1.6, .4), '#ff7a2a'), 'g')
T.seg('book', (0, 0, 0)); T.add('book', lathe([(4.2, 0), (4, .9), (2.2, 1.4), (1.7, 4.4), (2.8, 5.2)], st, 8, hard=20))
for s in (-1, 1): T.add('book', box((1.9 * s, 6.3, -.2), (3.7, .5, 5), '#7a2233', rot(-28, 0, 9 * s), .1)); T.add('book', box((1.8 * s, 6.65, -.25), (3.4, .5, 4.6), '#fff1cf', rot(-28, 0, 9 * s), .05))
T.add('book', plate([(0, 1.3), (.35, .35), (1.3, 0), (.35, -.35), (0, -1.3), (-.35, -.35), (-1.3, 0), (-.35, .35)], .4, '#8ff3ff', None, (0, 10, 0), .5), 'g')
T.seg('bell', (0, 0, 0))
for s in (-1, 1): T.add('bell', tube([(6 * s, 0, 0), (5.4 * s, 13, 0)], [.9, .75], two(*RED), 9, 2)); T.add('bell', lathe([(1.5, 0), (1.4, 1.6)], two(*INK), 9, (6 * s, 0, 0)))
T.add('bell', box((0, 12.4, 0), (14, 1.2, 1.4), two(*RED), None, .15)); T.add('bell', roof((0, 13.4, 0), 18, 9, 4.6, lift=1.8)); T.add('bell', lathe([(2.75, 3.4), (2.9, 3.9), (2.5, 5), (2.3, 8), (1.9, 9.8), (.9, 10.7), (.3, 11), (.3, 12)], two('#3f6b58', '#d9a55a', .6), 16, hard=40)); T.add('bell', ring(2.45, .16, gold, (0, 7.6, 0), None, 20, 5)); T.add('bell', ring(2.66, .16, gold, (0, 4.8, 0), None, 20, 5))
T.seg('board', (0, 0, 0))
for s in (-1, 1): T.add('board', box((7 * s, 5.4, 0), (1, 11, 1), two(*INK), None, .12))
T.add('board', box((0, 6.6, 0), (14, 7.4, .7), wood, None, .1)); T.add('board', roof((0, 10.8, 0), 19, 5, 3, lift=1.4, col=two(*RED)))
T.seg('peak1', (0, 0, 0)); T.seg('peak2', (0, 0, 0)); snow = lambda p, n: mix(mix(rgb('#4a4a86'), rgb('#9a86c0'), .45 + .45 * n[1] - .25 * n[0]), rgb('#fff4fa'), smooth(.46, .56, p[1] / 200 + .10 * n[1] + .03 * math.sin(p[0] * .13 + p[2] * .1)))
def peak(sg, H, R0, seed):
    rnd = random.Random(seed); rows = []; bm = bmesh.new(); n = 14
    for k in range(6):
        t = k / 6; rows.append([bm.verts.new(B((math.cos(i / n * math.tau) * R0 * (1 - t) ** 1.25 * rnd.uniform(.78, 1.16), H * t + rnd.uniform(-.03, .03) * H, math.sin(i / n * math.tau) * R0 * (1 - t) ** 1.25 * rnd.uniform(.78, 1.16)))) for i in range(n)])
    top = bm.verts.new(B((rnd.uniform(-4, 4), H, 0)))
    for a, b in zip(rows, rows[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n])); bm.faces.new((a[j], b[(j + 1) % n], b[j]))
    for j in range(n): bm.faces.new((rows[-1][j], rows[-1][(j + 1) % n], top))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); T.add(sg, Shape(bm, snow, 8))
peak('peak1', 200, 130, 4); peak('peak2', 150, 125, 11)
T.seg('palace', (0, 0, 0)); T.add('palace', lathe([(60, 0), (56, 10), (50, 11)], two('#8f86b0', '#fff2e0'), 8, m=rot(0, 22.5, 0), hard=20))
y = 11
for k, (w, h) in enumerate(((74, 17), (56, 15), (40, 14), (26, 12))):
    T.add('palace', box((0, y + h / 2, 0), (w * .78, h, w * .6), two('#7a1f33', '#e0574a'), None, .4)); T.add('palace', box((0, y + h * .5, 0), (w * .72, h * .5, w * .62), '#ffcf6a'), 'g')
    for i in range(7): x = (i - 3) / 3 * w * .37; T.add('palace', box((x, y + h / 2, -w * .315), (w * .035, h, 1.2), two(*RED), None, .1))
    T.add('palace', roof((0, y + h - 1, 0), w * 1.18, w * .98, 9 - k * .8, lift=5 - k * .6, col=two('#1f5a6a', '#6fe0c8') if k % 2 == 0 else two('#1f4a6a', '#6fc8e0'), ridge=.55)); y += h + 5
T.add('palace', lathe([(1.6, 0), (2.6, 3), (1, 7), (.1, 16)], gold, 8, (0, y - 3, 0)))
for s in (-1, 1): T.add('palace', box((44 * s, 20, 6), (14, 20, 14), two('#7a1f33', '#e0574a'), None, .4)); T.add('palace', roof((44 * s, 29, 6), 24, 24, 11, lift=4, ridge=.1, col=two('#1f5a6a', '#6fe0c8'))); T.add('palace', box((44 * s, 20, 6), (11, 9, 14.4), '#ffcf6a'), 'g')
for i in range(9): a = i / 9 * math.tau; T.add('palace', ball((math.cos(a) * 62, -4, math.sin(a) * 50), (22, 11, 17), grad('#e0b8e6', '#fff6f2', -14, 8, .3), sub=2, hard=70))

# ---- Forest King's gate: carved wood in a stone frame, five empty sockets over the doors
g = Asset('ForestGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); bark = lambda p, n: mix(rgb('#3a2416'), rgb('#96653a'), .45 + .35 * n[1] + .22 * math.sin(p[1] * 1.3 + p[0] * .9)); leaf = lambda p, n: mix(rgb('#0c4a35'), rgb('#7fd45a'), .5 + .5 * n[1])
for s in (-1, 1):
    g.add('frame', rock((17.5 * s, 16, 0), (10, 36, 10), cl, 7 + s, 24)); g.add('frame', rock((24 * s, 10, 1), (11, 24, 11), cl, 17 + s, 20)); g.add('frame', rock((31 * s, 6, 1), (9, 15, 9), cl, 27 + s, 18))
    A = [(5 * s, 41, -1), (13 * s, 46, -1), (22 * s, 53, -2), (25 * s, 65, -4)]; g.add('frame', tube(A, [2.4, 2.1, 1.5, .1], lambda p, n: mix(rgb('#6b4526'), rgb('#ffe7a8'), smooth(44, 62, p[1])), 9, 14))
    for p0, p1, p2 in (((11 * s, 44.8, -1), (12 * s, 52, -4), (10 * s, 58, -6)), ((18 * s, 49.6, -1.4), (27 * s, 52, -1), (33 * s, 58, -2))): g.add('frame', tube([p0, p1, p2], [1.4, 1.1, .1], lambda p, n: mix(rgb('#6b4526'), rgb('#ffe7a8'), smooth(46, 57, p[1])), 8, 8))
    g.add('frame', tube([(12.4 * s, 0, -4.2), (14.6 * s, 12, -5.4), (12.6 * s, 24, -4.6), (15 * s, 35, -5)], [1.6, 1.1, .9, .3], bark, 8, 12))
g.add('frame', box((0, 34.5, 0), (34, 9, 6), bark, None, .8)); g.add('frame', box((0, 39.5, 0), (40, 2, 8), two(*INK), None, .4))
g.add('frame', blob([ball((0, 43, -3.4), (5, 5.2, 3.4), '#e8d8b0'), tube([(0, 41.5, -5), (0, 37.6, -7), (0, 35, -7.6)], [4.2, 2.6, 1.4], '#fff0cc', 12, 6, .8)], .6, 420))
for s in (-1, 1): g.add('frame', plate([(-1.5, -.8), (.2, -1.5), (2.2, .2), (2.5, 1.9), (.6, 1.2), (-1.2, .6)], .8, '#150c12', rot(0, -30 * s, 6 * s), (2.4 * s, 42.6, -6.6)) if s > 0 else mirror(plate([(-1.5, -.8), (.2, -1.5), (2.2, .2), (2.5, 1.9), (.6, 1.2), (-1.2, .6)], .8, '#150c12', rot(0, -30, 6), (2.4, 42.6, -6.6)))); e = plate([(-.8, -.2), (.9, .7), (1.2, 1.2), (-.3, .5)], .6, '#d8ff7a', rot(0, -30, 6), (2.5, 42.5, -7.1)); g.add('frame', e if s > 0 else mirror(e), 'g')
rnd = random.Random(3)
for i in range(26): a = rnd.uniform(-1, 1); x = a * 27; yb = 40 if abs(x) < 17 else 33 - (abs(x) - 17) * 1.4; L = rnd.uniform(4, 8); g.add('frame', tube([(x, yb, -4 + rnd.uniform(-1, 1)), (x + rnd.uniform(-1, 1), yb - L * .4, -5.4), (x + rnd.uniform(-1.5, 1.5), yb - L, -5)], [.5, 1.3, .05], leaf, 5, 4, .25, (1, 0, 0)))
for s in (1, -1):
    sg = 'doorR' if s > 0 else 'doorL'
    for i in range(4): g.add(sg, box(((1.65 + i * 3.25) * s, 15, 0), (3.15, 30, 1.8 + .3 * (i % 2)), bark, None, .3))
    for yy in (4, 26): g.add(sg, box((6.5 * s, yy, -.3), (12.8, 1.6, 2.6), two('#2f3848', '#8d99ac'), None, .3))
    g.add(sg, tube([(1.0 * s, 9, -1.4), (4.6 * s, 13, -1.8), (9.6 * s, 15.5, -1.5), (10.8 * s, 21, -1.4)], [.2, .55, .5, .1], gold, 6, 10)); g.add(sg, tube([(5 * s, 13.2, -1.8), (5.4 * s, 17, -1.7), (3.4 * s, 21, -1.4)], [.45, .4, .06], gold, 6, 6)); g.add(sg, ring(1.5, .3, gold, (1.9 * s, 11, -1.9), rot(90, 0, 0), 14, 5))
g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], two('#38334e', '#8c85a6'), 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, '#ffffff', (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

want = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['Scenery', 'Landmarks', 'ForestGate']
for a in (S, T, g):
    if a.name in want: a.bake().export()
def sheet(a, names, path, gap, cam, look, size=(1800, 800), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in a.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look, 0), lens=lens, size=size, bg=(.35, .45, .62))
if 'Scenery' in want: sheet(S, ['pine1', 'pine2', 'blossom', 'maple', 'bamboo', 'torii', 'lantern', 'paperlamp', 'fence'], 'scenery1', 3, (0, 26, -.95), 13); sheet(S, ['bush', 'fern', 'grass', 'flowerA', 'flowerB', 'shroom', 'rock1', 'rock2', 'ledge'], 'scenery2', 1.5, (0, 14, -.9), 2); sheet(S, ['cliff1', 'cliff2', 'cloud'], 'scenery3', 4, (0, 50, -.95), 20)
if 'Landmarks' in want: sheet(T, ['smith', 'book', 'bell', 'board'], 'land1', 4, (0, 24, -.95), 9); sheet(T, ['palace'], 'land2', 0, (30, 60, -1.3), 45); sheet(T, ['peak1', 'peak2'], 'land3', 0, (0, 120, -1.1), 70)
if 'ForestGate' in want:
    fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / 'assets/preview/gate.png', (22, 22, -95), (0, 28, 0), lens=42, size=(1300, 1100), bg=(.35, .45, .62))
