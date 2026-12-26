"""The souls of Eavesdrop. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_eaves.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from eaves_kit import *
from eaves_kit import _t, _shape
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh
def bird(at, k, a, col, fork=0.0, up=.5): # flies along a circle round the middle; a = its place on it
    f = Vector((-math.sin(a), .05, math.cos(a))); c = Vector(at); s = f.cross(UP).normalized(); o = [tube([c - f * 1.5 * k, c, c + f * .9 * k, c + f * 1.7 * k], [.12 * k, .42 * k, .36 * k, .03], col, 5, 4)]; F = []
    for q in (1, -1):
        A_, B_, C_, D_ = c + f * .7 * k, c + s * q * 1.7 * k + UP * up * k + f * .5 * k, c + s * q * 3.2 * k + UP * up * .7 * k - f * 1.0 * k, c - f * .5 * k; F += [[A_, B_, D_], [B_, C_, D_]]
        if fork: F.append([c - f * 1.2 * k + s * q * .1 * k, c - f * 2.9 * k + s * q * .8 * k, c - f * 1.7 * k])
    return o + [_shape([facing(x, UP) for x in F] + [facing([v - UP * .06 for v in x], -UP) for x in F], col)]

# ---- the five creatures: somebody's attic at the top of the town, still up at this hour, and the nine windows opposite
s = Asset('SoulAttic')
PR = [(.02, -4.2), (2.5, -4.2), (2.75, -3.9), (2.6, -.2), (3.9, -.65), (4.0, -.45), (2.95, 1.0), (2.05, 2.5), (1.3, 3.9), (.6, 5.3), (.02, 6.1)]
def crook(sh):
    for v in sh.bm.verts: q = Vector(R(v.co)); k = smooth(-.6, 6.1, q.y); v.co = B((q.x + 1.9 * k * k, q.y - .5 * k * k, q.z))
    return sh
HS = crook(fine(lathe(PR, W, 18)))
def house(p, n, i):
    if p[1] < -.75 or (p[1] < -.3 and n[1] < -.3): return mix(rgb('#b07858'), rgb('#ffe4b8'), .55 + .3 * n[1] - .25 * n[2])
    k = (p[1] + .6) / .82; return mix(rgb('#8c2c1c'), rgb('#ff9858'), .3 + .42 * (k % 1 < .5) + .25 * n[1] - .12 * n[2])
shatter(s, HS.bm, 16, 4, house, '#ffe0b0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -1.2, 0), (1.9, 2.3, 1.9), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
put(s, 'd1', window((0, -3.5, -2.95), 2.1, 2.7, None, 'arch', WIN, CRM, .3, .3, 1, True)) # the window it is all about
for q in (1, -1): # shutters
    m = rot(0, q * 34, 0); A0 = Vector((q * 1.35, -2.2, -3.0)); s.add('d1', box(tuple(A0 + m @ Vector((q * .7, -.1, 0))), (1.3, 2.7, .24), VERD, m, .05)); [s.add('d1', box(tuple(A0 + m @ Vector((q * .7, y, -.16))), (.95, .26, .1), VERDD, m)) for y in (-1.0, -.5, 0, .5, 1.0)]
adds(s, 'd1', stack((-2.6, .4, .9), 1.35, 4.6, 1.35, None, 1, BRICKS, PLASO, 3, 10, 1.3, .5)); s.add('d1', smoke((-2.6, 6.1, .9), 5.2, 1.15, (-.6, 0, .2), 5, 360))
s.add('d1', box((0, -4.7, -.6), (6.4, .5, 6.0), WDE, None, .12)); [s.add('d1', ball((x, -3.95, -3.2), (.42, .4, .4), (ROSE_, LEAF, ROSE_, LEAF, ROSE_)[i], None, 1)) for i, x in enumerate((-1.0, -.5, 0, .5, 1.0))]; s.add('d1', box((0, -4.25, -3.25), (2.9, .5, .7), TERRA, None, .08))
RC_ = [(SLATES, 'g'), (CLAYS, 'c'), (COPPERS, 'g'), (SLATES, 'c'), (CLAYS, 'g'), (COPPERS, 'c'), (SLATES, 'g'), (CLAYS, 'c'), (SLATES, 'g')]
for i in range(9): # nine neighbours
    a = math.radians(-116 + 29 * i); c = Vector((math.sin(a) * 8.0, -math.cos(a) * 5.6 - 2.4, 1.4 - 2.2 * math.cos(a))); w_, h_ = 2.3, 2.6 + .5 * (i % 3 == 1); cols, kd = RC_[i]; wl = (PLAST, PLASR, PLASO)[i % 3]; nm = f'f{i + 1}'
    s.add('d1', box(tuple(c + Vector((0, h_ / 2, 0))), (w_, h_, 2.0), wl)); m0 = I3
    if kd == 'c': adds(s, 'd1', spire(tuple(c + Vector((0, h_ - .05, 0))), 1.85, 3.3, cols, 8, 4, (.5 * (-1) ** i, 0), i, 'round', .14, sides=4, m=rot(0, 45, 0)))
    else:
        for q in (1, -1): adds(s, 'd1', tiles(lambda u, v, q=q: tuple(c + Vector((q * (.04 + 1.5 * v), h_ + 2.1 - 2.35 * v, -1.3 + 2.6 * u))), 4, 4, cols, tuple(c), i + q, .14, 'flat', False, True))
        [s.add('d1', bar(c + Vector((0, h_ + 2.14, z)), c + Vector((q * 1.56, h_ - .2, z)), .32, cols[0], .3)) for q in (1, -1) for z in (-1.3, 1.3)]
        s.add('d1', _shape(outward([[c + Vector((0, h_ + 1.98, z)), c + Vector((1.15, h_ - .05, z)), c + Vector((-1.15, h_ - .05, z))] for z in (-1.0, 1.0)], tuple(c)), wl))
    F_ = window(tuple(c + Vector((0, .75, -1.02))), 1.05, 1.5, None, ('arch', 'rect', 'round')[i % 3], W, CRM, .16, .2, 1, False, 6); s.seg(nm, tuple(c + Vector((0, 1.5, -1.1)))); s.add(nm, F_[0][0], 'g'); s.add('d1', F_[1][0])
for i in range(3): a = i / 3 * math.tau; adds(s, 'd2', bird((math.cos(a) * 8.6, 5.4 + 1.2 * i, math.sin(a) * 8.6), .95, a, _t('#1c2458', '#6c80d8'), 1.0)) # swallows
resize(s, list(s.segs), .74, (0, 0, 0), (0, .8, 0))

# ---- The Rookery: the only empty flat in the quarter, and it is about to hatch
t = Asset('SoulNest'); EG = lathe([(.02, -4.4), (1.7, -4.1), (3.0, -3.1), (3.75, -1.5), (3.85, .1), (3.4, 1.9), (2.55, 3.4), (1.5, 4.5), (.6, 5.05), (.02, 5.15)], W, 20)
SPK = [Vector((q_.gauss(0, 1), q_.gauss(0, 1), q_.gauss(0, 1))).normalized() for q_ in [random.Random(8)] for _ in range(46)]
def shell_(p, n, i): d = max(Vector(p).normalized().dot(x) for x in SPK); return mix(mix(rgb('#1c7884'), rgb('#90ecd8'), .5 + .36 * n[1] - .2 * n[2]), rgb('#1c6084'), .75 * smooth(.975, .995, d))
shatter(t, fine(EG).bm, 17, 6, shell_, '#f0fff0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, -.2, 0), (2.3, 2.7, 2.3), W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
EP = lambda a, y: (lambda r: (Vector((math.sin(a) * r, y, -math.cos(a) * r))))(lerp_list([3.75, 3.85, 3.4, 2.55, 1.5], max(0, min(1, (y + 1.5) / 6.0))))
for i, (a, y, k) in enumerate(((-42, -.4, 1.0), (0, -.7, 1.1), (42, -.4, 1.0), (-60, 1.5, .9), (-21, 1.35, 1.0), (21, 1.35, 1.0), (60, 1.5, .9), (-15, 3.25, .8), (15, 3.25, .8))): # nine windows; the tenant has not decided on curtains
    m = rot(0, -a, 0) @ rot(-(6 + 11 * max(0, y)), 0, 0); p = EP(math.radians(a), y) + m @ Vector((0, 0, -.32)); F_ = window(tuple(p), 1.05 * k, 1.5 * k, m, 'arch', W, CRM, .17, .22, 1, False, 6); nm = f'f{i + 1}'; t.seg(nm, tuple(p + m @ Vector((0, .7, 0)))); t.add(nm, F_[0][0], 'g'); t.add('d1', F_[1][0])
qn = random.Random(12); TWG = [_t('#5c3424', '#c08c5c'), _t('#40242c', '#8c5c48'), _t('#7c4c2c', '#dca870')]
t.add('d1', lathe([(.02, -5.4), (3.0, -5.3), (4.7, -4.3), (5.3, -3.0), (4.6, -2.6), (3.9, -3.1), (2.6, -4.2), (.02, -4.6)], TWG[1], 18))
for i in range(84):
    a = qn.uniform(0, math.tau); v = qn.random(); r = 4.9 + .55 * math.sin(v * math.pi) - (1.3 * (.35 - v) if v < .35 else 0); y = -5.0 + 2.5 * v + qn.uniform(-.2, .2); L = qn.uniform(1.8, 3.4); tg = Vector((math.cos(a), qn.uniform(-.24, .3), math.sin(a))); c = Vector((math.sin(a) * -r, y, math.cos(a) * r)); c.x, c.z = -math.sin(a) * r, math.cos(a) * r; tg = Vector((math.cos(a), tg.y, math.sin(a))); t.add('d1', strut(c - tg * L / 2, c + tg * L / 2, qn.uniform(.2, .34), TWG[i % 3]))
# what it has brought home over the years
adds(t, 'd1', aerial((4.6, -3.4, -1.2), 4.4, rot(0, 70, -14), .62, 4, ZINCL, .1)); adds(t, 'd1', pot((-4.5, -3.3, -1.9), 2.3, .72, TERRA, 10, rot(-14, 0, 20)))
KM = rot(0, 0, -62); KP = lambda x, y, z=0: tuple(Vector((1.9, -3.7, -5.5)) + KM @ Vector((x, y, z))); t.add('d1', ring(.62, .17, BRS, KP(0, 1.5), KM @ rot(90, 0, 0), 14, 5), 'c'); t.add('d1', rod(KP(0, .95), KP(0, -1.5), .17, BRS, 7), 'c'); [t.add('d1', box(KP(.36, y), (.6, .26, .2), BRS, KM), 'c') for y in (-1.3, -.85)] # somebody's front door key
BKS = [_t('#242c60', '#7894e0'), _t('#382c6c', '#9880d4'), _t('#1c3c64', '#60a0cc')]
def blade_(p0, p1, w, seed): # a feather that is a roof
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); nz = -(Vector(V3) - d * d.dot(Vector(V3))).normalized(); sd = d.cross(nz).normalized(); L = (p1 - p0).length; wd = lambda v: w * (.6 + .5 * math.sin(min(1, v * 1.25) * math.pi * .62)) * (1 if v < .7 else max(.02, 1 - ((v - .7) / .3) ** 1.8)); C = lambda v: p0 + d * L * v
    for q in (1, -1): adds(t, 'd1', courses(lambda u, v, q=q: C(v) + nz * wd(v) * .55 * (1 - u) + sd * q * wd(v) * u, 6, [BKS[seed % 3], BKS[(seed + 1) % 3]], tuple(C(.5) - nz * 6), .18, 1, seed))
    t.add('d1', _shape([facing([C(a) + sd * wd(a), C(a) - sd * wd(a), C(b) - sd * wd(b), C(b) + sd * wd(b)], -nz) for a, b in ((0, .35), (.35, .7), (.7, .98))], BKS[0])); t.add('d1', tube([C(.03) + nz * wd(.03) * .6, C(.8) + nz * wd(.8) * .6], [w * .12, w * .07], TERRA, 4, 1, 1, tuple(sd)))
for q in (1, -1):
    for i, (a, L) in enumerate(((18, 8.6), (36, 9.2), (55, 9.2), (75, 8.4), (96, 7.2))): d = Vector((q * math.sin(math.radians(a)), math.cos(math.radians(a)), 0)); p = Vector((q * 2.6, -2.6, 3.4 + .22 * (i % 2))); blade_(p + d * 1.4, p + d * (L + 1.6), 1.15, i)
for i in range(3): a = i / 3 * math.tau + .6; adds(t, 'd2', bird((math.cos(a) * 9.6, 5.6 + .9 * i, math.sin(a) * 9.6), .8, a, _t('#14142c', '#545490')))
resize(t, list(t.segs), .8, (0, 0, 0), (0, .3, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_eaves.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_eaves_back.png', (4, 14, 44), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
