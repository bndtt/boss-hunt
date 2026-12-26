"""The Night Post's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_post2.py [-- look back GuessWho]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from post_kit import *
from post_kit import _t, _open
out = {}

# ------------------------------------------------------------------ Overdue Bill: a pelican with a mail bag for a beak. It means to deliver all of this tonight. It meant to last night, too
b = Asset('OverdueBill').seg('body', (0, 12.0, .4)).seg('neck', (0, 14.0, -1.4), 'body').seg('head', (0, 18.0, -3.0), 'neck').seg('bag', (0, 16.9, -3.6), 'head').seg2('wing', (2.2, 14.6, .2), 'body').seg2('tip', (8.2, 17.8, -.5), 'wing*').seg('tail', (0, 9.4, 2.8), 'body').seg2('foot', (1.3, 9.4, -.2), 'body')
for q in 'RL': b.segs['tip' + q]['parent'] = 'wing' + q
for i in range(3): b.seg('mail' + 'ABC'[i], ((0, 10.4, -9.4), (0, 11.6, -7.6), (0, 13.0, -6.0))[i], 'bag')
FEA, FEA2, BILL, BILL2, FOOTC = _t('#b89a78', '#fff2d6', .34), _t('#a08468', '#ecd2a8', .36), _t('#c8720c', '#ffc648'), _t('#a8241c', '#ff6a44'), _t('#c4560c', '#ff9c3c')
b.add('body', blob([tube([(0, 8.8, 3.0), (0, 10.6, 1.4), (0, 13.0, -.6), (0, 14.6, -1.2)], [1.3, 2.9, 2.9, 1.7], FEA, 16, 10, 1, (1, 0, 0)), ball((0, 11.4, -.4), (2.7, 2.8, 2.4), FEA)], .26, 760, 4))
b.add('neck', blob([tube([(0, 13.2, -1.2), (0, 15.0, -2.2), (0, 16.6, -1.8), (0, 18.0, -2.8)], [1.9, 1.35, 1.15, 1.3], FEA, 12, 10, 1, (1, 0, 0))], .2, 380, 3)); b.add('head', blob([ball((0, 18.4, -3.5), (1.65, 1.6, 1.9), FEA), ball((0, 18.0, -4.8), (1.15, 1.0, 1.0), FEA)], .16, 420, 3)); [b.add('head', tube([(x, 19.6, -3.0), (x * 1.6, 20.6, -2.2), (x * 2.4, 20.9, -1.0)], [.26, .2, .03], FEA2, 5, 5)) for x in (-.4, 0, .4)]
BD = Vector((0, -.60, -.80)).normalized(); BU = Vector((0, .80, -.60)).normalized(); BJ = Vector((0, 17.9, -4.6)) # the beak: along BD, its back towards BU
def bill(u, x, y): return BJ + BD * u + BU * y + Vector((x, 0, 0))
L_ = 11.0; WD = lambda u: 1.25 * (1 - .28 * smooth(0, .5, u)) * (1 if u < .9 else 1 - 4.2 * (u - .9)) + .22 * math.sin(max(0, u - .55) / .45 * math.pi)
b.add('head', loft([[bill(u * L_, math.cos(a) * WD(u), .35 + math.sin(a) * (.62 - .3 * u) * (1.25 if math.sin(a) > 0 else .5)) for a in [i / 12 * math.tau for i in range(12)]] for u in [i / 12 for i in range(13)]], lambda p, n: mix(BILL(p, n), BILL2(p, n), smooth(.8, .9, (Vector(p) - BJ).dot(BD) / L_)), 60)); b.add('head', tube([bill(L_ - .8, 0, .5), bill(L_ + .4, 0, .2), bill(L_ + .5, 0, -.9)], [.5, .46, .06], BILL2, 7, 6)); b.add('head', tube([bill(.2, 0, 1.15), bill(5, 0, .92), bill(9.6, 0, .62)], [.2, .16, .1], BILL2, 5, 6))
for q in (1, -1):
    b.add('head', ball((q * 1.38, 18.7, -4.1), (.3, .66, .62), BILL, rot(0, q * -22, 0), 2)); b.add('head', ball((q * 1.6, 18.7, -4.3), (.2, .38, .36), INKC, rot(0, q * -22, 0), 2)); b.add('head', ball((q * 1.72, 18.92, -4.54), .11, '#ffffff', None, 1)); b.add('head', tube([(q * 1.0, 19.36, -4.9), (q * 1.62, 19.42, -4.2), (q * 1.7, 19.1, -3.4)], [.08, .24, .08], FEA2, 5, 5))
# the bag: leather, hanging in the lower beak, open on top. The mouth no longer shuts
BM = rot(-13, 0, 0); BP = Vector((0, 16.9, -3.6)); bg = lambda u, x, y: BP + BM @ (bill(u, x, y) - BP)
def sack(u, a): d = 4.9 * math.sin(min(1, .14 + u * .9) * math.pi) ** .7; w = (1.2 + 1.35 * math.sin(min(1, .1 + u) * math.pi)) * (1 - .8 * max(0, u - .8) / .2); s = max(0, math.sin(a)); return bg(u * L_ * .98, math.cos(a) * w * (1 + .22 * s), -.5 - d * s ** .8)
b.add('bag', loft([[sack(u, a) for a in [math.pi * i / 10 for i in range(11)]] for u in [i / 10 for i in range(11)]], LEATH, 60)); RT = [sack(i / 8, 0) for i in range(9)]; [b.add('bag', tube([(p.x * q, p.y, p.z) for p in RT], [.3] * 9, BILL, 6, 12)) for q in (1, -1)]
for u in (.3, .66): # two straps with brass buckles
    b.add('bag', tube([sack(u, math.pi * i / 10) * 1.0 + (sack(u, math.pi * i / 10) - bg(u * L_, 0, -1)).normalized() * .02 for i in range(11)], [.34] * 11, LEATH2, 6, 14, 1, BD)); p = sack(u, math.pi / 2); adds(b, 'bag', [ball(tuple(sack(u, math.pi / 2 + q * .62) + (sack(u, math.pi / 2 + q * .62) - bg(u * L_, 0, -1)).normalized() * .24), (.42, .42, .42), BRASS, None, 1) for q in (1, -1)])
for q in (1, -1): N = (sack(.48, math.pi / 2 - q * 1.02) - bg(.48 * L_, 0, -1.2)).normalized(); adds(b, 'bag', wax(tuple(sack(.48, math.pi / 2 - q * 1.02) + N * .02), 1.0, face(N, -BD), 'h', WAX, 12, q))
BD2, BU2 = BM @ BD, BM @ BU
for i, (u, x, y, rz, k, c, f) in enumerate(((9.0, .1, -.1, 5, .74, PAPER, PAPER2), (7.6, -.3, .3, -9, .94, INKL, INKB), (6.2, .3, .2, 8, 1.06, PAPER, PAPER2), (4.8, -.2, .1, -5, 1.1, KRAFT, KRAFT2), (3.4, .2, -.1, 6, 1.0, PAPER, PAPER2))): # filed, more or less
    m = face((BD2 * .9 + BU2 * .3).normalized(), BU2) @ rot(0, 0, rz); sg = 'mail' + 'AABBC'[i]; b.add(sg, box(tuple(bg(u, x, y)), (4.9 * k, 3.4 * k, .22), c, m)); P = P_(bg(u, x, y), m); b.add(sg, mark([(-2.4 * k, 1.66 * k), (2.4 * k, 1.66 * k), (0, -.2 * k)], tuple(P(0, 0, -.14)), m, 1, f)); adds(b, sg, wax(tuple(P(0, 0, -.12)), .5, m, None, WAX, 9))
# wings held up against the night, and their feathers are the rim of a letter: red, cream, blue
def wingbone(u): C = [(2.0, 14.0, .2), (4.9, 16.5, -.3), (8.2, 17.8, -.5), (11.4, 17.4, .1), (13.9, 15.6, 1.0)]; return catmull(C, 40)[int(max(0, min(1, u)) * 40)]
def feather(root, ang, L, w, col, lift, back=.42): # hangs from the bone, turned outwards by ang
    d = Vector((math.sin(math.radians(ang)), -math.cos(math.radians(ang)) * math.cos(back), math.cos(math.radians(ang)) * math.sin(back))).normalized(); N = Vector((0, -math.sin(back), -math.cos(back))); N = (N - d * N.dot(d)).normalized(); m = face(N, -d); return plate([(x * w, -y * L) for x, y in ((-.34, -.02), (-.5, .4), (-.5, .82), (-.3, .96), (0, 1.0), (.3, .96), (.5, .82), (.5, .4), (.34, -.02))], .16, col, m, tuple(root + N * lift))
AIR = (INKB, FEA, WAX, FEA)
for i in range(16):
    u = (i + .3) / 15.5; sg = 'wingR' if u < .5 else 'tipR'; L = 5.2 + 2.2 * math.sin(min(1, u * 1.1) * math.pi / 2) - 1.6 * max(0, u - .85) * 6; f = feather(wingbone(u), 4 + 54 * max(0, u - .25) ** 1.25 * 1.2, L, 1.3, AIR[i % 4], .02 * (i % 2)); b.add(sg, f); b.add(sg[:-1] + 'L', mirror(f))
for i in range(11):
    u = (i + .3) / 10.6; sg = 'wingR' if u < .5 else 'tipR'
    for lift in (.3, -.3): f = feather(wingbone(u), 4 + 50 * max(0, u - .25) ** 1.25 * 1.2, 2.9 - .5 * u, 1.5, FEA if i % 2 else FEA2, lift); b.add(sg, f); b.add(sg[:-1] + 'L', mirror(f))
for sg, u0, u1 in (('wing', 0, .52), ('tip', .48, 1)): t = tube([tuple(wingbone(u0 + (u1 - u0) * i / 5)) for i in range(6)], [1.15 - .7 * (u0 + (u1 - u0) * i / 5) for i in range(6)], FEA, 9, 8); b.add2(sg, t)
for i in range(5): f = feather(Vector((0, 9.9, 2.4)), (i - 2) * 20, 3.6, 1.3, AIR[(i + 2) % 4], .03 * (i % 2), 1.0); b.add('tail', f)
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('foot' + sg, tube([(q * 1.2, 10.0, .2), (q * 1.4, 8.2, -.5), (q * 1.4, 6.6, -.2)], [.7, .34, .3], FOOTC, 7, 6)); m = rot(-24, q * -10, 0); b.add('foot' + sg, plate([(-.3, .4), (-1.25, -2.0), (-.6, -1.7), (0, -2.4), (.6, -1.7), (1.25, -2.0), (.3, .4)], .26, FOOTC, m @ rot(90, 0, 0), (q * 1.4, 6.5, -.3)))
out['OverdueBill'] = b

# ------------------------------------------------------------------ Guess Who: somebody has wrapped it very neatly, and nobody will ever find out what is inside
b = Asset('GuessWho').seg('body', (0, 12, 1)).seg('neck', (0, 14.6, -4.4), 'body').seg('head', (0, 17.4, -8.0), 'neck').seg('lip', (0, 14.6, -13.2), 'head').seg2('ear', (1.7, 18.6, -7.0), 'head').seg2('ant', (1.3, 19.4, -8.2), 'head').seg('label', (-9.4, 20.0, -8.6), 'antL').seg('bow', (0, 18.0, -1.6), 'body').seg('tail', (0, 13.8, 8.6), 'body')
LEG = dict(FR=(2.5, -3.2), FL=(-2.5, -3.2), BR=(2.4, 6.2), BL=(-2.4, 6.2))
for k, (x, z) in LEG.items(): b.seg('leg' + k, (x, 10.4, z)); b.seg('shin' + k, (x, 5.4, z - (.7 if k[0] == 'F' else -.5)), 'leg' + k)
KR, FUR, FUR2, TORN = _t('#7a4826', '#eab878', .5, .26), _t('#2a1a18', '#6e4c3c'), _t('#1a1012', '#4a3430'), _t('#b89c74', '#fff0d0', .3)
def crumple(rings, seed, j=.2, hard=7, col=KR, c0=True, c1=True):
    """Brown paper pulled tight over something: every facet its own tone."""
    rnd = random.Random(seed); return loft([[Vector(p) + Vector((rnd.uniform(-j, j), rnd.uniform(-j, j), rnd.uniform(-j, j))) for p in r] for r in rings], col, hard, c0, c1)
def oval(c, rx, ry, m=None, n=11, sq=.0): m = m or Matrix.Identity(3); return [Vector(c) + m @ Vector((math.cos(a) * rx * (1 + sq * abs(math.sin(2 * a))), math.sin(a) * ry * (1 + sq * abs(math.sin(2 * a))), 0)) for a in [i / n * math.tau for i in range(n)]]
BODY = [(-5.6, 2.2, 2.6, 14.0), (-4.2, 3.3, 4.0, 13.8), (-1.6, 3.9, 4.9, 13.4), (1.6, 3.8, 4.4, 12.9), (4.6, 3.7, 3.9, 12.6), (7.2, 3.4, 3.5, 12.6), (9.0, 2.3, 2.5, 12.7)]
def bsec(z):
    for a, c in zip(BODY, BODY[1:]):
        if a[0] <= z <= c[0]: u = (z - a[0]) / (c[0] - a[0]); return [a[i] + (c[i] - a[i]) * u for i in (1, 2, 3)]
b.add('body', crumple([oval((0, y, z), w, h, None, 12, .08) for z, w, h, y in [(z, *bsec(z)) for z in (-5.6, -4.2, -2.8, -1.4, .2, 1.8, 3.4, 5.0, 6.6, 8.0, 9.0)]], 5, .24))
nk = [((0, 14.0, -3.8), 2.7, 3.5, 20), ((0, 15.0, -5.4), 2.4, 3.0, 26), ((0, 16.2, -6.8), 2.1, 2.5, 30), ((0, 17.0, -8.0), 1.9, 2.1, 30)]; b.add('neck', crumple([oval(c, rx, ry, rot(a, 0, 0), 11) for c, rx, ry, a in nk], 8, .2))
hd = [((0, 18.0, -6.0), 1.2, 1.3, -10), ((0, 17.8, -7.0), 2.05, 2.0, -14), ((0, 17.2, -8.6), 2.1, 2.05, -20), ((0, 16.4, -10.2), 1.75, 1.8, -24), ((0, 15.6, -11.8), 1.75, 1.8, -26)]; b.add('head', crumple([oval(c, rx, ry, rot(-a, 0, 0), 11) for c, rx, ry, a in hd], 11, .15, 7, KR, True, False))
# the nose has come through
JG = lambda c, rx, ry, m, n, j, seed: [Vector(c) + m @ Vector((math.cos(a) * rx * k, math.sin(a) * ry * k, (.9 if i % 2 else -.1) * j)) for i, a in enumerate([i / n * math.tau for i in range(n)]) for k in [1 + .1 * math.sin(i * 2.7 + seed)]]
HM = rot(26, 0, 0); b.add('head', loft([JG((0, 15.7, -11.6), 1.86, 1.92, HM, 18, 0, 0), JG((0, 15.25, -12.5), 2.2, 2.3, HM, 18, -1.0, 1)], TORN, 20, False, False)); b.add('head', loft([JG((0, 15.72, -11.6), 1.8, 1.86, HM, 18, 0, 0)[::-1], JG((0, 15.27, -12.46), 2.12, 2.22, HM, 18, -1.0, 1)[::-1]], KRAFTD, 20, False, False))
b.add('head', blob([tube([(0, 16.2, -10.6), (0, 15.3, -12.6), (0, 14.7, -14.2)], [1.4, 1.65, 1.6], FUR, 12, 6, 1, (1, 0, 0)), ball((0, 14.3, -14.6), (1.75, 1.5, 1.4), FUR)] + [ball((q * .85, 14.7, -15.2), (.7, .7, .6), FUR) for q in (1, -1)], .18, 620, 3)); [b.add('head', ball((q * .82, 14.86, -15.78), (.34, .42, .16), INKC, rot(0, q * -16, q * 18), 1)) for q in (1, -1)]
b.add('lip', blob([tube([(0, 14.2, -12.4), (0, 13.4, -13.8), (0, 13.0, -14.8)], [1.2, 1.15, .9], FUR2, 10, 5, .7, (1, 0, 0))], .16, 260, 2)); b.add('lip', tube([(0, 13.0, -12.4), (.1, 11.6, -12.2), (0, 10.4, -12.5)], [.6, .55, .05], FUR2, 7, 6))
for q, sg in ((1, 'R'), (-1, 'L')):
    # one can see out through a tear, and hopes not to be seen
    N = Vector((q * .94, .24, -.26)).normalized(); m = face(N); E = Vector((q * 2.12, 17.6, -8.6)); star_ = lambda r, k, s: [(math.cos(a) * r * (k if i % 2 else 1) * 1.15, math.sin(a) * r * (k if i % 2 else 1)) for i, a in enumerate([j / 14 * math.tau + s for j in range(14)])]
    b.add('head', plate(star_(1.32, .74, .2), .1, TORN, m, tuple(E))); b.add('head', mark(star_(1.02, .78, .5), tuple(E + N * .09), m, 1, FUR2)); b.add('head', ball(tuple(E + N * .1), (.62, .56, .3), '#e88a1c', m, 2)); b.add('head', ball(tuple(E + N * .34 + Vector((0, 0, -.06))), (.34, .28, .14), INKC, m, 1)); b.add('head', ball(tuple(E + N * .46 + Vector((0, .16, -.14))), .1, '#ffffff', None, 1))
    b.add('ear' + sg, crumple([oval((q * (1.5 + 1.0 * i), 18.7 + .35 * i, -6.9 + .1 * i), (.5, .95, .8, .1)[i], (.4, .6, .45, .08)[i], rot(0, 90, 0), 6) for i in range(4)], 3 + q, .06))
    A_ = [(0, 0), (2.0, .3), (3.4, -.5), (5.8, -.7), (8.0, .1), (9.8, 1.7), (11.4, 4.2), (9.5, 3.7), (9.7, 6.4), (7.8, 4.7), (7.2, 7.2), (5.7, 4.8), (4.6, 6.6), (3.9, 3.7), (2.2, 1.6), (0, 1.2)] # an antler. Certainly not an antler
    am = rot(0, 0, 0) @ rot(-16, 14, 5); P = P_((1.0, 18.8, -8.0), am); rnd = random.Random(4); pl = plate(A_, 1.0, KR, am, tuple(P(0, 0, 0)), .42, 6, (6.2, 2.2))
    for v in pl.bm.verts: v.co += Vector((rnd.uniform(-.1, .1), rnd.uniform(-.1, .1), rnd.uniform(-.1, .1)))
    pl.bm.normal_update(); T = [pl] + twine([P(3.0 + .35 * math.cos(a), 1.5 + 2.1 * math.sin(a), .72 * math.cos(a)) for a in [i / 12 * math.tau for i in range(13)]], .16, 14, STRW, STRR, 4) + twine([P(7.0 + .3 * math.cos(a), 2.1 + 3.1 * math.sin(a), .66 * math.cos(a + .3)) for a in [i / 12 * math.tau for i in range(13)]], .16, 18, STRW, STRR, 4); [b.add('ant' + sg, s if q > 0 else mirror(s)) for s in T]
adds(b, 'label', twine([(-9.4, 20.2, -8.4), (-9.5, 19.0, -8.7), (-9.4, 18.0, -8.8)], .11, 6, STRW, STRR, 4) + tag((-9.4, 18.4, -8.8), 1.35, rot(0, 16, 0)))
# twine both ways, a bow where the lines meet
def hoop(z, k=1.04, tilt=0): w, h, y = bsec(z); return [Vector((math.sin(a) * w * k * 1.04, y + math.cos(a) * h * k * 1.02, z + tilt * math.cos(a))) for a in [i / 14 * math.tau for i in range(15)]]
for z in (-1.6, 5.2): adds(b, 'body', twine(hoop(z), .27, 34, STRW, STRR, 5))
TOPL = [Vector((0, bsec(z)[2] + bsec(z)[1] * 1.05, z)) for z in (-5.2, -3.4, -1.6, 1, 3.4, 5.2, 7.2, 8.8)]; BOT = [Vector((0, bsec(z)[2] - bsec(z)[1] * 1.05, z)) for z in (8.8, 7.2, 5.2, 3.4, 1, -1.6, -3.4, -5.2)]; adds(b, 'body', twine(TOPL + [Vector((0, 12.7, 9.5))] + BOT, .27, 52, STRW, STRR, 5))
adds(b, 'bow', bow((0, 18.7, -1.6), 3.3, rot(28, 0, 0), .3, STRW, STRR, True, 12)); adds(b, 'neck', twine([Vector((math.sin(a) * 2.5, 15.6 + math.cos(a) * 2.75, -6.0 - math.cos(a) * 1.55)) for a in [i / 12 * math.tau for i in range(13)]], .22, 24, STRW, STRR, 4))
# paid for, and more than once
for q in (1, -1):
    F = lambda y, z: Vector((q * (bsec(z)[0] * math.cos(math.asin(max(-1, min(1, (y - bsec(z)[2]) / bsec(z)[1])))) + .34), y, z)); N = lambda y, z: Vector((q, .55 * (y - bsec(z)[2]) / bsec(z)[1], 0)).normalized()
    for y, z, kd, r_, k in ((14.4, 1.2, ('moon', 'fish')[q > 0], 5, 1), (13.7, 3.6, ('bird', 'flower')[q > 0], -7, .84)): m = face(N(y, z)) @ rot(0, 0, r_); adds(b, 'body', stamp_(tuple(F(y, z)), 2.7 * k, 3.3 * k, m, kd, .1, 5, 6))
    m = face(N(13.6, 2.4)); adds(b, 'body', postmark(tuple(F(12.9, 2.2) + N(12.9, 2.2) * .16), 1.15, m, INKD, False))
    m = face(N(11.2, 2.6)); o = F(11.0, 3.2) + N(11, 3.2) * .1; adds(b, 'body', [mark([(-.5, -1.1), (.5, -1.1), (.5, .2), (.95, .2), (0, 1.2), (-.95, .2), (-.5, .2)], tuple(o + Vector((0, 0, dz))), m, .8, INKD) for dz in (0, -1.9)]) # this side up
b.add('tail', blob([tube([(0, 13.6, 8.6), (0, 13.6, 9.8), (0, 12.6, 10.6)], [.7, .75, .2], FUR, 8, 5, 1, (1, 0, 0))], .16, 160, 2)); b.add('body', loft([JG((0, 13.6, 8.7), .8, .8, None or Matrix.Identity(3), 12, 0, 0), JG((0, 13.6, 9.4), 1.25, 1.25, Matrix.Identity(3), 12, .5, 1)], TORN, 20, False, False))
for k, (x, z) in LEG.items(): # paper down to the knee, below it four very ordinary moose legs
    f = k[0] == 'F'; s = -1 if f else 1; kz = z + s * .7; b.add('leg' + k, crumple([oval((x, 11.6, z), 1.7, 2.1 if f else 2.4, rot(90, 0, 0), 8), oval((x, 9.6, z + s * .1), 1.45, 1.8, rot(90, 0, 0), 8), oval((x, 7.4, z + s * .5), 1.12, 1.25, rot(90, 0, 0), 8), oval((x, 5.2, kz), 1.05, 1.1, rot(90, 0, 0), 8)], ord(k[1]) + 3 * f, .12)); adds(b, 'leg' + k, twine([(x + math.cos(a) * 1.36, 7.9 + .1 * math.sin(2 * a), z + s * .42 + math.sin(a) * 1.52) for a in [i / 10 * math.tau for i in range(11)]], .17, 14, STRW, STRR, 4))
    b.add('leg' + k, loft([[Vector((x + math.cos(a) * r_, y - (.5 if i % 2 and y < 5 else 0), kz + math.sin(a) * r_)) for i, a in enumerate([j / 12 * math.tau for j in range(12)])] for y, r_ in ((5.5, 1.02), (4.5, 1.4))], TORN, 20, False, False))
    b.add('shin' + k, tube([(x, 5.8, kz), (x, 4.6, kz + s * .05), (x, 2.6, kz - s * .35), (x, 1.2, kz - s * .45)], [.9, .74, .58, .74], FUR, 9, 8, 1, V3)); b.add('shin' + k, ball((x, 5.4, kz), .98, FUR, None, 1)); [b.add('shin' + k, tube([(x + d * .42, 1.4, kz - s * .45 - .1), (x + d * .5, .7, kz - s * .45 - .5), (x + d * .46, .0, kz - s * .45 - .9)], [.52, .62, .66], INKC, 7, 3, 1.1, V3)) for d in (1, -1)]
out['GuessWho'] = b
exec(compile((pathlib.Path(__file__).parent / 'creatures_post_boss.py').read_text(), 'creatures_post_boss.py', 'exec')) if (pathlib.Path(__file__).parent / 'creatures_post_boss.py').exists() else None
finish(out, dict(OverdueBill=22, GuessWho=27, ReturnSender=74), sys.argv, (.13, .16, .32))
