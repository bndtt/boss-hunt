"""The farm village: great gate, bell tower, homes, mill, stalls, lantern lines, and the farm fences in wood, stone and gold.
Every piece stands on y = 0 at the origin and faces -z. Placed by src/client/fx/Village.luau; nothing here is solid."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
fresh()
def two(lo, hi, k=.5): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1])
def grad(lo, hi, y0, y1, k=.18): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, smooth(y0, y1, p[1]) + k * n[1])
RED, INK, STONE = two('#8e1f2c', '#d8443c'), two('#1c1a30', '#4a4470'), two('#6f6a86', '#d2cbdc')
TEAL, THATCH = two('#1f5a6a', '#6fd0c0'), two('#8a5a34', '#e8bc72')
wood = lambda p, n: mix(rgb('#4a2c2c'), rgb('#9a6244'), .45 + .35 * n[1] + .2 * math.sin(p[1] * 2.1 + p[0] * 3))
pale = lambda p, n: mix(rgb('#7a5236'), rgb('#cf9a62'), .5 + .3 * n[1] + .16 * math.sin(p[0] * 1.7 + p[1] * 2.3 + p[2]))
gold = two('#b06a14', '#ffe07a'); cream = two('#c9b096', '#fff4dc'); GLOW, WARM = '#ffb45a', '#ffd98a'
A = Asset('VillageScenery')

def roof(at, w, d, h, lift=1.2, col=None, ridge=.45, N=4, K=4, lip=.55):
    """Curved temple roof: eaves w x d, corners swept up, a ridge along x."""
    bm = bmesh.new(); at = Vector(at); rows = []
    for k in range(K + 1):
        t = k / K; hw, hd = w / 2 * (1 - t * (1 - ridge)), d / 2 * (1 - t) + .15 * t; y = h * (t ** 1.55); ring_ = []
        for sx, sz, ex, ez in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            for i in range(N): u = i / N; c = abs(2 * u - 1); ring_.append(bm.verts.new(B(at + Vector(((sx + (ex - sx) * u) * hw, y + lift * (1 - t) ** 2.4 * c ** 3, (sz + (ez - sz) * u) * hd)))))
        rows.append(ring_)
    M = N * 4; low = [bm.verts.new(v.co + B((0, -lip, 0))) for v in rows[0]]
    for a, b in [(low, rows[0])] + list(zip(rows, rows[1:])):
        for j in range(M): bm.faces.new((a[j], a[(j + 1) % M], b[(j + 1) % M], b[j]))
    bm.faces.new(rows[-1]); bm.faces.new(low); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col or INK, 32)
def seg(name, pivot=(0, 0, 0)):
    A.seg(name, pivot)
    return lambda *shapes, mat='m': [A.add(name, s, mat) for s in shapes]
def paper(x, y, z, r, seg_=8): return lathe([(r * .4, -r), (r * .92, -r * .55), (r, 0), (r * .92, r * .55), (r * .4, r)], GLOW, seg_, (x, y, z), hard=60)
def caps(x, y, z, r): return [lathe([(r * .48, -r * 1.2), (r * .48, -r * .95)], gold, 6, (x, y, z)), lathe([(r * .48, r * .95), (r * .4, r * 1.25)], gold, 6, (x, y, z))]
def pole(x, z, h, r, col, k=8): return tube([(x, 0, z), (x, h, z)], [r, r * .86], col, k, 1, up=(0, 0, 1))
def foot(x, z, r, h, col=INK): return lathe([(r, 0), (r * .94, h)], col, 8, (x, 0, z), hard=20)

# ---- the great gate over the road: 31 studs clear between the pillars, 21 clear below the beam
a = seg('greatgate')
for s in (-1, 1):
    for z in (-3.4, 3.4): a(pole(17.5 * s, z, 25, 1.45, RED, 10), foot(17.5 * s, z, 2.2, 2.2))
    a(box((17.5 * s, 12, 0), (.9, 14, 6), cream), box((17.5 * s, 5, 0), (1.1, 1, 6.4), RED), box((17.5 * s, 19.4, 0), (1.1, 1, 6.4), RED))
    a(pole(23.5 * s, 0, 18, 1.0, RED), foot(23.5 * s, 0, 1.6, 1.6), box((20.5 * s, 16.4, 0), (7, 1.2, 1.2), RED), roof((21.6 * s, 18, 0), 12, 11, 4, 1.4, ridge=.3))
a(box((0, 22, -3.4), (39, 1.8, 1.5), RED), box((0, 22, 3.4), (39, 1.8, 1.5), RED), box((0, 24.6, 0), (41, 1.4, 9.6), RED))
for i in range(9): a(box((-16 + i * 4, 23.4, -4.4), (1, 1.1, 1.8), gold))
a(roof((0, 25.4, 0), 54, 21, 6, 3, ridge=.72), box((0, 33, 0), (31, 5.4, 6.4), RED), box((0, 30.7, 0), (34, .8, 9), INK))
for i in range(8): a(box((-15.4 + i * 4.4, 33, -3.4), (.7, 5.4, .5), INK))
for i in range(7): a(box((-13.2 + i * 4.4, 33, -3.3), (2.7, 3, .3), WARM), box((-13.2 + i * 4.4, 33, 3.3), (2.7, 3, .3), WARM), mat='g')
for i in range(6): a(box((-11 + i * 4.4, 31.6, -4.6), (4.2, .3, .3), gold))
a(roof((0, 35.4, 0), 45, 18, 8, 3.4, ridge=.66), box((0, 43.6, 0), (30, 1, 1.2), gold))
for s in (-1, 1): a(tube([(14.6 * s, 43.6, 0), (16.4 * s, 44.4, 0), (17 * s, 46.6, 0), (15.6 * s, 47.8, 0)], [.8, .75, .5, .05], gold, 6, 6, up=(0, 0, 1)))
a(box((0, 27, -9.4), (9, 4.4, .7), INK, rot(10)), box((0, 27, -9.8), (7.8, 3.2, .4), gold, rot(10)))
for r, x in ((1, -2), (1.25, 0), (1, 2)): a(plate([(-.85 * r, -.9), (0, -1.2), (.85 * r, -.9), (.5 * r, .1), (0, 1.35 * r), (-.5 * r, .1)], .3, RED, rot(10), (x, 27, -10.1)))
for s in (-1, 1): a(*[lathe([(p, h) for p, h in ((.9, -2.9), (.9, -2.3))], gold, 8, (11.6 * s, 18.4, -3.4)), lathe([(.9, 2.3), (.8, 3)], gold, 8, (11.6 * s, 18.4, -3.4))]); a(lathe([(.9, -2.4), (1.9, -1.5), (2.2, 0), (1.9, 1.5), (.9, 2.4)], GLOW, 10, (11.6 * s, 18.4, -3.4), hard=60), mat='g')

# ---- bell tower. The bell hangs on its own, so it can swing
a = seg('belltower'); a(lathe([(10.6, 0), (10.2, 1), (9.4, 1.1), (9, 2.2)], STONE, 8, m=rot(0, 22.5, 0), hard=20))
for x in (-1, 1):
    for z in (-1, 1): a(tube([(6.6 * x, 2, 6.6 * z), (5 * x, 28, 5 * z)], [.95, .8], RED, 8, 1, up=(0, 0, 1)), lathe([(1.5, 2), (1.4, 3.6)], INK, 8, (6.6 * x, 0, 6.6 * z), hard=20))
for y, w in ((8, 12.6), (15.4, 11.7)):
    for s in (-1, 1): a(box((0, y, w / 2 * s), (w, .9, .8), RED), box((w / 2 * s, y, 0), (.8, .9, w), RED))
a(box((0, 16, 0), (13.4, .7, 13.4), pale), box((0, 27.4, 0), (12.6, 1.3, 12.6), RED), box((0, 28.2, 0), (2, 1.2, 11), wood))
for s in (-1, 1):
    a(box((0, 18.4, 6.5 * s), (13.4, .4, .4), gold), box((6.5 * s, 18.4, 0), (.4, .4, 13.4), gold))
    for k in (-1, 0, 1): a(box((4.4 * k, 17.3, 6.5 * s), (.4, 2.2, .4), RED), box((6.5 * s, 17.3, 4.4 * k), (.4, 2.2, .4), RED))
for i in range(9): a(box((9.2 - i * .34, 2.8 + i * 1.55, -6.3 + i * .12), (2.4, .3, .7), pale))
a(roof((0, 28.4, 0), 24, 24, 5.4, 2.6, ridge=.5), box((0, 33.2, 0), (6.6, 3.4, 6.6), RED), roof((0, 34.6, 0), 15, 15, 6, 2, ridge=.12), lathe([(.9, 0), (1.3, 1), (.5, 2), (.9, 3), (.05, 5.4)], gold, 8, (0, 40, 0), hard=30))
for x in (-1, 1):
    for z in (-1, 1): a(*caps(10.4 * x, 26.6, 10.4 * z, .95)); a(paper(10.4 * x, 26.6, 10.4 * z, .95), mat='g')
a = seg('towerbell', (0, 27, 0)); a(lathe([(3.4, 17.6), (3.6, 18.2), (3.1, 19.6), (2.85, 22.6), (2.3, 24.6), (1.1, 25.6), (.35, 25.9), (.35, 27)], two('#7a5a1e', '#ffd980', .6), 14, hard=40), ring(3.0, .2, gold, (0, 21.8, 0), None, 16, 4), ring(3.35, .2, gold, (0, 19, 0), None, 16, 4))

# ---- lanterns on a rope across the road, hung from poles at x = -17 and 17
a = seg('lanternline')
for s in (-1, 1): a(pole(17 * s, 0, 23, .42, RED, 7), foot(17 * s, 0, .95, 1.3), lathe([(.75, 22.8), (.6, 23.4), (.05, 24.6)], gold, 6, (17 * s, 0, 0)))
sag = lambda x: 18.2 + 4 * (x / 17) ** 2
a(tube([(x, sag(x), 0) for x in (-17, -8.5, 0, 8.5, 17)], [.11, .11], '#5a3a3a', 4, 10))
for i, x in enumerate((-13, -8, -2.7, 2.7, 8, 13)): r = 1.15 if i % 2 else .95; a(*caps(x, sag(x) - 1.5, 0, r)); a(paper(x, sag(x) - 1.5, 0, r), mat='g')

# ---- stream: 16 studs of bank along x, and the bridge that carries the road over it. Both lie flush with the ground.
def bank(name, sd):
    a = seg(name); rnd = random.Random(sd); st = lambda p, n: mix(mix(rgb('#5a5674'), rgb('#b9b2cc'), .5 + .5 * n[1]), rgb('#7cc05a'), smooth(.8, 1, n[1]) * .55)
    for s in (-1, 1):
        for i in range(6): a(rock((-6.8 + i * 2.7 + rnd.uniform(-.4, .4), .15, s * (3.4 + rnd.uniform(-.15, .35))), (rnd.uniform(2.4, 3.6), rnd.uniform(.9, 1.9), rnd.uniform(1.3, 2)), st, sd * 40 + i + s * 9, 9))
        for i in range(4): x = rnd.uniform(-7, 7); h = rnd.uniform(1.8, 3.4); z = s * 3; a(tube([(x, 0, z), (x + rnd.uniform(-.3, .3), h * .6, z), (x + rnd.uniform(-.8, .8), h, z)], [.15, .12, .01], grad('#3f9a52', '#c8ee7a', 0, 3), 3, 2, up=(0, 0, 1)))
    a(lathe([(.9, .2), (.85, .3)], '#4fae5c', 7, (rnd.uniform(-5, 5), 0, .8), hard=10), lathe([(.05, .3), (.4, .7), (.3, .8), (.05, .5)], two('#e86aa8', '#ffe0f0'), 6, (rnd.uniform(-5, 5), 0, -1), hard=10))
bank('bankA', 1); bank('bankB', 2)
a = seg('bridge')
for i in range(10): a(box((0, .12, -5.4 + i * 1.2), (29, .36, 1.08), lambda p, n, i=i: mix(pale(p, n), rgb('#8e4a34'), .22 * (i % 2))))
for s in (-1, 1):
    X = 15 * s; arc = lambda z: 3.2 + 1.5 * (1 - (z / 6.6) ** 2)
    a(tube([(X, arc(z), z) for z in (-6.6, -3.3, 0, 3.3, 6.6)], [.42, .42], RED, 6, 8), tube([(X, arc(z) - 1.5, z) for z in (-6.6, -3.3, 0, 3.3, 6.6)], [.24, .24], RED, 5, 8))
    for z in (-6.8, 6.8): a(box((X, 2.2, z), (1.1, 4.4, 1.1), RED), lathe([(.85, 4.4), (.95, 4.9), (.35, 5.3), (.7, 6), (.04, 7)], gold, 7, (X, 0, z), hard=30))
    for z in (-3.4, 0, 3.4): a(box((X, arc(z) / 2, z), (.5, arc(z), .5), RED))

# ---- market stalls
def fruit(x, y, z, col, r=.42): return ball((x, y, z), r, col, sub=1)
def stall(name, c1, c2, wares):
    a = seg(name)
    for s in (-1, 1): a(pole(6 * s, -2.4, 9.2, .3, wood, 6), pole(6 * s, 2.6, 11, .3, wood, 6))
    for i in range(8):
        x = -5.95 + i * 1.7; c = c1 if i % 2 == 0 else c2
        a(tube([(x, 11.3, 3.2), (x, 10.3, -.6), (x, 8.7, -4.2)], [.86, .86], c, 4, 4, .14, hard=40), plate([(-.84, 0), (.84, 0), (.84, -1), (0, -1.7), (-.84, -1)], .14, c, None, (x, 8.8, -4.25)))
    a(box((0, 1.9, -1.2), (12, 3.6, 3), pale), box((0, 3.9, -1.3), (13, .5, 4), wood), box((0, 5, 2.4), (12, .4, 1.8), wood), box((0, 7.4, 2.7), (12, .35, 1.4), wood))
    wares(a)
    for s in (-1, 1): a(*caps(6.6 * s, 7, -4, .7)); a(paper(6.6 * s, 7, -4, .7, 7), mat='g')
def fruits(a):
    for k, (x, c) in enumerate(((-4.3, two('#c23a2a', '#ff8a5a')), (-1.4, two('#d88a1a', '#ffdc6a')), (1.5, two('#5a9a3a', '#c8f07a')), (4.4, two('#b03a7a', '#ffa8cc')))):
        a(box((x, 4.5, -1.4), (2.5, .8, 2.4), pale, rot(-10)))
        for i in range(5): a(fruit(x + (-.7, 0, .7, -.35, .35)[i], (5.15, 5.05, 5.15, 5.6, 5.6)[i], (-1.9, -1.9, -1.9, -1.1, -1.1)[i], c))
    for x in (-4, -1.6, 1.2, 3.8): a(lathe([(.6, 0), (.8, .7), (.4, 1.3), (.5, 1.6)], two('#8a4a2a', '#e8a86a'), 7, (x, 5.2, 2.4)))
    a(box((8.4, 1.2, 0), (2.6, 2.4, 2.6), pale), box((8.6, 3.2, .2), (2, 1.7, 2), wood, rot(0, 20)), box((-8.4, 1, -.4), (2.4, 2, 2.4), wood, rot(0, 12)))
def pots(a):
    for i, (x, h, c) in enumerate(((-4.6, 1.8, '#3a8ac0'), (-2.5, 1.3, '#e8e0f4'), (-.4, 2.1, '#d8443c'), (1.8, 1.4, '#48b09a'), (4.2, 1.9, '#e0b040'))):
        a(lathe([(.4 * h, 0), (.62 * h, .45 * h), (.3 * h, .85 * h), (.4 * h, h)], two('#4a3a5a', c), 8, (x, 4.15, -1.6)))
    for i, x in enumerate((-4.4, -2.2, 0, 2.2, 4.4)): a(lathe([(.4, 0), (.7, .5), (.25, 1.1), (.3, 1.5)], two('#5a4a7a', ('#9fd8ff', '#ffd0a0')[i % 2]), 7, (x, 5.2 + 2.4 * (i % 2), 2.5)))
    for x, h in ((8.2, 3), (-8.2, 2.4)): a(lathe([(.8, 0), (1.5, h * .45), (.8, h * .85), (1, h)], two('#6a3a2a', '#d08a5a'), 9, (x, 0, -.4)))
stall('stallA', RED, cream, fruits); stall('stallB', TEAL, cream, pots)

# ---- an old cherry tree, wide and layered, and one petal
def clump(c, r, seed, lo, hi):
    b = ball(c, r, None, sub=2, hard=24); rnd = random.Random(seed); cc = Vector(B(c))
    for v in b.bm.verts: v.co = cc + (v.co - cc) * rnd.uniform(.86, 1.12)
    b.color = lambda p, n: mix(rgb(lo), rgb(hi), .45 + .4 * n[1] + .3 * (p[1] - c[1]) / r[1]); return b
a = seg('cherry'); bark = lambda p, n: mix(rgb('#3a2430'), rgb('#8a5a52'), .45 + .35 * n[1] + .15 * math.sin(p[1] * 1.8)); Z = (0, 0, 1)
a(tube([(0, -.6, 0), (1.4, 6, 0), (.2, 12, .6), (-1.6, 18, 0)], [2.6, 1.7, 1.4, .9], bark, 8, 8, up=Z))
for s, x, z in ((2.6, 0, 1), (-2.4, 0, .6), (.6, 1, -2.4)): a(tube([(0, 1.4, 0), (s, .4, z), (s * 1.9, -.4, z * 1.7)], [1, .7, .15], bark, 5, 3, up=Z))
LIMBS = (((9, 15, -2), (15, 17.4, -3)), ((-8, 14.6, -3), (-14.5, 16, -4)), ((2, 17, 8), (3, 19.5, 12)), ((-6, 20, 4), (-9, 22.6, 7)))
for i, (m, e) in enumerate(LIMBS): a(tube([(.6, 9 + i * 1.6, 0), m, e], [1, .7, .3], bark, 6, 4, up=Z))
for i, (x, y, z, r, h) in enumerate(((15, 18.6, -3, 7, 3.6), (-14.5, 17.4, -4, 6.8, 3.5), (3, 20.6, 11, 7, 3.6), (-9, 23.6, 6, 6.6, 3.6), (7.4, 23.6, 2, 7.6, 4), (-3, 22.6, -5, 7.4, 4), (0, 27.4, 1, 7.4, 4.2))): a(clump((x, y, z), (r, h, r * .92), 70 + i, '#d0588f', '#ffe2ee'))
a = seg('petal'); a(plate([(0, -.42), (.3, -.05), (.24, .32), (.05, .24), (-.18, .34), (-.3, 0)], .05, '#ffc4dc'))

# ---- stone guardian: a seated mountain hound with a curled mane, one paw on a pearl
a = seg('guardian'); gs = lambda p, n: mix(rgb('#5c5876'), rgb('#cfc8dc'), .48 + .4 * n[1] - .12 * n[2]); moss = lambda p, n: mix(gs(p, n), rgb('#79b85a'), smooth(.75, 1, n[1]) * .6)
a(box((0, .7, 0), (6.4, 1.4, 7.4), moss), box((0, 2.4, 0), (5.2, 2.2, 6.2), gs), box((0, 3.8, 0), (6, .8, 7), moss))
a(blob([ball((0, 6.2, 1.5), (1.9, 2, 2.2), gs), tube([(0, 6.4, 1.2), (0, 7.8, -.3), (0, 9.2, -.9)], [1.9, 1.75, 1.4], gs, 10, 6), ball((0, 10, -1.5), (1.55, 1.45, 1.5), gs), ball((0, 9.5, -2.9), (.95, .75, .8), gs),
    *[tube([(1.1 * s, 7.6, -1), (1.25 * s, 5.8, -1.7), (1.25 * s, 4.4, -1.9)], [.75, .55, .5], gs, 8, 5) for s in (-1, 1)], *[ball((1.25 * s, 4.5, -2.3), (.6, .4, .8), gs) for s in (-1, 1)], *[ball((1.7 * s, 5.2, 1.3), (.9, 1.2, 1.5), gs) for s in (-1, 1)]], .22, 620))
for s in (-1, 1):
    for i, (x, y, z) in enumerate(((1.45, 10.9, -.6), (1.75, 9.8, -.5), (1.6, 8.7, -.6), (.6, 11.5, -.5))): a(ball((x * s, y, z), .72, gs, sub=1, hard=20))
    a(plate([(-.5, 0), (.5, 0), (.25, 1.5)], .4, gs, rot(0, 0, -24 * s), (1.05 * s, 11, -1.5)), ball((.62 * s, 10.3, -2.75), .2, '#2a2440', sub=1), box((.62 * s, 10.68, -2.8), (.75, .22, .35), gs, rot(0, 0, 18 * s)))
a(box((0, 9.25, -3.35), (1.1, .16, .6), '#2a2440'), ball((0, 9.95, -3.6), (.38, .26, .3), '#3a3450', sub=1), ball((1.3, 4.9, -3), .75, two('#5a8ab0', '#d8f4ff'), sub=2), ring(1.6, .24, RED, (0, 8.6, -.7), rot(26), 14, 5))
a(tube([(0, 5.4, 3.2), (0, 7.4, 4), (0, 9.2, 3.2), (0, 9.4, 2)], [.5, .9, .8, .1], gs, 7, 7, up=(1, 0, 0)))

# ---- feeding trough, homes, mill
a = seg('trough'); a(box((0, 1.5, 0), (8, 1.8, 3), pale, taper=1.12), box((0, 2.35, 0), (7.6, .3, 2.7), two('#b88a2a', '#ffe58a')))
for x in (-3, 3): a(box((x, .6, 0), (.8, 1.4, 3.4), wood))
for i, (x, z) in enumerate(((-2.6, .3), (-1.4, -.5), (.2, .2), (1.3, -.5), (2.5, .3))): a(fruit(x, 2.75, z, two('#c23a2a', '#ff9a6a') if i % 2 else two('#6a4ab0', '#c8a8ff'), .55))
a(lathe([(1, 0), (1.15, 1.4), (1, 2)], wood, 8, (5.8, 0, .4)), lathe([(.9, 1.9), (.05, 2.1)], '#8fd8f0', 8, (5.8, 0, .4)))

def windows(a, xs, y, z, w, h):
    for x in xs:
        a(box((x, y, z), (w, h, .3), WARM), mat='g')
        a(box((x, y, z - .2), (.25, h, .3), wood), box((x, y, z - .2), (w, .25, .3), wood), box((x, y + h / 2, z - .1), (w + .6, .4, .5), wood), box((x, y - h / 2, z - .1), (w + .6, .4, .5), wood))
a = seg('homeA'); a(box((0, .8, 0), (24, 1.6, 17), STONE), box((0, 6.4, 0), (21, 10, 14), cream))
for x in (-10.5, -3.6, 3.6, 10.5): a(box((x, 6.4, -7.1), (.9, 10, .7), wood))
for x in (-10.5, 10.5): a(box((x, 6.4, 7), (.9, 10, .9), wood))
a(box((0, 6, -7.1), (5.4, 8.4, .5), wood), box((0, 1.2, -9.6), (7, 1, 2.6), STONE)); windows(a, (-7, 7), 6.8, -7.1, 4, 3.8)
a(roof((0, 11.4, 0), 31, 25, 10, 2.4, THATCH, .55, lip=1.3), box((0, 21.4, 0), (17, 1, 1.8), wood)); a(box((8.4, 17.5, 3), (3, 8, 3), STONE), box((8.4, 21.6, 3), (3.7, .8, 3.7), INK))
a = seg('homeB'); a(box((0, .8, 0), (20, 1.6, 17), STONE), box((0, 6, 0), (17, 9, 14), RED), box((0, 15, .6), (13, 6, 10), cream))
for x in (-8.4, 8.4): a(box((x, 6, -7), (.9, 9.4, .9), INK))
for x in (-6.5, -2.2, 2.2, 6.5): a(box((x, 15, -4.5), (.6, 6, .5), wood))
a(box((0, 5.6, -7.1), (5, 8, .5), wood), box((0, 1.2, -9.4), (6.4, 1, 2.4), STONE)); windows(a, (-5.6, 5.6), 6.4, -7.1, 3, 3.4); windows(a, (0, -4.4, 4.4), 15, -4.6, 2.6, 2.8)
a(roof((0, 10.2, 0), 25, 23, 5, 2.2, INK, .62), roof((0, 17.6, .6), 20, 17, 7, 2.2, INK, .5), box((0, 24.6, .6), (9.4, .8, 1), gold)); a(box((-6.2, 21, 3.4), (2.6, 7, 2.6), STONE), box((-6.2, 24.6, 3.4), (3.3, .7, 3.3), INK))
a = seg('mill'); a(box((0, 1.2, 0), (18, 2.4, 16), STONE), box((0, 8.4, 0), (15, 12.4, 13), pale), box((0, 14, 0), (15.6, .8, 13.6), wood))
for x in (-7.5, 7.5):
    for z in (-6.5, 6.5): a(box((x, 8.4, z), (1, 12.4, 1), wood))
windows(a, (-2, 3.4), 9, -6.6, 3, 3.2); a(roof((0, 14.6, 0), 24, 21, 9, 2.4, TEAL, .4), box((0, 23.4, 0), (9, .8, 1.2), gold))
a(box((-11, 17.4, 4.6), (3, .5, 12), wood), box((-12.4, 18, 4.6), (.4, 1, 12), wood), box((-9.6, 18, 4.6), (.4, 1, 12), wood), box((-11, 17.9, 4.6), (2.4, .3, 12), '#8fe0f0'), box((-11, 9.2, -1.7), (2.2, 17.4, .5), two('#6fc8e8', '#e8fbff')))
for z in (3, 10): a(pole(-12.2, z, 17.4, .4, wood, 5), pole(-9.8, z, 17.4, .4, wood, 5))
# turns about x, at the mill's side
a = seg('wheel', (-11, 8.6, -6)); C = Vector((-11, 8.6, -6)); m = rot(0, 0, 90)
for s in (-1, 1): a(ring(7.6, .45, wood, C + Vector((1.5 * s, 0, 0)), m, 16, 4), ring(5.4, .28, wood, C + Vector((1.5 * s, 0, 0)), m, 12, 4))
for i in range(12): t = i / 12 * math.tau; d = Vector((0, math.cos(t), math.sin(t))); a(box(C + d * 7.3, (3.4, 2.2, .35), pale, rot(math.degrees(t))))
for i in range(4): t = i / 8 * math.tau; a(box(C, (.45, 15, .5), wood, rot(math.degrees(t))))
a(tube([C - Vector((3, 0, 0)), C + Vector((4, 0, 0))], [.8, .8], INK, 8, 1))

# ---- banners: the cloth hangs from the top of the pole and sways about it
def banner(name, c1, c2, mark):
    a = seg(name + 'pole'); a(pole(0, 0, 17, .28, INK, 6), foot(0, 0, .8, 1), tube([(-.3, 16, 0), (3.6, 16, 0)], [.16, .16], INK, 5, 1), lathe([(.5, 17), (.6, 17.5), (.04, 18.8)], gold, 6))
    a = seg(name, (0, 16, 0)); a(plate([(.35, 15.8), (3.4, 15.8), (3.4, 5.6), (1.87, 4.6), (.35, 5.6)], .16, grad(c1, c2, 5, 16)), box((1.87, 15.2, 0), (3.05, .5, .3), gold), box((1.87, 6.6, 0), (3.05, .3, .3), gold))
    for z in (-.14, .14): a(*[plate(p, .12, gold, None, (1.87, 11, z)) for p in mark])
def MOON(i, inner): t = math.radians(55 + i * 31.25); k = 1.3 - inner * .85 * math.sin(math.pi * i / 8) - .02 * inner; return (math.cos(t) * k, math.sin(t) * k)
banner('bannerA', '#8e1f2c', '#e0503c', [[(-.8, -1), (0, -1.5), (.8, -1), (.95, 0), (.45, .5), (.5, 1.2), (0, 2), (-.2, 1), (-.55, 1.3), (-.95, 0)]])
banner('bannerB', '#1f2f6a', '#4a78c8', [[MOON(i, 0), MOON(i, 1), MOON(i + 1, 1), MOON(i + 1, 0)] for i in range(8)])

# ---- the three looks of a farm: side = 64 studs of fence, front = the 24 beside the entrance, gate = 16 clear, sign = frame of the board
def runs(name, fn): fn(seg(name + 'side'), -32, 32); fn(seg(name + 'front'), -12, 12)
def fence1(a, x0, x1):
    rnd = random.Random(3); n = int((x1 - x0) / 8)
    for i in range(n + 1): x = x0 + i * 8; h = 3.6 + rnd.uniform(-.3, .5); a(tube([(x, 0, 0), (x + rnd.uniform(-.15, .15), h, 0)], [.45, .38], pale, 6, 1, up=(0, 0, 1)))
    for y in (1.3, 2.7):
        for i in range(n): x = x0 + i * 8; a(tube([(x - .4, y + rnd.uniform(-.2, .2), -.3), (x + 8.4, y + rnd.uniform(-.2, .2), -.3)], [.22, .17], pale, 5, 1))
def fence2(a, x0, x1):
    rnd = random.Random(4); n = int((x1 - x0) / 8)
    for i in range(n + 1): x = x0 + i * 8; a(box((x, 2, 0), (1.5, 4, 1.5), STONE), box((x, 4.2, 0), (2, .5, 2), INK), lathe([(.75, 4.4), (.05, 5.3)], INK, 4, (x, 0, 0), rot(0, 45, 0), hard=20))
    for i in range(n * 2): x = x0 + i * 4 + 2; k = rnd.uniform(-.06, .06); a(box((x, .85 + k, 0), (3.9, 1.7, 1.1), lambda p, n_, k=k: mix(STONE(p, n_), rgb('#8a84a4'), .3 + k * 5)))
    for i in range(n): x = x0 + i * 8 + 4; a(box((x, 2.9, 0), (6.6, .4, .4), RED), box((x, 2.2, 0), (.4, 1.2, .4), RED))
def fence3(a, x0, x1):
    n = int((x1 - x0) / 8)
    for i in range(n + 1): x = x0 + i * 8; a(box((x, 2.2, 0), (1.2, 4.4, 1.2), RED), box((x, .6, 0), (1.7, 1.2, 1.7), INK)); a(lathe([(.9, 4.4), (.95, 4.8), (.4, 5.1), (.85, 5.8), (.04, 7.1)], gold, 6, (x, 0, 0), hard=30), mat='c')
    for i in range(n): x = x0 + i * 8 + 4; a(box((x, .5, 0), (6.8, 1, .9), INK), box((x, 2, 0), (6.8, 1.4, .3), RED)); a(box((x, 3.4, 0), (6.8, .45, .6), gold), box((x, 1.2, 0), (6.8, .25, .6), gold), plate([(0, .9), (1, 0), (0, -.9), (-1, 0)], .55, gold, None, (x, 2.1, 0)), mat='c')
runs('wood', fence1); runs('stone', fence2); runs('gold', fence3)
a = seg('woodgate')
for s in (-1, 1): a(tube([(8 * s, 0, 0), (7.8 * s, 10.6, 0)], [.65, .5], pale, 7, 1, up=(0, 0, 1)), tube([(7.8 * s, 8.6, 0), (5.8 * s, 9.9, 0)], [.22, .22], pale, 5, 1))
a(tube([(-9.6, 9.9, 0), (0, 10.3, 0), (9.6, 9.9, 0)], [.45, .5, .4], pale, 7, 4), tube([(-7.6, 9.6, -.5), (-3.8, 8.6, -.5), (0, 9.4, -.5), (3.8, 8.6, -.5), (7.6, 9.6, -.5)], [.2, .2], two('#b89a5a', '#fff0c0'), 5, 12))
for x in (-3.8, 3.8): a(plate([(-.5, 0), (.5, 0), (.3, -1.4), (0, -1), (-.3, -1.4)], .1, '#fff4e0', None, (x, 8.6, -.6)))
a = seg('stonegate')
for s in (-1, 1): a(box((8.6 * s, 4.6, 0), (2.2, 9.2, 2.2), STONE, taper=.88), box((8.6 * s, .7, 0), (3, 1.4, 3), INK), box((8.6 * s, 9.5, 0), (3, .6, 3), INK), roof((8.6 * s, 12.2, 0), 4.6, 4.6, 1.8, .6, INK, .1, 2, 2, .3)); a(box((8.6 * s, 11, 0), (1.7, 2.4, 1.7), WARM), mat='g'); a(*[box(((8.6 + .85 * i) * s, 11, .85 * j), (.3, 2.4, .3), INK) for i in (-1, 1) for j in (-1, 1)])
a(box((0, 8, 0), (15.4, 1, .9), RED), box((0, 8, -.2), (2.6, 2.4, 1), INK), plate([(0, .8), (.8, 0), (0, -.8), (-.8, 0)], .3, gold, None, (0, 8, -.8)))
a = seg('goldgate')
for s in (-1, 1):
    a(pole(8.6 * s, 0, 14.4, .95, RED, 9), foot(8.6 * s, 0, 1.7, 1.6)); a(ring(1.0, .28, gold, (8.6 * s, 3, 0), None, 9, 4), ring(.95, .28, gold, (8.6 * s, 11, 0), None, 9, 4), mat='c')
    a(*caps(6 * s, 9.4, -.4, 1.0)); a(paper(6 * s, 9.4, -.4, 1.0), mat='g')
a(box((0, 12, 0), (21, 1.1, 1.1), RED), roof((0, 14.4, 0), 26, 7, 3.4, 1.9, INK, .72)); a(box((0, 13.8, 0), (22, .8, 1.6), gold), box((0, 17.8, 0), (18.4, .7, .8), gold), lathe([(1.7, -.35), (1.9, 0), (1.7, .35)], gold, 12, (0, 12.4, -.9), rot(90)), mat='c')
for s in (-1, 1): a(tube([(9 * s, 17.8, 0), (10.4 * s, 18.4, 0), (10.8 * s, 20, 0), (9.6 * s, 20.8, 0)], [.6, .55, .4, .05], gold, 5, 5, up=(0, 0, 1)), mat='c')
for i in range(8): t = i / 8 * math.tau; a(plate([(-.35, 0), (.35, 0), (0, 1)], .3, gold, rot(0, 0, math.degrees(t) - 90), (math.cos(t) * 1.9, 12.4 + math.sin(t) * 1.9, -.9)), mat='c')
def sign(name, frame, back, cover, trim):
    """The panel keeps its front at z = -.22: the owner's picture is drawn right before it, 8.2 x 4.4 around y = 4.1."""
    a = seg(name)
    for s in (-1, 1): a(box((4.6 * s, 3.5, 0), (.75, 7, .75), frame))
    a(box((0, 4.1, 0), (8.6, 4.6, .43), back), box((0, 1.6, 0), (9.6, .5, .7), frame)); return a
