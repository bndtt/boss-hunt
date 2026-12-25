"""Heavenly Palace scenery and its boss gate. Same slots and sizes as the Forest's pieces.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_heaven.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'scenery.py').read_text(); cut = lambda a, b: exec(compile(_src[_src.index(a) if a else 0:_src.index(b)], 'scenery.py', 'exec'), globals())
cut('', "S = Asset('Scenery')"); cut('def clump(', 'def blossom('); cut('def roof(', "S.seg('lantern'")
from parts import spike
S = Asset('HeavenScenery'); rnd = random.Random(15)
# The lightest stone and cloud stop short of white: the sun would burn them out.
stone, stone2, tile = two('#8f94c4', '#e6e8f4'), two('#7478b0', '#c2c8e6'), two('#1f58a8', '#6cc0f2'); violet = two('#5a4aa0', '#b9a4ee')
GLOW, GLOW2, STAR = '#ffdc7a', '#ffc24a', '#9fe4ff'
puffy = lambda lo='#98a4dc', hi='#e0e7f6': (lambda p, n: mix(rgb(lo), rgb(hi), .5 + .5 * n[1] - .12 * n[0]))
def seg(n): S.seg(n, (0, 0, 0)); return n
def puffs(a, nm, spots, col=None, sub=2):
    for x, y, z, r in spots: a.add(nm, ball((x, y, z), (r, r * .72, r * .86), col or puffy(), sub=sub, hard=75))
def star(r, k=.42, n=5, turn=0): return [(math.sin(i * math.pi / n + turn) * r * (1 if i % 2 == 0 else k), math.cos(i * math.pi / n + turn) * r * (1 if i % 2 == 0 else k)) for i in range(n * 2)][::-1]
def curl(a, nm, x, y, z, k, q=1, col=gold, thick=.22):
    """A golden auspicious cloud: one line that rolls up at its end."""
    a.add(nm, tube([(x - q * 2.2 * k, y - .5 * k, z), (x - q * .4 * k, y - .55 * k, z), (x + q * 1.0 * k, y + .1 * k, z), (x + q * .6 * k, y + 1.1 * k, z), (x - q * .3 * k, y + .9 * k, z), (x - q * .1 * k, y + .35 * k, z)], [thick * k * .5, thick * k, thick * k, thick * k, thick * k * .8, thick * k * .5], col, 4, 11, .8, (0, 0, 1)))

# ---- trees
bark = lambda p, n: mix(rgb('#5a3a4e'), rgb('#b0806c'), .45 + .35 * n[1] + .2 * math.sin(p[1] * 2.1 + p[0] * 3))
def canopy(nm, H, sd, lo, hi, fruit=None):
    r = random.Random(sd); seg(nm); S.add(nm, tube([(0, -.5, 0), (.9, H * .2, .2), (-.5, H * .42, 0), (.5, H * .64, .3)], [H * .07, H * .05, H * .038, H * .02], bark, 7, 8, up=(0, 0, 1)))
    for i in range(3): a = i * 2.1 + sd; S.add(nm, tube([(0, H * .36, 0), (math.cos(a) * H * .18, H * .5, math.sin(a) * H * .18), (math.cos(a) * H * .3, H * .6, math.sin(a) * H * .3)], [H * .03, H * .02, H * .01], bark, 5, 4))
    for i in range(6):
        a = i / 5 * math.tau + sd; d = 0 if i == 5 else H * .28; y = H * (.64 + r.uniform(-.04, .06) + (.14 if i == 5 else 0)); w = H * r.uniform(.17, .22); c = (math.cos(a) * d, y, math.sin(a) * d); S.add(nm, clump(c, (w, w * .68, w), sd * 10 + i, lo, hi))
        if fruit and i < 5:
            for q in (-.5, .6): S.add(nm, ball((c[0] + math.cos(a + q) * w * .72, c[1] - w * .42, c[2] + math.sin(a + q) * w * .72), H * .036, fruit, sub=1))
canopy('peach1', 20, 3, '#d8609a', '#ffd3e2', two('#e8762e', '#ffe08a')); canopy('peach2', 15, 8, '#e27a94', '#ffe2d2', two('#e8762e', '#ffe08a'))
seg('wisteria'); S.add('wisteria', tube([(0, -.5, 0), (1.2, 4, .2), (-.6, 9, 0), (.4, 14, .2)], [1.4, 1.0, .75, .3], bark, 7, 8, up=(0, 0, 1)))
for i in range(5): a = i / 5 * math.tau; S.add('wisteria', clump((math.cos(a) * 4.6, 13.6 + (i % 2) * 1.3, math.sin(a) * 4.6), (3.9, 2.3, 3.9), 60 + i, '#6a58c0', '#d6c8fa'))
for i in range(13): a = i * 2.4; d = 3.2 + (i % 4) * 1.35; L = 3.4 + (i % 3) * 1.4; x, z = math.cos(a) * d, math.sin(a) * d; S.add('wisteria', tube([(x, 13, z), (x * 1.03, 13 - L * .5, z * 1.03), (x * 1.05, 13 - L, z * 1.05)], [.7, .6, .04], grad('#e2d6ff', '#7a62cc', 7, 13), 5, 3, up=(0, 0, 1)))

# ---- built things
def column(a, nm, x, z, h, r, y=0, wind=True, col=None):
    a.add(nm, lathe([(r * 1.7, y - .4), (r * 1.7, y + .7), (r * 1.3, y + 1.1), (r * 1.25, y + 1.7), (r, y + 2.1), (r * .9, y + h - 2.2), (r * 1.0, y + h - 2.0), (r * 1.5, y + h - .6), (r * 1.5, y + h)], col or stone, 10, (x, 0, z), hard=28))
    for yy, k in ((y + 1.4, 1.4), (y + h - 2.2, 1.12)): a.add(nm, ring(r * k, r * .16, gold, (x, yy, z), None, 12, 4))
    if wind: T_ = 2.5 * math.tau; n = 18; a.add(nm, tube([(x + math.cos(i / n * T_) * r * 1.06, y + 2.6 + (h - 6) * i / n, z + math.sin(i / n * T_) * r * 1.06) for i in range(n + 1)], [r * .06, r * .26, r * .26, r * .06], gold, 4, 36, .7))
seg('pillarH'); column(S, 'pillarH', 0, 0, 20, 1.7); S.add('pillarH', lathe([(1.2, 20), (.7, 20.6), (.9, 21.2)], gold, 8)); S.add('pillarH', ball((0, 22.4, 0), 1.5, GLOW, sub=2), 'g')
seg('pillarS'); column(S, 'pillarS', 0, 0, 9, 1.4, wind=False); curl(S, 'pillarS', 0, 4.6, -1.45, .8); S.add('pillarS', spike((0, 9, 0), (0, 13, 0), 1.0, violet, (0, 0, 0), 1, 6, 4, (0, 0, 1), 20)); S.add('pillarS', spike((.9, 9, .3), (1.7, 11.4, .5), .55, violet, (0, 0, 0), 1, 5, 3, (0, 0, 1), 20)); S.add('pillarS', spike((-.8, 9, -.3), (-1.5, 11, -.5), .5, violet, (0, 0, 0), 1, 5, 3, (0, 0, 1), 20))
seg('lampH'); S.add('lampH', lathe([(1.5, 0), (1.5, .6), (.8, 1.1), (.5, 1.6), (.45, 4.2), (1.0, 4.8), (1.3, 5.2)], stone, 8, hard=22)); S.add('lampH', ring(1.25, .16, gold, (0, 5.2, 0), None, 12, 4)); S.add('lampH', lathe([(.95, 5.3), (1.15, 6.2), (.95, 7.1)], GLOW, 8, hard=40), 'g'); S.add('lampH', lathe([(2.0, 7.0), (1.9, 7.3), (.8, 8.0), (.02, 8.4)], tile, 8, hard=20)); S.add('lampH', spike((0, 8.2, 0), (0, 9.6, 0), .28, gold, (0, 0, 0), 1, 5, 3, (0, 0, 1)))
seg('skylamp')
for x, y, z, k in ((0, 13, 0, 1.25), (3.8, 9, 1.4, .95), (-3.4, 10.6, -1, 1.05)):
    S.add('skylamp', lathe([(.7 * k, y - 1.5 * k), (1.35 * k, y - .7 * k), (1.45 * k, y + .3 * k), (1.0 * k, y + 1.2 * k)], GLOW2, 8, (x, 0, z), hard=50), 'g'); [S.add('skylamp', lathe([(r * k, y + a * k), (r * k, y + b * k)], tile, 8, (x, 0, z), hard=20)) for r, a, b in ((.8, -1.75, -1.45), (1.12, 1.15, 1.5))]; S.add('skylamp', tube([(x, y - 1.7 * k, z), (x + .15, y - 3.2 * k, z)], [.2 * k, .05 * k], gold, 4, 2, up=(0, 0, 1)))
seg('banner'); S.add('banner', lathe([(1.2, 0), (1.1, .8), (.4, 1.2)], stone, 8, hard=20)); S.add('banner', tube([(0, .8, 0), (0, 15, 0)], [.32, .26], gold, 6, 1, up=(0, 0, 1))); S.add('banner', tube([(-2.4, 14, 0), (2.4, 14, 0)], [.2, .2], gold, 5, 1)); S.add('banner', plate([(-2.0, 13.8), (-2.1, 5.2), (0, 3.6), (2.1, 5.2), (2.0, 13.8)], .16, grad('#4a3a98', '#5a96dc', 4, 13), None, (0, 0, -.45), center=(0, 9))); S.add('banner', plate(star(1.4), .3, gold, None, (0, 10.2, -.6), .4, center=(0, 0))); curl(S, 'banner', 0, 7, -.6, .55); S.add('banner', ball((0, 15.5, 0), .6, gold, sub=1))
seg('censer'); S.add('censer', lathe([(1.4, 1.9), (2.3, 2.6), (2.5, 3.7), (2.0, 4.6), (2.2, 5.0), (2.2, 5.3), (1.7, 5.3)], gold, 10, hard=30)); S.add('censer', lathe([(1.9, 5.3), (1.5, 6.2), (.4, 6.9), (.5, 7.4), (.02, 7.9)], tile, 10, hard=30)); S.add('censer', ring(2.3, .14, GLOW2, (0, 3.1, 0), None, 14, 4), 'g'); puffs(S, 'censer', [(.4, 9, 0, .9), (-.3, 10.4, .2, 1.2), (.5, 12, -.1, .8)], sub=1)
for i in range(3): a = i / 3 * math.tau + .5; c, s_ = math.cos(a), math.sin(a); S.add('censer', tube([(c * 1.6, 2.6, s_ * 1.6), (c * 2.3, 1.3, s_ * 2.3), (c * 2.0, 0, s_ * 2.0)], [.55, .4, .45], gold, 6, 4))
for q in (1, -1): S.add('censer', tube([(q * 2.2, 4.6, 0), (q * 3.4, 5.4, 0), (q * 3.1, 6.6, 0)], [.35, .3, .2], gold, 5, 5))
seg('shrine'); [S.add('shrine', box((0, .5 + i * .9, i * .9), (9 - i * 1.6, 1, 8 - i * 1.8), stone if i % 2 == 0 else stone2, None, .15)) for i in range(3)]; S.add('shrine', lathe([(1.0, 3), (.7, 3.6), (.6, 5), (1.4, 5.8)], gold, 8, (0, 0, 1.8), hard=25)); S.add('shrine', plate(star(1.9, .45), .7, STAR, None, (0, 8.2, 1.8), .55), 'g')
for q in (1, -1): S.add('shrine', box((q * 3.7, 1.8, -3), (.9, 2.4, .9), stone, None, .1)); S.add('shrine', ball((q * 3.7, 3.4, -3), .6, gold, sub=1))
seg('moonrock'); mr = lambda p, n: mix(rgb('#4a4690'), rgb('#b8b6ea'), .5 + .45 * n[1] + .12 * math.sin(p[1] * 1.7)); S.add('moonrock', blob([ring(3.4, 1.35, mr, (0, 5, 0), rot(90, 0, 0), 14, 7), ball((2.4, 1.2, .2), (2.8, 2.0, 2.0), mr), ball((-2.2, 1.0, 0), (2.6, 1.8, 2.2), mr), ball((1.8, 8.4, 0), (1.5, 1.9, 1.1), mr)], .42, 420)); S.add('moonrock', ball((0, 5, 0), 1.2, STAR, sub=2), 'g')
seg('puff'); puffs(S, 'puff', [(0, 2.2, 0, 4.2), (4.0, 1.4, .6, 3.0), (-4.0, 1.5, -.4, 3.2), (1.4, 1.2, -3.0, 2.6), (-1.4, 4.4, .5, 2.8), (6.8, .8, .4, 1.8)])
seg('puff2'); puffs(S, 'puff2', [(0, 3.4, 0, 4.4), (3.4, 6.4, .3, 3.4), (-2.8, 7.6, 0, 3.6), (.6, 11, .2, 3.0), (-4.2, 1.8, .5, 3.0), (4.6, 1.6, -.3, 3.0)])

# ---- ground cover
seg('cloudlet'); puffs(S, 'cloudlet', [(0, .35, 0, 1.3), (1.3, .2, .2, .9), (-1.3, .25, -.1, 1.0)], sub=1)
seg('jadegrass')
for i in range(8): a = i / 8 * math.tau; L = rnd.uniform(1.1, 2.1); S.add('jadegrass', tube([(math.cos(a) * .3, -.1, math.sin(a) * .3), (math.cos(a) * .7, L * .7, math.sin(a) * .7), (math.cos(a) * 1.2, L, math.sin(a) * 1.2)], [.17, .13, .01], grad('#3c9c92', '#c4f2d0', 0, 2, .1), 3, 3, .4))
for nm, c1, c2, mid in (('starbloom', '#7a6ade', '#e4dcff', GLOW), ('peachbloom', '#ea6c9c', '#ffe4ee', None), ('goldbloom', '#f0a030', '#fff0b4', None)):
    seg(nm)
    for i in range(4):
        a = i * 1.7; d = .3 + .32 * i; x, z = math.cos(a) * d, math.sin(a) * d; h = 1.0 + .35 * (i % 3); S.add(nm, tube([(x, -.1, z), (x, h, z)], [.07, .05], '#4aa890', 3, 1, up=(0, 0, 1))); S.add(nm, plate(star(.62, .5), .3, two(c1, c2), rot(-68, i * 50, 0), (x, h, z), .5, center=(0, 0)))
        if mid: S.add(nm, ball((x, h + .15, z), .16, mid, sub=1), 'g')

# ---- edges: low banks of cloud instead of cliffs, so the sky stays open and the islands behind show
for nm, sd in (('cliffH1', 1), ('cliffH2', 2)):
    seg(nm); r = random.Random(90 + sd)
    puffs(S, nm, [(-21 + i * 8.4 + r.uniform(-1, 1), 2.5 + r.uniform(-1, 1.5), -3 + r.uniform(-1.5, 1.5), r.uniform(6.2, 7.6)) for i in range(6)]); puffs(S, nm, [(-18 + i * 12 + r.uniform(-1.5, 1.5), 10 + r.uniform(-2, 4), 4 + r.uniform(-1, 2), r.uniform(9, 11.5)) for i in range(4)], puffy('#8792d2', '#d3daf0'))
    if sd == 1:
        for x, h, w in ((-9, 33, 7), (-3.4, 25, 5.4), (12, 28, 6.4)): S.add(nm, rock((x, h / 2, 6), (w, h, w), lambda p, n: mix(mix(rgb('#6a68b0'), rgb('#c8c6ec'), .5 + .5 * n[1] - .2 * n[0]), rgb('#8fdcc4'), smooth(.5, .75, n[1])), 30 + int(h), 20))
    else: puffs(S, nm, [(-6, 20, 6, 8), (7, 17, 6, 7)], puffy('#988ed8', '#dcd8f2'))
seg('ledgeH'); S.add('ledgeH', box((0, 2.9, 0), (26.6, 6.6, 1.6), stone2, None, .1)); S.add('ledgeH', box((0, 6.1, -.1), (26.6, .5, 2.2), gold, None, .1)); S.add('ledgeH', box((0, 8.0, 0), (26.6, .42, .6), stone, None, .06))
for i in range(5): x = -13 + i * 6.5; S.add('ledgeH', box((x, 7.2, 0), (.8, 2.2, .8), stone, None, .08)); S.add('ledgeH', ball((x, 8.7, 0), .48, gold, sub=1))
for i in range(4): curl(S, 'ledgeH', -9.75 + i * 6.5, 3.1, -.9, .95, 1 if i % 2 else -1)
puffs(S, 'ledgeH', [(-11, -.2, -1.4, 2.2), (-7.6, -.3, -1.2, 1.7), (9.6, -.2, -1.4, 2.3), (6.4, -.3, -1.1, 1.6), (0, -.4, -1.1, 1.8)], sub=1)

# The stairs lie on the server's plain ramp (6 up over 16) and rise towards -z from its foot. The treads are kept low so feet do not sink in.
seg('stairs'); bm = bmesh.new(); xs = [-16.4, -5.85, -5.8, -5.05, -5.0, 5.0, 5.05, 5.8, 5.85, 16.4]; n = 24; rows = []
for i in range(n): z = -16 / n * i; y = 6 / n * (i + 1) + .29; rows += [(y - 6 / n if i else -.2, z), (y, z)]
rows.append((6.29, -16.6)); V_ = [[bm.verts.new(B((x, y, z))) for x in xs] for y, z in rows]
for a, b in zip(V_, V_[1:]):
    for j in range(9): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
def carpet(p, n): x = abs(p[0]); lift = .5 + .5 * n[1]; return mix(rgb('#2c4a9c'), rgb('#5f9ce0'), lift) if x < 5.01 else mix(rgb('#a8702a'), rgb('#f2c860'), lift) if x < 5.81 else mix(rgb('#8a90c2'), rgb('#dcdff0'), lift)
S.add('stairs', Shape(bm, carpet, 20))
for q in (1, -1):
    x = 17.2 * q; tilt = math.degrees(math.atan2(6, 16)); S.add('stairs', box((x, 3.0, -8), (1.3, 1.9, 17.2), stone2, rot(tilt, 0, 0), .1)); S.add('stairs', box((x, 5.5, -8), (.7, .45, 17.0), gold, rot(tilt, 0, 0), .06))
    for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', box((x, y + 1.6, z), (1.0, 3.4, 1.0), stone, None, .1)); S.add('stairs', ball((x, y + 3.7, z), .62, gold, sub=1))

# ---- the sky behind: two floating islands and the palace
def island(nm, y, R_, sd):
    r = random.Random(sd); seg(nm); S.add(nm, lathe([(R_, y), (R_ * 1.04, y - R_ * .12), (R_ * .8, y - R_ * .45), (R_ * .42, y - R_ * .9), (.1, y - R_ * 1.35)], lambda p, n: mix(rgb('#5f5aa4'), rgb('#c0bce8'), .45 + .35 * n[1] - .3 * n[0]), 9, hard=12, wob=lambda a, h: 1 + .1 * math.sin(a * 3 + sd + h * .3))); S.add(nm, lathe([(R_ * 1.02, y - .4), (R_ * .97, y + .7), (R_ * .5, y + 1.3), (.1, y + 1.5)], two('#4fae9c', '#a6e6c4'), 9, hard=20, wob=lambda a, h: 1 + .1 * math.sin(a * 3 + sd + y * .3)))
    puffs(S, nm, [(math.cos(a) * R_, y - R_ * .55 + r.uniform(-1, 1), math.sin(a) * R_, R_ * r.uniform(.3, .42)) for a in (.4, 2.0, 3.6, 5.1)])
island('isle1', 30, 10, 3); S.add('isle1', tube([(-2, 31, 0), (-1.2, 35, 0), (-2.4, 39, 0)], [.9, .6, .3], bark, 6, 5, up=(0, 0, 1))); [S.add('isle1', clump((-2.2 + x, 40 + yy, z), (w, w * .7, w), 80 + i, '#d8609a', '#ffd3e2')) for i, (x, yy, z, w) in enumerate(((0, 1.6, 0, 3.6), (3, -.4, .6, 2.8), (-3, -.2, .4, 3.0), (.3, -.5, -2.8, 2.7)))]; S.add('isle1', tube([(6, 31.4, -6.8), (6.6, 29, -9.2), (6.8, 20, -9.8), (6.8, 8, -9.8)], [1.1, 1.3, 1.1, .1], grad('#dff4fc', '#6cc0f2', 10, 30), 6, 8, .4, (0, 0, 1)))
island('isle2', 34, 11, 7); y = 35
for w in (10, 7.2, 4.6): S.add('isle2', box((0, y + 2, 0), (w * .7, 4.4, w * .7), stone, None, .1)); S.add('isle2', box((0, y + 2, 0), (w * .44, 2.2, w * .74), GLOW), 'g'); S.add('isle2', roof((0, y + 4, 0), w * 1.35, w * 1.35, 2.6, lift=1.5, col=tile, ridge=.3)); y += 5.4
S.add('isle2', spike((0, y - .8, 0), (0, y + 4, 0), .6, gold, (0, 0, 0), 1, 6, 4, (0, 0, 1)))

nm = seg('palaceH'); wall = two('#8890c8', '#e4e6f4'); S.add(nm, box((0, 5, 4), (124, 10, 76), stone2, None, .5)); S.add(nm, box((0, 10.4, 4), (126, 1.2, 78), gold, None, .3)); S.add(nm, box((0, 14, 8), (92, 7, 56), stone, None, .4))
for i in range(9): S.add(nm, box((0, 1 + i * 1.95, -46 + i * 2.6), (26, 2, 6), stone if i % 2 else stone2)); S.add(nm, box((0, 1.12 + i * 1.95, -46.1 + i * 2.6), (9, 2, 6), two('#2c4a9c', '#5f9ce0')))
y = 17.4
for k, (w, h) in enumerate(((78, 17), (58, 14), (40, 12), (24, 10))):
    dz = w * .56; S.add(nm, box((0, y + h / 2, 8), (w * .8, h, dz), wall, None, .3)); S.add(nm, box((0, y + h * .46, 8), (w * .74, h * .5, dz + .8), GLOW2), 'g'); nc = 8 if k < 2 else 6
    for i in range(nc): x = (i / (nc - 1) - .5) * w * .8; S.add(nm, tube([(x, y, 8 - dz / 2 - 1.6), (x, y + h, 8 - dz / 2 - 1.6)], [w * .017, w * .015], two('#d89a30', '#ffe89a'), 7, 1, up=(0, 0, 1)))
    S.add(nm, box((0, y + h - 1.2, 8), (w * .92, 1.4, dz + 5), violet, None, .2)); S.add(nm, roof((0, y + h - .6, 8), w * 1.2, dz * 1.5, 8.6 - k * .8, lift=5 - k * .7, col=tile, ridge=.55)); S.add(nm, tube([(-w * .34, y + h + 9.6 - k, 8), (0, y + h + 8.4 - k * .8, 8), (w * .34, y + h + 9.6 - k, 8)], [.9, .7, .9], gold, 5, 6)); y += h + 5
TOP = y; S.add(nm, lathe([(1.6, 0), (2.8, 3), (1, 7), (.1, 17)], gold, 8, (0, y - 1, 8)))
S.add(nm, ring(30, .9, GLOW, (0, TOP - 10, 30), rot(90, 0, 0), 40, 5), 'g'); S.add(nm, ring(25.5, .4, GLOW2, (0, TOP - 10, 30), rot(90, 0, 0), 36, 4), 'g')
for i in range(12): a = i / 12 * math.tau; L = 14 if i % 3 == 0 else 7; d = Vector((math.cos(a), math.sin(a), 0)); S.add(nm, spike(Vector((0, TOP - 10, 30)) + d * 30, Vector((0, TOP - 10, 30)) + d * (31 + L), 1.7 if i % 3 == 0 else 1.1, GLOW, (0, 0, 0), .5, 4, 3, (0, 0, 1)), 'g')
for q in (1, -1):
    for x, z, h, w in ((52, -20, 24, 17), (52, 26, 32, 17)):
        S.add(nm, box((q * x, 10 + h / 2, z), (w * .72, h, w * .72), wall, None, .3)); S.add(nm, box((q * x, 10 + h * .66, z), (w * .5, h * .3, w * .75), GLOW2), 'g'); S.add(nm, roof((q * x, 10 + h * .42, z), w * 1.15, w * 1.15, 3, lift=1.8, col=tile, ridge=.6)); S.add(nm, roof((q * x, 9.6 + h, z), w * 1.35, w * 1.35, 9, lift=3.2, col=tile, ridge=.12)); S.add(nm, spike((q * x, 17 + h, z), (q * x, 25 + h, z), .9, gold, (0, 0, 0), 1, 6, 3, (0, 0, 1)))
puffs(S, nm, [(math.cos(a) * 68, r_ * .1, 4 + math.sin(a) * 46, r_) for a, r_ in ((.0, 17), (.6, 14), (2.5, 15), (3.1, 18), (3.7, 14), (4.15, 12), (5.25, 12), (5.7, 15))])

# ---- the Star Emperor's gate: a sky-blue triple roof on white pillars, with his star burning over it
g = Asset('HeavenGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); night = lambda p, n: mix(rgb('#2a2470'), rgb('#5f7ce0'), smooth(-2, 32, p[1]) + .15 * n[1])
g.add('frame', box((0, 35.2, 0), (37, 8.4, 5.6), night, None, .5)); g.add('frame', box((0, 40.0, 0), (41, 1.5, 7.4), gold, None, .3)); g.add('frame', box((0, 30.95, 0), (32, 1.5, 6.0), gold, None, .2)); g.add('frame', roof((0, 41.4, 0), 54, 19, 8.6, lift=5, col=tile, ridge=.55)); g.add('frame', tube([(-15.6, 51.4, 0), (-8, 50.2, 0), (0, 50, 0), (8, 50.2, 0), (15.6, 51.4, 0)], [1.0, .8, .8, .8, 1.0], gold, 6, 10))
for q in (1, -1):
    column(g, 'frame', 17 * q, -1.6, 40, 2.5); column(g, 'frame', 28.4 * q, -.6, 28.4, 1.9)
    g.add('frame', box((22.8 * q, 14.2, .8), (9.4, 28.4, 2.4), stone2, None, .2)); g.add('frame', box((22.8 * q, 13.4, -.6), (6.6, 17, .7), night, None, .2)); g.add('frame', plate(star(2.2), .5, gold, None, (22.8 * q, 16.6, -1.1), .4)); curl(g, 'frame', 22.8 * q, 9.4, -1.1, 1.25, q); g.add('frame', box((23.6 * q, 28.6, -.2), (13.6, 1.5, 6), gold, None, .3)); g.add('frame', roof((25.6 * q, 29.2, 0), 19, 14, 6.4, lift=3.2, col=tile, ridge=.4))
    curl(g, 'frame', 18.6 * q, 52.4, 0, 1.6, q, gold, .5); g.add('frame', box((14.1 * q, 15.4, .6), (2.0, 31, 2.6), gold, None, .2))
    puffs(g, 'frame', [(33 * q, 1.6, -2, 4.6), (28 * q, .8, -5, 3.2), (20.6 * q, .6, -5.4, 2.6), (37 * q, .8, -.4, 3.2)]); curl(g, 'frame', 11.6 * q, 36, -3, 1.15, q); curl(g, 'frame', 5.4 * q, 36, -3, 1.0, -q)
g.add('frame', plate(star(8.6, .36, 4), 2.6, gold, None, (0, 60.4, 0), .5)); g.add('frame', plate(star(5.6, .4, 4, math.pi / 4), 2.0, gold, None, (0, 60.4, 0), .5)); g.add('frame', plate(star(5.2, .4, 4), 3.4, STAR, None, (0, 60.4, 0), .5), 'g'); g.add('frame', ring(7.4, .5, GLOW, (0, 60.4, .5), rot(90, 0, 0), 28, 5), 'g')
pts = [(2.2, 6.5), (6.2, 10), (4.4, 15), (9.6, 18.5), (7.4, 23)]
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), night, None, .3)); [g.add(sg, box((6.6 * q, yy, -.5), (12.9, 1.3, 2.4), gold, None, .25)) for yy in (1.2, 25.4)]; [g.add(sg, box((xx * q, 13.4, -.5), (1.0, 23.4, 2.2), gold, None, .2)) for xx in (.75, 12.4)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): g.add(sg, tube([(x0 * q, y0, -1.3), (x1 * q, y1, -1.3)], [.16, .16], STAR, 4, 1, .6, (0, 0, 1)), 'g')
    for i, (x, yy) in enumerate(pts): g.add(sg, plate(star(1.35 if i % 2 else 1.0, .42, 4), .5, GLOW, None, (x * q, yy, -1.5), .4), 'g')
g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], two('#7a5a2c', '#e8bc5c'), 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, '#ffffff', (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

for a in (S, g):
    a.bake()
    for m in a.meshes: print(f"{a.name:14} {m['seg']:11} {m['mat']} {len(m['F']):5}  y {m['c'][1] - m['size'][1] / 2:6.1f} .. {m['c'][1] + m['size'][1] / 2:6.1f}  w {m['size'][0]:6.1f} d {m['size'][2]:6.1f}")
    if 'look' not in sys.argv: a.export()
SKY = (.42, .52, .72)
def sheet(names, path, gap, cam, look_, size=(1900, 760), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in S.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look_, 0), lens=lens, size=size, bg=SKY)
sheet(['peach1', 'peach2', 'wisteria', 'pillarH', 'pillarS', 'lampH', 'skylamp', 'banner', 'censer', 'shrine', 'moonrock', 'puff', 'puff2'], 'heaven1', 2, (0, 24, -1.05), 8); sheet(['cloudlet', 'jadegrass', 'starbloom', 'peachbloom', 'goldbloom', 'stairs', 'ledgeH'], 'heaven2', 1.5, (0, 20, -1.0), 3); sheet(['cliffH1', 'cliffH2', 'isle1', 'isle2'], 'heaven3', 4, (0, 45, -1.1), 20); sheet(['palaceH'], 'heaven4', 0, (30, 50, -1.5), 50, (1400, 1000))
fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / 'assets/preview/gate_heaven.png', (22, 22, -112), (0, 32, 0), lens=42, size=(1300, 1100), bg=SKY)
