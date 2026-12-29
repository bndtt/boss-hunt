"""Ragnarok's scenery and its boss gate: the field of the last battle, rune stones, ships run aground, shards of the bridge to the sky, burning roots; to both sides the chain that held the wolf, as long as the road, and at the end the world tree, half of it on fire.
sh tools/blender.sh scenery_ragna.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from ragna_kit import *
from ragna_kit import _t, _shape
from sculpt import loft
import region_kit
fresh()
S = Asset('RagnaScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, *things, mt='m', a=S):
    for t in things:
        if isinstance(t, (list, tuple)): A_(nm, *t, mt=mt, a=a)
        else: a.add(nm, t, mt)
G_ = lambda nm, *t: A_(nm, *t, mt='g'); HALF = rot(0, 180, 0)
def snowy(lo, hi, at=.5):
    base = _t(lo, hi); return lambda p, n: SNOW(p, n) if n[1] > at else base(p, n)
RS, RSD, RSL = snowy('#2c3c4c', '#5c7484'), snowy('#1c2838', '#40566a'), snowy('#40566a', '#88a4b4')
CRIM, CRIMD, TEAL, TEALD, OCH = _t('#7c1c28', '#d8483c'), _t('#501420', '#9c2c30'), _t('#145464', '#48a4a4'), _t('#0c3444', '#2c6c74'), _t('#9c6418', '#f0b854')
INDI = _t('#1c2460', '#4c5cb0')
ASH, CHAR, CHARL = _t('#38343c', '#746c70'), _t('#18141c', '#443c44'), _t('#2c242c', '#645458')
AURC = ['#0c4440', '#14906c', '#18a47c', '#187890', '#3c3c90', '#143c50', '#0c3840']
def aurora(P, y0, h, step=3.4, seed=1, amp=5.0, cols=AURC, thin=1.0):
    """A curtain of light along a line of points, seen from both sides: ray beside ray, each fading out upwards."""
    L = catmull([Vector(p) for p in P], 60); D = [0]; rnd = random.Random(seed)
    for a, b in zip(L, L[1:]): D.append(D[-1] + (b - a).length)
    n = int(D[-1] / step); C = [rgb(c) for c in cols]; F = []; bm = bmesh.new(); kl = bm.verts.layers.float.new('k'); fl = bm.faces.layers.int.new('c')
    def at(s): i = min(max(k for k in range(61) if D[k] <= s + 1e-6), 59); return L[i].lerp(L[i + 1], (s - D[i]) / (D[i + 1] - D[i]))
    for i in range(n):
        u = i / n; a, b = at(D[-1] * u), at(D[-1] * (i + thin) / n); low = y0 + amp * math.sin(i * .37 + seed) + rnd.uniform(-1.5, 1.5); edge = min(1, 4.2 * u, 4.2 * (1 - u)) ** .5; top = h * edge * (.62 + .38 * math.sin(i * .9 + seed * 2) * math.cos(i * .31) + rnd.uniform(-.1, .1)); V = [(0, 0), (.08, .16), (.24, .36), (.5, .6), (.76, .82), (1.0, 1.0)]
        for s in (1, -1):
            R_ = []
            for yy, k in V:
                q = [bm.verts.new(B(p + UP * (low + top * yy) + (b - a).normalized().cross(UP) * (.05 * s))) for p in (a.lerp(b, yy ** 2 * .24), b.lerp(a, yy ** 2 * .24))]
                for v in q: v[kl] = k
                R_.append(q)
            for x, y in zip(R_, R_[1:]): bm.faces.new((x[0], x[1], y[1], y[0]) if s > 0 else (x[1], x[0], y[0], y[1]))
    bm.normal_update()
    def col(p, n_, k): x = k * (len(C) - 1); i = min(int(x), len(C) - 2); return mix(C[i], C[i + 1], x - i)
    sh = Shape(bm, lambda p, n_: C[1], 1); sh.pal = [col]; return sh
def bits(n, x, y, z, r, seed, col): # snow or sparks in the air
    q = random.Random(seed); F = []
    for _ in range(n): c = Vector((q.uniform(*x), q.uniform(*y), q.uniform(*z))); k = r * q.uniform(.7, 1.3); T = [c + Vector((k * math.sin(a), k * h, k * math.cos(a))) for a, h in ((0, -.6), (2.1, -.5), (4.2, -.7), (.6, 1.3))]; F += outward([[T[0], T[1], T[2]], [T[0], T[1], T[3]], [T[1], T[2], T[3]], [T[2], T[0], T[3]]], c)
    return _shape(F, col)
def spear_(p, d, L, k=1.0, sh=WOOD, bl=STEEL):
    p, d = Vector(p), Vector(d).normalized(); m = turn_to(d); q = p + d * L; return [tube([p, q], [.2 * k, .17 * k], sh, 5, 1, 1, (.1, 0, 1)), lathe([(.27 * k, -.8 * k), (.3 * k, 0), (.02, .1)], GOLDD, 5, tuple(q), m), plate([(0, 0), (.62 * k, .9 * k), (.44 * k, 2 * k), (0, 4.2 * k), (-.44 * k, 2 * k), (-.62 * k, .9 * k)], .44 * k, bl, m, tuple(q), .6, 20, (0, 1.4 * k))]
def banner(at, m, w, h, col, seed=1, mark=None): # torn, seen from both sides
    at = Vector(at); q = random.Random(seed); n = 6; F = []; W = lambda x, y: at + m @ Vector((x, y, .5 * math.sin(x * 1.1 + y * .8) * min(1, -y / h * 1.6)))
    for i in range(n):
        x0, x1 = w * i / n, w * (i + 1) / n; e0, e1 = [h * q.uniform(.62, 1.05) for _ in range(2)]; ys = (0, .35, .7)
        P = [[W(x0, -h * a), W(x1, -h * a), W(x1, -h * b), W(x0, -h * b)] for a, b in zip(ys, ys[1:])] + [[W(x0, -h * .7), W(x1, -h * .7), W((x0 + x1) / 2, -max(e0, h * .74) - h * .1 * (i % 2))]]
        for f in P: F += [facing(f, m @ Vector((0, 0, -1))), facing([v + m @ Vector((0, 0, .08)) for v in f], m @ Vector((0, 0, 1)))]
    E = []; b = w * .075
    for (x0, x1), Y in (((0, b), (0, .35, .7)), ((w - b, w), (0, .35, .7))): E += [[(x0, -h * p), (x1, -h * p), (x1, -h * q_), (x0, -h * q_)] for p, q_ in zip(Y, Y[1:])]
    E += [[(w * i / n, -b * .4), (w * (i + 1) / n, -b * .4), (w * (i + 1) / n, -b * 1.5), (w * i / n, -b * 1.5)] for i in range(n)]
    o = [_shape(F, col), _shape([facing([W(*v) + m @ Vector((0, 0, z)) for v in f], m @ Vector((0, 0, z))) for f in E for z in (-.06, .14)], OCH)]
    if mark is not None: o += [rune(mark, lambda x, y, s=s: W(w * .5 + x, -h * .4 + y) + m @ Vector((0, 0, .14 * s)), w * .28, .13, .12, OCH, m @ Vector((0, 0, s))) for s in (-1, 1)]
    return o
def stone(at, w, h, d, seed, lean=(0, 0), col=RS, n=5): # a standing stone with a broken top
    at = Vector(at); q = random.Random(seed); m = rot(lean[0], q.uniform(0, 40) - 20, lean[1]); R_ = []
    for y, k in ((-.6, 1.08), (h * .3, 1.0), (h * .72, .84), (h * .93, .6)): R_.append([at + m @ Vector((math.cos(a) * w / 2 * k * q.uniform(.9, 1.1), y + (q.uniform(-.06, .06) * h if y > h * .8 else 0), math.sin(a) * d / 2 * k * q.uniform(.9, 1.1))) for a in [math.radians(a) for a in (-128, -90, -52, 20, 90, 160)]])
    return loft(R_, col, 14), (lambda x, y, z=0: at + m @ Vector((x, y, -d / 2 * .92 + z))), m
def bone_(p0, p1, r, col=BONE, bend=(0, 0, 0), n=5): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, r * .1], col, 6, n, 1, (.1, 0, 1))
def drift(P, col=SNOW): return [ball((x, -.1, z), (w, h, d), col, None, 1 if w < 2 else 2) for x, z, w, h, d in P]
def dhead(at, m, k, col=WOODD, eye=EMBL, seed=1): # the carved head on a ship's prow, looking along m's -z
    f = lambda s: moved(s, m, at, k); R_ = [[(0, .5, -2.6), (.26, .44, -2.55), (.34, .1, -2.5), (0, .02, -2.4)], [(0, .72, -1.9), (.36, .62, -1.8), (.42, .1, -1.8), (0, 0, -1.8)], [(0, .9, -.8), (.52, .8, -.7), (.62, .1, -.7), (0, -.05, -.7)], [(0, 1.1, .3), (.5, .9, .3), (.6, 0, .4), (0, -.3, .4)], [(0, .7, 1.2), (.34, .5, 1.2), (.4, -.3, 1.0), (0, -.6, .9)]]
    o = [f(carved(R_, [col], None, 24)), f(carved([[(0, -.2, -2.2), (.22, -.2, -2.1), (.16, -.42, -2.0), (0, -.46, -1.9)], [(0, -.3, -.6), (.46, -.25, -.5), (.4, -.62, -.4), (0, -.7, -.3)], [(0, -.2, .6), (.3, -.2, .7), (.2, -.6, .7), (0, -.7, .7)]], [col], None, 24))]
    for q in (1, -1): o += [f(tube([(q * .3, .95, -.7), (q * .66, 1.3, .2), (q * .5, 1.9, 1.1)], [.16, .2, .02], GOLDD, 5, 4)), f(spike((q * .3, .08, -2.1), (0, -1, 0), .5, .1, BONE, 4)), f(spike((q * .36, .06, -1.4), (0, -1, 0), .4, .1, BONE, 4))]
    return o, [f(ball((q * .5, .62, -.95), (.12, .15, .2), eye, None, 1)) for q in (1, -1)]
def brazier(nm, at, k=1.0, cold=True, legs=3):
    x, y, z = at; A_(nm, lathe([(.02, 2.2 * k), (.9 * k, 2.3 * k), (1.5 * k, 3.2 * k), (1.65 * k, 3.2 * k), (1.65 * k, 3.45 * k), (1.35 * k, 3.45 * k), (.02, 3.0 * k)], IRON, 9, (x, y, z), None, 30), [rod((x + math.cos(a) * .7 * k, y + 2.5 * k, z + math.sin(a) * .7 * k), (x + math.cos(a) * 1.5 * k, y, z + math.sin(a) * 1.5 * k), .17 * k, IROND, 4) for a in [i / legs * math.tau + .5 for i in range(legs)]]); G_(nm, blaze((x, y + 3.1 * k, z), 3.4 * k, 1.1 * k, 7, (HEL, HELL, HELD) if cold else (EMB, EMBL, EMBD), (0, 0, 0), int(x * 7 + z) % 50))

# ---- step 1, the field: everything that was thrown away here, frozen where it fell
nm = seg('spearT'); q = random.Random(4); A_(nm, [spear_((x, -.5, z), (dx, 1, dz), L, 1.5, (WOOD, WOODL)[i % 2]) for i, (x, z, dx, dz, L) in enumerate(((0, 0, .06, .02, 15), (-1.6, .8, -.24, .1, 11), (1.7, .4, .26, -.06, 12.5), (.6, -1.4, .16, -.2, 9.5), (-.8, -1.0, -.12, -.24, 10.5)))], banner((.6, 13.6, -.1), rot(0, 14, 4), 4.6, 6.6, INDI, 3, 6), drift([(0, 0, 3.2, 1.1, 2.6)]))
nm = seg('axeT'); m = rot(0, 20, 0) @ rot(0, 0, 16); W = lambda x, y, z=0: Vector((0, -.6, 0)) + m @ Vector((x, y, z)); A_(nm, tube([W(0, 0), W(.2, 7), W(0, 15.6)], [.62, .5, .54], WOOD, 7, 4, 1, V3), [ring(.6, .14, GOLDD, tuple(W(.15, y)), m, 8, 4) for y in (8.5, 9.4, 10.3)], plate([(-.9, 14.4), (.9, 14.2), (3.0, 12.4), (4.6, 9.4), (6.0, 12.4), (6.0, 15.6), (4.8, 18.6), (3.0, 15.9), (.9, 15.6), (-.9, 15.4), (-1.9, 15.6), (-1.9, 14.2)], .9, IRONL, m, tuple(W(0, 0)), .22, 16, (2.4, 14.6)), drift([(0, 0, 2.4, 1.2, 2.2)])); G_(nm, [rune(3, lambda x, y, s=s: W(3.6 + x, 14.6 + y, .52 * s), 1.05, .13, .06, FROST, m @ Vector((0, 0, s))) for s in (-1, 1)])
nm = seg('shieldL'); A_(nm, tread((0, 1.2, 0), rot(-36, 24, 8), 2.0, [CRIM, CRIMD], 7, (20, 74), .24, IRON, IRONL, 3, 14, BONE), drift([(.4, 1.2, 2.0, .7, 1.2)]))
nm = seg('tealL'); A_(nm, tread((0, 1.2, 0), rot(-14, -30, 0), 1.9, [TEAL, TEALD], 7, (100, 160), .24, IRON, GOLD, 5, 14), drift([(0, .4, 1.8, .6, 1.2)]), spear_((1.6, -.3, .8), (.5, 1, .2), 4.2, .9))
nm = seg('helmL'); A_(nm, moved(lathe([(1.4, 0), (1.42, .7), (1.2, 1.5), (.7, 2.1), (.02, 2.35)], IRONL, 10, (0, 0, 0), None, 30), rot(14, 30, 12), (0, .1, 0)), moved(ring(1.42, .16, GOLD, (0, .3, 0), None, 12, 4), rot(14, 30, 12), (0, .1, 0)), moved(plate([(-.22, .9), (.22, .9), (.16, -.8), (-.16, -.8)], .2, GOLD, None, (0, .3, -1.42)), rot(14, 30, 12), (0, .1, 0)), moved(tube([(0, .8, -1.45), (0, 2.2, -1.0), (0, 2.65, .2), (0, 1.6, 1.4)], [.16, .22, .22, .1], GOLD, 4, 6, 1, (1, 0, 0)), rot(14, 30, 12), (0, .1, 0)), drift([(-.8, .6, 1.5, .6, 1.2)]))
nm = seg('arrowL'); A_(nm, [[tube([(x, -.2, z), (x + dx * 3, 3.0 * k, z + dz * 3)], [.09, .09], WOODL, 4, 1, 1, (.1, 0, 1)), [plate([(-.32, 0), (.32, 0), (.3, .9), (0, .7), (-.3, .9)], .06, (BONE, CRIM)[i % 2], turn_to((dx * 3, 3 * k, dz * 3)) @ rot(0, r, 0), (x + dx * 2.6, 2.6 * k, z + dz * 2.6)) for r in (0, 90)]] for i, (x, z, dx, dz, k) in enumerate(((-1.2, 0, -.1, .06, 1), (0, .8, .02, .12, .8), (1.1, -.2, .12, .02, 1.1), (.2, -1.0, .06, -.1, .9)))], drift([(0, 0, 1.6, .5, 1.3)]))
nm = seg('houseB') # a shield as large as a house: whoever carried it isn't coming back for it
m = rot(-24, 12, 0) @ rot(0, 0, 14); C0 = Vector((0, 7.0, 1.0)); A_(nm, tread(tuple(C0), m, 9.6, [CRIM, CRIMD, CRIM], 13, (18, 82), .9, IRON, IRONL, 9, 26, BONE), rock((4.6, 1.4, 5.0), (8, 6, 6), RS, 3), rock((-4.4, 1.8, 5.4), (8, 7, 6), RSD, 5), drift([(-3, -1.8, 5.0, 1.6, 2.8), (4.4, -1.6, 4.0, 1.3, 2.4)]))
A_(nm, [ball(tuple(C0 + m @ Vector((math.cos(a) * 8.7, math.sin(a) * 8.7, -.7))), .42, GOLD, None, 1) for a in [math.radians(94 + 26 * i) for i in range(11)]]); G_(nm, aurora([(-44, 0, 6), (-16, 0, -10), (14, 0, 8), (46, 0, -4)], 62, 50, 3.6, 1))
nm = seg('bladeB'); m = rot(0, -24, 0) @ rot(0, 0, -62); W = lambda x, y, z=0: Vector((-7.6, 1.0, 0)) + m @ Vector((x, y, z)) # half a sword, longer than a ship
A_(nm, plate([(-2.0, 0), (2.0, 0), (1.9, 12), (.6, 13.4), (1.2, 15.2), (-.6, 16.4), (-1.9, 14.4)], .9, STEEL, m, tuple(W(0, 1.4)), .3, 16, (0, 7)), lathe([(.7, -4.4), (.55, -4.2), (.55, -.2), (.7, 0)], WOODD, 7, tuple(W(0, 0)), m, 40), ball(tuple(W(0, -5.0)), 1.15, GOLD, None, 2), tube([W(-3.0, 1.9, 0), W(-1.4, .7, 0), W(1.4, .7, 0), W(3.0, 1.9, 0)], [.35, .7, .7, .35], GOLD, 6, 6), rock((1.0, .6, -1.2), (6, 4, 5), RS, 6), drift([(-5, 1, 3.2, 1.2, 2.2), (4, -1, 3.4, 1.1, 2.4)])); G_(nm, [rune(i * 2 + 1, lambda x, y, s=s, i=i: W(x, 4.2 + i * 3.0 + y, .5 * s), .95, .13, .05, FROST, m @ Vector((0, 0, s))) for i in range(3) for s in (-1, 1)], aurora([(-40, 0, -8), (-12, 0, 8), (16, 0, -6), (42, 0, 10)], 70, 44, 3.6, 2))

# ---- step 2, the rune stones: older than the war, and they had it all written down
nm = seg('runeT'); s_, W, m = stone((0, 0, 0), 5.4, 15.5, 3.2, 3, (2, 3)); A_(nm, s_, rock((2.6, .5, -1.4), (3, 2.4, 2.6), RSD, 4, 12), drift([(-.6, -1.2, 3.0, .9, 1.8)])); G_(nm, [rune(k, lambda x, y, i=i: W(x, 3.6 + i * 2.9 + y, -.05), 1.05, .13, .2, HEL, m @ Vector((0, 0, -1))) for i, k in enumerate((6, 2, 5, 3))])
nm = seg('archT'); A_(nm, stone((-3.8, 0, 0), 3.2, 11.4, 2.8, 7, (0, -2))[0], stone((3.8, 0, 0), 3.2, 11.0, 2.8, 8, (0, 2))[0], rock((0, 12.2, 0), (12.6, 3.2, 3.6), RS, 9, 18, rot(0, 3, 3)), chain_([(0, 10.9, 0), (0, 6.6, 0)], 1.7, 1.1, .2, IRONL, 10, 4)); G_(nm, blaze((0, 4.5, 0), 3.0, .9, 7, (HEL, HELL, HELD), (0, 0, 0), 3)); A_(nm, lathe([(.02, 4.0), (.8, 4.2), (1.1, 5.0), (.9, 5.0), (.02, 4.6)], IRON, 8))
nm = seg('runeL'); s_, W, m = stone((0, 0, 0), 2.0, 3.8, 1.4, 12, (4, -7)); A_(nm, s_, drift([(0, -.4, 1.4, .4, .9)])); G_(nm, rune(2, lambda x, y: W(x, 2.0 + y, -.06), .85, .13, .16, HEL, m @ Vector((0, 0, -1))))
nm = seg('rune2L'); s_, W, m = stone((0, 0, 0), 2.4, 2.9, 1.6, 15, (-6, 9)); A_(nm, s_, rock((1.5, .3, .6), (1.4, 1.2, 1.3), RSD, 3, 10)); G_(nm, rune(5, lambda x, y: W(x, 1.6 + y, -.06), .75, .13, .16, HEL, m @ Vector((0, 0, -1))))
nm = seg('cairnL'); A_(nm, [rock((dx, y, dz), (w, h, w * .9), (RSD, RS, ROCKL, RS)[i], i + 2, 12, rot(0, 40 * i, 0)) for i, (dx, y, dz, w, h) in enumerate(((0, .5, 0, 2.8, 1.2), (.1, 1.5, 0, 2.1, 1.0), (-.1, 2.35, .1, 1.5, .9), (0, 3.0, 0, .9, .7)))])
nm = seg('fireL'); brazier(nm, (0, 0, 0), .85)
nm = seg('ringB') # a ring of seven, and what they keep under lock
for i in range(7): a = math.radians(-90 + i * 360 / 7 + 12); x, z = math.cos(a) * 6.8, math.sin(a) * 6.0; s_, W, m = stone((x, 0, z), 2.7, 6.0 + 2.2 * math.sin(i * 2.3), 1.9, 20 + i, (0, 0)); A_(nm, s_); i % 2 == 0 and G_(nm, rune(i, lambda x_, y, W=W: W(x_, 3.2 + y, -.06), .9, .13, .16, HEL, m @ Vector((0, 0, -1))))
A_(nm, lathe([(3.6, 0), (3.6, .5), (3.0, .5), (3.0, .3), (.02, .3)], ROCKL, 14, (0, 0, 0), None, 30)); G_(nm, [_shape([facing([Vector((math.cos(a) * r, .42, math.sin(a) * r)) for a, r in ((a0, 2.4), (a0 + .7, 2.4), (a0 + .7, 2.05), (a0, 2.05))], UP)], HEL) for a0 in [i * math.tau / 7 for i in range(7)]], rune(1, lambda x, y: (x, .44, y), 1.4, .13, .02, HELL, (0, 1, 0)), aurora([(-46, 0, 0), (-18, 0, 12), (12, 0, -6), (40, 0, 8)], 64, 52, 3.6, 3))
nm = seg('perchB'); T0 = [(0, -1, 0), (.8, 4, .2), (-.4, 8.6, 0), (.6, 12.6, .3)]; A_(nm, gnarl(T0, [1.9, 1.3, 1.0, .5], CHARL, 8, 10), [gnarl(P, R_, CHARL, 6, 7) for P, R_ in (([(.2, 6.2, .1), (3.4, 8.4, -.6), (6.6, 8.6, .2), (8.4, 10.6, .4)], [.8, .6, .42, .06]), ([(-.2, 8.2, 0), (-3.2, 10.4, .5), (-5.4, 13.2, .2), (-5.2, 15.4, 0)], [.7, .5, .3, .05]), ([(.6, 11.8, .2), (2.6, 14.2, 0), (3.0, 17.0, .4)], [.5, .34, .05]), ([(5.2, 8.6, -.1), (6.0, 6.8, -.8), (7.4, 5.8, -.6)], [.36, .24, .04]))], drift([(0, 0, 3.6, 1.0, 3.0)]), [ball((x, y, z), (w, .3, .6), SNOW, None, 1) for x, y, z, w in ((4.6, 9.2, -.3, 1.8), (-3.4, 10.9, .5, 1.2))])
for x, y, L in ((3.4, 8.0, 2.0), (6.6, 8.3, 3.2), (-3.4, 10.0, 2.8)): A_(nm, chain_([(x, y, 0), (x, y - L, 0)], 1.1, .7, .13, IRONL, 8, 4), lathe([(.02, .9), (.55, .7), (.6, 0), (.02, 0)], IRON, 6, (x, y - L - 1.4, 0), None, 30), lathe([(.5, 0), (.5, -.2), (.02, -.3)], IRON, 6, (x, y - L - 1.5, 0))); G_(nm, blaze((x, y - L - 1.5, 0), 1.3, .5, 5, (HEL, HELL, HELD), (0, 0, 0), int(x) + 5))
G_(nm, aurora([(-42, 0, 10), (-14, 0, -6), (10, 0, 10), (44, 0, -8)], 70, 46, 3.6, 4))

# ---- step 3, the ships that nobody came home with
def hull(L, w, h, sides, cols, k0=0.0, k1=1.0, m=None, at=(0, 0, 0)): # planks from stem to stern, the ends rise
    m, at = m or I3, Vector(at); n = 9; X = lambda u, v, s: at + m @ Vector((s * w * math.sin(min(1, v * 1.05) * math.pi / 2) * (1 - abs(2 * u - 1) ** 2.6), h * v ** 1.3 + (abs(2 * u - 1) ** 3) * h * 1.15 * (.35 + .65 * v), (u - .5) * L)); F = [[] for _ in cols]
    for s in sides:
        for j in range(5):
            for i in range(n):
                u0, u1 = k0 + (k1 - k0) * i / n, k0 + (k1 - k0) * (i + 1) / n; v0, v1 = j / 5, (j + 1) / 5; P = [X(u0, v0, s), X(u1, v0, s), X(u1, v1, s), X(u0, v1, s)]; o = m @ Vector((s, -.4, 0)); lip = m @ Vector((s * .16, 0, 0)); F[j % len(cols)] += [facing([P[0], P[1], P[2] + lip, P[3] + lip], o), facing(P, -o)]
    return [_shape(f, c) for f, c in zip(F, cols)], X
nm = seg('prowT'); P = [(0, -1.4, 4.0), (0, 2.6, 2.6), (0, 8.0, 1.8), (0, 12.6, 1.2), (0, 15.4, -1.4)]; A_(nm, tube(P, [1.5, 1.3, 1.1, .95, .9], WOOD, 8, 12, .7, (1, 0, 0)), [tube([Vector(p) + Vector((0, 0, dz)) for p in P], [.36] * 5, GOLDD, 4, 10, 1, (1, 0, 0)) for dz in (-1.0,)]); H_, E_ = dhead((0, 15.6, -1.8), rot(-6, 0, 0), 1.9); A_(nm, H_, drift([(0, 2.6, 3.4, 1.3, 3.0)])); G_(nm, E_)
for q in (1, -1): A_(nm, _shape([f for y0, y1, w0, w1 in ((-1, 1.8, 3.4, 4.0), (1.8, 4.6, 3.2, 3.2), (4.6, 7.4, 2.2, 1.6)) for f in (facing([Vector((q * .5, y0, 2.8)), Vector((q * w0, y0, 5.6)), Vector((q * w1, y1, 5.4)), Vector((q * .5, y1, 2.2))], (q, 0, -1)), facing([Vector((q * .5, y0, 2.9)), Vector((q * w0, y0, 5.7)), Vector((q * w1, y1, 5.5)), Vector((q * .5, y1, 2.3))], (-q, 0, 1)))], WOODD))
nm = seg('mastT'); A_(nm, tube([(0, -1, 0), (1.4, 16.4, .4)], [.7, .4], WOOD, 7, 2, 1, V3), tube([(-5.0, 11.4, .3), (7.0, 14.2, -.2)], [.34, .3], WOODD, 6, 1, 1, V3), banner((-4.6, 11.3, -.3), rot(0, 0, 13), 10.6, 8.0, INDI, 8, 5), banner((-3.0, 11.6, .4), rot(0, 0, 13), 3.0, 9.0, BONED, 9), drift([(0, 0, 2.6, 1.0, 2.2)]), [tube([(x, y, 0), (x * 1.3, -.2, z)], [.09, .09], BONED, 3, 1, 1, (.1, 0, 1)) for x, y, z in ((-4.8, 11.4, 2), (6.6, 14.0, -2))])
nm = seg('oarL'); A_(nm, [[tube([p0, p1], [.16, .16], WOODL, 5, 1, 1, (.1, 0, 1)), plate([(-.2, 0), (.2, 0), (.5, .8), (.42, 2.0), (-.42, 2.0), (-.5, .8)], .2, WOODL, turn_to(Vector(p1) - Vector(p0)), p1)] for p0, p1 in (((-2.6, .1, 1), (1.4, 1.2, -.6)), ((-1.8, .2, -1.4), (1.6, .8, 1.0)))], drift([(1.6, -.2, 1.5, .6, 1.2)]))
nm = seg('kegL'); A_(nm, [moved(lathe([(.02, 0), (.9, 0), (1.15, .9), (1.15, 1.3), (.9, 2.2), (.02, 2.2)], WOOD, 10, (0, 0, 0), None, 30), m, at) for m, at in ((None, (-1.0, 0, .2)), (rot(90, 40, 0), (1.0, 1.05, -.6)))], [moved(ring(r, .1, IRON, (0, y, 0), None, 10, 4), m, at) for m, at in ((None, (-1.0, 0, .2)), (rot(90, 40, 0), (1.0, 1.05, -.6))) for r, y in ((1.05, .5), (1.05, 1.7))])
nm = seg('hoardL'); A_(nm, box((0, .7, .4), (2.8, 1.4, 1.8), WOOD, rot(0, 12, 0), .1), tube([(-1.4, 1.6, 1.6), (0, 2.0, 1.7), (1.4, 1.4, 1.0)], [1.0, 1.0, 1.0], WOODD, 6, 2, .6), [box((x, .72, .4), (.3, 1.5, 1.94), IRONL, rot(0, 12, 0)) for x in (-.8, .8)], ball((0, 1.2, .2), (1.2, .5, .8), GOLD, None, 1), [lathe([(.02, 0), (.34, 0), (.34, .1), (.02, .1)], GOLD, 7, (x, .06, z), rot(10, 0, 8)) for x, z in ((-1.6, -.9), (-.6, -1.4), (.7, -1.2), (1.5, -1.0), (.1, -.9))])
nm = seg('ankL'); A_(nm, tube([(0, .3, 0), (.6, 3.6, .2)], [.24, .22], IRON, 6, 1, 1, V3), tube([(-1.7, 1.6, .5), (-1.0, .5, .1), (0, .2, 0), (1.1, .4, -.2), (1.8, 1.4, -.5)], [.05, .3, .34, .3, .05], IRON, 6, 8), ring(.45, .13, IRONL, (.7, 4.0, .2), rot(80, 20, 0), 9, 4), [ring(1.0 - .06 * i, .16, BONED, (1.9, .16 + .28 * i, .8), None, 10, 4) for i in range(3)], drift([(0, -.4, 1.5, .4, 1.1)]))
nm = seg('shipB'); m = rot(0, 78, 0) @ rot(0, 0, -20); HL, X = hull(21, 3.8, 3.6, (1, -1), [WOOD, WOODD, WOODL], .0, 1.0, m, (0, -.6, 0)); A_(nm, HL, [tube([X(u, 1.02, s) for u in (.04, .3, .5, .7, .96)], [.26] * 5, GOLDD, 4, 8) for s in (1, -1)]); [A_(nm, tread(tuple(X(u, .86, s) + m @ Vector((s * .5, .2, 0))), m @ rot(0, -s * 90, 0), 1.35, [(CRIM, CRIMD), (TEAL, TEALD), (OCH, CRIM)][i % 3], 5, None, .2, IRON, IRONL, i, 10)) for i, u in enumerate((.3, .43, .56, .69)) for s in (1, -1)]
for z, t in ((-10.2, 0), (10.2, 180)): b0 = X(.0 if z < 0 else 1.0, .8, 1); p1 = b0 + m @ Vector((0, 3.0, -1.4 if z < 0 else 1.4)); A_(nm, tube([b0 - m @ Vector((0, 1.5, 0)), b0 + m @ Vector((0, 1.0, .2 if z < 0 else -.2)), p1], [.6, .5, .5], WOOD, 6, 5)); H_, E_ = dhead(tuple(p1), m @ rot(0, t, 0), 1.15); A_(nm, H_); G_(nm, E_)
A_(nm, tube([m @ Vector((0, 0, 0)), m @ Vector((.2, 10.6, 0))], [.42, .3], WOOD, 6, 1, 1, (.1, 0, 1)), rock((-5, .4, 3.4), (5, 3, 4), RS, 8), drift([(3, -3, 5.0, 1.4, 2.6), (-4, -3, 4.0, 1.2, 2.2)])); G_(nm, aurora([(-44, 0, -6), (-18, 0, 10), (14, 0, -10), (42, 0, 4)], 66, 48, 3.6, 5))
nm = seg('ribsB') # what the fire left of one
A_(nm, tube([(-9.0, .4, 0), (0, .1, 0), (9.6, 1.0, 0), (12.0, 4.4, 0)], [.7, .8, .7, .3], CHARL, 6, 8), [tube([(x, .3, 0), (x + .2, 1.6, q * w), (x + .3, 4.4, q * w * 1.24), (x, h, q * w * 1.02)], [.5, .46, .36, .1], (CHAR, CHARL)[i % 2], 5, 6, 1, (1, 0, 0)) for i, (x, w, h) in enumerate(((-6.6, 2.4, 6.2), (-3.6, 3.3, 8.6), (-.4, 3.8, 7.4), (2.8, 3.7, 9.4), (6.0, 3.0, 7.0), (8.8, 1.9, 6.4))) for q in (1, -1)], tube([(-7, 4.0, 3.2), (0, 4.2, 4.6), (7, 4.0, 3.4)], [.3] * 3, CHARL, 4, 5), drift([(-4, .6, 3.6, .8, 2.2), (5, -.4, 3.4, .8, 2.0)])); G_(nm, blaze((2.8, 8.4, 3.7), 2.0, .5, 5, seed=2), blaze((-3.6, 7.8, -3.3), 1.8, .5, 5, seed=4), blaze((.4, .8, 0), 2.8, 1.2, 7, seed=6), aurora([(-46, 0, 6), (-14, 0, -8), (18, 0, 8), (44, 0, -2)], 72, 42, 3.6, 6))

# ---- step 4, where the bridge to the sky came down
SHC = [('#0c6c58', '#58e8b0'), ('#0c5478', '#5cc4e8'), ('#3c2c88', '#a890f4'), ('#8c2c74', '#f49cd0'), ('#0c7484', '#6ce8dc')]
def shard(p, d, L, r, i, seg_=5): lo, hi = SHC[i % 5]; p, d = Vector(p), Vector(d).normalized(); return lathe([(r * .7, 0), (r, L * .2), (r * .8, L * .7), (.02, L)], lambda q_, n: mix(rgb(lo), rgb(hi), .42 + .4 * n[1] - .16 * n[2] + .3 * n[0]), seg_, tuple(p), turn_to(d) @ rot(0, i * 31, 0), 10)
nm = seg('shardT'); A_(nm, [shard(p, d, L, r, i) for i, (p, d, L, r) in enumerate((((0, -.8, 0), (.05, 1, .02), 15.5, 1.9), ((1.6, -.6, .6), (.3, 1, .1), 10.5, 1.3), ((-1.7, -.6, .4), (-.28, 1, .12), 11.6, 1.4), ((.5, -.5, -1.5), (.12, 1, -.32), 8.0, 1.1), ((-.9, -.5, 1.6), (-.1, 1, .36), 7.4, 1.0)))], mt='c'); A_(nm, drift([(0, 0, 3.0, .8, 2.6)]))
nm = seg('pillT'); A_(nm, lathe([(2.3, -1), (2.3, .9), (1.8, 1.2), (1.6, 1.4)], ROCKL, 8, (0, 0, 0), rot(0, 22, 0), 20), lathe([(1.5, 1.3), (1.5, 11.6)], ROCK, 8, (0, 0, 0), rot(0, 22, 0), 20), rock((.2, 12.4, 0), (3.0, 2.6, 3.0), RSL, 7, 12), [tube([(math.cos(a0 + t * .8) * 1.62, 2.4 + t * 1.45, math.sin(a0 + t * .8) * 1.62) for t in range(7)], [.26] * 7, GOLDD, 4, 14) for a0 in (0, math.pi)], ring(1.66, .24, GOLD, (0, 1.9, 0), None, 12, 4), ring(1.66, .24, GOLD, (0, 11.2, 0), None, 12, 4), drift([(1.2, -.8, 2.4, .8, 1.8)]))
nm = seg('shardL'); A_(nm, [shard(p, d, L, r, i + 1) for i, (p, d, L, r) in enumerate((((0, -.3, 0), (.1, 1, 0), 3.6, .62), ((.7, -.2, .3), (.6, 1, .2), 2.4, .46), ((-.7, -.2, .1), (-.5, 1, .2), 2.8, .5)))], mt='c')
nm = seg('shard2L'); A_(nm, [shard(p, d, L, r, i + 3) for i, (p, d, L, r) in enumerate((((-.4, -.3, 0), (-.7, 1, .2), 3.0, .6), ((.6, -.2, .1), (.3, 1, -.3), 2.6, .5)))], mt='c'); A_(nm, drift([(0, 0, 1.4, .5, 1.0)]))
nm = seg('hoofL'); A_(nm, [rock((math.cos(a) * 1.9, .15, math.sin(a) * 1.9), (1.1, .8, .9), ROCKL, i, 10, rot(0, i * 50, 0)) for i, a in enumerate([i / 7 * math.tau * .82 - 1.0 for i in range(8)])]); G_(nm, _shape([facing([Vector((math.cos(a) * r, .08, math.sin(a) * r)) for a, r in ((a0, 1.5), (a0 + .52, 1.5), (a0 + .52, .8), (a0, .8))], UP) for a0 in [-1.0 + i * .52 for i in range(10)]], '#14a47c')) # a hoof has been here
nm = seg('iceL'); A_(nm, [rock(p, s, _t('#4c84a0', '#c4e8f0'), i + 4, 10, rot(8 * i, 30 * i, -14)) for i, (p, s) in enumerate((((0, .5, 0), (2.6, 1.3, 1.8)), ((1.3, .8, -.6), (1.4, 2.4, 1.2)), ((-1.3, .6, .5), (1.3, 1.9, 1.0))))])
nm = seg('bridgeB') # the last piece of it that is still standing
TP = []; BAND = lambda i: (lambda q_, n_, lo=SHC[(3, 2, 1, 4, 0)[i]][0], hi=SHC[(3, 2, 1, 4, 0)[i]][1]: mix(rgb(lo), rgb(hi), .55 + .4 * n_[1]))
for i in range(5): # five bands, one inside the other, and side by side on top
    r1 = 12.4 - .82 * i; r0 = r1 - .82; w = 2.7 + .12 * (4 - i); F = []; n = 14; ae = math.radians(56 + 5 * math.sin(i * 2.1)); P = lambda a, r, z: Vector((math.cos(a) * r - 3.2, math.sin(a) * r - 1.6, z))
    for k in range(n):
        a0, a1 = [math.pi - (math.pi - ae) * (k + q) / n for q in (0, 1)]; ou = P((a0 + a1) / 2, 2, 0) - P((a0 + a1) / 2, 1, 0); i == 0 and TP.extend((j, facing([P(a0, r1, z0), P(a1, r1, z0), P(a1, r1, z0 + 2 * w / 5), P(a0, r1, z0 + 2 * w / 5)], ou)) for j in range(5) for z0 in (-w + 2 * w * j / 5,)); F += [facing([P(a0, r0, s * w), P(a1, r0, s * w), P(a1, r1, s * w), P(a0, r1, s * w)], (0, 0, s)) for s in (1, -1)] + [facing([P(a0, r0, -w), P(a1, r0, -w), P(a1, r0, w), P(a0, r0, w)], -ou)]
    F.append(facing([P(ae, r0, -w), P(ae, r1, -w), P(ae, r1, w), P(ae, r0, w)], (math.sin(ae), -math.cos(ae), 0))); A_(nm, _shape(F, BAND(i)), mt='c')
A_(nm, [_shape([f for k, f in TP if k == j], BAND(j)) for j in range(5)], mt='c'); A_(nm, [shard((5.2 + dx, -.3, dz), (sx, 1, sz), L, r, i, 5) for i, (dx, dz, sx, sz, L, r) in enumerate(((0, -1, .5, -.1, 4.6, .9), (1.6, 1.4, .3, .3, 3.4, .7), (3.6, -.6, .8, 0, 3.8, .7)))], mt='c'); A_(nm, rock((-13.6, .6, 0), (5, 5, 9), RS, 4), drift([(4, 0, 5.0, .9, 3.4)])); G_(nm, aurora([(-40, 0, 8), (-10, 0, -10), (16, 0, 10), (44, 0, 0)], 62, 54, 3.6, 7))
nm = seg('hornB') # the horn that woke them all
HN = [(-7.6, 5.4, 0), (-4.4, 3.2, .2), (0, 3.0, 0), (4.4, 5.0, -.4), (7.4, 9.4, -1.0)]; HR_ = [.45, .9, 1.35, 1.9, 2.6]; HL_ = Limb(HN, HR_, V3); A_(nm, tube(HN, HR_, _t('#a08c68', '#f4e6c8'), 11, 16, 1, V3), mt='c'); t, sd, o = HL_.frame(1); A_(nm, lathe([(2.55, -.3), (2.95, -.1), (2.95, .5), (2.4, .5), (1.9, -.6), (.02, -1.6)], GOLD, 14, tuple(HL_.pos(1)), turn_to(t), 30), [ring(HL_.r(u) * 1.06, .22, GOLD, tuple(HL_.pos(u)), turn_to(HL_.frame(u)[0]), 12, 5) for u in (.02, .22, .44, .68, .86)], [stone((x, 0, 0), 2.6, h, 2.4, i + 40, (0, 0), RS)[0] for i, (x, h) in enumerate(((-3.6, 2.9), (3.4, 3.6)))], drift([(0, -1, 5.4, .9, 2.4)])); G_(nm, [rune(i + 1, lambda x, y, u=u: HL_.pos(u) + HL_.frame(u)[0] * x * 1.0 + Vector((0, 1, 0)) * y * .8 + Vector((0, 0, -HL_.r(u) * 1.04)), .8, .2, .1, FROST) for i, u in enumerate((.33, .56, .77))], aurora([(-44, 0, 0), (-16, 0, -10), (12, 0, 6), (42, 0, -10)], 68, 48, 3.6, 8))

# ---- step 5, the roots
def rootarch(nm, P, R_, n=14, sg_=9, cr=8, seed=1, col=BARK): A_(nm, gnarl(P, R_, col, sg_, n)); G_(nm, cracks(P, R_, cr, seed, EMB, .3))
nm = seg('rootT'); rootarch(nm, [(-2.6, -1.4, 1), (-2.8, 5, .4), (0, 10.6, 0), (3.4, 13.2, -.6), (3.8, 16.4, -.2)], [1.9, 1.5, 1.2, .8, .08], 14, 9, 7, 2); rootarch(nm, [(2.4, -1.4, -.6), (2.8, 3.6, 0), (.6, 8.2, .3), (-2.6, 11.4, .8), (-4.4, 14.8, .4)], [1.5, 1.2, .95, .6, .06], 12, 8, 5, 5, BARKL); G_(nm, blaze((3.75, 15.6, -.2), 3.4, .7, 7, seed=3), blaze((-4.3, 14.0, .4), 3.0, .6, 6, seed=5)); A_(nm, drift([(0, 0, 3.4, .7, 2.8)], ASH))
nm = seg('stumpT'); A_(nm, lathe([(4.0, -.8), (2.9, .8), (2.4, 3.4), (2.3, 7.0), (2.5, 8.4)], CHARL, 11, (0, 0, 0), None, 14, lambda a, h: 1 + .1 * math.sin(a * 4 + h) + .05 * math.sin(a * 7)), [spike((math.cos(a) * 2.1, 7.6, math.sin(a) * 2.1), (math.cos(a) * .16, 1, math.sin(a) * .16), 3.0 + 2.6 * math.sin(a * 2 + 1), .85, CHAR, 4) for a in [i / 7 * math.tau for i in range(7)]], [gnarl([(math.cos(a) * 2, 1.6, math.sin(a) * 2), (math.cos(a) * 4.0, .8, math.sin(a) * 4.0), (math.cos(a + .3) * 6.0, -.4, math.sin(a + .3) * 6.0)], [1.0, .7, .3], CHARL, 6, 5) for a in (.3, 1.9, 3.4, 5.0)]); G_(nm, blaze((0, 7.2, 0), 7.0, 1.7, 11, seed=8), cracks([(0, .6, 0), (0, 4, 0), (0, 8, 0)], [3.0, 2.5, 2.5], 9, 4, EMB, .24))
nm = seg('emberL'); A_(nm, gnarl([(-2.0, .2, .4), (-.4, .9, 0), (1.6, .5, -.4), (2.6, 1.4, -.2)], [.55, .5, .4, .1], CHARL, 6, 7)); G_(nm, blaze((-.2, 1.0, 0), 2.2, .7, 7, seed=2), blaze((2.3, 1.1, -.2), 1.3, .35, 5, seed=7))
nm = seg('rootL'); rootarch(nm, [(-2.4, -.5, .3), (-1.6, 2.2, 0), (.6, 2.8, -.2), (2.2, 1.2, 0), (2.8, -.5, .2)], [.6, .55, .5, .42, .36], 10, 6, 5, 3)
nm = seg('coalL'); A_(nm, [rock((x, y, z), (w, w * .8, w), CHAR, i, 10, rot(0, 40 * i, 0)) for i, (x, y, z, w) in enumerate(((-.9, .4, .2, 1.4), (.7, .5, -.3, 1.6), (0, .4, .9, 1.2), (.2, 1.2, .1, 1.1)))]); G_(nm, ball((0, .45, 0), (1.35, .5, 1.1), EMB, None, 1), blaze((.1, .9, 0), 1.4, .5, 5, seed=11))
nm = seg('eggL'); WE = _t('#38185c', '#a070d0'); A_(nm, [moved(lathe([(.02, 0), (.62, .2), (.9, .9), (.8, 1.7), (.4, 2.4), (.02, 2.6)], WE, 9, (0, 0, 0), None, 24), rot(rx, 0, rz), at, k) for at, rx, rz, k in (((-.8, 0, .2), 0, 8, 1.0), ((.8, -.05, .4), 6, -14, .85), ((.05, 0, -.8), -10, 4, .9))], [gnarl([(math.cos(a) * 2.0, -.2, math.sin(a) * 1.8), (math.cos(a + .5) * 1.9, .8, math.sin(a + .5) * 1.7), (math.cos(a + 1.1) * 1.9, .1, math.sin(a + 1.1) * 1.8)], [.26, .3, .1], BARK, 5, 5) for a in (0, 1.6, 3.1, 4.6)])
nm = seg('knotB'); C_ = [((-7.6, -1, 2), (-6.6, 5, .6), (-1.0, 8.6, -.6), (4.4, 6.0, .4), (6.4, -1, 2)), ((-4.8, -1, -2.6), (-5.2, 4.4, -1.4), (0, 10.6, .8), (5.4, 8.6, .4), (8.8, 3.0, -.8), (8.4, -1.4, -1.4)), ((-2.0, -1, 3.0), (-3.6, 6.4, 1.6), (-2.6, 12.0, .6), (.8, 14.6, 0)), ((3.0, -1, 2.6), (2.6, 7.0, 1.2), (3.4, 12.0, .4), (6.6, 14.6, .8))]; [rootarch(nm, P, R_, 14, 8, 7, i + 2, (BARK, BARKL)[i % 2]) for i, (P, R_) in enumerate(zip(C_, ([1.7, 1.6, 1.4, 1.3, 1.5], [1.5, 1.4, 1.25, 1.1, 1.0, 1.1], [1.3, 1.1, .7, .06], [1.2, 1.0, .7, .06])))]; G_(nm, ball((0, 2.4, 1.0), (3.4, 2.4, 1.6), EMB, None, 2), blaze((0, 1.2, -.6), 6.2, 2.2, 9, seed=4), blaze((.6, 13.6, 0), 3.4, .7, 7, seed=6), blaze((6.4, 13.6, .8), 3.2, .7, 7, seed=9), aurora([(-42, 0, -10), (-12, 0, 6), (14, 0, -8), (46, 0, 6)], 72, 42, 3.6, 9)); A_(nm, drift([(0, 0, 8.4, .8, 4.4)], ASH))
nm = seg('spanB'); rootarch(nm, [(-10, -2, 0), (-8.4, 5.4, .8), (-1.4, 9.4, 0), (6.4, 7.6, -.8), (10.2, -2, 0)], [2.4, 2.1, 1.8, 1.9, 2.3], 18, 10, 14, 6); rootarch(nm, [(-8.6, 4.6, .6), (-9.4, 9.0, 1.6), (-7.0, 13.2, 1.0)], [1.0, .7, .06], 8, 7, 3, 7, BARKL); rootarch(nm, [(5.8, 7.8, -.8), (8.6, 10.4, -1.8), (8.4, 14.0, -1.4)], [1.0, .7, .06], 8, 7, 3, 8, BARKL); G_(nm, blaze((-7.1, 12.2, 1.0), 3.0, .7, 7, seed=1), blaze((8.4, 13.0, -1.4), 3.2, .7, 7, seed=2), aurora([(-46, 0, 8), (-18, 0, -8), (10, 0, 10), (40, 0, 0)], 64, 50, 3.6, 10)); A_(nm, chain_([(-1.6, 8.2, 0), (-1.6, 1.2, 0)], 3.4, 2.2, .42, IRONL, 10, 5), drift([(0, 0, 6.0, .7, 3.0)], ASH))

# ---- to both sides: rock, on it a root as thick as a house, and along the whole road the chain that held him
SN = _t('#a4bcc8', '#f0f8fa'); SPK = '#e07010'
for nm, sd in (('cliffR', 3), ('cliffS', 11)):
    seg(nm); q = random.Random(sd); A_(nm, [rock((x, 3.0 + dy, 1.5 + dz), (w, h, 13), c, sd + i, 15, rot(0, q.uniform(-14, 14), 0)) for i, (x, dy, dz, w, h, c) in enumerate(((-19, 0, 0, 20, 13, RS), (-4, -1, -1.6, 19, 11, RSD), (12, .4, .4, 18, 14, RS), (22, -1.4, -.8, 14, 11, RSD)))])
    RP = [(-26.8, 13, 5), (-14, 14.4 + (sd % 2), 4.2), (0, 12.6, 5.6), (13, 14.6, 4.4), (26.8, 13, 5)]; A_(nm, gnarl(RP, [5.6, 5.8, 5.4, 5.8, 5.6], BARK, 9, 10, .1, 1.4, (0, 0, 1)))
    for x, m in ((-8, rot(0, 0, 90) @ rot(0, 8, 0)), (8, rot(0, 0, 90) @ rot(0, 82, 0))): A_(nm, link((x, 27.0 if x < 0 else 23.4, 2.4), m, 26, 14, 2.1, IRONL if x < 0 else IRON, 14, 6))
    G_(nm, [rune(k + sd, lambda x, y, X_=X_, Y_=Y_: (X_ + x, Y_ + y, -.2), 1.5, .13, .14, HEL) for k, (X_, Y_) in enumerate(((-12.4, 31.9), (-3.6, 31.9), (-8.0, 22.1)))])
    A_(nm, bits(7, (-26, 26), (30, 74), (-30, 14), .42, sd, SN)); G_(nm, bits(4, (-26, 26), (28, 66), (-26, 12), .34, sd + 1, SPK))
    if nm == 'cliffR': A_(nm, tread((17.5, 10.4, -6.0), rot(-20, -16, 0) @ rot(0, 0, 30), 6.4, [TEAL, TEALD, TEAL], 9, (200, 262), .6, IRON, GOLD, 4, 18, BONE), [spear_((-20 + 2.6 * i, 6, -4.4), (.2 * i - .3, 1, -.3), 9 + i, 1.5) for i in range(2)])
    else: s_, W, m = stone((16.4, 3, -5.6), 7.6, 16, 4.0, 31, (-4, -7), RSL); A_(nm, s_, spear_((-20, 5, -4.6), (-.3, 1, -.35), 12, 1.7)); G_(nm, [rune(k, lambda x, y, i=i: W(x, 5.0 + i * 4.0 + y, -.1), 1.45, .13, .24, HEL, m @ Vector((0, 0, -1))) for i, k in enumerate((3, 6))])

nm = seg('ledgeR'); A_(nm, [rock((-13 + 26.4 * (i + .5) / 6, 2.4, .5), (5.0, 6.2 + .5 * (i % 2), 2.0), (ROCK, ROCKD, ROCKL)[i % 3], i + 3, 12) for i in range(6)], box((0, 5.0, .1), (26.8, .8, 2.0), RSL, None, 0), [tube([(-13.4 + 26.8 * k / 8, 2.7 + .7 * (1 if (k + s) % 2 else -1), -.72 - .12 * ((k + s) % 2)) for k in range(9)], [.24] * 9, (GOLDD, IRONL)[s], 4, 16) for s in (0, 1)], [spike((x, 4.7, -.8), (0, -1, 0), L, .3, _t('#6ca4bc', '#d8f0f8'), 4) for x, L in ((-12, 1.6), (-10.6, 2.4), (-7.4, 1.3), (-3.0, 2.0), (-1.8, 1.2), (3.8, 2.3), (5.0, 1.4), (9.2, 1.9), (11.6, 1.3))])
nm = seg('lampR'); A_(nm, stone((0, 0, 0), 2.4, 2.4, 2.2, 5, (0, 0), RSD)[0], tube([(0, 1.6, 0), (0, 8.4, 0)], [.42, .34], IROND, 6, 1), [tube([(math.cos(a) * .3, 7.0, math.sin(a) * .3), (math.cos(a) * 1.5, 8.2, math.sin(a) * 1.5), (math.cos(a) * 1.6, 10.6, math.sin(a) * 1.6), (math.cos(a) * 1.1, 12.0, math.sin(a) * 1.1)], [.2, .2, .18, .03], IRONL, 4, 5) for a in [i / 5 * math.tau + .3 for i in range(5)]], ring(1.6, .14, GOLD, (0, 9.4, 0), None, 10, 4), lathe([(.02, 8.2), (1.2, 8.6), (1.35, 9.2), (.02, 9.0)], IRON, 8)); G_(nm, blaze((0, 8.9, 0), 4.0, 1.1, 9, (HEL, HELL, HELD), seed=2))
def rail(x, tilt):
    for q in (1, -1):
        A_('stairs', [stone((q * x, y, z), 1.7, 3.4, 1.4, int(20 + z), (0, 0), RS)[0] for y, z in ((.2, .6), (3.0, -7.4), (6.0, -15.6))], chain_([(q * x, 3.1, .6), (q * x, 3.4, -3.6), (q * x, 5.9, -7.4), (q * x, 6.3, -11.6), (q * x, 8.9, -15.6)], 2.3, 1.4, .26, IRONL, 8, 4))
region_kit.stairs(S, ('#3c5468', '#6c8c9c'), ('#7c5414', '#b8862c'), ('#30424f', '#5c7886'), rail)

# ---- far off
nm = seg('farpeak'); RSF = lambda p, n: mix(rgb('#6c8c9c'), rgb('#b8d0d8'), .5 + .5 * n[1]) if p[1] > 34 + 7 * math.sin(p[0] * .7 + p[2] * .5) and n[1] > .1 else mix(rgb('#1c3440'), rgb('#3c6070'), .5 + .5 * n[1] - .2 * n[2]); A_(nm, [loft([[Vector((x + math.cos(a) * r * k * w, y, z + math.sin(a) * r * k)) for a, k in [(i / 7 * math.tau + sd, 1 + .22 * math.sin(i * 2.4 + sd + y)) for i in range(7)]] for y, r in ((0, R0), (h * .36, R0 * .72), (h * .7, R0 * .36), (h, .3))], RSF, 12) for x, z, R0, h, w, sd in ((0, 0, 11, 60, .9, 1), (-8, 3, 8, 38, .9, 2), (8, -2, 8, 45, .8, 3))], bits(8, (-26, 26), (20, 84), (-26, 26), .5, 5, SN)); G_(nm, bits(5, (-26, 26), (26, 70), (-26, 26), .4, 6, SPK))
nm = seg('farspear'); m = rot(6, 0, 13); W = lambda x, y, z=0: m @ Vector((x, y - 4, z)); FW, FS = _t('#1c2c38', '#46606c'), _t('#40606c', '#8cb0bc'); A_(nm, tube([W(0, 0), W(0, 48)], [1.5, 1.2], FW, 6, 1, 1, V3), plate([(0, 46), (4.4, 52), (3.2, 59), (0, 74), (-3.2, 59), (-4.4, 52)], 3.0, FS, m, tuple(W(0, .6)), .6, 16, (0, 55)), [ring(1.8, .4, GOLDD, tuple(W(0, y)), m, 8, 4) for y in (40, 42, 44)], banner(tuple(W(.8, 39)), m, 13, 24, _t('#1c2458', '#46549c'), 4, 3), bits(8, (-24, 24), (20, 84), (-24, 24), .5, 8, SN)); G_(nm, bits(5, (-24, 24), (26, 70), (-24, 24), .4, 9, SPK))
nm = seg('farroot'); FB = _t('#26303a', '#545c64'); [A_(nm, gnarl(P, R_, FB, 8, 12)) for P, R_ in (([(-7, -2, 0), (-8, 16, 3), (0, 32, 0), (6, 46, -3), (3, 62, 0)], [5.2, 4.2, 3.2, 2.0, .1]), ([(8, -2, 3), (9, 12, 0), (3, 25, -3), (-6, 38, 0), (-8, 50, 2)], [4.0, 3.2, 2.4, 1.4, .1]))]; G_(nm, cracks([(-7, -2, 0), (-8, 16, 3), (0, 32, 0), (6, 46, -3), (3, 62, 0)], [5.2, 4.2, 3.2, 2.0, .1], 12, 3, EMBD, .3), blaze((3.2, 58, 0), 12, 2.6, 9, (EMB, EMBL, EMBD), seed=4), blaze((-7.8, 47, 2), 9, 2.0, 7, (EMB, EMBL, EMBD), seed=6), bits(7, (-24, 24), (30, 86), (-24, 24), .42, 10, SPK))

# ---- behind the arena: the world tree. One half of it still stands in leaf, the other half is on fire
nm = seg('worldtree'); T = lambda *t: A_(nm, *t); TG = lambda *t: G_(nm, *t)
TB_, TBL, TBD = _t('#2c2c38', '#7c7478'), _t('#443c44', '#a4948c'), _t('#1c1a24', '#4c4650'); LF, LFD, LFL = _t('#0c4450', '#3ca08c'), _t('#0a3040', '#24706c'), _t('#1c6c6c', '#7cd8b4')
LFT = [P3('#0c4450', '#2c8c80', '#5cc8a8'), P3('#0a3444', '#1c6c6c', '#3ca08c'), P3('#1c6468', '#54b89c', '#a8f0c8')]
for i in range(7): # seven stems wound into one
    a = i / 7 * math.tau; P = []
    for k in range(7): y = -4 + k * 16.5; r = 23 * math.exp(-k * .75) + 9.4 + .9 * k * (k > 4); b = a + k * .36; P.append((math.cos(b) * r, y, 6 + math.sin(b) * r * .8))
    R_ = [11, 9.4, 8.2, 7.4, 6.8, 6.4, 5.4]; T(gnarl(P, R_, (TB_, TBL, TBD)[i % 3], 9, 18, .1, 1.8)); TG(cracks(P, R_, 9, i + 1, EMB, .3, (.1, 0, 1), (0, 360)))
for i, (P, R_) in enumerate((([(14, 6, -8), (34, 10, -20), (58, 5, -26), (84, 9, -20), (112, -4, -14)], [8, 7, 6, 5, 3]), ([(-14, 6, -8), (-34, 11, -22), (-60, 5, -26), (-88, 9, -18), (-114, -4, -12)], [8, 7, 6, 5, 3]), ([(9, 4, -14), (18, 6, -34), (34, 2, -46), (52, -4, -52)], [6, 5, 4, 2.4]), ([(-9, 4, -14), (-20, 7, -34), (-36, 2, -44), (-54, -4, -50)], [6, 5, 4, 2.4]), ([(16, 8, 8), (44, 16, 10), (74, 8, 12), (98, -4, 14)], [7, 6, 5, 3]), ([(-16, 8, 8), (-44, 18, 10), (-76, 8, 12), (-100, -4, 14)], [7, 6, 5, 3]))): T(gnarl(P, R_, (TB_, TBL)[i % 2], 9, 14, .12, 2)); TG(cracks(P, R_, 5, i + 20, EMB, .3)) if P[1][0] > 0 else None
BO = [([(6, 88, 4), (26, 104, 0), (54, 108, -4), (82, 122, 0), (100, 142, 4)], [7.6, 6, 4.8, 3.2, .2]), ([(-6, 88, 4), (-26, 106, 0), (-54, 110, -4), (-82, 122, 2), (-104, 140, 4)], [7.6, 6, 4.8, 3.2, .4]), ([(3, 92, 6), (14, 118, 6), (34, 138, 2), (52, 160, 6)], [6.8, 5.4, 3.8, .2]), ([(-3, 92, 6), (-14, 120, 6), (-32, 140, 4), (-46, 160, 6)], [6.8, 5.4, 3.8, .4]), ([(0, 92, 4), (2, 122, 2), (-4, 146, 4), (4, 172, 4)], [6.4, 5, 3.6, .3]), ([(28, 104, 0), (46, 92, -10), (70, 90, -8), (88, 100, -6)], [3.8, 3, 2.2, .2]), ([(-28, 106, 0), (-48, 94, -10), (-72, 92, -8), (-90, 98, -6)], [3.8, 3, 2.2, .3]), ([(54, 109, -4), (66, 128, 2), (72, 148, 4)], [2.8, 2, .2]), ([(-54, 111, -4), (-66, 130, 2), (-74, 148, 4)], [2.8, 2, .3]), ([(20, 124, 5), (14, 144, 4), (24, 164, 6)], [2.8, 2, .2]), ([(80, 121, 0), (98, 118, -4), (112, 124, -2)], [2.4, 1.6, .2])]
for i, (P, R_) in enumerate(BO): T(gnarl(P, R_, TB_ if P[-1][0] < 0 else TBD, 8, 12, .1, 1.6))
q = random.Random(5)
for P, R_ in BO: # leaves to the left, fire to the right
    L_ = Limb(P, R_, (.1, 0, 1)); big = R_[0] > 5
    for u in ((.5, .72, .97) if big else (.55, .97)):
        c = L_.pos(u); hot = c.x > -1.0 if abs(P[-1][0]) > 5 else True
        if hot: TG(blaze(tuple(c - UP * 1.5), (30 if big else 22) * q.uniform(.8, 1.15), (5.6 if big else 4.2), 9, (EMB, EMBL, EMBD), (q.uniform(-2, 5), 0, 0), int(u * 90 + c.x)))
        else:
            for k in range(3): o = Vector((q.uniform(-13, 13), q.uniform(-3, 9), q.uniform(-7, 7))); w = q.uniform(9, 14); LV = rock(tuple(c + o), (w * 2.1, w * 1.35, w * 1.7), (LF, LFD, LF)[k], int(u * 50 + k * 7 + abs(c.x)), 22, rot(0, q.uniform(0, 90), 0), 16); T(LV, pelt(LV, 22, 4.6, lambda p, c=c + o: ((p.x - c.x) * .5, -1.2, (p.z - c.z) * .5), lambda p: w * .95, lambda p, k_: 0 if k_ < .45 else 1 if k_ < .8 else 2, LFT, k + int(u * 20), None, .3, -.06, .55, .3))
T(chain_([(-15, 60, -9), (-4, 52, -15), (10, 53, -13), (18, 60, -6)], 15, 9, 1.7, IRONL, 12, 6), chain_([(-6, 52, -15.5), (-7, 26, -19)], 15, 9, 1.7, IRON, 12, 6)); TG(ball((-7, 19, -19.4), 1.8, EMB, None, 1))
TG(ball((0, 30, -7.0), (4.4, 12, 2.6), EMB, None, 2), blaze((0, 20, -9.4), 24, 4.0, 9, seed=33)); TG(bits(26, (-30, 120), (40, 180), (-60, 6), .9, 41, SPK)); T(bits(16, (-120, 20), (40, 170), (-60, 6), .9, 42, SN))
for sd, P, y0, h in ((21, [(-150, 0, 40), (-90, 0, 56), (-30, 0, 38), (40, 0, 54), (110, 0, 40), (160, 0, 52)], 112, 80), (22, [(-120, 0, 70), (-50, 0, 58), (30, 0, 74), (130, 0, 62)], 150, 70)): TG(aurora(P, y0, h, 7.0, sd, 10))

for L in S.segs['worldtree']['mats'].values(): # it stands to one side, or its fire is a crown on the wolf's head
    for sh in L:
        for v in sh.bm.verts: v.co.x += 76

# ---- the gate: the porch of a hall that isn't there any more
g = Asset('RagnaGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); GF = lambda *t, mt='m': A_('frame', *t, mt=mt, a=g)
for q in (1, -1):
    X_ = q * 17.4; GF(stone((X_, -.4, .6), 8.4, 5.0, 8.4, 4 + q, (0, 0), RS)[0], loft([[Vector((X_ + math.cos(a) * r, y, .2 + math.sin(a) * r)) for a in [math.radians(45 + 90 * i) for i in range(4)]] for y, r in ((2, 4.7), (30, 4.0), (34, 4.6))], WOOD, 20))
    # two beasts wound into a pattern climb up the posts
    for s, c in ((0, GOLD), (1, CRIM)): GF(tube([(X_ + 1.9 * math.sin(k * math.pi / 2 + s * math.pi), 5.4 + k * 3.0, -3.0 - .45 * math.cos(k * math.pi / 2 + s * math.pi)) for k in range(9)], [.62, .7, .7, .7, .7, .7, .7, .6, .45], c, 6, 26))
    H_, E_ = dhead((X_ - q * .2, 31.6, -3.6), rot(24, 0, 0), 1.7, GOLD, EMBL); GF(H_); GF(E_, mt='g')
    # the gable: boards that cross at the top and end in heads
    P0, P1 = Vector((q * 27, 28.6, -1.0)), Vector((-q * 5.0, 54.4, -1.0)); d = (P1 - P0).normalized(); z_ = -1.6 - .8 * (q > 0); GF(tube([P0 + Vector((0, 0, z_)), P0.lerp(P1, .5) + Vector((0, 0, z_)), P1 + Vector((0, 0, z_))], [1.9, 1.7, 1.4], WOODL, 6, 4, .5, V3), [tube([P0 + d * 1.0 + Vector((0, o, z_ - .6)), P1 - d * 2 + Vector((0, o, z_ - .5))], [.3, .3], GOLD, 4, 1, 1, V3) for o in (1.1, -1.1)]); H_, E_ = dhead(tuple(P1 + Vector((0, 0, z_))), rot(0, q * 90, 0) @ rot(28, 0, 0), 2.6, WOODL, EMBL); GF(H_); GF(E_, mt='g'); H_, E_ = dhead(tuple(P0 + Vector((q * .4, -.2, z_))), rot(0, -q * 90, 0) @ rot(6, 0, 0), 1.7, WOODL, EMBL); GF(H_); GF(E_, mt='g')
    F = []
    for i in range(7): # shingles behind them, snow on top
        a, b = Vector((q * 25.6, 28.8, 0)).lerp(Vector((0, 49.6, 0)), i / 7), Vector((q * 25.6, 28.8, 0)).lerp(Vector((0, 49.6, 0)), (i + 1.15) / 7); up = Vector((q * .62, .78, 0)); F += [facing([a + up * .9 + Vector((0, 0, -1.4)), b + up * .2 + Vector((0, 0, -1.4)), b + up * .2 + Vector((0, 0, 8)), a + up * .9 + Vector((0, 0, 8))], up), facing([a + up * .9 + Vector((0, 0, -1.4)), a - up * .1 + Vector((0, 0, -1.4)), a - up * .1 + Vector((0, 0, 8)), a + up * .9 + Vector((0, 0, 8))], (q, -.6, 0))]
    GF(_shape(F, lambda p, n: SNOW(p, n) if n[1] > .5 else WOODD(p, n)))
    GF(tread((q * 25.6, 7.0, -4.4), rot(-12, -q * 8, 0) @ rot(0, 0, 24), 5.4, [CRIM, CRIMD], 9, (70, 130) if q > 0 else (30, 84), .6, IRON, GOLD, 6 + q, 18, BONE), rock((q * 27, 2, 2), (9, 8, 8), RS, 12 + q), [spear_((q * (21.6 + 1.6 * i), 0, -3.4 + i), (q * (.1 + .12 * i), 1, .12), 17 - 2 * i, 1.6) for i in range(2)])
    # the doors
    sg = 'doorR' if q > 0 else 'doorL'; GD = lambda *t, mt='m': A_(sg, *t, mt=mt, a=g)
    for i in range(5): x0 = .15 + i * 2.56; GD(box((q * (x0 + 1.25), 12.9, .8), (2.46, 25.8, 1.4), (WOOD, WOODD, WOODL)[i % 3], None, .16))
    for y in (4.2, 12.6, 21.4): GD(box((q * 6.6, y, -.1), (12.6, 1.4, .5), IRON, None, .1), [ball((q * x, y, -.45), .34, GOLD, None, 1) for x in (1.6, 4.4, 7.2, 10.0, 12.2)], tube([(q * 9.6, y + .6, -.2), (q * 7.4, y + 2.6, -.2), (q * 5.4, y + 2.2, -.2), (q * 5.6, y + 1.2, -.2)], [.34, .3, .26, .1], IRON, 5, 8), tube([(q * 9.6, y - .6, -.2), (q * 7.4, y - 2.6, -.2), (q * 5.4, y - 2.2, -.2), (q * 5.6, y - 1.2, -.2)], [.34, .3, .26, .1], IRON, 5, 8))
    GD(ring(1.5, .32, GOLD, (q * 2.4, 11.0, -.9), rot(84, 0, 0), 14, 5), ball((q * 2.4, 12.5, -.6), .55, IRONL, None, 2), mt='c'); GD([rune(k, lambda x, y, yy=yy: (q * 10.9 + x, yy + y, -.05), 1.3, .13, .1, HEL) for k, yy in ((2, 8.4), (6, 17.0))] , mt='g')
GF(box((0, 29.8, -2.6), (31, 7.6, 3.4), WOODD, None, .3), box((0, 34.0, -2.8), (32.4, 1.1, 4.4), GOLD, None, .2), box((0, 25.7, -2.8), (31.6, .9, 4.0), GOLD, None, .2), loft([[Vector((x, y, z)) for x, y in ((-19, 34), (19, 34), (0, 48))] for z in (-1.0, .4)], WOODD, 20)); GF(link((0, 39.6, -1.9), rot(0, 0, 90), 11.4, 6.2, 1.0, IRONL, 16, 6), mt='c'); GF([link((q * 8.6, 38.8, -1.9), rot(0, 0, 90 + q * 6) @ rot(0, 80, 0), 9.6, 5.4, .9, IRON, 12, 6) for q in (1, -1)], mt='c'); GF(blaze((0, 38.4, -2.2), 3.4, 1.0, 9, seed=3), mt='g')
region_kit.sockets(g, GOLD)
resize(S, [n for n in S.segs if n.endswith('L')], 1.4, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
V_ = (0, 24, -.95)
region_kit.finish(S, g, [(['spearT', 'axeT', 'shieldL', 'tealL', 'helmL', 'arrowL', 'runeT', 'archT', 'runeL', 'rune2L', 'cairnL', 'fireL'], 2, V_, 8), (['prowT', 'mastT', 'oarL', 'kegL', 'hoardL', 'ankL', 'shardT', 'pillT', 'shardL', 'shard2L', 'hoofL', 'iceL'], 2, V_, 8), (['rootT', 'stumpT', 'emberL', 'rootL', 'coalL', 'eggL', 'lampR', 'stairs', 'ledgeR'], 2, V_, 8), *[([n], 0, (0, 11, -.33), 6) for n in ('houseB', 'bladeB', 'ringB', 'perchB', 'shipB', 'ribsB', 'bridgeB', 'hornB', 'knotB', 'spanB')], (['cliffR', 'cliffS', 'farpeak', 'farspear', 'farroot'], 3, (0, 40, -1.0), 32), (['worldtree'], 0, (0, 60, -1.15), 100)], 'ragna', (.012, .06, .07), sys.argv)