a = sign('woodsign', pale, wood, None, None); a(box((0, 7, -.4), (11, .4, 1.6), pale, rot(28)), box((0, 7, .5), (11, .4, 1.6), wood, rot(-28)))
a = sign('stonesign', STONE, wood, None, None); a(roof((0, 6.7, 0), 12, 3.6, 1.9, .9, INK))
a = sign('goldsign', RED, two('#5a1424', '#8e2434'), None, None); a(roof((0, 6.9, 0), 12.6, 4, 2.2, 1.1, INK)); a(box((0, 6.55, 0), (9.6, .4, .9), gold), box((0, 9, 0), (5.8, .4, .6), gold), box((0, 1.6, -.1), (9.8, .3, .8), gold), *[lathe([(.3, 0), (.5, .4), (.04, 1.1)], gold, 6, (s * 2.9, 9, 0)) for s in (-1, 1)], *[box((s * 4.25, 4.1, -.2), (.2, 4.6, .4), gold) for s in (-1, 1)], mat='c')

A.bake().export()
for n in A.order: print(f'  {n}: {sum(len(m["F"]) for m in A.meshes if m["seg"] == n)}')
def sheet(names, path, gap, cam, look, size=(1800, 800), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in A.meshes if m['seg'] in n.split('+')]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look, 0), lens=lens, size=size, bg=(.35, .45, .62))
sheet(['greatgate', 'belltower+towerbell', 'lanternline'], 'village1', 5, (0, 26, -.98), 19)
sheet(['homeA', 'homeB', 'mill+wheel', 'cherry'], 'village2', 5, (0, 30, -.98), 11)
sheet(['stallA', 'stallB', 'guardian', 'trough', 'bannerA+bannerApole', 'bannerB+bannerBpole', 'bridge'], 'village3', 3, (0, 22, -.95), 6)
sheet([k + n for k in ('wood', 'stone', 'gold') for n in ('front', 'gate', 'sign')], 'village4', 1.5, (0, 24, -.95), 6, lens=42)
