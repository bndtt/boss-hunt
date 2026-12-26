"""Eavesdrop's two strongest and the boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_eaves2.py [-- look back FlyingButtress]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from eaves_kit import *
from eaves_kit import _t, _shape
from circus_kit import gores
out = {}
BG = (.42, .30, .50)

# ------------------------------------------------------------------ Flying Buttress: a goat that was put up in 1311 to hold a wall. It felt it could do more
g = Asset('FlyingButtress').seg('body', (0, 10.4, 0)).seg('head', (0, 12.6, -3.0), 'body').seg('jaw', (0, 14.0, -5.2), 'head').seg('tail', (0, 12.2, 3.8), 'body').seg2('wing', (1.6, 12.2, -.4), 'body').seg2('wingB', (7.2, 11.6, -.1), 'wing').seg2('limbF', (1.15, 9.6, -2.2), 'body').seg2('hockF', (1.3, 6.9, -3.6), 'limbF').seg2('limbB', (1.2, 9.8, 2.6), 'body').seg2('hockB', (1.45, 6.6, 3.0), 'limbB')
STN, STND, STNL, MOSS = _t('#8c684c', '#fbdca0'), _t('#64484c', '#c49c78'), _t('#ac8c68', '#fff0c8'), _t('#3c6c4c', '#9cc87c')
g.add('body', blob([ball((0, 10.6, -1.6), (2.0, 2.3, 2.3), STN), ball((0, 10.4, 1.6), (1.85, 2.0, 2.5), STN), ball((0, 11.4, -2.6), (1.4, 1.9, 1.4), STN), ball((0, 10.0, -3.0), (1.55, 1.7, 1.2), STN), ball((1.2, 9.9, 2.6), (.9, 1.5, 1.3), STN), ball((-1.2, 9.9, 2.6), (.9, 1.5, 1.3), STN)], .19, 1000, 2))
# the nave runs along its back: a steep little roof, and lancet windows with somebody still up
for q in (1, -1): adds(g, 'body', tiles(lambda u, v, q=q: (q * (.08 + 1.55 * v), 14.6 - 2.5 * v, -2.3 + 6.0 * u), 9, 5, COPPERS, (0, 11, .6), 3 + q, .14, 'round', False, True))
g.add('body', _shape(outward([[Vector((0, 14.55, z)), Vector((1.6, 12.1, z)), Vector((-1.6, 12.1, z))] for z in (-2.25, 3.65)], (0, 12.5, .7)), STNL)); g.add('body', box((0, 14.62, .7), (.3, .3, 6.2), VERDL))
for i in range(6): g.add('body', plate([(-.24, 0), (.24, 0), (.3, .3), (0, .72), (-.3, .3)], .16, VERDL, rot(0, 90, 0), (0, 14.72, -1.8 + i * 1.0), .3))
adds(g, 'body', [finial((0, 14.5, -2.35), 1.9, .26, BRS), finial((0, 14.5, 3.7), 1.5, .22, BRS)], 'c')
for q in (1, -1):
    for z in (-.7, .55, 1.8): put(g, 'body', window((q * 1.93, 9.5, z), .72, 1.75, rot(0, -q * 90, 0) @ rot(-7, 0, 0), 'point', WIN, STNL, .13, .16, 0, False))
# the rose window on its chest
RC, RM = Vector((0, 10.4, -4.2)), rot(-10, 0, 0); RW = lambda x, y, z=0: tuple(RC + RM @ Vector((x, y, z)))
g.add('body', lathe([(.9, -1.7), (1.5, -.5), (1.7, 0), (1.5, .3), (1.26, .3), (1.2, .02), (.02, .02)], STNL, 20, RW(0, 0, .1), RM @ rot(-90, 0, 0), 40)); g.add('body', lathe([(.02, 0), (1.22, 0), (1.22, .06), (.02, .06)], INKD, 18, RW(0, 0, .06), RM @ rot(-90, 0, 0)))
for i in range(8): t = i / 8 * math.tau; m = RM @ rot(0, 0, math.degrees(t)); g.add('body', _shape([facing([Vector(RW(0, 0, -.06)) + m @ Vector((x, y, 0)) for x, y in ((0, .34), (.26, .72), (.24, 1.02), (0, 1.16), (-.24, 1.02), (-.26, .72))], (0, 0, -1))], (WIN, WINR, '#4c7ce8', WINR)[i % 4]), 'g')
g.add('body', lathe([(.02, 0), (.26, 0), (.26, .08), (.02, .12)], WINL, 8, RW(0, 0, -.02), RM @ rot(-90, 0, 0)), 'g')
# head: long face, short temper
g.add('head', blob([tube([(0, 11.6, -2.7), (0, 13.2, -3.5), (0, 14.7, -4.0)], [1.35, 1.05, .95], STN, 10, 6, 1, (1, 0, 0)), ball((0, 15.2, -4.3), (1.15, 1.05, 1.25), STN), tube([(0, 15.1, -4.6), (0, 14.4, -6.1), (0, 13.7, -7.2)], [1.0, .74, .62], STN, 10, 6, 1, (1, 0, 0)), ball((0, 13.75, -7.2), (.72, .52, .5), STNL), ball((0, 15.7, -5.0), (.62, .4, .7), STN)], .15, 1000, 2))
g.add('jaw', blob([tube([(0, 14.1, -5.0), (0, 13.4, -6.2), (0, 13.0, -6.95)], [.55, .5, .42], STND, 9, 5, 1, (1, 0, 0))], .13, 160, 1))
for i, (x, L) in enumerate(((0, 2.7), (.36, 1.9), (-.36, 1.9))): g.add('jaw', tube([(x, 13.2, -6.6), (x * 1.2, 12.9 - L * .45, -6.7), (x * .5, 13.0 - L, -6.2)], [.36, .3, .03], (STNL, STN, STN)[i], 6, 5, .8, V3))
for q, s in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 52, 0) @ rot(0, 0, q * 6); C = Vector((q * .93, 15.25, -5.0)); W = lambda x, y, z, m=m, C=C: tuple(C + m @ Vector((x, y, z)))
    g.add('head', ball(W(0, 0, 0), (.5, .44, .3), INKD, m, 2)); g.add('head', ball(W(0, -.02, -.1), (.42, .33, .24), WINL, m, 2), 'g'); g.add('head', box(W(0, -.02, -.33), (.5, .12, .08), INKD, m)); g.add('head', ball(W(0, .24, -.06), (.56, .28, .36), STN, m @ rot(0, 0, q * 8), 2)); g.add('head', ball((q * .3, 13.9, -7.62), (.14, .1, .1), STND, rot(0, 0, q * 30), 1))
    g.add('head', tube([(q * .9, 15.5, -3.7), (q * 1.9, 15.4, -3.5), (q * 2.9, 14.7, -3.6)], [.34, .5, .04], STN, 7, 5, .4, (0, 1, .4))); g.add('head', tube([(q * 1.1, 15.4, -3.86), (q * 1.9, 15.28, -3.72), (q * 2.6, 14.8, -3.76)], [.16, .28, .03], STND, 5, 4, .4, (0, 1, .4)))
    HN = Limb([(q * .5, 15.9, -4.2), (q * 1.0, 18.2, -4.3), (q * 2.2, 20.4, -3.0), (q * 3.7, 21.0, -.8), (q * 4.6, 20.2, 1.0)], [.62, .6, .48, .3, .06], (0, 0, 1), 1, 8); g.add('head', HN.band(0, 1, STNL, 14, start=True))
    for i in range(8): u = .08 + i * .105; t, sd, o = HN.frame(u); nn = (UP * .8 + Vector((-q * .25, 0, -.65))).normalized(); nn = (nn - t * nn.dot(t)).normalized(); p = HN.pos(u) + nn * HN.r(u) * .8; k = HN.r(u) * 1.35; g.add('head', plate([(-.6 * k, 0), (.6 * k, 0), (.75 * k, .5 * k), (.1 * k, 1.15 * k), (-.4 * k, .7 * k)], .7 * k, (STN, MOSS)[i % 4 == 2], Matrix((t, nn, t.cross(nn))).transposed(), tuple(p), .35)) # crockets
# its wings hold up nothing at all, and always have
def slab(TOP, LOW, d, col): # the wall between a straight coping and an arch
    F = []; n = len(TOP) - 1; Z = Vector((0, 0, d / 2))
    for i in range(n):
        a, b, c_, e = TOP[i], TOP[i + 1], LOW[i + 1], LOW[i]
        for z in (Z, -Z): F.append(facing([a + z, b + z, c_ + z, e + z], z))
        F.append(facing([a + Z, b + Z, b - Z, a - Z], (0, 1, 0))); F.append(facing([e + Z, c_ + Z, c_ - Z, e - Z], (0, -1, 0)))
    return surf(F, col, 30)
def tier(sg, x0, y0, x1, y1, drop, d, rings, cr):
    """One flying arch from the wall (x0, y0) out to a pier at x1: an arched rib below, a straight coping above, tracery between."""
    n = 10; X = [x0 + (x1 - x0) * i / n for i in range(n + 1)]; top = [Vector((x, y0 + (y1 - y0) * (x - x0) / (x1 - x0), 0)) for x in X]; yl = lambda x: y0 - .95 - (y0 - y1 + drop) * (1 - math.sqrt(max(0, 1 - ((x - x0) / (x1 - x0)) ** 2 * .97))) ; low = [Vector((x, yl(x), 0)) for x in X]
    dn = lambda P, k: [p + Vector((0, k, 0)) for p in P]
    g.add2(sg, slab(top, dn(top, -.42), d, STNL)); g.add2(sg, slab(dn(low, .42), low, d * .84, STN))
    for x, r in rings: c = Vector((x, (y0 + (y1 - y0) * (x - x0) / (x1 - x0) - .42 + yl(x) + .42) / 2, 0)); g.add2(sg, ring(r, r * .2, STN, tuple(c), rot(90, 0, 0), 14, 4)); [g.add2(sg, ball(tuple(c + Vector((math.cos(t) * r * .62, math.sin(t) * r * .62, 0))), (r * .26, r * .26, r * .2), STNL, None, 1)) for t in (0, 1.57, 3.14, 4.71)]
    for i in range(cr): x = x0 + (x1 - x0) * (i + .6) / cr; y = y0 + (y1 - y0) * (x - x0) / (x1 - x0); g.add2(sg, plate([(-.24, -.05), (.24, -.05), (.4, .3), (.02, .74), (-.12, .34)], .34, (STN, MOSS)[i % 3 == 1], None, (x, y, 0), .35))
def pier(sg, x, y0, y1, w, h): # a pier with a pinnacle on top and a point below
    g.add2(sg, box((x, (y0 + y1) / 2, 0), (w, y1 - y0, w), STN, None, .08)); g.add2(sg, box((x, y1, 0), (w * 1.4, .34, w * 1.4), STNL, None, .06)); g.add2(sg, box((x, y0 + (y1 - y0) * .42, 0), (w * 1.24, .3, w * 1.24), STNL, None, .05))
    g.add2(sg, lathe([(.02, -h * .5), (w * .24, -h * .4), (w * .62, -h * .08), (w * .7, 0)], STND, 4, (x, y0, 0), rot(0, 45, 0), 20))
    for q in (0, 90, 180, 270): m = rot(0, q, 0); g.add2(sg, plate([(-w * .5, 0), (w * .5, 0), (0, w * 1.15)], .12, STNL, m, tuple(Vector((x, y1 + .15, 0)) + m @ Vector((0, 0, -w * .5)))))
    g.add2(sg, lathe([(w * .62, 0), (w * .1, h * .84), (.02, h * .86)], VERD, 4, (x, y1 + .2, 0), rot(0, 45, 0), 20)); g.add2(sg, ball((x, y1 + h * .92, 0), w * .3, BRS, None, 1), 'c')
    for i in range(3):
        for q in (0, 90, 180, 270): v = .22 + i * .22; r = w * .62 * .74 * (1 - v * .95); m = rot(0, q + 45, 0); g.add2(sg, plate([(-.1, -.06), (.1, -.06), (.16, .16), (0, .36), (-.16, .16)], .14, VERDL, m @ rot(-30, 0, 0), tuple(Vector((x, y1 + .2 + h * v, 0)) + m @ Vector((0, 0, -r * 1.3)))))
    g.add2(sg, _shape([facing([Vector((x + a, y, z * (w / 2 + .03))) for a, y in ((-w * .2, y0 + (y1 - y0) * .56), (w * .2, y0 + (y1 - y0) * .56), (w * .2, y0 + (y1 - y0) * .8), (0, y0 + (y1 - y0) * .9), (-w * .2, y0 + (y1 - y0) * .8))], (0, 0, z)) for z in (1, -1)], WIN), 'g')
tier('wing', 1.5, 14.6, 6.7, 13.4, 3.4, 1.0, ((5.7, .72), (4.3, .42)), 5); pier('wing', 7.2, 6.6, 13.6, 1.15, 3.9)
tier('wingB', 7.7, 12.9, 11.9, 11.7, 2.9, .84, ((11.1, .58), (9.9, .34)), 4); pier('wingB', 12.3, 6.9, 11.9, .92, 3.2)
g.add2('wing', ball((1.6, 13.4, 0), (.8, 1.5, .8), STN, None, 2))
for f, z in (('F', -2.2), ('B', 2.6)):
    h, kn = Vector((1.15, 9.6, z)), Vector((1.3, 6.9, -3.6) if f == 'F' else (1.45, 6.6, 3.0)); ft = Vector((1.35, 4.3, -2.2) if f == 'F' else (1.5, 4.3, 5.2))
    g.add2('limb' + f, blob([ball(tuple(h), (.85, 1.35, 1.1), STN), tube([h, (h + kn) / 2 + Vector((.1, 0, .2)), kn], [.85, .56, .42], STN, 9, 6), ball(tuple(kn), .46, STN)], .14, 300, 2)); g.add2('hock' + f, tube([kn, (kn + ft) / 2, ft], [.42, .3, .32], STN, 8, 5)); g.add2('hock' + f, ball(tuple(kn), .42, STN, None, 2)); d = (ft - kn).normalized(); g.add2('hock' + f, lathe([(.3, -.1), (.42, .1), (.56, .85), (.02, .85)], STND, 8, tuple(ft), turn_to(d), 40))
g.add('tail', tube([(0, 12.0, 3.7), (0, 13.0, 4.7), (0, 14.3, 4.6)], [.5, .5, .04], STNL, 7, 6, .6, (1, 0, 0)))
out['FlyingButtress'] = g

# ------------------------------------------------------------------ Water Strider: brings the water round. You will hear it before you see it, and then you will be wet
w = Asset('WaterStrider').seg('body', (0, 12, 0)).seg('water', (0, 18.4, .6), 'body').seg('roof', (0, 19.2, .6), 'body').seg('head', (0, 14.6, -3.9), 'body').seg('wheel', (0, 14.9, -8.2), 'head').seg('drop', (0, 11.9, -8.9), 'head').seg2('ant', (.8, 16.0, -5.6), 'head').seg2('arm', (1.7, 12.2, -3.4), 'body').seg('pail', (0, 9.6, -8.6), 'body')
HX, HY, HZ = 3.0, 11.6, 2.6
for a_, z in (('A', -1), ('B', 1)): w.seg2(f'leg{a_}', (HX, HY, .6 + z * HZ)).seg2(f'shin{a_}', (9.2, 17.6, .6 + z * 6.6), f'leg{a_}')
STV = [(4.05, 11.6), (4.3, 13.0), (4.45, 15.2), (4.35, 17.4), (4.15, 19.0)]; BC = (0, 0, .6)
adds(w, 'body', gores(STV, 27, [WDE, WDEL, WDED], BC, None, 1)); w.add('body', lathe([(.02, 11.5), (4.05, 11.5), (4.05, 11.7)], WDED, 24, BC)); w.add('body', lathe([(4.15, 19.0), (3.8, 19.0), (3.75, 18.0), (.02, 18.0)], WDED, 24, BC, None, 30))
for y, r in ((12.1, 4.16), (13.6, 4.4), (15.2, 4.5), (16.8, 4.42), (18.5, 4.24)): w.add('body', lathe([(r - .05, y - .17), (r + .07, y - .17), (r + .07, y + .17), (r - .05, y + .17)], IRN, 24, BC, None, 30)); w.add('body', box((r * .72, y, .6 + r * .72), (.4, .5, .3), BRS, rot(0, -45, 0)), 'c')
w.add('water', lathe([(3.78, 18.35), (2.6, 18.62), (1.2, 18.45), (.02, 18.6)], _t('#1c6ca0', '#80d8f0'), 20, BC, None, 70), 'c')
def cone_(u, v): a = u * math.tau; r = .1 + 5.0 * v; return (math.sin(a) * r, 24.4 - 5.4 * v ** 1.12, .6 - math.cos(a) * r)
adds(w, 'roof', tiles(cone_, 18, 7, COPPERS, (0, 18, .6), 5, .2, 'round', True, True)); w.add('roof', lathe([(4.9, 19.05), (4.6, 19.0), (.6, 23.6), (.02, 23.6)], WDED, 20, BC, None, 40)); w.add('roof', lathe([(4.9, 19.05), (4.9, 18.86), (4.2, 18.86), (.02, 18.9)], WDED, 20, BC, None, 30)); w.add('roof', finial((0, 24.0, .6), 2.6, .5), 'c')
# a trestle under it, as such tanks have
for z in (-1, 1): w.add('body', box((0, 11.2, .6 + z * 2.6), (7.6, .7, .8), WDE, None, .08)); w.add('body', box((z * 2.9, 10.6, .6), (.8, .7, 7.0), WDEL, None, .08))
for q in (1, -1): # a ladder up its side
    x = q * 4.62
    if q > 0: [w.add('body', strut((x, 11.0, .6 + e * .6), (x - .1, 19.2, .6 + e * .6), .16, IRN)) for e in (1, -1)]; [w.add('body', strut((x, 11.6 + i * .95, 0), (x, 11.6 + i * .95, 1.2), .13, IRN)) for i in range(8)]
# head: two gauges for eyes, and a tap that nobody can turn off
w.add('head', blob([ball((0, 14.6, -5.2), (1.75, 1.7, 1.9), COPR), tube([(0, 14.6, -3.2), (0, 14.6, -5)], [1.1, 1.3], COPR, 10, 3)], .17, 420, 2), 'c'); w.add('head', ring(1.55, .22, BRS, (0, 14.6, -4.1), rot(90, 0, 0), 18, 5), 'c')
for q in (1, -1):
    m = rot(0, -q * 48, 0) @ rot(12, 0, 0); C = Vector((q * 1.35, 15.2, -5.9)); T_ = m @ rot(-90, 0, 0)
    w.add('head', lathe([(1.0, -.7), (1.3, -.2), (1.36, .2), (1.16, .34)], BRS, 16, tuple(C), T_, 40), 'c')
    s = 'R' if q > 0 else 'L'; w.add('head', lathe([(.02, .3), (1.1, .3), (1.1, .4), (.02, .4)], CRM, 18, tuple(C), T_, 30))
    for i in range(9): m2 = m @ rot(0, 0, -120 + i * 30); w.add('head', _shape([facing([C + m2 @ Vector((x, y, -.44)) for x, y in ((-.06, .7), (.06, .7), (.06, 1.0), (-.06, 1.0))], m @ Vector((0, 0, -1)))], ROSE_ if i > 6 else INKD))
    w.seg('needle' + s, tuple(C + m @ Vector((0, 0, -.4))), 'head'); w.add('needle' + s, plate([(-.1, -.3), (.1, -.3), (.05, .8), (-.05, .8)], .08, INKD, m, tuple(C + m @ Vector((0, 0, -.54))))); w.add('needle' + s, ball(tuple(C + m @ Vector((0, 0, -.54))), .2, BRS, m, 1), 'c')
    b = Vector((q * .8, 16.0, -5.6)); e = Vector((q * 3.6, 21.4, -8.4)); sg = 'ant' + s; w.segs[sg]['pivot'] = tuple(b); w.add(sg, strut(b, e, .2, ZINC)); d = (e - b).normalized(); sd = d.cross(Vector((0, .5, 1))).normalized()
    for i in range(6): p = b.lerp(e, .42 + i * .112); L = 1.55 - i * .17; w.add(sg, strut(p - sd * L, p + sd * L, .14, ZINCL))
TP = [(0, 14.1, -6.8), (0, 14.1, -8.2), (0, 13.9, -8.8), (0, 12.6, -8.9)]
w.add('head', tube(TP, [.52, .5, .5, .46], BRS, 12, 10, 1, (1, 0, 0)), 'c'); w.add('head', lathe([(.44, 0), (.66, .06), (.66, .4), (.46, .46)], BRS, 12, (0, 12.3, -8.9), None, 40), 'c'); w.add('head', ring(.56, .16, BRS, (0, 14.1, -7.2), rot(90, 0, 0), 12, 5), 'c'); w.add('head', rod((0, 14.3, -8.2), (0, 15.4, -8.2), .24, BRS, 8), 'c')
w.add('wheel', ring(.95, .2, ROSE_, (0, 15.4, -8.2), None, 16, 6), 'c'); [w.add('wheel', strut((math.cos(t) * .9, 15.4, -8.2 + math.sin(t) * .9), (-math.cos(t) * .9, 15.4, -8.2 - math.sin(t) * .9), .22, ROSE_)) for t in (0, 1.05, 2.1)]; w.add('wheel', ball((0, 15.45, -8.2), .3, BRS, None, 2), 'c')
w.add('drop', lathe([(.02, .62), (.1, .38), (.3, .02), (.32, -.18), (.2, -.36), (.02, -.42)], _t('#3c98c8', '#c0f0fc'), 9, (0, 11.8, -8.9), None, 60), 'c')
for q, s in ((1, 'R'), (-1, 'L')):
    w.add('arm' + s, tube([(q * 1.7, 12.2, -3.2), (q * 2.9, 11.4, -5.0), (q * 2.7, 10.4, -7.0)], [.34, .3, .26], WDED, 7, 6)); w.add('arm' + s, tube([(q * 2.7, 10.4, -7.0), (q * 2.2, 9.5, -8.2), (q * 1.35, 9.3, -8.7)], [.27, .24, .2], WDED, 7, 5))
w.add('pail', lathe([(.02, 7.6), (1.05, 7.6), (1.4, 9.6), (1.5, 9.6), (1.5, 9.75), (1.26, 9.75), (1.2, 9.3), (.02, 9.3)], ZINC, 14, (0, 0, -8.7), None, 35), 'c'); w.add('pail', lathe([(1.2, 9.32), (.02, 9.4)], _t('#1c6ca0', '#80d8f0'), 12, (0, 0, -8.7)), 'c'); w.add('pail', lathe([(1.2, 8.3), (1.3, 8.3), (1.34, 8.6), (1.24, 8.6)], ZINCL, 14, (0, 0, -8.7), None, 30))
for a_, z in (('A', -1), ('B', 1)):
    h, kn, ft = Vector((HX, HY, .6 + z * HZ)), Vector((9.2, 17.6, .6 + z * 6.6)), Vector((12.0, .5, .6 + z * 9.0)); d = (kn - h).normalized(); e = (ft - kn).normalized()
    w.add2('leg' + a_, girder([h - d * .4, h.lerp(kn, .5) + Vector((0, .5, 0)), kn], [.95, .85, .7], [1.1, 1.0, .75], WDE, 5, (z * -.5, 0, .9))); w.add2('leg' + a_, ball(tuple(h), .85, IRN, None, 2)); w.add2('leg' + a_, strut(h + Vector((1.0, -1.2, z * .5)), h.lerp(kn, .62), .16, IRN)); w.add2('leg' + a_, strut(h, h + Vector((1.05, -1.25, z * .5)), .3, IRN))
    w.add2('shin' + a_, girder([kn, kn.lerp(ft, .4) + Vector((.5, 0, z * .3)), ft], [.75, .7, .46], [.8, .75, .5], WDEL, 6, (z * -.5, 0, .9))); w.add2('shin' + a_, lathe([(.02, -.5), (.62, -.5), (.62, .5), (.02, .5)], BRS, 10, tuple(kn), turn_to((ft - kn).cross(h - kn)), 30), 'c')
    for u in (.22, .5, .78): p = kn.lerp(ft, u) + Vector((.5, 0, z * .3)) * (1 - abs(u - .4) * 1.7); w.add2('shin' + a_, box(tuple(p), (.92 - .3 * u, .34, .95 - .3 * u), IRN, turn_to(e, (z * -.5, 0, .9))))
    w.add2('shin' + a_, lathe([(.02, 0), (1.35, 0), (1.5, .25), (1.35, .6), (.5, .75), (.3, 1.3), (.02, 1.3)], VERD, 12, (12.0, 0, .6 + z * 9.0), None, 35)); w.add2('shin' + a_, lathe([(1.44, .16), (1.6, .16), (1.6, .36), (1.44, .36)], BRS, 12, (12.0, 0, .6 + z * 9.0), None, 30), 'c')
out['WaterStrider'] = w
bossf = pathlib.Path(__file__).parent / 'creatures_eaves_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_eaves_boss.py', 'exec'))
finish(out, dict(FlyingButtress=22, WaterStrider=29, Rookery=66), sys.argv, BG)
