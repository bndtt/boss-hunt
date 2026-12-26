"""Eavesdrop's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_eaves1.py [-- look back ScreechCowl]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from eaves_kit import *
from eaves_kit import _t, _shape
out = {}
BG = (.42, .30, .50)

# ------------------------------------------------------------------ Screech Cowl: turns its head right round with the wind, and has not been oiled since
c = Asset('ScreechCowl').seg('body', (0, .6, 0)).seg('head', (0, 6.5, 0), 'body').seg('puff', (0, 10.6, 0), 'body').seg2('wing', (1.9, 5.6, 0), 'body')
STK = [_t('#a8743c', '#fcd890'), _t('#b88850', '#ffe8b8'), _t('#8c5c34', '#dca868')] # yellow brick, or nobody would find it among the red ones
adds(c, 'body', bricked((0, 3.3, 0), (3.7, 4.6, 3.3), None, STK, .58, 1.2, 4)); c.add('body', box((0, 5.75, 0), (4.3, .5, 3.9), BRKD, None, .06)); c.add('body', box((0, 6.2, 0), (4.8, .5, 4.4), CRM, None, .1))
for y, xs in ((5.05, (-1.2, 0, 1.2)), (4.35, (-.62, .62)), (3.65, (-1.2, 0, 1.2)), (2.95, (-.62, .62)), (2.25, (0,))): # the red bricks on its breast
    for x in xs: c.add('body', plate([(-.5, .32), (.5, .32), (.5, -.08), (0, -.46), (-.5, -.08)], .3, TERRA, None, (x, y, -1.74), .3))
for q in (1, -1):
    c.add('body', lathe([(.95, .5), (.8, .95), (.62, 1.3)], BRKD, 8, (q * 1.0, .2, -.2), None, 40)); s = 'R' if q > 0 else 'L'
    for a in (-34, 0, 34): d = rot(0, a, 0) @ Vector((0, 0, -1)); p = Vector((q * 1.0, .62, -.35)); c.add('body', tube([p, p + d * .95 + Vector((0, .05, 0)), p + d * 1.75 + Vector((0, -.34, 0))], [.34, .33, .12], ZINC, 6, 5))
    for i, (y, L, w) in enumerate(((5.5, 3.9, 1.25), (5.7, 2.9, 1.2), (5.8, 1.9, 1.1))): # sheets of lead, dressed over each other
        c.add('wing' + s, plate([(-w, 0), (w, 0), (w * .92, -L * .6), (0, -L), (-w * .92, -L * .6)], .22, (LEAD, ZINC, ZINCL)[i], rot(0, -q * 90, 0) @ rot(-5, 0, 0), (q * (2.12 + .17 * i), y, .15 + .25 * i), .25))
c.add('head', lathe([(1.35, 6.35), (1.35, 6.9), (.02, 6.9)], LEADD, 14, (0, 0, 0), None, 40))
RUST = _t('#7c3820', '#e08850')
c.add('head', lathe([(2.0, 6.75), (2.55, 6.9), (2.75, 7.5), (2.8, 8.3), (2.62, 9.1), (2.15, 9.75), (1.3, 10.2), (.75, 10.35), (.75, 10.75), (.5, 10.75), (.45, 10.45), (.02, 10.45)], ZINC, 22, (0, 0, 0), None, 45), 'c')
for y, r in ((7.5, 2.78), (8.3, 2.84), (9.1, 2.66), (9.75, 2.18)): c.add('head', ring(r, .11, ZINCL, (0, y, 0), None, 22, 4))
FM = lambda q: rot(0, -q * 24, 0)
for q in (1, -1):
    m = FM(q); C = m @ Vector((q * .06, 8.35, -2.6)); W = lambda x, y, z, m=m, C=C: tuple(C + m @ Vector((x, y, z)))
    c.add('head', lathe([(1.36, 0), (1.5, .2), (1.36, .52), (1.12, .52), (1.08, .1), (.02, .1)], COPR, 18, tuple(C + m @ Vector((0, 0, .2))), m @ rot(-90, 0, 0), 40), 'c')
    c.add('head', lathe([(.02, 0), (1.12, 0), (1.12, .1), (.02, .1)], INKD, 16, W(0, 0, .02), m @ rot(-90, 0, 0), 30)); c.add('head', lathe([(.42, 0), (.94, 0), (.94, .1), (.42, .1)], WIN, 18, W(0, 0, -.1), m @ rot(-90, 0, 0), 30), 'g')
    c.add('head', ball(W(-q * .2, .22, -.28), .15, '#ffffff', None, 1), 'g')
    for i, y in enumerate((.95, .55)): c.add('head', box(W(0, y, -.3 - .06 * i), (2.3 - .1 * i, .4, .16), ZINCL if i else COPR, m @ rot(-24, 0, q * 9), .03)) # louvres for eyelids: it disapproves
    c.add('head', tube([(q * 1.0, 9.5, -1.7), (q * 1.95, 10.5, -1.75), (q * 2.7, 11.9, -1.3)], [.72, .55, .03], COPR, 7, 7, .5, V3), 'c') # ear tufts
c.add('head', tube([(0, 8.5, -2.75), (0, 7.95, -3.5), (0, 7.2, -3.42)], [.5, .4, .04], BRS, 7, 6, .8, (1, 0, 0)), 'c')
c.add('head', plate([(2.2, 7.4), (5.0, 7.0), (5.8, 8.4), (5.0, 9.9), (2.2, 9.0)], .16, COPR, Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0))), (0, 0, 0))); c.add('head', ring(2.45, .12, LEADD, (0, 8.25, .25), rot(90, 0, 0), 16, 4)) # the vane that turns it
c.add('puff', smoke((0, 10.7, 0), 4.6, 1.0, (.7, 0, .7), 3, 420))
out['ScreechCowl'] = c

# ------------------------------------------------------------------ Clean Sweep: one end for finding soot, the other for getting rid of it
a = Asset('CleanSweep').seg('body', (0, 5.4, 0)).seg('head', (0, 6.3, -3.4), 'body').seg('tongue', (0, 1.75, -9.0), 'head').seg('tail', (0, 6.0, 3.8), 'body').seg('tail2', (0, 9.2, 5.6), 'tail').seg('brush', (0, 12.0, 4.6), 'tail2').seg2('legF', (1.45, 5.0, -2.0)).seg2('legB', (1.5, 4.8, 2.7))
SOOT, SOOTL, BLK, ASH = _t('#38303c', '#94828c'), _t('#584c58', '#b4a0a4'), _t('#171424', '#443c54'), _t('#a8948c', '#fff0dc')
coat = lambda p, n: mix(SOOT(p, n), SOOTL(p, n), smooth(6.4, 8.2, p[1]))
BODY = blob([ball((0, 5.9, -1.4), (2.0, 2.2, 2.6), coat), ball((0, 6.0, 1.9), (2.1, 2.3, 2.6), coat), ball((0, 6.6, -3.1), (1.35, 1.5, 1.6), coat), tube([(0, 7.6, -3.4), (0, 8.35, -1), (0, 8.4, 1.6), (0, 7.4, 4.2)], [.4, .75, .75, .4], coat, 8, 8, 1, (1, 0, 0))], .2, 1300, 2, .05); a.add('body', BODY); T_ = tree_of(BODY)
for q in (1, -1): # the stripe every one of them wears, from the throat to the back
    L_ = Look((0, 5.6, -1.6), q * 82, 0); X = lambda P: [(q * x, y) for x, y in P]
    for P, c_, li in ((((1.9, -2.3), (3.0, -.9), (2.5, .3), (.3, 1.9), (-2.2, 2.75), (-2.1, 2.3), (.1, .7), (1.5, -.7)), ASH, .05), (((1.95, -1.85), (2.75, -.8), (2.3, .1), (.2, 1.5), (-1.9, 2.55), (.2, .98), (1.7, -.5)), BLK, .1)): a.add('body', paint(X(P), L_, T_, c_, li, .7))
q_ = random.Random(4)
for q in (1, -1): # the skirt
    for r_, (y0, y1, w, o_) in enumerate(((5.6, 2.5, .62, 2.05), (6.3, 3.9, .6, 2.12))):
        for i in range(10): z = -2.6 + i * .66 + .3 * r_; e = 1 - ((z - .6) / 5.6) ** 2 * .55; d = q_.uniform(-.3, .3); a.add('body', plate([(-w * .8, .2), (w * .8, .2), (w, -(y0 - y1) * .4), (w * .4 + .2, -(y0 - y1) * .8), (.55, -(y0 - y1) + d), (-w * .2, -(y0 - y1) * .72), (-w, -(y0 - y1) * .36)], .3, (SOOT, BLK, SOOTL)[(i + r_) % 3] if r_ else (BLK, SOOT)[i % 2], rot(0, -q * 90, 0) @ rot(9 + 7 * r_, 0, 0) @ Matrix.Diagonal((q * -1.0, 1, 1)), (q * (o_ * e - .42), y0, z), .3, 30, (0, -.6)))
SN = Limb([(0, 6.7, -4.2), (0, 6.2, -5.8), (0, 4.6, -7.4), (0, 2.6, -8.6), (0, 1.7, -9.1)], [1.35, 1.2, .8, .52, .42], (1, 0, 0), 1, 12)
a.add('head', blob([ball((0, 6.75, -4.0), (1.35, 1.35, 1.4), SOOT), tube([SN.pos(i / 8) for i in range(9)], [SN.r(i / 8) for i in range(9)], lambda p, n: (BLK if p[1] < 2.3 else ASH if n[1] < -.1 and p[1] > 3.4 else SOOTL)(p, n), 12, 14, 1, (1, 0, 0))], .15, 760, 2, .1))
for q in (1, -1):
    a.add('head', ball((q * 1.08, 6.75, -5.0), (.2, .27, .26), INKD, None, 2), 'c'); a.add('head', ball((q * 1.2, 6.88, -5.14), .08, '#ffffff', None, 1), 'g'); a.add('head', tube([(q * .85, 7.18, -5.3), (q * 1.22, 7.22, -4.95), (q * 1.3, 7.0, -4.5)], [.06, .13, .05], BLK, 5, 4))
    a.add('head', ball((q * 1.35, 8.0, -3.3), (.62, .66, .24), SOOT, rot(0, -q * 28, -q * 18), 2)); a.add('head', ball((q * 1.38, 7.98, -3.48), (.4, .44, .18), ROSE_, rot(0, -q * 28, -q * 18), 2))
    a.add('head', ball((q * .22, 1.62, -9.32), .1, INKD, None, 1))
a.add('tongue', tube([(0, 1.7, -9.0), (0, .95, -9.9), (0, .62, -11.0), (0, 1.0, -11.9)], [.15, .15, .14, .12], ROSE_, 6, 9, 1, (1, 0, 0)))
for i in range(3): a.add('tongue', plate([(math.cos(j / 18 * math.tau) * (.72 if j % 2 else .3), math.sin(j / 18 * math.tau) * (.72 if j % 2 else .3)) for j in range(18)], .12, (CRM, CRMD, CRM)[i], rot(-20, 0, 0) @ rot(0, 0, i * 10), (0, .82 + .12 * i, -11.45 - .3 * i))) # for the narrow ones
# neckerchief, and spare rods over the shoulder
a.add('head', tube([(1.35, 6.4, -3.6), (.95, 5.4, -4.5), (0, 5.1, -4.8), (-.95, 5.4, -4.5), (-1.35, 6.4, -3.6), (-.9, 7.7, -2.9), (0, 8.1, -2.8), (.9, 7.7, -2.9), (1.35, 6.4, -3.6)], [.32] * 9, ROSE_, 7, 24, 1, (0, 1, .3)))
for q in (1, -1): a.add('head', plate([(0, 0), (.75, -1.25), (.1, -1.6), (-.35, -1.0)], .2, ROSE_, rot(14, 0, q * 22), (q * .1, 5.1, -5.0)))
for i in range(3): a.add('body', ring(2.55 + .1 * i, .19, (WDEL, WDE, WDEL)[i], (.15 * i, 6.1, .6 + .36 * i), rot(90, 0, 0) @ rot(0, 0, -8), 26, 5))
for t in (20, 140, 250): a.add('body', ball((math.cos(math.radians(t)) * 2.7, 6.1 + math.sin(math.radians(t)) * 2.7, .95), (.34, .34, .62), BRS, None, 2), 'c')
for f, z, zz in (('legF', -2.0, -2.4), ('legB', 2.7, 2.5)):
    b = f == 'legB'; paint_ = (lambda p, n: mix(ASH(p, n), SOOT(p, n), smooth(3.3, 3.9, p[1]))) if not b else (lambda p, n: (BLK if p[1] < 1.3 else SOOT)(p, n))
    a.add2(f, blob([ball((1.45, 4.7, z), (.95, 1.4, 1.15), SOOT), tube([(1.5, 4.6, z), (1.62, 2.6, z + (.1 if b else -.15)), (1.6, .75, zz)], [.9, .72, .62], paint_, 10, 8), ball((1.6, .55, zz - .2), (.78, .55, .9), paint_)], .15, 520, 2, .06))
    if not b: a.add2(f, tube([(1.61, 2.15, z - .2), (1.61, 1.5, z - .26)], [.8, .78], BLK, 12, 1, 1, V3))
    for x in (-.4, 0, .4): a.add2(f, tube([(1.6 + x, .6, zz - .8), (1.6 + x * 1.2, .5, zz - 1.45), (1.6 + x * .9, .1, zz - (1.3 if not b else 1.8))], [.2, .19, .03], CRM, 5, 5))
CANE = [(0, 5.9, 3.6), (0, 6.8, 5.2), (0, 9.2, 5.6), (0, 11.4, 5.0), (0, 12.0, 4.5)]
a.add('tail', tube([(0, 6.0, 3.2), (0, 6.6, 5.0), (0, 8.0, 5.6)], [1.1, .62, .34], SOOT, 10, 7, 1, (1, 0, 0))); a.add('tail', tube([(0, 7.4, 5.4), (0, 8.4, 5.65), (0, 9.3, 5.62)], [.26] * 3, WDEL, 8, 4, 1, (1, 0, 0))); a.add('tail2', tube([(0, 9.1, 5.62), (0, 10.6, 5.35), (0, 12.0, 4.7)], [.26] * 3, WDEL, 8, 6, 1, (1, 0, 0))); a.add('tail2', lathe([(.36, -.5), (.4, -.3), (.4, .3), (.36, .5)], BRS, 9, (0, 9.2, 5.6), rot(-2, 0, 0), 30), 'c')
BM = rot(-14, 0, 0); BC = Vector((0, 12.2, 4.4))
for r0, L, n, col, dz, w in ((.5, 4.5, 34, BLK, .12, .3), (.5, 3.5, 28, SOOT, -.14, .3), (.4, 2.4, 22, SOOTL, -.4, .27)): # three crowns of bristles
    for i in range(n): t = (i + .5 * (dz < 0)) / n * math.tau; L_ = L * q_.uniform(.93, 1.05); d = Vector((math.cos(t), math.sin(t), 0)); a.add('brush', tube([tuple(BC + BM @ (d * r0 + Vector((0, 0, dz)))), tuple(BC + BM @ (d * L_ * .65 + Vector((0, 0, dz)))), tuple(BC + BM @ (d * L_ + Vector((0, 0, dz - .25))))], [w * .5, w, .04], col, 4, 2, .7, tuple(BM @ Vector((0, 0, 1)))))
a.add('brush', lathe([(.02, -.75), (.5, -.7), (.78, -.35), (.78, .35), (.5, .6), (.02, .65)], BRS, 12, tuple(BC), BM @ rot(90, 0, 0), 40), 'c')
out['CleanSweep'] = a

# ------------------------------------------------------------------ Catwalk: a front half, a back half, and the way from one to the other
k = Asset('Catwalk'); FX, RX = -2.3, 3.0; FZ, RZ = -3.4, 4.4
P0, P1 = Vector((FX + .9, 11.0, FZ + 2.0)), Vector((RX - .9, 11.0, RZ - 2.0)); FL = (P1 - P0); BR = lambda u: P0.lerp(P1, u) - Vector((0, 4 * 1.75 * u * (1 - u), 0)); SIDE = FL.cross(UP).normalized()
k.seg('front', (FX, 10.6, FZ)).seg('head', (FX, 13.4, FZ - 1.6), 'front').seg('jaw', (FX, 15.0, FZ - 2.8), 'head').seg2('ear', (0, 0, 0), 'head').seg('rear', (RX, 10.4, RZ)).seg('tail', (RX, 11.0, RZ + 1.9), 'rear').seg('tail2', (RX + 1.3, 15.4, RZ + 3.6), 'tail').seg('tail3', (RX + .4, 19.6, RZ + 2.8), 'tail2').seg('lamp', (RX - 1.0, 21.7, RZ + 1.6), 'tail3')
CREAMF, SEAL, SEALD, PNK = _t('#a88468', '#ffecc8'), _t('#30203c', '#8c6478'), _t('#1c1430', '#584464'), _t('#b85868', '#ffb0a8')
def coatc(lo, hi): # cream, and dark where the cold gets to it
    def f(p, n): return mix(SEAL(p, n), CREAMF(p, n), smooth(lo, hi, p[1]))
    return f
LG = coatc(.6, 4.9)
for nm, X, Z, front in (('F', FX, FZ, True), ('B', RX, RZ, False)):
    for q, s in ((1, 'R'), (-1, 'L')):
        x = X + q * (1.0 if front else 1.15); hip = (x, 9.4, Z - .2) if front else (x, 9.6, Z + .3); kn = (x + q * .12, 5.2, Z + .45) if front else (x + q * .3, 4.7, Z + 2.2); ft = (x - q * .25, .7, Z - .5) if front else (x - q * .1, .7, Z + .9)
        k.seg(f'leg{nm}{s}', hip).seg(f'shin{nm}{s}', kn, f'leg{nm}{s}')
        if front: k.add(f'leg{nm}{s}', blob([ball((x - q * .1, 9.7, Z), (.95, 1.55, 1.2), LG), tube([(x, 9.2, Z), (x + q * .06, 7.4, Z + .1), kn], [.95, .72, .5], LG, 11, 9), ball(kn, .5, LG)], .15, 420, 2))
        else: k.add(f'leg{nm}{s}', blob([ball((x, 9.4, Z + .1), (1.05, 1.95, 1.7), LG), tube([(x, 8.8, Z - .2), (x + q * .2, 6.6, Z + .7), kn], [1.15, .82, .46], LG, 10, 7), ball(kn, .48, LG)], .16, 460, 2))
        k.add(f'shin{nm}{s}', tube([kn, ((kn[0] + ft[0]) / 2, 2.9, (kn[2] + ft[2]) / 2 + (0 if front else .1)), (ft[0], .75, ft[2])], [.46, .4, .38], LG, 10, 11)); k.add(f'shin{nm}{s}', ball(kn, .47, LG, None, 2)); k.add(f'shin{nm}{s}', blob([ball((ft[0], .52, ft[2] - .35), (.62, .5, .85), SEAL)] + [ball((ft[0] + t * .33, .42, ft[2] - 1.0), (.24, .34, .34), SEAL) for t in (-1, 0, 1)], .11, 230, 1))
k.add('front', blob([ball((FX, 10.6, FZ + .1), (1.55, 2.2, 1.9), CREAMF), ball((FX, 11.6, FZ - .9), (1.25, 1.7, 1.3), CREAMF), tube([(FX, 11.4, FZ - .7), (FX, 13.4, FZ - 1.5), (FX, 15.2, FZ - 1.8)], [1.25, .92, .82], CREAMF, 10, 6, 1, (1, 0, 0)), ball((FX + .55, 10.4, FZ + 1.4), (1.45, 1.75, 1.0), CREAMF)], .18, 900, 2))
k.add('rear', blob([ball((RX, 10.4, RZ + .3), (1.65, 2.1, 2.1), CREAMF), ball((RX - .5, 10.3, RZ - 1.2), (1.45, 1.75, 1.0), CREAMF), ball((RX, 10.9, RZ + 1.7), (.9, 1.0, .8), CREAMF)], .18, 600, 2))
H = Vector((FX, 16.0, FZ - 2.3)); HP = lambda x, y, z: tuple(H + Vector((x, y, z)))
mask = lambda p, n: mix(SEAL(p, n), CREAMF(p, n), smooth(1.15, 2.1, (((p[0] - H.x) / 1.15) ** 2 + ((p[1] - H.y + .35) / 1.2) ** 2) ** .5 if p[2] < H.z - .2 else 9))
k.add('head', blob([ball(HP(0, .1, .1), (1.62, 1.4, 1.45), mask), ball(HP(0, -.45, -1.15), (.78, .66, .95), mask), ball(HP(.42, -.55, -1.7), (.46, .38, .42), mask), ball(HP(-.42, -.55, -1.7), (.46, .38, .42), mask), tube([HP(0, .75, -1.0), HP(0, -.05, -1.95)], [.42, .3], mask, 8, 3, 1, (1, 0, 0))], .13, 1000, 2))
k.add('jaw', ball(HP(0, -.98, -1.35), (.52, .3, .66), SEAL, None, 2)); k.add('head', plate([(-.24, .12), (.24, .12), (0, -.2)], .22, PNK, None, HP(0, -.2, -2.12)))
BLU = '#2c80d0'
for q, s in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 27, 0) @ rot(0, 0, q * 17); C = Vector(HP(q * .8, .27, -1.17)); W = lambda x, y, z, m=m, C=C: tuple(C + m @ Vector((x, y, z)))
    k.add('head', ball(W(0, 0, 0), (.6, .4, .3), SEALD, m, 2)); k.add('head', ball(W(0, -.03, -.13), (.5, .31, .24), BLU, m, 2), 'g'); k.add('head', ball(W(-q * .04, -.03, -.3), (.1, .29, .12), INKD, m, 2)); k.add('head', ball(W(q * .02, .26, -.12), (.62, .28, .36), SEAL, m, 2)); k.add('head', tube([W(q * .5, .06, -.12), W(q * .85, .2, 0), W(q * 1.15, .48, .2)], [.1, .07, .01], SEALD, 4, 4)) # half shut: it knows you are looking
    k.segs['ear' + s]['pivot'] = HP(q * 1.0, 1.0, 0)
    k.add('ear' + s, loft([[HP(q * .28, 1.05, -.4), HP(q * 1.62, .5, -.2), HP(q * 1.5, .45, .55), HP(q * .4, 1.0, .4)], [HP(q * .95, 2.1, -.25), HP(q * 1.95, 1.75, -.12), HP(q * 1.9, 1.75, .22), HP(q * .98, 2.1, .16)], [HP(q * 1.88, 3.12, .1), HP(q * 1.98, 3.08, .1), HP(q * 1.98, 3.08, .16), HP(q * 1.88, 3.12, .16)]], SEAL, 40)); k.add('ear' + s, plate([(q * .48, 1.12), (q * 1.5, .72), (q * 1.84, 1.78), (q * 1.86, 2.75), (q * 1.06, 2.05)], .1, PNK, rot(8, 0, 0), HP(0, -.02, -.24)))
    [k.add('head', tube([HP(q * .6, -.5 + .16 * j, -1.95), HP(q * 1.7, -.5 + .42 * j, -2.2), HP(q * 2.6, -.75 + .62 * j, -1.8)], [.035, .035, .01], CRM, 3, 4)) for j in (0, 1)]
for i in range(11): t = i / 11 * math.tau; k.add('front', ball((FX + math.sin(t) * 1.0, 13.0 - .28 * math.cos(t), FZ - 1.35 - math.cos(t) * .98), .26, CRM, None, 2), 'c') # pearls
k.add('front', lathe([(.02, -.62), (.3, -.5), (.42, -.1), (.3, .28), (.02, .4)], BRS, 9, (FX, 12.1, FZ - 2.52), None, 50), 'c')
# the way between: planks on ropes
N = 5
for i in range(N): k.seg('span' + 'ABCDE'[i], tuple(BR((i + .5) / N)))
RP = _t('#8c6038', '#f0c888'); yaw = Matrix((SIDE, UP, SIDE.cross(UP))).transposed()
for i in range(N):
    s = 'span' + 'ABCDE'[i]
    for j in (0, 1):
        u = (i + .25 + .5 * j) / N; p = BR(u); d = (BR(u + .02) - BR(u - .02)).normalized(); m = Matrix((SIDE, SIDE.cross(d).normalized() * (1 if SIDE.cross(d).y > 0 else -1), d)).transposed(); k.add(s, box(tuple(p + SIDE * (.08 if (i + j) % 2 else -.08)), (3.3, .22, FL.length / N / 2 * .84), (WDEL, WDE, WDEL)[(i * 2 + j) % 3], m, .04))
    for q in (1, -1):
        for y in (-.14, 1.9): k.add(s, tube([tuple(BR(v) + SIDE * q * (1.45 if y < 0 else 1.62) + Vector((0, y, 0))) for v in (i / N, (i + .5) / N, (i + 1) / N)], [.13] * 3, RP, 5, 2, 1, (.1, 1, 0)))
        k.add(s, tube([tuple(BR((i + .5) / N) + SIDE * q * 1.45 + Vector((0, -.1, 0))), tuple(BR((i + .5) / N) + SIDE * q * 1.62 + Vector((0, 1.9, 0)))], [.09, .09], RP, 4, 1, 1, V3))
for sg, u in (('front', 0), ('rear', 1)):
    p = BR(u); k.add(sg, box(tuple(p + Vector((0, -.05, 0))), (3.9, .4, .7), WDE, yaw, .06))
    for q in (1, -1): b = p + SIDE * q * 1.72; k.add(sg, box(tuple(b + Vector((0, .9, 0))), (.46, 2.5, .46), WDE, yaw, .06)); k.add(sg, ball(tuple(b + Vector((0, 2.35, 0))), .36, BRS, None, 2), 'c')
TL = [(RX, 10.8, RZ + 1.7), (RX + .7, 13.0, RZ + 3.2), (RX + 1.3, 15.4, RZ + 3.6), (RX + 1.2, 17.6, RZ + 3.4), (RX + .4, 19.6, RZ + 2.8), (RX - .3, 20.9, RZ + 2.2), (RX - 1.1, 21.1, RZ + 1.6), (RX - 1.5, 20.3, RZ + 1.4)]
TAILC = lambda p, n: mix(CREAMF(p, n), SEAL(p, n), smooth(11, 16, p[1]))
for sg, a_, b_, r0, r1 in (('tail', 0, 2, .62, .52), ('tail2', 2, 4, .52, .46), ('tail3', 4, 7, .46, .3)): k.add(sg, tube(TL[a_:b_ + 1], [r0, (r0 + r1) / 2, r1], TAILC, 9, 8, 1, (1, 0, 0))); k.add(sg, ball(TL[a_], r0 * .99, TAILC, None, 2))
LC = Vector((RX - 1.0, 19.6, RZ + 1.6)); k.segs['lamp']['pivot'] = (RX - 1.0, 20.75, RZ + 1.6)
k.add('lamp', tube([tuple(LC + Vector((0, 1.3, 0))), tuple(LC + Vector((0, .6, 0)))], [.06, .06], IRN, 4, 1, 1, V3)); k.add('lamp', lathe([(.85, .2), (.5, .5), (.15, .75), (.02, .78)], VERD, 8, tuple(LC), None, 30)); k.add('lamp', lathe([(.42, -.9), (.6, -.4), (.55, .2)], WIN, 8, tuple(LC), None, 60), 'g'); k.add('lamp', lathe([(.02, -1.15), (.5, -1.1), (.5, -.88), (.02, -.86)], VERD, 8, tuple(LC), None, 30)); [k.add('lamp', strut(tuple(LC + rot(0, t, 0) @ Vector((.62, -.95, 0))), tuple(LC + rot(0, t, 0) @ Vector((.7, .22, 0))), .1, VERD)) for t in (45, 135, 225, 315)]
out['Catwalk'] = k
finish(out, dict(ScreechCowl=13, CleanSweep=17, Catwalk=22), sys.argv, BG)
