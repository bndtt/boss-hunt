"""After Hours' scenery and its boss gate: five rooms by five different hands (dots, flat shapes, planes, thick strokes, bold outlines), one gallery wall
as long as the road, and at the end the front of the museum itself.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_museum.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from museum_kit import *
from museum_kit import _t, _shape
import region_kit
fresh()
S = Asset('MuseumScenery'); W2 = 26.7
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, *shapes, mt='m'): [A_(nm, *s, mt=mt) if isinstance(s, (list, tuple)) else S.add(nm, s, mt) for s in shapes]
WALL, WALLL, DADO, MARB, MARBD = _t('#0c3c38', '#1c6c5c', .3), _t('#14504c', '#2c8c78', .3), _t('#241a30', '#54405c'), _t('#706c88', '#d0c8d0', .36), _t('#48445c', '#8c8498', .36)
PARQ, MOONL = grain('#6c3c1c', '#c08448', .8), _t('#2c7c78', '#5cc4b0', .2)
GLOWS = ['#d89818', '#d8445c', '#3c88e0', '#28a890', '#e06820']; WARM = '#d8780e'
def flatp(O, z, col, at=(0, 0, 0), m=None, back=False): # one flat shape that looks along m's -z: two triangles fewer than corners
    m = m or I3; at = Vector(at); n = m @ Vector((0, 0, 1 if back else -1)); return _open([facing([at + m @ Vector((O[i][0], O[i][1], z)) for i in t], n) for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in O]])], col if callable(col) else flatc(col))
from museum_kit import _open
def grad_(lo, hi, y0, y1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, smooth(y0, y1, p[1]))
def at_(O, x, y, k=1.0, kx=None): return [(x + a * (kx or k), y + b * k) for a, b in O]
def disc_(r, n=10, sy=1.0): return [(math.cos(i / n * math.tau) * r, math.sin(i / n * math.tau) * r * sy) for i in range(n)]
def sparks(nm, n, x, y, z, seed): q = random.Random(seed); A_(nm, *[octa((q.uniform(*x), q.uniform(*y), q.uniform(*z)), q.choice([.24, .32, .44]), GLOWS[i % 5], 1.2) for i in range(n)], mt='g') # colour that has got away
def frame_(nm, at, w, h, k, m=None, rich=1): # frames for the crowd: 80 triangles, or 250 with ornaments
    P = [(0, .1 * k, GLDL), (.12 * k, .45 * k, GLDD), (.34 * k, .5 * k, GLD), (.52 * k, .95 * k, GLDL), (.8 * k, .8 * k, GLD), (k, .5 * k, GLDD), (k, 0, GLDD)]; A_(nm, *moulding(w, h, P, at, m)); m = m or I3; W = lambda x, y, z: Vector(at) + m @ Vector((x, y, z)); N = m @ Vector((0, 0, -1))
    if rich: A_(nm, *[shell(W(x * (w / 2 + k * .3), y * (h / 2 + k * .3), -k * .75), m @ Vector((x, y, 0)), N, k * 1.3, GLDL, 5, 95, False) for x in (-1, 1) for y in (-1, 1)])
    if rich > 1: A_(nm, *[shell(W(0, y * (h / 2 + k * .4), -k * .8), m @ Vector((0, y, 0)), N, k * r, GLDL, 7, 100, False) for y, r in ((1, 1.7), (-1, 1.2))])

# ---- 1: dots. Nobody has mixed a single colour here
LEAF, POND, WARMD = ['#d8f07c', '#a8d83c', '#54b84c', '#1c9464', '#1c7c94', '#3454b8', '#5c3ca0'], ['#a8e8f0', '#58c4e8', '#2c94dc', '#3c60c8', '#5c40a8', '#e88cb8'], SUN[:8]
def dotted(nm, sh, r, cols, seed, gap=.82, sides=5): A_(nm, sh, *dots(sh, r, cols, lambda p, n, q: by_light(p, n, q, 0, len(cols)), seed, gap, sides, .05, .1))
nm = seg('poplT') # poplars
for x, z, h, r, sd in ((-2.6, 0, 25.5, 2.7, 1), (2.9, .8, 20.5, 2.4, 2)): dotted(nm, lathe([(.02, 3.6), (r * .8, 5), (r, h * .4), (r * .82, h * .62), (r * .45, h * .84), (.02, h)], '#14584c', 9, (x, 0, z)), (.5, .74), LEAF, sd); A_(nm, tube([(x, 0, z), (x, 4.4, z)], [.6, .45], '#4c2c78', 6, 1, 1, V3), *[dot((x + math.sin(i * 2.2) * .5, .5 + i * .75, z - .5), .34, SUN[(i * 3) % 9]) for i in range(5)])
nm = seg('paraT') # a parasol for somebody very large
UM = lathe([(6.9, 17.0), (6.0, 19.4), (4.2, 21.7), (2.0, 23.2), (.02, 23.8)], '#8c2c54', 12); UM.bm.faces.ensure_lookup_table(); dotted(nm, UM, (.66, .95), WARMD, 5); A_(nm, rod((0, 0, 0), (0, 25.4, 0), .3, WOD, 6), dot((0, 25.6, 0), .7, '#ffd43c')); [A_(nm, dot((math.sin(t) * 6.9, 16.7, math.cos(t) * 6.9), .5, SUN[(i * 4) % 9])) for i in range(12) for t in [i / 12 * math.tau]]
A_(nm, box((-3.4, 2.6, -.6), (5.2, .5, 1.9), '#3c5cdc'), box((-3.4, 4.6, .5), (5.2, 1.6, .4), '#2494b8', rot(-10, 0, 0)), *[box((x, 1.2, -.6), (.5, 2.4, 1.6), '#5c3ca0') for x in (-5.5, -1.3)])
nm = seg('bushL')
for x, z, r, sd in ((-1.6, 0, 2.2, 3), (1.7, .6, 1.7, 4)): dotted(nm, ball((x, r * .72, z), (r, r * .86, r), '#14584c', None, 2), (.44, .64), LEAF, sd)
nm = seg('flowL'); q = random.Random(4)
for i in range(9): x, z, h = q.uniform(-3.4, 3.4), q.uniform(-2, 2), q.uniform(1.4, 3.6); A_(nm, tube([(x, 0, z), (x + .2, h, z)], [.12, .1], '#1c9464', 3, 1, 1, V3), dot((x + .2, h + .2, z), q.uniform(.42, .66), SUN[(i * 2 + 1) % 8]), dot((x + .55, h - .5, z - .2), .24, SUN[(i * 3) % 9]))
nm = seg('potsL') # the colours, one pot each
for x, z, r, c, t in ((-2.2, 0, 1.25, 1, 0), (.7, .5, 1.45, 5, 1), (2.7, -1.0, 1.05, 8, 0)): A_(nm, lathe([(.02, 0), (r, 0), (r, 1.9 * r), (r * 1.08, 1.95 * r), (r * 1.08, 2.1 * r), (r * .92, 2.1 * r), (r * .9, 1.86 * r), (.02, 1.9 * r)], lambda p, n, y=1.84 * r, r=r, x=x, z=z, c=c: rgb(SUN[c]) if p[1] > y and math.hypot(p[0] - x, p[2] - z) < r * .93 else MARB(p, n), 10, (x, 0, z), None, 40), tube([(x, 2.02 * r, z - r * .8), (x, 1.9 * r, z - r * 1.14), (x + .1, 1.0 * r, z - r * 1.06)], [.34, .42, .26], SUN[c], 5, 4))
nm = seg('pondB'); O = soft([(-10.5, 0), (-7, 4.6), (0, 6.0), (6.6, 4.4), (10.6, .4), (7.2, -4.4), (0, -5.4), (-6.8, -4.6)], 3)
PO = _open([facing([Vector((O[i][0], .35, O[i][1])) for i in t], (0, 1, 0)) for t in tessellate_polygon([[Vector((x, y, 0)) for x, y in O]])], '#2c50a8'); A_(nm, PO, *[ball((x, .1, y), .95, flatc(('#e8c878', '#d89c5c')[i % 2]), None, 1) for i, (x, y) in enumerate(O[::2])]); q = random.Random(2); F = {}
for i in range(150): t, k = q.uniform(0, math.tau), math.sqrt(q.random()) * .9; p = Vector((math.cos(t) * 9.6 * k, .42, math.sin(t) * 5.0 * k)); r = q.uniform(.34, .6); F.setdefault(q.randrange(6), []).append([p + Vector((math.cos(a) * r, 0, -math.sin(a) * r * .7)) for a in [j / 5 * math.tau for j in range(5)]])
A_(nm, *[_open([facing(f, (0, 1, 0)) for f in L], POND[c]) for c, L in F.items()]); A_(nm, tube([(-3.6, .9, 0), (-1, .55, 0), (2.4, 1.2, 0)], [.5, 1.1, .3], '#c43c88', 8, 5, .7)); dotted(nm, plate([(0, 1.6), (0, 10.4), (4.4, 2.4)], .3, '#f4543c', None, (-.6, 0, 0)), (.5, .66), SUN[:6], 4); A_(nm, rod((-.7, .8, 0), (-.7, 11, 0), .16, '#4c2c78', 4))
nm = seg('treeB'); A_(nm, tube([(0, 0, 0), (.4, 4, 0), (-.3, 8.5, 0)], [1.5, 1.0, .9], '#4c2c78', 7, 4)); dotted(nm, tube([(0, 0, -.1), (.4, 4, -.1), (-.3, 8.5, -.1)], [1.5, 1.02, .9], '#4c2c78', 7, 4), .5, SUN[4:9], 3)
for x, y, z, r, sd in ((0, 12.6, 0, 5.0, 1), (-5.4, 11.0, .4, 3.5, 2), (5.4, 11.4, -.4, 3.7, 3)): dotted(nm, ball((x, y, z), (r, r * .82, r * .8), '#14584c', None, 2), (.72, 1.05), LEAF, sd)
q = random.Random(8); A_(nm, *[dot((q.uniform(-7, 7), q.uniform(.4, 7), q.uniform(-3.4, 3.4)), q.uniform(.26, .5), LEAF[i % 4]) for i in range(12)])

# ---- 2: flat shapes. The scissors are still about
COB, MAG, ORA, LEM, TRQ, CRE, GRN, PLM = '#2340c4', '#e02c6c', '#ff7c14', '#ffc81c', '#12a09c', '#f0dcb8', '#1c8c44', '#6c2c94'
def stem_(nm, x, z, h, C, m, th=.4): # a plant in seven snips
    A_(nm, cut([(-.35, 0), (.35, 0), (.24, h * .8), (-.24, h * .8)], th, C[0], m, (x, 0, z)), *[cut(petalc(h * .24, h * .075, n=2), th, C[1 + i % 2], m @ rot(0, 0, s * (62 - 7 * i)), Vector((x, h * (.12 + .15 * i), z)) + m @ Vector((s * .2, 0, -.3 * (1 + i % 2)))) for i in range(5) for s in (1, -1)], cut(petalc(h * .27, h * .09, n=2), th, C[3], m, (x, h * .76, z)))
nm = seg('leafT'); stem_(nm, -1.8, 0, 26, (GRN, MAG, ORA, LEM), rot(0, 10, 0)); stem_(nm, 3.4, 1.2, 18, (PLM, TRQ, COB, CRE), rot(0, -24, 0))
nm = seg('mobiT'); A_(nm, cut([(-3.4, 0), (3.4, 0), (.5, 2.0), (.35, 25), (-.35, 25), (-.5, 2.0)], .5, COB)); X = lambda x: x # everything hangs from something else
for x0, x1, y, c, hang in ((-7.2, 5.4, 25.0, INKB, ((-7.2, 5.0, MAG, 2.6, 0), (5.4, 2.6, LEM, 2.1, 1))), (-6.2, 3.4, 17.6, INKB, ((-6.2, 3.6, ORA, 2.0, 1), (3.4, 4.4, TRQ, 2.3, 2)))):
    A_(nm, tube([(x0, y - .7, -.6), ((x0 + x1) / 2, y + .5, -.6), (x1, y - .7, -.6)], [.13] * 3, c, 4, 6))
    for x, d, col, r, k in hang: A_(nm, rod((x, y - .7, -.6), (x, y - d, -.6), .08, INKB, 3), cut((pebble(r, k + 2), moonc(r, r * .55, 240), petalc(r * 2, r * .8))[k], .34, col, rot(0, 16 * (k - 1), 0), (x, y - d - (r if k < 2 else r * 2), -.6)))
nm = seg('petaL'); [A_(nm, cut(petalc(h, w, n=2), .3, c, rot(0, y, z), (x, 0, d))) for x, d, h, w, c, y, z in ((-1.6, .4, 5.2, 1.4, MAG, 14, 20), (0, 0, 6.6, 1.6, LEM, -8, -3), (1.7, .5, 4.6, 1.3, ORA, 20, -24), (.6, -.8, 3.0, 1.1, COB, 0, -30))]
nm = seg('moonL'); A_(nm, cut(moonc(2.6, 1.5, 220), .4, TRQ, rot(0, 12, 180), (-1.2, 2.6, 0)), cut(moonc(1.7, 1.0, 220), .4, CRE, rot(0, -20, 180), (2.6, 1.7, -.8)), cut(disc_(1.0, 12), .4, MAG, rot(0, 12, 0), (-1.2, 3.4, 0)))
nm = seg('pebbL'); [A_(nm, cut(pebble(r, sd), .4, c, rot(-12, y, 0), (x, r * .84, z))) for x, z, r, sd, c, y in ((-2.0, .3, 2.0, 1, PLM, 14), (1.4, 0, 2.5, 5, ORA, -10), (.2, -1.6, 1.2, 7, CRE, 6), (3.8, -.8, 1.1, 2, COB, -26))]
def shears(nm, at, L, m, op=17): # a pair of scissors, points down
    at = Vector(at); W = lambda s: m @ rot(0, 0, s * op)
    for s, c in ((1, '#c8c0d4'), (-1, '#a49cb8')): bl = [(-.07 * L, .02 * L), (.05 * L, .0), (.035 * L, -.3 * L), (-.02 * L, -.52 * L), (-.07 * L, -.3 * L)]; A_(nm, cut([(x * s, y) for x, y in bl], .03 * L, c, W(s), at + m @ Vector((0, 0, .02 * L * s)))); A_(nm, tube([at + W(s) @ Vector((0, 0, 0)), at + W(s) @ Vector((-.01 * L * s, .16 * L, 0))], [.035 * L] * 2, MAG if s > 0 else ORA, 6, 1, 1, V3)); sh = ring(.105 * L, .032 * L, MAG if s > 0 else ORA, at + W(s) @ Vector((-.03 * L * s, .28 * L, 0)), W(s) @ rot(90, 0, 0), 12, 4); A_(nm, sh)
    A_(nm, ball(tuple(at + m @ Vector((0, 0, -.035 * L))), .03 * L, GLDL, None, 1))
nm = seg('snipL'); shears(nm, (0, 5.0, 0), 9.4, rot(4, 14, 8)); A_(nm, cut(pebble(1.3, 4), .24, LEM, rot(-80, 0, 0), (2.8, .3, -1.0)), cut(petalc(2.6, .9, n=2), .24, TRQ, rot(-82, 40, 0), (-3.4, .3, 0)))
nm = seg('snipB'); shears(nm, (3.4, 13.4, -1.4), 25, rot(0, 0, 62)); SH = soft([(-12, 0), (-12, 9), (-9, 13.5), (-4.6, 12.2), (-1.8, 12.6), (-2.6, 9.4), (.4, 6.0), (4.6, 5.2), (8, 6.8), (11.6, 4.8), (12, 0)], 4); A_(nm, cut(SH, .5, COB, None, (0, 0, 1.0)), [cut(petalc(6.4, 2.0, n=2), .3, LEM, rot(0, 0, z), (x, .4, .55)) for x, z in ((-8.6, 14), (-5.6, -10), (6.4, 6))], cut(disc_(1.5, 12), .3, MAG, None, (-8.4, 9.6, .6)))
nm = seg('archB'); AR = lambda r0, r1, a0=0, a1=180, st=15: [(math.cos(math.radians(a)) * r0, math.sin(math.radians(a)) * r0 * 1.1) for a in range(a0, a1 + 1, st)] + [(math.cos(math.radians(a)) * r1, math.sin(math.radians(a)) * r1 * 1.1) for a in range(a1, a0 - 1, -st)] # a gate with petals for teeth
A_(nm, cut(AR(12, 8.6), .7, COB, None, (0, 0, .4)), *[cut(petalc(4.6 if i % 2 else 5.6, 1.6, n=2), .4, (MAG, LEM)[i % 2], rot(0, 0, a + 90), (math.cos(math.radians(a)) * 10.0, math.sin(math.radians(a)) * 11.0, -.3)) for i, a in enumerate(range(18, 163, 24))], cut(petalc(6, 1.9, n=2), .4, GRN, rot(0, 0, 16), (-12.4, 0, -.8)), cut(petalc(7.4, 2.0, n=2), .4, TRQ, rot(0, 0, -12), (12.2, 0, -.9)), *[cut(disc_(.9, 9), .3, CRE, None, (math.cos(math.radians(a)) * 10.4, math.sin(math.radians(a)) * 11.4, -.6)) for a in (30, 54, 78, 102, 126, 150)])

# ---- 3: planes. Every wall is seen from both sides
OCH_, UMB, SLT, OLV, RST, PAL_ = [('#7c5430', '#e0b878'), ('#9c7040', '#f4d8a4')], [('#3c2824', '#8c6450'), ('#54382c', '#ac8464')], [('#2c3448', '#7c8ca4'), ('#40485c', '#a4b0c0')], [('#343c28', '#8c9464'), ('#48502c', '#b0b07c')], [('#6c2418', '#d8683c'), ('#8c3820', '#f08c58')], [('#8c7c70', '#ece0cc')]
def block(nm, P, c, sd=0): A_(nm, hull([Vector(p) for p in P], c, sd))
def prism(nm, B0, y0, y1, c, sd, dx=0, dz=0, k=.86): block(nm, [(x, y0, z) for x, z in B0] + [(x * k + dx, y1, z * k + dz) for x, z in B0], c, sd)
nm = seg('hausT') # a town on one square metre
for i, (x, z, w, y0, y1, c, dx) in enumerate(((-2.4, .5, 5.2, 0, 11, OCH_, .5), (2.6, 0, 4.6, 0, 8.4, SLT, .3), (-.4, 1.0, 5.6, 8, 17.6, RST, -.6), (2.4, .2, 3.8, 13, 20.2, PAL_, .5))): prism(nm, [(x - w / 2, z - 2.4), (x + w / 2, z - 1.7), (x + w / 2 - .4, z + 2.0), (x - w / 2 + .5, z + 2.4)], y0, y1, c, i, dx, 0, .94); block(nm, [(x - w * .56 + dx, y1 - .3, z - 2.6), (x + w * .56 + dx, y1 - .3, z - 1.9), (x + w * .5 + dx, y1 - .3, z + 2.3), (x - w * .5 + dx, y1 - .3, z + 2.6), (x + dx * 2 + .6, y1 + 3.6 + i * .4, z)], (RST, UMB, SLT, OLV)[i], i + 5)
A_(nm, *[_shape(outward([[Vector((x - .6, y, z)), Vector((x + .6, y + .2, z)), Vector((x + .5, y + 2.0, z)), Vector((x - .5, y + 1.8, z))]], (x, y, 40)), c) for x, y, z, c in ((-3.0, 6.4, -2.3, WARM), (3.0, 4.2, -2.2, WARM), (-.8, 12.4, -1.8, WARM), (2.7, 15.6, -2.2, '#c8680c'))], mt='g')
nm = seg('flasT') # a bottle, thought over
prism(nm, [(-2.8, -1.8), (0, -2.8), (2.8, -1.2), (2.2, 2.2), (-2.2, 2.4)], 0, 13.6, OLV, 3, .3, 0, 1.02); prism(nm, [(-2.7, -1.8), (.2, -2.7), (3.1, -1.2), (2.4, 2.2), (-2, 2.4)], 13.6, 17.6, SLT, 4, 0, 0, .42); prism(nm, [(-1.1, -.8), (.2, -1.2), (1.4, -.5), (1.0, 1.0), (-.8, 1.0)], 17.2, 24.0, OLV, 6, .2, 0, .9); prism(nm, [(-1.3, -1), (.4, -1.4), (1.6, -.5), (1.2, 1.2), (-.9, 1.2)], 23.6, 25.6, RST, 7)
block(nm, [(-2.6, 4.0, -2.4), (.4, 3.4, -3.4), (2.7, 4.6, -2.0), (2.5, 10.4, -2.0), (0, 11.2, -3.2), (-2.4, 9.6, -2.6), (0, 7, -1)], PAL_, 2); block(nm, [(2.9, 0, -2.6), (6.4, 0, -2.0), (6.0, 0, 1.4), (3.2, 0, 1.0), (2.2, 8.4, -3.2), (7.0, 7.4, -2.2), (6.6, 8.8, 1.8), (2.8, 7.8, 1.6)], SLT, 8)
nm = seg('jugsL'); prism(nm, [(-1.6, -1.2), (.4, -1.8), (1.8, -.4), (1.0, 1.4), (-1.2, 1.2)], 0, 3.4, RST, 1, .1, 0, 1.2); prism(nm, [(-1.9, -1.4), (.5, -2.1), (2.1, -.5), (1.2, 1.7), (-1.4, 1.4)], 3.4, 6.2, OCH_, 2, .1, -.1, .55); block(nm, [(1.6, 4.8, 0), (3.2, 4.4, -.3), (3.3, 2.4, -.3), (1.8, 1.8, 0), (2.4, 3.4, .5)], UMB, 3)
nm = seg('fruiL'); [block(nm, [(x + math.cos(a) * r * k, y * r * 1.7, z + math.sin(a) * r * k) for y, k in ((0, .5), (.4, 1), (.8, .7)) for a in [i * 1.26 + sd for i in range(5)]] + [(x + .3, r * 2.0, z)], c, sd) for x, z, r, c, sd in ((-1.9, .2, 1.5, OLV, 1), (.9, .5, 1.8, RST, 2), (2.9, -.9, 1.2, OCH_, 3), (-.2, -1.6, 1.0, PAL_, 4))]
nm = seg('shardL'); [A_(nm, blade((x, -.4, z), (x + dx, h, z + dz), w, .7, c, (0, .2, 1), i, .1, .8, .35)) for i, (x, z, dx, dz, h, w, c) in enumerate(((-1.8, 0, -1.2, .4, 5.6, 1.2, SLT), (0, .4, .4, 0, 7.8, 1.4, OCH_), (1.8, 0, 1.6, -.4, 5.0, 1.1, OLV), (.6, -1.4, .8, -1.2, 3.2, .9, RST)))]
nm = seg('tablB') # a table that shows you what is on it
block(nm, [(-9.6, 5.6, -2.6), (8.8, 5.0, -3.2), (10.6, 9.0, 4.8), (-8.0, 10.0, 5.0), (-9.4, 4.8, -2.4), (8.6, 4.2, -3.0), (10.6, 8.0, 5.0), (-8.0, 9.0, 5.2)], OCH_, 1); [prism(nm, [(x - .8, z - .8), (x + .8, z - .6), (x + .6, z + .8), (x - .7, z + .7)], 0, h, UMB, i, .3 * (-1 if x > 0 else 1), 0, 1.2) for i, (x, z, h) in enumerate(((-8, -1.4, 5.4), (7.4, -2, 4.8), (8.8, 3.6, 8.2), (-6.8, 3.8, 9)))]
prism(nm, [(-5.4, -.8), (-3.6, -1.4), (-2.4, -.2), (-3.4, 1.2), (-5.2, .8)], 7.0, 14.6, OLV, 4); prism(nm, [(-4.6, -.6), (-3.6, -.8), (-3.0, 0), (-4.4, .6)], 14.4, 18.8, SLT, 5, 0, 0, .92); block(nm, [(-1.6, 7.0, -2), (2.2, 6.8, -2.4), (3.2, 7.6, .4), (-.8, 8.0, .8), (-2.0, 10.2, -1.6), (3.0, 10.4, -2), (3.8, 10.6, .8), (-1.4, 11, 1)], RST, 6); [block(nm, [(x + math.cos(a) * r * k, 7.6 + dy + y * r * 1.7, z + math.sin(a) * r * k) for y, k in ((0, .5), (.45, 1), (.85, .6)) for a in [i * 1.26 for i in range(5)]], c, 3) for x, z, r, dy, c in ((5.6, -.6, 1.4, -.8, OLV), (7.4, 1.6, 1.3, .2, OCH_), (.6, -.6, 1.2, 2.2, PAL_))]
nm = seg('bergB') # hills, or a table cloth. It depends where you stand
for i, (x, z, w, h, c) in enumerate(((-6.4, 1, 6.4, 14.6, SLT), (.6, 2, 7.2, 18.4, OCH_), (6.8, .6, 5.8, 12.4, OLV), (-2.4, -2.6, 4.8, 8.2, RST), (4.0, -3.0, 4.4, 6.8, PAL_))): block(nm, [(x - w, 0, z - 1.6), (x - w * .2, 0, z - 4), (x + w * .9, 0, z - 1.8), (x + w * .6, 0, z + 3), (x - w * .7, 0, z + 2.8), (x + w * .1, h, z), (x - w * .34, h * .62, z - 1.6), (x + w * .4, h * .7, z - .4)], c, i + 2)

# ---- 4: thick strokes. The wind blew while it dried
NBL, TEL, YLW, WHT, GRS, ORG = _t('#142c7c', '#4c78e0'), _t('#0c5c74', '#3cc0c0'), _t('#c0800c', '#ffe060'), _t('#7c90c0', '#dcecf0'), _t('#1c5c30', '#8cc850'), _t('#b04008', '#ff9c38')
def curl_(nm, at, r, col, m=None, turns=1.8, w=None, a0=0, n=14): A_(nm, swirl(at, r, turns, w or r * .24, r * .22, col, (m or I3) @ rot(0, 0, a0), n))
def lick(nm, P, r, col, seg=5, n=7): A_(nm, tube(P, [r * .5, r, r * .8, .06], col, seg, n, .55, V3, 60))
nm = seg('windT'); A_(nm, tube([(-1.4, 0, 0), (-.6, 6, 0), (.9, 11, 0), (.4, 16.5, 0)], [1.4, 1.0, .8, .5], _t('#3c1c3c', '#94546c'), 7, 7)) # a tree with weather in it
for x, y, z, r, c, a0, s in ((0, 20.0, -.4, 5.0, TEL, 30, 1), (-4.6, 15.4, .2, 3.6, GRS, 160, -1), (4.8, 15.0, 0, 3.8, NBL, 250, 1), (3.6, 21.6, .6, 3.2, YLW, 80, -1)): curl_(nm, (x, y, z), r, c, rot(0, 0 if s > 0 else 180, 0), 1.9, None, a0); curl_(nm, (x, y, z + .5), r * .8, (NBL if c is not NBL else TEL), rot(0, 0 if s > 0 else 180, 0), 1.7, None, a0 + 170, 11)
nm = seg('gustT'); lick(nm, [(-.8, 0, 0), (1.2, 7, 0), (-1.2, 14, 0), (1.0, 19.5, 0)], 1.1, WHT, 6, 10); lick(nm, [(.6, 0, .5), (-1.0, 6, .5), (1.4, 12, .5), (-.6, 18, .5)], 1.0, NBL, 6, 10) # the wind itself, standing still for once
for x, y, r, c, a0, s in ((1.8, 21.6, 4.4, WHT, 200, 1), (-3.0, 15.6, 3.0, TEL, 0, -1), (3.6, 11.4, 2.4, NBL, 190, 1)): curl_(nm, (x, y, 0), r, c, rot(0, 0 if s > 0 else 180, 0), 1.9, None, a0)
nm = seg('gresL'); q = random.Random(3)
for i in range(13): x, z = q.uniform(-3, 3), q.uniform(-1.4, 1.4); h = q.uniform(1.8, 4.2); lick(nm, [(x, 0, z), (x + .3, h * .5, z), (x + 1.0, h * .9, z), (x + 2.0, h, z)], .44, (GRS, TEL, YLW)[i % 3], 4, 4)
nm = seg('poppL'); q = random.Random(6)
for i in range(6): x, z, h = -3 + 1.2 * i, q.uniform(-1.2, 1.2), q.uniform(2.6, 4.6); lick(nm, [(x, 0, z), (x + .4, h * .5, z), (x + .1, h, z)], .24, GRS, 3, 4); curl_(nm, (x + .1, h + .4, z - .2), 1.15, (ORG, _t('#a01c28', '#ff6448'))[i % 2], rot(-14, 0, 0), 1.5, .42, i * 70, 8)
nm = seg('curlL'); curl_(nm, (-1.6, 2.6, 0), 2.6, WHT, None, 1.8, None, -90, 12); curl_(nm, (2.0, 1.8, -.5), 1.8, TEL, rot(0, 180, 0), 1.7, None, -90, 10)
nm = seg('sheaL') # last year's corn
for i in range(14): a = i / 14 * math.tau; lick(nm, [(math.cos(a) * 1.5, 0, math.sin(a) * 1.5), (math.cos(a) * .7, 2.6, math.sin(a) * .7), (math.cos(a) * 1.3, 4.4, math.sin(a) * 1.3), (math.cos(a) * 2.4, 5.4, math.sin(a) * 2.4)], .5, (YLW, ORG, YLW)[i % 3], 4, 5)
A_(nm, ring(.95, .28, _t('#5c2c10', '#b06c30'), (0, 2.6, 0), None, 9, 4))
nm = seg('fielB') # a field at night, with somebody still awake
for j, (z, h, c, c2) in enumerate(((3.4, 5.4, NBL, TEL), (.4, 3.8, TEL, GRS), (-2.8, 2.2, YLW, ORG))): 
    for i in range(7): x = -10.5 + 3.5 * i + (j % 2); hh = h * (1 + .35 * math.sin(i * 1.3 + j)); lick(nm, [(x - 2.6, 0, z), (x - .8, hh * .8, z), (x + 1.6, hh, z - .3), (x + 3.4, hh * .5, z - .5)], 1.7, c if i % 2 else c2, 5, 5)
A_(nm, box((3.4, 7.2, 2.4), (4.6, 4.4, 3.4), _t('#6c5c74', '#c8b8b4')), hull([Vector(v) for v in ((.6, 9.2, .4), (6.2, 9.2, .4), (6.2, 9.2, 4.4), (.6, 9.2, 4.4), (1.8, 12.6, 2.4), (5.0, 12.6, 2.4))], [('#7c2c1c', '#e07838')], 1)); A_(nm, box((2.6, 7.6, .66), (1.1, 1.4, .2), WARM), box((4.6, 7.6, .66), (1.1, 1.4, .2), WARM), mt='g'); curl_(nm, (3.6, 16.2, 2.4), 1.9, WHT, None, 1.6, None, 200, 9); lick(nm, [(4.4, 12.2, 2.4), (4.0, 13.4, 2.4), (4.8, 14.4, 2.4)], .5, WHT)
nm = seg('whirB'); [curl_(nm, (0, .5 + .25 * j, 0), r, c, rot(-90, 0, 0), 2.1, 1.5, a0, 20) for j, (r, c, a0) in enumerate(((9.8, NBL, 0), (9.4, TEL, 120), (8.8, WHT, 240)))]; A_(nm, tube([(1.4, 3.4, -3.4), (3.6, 2.4, -3.0), (6.4, 3.6, -2.4)], [.4, 1.3, .3], ORG, 7, 5, .7), rod((3.4, 3, -3), (3.2, 9.6, -3), .18, _t('#3c1c3c', '#94546c'), 4)); lick(nm, [(3.5, 3.8, -3), (6.2, 5.2, -3), (5.6, 7.6, -3), (3.4, 9.2, -3)], 1.3, YLW, 5, 6) # it goes down here, they say

# ---- 5: a bold black line round everything
RE, YE, CY, WH, PK, BLK = '#e8202c', '#ffcc10', '#10a4e0', '#ecdcc0', '#ff6c9c', INKB
C_ = lambda nm, *sh, w=.2: [comic(S, nm, list(s) if isinstance(s, (list, tuple)) else [s], w) for s in sh]
nm = seg('bangT'); C_(nm, box((0, 6.5, .6), (1.0, 13, 1.0), flatc(RE)), box((0, .5, .6), (3.6, 1, 3.0), flatc(BLK))); 
for O, c, z in ((burst(12, 5.6, 8.6, 3), RE, .2), (burst(12, 4.4, 6.8, 9, .5), YE, -.35)): C_(nm, cut(at_(O, 0, 18), .5, c, None, (0, 0, z)), w=.22)
A_(nm, raster(7.4, 6.4, 1.0, .44, ORA, None, (0, 18, -.66), lambda x, y: .4 + .7 * max(0, min(1, (1 - y) * .55)), lambda x, y: math.hypot(x, y) < 3.7, 5)); [C_(nm, cut(O_, .5, WH, rot(0, 0, -14), (x, 18.2, -.9)), w=.2) for x, O_ in ((-1.4, [(-.7, 3.2), (.7, 3.2), (.4, -1.0), (-.4, -1.0)]), (1.5, [(-.7, 3.2), (.7, 3.2), (.4, -1.0), (-.4, -1.0)]))]; [C_(nm, cut(disc_(.62, 8), .5, WH, None, (x, 15.9, -.9)), w=.2) for x in (-2.3, .7)]
nm = seg('talkT') # somebody was about to say something
for y0, w, h, c, x in ((17.6, 5.6, 4.0, WH, .4), (8.4, 4.2, 2.8, YE, -1.2)): O = [(math.cos(t) * w + x, math.sin(t) * h + y0) for t in [i / 16 * math.tau for i in range(16)]]; k = 12; O = O[:k] + [(x - w * .5, y0 - h * 1.55)] + O[k:]; C_(nm, cut(O, .7, c, None, (0, 0, 0)), w=.24); [A_(nm, flatp(disc_(.62, 7), 0, BLK, (x + d * w * .42, y0, -.4))) for d in (-1, 0, 1)]
C_(nm, rod((.8, 0, .7), (.8, 15, .7), .4, flatc(CY), 6), box((.6, .5, .6), (3.4, 1, 2.8), flatc(BLK)))
nm = seg('puffL'); C_(nm, blob([ball((x, y, 0), r, WH, None, 2) for x, y, r in ((-2.2, 1.2, 1.5), (0, 1.9, 2.0), (2.2, 1.2, 1.6), (.6, .8, 1.5))], .34, 260, 2), w=.2); A_(nm, raster(5, 1.8, .74, .3, CY, None, (0, 1.3, -2.02), lambda x, y: .7 - .5 * y, lambda x, y: abs(x) < 2.2 and y < .7, 5))
nm = seg('oopsL'); [C_(nm, cut([(-.9, 2.6), (.9, 2.6), (.5, -2.2), (-.5, -2.2)], .8, c, rot(0, 0, a), (x, 4.6, z)), ball((x - math.sin(math.radians(-a)) * 3.4, 1.0, z), .8, flatc(c), None, 1), w=.2) for x, z, a, c in ((-1.7, .2, 8, RE), (1.5, -.3, -9, YE))]
nm = seg('sodaL'); C_(nm, lathe([(.02, 0), (1.35, 0), (1.9, 5.0), (.02, 5.0)], flatc(RE), 12), lathe([(.02, 5.0), (2.1, 5.0), (2.1, 5.6), (.02, 5.8)], flatc(WH), 12), tube([(.4, 5.6, 0), (.7, 8.0, 0), (2.0, 8.8, 0)], [.24] * 3, flatc(CY), 6, 4, 1, V3), w=.17)
A_(nm, lathe([(1.55, 1.5), (1.6, 1.5), (1.83, 3.6), (1.7, 3.6)], flatc(WH), 12), cut(burst(8, .45, .95, 4), .2, YE, rot(8, 0, 0), (0, 2.6, -1.74)))
nm = seg('bombL'); C_(nm, ball((0, 2.3, 0), 2.3, flatc('#30305c'), None, 2), lathe([(.02, 0), (.8, 0), (.8, .8), (.02, .8)], flatc(CY), 8, (.7, 4.3, 0), rot(0, 0, -18)), w=.2); A_(nm, tube([(.95, 5.0, 0), (1.6, 6.2, 0), (2.7, 6.0, 0)], [.17] * 3, WH, 4, 5, 1, V3), flatp(at_([(-.7, .3), (.3, .8), (.5, .5), (-.4, 0)], -.8, 3.4), 0, WH, (0, 0, -2.12))); C_(nm, cut(burst(7, .7, 1.4, 2), .3, YE, None, (2.9, 6.0, 0)), w=.13) # it is only a drawing
nm = seg('rockB'); RK = [(.02, 3.4), (2.6, 3.4), (3.6, 7.0), (3.5, 12.0), (2.4, 16.6), (.9, 20.0), (.02, 21.4)]; C_(nm, lathe([(.02, 4.4), (2.9, 4.4), (3.6, 7.0), (3.5, 12.0), (2.7, 15.6), (.02, 15.7)], flatc(WH), 14), lathe([(.02, 15.6), (2.9, 15.6), (2.2, 17.4), (.9, 20.0), (.02, 21.4)], flatc(RE), 14), lathe([(.02, 3.2), (2.3, 3.2), (3.0, 4.5), (.02, 4.5)], flatc(RE), 14), w=.24)
for i in range(3): a = i * 120 + 90; m = rot(0, a, 0); C_(nm, cut([(2.9, 8.4), (6.4, 4.0), (6.4, 0), (4.8, 1.4), (2.6, 4.0)], .7, RE, m), w=.2)
C_(nm, lathe([(.02, 0), (1.7, 0), (1.7, .6), (1.2, .7), (.02, .7)], flatc(CY), 12, (0, 11.4, -3.2), rot(-90, 0, 0)), w=.18); A_(nm, raster(3.0, 6.0, .8, .32, CY, rot(0, 0, 0), (1.9, 7.8, -3.36), lambda x, y: .6 + .4 * x, lambda x, y: x > -.7, 5)); [C_(nm, blob([ball((x + dx, 1.0, z + dz), 1.6, WH, None, 2) for dx, dz in ((-1.2, 0), (1.2, .2), (0, -.8))], .4, 160, 2), w=.2) for x, z in ((-7.6, 1), (7.4, -.6))]
nm = seg('cityB') # the skyline of a town that is all outline
for x, z, w, h, c, d in ((-8.4, 1.2, 4.6, 12.4, CY, 0), (-3.6, 0, 4.4, 17.6, PK, 1), (1.4, 1.4, 5.0, 14.0, YE, 0), (6.4, .2, 4.4, 20.4, RE, 1), (10.6, 1.6, 3.4, 10.0, CY, 0)): C_(nm, box((x, h / 2, z), (w, h, 4.2), flatc(c)), w=.24); A_(nm, *[box((x + (i - .5) * w * .42, 2.6 + j * 3.1, z - 2.12), (w * .22, 1.6, .16), WARM if (i + j + int(h)) % 3 else BLK) for i in (0, 1) for j in range(int((h - 2) / 3.1))], mt='g' if d else 'm')
C_(nm, rod((6.4, 20, .2), (6.4, 24.4, .2), .24, flatc(BLK), 4), cut(burst(8, .9, 1.7, 5), .4, YE, None, (6.4, 24.8, .2)), w=.12)

# ---- the two sides of the road: one gallery wall that goes all the way to the end. Some of the pictures have already gone out
H_ = 33.0
def wall(nm):
    A_(nm, grid([[(x, y, z) for x in (-W2, W2)] for y, z in ((-.6, -2.0), (2.2, -2.0), (2.4, -1.4), (5.6, -1.3), (5.9, -1.7), (6.5, -1.7), (6.6, 0))], DADO, 20, (0, .2, -1)), grid([[(x, y, 0) for x in (-W2, -W2 / 3, W2 / 3, W2)] for y in (6.5, 15, 24, H_ - 4)], lambda p, n: mix(rgb('#0c3438'), rgb('#1c6c60'), smooth(4, 30, p[1])), 60, (0, 0, -1)), grid([[(x, y, z) for x in (-W2, W2)] for y, z in ((H_ - 4.2, -.3), (H_ - 3.4, -1.0), (H_ - 2.6, -1.0), (H_ - 1.8, -2.4), (H_ - .5, -2.7), (H_, -2.7), (H_, 6))], GLD, 20, (0, .2, -1)))
def moonpatch(nm, x): A_(nm, *[_open([facing([Vector((x + i * 3.5 + a, y, -.12)) for a, y in ((-5.4, 8.4), (-2.4, 8.4), (3.4, 25.6), (.4, 25.6))], (0, 0, -1))], MOONL) for i in range(3)]) # the moon, through a skylight
DOG = [(-5.2, 3.0), (-4.3, 3.9), (-3.2, 4.2), (-2.5, 3.4), (-1.6, 2.7), (.6, 2.5), (2.5, 2.6), (5.6, 3.4), (5.6, 3.0), (3.2, 1.8), (3.0, .2), (3.6, -1.0), (3.4, -2.6), (2.5, -2.6), (2.6, -1.0), (1.8, .1), (-.6, .5), (-1.4, -.2), (-1.4, -2.6), (-2.2, -2.6), (-2.3, .3), (-3.6, -.6), (-3.9, -.1), (-2.7, 1.3), (-3.0, 2.4), (-4.9, 2.5)]
nm = seg('cliffV'); wall(nm); moonpatch(nm, 17.6); fx, fy = -8.2, 19.0; frame_(nm, (fx, fy, -.5), 27, 15.4, 2.6, None, 2); L = lambda O, z, c: A_(nm, flatp(O, z, c, (fx, fy, 0)))
L([(-13.6, -7.8), (13.6, -7.8), (13.6, 7.8), (-13.6, 7.8)], -.3, grad_('#f0a878', '#5c94c8', fy - 1, fy + 7)); L([(-13.5, -1), (-9, 2.4), (-5, .6), (0, 3.4), (5.4, .4), (9.4, 2.6), (13.5, 0), (13.5, -7.7), (-13.5, -7.7)], -.42, '#7c70a8'); L([(-13.5, -3.4), (-7, -1.4), (1, -2.8), (8, -1.0), (13.5, -2.6), (13.5, -7.7), (-13.5, -7.7)], -.54, grad_('#2c7c50', '#a8c050', fy - 7, fy - 1)); L([(4, -1.9), (6, -1.4), (3.4, -4), (7.6, -7.7), (-1.0, -7.7), (1.2, -4)], -.62, '#5cb4c8')
A_(nm, *[flatp(disc_(r, 8, 1.4), -.7, c, (fx + x, fy + y, 0)) for x, y, r, c in ((-11, -.2, 1.5, '#1c6448'), (-9.2, -1.0, 1.1, '#34905c'), (10.6, .4, 1.5, '#1c6448'), (12.0, -.8, 1.1, '#34905c'))]); L(at_(DOG, -3.4, -3.2, 1.12), -.78, '#f8ecd0')
frame_(nm, (18.6, 20.4, -.5), 8.6, 10.8, 1.7, None, 1); A_(nm, flatp([(-4.4, -5.5), (4.4, -5.5), (4.4, 5.5), (-4.4, 5.5)], -.3, grad_('#4c1c28', '#8c4438', 15, 25), (18.6, 20.4, 0)), flatp([(-4.4, -5.5), (4.4, -5.5), (4.4, -2.4), (-4.4, -2.0)], -.4, '#c89454', (18.6, 20.4, 0)), flatp(soft([(-2.0, -1.6), (-1.7, .2), (-.7, 1.4), (-.5, 3.0), (.5, 3.1), (.8, 1.4), (1.9, .2), (2.1, -1.6), (1.0, -3.2), (-1.0, -3.2)], 2), -.55, lambda p, n: mix(rgb('#5c8c1c'), rgb('#f0d84c'), smooth(20.6, 17.4, p[0])), (18.6, 20.4, 0)), flatp([(.0, 3.0), (.3, 3.0), (.8, 4.4), (.5, 4.5)], -.6, '#4c2c14', (18.6, 20.4, 0))); sparks(nm, 8, (-26, 26), (28, 72), (2, 14), 4) # a pear. It stayed
nm = seg('cliffO'); wall(nm); moonpatch(nm, -19.6); frame_(nm, (-2.6, 19.6, -.5), 12.6, 17.0, 2.3, None, 2); M_ = lambda O, z, c: A_(nm, flatp(O, z, c, (-2.6, 19.6, 0)))
M_([(-6.4, -8.6), (6.4, -8.6), (6.4, 8.6), (-6.4, 8.6)], -.3, grad_('#8c3c5c', '#28306c', 14, 27)); M_(soft([(-6.3, -8.5), (-6.3, -3), (-3.4, -1.4), (.4, -3.4), (3.6, -1.6), (6.3, -2.6), (6.3, -8.5)], 2), -.42, '#e08444'); M_([(-6.3, -8.5), (6.3, -8.5), (6.3, -5.2), (0, -4.4), (-6.3, -5.6)], -.52, '#28307c'); M_(at_(disc_(1.5, 12), 3.2, 5.4), -.42, '#f8d878')
APE = [(0, 6.6), (.5, 7.7), (.95, 6.6), (1.6, 7.1), (1.7, 6.1), (2.7, 5.2), (2.8, 3.6), (1.9, 2.5), (3.4, 1.7), (4.7, -1), (5.2, -4.2), (5.0, -6.4), (3.6, -6.4), (3.5, -4), (2.9, -1.8), (2.4, -3.2), (2.8, -6.4), (1.2, -6.4), (.9, -4.2), (0, -4.0)]; M_(APE + [(-x, y) for x, y in APE[-2:0:-1]], -.66, '#f8ecd0')
TL_ = rot(0, 0, -7); frame_(nm, (17.0, 21.0, -.6), 12.4, 8.6, 1.6, TL_, 1); A_(nm, flatp([(-6.3, -4.4), (6.3, -4.4), (6.3, 4.4), (-6.3, 4.4)], -.3, grad_('#a8885c', '#f0dcb0', 16, 25), (17.0, 21.0, 0), TL_), flatp(burst(9, 1.7, 3.2, 6, 0, 1.3), -.42, '#1c1428', (17.0, 21.0, 0), TL_), rod((15.2, 26.2, -.3), (17.4, 29.0, -.3), .1, GLDL, 3), rod((19.8, 25.6, -.3), (17.4, 29.0, -.3), .1, GLDL, 3)); sparks(nm, 8, (-26, 26), (28, 72), (2, 14), 9) # and this one went through the canvas
nm = seg('ledgeM'); LX = [-13.4 + 26.8 * i / 6 for i in range(7)] # marble in front, a velvet rope along the top
A_(nm, grid([[(x, y, z) for x in (-13.4, 13.4)] for y, z in ((-.4, -1.6), (.9, -1.6), (1.1, -1.1), (4.7, -1.1), (5.0, -1.6), (6.05, -1.6), (6.05, 6.2))], MARBD, 20, (0, .2, -1)), *[box((x, 2.9, -1.12), (3.4, 2.7, .2), _t('#1c4c54', '#4c9c94')) for x in (-10.8, -3.6, 3.6, 10.8)])
def stanch(nm, x, z, y0=0.0, h=4.6, sg=6): A_(nm, lathe([(1.0, 0), (1.0, .3), (.3, .6), (.24, h - .9), (.42, h - .7), (.42, h - .3), (.02, h)], GLD, sg, (x, y0, z), None, 40))
def vrope(nm, p0, p1, sag=1.5, n=6, r=.3): p0, p1 = Vector(p0), Vector(p1); A_(nm, tube([p0, (p0 + p1) / 2 - Vector((0, sag, 0)), p1], [r] * 3, VEL, 5, n, 1, (.02, .1, 1)))
for x in (-6.7, 6.7): stanch(nm, x, 0, 6.0)
for a, b in ((-13.4, -6.7), (-6.7, 6.7), (6.7, 13.4)): pa, pb = Vector((a, 9.9 if abs(a) < 13 else 8.7, 0)), Vector((b, 9.9 if abs(b) < 13 else 8.7, 0)); vrope(nm, pa, pb, 1.6 if a == -6.7 else .3, 6 if a == -6.7 else 3)
nm = seg('lampM') # a picture on a stand, with its own light: one side for each direction
A_(nm, lathe([(1.7, 0), (1.7, .5), (.8, 1.0), (.3, 1.4), (.3, 5.4), (.5, 5.8), (.02, 6)], GLD, 8), box((0, 9.0, 0), (5.0, 6.0, .3), CANVD))
for s in (0, 180):
    m = rot(0, s, 0); P = m @ Vector((0, 9.0, -.12)); frame_(nm, tuple(P), 4.6, 5.6, .85, m, 0); A_(nm, flatp([(-2.4, -2.9), (2.4, -2.9), (2.4, 2.9), (-2.4, 2.9)], -.06, '#2c5cb0' if s else '#c84c3c', P, m), *([flatp(at_(disc_(.62, 8), 1.0, 1.5), -.12, '#ffe08c', P, m), flatp([(-2.4, -2.9), (2.4, -2.9), (2.4, -.6), (.8, .5), (-.6, -.9), (-1.5, -.2), (-2.4, -1.0)], -.14, TRQ, P, m), flatp([(-2.4, -2.9), (2.4, -2.9), (2.4, -2.0), (.2, -1.4), (-2.4, -2.2)], -.2, ORA, P, m)] if s else [flatp([(-.14, -2.8), (.14, -2.8), (.14, .4), (-.14, .4)], -.12, GRN, P, m), *[flatp(petalc(2.3, .66, n=2), -.16 - .04 * i, c, P + m @ Vector((0, -.1, 0)), m @ rot(0, 0, a)) for i, (a, c) in enumerate(((34, ORA), (-34, ORA), (0, LEM)))]]), rod(m @ Vector((0, 12.4, 0)), m @ Vector((0, 13.2, -1.6)), .16, GLDL, 4), rod(m @ Vector((-1.7, 13.2, -1.6)), m @ Vector((1.7, 13.2, -1.6)), .42, GLDL, 6)); A_(nm, box(tuple(m @ Vector((0, 12.86, -1.66))), (3.0, .22, .44), WARM), mt='g')
def rail(x, tilt):
    for q in (1, -1):
        for z in (.2, -8.0, -16.2): y = -z * 6 / 16; stanch('stairs', x * q, z, y, 5.0, 8)
        for z0, z1 in ((.2, -8.0), (-8.0, -16.2)): vrope('stairs', (x * q, -z0 * 6 / 16 + 4.3, z0), (x * q, -z1 * 6 / 16 + 4.3, z1), 1.3, 7, .36)
region_kit.stairs(S, ('#7c1430', '#b83c50'), ('#a87830', '#bc9048'), ('#34485c', '#74909c'), rail)

# ---- far off: the other halls
nm = seg('farcol') # two columns that hold up nothing but a cornice
for x in (-7.5, 7.5): A_(nm, lathe([(3.7, 5), (3.7, 8), (2.9, 9.4), (2.6, 11), (2.1, 80), (2.6, 82), (3.8, 85), (3.8, 87.6), (.02, 87.6)], MARB, 10, (x, 0, 0), None, 30, lambda a, h: 1 - (.07 if int(a / math.tau * 10 + .5) % 2 and 11 < h < 81 else 0)))
A_(nm, box((0, 90.4, 0), (25, 5.6, 7.6), MARBD), box((0, 94, 0), (27, 1.6, 9), GLD), hull([Vector(v) for v in ((-13, 94.8, -4), (13, 94.8, -4), (13, 94.8, 4), (-13, 94.8, 4), (0, 103, -4), (0, 103, 4))], [('#48445c', '#c0b8c8')], 2)); sparks(nm, 7, (-24, 24), (50, 118), (-10, 10), 1)
nm = seg('farpear') # sculpture, large
A_(nm, box((0, 14, 0), (17, 18, 14), DADO), box((0, 24, 0), (19.4, 2.4, 16.4), GLD), lathe([(.02, 25), (9, 26), (14.6, 33), (15.6, 42), (13.0, 52), (8.4, 62), (6.6, 72), (6.4, 80), (4, 86), (.02, 87.6)], lambda p, n: mix(rgb('#144c4c'), rgb('#d8b84c'), .5 + .3 * n[1] - .4 * n[0]), 14, (0, 0, 0), Matrix.Diagonal((.72, 1, .66)), 60), tube([(0, 86, 0), (1.4, 93, 0), (4.6, 98, 0)], [1.4, 1.0, 1.3], GLD, 6, 4)); [A_(nm, acanthus((1.0, 91, 0), (q * 1, .5, 0), (0, .4, -1), 13, 3.6, GLDL if q > 0 else GLD, .5, 5, True)) for q in (1,)]; sparks(nm, 7, (-22, 22), (70, 118), (-10, 10), 2)
nm = seg('farglas') # a glass roof with the light left on
A_(nm, box((0, 30, 0), (21, 52, 15), WALLL), box((0, 57, 0), (24, 3, 18), GLD), box((0, 6, 0), (23, 4, 17), DADO))
for q in (1, -1): A_(nm, _shape(outward([[Vector((q * 11, 58, -8)), Vector((q * 11, 58, 8)), Vector((0, 80, 8)), Vector((0, 80, -8))]], (0, 40, 0)), _t('#1c4c94', '#5c9cd8')))
A_(nm, _shape(outward([[Vector((-11, 58, s * 8)), Vector((11, 58, s * 8)), Vector((0, 80, s * 8))] for s in (1, -1)], (0, 62, 0)), _t('#1c4c94', '#5c9cd8')), *[bar(Vector((q * 11, 58, z)), Vector((0, 80, z)), .8, GLDL) for q in (1, -1) for z in (-8.2, 0, 8.2)], rod((0, 80, -9), (0, 80, 9), .7, GLDL, 5), tube([(0, 80, 0), (0, 92, 0), (0, 104, 0)], [1.8, 1.1, .1], GLD, 7, 3))
for s in (1, -1): A_(nm, *[flatp([(-2.6, -7), (2.6, -7), (2.6, 4), (1.6, 6.4), (0, 7.4), (-1.6, 6.4), (-2.6, 4)], -7.6, '#a8480a', (x * s, y, 0), rot(0, 0 if s > 0 else 180, 0)) for x in (-5, 5) for y in (40, 20)], mt='g')
sparks(nm, 7, (-22, 22), (74, 118), (-10, 10), 3)
nm = seg('farbild') # and one picture that would not fit indoors
frame_(nm, (0, 52, 1), 24, 60, 5, None, 2); A_(nm, moulding(24, 60, [(0, .2, GLDD), (5, .2, GLDD), (5, -2, GLDD)], (0, 52, 2), rot(0, 180, 0)))
for s in (0, 180): m = rot(0, s, 0); A_(nm, flatp([(-12.2, -30.4), (12.2, -30.4), (12.2, 30.4), (-12.2, 30.4)], 0, grad_('#f0905c', '#3c3c9c', 34, 74), (0, 52, 1), m), flatp(soft([(-12.1, -30.3), (-12.1, -8), (-5, 1), (1, -6), (6.4, 3), (12.1, -4), (12.1, -30.3)], 2), -.3, '#5c3c8c', (0, 52, 1), m), flatp(soft([(-12.1, -30.3), (-12.1, -17), (-3, -11), (5, -18), (12.1, -14), (12.1, -30.3)], 2), -.6, '#2c8c84', (0, 52, 1), m), flatp(at_(disc_(3.4, 12), -4 if s else 4, 17), -.3, '#ffdc84', (0, 52, 1), m))
A_(nm, bar((0, 60, 3), (0, 5, 13), 2.2, WODD)); sparks(nm, 7, (-22, 22), (70, 118), (-10, 10), 5)

# ---- behind the arena: the front of the museum, with everything on that they have
nm = seg('museum'); W_ = lambda *sh, mt='m': A_(nm, *sh, mt=mt)
for i in range(5): W_(box((0, 1.4 + 2.8 * i, 4 + 3 * i), (150 - 7 * i, 2.8, 60 - 3 * i), MARB if i % 2 else MARBD))
W_(box((0, 37, 22), (128, 48, 28), WALLL), box((0, 15, 20), (132, 3, 34), GLD))
CXS = [-52.5 + 15 * i for i in range(8)]
for x in CXS: W_(lathe([(4.8, 14), (4.8, 16), (3.9, 17.6), (3.6, 19), (3.1, 53), (3.7, 54.6), (5.0, 57), (5.0, 59), (.02, 59)], MARB, 12, (x, 0, -4), None, 30, lambda a, h: 1 - (.07 if int(a / math.tau * 12 + .5) % 2 and 19 < h < 53 else 0)), *[swirl((x + q * 4.2, 56.2, -8.6), 2.0, 1.4, .7, 1.0, GLDL, rot(0, 0 if q > 0 else 180, 0), 9) for q in (1, -1)])
W_(box((0, 63, 4), (122, 8, 30), MARB), box((0, 67.6, 3), (127, 2, 34), GLD), box((0, 58.9, 3), (124, 1.2, 33), GLD), hull([Vector(v) for v in ((-62, 68.6, -13), (62, 68.6, -13), (62, 68.6, 18), (-62, 68.6, 18), (0, 92, -13), (0, 92, 18))], [('#48445c', '#a8a0b4')], 2)); [W_(bar(Vector((q * 64, 68.8, -13.6)), Vector((0, 93.4, -13.6)), 2.8, GLDL)) for q in (1, -1)]
PALO = soft([(-12.6, -3.6), (-10, 2.0), (-2.4, 5.6), (6, 4.6), (12.2, -.6), (10.4, -4.8), (4.4, -4.4), (1.6, -6.0), (-5.4, -6.2)], 3); W_(cut([at_(PALO, 0, 77.6, 1.1), [(math.cos(t) * 1.9 + 7.6, math.sin(t) * 1.5 + 76.4) for t in [i / 10 * math.tau for i in range(10)]]], 1.6, GLD, None, (0, 0, -14))); W_(*[ball((x * 1.1, 77.6 + y * 1.1, -15), (1.7, 1.5, .8), flatc(c), None, 1) for x, y, c in ((-9.4, -2.2, '#e8202c'), (-7.4, 1.2, '#ff8c1c'), (-3.4, 2.8, '#ffd43c'), (1.0, 3.2, '#28a890'), (5.2, 2.4, '#3c78e0'))]) # five colours over the door, one for each room
# what hangs between the columns: a taste of each room
BX = [-45, -30, -15, 15, 30, 45]; BC = ['#1c4c84', '#f0b01c', '#7c5c48', '#1c2c7c', '#10a4e0', '#7c1430']
for x, c in zip(BX, BC): W_(box((x, 36, -3.0), (9.2, 32, .5), flatc(c)), rod((x - 5.4, 52.6, -3), (x + 5.4, 52.6, -3), .5, GLDL, 6), plate([(x - 4.6, 20), (x, 16.6), (x + 4.6, 20)], .5, flatc(c), None, (0, 0, -3.0)))
q = random.Random(1); W_(*[flatp(disc_(q.uniform(.7, 1.1), 6), -3.5, SUN[int((26 - y) / 26 * 7.9) % 9], (-45 + math.sin(y * 1.7 + k * 2.1) * 3.0, 22 + y, 0)) for y in range(1, 28, 2) for k in (0, 1)])
W_(flatp(petalc(17, 3.6), -3.6, MAG, (-30, 22, 0)), flatp(moonc(3.4, 1.9), -3.6, COB, (-30, 44.4, 0)), flatp(petalc(9, 2.2), -3.75, CRE, (-30, 24, 0)))
W_(*[flatp(O, -3.6 - .1 * i, c, (-15, 36, 0)) for i, (O, c) in enumerate((([(-4, -13), (2, -9), (-1, 2), (-4.2, 0)], '#e0b878'), ([(4.2, -14), (4.2, 2), (-1, 2), (1, -9)], '#8c9464'), ([(-3.6, 1), (3.8, 3), (1, 13), (-3, 11)], '#d8683c'), ([(-.6, -4), (3, -1), (2, 8), (-1.6, 6)], '#a4b0c0'), ([(-3.4, -8), (.6, -5), (-1.4, -1)], '#ece0cc')))])
W_(swirl((15, 43, -3.7), 4.0, 2.2, 1.0, .5, YLW, None, 20), swirl((15, 33.4, -3.7), 4.0, 2.0, 1.0, .5, WHT, rot(0, 180, 0), 18), swirl((15, 25, -3.7), 3.2, 1.9, .9, .5, TEL, None, 16))
W_(flatp(burst(10, 2.9, 4.6, 3), -3.6, RE, (30, 40, 0)), flatp(burst(10, 2.0, 3.4, 5, .5), -3.75, YE, (30, 40, 0)), raster(8.4, 12, 1.5, .6, WH, None, (30, 27, -3.5), lambda x, y: .5 - .5 * y, None, 6))
frame_(nm, (45, 36, -3.4), 5.6, 18, 1.3, None, 1); W_(flatp([(-2.9, -9.1), (2.9, -9.1), (2.9, 9.1), (-2.9, 9.1)], -3.5, '#241828', (45, 36, 0))) # and one that is empty at the moment
W_(box((0, 32, -1), (11, 36, 2), GLD)); W_(flatp([(-4.4, 15), (4.4, 15), (4.4, 42), (3.2, 46), (0, 48.4), (-3.2, 46), (-4.4, 42)], -2.2, '#c8680c'), mt='g'); W_(*[box((x, 30, -2.4), (.7, 32, .5), GLDD) for x in (-2.2, 2.2)])
# wings with tall windows
for q in (1, -1):
    X = q * 84; W_(box((X, 32, 24), (44, 40, 26), WALLL), box((X, 13, 23), (47, 3, 31), GLD), box((X, 53, 23), (48, 3, 32), GLD), box((X, 6, 23), (46, 12, 29), DADO)); W_(*[flatp([(-3.2, -12), (3.2, -12), (3.2, 7), (2.2, 10), (0, 11.6), (-2.2, 10), (-3.2, 7)], 10.8, '#b4540a', (X + d, 32, 0)) for d in (-13.5, -4.5, 4.5, 13.5)], mt='g'); W_(*[box((X + d, 31, 10.6), (.6, 22, .5), GLDD) for d in (-13.5, -4.5, 4.5, 13.5)])
    W_(*[lathe([(.02, 54), (2.6, 54), (2.2, 57), (3.4, 61), (3.6, 64), (2.4, 67), (3.0, 69), (.02, 69)], MARB, 8, (X + d, 0, 12)) for d in (-18, 0, 18)])
    # two brushes as tall as a tower
    d_ = Vector((q * .13, 1, -.02)).normalized(); p0 = Vector((q * 72, 0, -6)); W_(rod(p0, p0 + d_ * 86, 2.0, WOD, 9, 3.6), lathe([(3.9, 0), (4.3, 1.4), (4.0, 2.8), (4.4, 12), (4.9, 13.4), (4.6, 15), (.02, 15)], GLDL, 10, tuple(p0 + d_ * 85), turn_to(d_)), tube([p0 + d_ * 99, p0 + d_ * 108, p0 + d_ * 118, p0 + d_ * 130 + Vector((-q * 2.4, 0, 0))], [4.2, 6.2, 4.4, .1], (_t('#a81428', '#ff6048') if q > 0 else _t('#143c9c', '#58a0f4')), 10, 9, 1, V3))
# the glass dome
W_(lathe([(38, 66), (38, 86), (40, 87), (40, 90), (.02, 90)], lambda p, n: (GLD if p[1] > 86.5 else MARB)(p, n), 20, (0, 0, 28)))
DM = lambda e, a, k=1.0: Vector((math.sin(a) * math.cos(e) * 37 * k, 90 + math.sin(e) * 42 * k, 28 - math.cos(a) * math.cos(e) * 37 * k)); F = {0: [], 1: []}
for i in range(20):
    for j in range(5): a0, a1, e0, e1 = i / 20 * math.tau, (i + 1) / 20 * math.tau, math.radians(17.2 * j), math.radians(17.2 * (j + 1)); F[1 if (i * 7 + j * 3) % 11 == 0 else 0].append([DM(e0, a0), DM(e0, a1), DM(e1, a1), DM(e1, a0)])
W_(surf(outward(F[0], (0, 90, 28)), lambda p, n: mix(rgb('#1c3c8c'), rgb('#7cb8e8'), .4 + .3 * n[1] - .35 * n[0]), 20)); W_(surf(outward(F[1], (0, 90, 28)), '#c8780c', 20), mt='g')
W_(*[tube([DM(math.radians(86 * j / 6), i / 20 * math.tau, 1.01) for j in range(7)], [.6] * 3, GLDL, 4, 6, 1, (0, 1, .01)) for i in range(0, 20, 2)], *[ring(37 * math.cos(math.radians(e)) * 1.01, .6, GLD, (0, 90 + 42 * math.sin(math.radians(e)), 28), None, 20, 4) for e in (17.2, 34.4, 51.6)])
W_(lathe([(7, 130), (7, 132), (5, 133), (5, 143), (7, 144), (4.6, 150), (.8, 154), (.02, 164)], GLD, 10, (0, 0, 28))); W_(*[box((math.sin(a) * 4.9, 138, 28 - math.cos(a) * 4.9), (1.9, 7, .5), WARM, rot(0, -math.degrees(a), 0)) for a in [i / 10 * math.tau + .314 for i in range(10)]], mt='g'); sparks(nm, 40, (-105, 105), (72, 168), (-20, 40), 11)

# ---- the gate: a picture nobody needs a ladder for. The dish is still there
g = Asset('MuseumGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); G = lambda sg, *sh, mt='m': [G(sg, *s, mt=mt) if isinstance(s, (list, tuple)) else g.add(sg, s, mt) for s in sh]
G('frame', gilded(26.4, 30.6, 5.4, (0, 15.3, 1.4), None, .9, True, False)); G('frame', box((0, 34.4, .6), (37, 7.4, 3.4), GLDD, None, .4)) # the sockets sit on its upper rail
G('frame', box((0, 30.4, 1.3), (26.6, 1.2, .8), GLDD))
for y in (31.2, 37.6): G('frame', bar((-18, y, -1.4), (18, y, -1.4), .8, GLDL))
G('frame', shell((0, 41.0, -1.2), (0, 1, 0), (0, 0, -1), 13.5, GLDL, 11, 100), ball((0, 41.4, -4.2), 2.6, GLDL, None, 2))
for q in (1, -1):
    G('frame', swirl((q * 15.4, 43.4, -.6), 4.6, 1.8, 1.4, 2.0, GLD, rot(0, 0 if q > 0 else 180, 0) @ rot(0, 0, 200), 18), acanthus((q * 10.4, 39.6, -1.6), (q * .5, 1, 0), (0, 0, -1), 8.4, 2.4, GLD, .6, 6, True), acanthus((q * 18.6, 38.6, -1.6), (q * 1, .3, 0), (0, .2, -1), 9.4, 2.4, GLDL, .6, 6, True))
    X = q * 27.4; G('frame', box((X, 1.6, 1), (10.4, 3.2, 10.4), MARBD), box((X, 3.7, 1), (9.4, 1.2, 9.4), GLD), lathe([(4.2, 4.2), (4.2, 5.4), (3.6, 6.4), (3.4, 8), (3.0, 38), (3.4, 39.2), (4.8, 41.6), (4.8, 43.6), (.02, 43.6)], MARB, 14, (X, 0, 1), None, 30, lambda a, h: 1 - (.07 if int(a / math.tau * 14 + .5) % 2 and 8 < h < 38 else 0)), *[swirl((X + s * 4.0, 41.0, -3.2), 1.9, 1.5, .7, .9, GLDL, rot(0, 0 if s > 0 else 180, 0), 10) for s in (1, -1)])
    G('frame', lathe([(.02, 43.6), (3.4, 43.6), (3.6, 44.6), (1.4, 46), (1.0, 48), (3.2, 50), (4.4, 53), (4.6, 55), (4.0, 55.2), (3.6, 53.6), (.02, 52.6)], GLD, 14, (X, 0, 1), None, 40)); G('frame', *[tube([(X + math.sin(i * 2.1) * 1.8, 53, 1 + math.cos(i * 2.1) * 1.6), (X + math.sin(i * 2.1) * 2.4, 56.4, 1 + math.cos(i * 2.1) * 2), (X + math.sin(i * 2.1) * 1.2, 59 + i % 2 * 1.6, 1)], [1.5, 1.2, .06], '#e88a14' if i % 2 else '#d0700c', 6, 5, 1, V3) for i in range(5)], mt='g') # bowls of fire
    # the guards: marble, awake, and one of them has lost his nose
    P0 = Vector((q * 38.4, 0, -3)); T_ = rot(0, q * 14, 0); PW = lambda x, y, z: tuple(P0 + T_ @ Vector((x, y, z))); G('frame', box(PW(0, 2.2, 0), (11.4, 4.4, 12.4), MARBD, T_, .3), box(PW(0, 4.7, 0), (12.2, .8, 13.2), GLD, T_))
    pug = blob([ball(PW(0, 9.0, 2.2), (4.2, 4.4, 4.0), MARB, T_, 3), ball(PW(0, 11.6, -.6), (3.7, 4.2, 3.0), MARB, T_, 3), ball(PW(2.6, 7.2, 1.4), (2.0, 2.5, 3.0), MARB, T_, 2), ball(PW(-2.6, 7.2, 1.4), (2.0, 2.5, 3.0), MARB, T_, 2), ball(PW(0, 16.8, -1.6), (4.0, 3.5, 3.3), MARB, T_, 3), ball(PW(0, 15.4, -4.2), (2.7, 1.9, 1.5), MARBD, T_, 2)] + [tube([PW(s * 1.9, 11.4, -2.4), PW(s * 2.0, 8.0, -3.0), PW(s * 2.0, 5.4, -3.6)], [1.4, 1.2, 1.3], MARB, 9, 4, 1, V3) for s in (1, -1)], .46, 1500, 3, .3); G('frame', pug)
    for s in (1, -1): G('frame', hull([Vector(PW(s * 1.7, 20.3, -2.6)), Vector(PW(s * 4.3, 19.6, -1.6)), Vector(PW(s * 5.0, 15.6, -3.6)), Vector(PW(s * 3.6, 15.9, -4.6)), Vector(PW(s * 2.6, 19.8, -.4)), Vector(PW(s * 4.6, 17.4, -1.0))], [('#34304c', '#74708c')], 1), ball(PW(s * 1.75, 17.4, -4.5), (.95, 1.0, .5), INKB, T_, 2), ball(PW(s * 1.75 + .25, 17.8, -4.95), .26, '#ffffff', None, 1)); G('frame', tube([PW(s * .2, 15.7, -5.6), PW(s * 1.3, 14.7, -5.6), PW(s * 2.4, 15.0, -4.9)], [.16, .2, .14], INKB, 4, 4))
    G('frame', *[tube([PW(-1.8 + .3 * k, 19.0 - .75 * k, -4.0 - .3 * k), PW(0, 18.7 - .7 * k, -4.9 - .2 * k), PW(1.8 - .3 * k, 19.0 - .75 * k, -4.0 - .3 * k)], [.2, .34, .2], MARBD, 5, 4) for k in (0, 1)]); G('frame', ball(PW(0, 16.3, -5.4), (.8, .55, .5), INKB, T_, 2) if q > 0 else hull([Vector(PW(*v)) for v in ((-.7, 16.0, -5.5), (.6, 16.0, -5.6), (.4, 16.7, -5.5), (-.5, 16.6, -5.4), (0, 16.3, -5.2))], PAL_, 1)); G('frame', swirl(PW(0, 11.0, 6.4), 1.8, 1.5, .8, 1.0, MARB, T_ @ rot(0, 90, 0), 10))
    for a, b in ((22.6, 14.6),): 
        for x in (a, b): G('frame', lathe([(1.2, 0), (1.2, .4), (.36, .8), (.3, 5.0), (.5, 5.2), (.5, 5.7), (.02, 6)], GLD, 8, (q * x, 0, -7.6), None, 40))
        G('frame', tube([(q * a, 5.2, -7.6), (q * (a + b) / 2, 3.4, -7.6), (q * b, 5.2, -7.6)], [.36] * 3, VEL, 6, 7, 1, (.02, .1, 1)))
    # the doors: half a table, half a dish, and half of somebody who isn't there
    sg = 'doorR' if q > 0 else 'doorL'; XC = q * 6.55; clip = lambda O: [(max(.08, x), y) for x, y in O]; D = lambda O, z, c, sg=sg, q=q: G(sg, flatp([(q * x, y) for x, y in O], z, c)); G(sg, box((XC, 15, 1.2), (12.8, 29.6, .8), WODD))
    D([(.08, .4), (12.9, .4), (12.9, 29.6), (.08, 29.6)], .7, lambda p, n: mix(rgb('#1c1420'), rgb('#7c5030'), math.exp(-((p[0] + 6) ** 2 + (p[1] - 22) ** 2) / 90)))
    D([(.08, .4), (12.9, .4), (12.9, 8.6), (.08, 9.0)], .55, grad_('#4c1030', '#b03458', 1, 9)); [D([(x, .4), (x + .9, .4), (x + .6, 7.6), (x + .3, 7.6)], .48, '#6c1c40') for x in (1.6, 5.2, 8.6, 11.4)]
    G(sg, lathe([(.02, 0), (6.4, 0), (8.6, .3), (9.6, .9), (9.8, .7), (8.6, -.2), (6.4, -.6), (.02, -.6)], MARB, 26, (0, 9.6, .4), rot(-82, 0, 0), 40)) if False else D([(.08, 7.2)] + [(math.sin(t) * 10.4, 9.8 - math.cos(t) * 2.6) for t in [math.pi * i / 10 for i in range(11)]][1:-1] + [(.08, 12.4)], .4, lambda p, n: mix(rgb('#74708c'), rgb('#f0e4d8'), smooth(8, -4, p[0]))); D([(.08, 8.2)] + [(math.sin(t) * 8.2, 9.9 - math.cos(t) * 1.7) for t in [math.pi * i / 10 for i in range(11)]][1:-1] + [(.08, 11.6)], .32, '#a49cb0')
    HOLE = [(.08, 9.6), (2.4, 9.8), (3.0, 12.0), (5.6, 10.4), (6.0, 11.0), (3.2, 13.4), (6.6, 12.6), (6.8, 13.3), (3.3, 14.8), (3.0, 16.4), (5.4, 17.0), (7.4, 16.6), (9.8, 18.6), (11.2, 21.6), (10.8, 24.8), (9.4, 27.2), (9.2, 23.8), (8.2, 22.6), (7.6, 24.2), (7.8, 26.2), (6.2, 24.2), (6.0, 21.4), (6.8, 19.4), (5.4, 18.8), (2.6, 18.4), (1.9, 20.2), (2.6, 24.4), (4.0, 28.2), (1.7, 24.6), (.9, 21.4), (.08, 21.8)]; D(HOLE, .22, '#f4e4c0'); D([(x * .97 + .02, 9.6 + (y - 9.6) * .975 + .2) for x, y in HOLE], .14, CANV if False else '#e4cda0')
    G(sg, *[box((q * x, 15, .9), (1.0, 29.8, 1.5), GLD, None, .15) for x in (12.5,)], *[box((XC, y, .9), (12.9, 1.0, 1.5), GLD, None, .15) for y in (.7, 29.4)], ring(.9, .24, GLDL, (q * 1.7, 4.6, .1), rot(90, 0, 0), 10, 4))
    if q > 0: G(sg, flatp([(q * x, y) for x, y in soft([(8.4, 8.4), (10.2, 8.0), (12.0, 8.8), (12.0, 10.6), (10.4, 11.6), (8.6, 10.6)], 2)], .1, lambda p, n: mix(rgb('#c08408'), rgb('#ffec60'), smooth(12, 8.6, p[0]))))
    else: G(sg, *[flatp(disc_(.95, 9), .1 - .02 * i, c, (-8.8 - dx, 8.8 + dy, 0)) for i, (dx, dy, c) in enumerate(((0, 0, '#5c2c8c'), (1.5, .2, '#7c48b4'), (.7, 1.3, '#8c5cc4'), (2.2, 1.5, '#5c2c8c'), (1.4, 2.6, '#7c48b4'), (2.6, -.6, '#8c5cc4'), (.9, -1.3, '#5c2c8c')))])
region_kit.sockets(g, GLDD)
resize(S, [n for n in S.segs if n.endswith('L')], 1.35, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
B1 = (0, 24, -.8); region_kit.finish(S, g, [(['poplT', 'paraT', 'bushL', 'flowL', 'potsL', 'pondB', 'treeB', 'leafT', 'mobiT', 'petaL', 'moonL'], 2, B1, 8), (['pebbL', 'snipL', 'snipB', 'archB', 'hausT', 'flasT', 'jugsL', 'fruiL', 'shardL', 'tablB', 'bergB'], 2, B1, 8), (['windT', 'gustT', 'gresL', 'poppL', 'curlL', 'sheaL', 'fielB', 'whirB', 'bangT', 'talkT'], 2, B1, 8), (['puffL', 'oopsL', 'sodaL', 'bombL', 'rockB', 'cityB', 'lampM', 'ledgeM', 'stairs'], 2, B1, 8), (['cliffV', 'cliffO', 'farcol', 'farpear', 'farglas', 'farbild'], 4, (0, 40, -1.0), 34), (['museum'], 4, (0, 60, -1.2), 66)], 'museum', (.05, .10, .30), sys.argv)
