"""Thistledown Moor's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_moor1.py [-- look back WildHaggis]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from moor_kit import *
from moor_kit import _t
out = {}
BG = (.62, .64, .66)

# ------------------------------------------------------------------ Wild Haggis: two long legs, two short ones, made for running round a hill. On the flat it leans
h = Asset('WildHaggis').seg('body', (0, 5.2, 0)).seg('face', (0, 5.3, -3.0), 'body').seg('tuft', (.5, 8.0, -1.2), 'body').seg('tail', (.4, 6.4, 3.4), 'body').seg('earR', (2.4, 7.2, -2.0), 'body').seg('earL', (-2.4, 5.9, -2.0), 'body')
LEAN = rot(0, 0, 21); C = Vector((0, 5.5, 0)); RAD = Vector((3.05, 2.75, 3.5))
for F_, z in (('F', -1.7), ('B', 1.8)):
    for sg, x, y, k in (('R', 1.9, 5.6, 3.1), ('L', -1.9, 3.1, 1.5)): h.seg('leg' + F_ + sg, (x, y, z)).seg('shin' + F_ + sg, (x * 1.22, k, z + (-.75 if F_ == 'F' else .75)), 'leg' + F_ + sg)
h.add('body', ball(tuple(C), tuple(RAD), t_(PEAT), LEAN, 3)); GOLD = [PEAT, ('#6c2c1c', '#cc7444'), ('#7c4418', '#e0a050')]; q_ = random.Random(7)
for j, (la, n) in enumerate(((-42, 13), (-24, 18), (-6, 21), (12, 21), (30, 18), (48, 13), (68, 8))): # rows of tufts, each lying over the one below
    for i in range(n):
        a = (i + .5 * (j % 2)) / n * math.tau; l = math.radians(la); d = Vector((math.cos(l) * math.sin(a), math.sin(l), -math.cos(l) * math.cos(a)))
        if d.z < -.62 and -.5 < d.y < .42: continue # its face
        p = C + LEAN @ Vector((d.x * RAD.x, d.y * RAD.y, d.z * RAD.z)) * .93; nn = (LEAN @ Vector((d.x / RAD.x, d.y / RAD.y, d.z / RAD.z))).normalized(); dn = Vector((0, -1, .25)); dn = (dn - nn * dn.dot(nn)).normalized() if abs(nn.y) < .97 else Vector((nn.x, 0, .5)).normalized(); L = q_.uniform(1.6, 2.7); sw = nn.cross(dn) * q_.uniform(-.7, .7)
        h.add('body', lock(p - nn * .25, p + dn * L + nn * .55 + sw, .5, GOLD[q_.randrange(3)], nn * .62 - sw * .3, 5, 3, .85))
for i in range(6): a = i / 6 * math.tau; h.add('tuft', lock((.55 + math.sin(a) * .3, 7.4, -1.1 - math.cos(a) * .3), (.7 + math.sin(a) * 1.5, 9.5 - .5 * (i % 2), -1.5 - math.cos(a) * 1.2), .42, GOLD[1 + i % 2], Vector((math.sin(a), 0, -math.cos(a))) * .3, 4, 3))
FELT = ('#a05c48', '#f4bc98'); h.add('face', blob([ball((0, 4.9, -3.6), (1.35, 1.1, 1.3), t_(FELT)), ball((0, 4.6, -4.5), (.95, .78, .8), t_(FELT)), ball((0, 5.7, -2.9), (2.0, 1.3, 1.0), t_(GOLD[1]))], .14, 460, 3))
adds(h, 'face', button((0, 4.95, -5.25), .52, HEATH, rot(14, 0, 0), 4, 10)); h.add('face', tube([(-.42, 4.12, -5.05), (0, 3.98, -5.22), (.42, 4.12, -5.05)], [.05, .09, .05], INKM, 4, 4)) # a button nose
for q in (1, -1): h.add('face', ball((q * .98, 5.55, -4.02), (.27, .33, .22), INKM, None, 2)); h.add('face', ball((q * 1.02, 5.67, -4.2), .09, '#ffffff', None, 1), 'g')
for i in range(5): x = -1.5 + .75 * i; h.add('face', lock((x * .8, 7.0, -2.7), (x * 1.15, 5.98 + .12 * abs(x), -4.1 + .24 * abs(x)), .4, GOLD[(i + 1) % 3], (0, .55, -.6), 4, 3))
for q, sg, y in ((1, 'R', 7.2), (-1, 'L', 5.9)): h.add('ear' + sg, tube([(q * 2.2, y, -2.0), (q * 3.2, y + .5, -2.3), (q * 4.2, y + .35, -2.4)], [.36, .66, .05], t_(FELT), 7, 5, .4, V3)); h.add('ear' + sg, tube([(q * 2.4, y + .05, -2.2), (q * 3.2, y + .48, -2.52), (q * 3.8, y + .38, -2.56)], [.2, .4, .04], t_(ROSE), 6, 4, .3, V3))
T0 = Vector((.35, 6.3, 3.1)); TD = Vector((.1, .42, 1)).normalized(); MT = turn_to(TD) # tied off with string, as it should be
h.add('tail', lathe([(1.2, -.3), (.62, .3), (.5, .55), (.75, .9), (1.35, 1.7), (1.15, 1.6), (.02, .8)], t_(FELT), 14, tuple(T0), MT, 60, lambda a, y: 1 + (.16 * math.cos(7 * a) if y > .7 else 0))); [h.add('tail', ring(.58, .15, t_(CREAM), tuple(T0 + TD * (.42 + .2 * i)), MT, 12, 4)) for i in range(2)]; h.add('tail', tube([T0 + TD * .5 + Vector((.5, 0, 0)), T0 + Vector((1.2, -.5, .6)), T0 + Vector((1.3, -1.5, .5))], [.12, .12, .16], t_(CREAM), 4, 5))
SOCK = [RUST, CREAM]
for F_, z, zk, zf in (('F', -1.7, -2.45, -1.9), ('B', 1.8, 2.55, 2.0)):
    for sg, x, y, k in (('R', 1.9, 5.6, 3.1), ('L', -1.9, 3.1, 1.5)):
        xk = x * 1.22; h.add('leg' + F_ + sg, tube([(x, y, z), (xk, (y + k) / 2, (z + zk) / 2 - .05), (xk, k, zk)], [1.0, .82, .62], t_(PEAT), 9, 5, 1, V3)); LG = Limb([(xk, .3, zf), (xk, k * .5, (zk + zf) / 2), (xk, k + .1, zk)], [.56, .56, .66], V3); nr = 4 if sg == 'R' else 2
        h.add('shin' + F_ + sg, knit(on_limb(LG, .06, .98), 6, nr, lambda i, j: SOCK[j % 2], .16)); h.add('shin' + F_ + sg, ring(.68, .2, t_(MUST), (xk, k + .02, zk), None, 12, 5)); h.add('shin' + F_ + sg, blob([ball((xk, .5, zf - .25), (.72, .5, .95), t_(CHAR)), ball((xk + .22, .38, zf - .85), (.4, .38, .5), t_(CHAR)), ball((xk - .22, .38, zf - .85), (.4, .38, .5), t_(CHAR))], .1, 160, 1))
out['WildHaggis'] = h

# ------------------------------------------------------------------ Woolly Jumper: a sheep in its own wool. Very proud of it, and cannot stand still
w = Asset('WoollyJumper').seg('body', (0, 7.4, 0)).seg('neck', (0, 9.0, -3.4), 'body').seg('head', (0, 11.6, -4.6), 'neck').seg('fleece', (0, 7.6, 3.8), 'body').seg('tail', (0, 8.0, 6.3), 'fleece').seg2('ear', (1.1, 12.2, -4.6), 'head')
for F_, z in (('F', -2.3), ('B', 2.7)): w.seg2('leg' + F_, (1.75, 6.4, z), 'body').seg2('shin' + F_, (1.95, 3.4, z + (.45 if F_ == 'F' else .7)), 'leg' + F_)
FACE, HOOFW = ('#1e1828', '#5c5064'), ('#14101c', '#463c54')
BD = Limb([(0, 7.5, 4.7), (0, 7.35, 2.6), (0, 7.4, 0), (0, 7.9, -2.2), (0, 9.2, -3.7), (0, 10.4, -4.3)], [2.75, 3.15, 3.15, 2.95, 2.1, 1.7], (1, 0, 0))
YOKE = {4: (CREAM, CREAM), 5: (RUST, CREAM), 6: (CREAM, HEATH), 7: (HEATH, CREAM), 8: (CREAM, CREAM)} # a Fair Isle yoke: two colours a row, never more
w.add('body', knit(on_limb(BD, .03, .9), 16, 9, lambda i, j: YOKE[j][i % 2] if j in YOKE else TEAL, .3))
w.add('body', ribs(on_limb(BD, 0, 1, 1.02), 22, -.0, .085, [RUST], .26, rows=1))
w.add('neck', ribs(on_lathe([(2.1, 9.0), (2.42, 9.5), (2.4, 10.4), (1.95, 11.0), (1.3, 10.8)], (0, 0, -4.1), None), 13, .02, .98, [RUST], .2, rows=3)) # the rolled collar
w.add('fleece', blob([ball((0, 7.7, 4.9), (2.75, 2.7, 1.7), t_(CREAM))] + [ball((math.sin(a) * 1.75, 7.7 + math.cos(a) * 1.7, 5.5), 1.15, t_(CREAM)) for a in [k / 7 * math.tau for k in range(7)]] + [ball((0, 7.8, 6.2), 1.2, t_(CREAM))], .22, 620, 1)); w.add('tail', blob([ball((0, 8.3, 6.9), (.75, .75, .7), t_(CREAM)), ball((0, 7.6, 7.4), (.62, .8, .6), t_(CREAM)), ball((0, 6.8, 7.5), (.48, .6, .46), t_(CREAM))], .15, 180, 1))
w.add('head', blob([ball((0, 11.9, -4.9), (1.25, 1.35, 1.35), t_(FACE)), ball((0, 11.3, -6.3), (.92, .95, 1.1), t_(FACE)), ball((0, 10.9, -7.1), (.72, .68, .62), t_(FACE))], .13, 520, 3)); w.add('head', blob([ball((x, y, z), r, t_(CREAM)) for x, y, z, r in ((0, 13.3, -4.7, 1.1), (.95, 13.0, -4.4, .85), (-.95, 13.0, -4.4, .85), (.55, 13.2, -5.5, .75), (-.5, 13.25, -5.55, .78), (0, 12.9, -3.6, 1.0), (0, 14.0, -4.5, .8))], .17, 460, 1)) # a topknot
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 1.02, 12.0, -5.75)); m = rot(0, -q * 42, 0); w.add('head', ball(tuple(e), (.44, .42, .3), t_(('#a8700c', '#f8d468')), m, 2)); w.add('head', box(tuple(e + m @ Vector((0, -.04, -.28))), (.5, .16, .1), INKM, m)); w.add('head', ball(tuple(e + m @ Vector((0, .17, .0))), (.5, .33, .38), t_(FACE), m, 2)); w.add('head', ball((q * .34, 11.05, -7.62), (.15, .1, .1), t_(ROSE), None, 1)) # half asleep, even in the air
    w.add('ear' + sg, tube([(q * 1.0, 12.3, -4.6), (q * 2.2, 12.25, -4.7), (q * 3.3, 11.6, -4.8)], [.34, .62, .06], t_(FACE), 7, 5, .42, V3)); w.add('ear' + sg, tube([(q * 1.3, 12.25, -4.84), (q * 2.2, 12.2, -4.96), (q * 2.9, 11.75, -5.0)], [.16, .36, .04], t_(ROSE), 6, 4, .3, V3))
    for F_, z in (('F', -2.3), ('B', 2.7)):
        zk = z + (.45 if F_ == 'F' else .7); zf = z - (.1 if F_ == 'F' else .15); SL = Limb([(q * 1.95, 3.1, zk), (q * 1.95, 4.8, (z + zk) / 2), (q * 1.7, 6.9, z)], [.86, 1.15, 1.55], V3)
        w.add('leg' + F_ + sg, knit(on_limb(SL, .08, 1), 8, 3, TEAL, .24)); w.add('leg' + F_ + sg, ribs(on_limb(SL, 0, 1, 1.12), 9, 0, .2, [RUST], .22, rows=1)); w.add('shin' + F_ + sg, tube([(q * 1.95, 3.6, zk), (q * 1.97, 2.0, (zk + zf) / 2 + .1), (q * 1.98, .7, zf)], [.55, .4, .45], t_(FACE), 8, 5, 1, V3)); w.add('shin' + F_ + sg, lathe([(.02, 0), (.72, 0), (.68, .3), (.5, .95), (.02, 1.0)], t_(HOOFW), 9, (q * 1.98, 0, zf - .1), None, 30))
w.add('body', lock((.4, 5.0, 4.5), (1.7, 3.6, 5.6), .14, RUST, (.2, -.9, .3), 4, 6, 1, None, .6)) # a loose end. Better not to pull it
out['WoollyJumper'] = w

# ------------------------------------------------------------------ Itsy Bitsy Piper: climbed up a waterspout once and is still telling everybody, on three drones and a chanter
s = Asset('ItsyPiper').seg('body', (0, 7.4, -1.5)).seg('head', (0, 7.4, -3.4), 'body').seg('bag', (0, 8.0, .6), 'body').seg('chanter', (0, 6.7, -5.4), 'head').seg2('palp', (1.0, 7.2, -5.0), 'head').seg2('fang', (.5, 6.6, -5.5), 'head')
PLUMM, EBON, IVO = ('#2c1838', '#7c5090'), ('#1a1424', '#5a4c68'), ('#c0a070', '#fbecc8')
for k_, z in zip('ABCD', (-4.2, -2.9, -1.4, .2)): s.seg2('leg' + k_, (1.7, 7.2, z))
s.add('body', blob([ball((0, 7.4, -2.0), (2.1, 1.6, 2.5), t_(PLUMM)), ball((0, 7.7, .3), (1.3, 1.2, 1.4), t_(PLUMM))], .18, 420, 2))
s.add('head', blob([ball((0, 7.7, -4.0), (1.85, 1.65, 1.7), t_(PLUMM)), ball((.62, 6.9, -5.1), (.75, .85, .75), t_(PLUMM)), ball((-.62, 6.9, -5.1), (.75, .85, .75), t_(PLUMM))], .14, 560, 2))
for x, y, z, r in ((.58, 8.15, -5.42, .56), (1.42, 8.35, -4.98, .36), (1.72, 8.75, -4.1, .3), (.5, 9.02, -4.88, .27)):
    for q in (1, -1): s.add('head', ball((q * x, y, z), r, t_(('#0c0814', '#3c2c50')), None, 2)); s.add('head', ball((q * x + r * .2, y + r * .42, z - r * .84), r * .24, '#ffd070', None, 1), 'g') # eight beads
SETT = [(HEATHD, 1.6), (CREAM, .4), (HEATHD, 1.6), (MOSS, .8), (MUST, .5), (MOSS, .8)]
BM = rot(76, 0, 0); BAG = on_lathe([(.5, -.4), (2.3, .5), (3.75, 2.6), (4.15, 5.0), (3.5, 7.5), (2.1, 9.4), (.5, 10.3)], (0, 8.6, -.3), BM); s.add('bag', tartan(BAG, SETT, SETT, 3, 2, True, 0, (0, 9.4, 4.4), None, 1.6))
s.add('bag', ball(tuple(BAG(0, 1)), .62, t_(RUST), None, 2)); s.add('bag', ring(1.35, .3, t_(RUST), tuple(BAG(0, .06) * .5 + BAG(.5, .06) * .5), BM, 14, 5)); adds(s, 'bag', fringe([BAG(u / 22, .16) for u in range(22)], BM @ Vector((0, -1.3, 0)), 1.0, .14, [MUST, CREAM])) # the cover ends in a fringe
def drone(sg, p0, d, L, r):
    m = turn_to(d); s.add(sg, lathe([(.02, 0), (1.25 * r, 0), (1.25 * r, .1 * L), (.9 * r, .12 * L), (.9 * r, .36 * L), (1.2 * r, .38 * L), (1.2 * r, .43 * L), (.62 * r, .45 * L), (.62 * r, .56 * L), (1.0 * r, .58 * L), (.9 * r, .8 * L), (1.3 * r, .87 * L), (1.35 * r, .94 * L), (.8 * r, .99 * L), (.55 * r, .95 * L), (.02, .95 * L)], t_(EBON), 11, tuple(p0), m, 35))
    for a, b, k, c in ((.09, .13, 1.45, IVO), (.375, .435, 1.4, IVO), (.565, .6, 1.2, SILVER), (.87, .93, 1.52, IVO)): s.add(sg, lathe([(k * r * .8, a * L), (k * r, (a * .7 + b * .3) * L), (k * r, (a * .3 + b * .7) * L), (k * r * .8, b * L)], t_(c), 11, tuple(p0), m, 40))
    return Vector(p0) + Vector(d).normalized() * L * .5
D_ = [drone('bag', p, d, L, r) for p, d, L, r in (((0, 11.4, 2.6), (.04, 1, .3), 9.2, .62), ((2.0, 11.0, 2.2), (.5, 1, .26), 7.0, .52), ((-2.0, 11.0, 2.2), (-.5, 1, .26), 7.0, .52))]
for a, b in ((0, 1), (0, 2)): s.add('bag', tube([D_[a], (D_[a] + D_[b]) / 2 + Vector((0, -1.3, -.3)), D_[b]], [.17] * 3, t_(RUST), 5, 8, 1, V3))
for i in (1, 2): adds(s, 'bag', tassel(D_[i] + Vector((0, -.1, -.6)), 2.1, .34, MUST, (0, -1, -.1), 5, RUST))
CP0, CP1 = Vector((0, 6.5, -5.5)), Vector((0, 2.5, -8.2)); mc = turn_to(CP1 - CP0); Lc = (CP1 - CP0).length; s.add('chanter', lathe([(.02, 0), (.42, 0), (.42, .5), (.28, .6), (.34, Lc * .85), (.72, Lc * .97), (.7, Lc), (.4, Lc), (.02, Lc * .93)], t_(EBON), 10, tuple(CP0), mc, 35)); s.add('chanter', lathe([(.4, .35), (.52, .45), (.52, .65), (.36, .75)], t_(IVO), 10, tuple(CP0), mc, 40)); s.add('chanter', lathe([(.66, Lc * .92), (.84, Lc * .96), (.8, Lc * 1.01), (.6, Lc * 1.0)], t_(IVO), 10, tuple(CP0), mc, 40))
for q, sg in ((1, 'R'), (-1, 'L')):
    s.add('palp' + sg, tube([(q * 1.0, 7.0, -4.9), (q * 2.3, 6.6, -6.0), (q * 1.7, 5.2, -7.3), (q * .42, 4.6 - .5 * q, -7.0 + .25 * q)], [.34, .34, .28, .2], t_(PLUMM), 6, 9)); s.add('palp' + sg, ball((q * 1.95, 6.1, -6.75), .42, t_(IVO), None, 1)); s.add('fang' + sg, tube([(q * .55, 6.5, -5.5), (q * .72, 5.7, -5.9), (q * .5, 5.0, -5.8)], [.26, .2, .03], t_(IVO), 6, 4))
    for k_, z, kn, ft in zip('ABCD', (-4.2, -2.9, -1.4, .2), ((4.9, 10.6, -6.6), (6.3, 11.4, -3.6), (6.2, 11.2, .8), (4.7, 10.7, 4.4)), ((6.6, 0, -9.4), (9.6, 0, -4.4), (9.5, 0, 2.6), (7.0, 0, 8.6))):
        a, b, c = Vector((q * 1.5, 7.2, z)), Vector((q * kn[0], kn[1], kn[2])), Vector((q * ft[0], 0, ft[2])); j = b.lerp(c, .52) + Vector((q * .55, .5, 0))
        s.add('leg' + k_ + sg, tube([a, a.lerp(b, .5) + Vector((0, .35, 0)), b], [.42, .52, .4], t_(EBON), 7, 4, 1, V3)); s.add('leg' + k_ + sg, tube([b, j], [.42, .34], t_(EBON), 7, 1, 1, V3)); s.add('leg' + k_ + sg, tube([j, j.lerp(c, .6), c + Vector((0, .02, 0))], [.32, .24, .07], t_(EBON), 6, 3, 1, V3))
        for p_, d_, r_, c_ in ((b, (b - a).normalized() + (b - j).normalized(), .66, IVO), (j, j - b, .5, SILVER), (a.lerp(b, .42) + Vector((0, .33, 0)), b - a, .64, IVO)): s.add('leg' + k_ + sg, lathe([(r_ * .72, -.42 * r_), (r_, -.24 * r_), (r_, .24 * r_), (r_ * .72, .42 * r_)], t_(c_), 9, tuple(p_), turn_to(d_), 40))
        s.add('leg' + k_ + sg, ball(tuple(b), .5, t_(EBON), None, 1))
out['ItsyPiper'] = s
finish(out, dict(WildHaggis=10, WoollyJumper=14.5, ItsyPiper=20), sys.argv, BG)
