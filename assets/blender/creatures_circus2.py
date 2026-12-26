"""The Velvet Circus's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_circus2.py [-- look back BigTop]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from circus_kit import *
from circus_kit import _t
from world_kit import Limb, Look, tree_of, stroke
out = {}

# ------------------------------------------------------------------ Carousel Hare: the music stopped a hundred years ago. It is still going up and down
h = Asset('CarouselHare').seg('base', (0, .6, 0)).seg('pole', (0, 12, 0)).seg('hare', (0, 11.6, 0)).seg('head', (0, 15.0, -4.8), 'hare').seg2('ear', (.6, 17.6, -5.2), 'head').seg('ribA', (0, 21.6, 0), 'pole').seg('ribB', (0, 21.6, 0), 'pole').seg('bells', (0, 11.0, -4.6), 'hare').seg('glints', (0, 11, 0))
IVO = _t('#ccb08c', '#fff6e4')
body = blob([ball((0, 11.0, 3.2), (2.0, 2.2, 2.9), IVO), ball((0, 11.5, .2), (1.85, 1.9, 2.8), IVO), ball((0, 12.0, -2.8), (1.9, 2.2, 2.2), IVO), tube([(0, 12.4, -3.0), (0, 13.6, -3.9), (0, 14.8, -4.4)], [1.75, 1.35, 1.2], IVO, 12, 6, 1, (1, 0, 0))] + [x for q in (1, -1) for x in (ball((q * 1.35, 10.6, 3.8), (1.15, 2.1, 2.2), IVO, rot(-24, 0, 0)), ball((q * 1.3, 11.4, -2.9), (.9, 1.6, 1.3), IVO))], .24, 1500, 4)
h.add('hare', body); TR = tree_of(body)
def limb(pts, r, n=8): h.add('hare', tube(pts, r, IVO, 10, n, 1, (1, 0, 0)))
for q in (1, -1):
    limb([(q * 1.5, 10.4, 3.6), (q * 2.0, 8.7, 5.0), (q * 1.85, 7.8, 7.4)], [1.45, 1.05, .62]); limb([(q * 1.85, 7.9, 7.0), (q * 1.8, 7.7, 8.4), (q * 1.7, 8.5, 10.4), (q * 1.65, 9.5, 11.9)], [.6, .62, .56, .4]); h.add('hare', ball((q * 1.64, 9.7, 12.1), (.52, .5, .62), IVO, None, 2))
    for i, u in enumerate((-.28, 0, .28)): h.add('hare', rod((q * 1.64 + u, 9.95, 12.3), (q * 1.64 + u, 10.3, 12.7), .13, BRASS, 5, .05))
    F = [(1.4, 11.0, -3.4), (1.6, 9.7, -5.2), (1.5, 10.6, -7.0), (1.4, 11.7, -8.6)] if q > 0 else [(-1.4, 11.0, -3.2), (-1.6, 9.1, -4.6), (-1.5, 8.3, -6.2), (-1.4, 7.1, -5.6)]
    limb(F, [1.0, .68, .5, .46], 9); h.add('hare', ball(F[-1], (.56, .54, .66), IVO, None, 2)); h.add('hare', ring(.6, .15, BRASS, tuple(Vector(F[2]).lerp(Vector(F[3]), .45)), turn_to(Vector(F[3]) - Vector(F[2])), 11, 4)); h.add('hare', ring(.72, .16, BRASS, (q * 1.76, 8.0, 9.2), turn_to((0, .8, 2.0)), 11, 4))
    # gilding on the haunch
    LK = Look((q * 2, 10.8, 3.8), q * 90); [h.add('hare', stroke([(math.cos(a) * r_ * q, math.sin(a) * r_) for a, r_ in [(s_ * .52 + a0, .22 + .125 * s_) for s_ in range(11)]], [.05, .2, .22, .2, .05], LK, TR, BRASS, .1, 18)) for a0 in (2.4,)]
    [h.add('hare', star5(tuple(LK.hit(TR, x_ * q, y_) + Vector((q * .06, 0, 0))), .42, rot(0, 90, 0), .3)) for x_, y_ in ((-1.6, 1.3), (1.9, -.2))]
h.add('hare', puff((0, 12.4, 6.0), (1.05, 1.05, 1.0), 16, 4, .4, 300)); sh = h.segs['hare']['mats']['m']; sh[-1] = Shape(sh[-1].bm, SILV, 60)
# saddle, blanket and the roses it wore on opening night
CL = lambda k: [(math.sin(a) * 2.0 * k, 11.5 + math.cos(a) * 2.02 * k) for a in [math.radians(-104 + 208 * j / 12) for j in range(13)]]
for k, z0, z1, col in ((1.04, -1.6, 2.5, SCAR), (1.07, -1.62, -1.2, BRASS), (1.07, 2.1, 2.52, BRASS)): h.add('hare', loft([[Vector((x, y, z)) for x, y in CL(k)] + [Vector((x * .94, 11.5 + (y - 11.5) * .94, z)) for x, y in CL(k)[::-1]] for z in (z0, z1)], col, 40))
adds(h, 'hare', [octa((q * 2.08, 10.86 - .1 * (j % 2), -1.2 + .74 * j), .2, BRASS, 1.9) for q in (1, -1) for j in range(5)])
h.add('hare', blob([ball((0, 13.55, .5), (1.25, .5, 1.9), TEALC), ball((0, 14.1, 2.0), (1.15, .75, .4), TEALC), ball((0, 14.05, -1.1), (.5, .75, .36), TEALC)], .13, 420, 2)); adds(h, 'hare', [tube([(-1.1, 14.3, 2.15), (-.6, 14.9, 2.15), (0, 15.05, 2.15), (.6, 14.9, 2.15), (1.1, 14.3, 2.15)], [.14] * 5, BRASS, 6, 8), ball((0, 14.85, -1.15), .26, BRASS, None, 1)])
for q in (1, -1): h.add('hare', tube([(q * 1.2, 13.4, .2), (q * 2.2, 12.4, .3), (q * 2.25, 10.2, .3)], [.14] * 3, WOODC, 5, 5, 1, V3)); h.add('hare', ring(.5, .13, BRASS, (q * 2.3, 9.7, .3), rot(90, 90, 0), 10, 4))
for i in range(9):
    a = math.radians(-100 + 25 * i); c_ = Vector((math.sin(a) * 2.05, 12.3 - math.cos(a) * 1.35, -3.6 - math.cos(a) * 1.5)); h.add('hare', blob([ball(tuple(c_), .5, (ROSE, SCAR, BLUSH)[i % 3], None, 2)] + [ball(tuple(c_ + Vector((math.cos(t) * .28, math.sin(t) * .28, -.16))), .26, (ROSE, SCAR, BLUSH)[i % 3], None, 1) for t in (0, 2.1, 4.2)], .1, 110, 1)); h.add('hare', ball(tuple(c_ + Vector((.2, .45, .2))), (.36, .16, .3), TEALC, rot(0, 0, 40 * i), 1))
h.add('head', blob([ball((0, 16.7, -6.0), (1.3, 1.35, 1.6), IVO), ball((0, 16.1, -7.3), (.92, .9, 1.1), IVO), ball((0, 15.6, -7.9), (.66, .56, .66), IVO), ball((0, 15.4, -5.0), (.95, 1.0, .9), IVO), ball((.5, 15.7, -7.75), (.5, .46, .6), IVO), ball((-.5, 15.7, -7.75), (.5, .46, .6), IVO)], .13, 1000, 2)); h.add('head', ball((0, 16.05, -8.42), (.28, .2, .2), ROSE, None, 1)); h.add('head', rod((0, 15.85, -8.44), (0, 15.4, -8.4), .05, WOODC, 4))
adds(h, 'head', [tube([(-1.15, 16.2, -6.2), (-.95, 15.2, -7.2), (0, 14.86, -7.6), (.95, 15.2, -7.2), (1.15, 16.2, -6.2)], [.1] * 5, BRASS, 5, 10), ring(1.38, .12, BRASS, (0, 16.75, -5.5), rot(76, 0, 0), 18, 4), star5((0, 18.0, -6.8), .46, rot(38, 0, 0), .3)])
for q, sg in ((1, 'R'), (-1, 'L')):
    put(h, 'head', eye((q * .95, 16.95, -6.95), .46, rot(0, -q * 58, 0), (-q * .1, 0), '#f0d8a8', '#241428', lid=IVO)); h.add('head', tube([(q * .72, 16.84, -7.42), (q * 1.12, 16.7, -7.1), (q * 1.36, 16.94, -6.6)], [.04, .08, .03], INKC, 4, 5))
    E_ = Limb([(q * .55, 17.4, -5.4), (q * .95, 19.0, -4.6), (q * 1.3, 20.6, -2.6), (q * 1.4, 21.2, -.4)], [.42, .72, .7, .06], (1, 0, 0)); h.add('ear' + sg, tube([tuple(E_.pos(u)) for u in (0, .25, .5, .75, 1)], [.44, .74, .84, .6, .05], IVO, 9, 10, .42, (1, 0, 0))); h.add('ear' + sg, tube([tuple(E_.pos(u) + Vector((0, .17, -.17))) for u in (.1, .35, .6, .88)], [.1, .46, .5, .05], ROSE, 7, 8, .34, (1, 0, 0)))
resize(h, ('head', 'earR', 'earL'), 1.27, (0, 15.2, -5.0), (0, 14.2, -4.3))
adds(h, 'bells', [ball((q * .75, 10.6 - .15 * abs(q), -5.0), .3, BRASS, None, 1) for q in (-1, 0, 1)])
h.add('pole', twisted((0, 1.0, 0), (0, 21.4, 0), .42, BRASS, 9, 8, 60)); adds(h, 'pole', [ball((0, 21.7, 0), .62, BRASS, None, 2), lathe([(.02, 0), (.9, .1), (.95, .5), (.5, .9), (.02, .9)], BRASS, 12, (0, 1.05, 0))]); h.add('pole', star5((0, 23.2, 0), 1.15, None, .36, FIREY), 'g')
for sg, col, q in (('ribA', SCAR, 1), ('ribB', TEALC, -1)): h.add(sg, strip([(q * .3, 21.7, .3), (q * 1.3, 21.9, 2.2), (q * 1.0, 20.4, 4.4), (q * 2.0, 20.2, 6.6), (q * 1.6, 18.8, 8.4)], [.5, .8, .8, .7, .1], .08, col, (.3, 1, 0), 16))
adds(h, 'base', [lathe([(.02, 0), (3.1, 0), (3.3, .2), (3.0, .3), (3.0, 1.0), (3.3, 1.1), (3.3, 1.3), (2.9, 1.4), (.02, 1.4)], lambda p, n: BRASS(p, n) if math.hypot(p[0], p[2]) > 3.04 else CREAMC(p, n) if p[1] > 1.2 else SCAR(p, n), 24, (0, 0, 0), None, 30)] + gores([(2.9, 1.42), (.9, 1.46)], 12, (MIDN, CREAMC), hard=20)); [h.add('base', octa((math.sin(a) * 3.1, .66, math.cos(a) * 3.1), .24, FIREY), 'g') for a in [j / 12 * math.tau for j in range(12)]]
for i in range(7): a = i * 2.4; h.add('glints', star4((math.cos(a) * (4 + .5 * i), 5 + i * 2.4, math.sin(a) * 5.5), .4, FIREY, rot(0, 50 * i, 0)), 'g')
out['CarouselHare'] = h

# ------------------------------------------------------------------ Firehoop Lion: it no longer jumps through the ring. It wears it
l = Asset('FirehoopLion').seg('body', (0, 10.4, 1)).seg('neck', (0, 12.4, -4.4), 'body').seg('head', (0, 14.6, -7.0), 'neck').seg('jaw', (0, 13.4, -8.8), 'head').seg2('ear', (1.7, 16.6, -7.8), 'head').seg('hoop', (0, 14.4, -6.2), 'neck').seg('fireA', (0, 14.4, -6.2), 'hoop').seg('fireB', (0, 14.4, -6.2), 'hoop').seg('fireC', (0, 14.4, -6.2), 'hoop').seg('tailA', (0, 11.6, 7.6), 'body').seg('tailB', (0, 13.6, 12.0), 'tailA').seg('torch', (0, 18.0, 11.6), 'tailB').seg('sparks', (0, 14, -5))
for F_, z, zk in (('F', -3.6, -4.8), ('B', 5.8, 4.7)): l.seg2('leg' + F_, (2.05, 9.4, z)).seg2('shin' + F_, (2.15, 5.0, zk), 'leg' + F_)
LB, LP_ = _t('#2c3e94', '#7c9cf6'), _t('#8c9ce0', '#eef2ff')
def pelt(p, n): return mix(LB(p, n), LP_(p, n), .85 * smooth(-.35, -.85, n[1])) # pale underneath
l.add('body', blob([ball((0, 10.7, -3.4), (2.9, 3.4, 3.0), pelt), ball((0, 10.6, .6), (2.5, 2.7, 4.0), pelt), ball((0, 10.7, 5.0), (2.7, 3.0, 3.0), pelt)] + [x for q in (1, -1) for x in (ball((q * 1.9, 10.2, -3.6), (1.3, 2.6, 1.9), pelt), ball((q * 1.9, 9.8, 5.4), (1.4, 2.6, 2.2), pelt))], .3, 1500, 4))
l.add('neck', tube([(0, 11.6, -3.4), (0, 13.2, -5.4), (0, 14.6, -7.0)], [2.9, 2.4, 2.1], pelt, 14, 6, 1, (1, 0, 0)))
head = blob([ball((0, 15.3, -8.2), (2.25, 2.0, 2.0), LB), ball((0, 14.0, -8.2), (2.2, 1.6, 1.9), LB), ball((0, 14.9, -9.9), (.85, .8, 1.3), LB), ball((.72, 14.0, -10.6), (.85, .74, .95), LP_), ball((-.72, 14.0, -10.6), (.85, .74, .95), LP_), ball((1.15, 16.15, -9.5), (.85, .4, .5), LB, rot(0, 0, 14)), ball((-1.15, 16.15, -9.5), (.85, .4, .5), LB, rot(0, 0, -14))], .16, 1500, 2, .3)
l.add('head', head); l.add('head', plate([(-.62, .3), (.62, .3), (.3, -.24), (0, -.44), (-.3, -.24)], .5, INKC, rot(-14, 0, 0), (0, 14.76, -11.36), .4)); l.add('head', rod((0, 14.4, -11.5), (0, 13.9, -11.52), .07, INKC, 4)); [l.add('head', tube([(0, 13.9, -11.5), (q * .7, 13.44, -11.3), (q * 1.35, 13.64, -10.8)], [.08, .08, .03], INKC, 4, 6)) for q in (1, -1)]
l.add('jaw', blob([ball((0, 13.1, -9.8), (1.05, .6, 1.2), LP_), ball((0, 12.8, -10.5), (.62, .5, .5), LP_)], .13, 280, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    put(l, 'head', eye((q * 1.12, 15.55, -9.78), .54, rot(0, -q * 24, 0), (-q * .15, 0), '#ffc848', '#2a1420', lid=LB)); l.add('head', tube([(q * .55, 15.3, -10.3), (q * 1.1, 15.12, -10.36), (q * 1.75, 15.5, -9.9)], [.05, .1, .04], INKC, 4, 6)); l.add('ear' + sg, blob([ball((q * 1.95, 17.0, -7.8), (.9, .95, .42), LB, rot(0, 0, -q * 24)), ball((q * 1.95, 16.95, -8.06), (.55, .6, .34), LP_, rot(0, 0, -q * 24))], .12, 200, 2))
for q in (1, -1): # what is left of its own mane
    for i in range(8): a = math.radians(18 + 21 * i); d = Vector((math.sin(a) * q, math.cos(a), 0)); c_ = Vector((0, 14.7, -7.6)); l.add('head', tube([c_ + d * 1.6, c_ + d * 2.7 + Vector((0, 0, .3)), c_ + d * (3.5 + .3 * (i % 2)) + Vector((q * .1, -.35, .9))], [.8, .62, .04], MIDND if i % 2 else MIDN, 6, 4, .6, V3, 60))
l.add('jaw', tube([(0, 12.8, -10.4), (0, 12.0, -10.5), (0, 11.2, -10.1)], [.5, .42, .03], MIDND, 7, 4, .8, (1, 0, 0)))
resize(l, ('head', 'jaw', 'earR', 'earL'), 1.17, (0, 14.4, -7.2), (0, 14.5, -7.2))
RG = 5.5; l.add('hoop', ring(RG, .46, BRASS, (0, 14.4, -6.2), rot(90, 0, 0), 40, 7)); adds(l, 'hoop', [ball((math.sin(a) * RG, 14.4 + math.cos(a) * RG, -6.2), (.66, .66, .62), BRASS, None, 1) for a in [j / 8 * math.tau for j in range(8)]])
adds(l, 'fireA', flames((0, 14.4, -6.2), RG, 14, 3.4, .95, None, '#d8401c', 5)); adds(l, 'fireB', flames((0, 14.4, -6.35), RG, 14, 2.5, .72, None, FIREO, 8, .3, .22), 'g'); adds(l, 'fireC', flames((0, 14.4, -6.5), RG, 14, 1.3, .5, None, FIREY, 9, .2, .1), 'g')
TL = Limb([(0, 11.4, 7.4), (0, 10.6, 10.2), (.4, 12.8, 12.6), (.2, 16.0, 12.8), (-.3, 18.0, 11.6)], [.62, .5, .44, .4, .4], (1, 0, 0)); l.segs['tailB']['pivot'] = tuple(TL.pos(.46)); l.segs['torch']['pivot'] = tuple(TL.pos(1))
for sg, u0, u1 in (('tailA', 0, .5), ('tailB', .44, 1)): l.add(sg, tube([tuple(TL.pos(u0 + (u1 - u0) * j / 5)) for j in range(6)], [TL.r(u0 + (u1 - u0) * j / 5) for j in range(6)], LB, 8, 9, 1, (1, 0, 0)))
TT = tuple(TL.pos(1)); l.add('torch', ring(.52, .16, BRASS, TT, turn_to((-.2, 1, -.6)), 10, 4)); [l.add('torch', tube([Vector(TT), Vector(TT) + Vector((x * .5, h_ * .4, z * .5)), Vector(TT) + Vector((x, h_, z))], [w_ * .7, w_, .03], col, 7, 6), mt) for x, z, h_, w_, col, mt in ((0, -.3, 3.6, .95, '#d8401c', 'm'), (.5, -.9, 2.3, .6, FIREO, 'g'), (-.5, .2, 2.1, .6, FIREY, 'g'))]
for F_, z, zk in (('F', -3.6, -4.8), ('B', 5.8, 4.7)):
    ZF = z + (-.1 if F_ == 'F' else .9)
    for q, sg in ((1, 'R'), (-1, 'L')):
        l.add('leg' + F_ + sg, tube([(q * 1.95, 9.9, z), (q * 2.1, 7.4, (z + zk) / 2 - (.1 if F_ == 'F' else 0)), (q * 2.15, 5.0, zk)], [1.75, 1.4, .95], pelt, 11, 7, 1, V3)); l.add('shin' + F_ + sg, blob([ball((q * 2.15, 5.0, zk), (.97, 1.0, 1.0), LB), tube([(q * 2.15, 5.0, zk), (q * 2.15, 3.0, (zk + ZF) / 2 + .2), (q * 2.15, 1.0, ZF)], [.95, .76, .8], LB, 10, 6, 1, V3), ball((q * 2.15, .72, ZF - .5), (1.15, .72, 1.35), LP_)] + [ball((q * 2.15 + d, .52, ZF - 1.5), (.4, .5, .5), LP_) for d in (-.66, 0, .66)], .17, 520, 2)); l.add('shin' + F_ + sg, ring(.98, .2, BRASS, (q * 2.15, 1.9, ZF - .02), None, 12, 4))
for i in range(12): a = i * 2.4; l.add('sparks', octa((math.cos(a) * (5.5 + .35 * i % 3), 13 + 8.5 * math.sin(a), -6.2 + 2.4 * math.sin(i * 1.7)), .2 + .05 * (i % 3), FIREY, 1.4), 'g')
out['FirehoopLion'] = l

# ------------------------------------------------------------------ The Wandering Big Top (boss): nobody ever puts it up, and nobody takes it down. It goes to the next meadow by itself
w = Asset('BigTop').seg('crown', (0, 42, 0)).seg('flag', (0, 61, 0), 'crown').seg('light', (0, 40, 0), 'crown').seg('bar', (0, 33, -8), 'light').seg('motes', (0, 20, 0))
N = 12; A0 = -math.pi / N; LIN = _t('#a8501c', '#ffc868'); GOLDS = _t('#b87414', '#ffe08c')
def at(a, r, y): return Vector((math.sin(a) * r, y, -math.cos(a) * r))
UPR = [(.7, 58.5), (1.7, 54.5), (3.7, 50.6), (7.2, 47.2), (11.6, 44.8), (15.6, 43.2)]
adds(w, 'crown', gores(UPR, N, (SCAR, CREAMC), sub=4, a0=A0, sag=-.05, lining=LIN)); adds(w, 'crown', valance(15.7, 43.3, 2.7, N, (CREAMC, SCAR), a0=A0, flare=.05, pts=6))
for i in range(N): a = A0 + i * math.tau / N; w.add('crown', tube([tuple(at(a, r + .1, y + .06)) for r, y in UPR], [.2, .24, .28, .3, .32, .34], BRASS, 5, 9, 1, V3)); [w.add('crown', octa(at(a, r + .35, y + .55), .42, BULB), 'g') for r, y in ((4.6, 49.7), (8.2, 46.8), (11.9, 45.0), (15.6, 43.6))]
adds(w, 'crown', [lathe([(.02, 57), (1.5, 57.4), (1.7, 58.4), (1.0, 59.2), (.6, 60.4), (.45, 62.6), (.02, 62.8)], BRASS, 14, hard=40), ball((0, 63.2, 0), .95, BRASS, None, 2)]); w.add('flag', strip([(0, 61.4, .3), (.6, 61.8, 3.0), (-.5, 61.0, 6.0), (.7, 60.6, 9.0), (0, 60.8, 11.4)], [2.6, 2.4, 2.0, 1.4, .1], .14, SCAR, (0, 1, 0), 14))
LOW = [(14.4, 43.0), (18.4, 40.6), (22.0, 36.6), (24.6, 31.6), (25.8, 26.6)]
for i in range(N): # twelve lobes that breathe
    sg, a, red = f'lobe{i + 1}', i * math.tau / N, i % 2 == 0; w.seg(sg, tuple(at(a, 13.6, 42.6)), 'crown'); k = 1.02 if red else 1.0; P_ = [(r * k, y) for r, y in LOW]
    adds(w, sg, gores(P_, N, (SCAR if red else CREAMC,), sub=5, a0=A0, sag=-.075, lining=LIN, only=(i,), span=1.16 if red else 1.02)); adds(w, sg, valance(25.8 * k, 26.7, 4.6, N, (CREAMC if red else SCAR,), a0=A0, flare=.05, pts=8, only=(i,)))
    E_ = [at(a + (-.5 + .5 * (1 - math.cos(t))) * math.tau / N, 25.9 * k * (1 + .05 * (.5 + .5 * math.sin(t))), 26.7 - 4.6 * (.5 + .5 * math.sin(t))) for t in [math.pi * j / 8 for j in range(9)]]; w.add(sg, tube([tuple(p) for p in E_], [.34] * 9, BRASS, 5, 12, 1, V3)); w.add(sg, lathe([(.02, .9), (.5, .6), (.6, .1), (.9, -2.2), (.02, -2.0)], GOLDS, 8, tuple(at(a, 27.4 * k, 21.4)), None, 40)); w.add(sg, tube([tuple(at(a + (u - .5) * math.tau / N, 26.0 * k, 26.9)) for u in (0, .5, 1)], [.36] * 3, BRASS, 5, 5, 1, (0, 1, .01)))
    if red: [w.add(sg, octa(at(a + s_ * math.pi / N * 1.1, r * k + .45, y + .3), .5, BULB), 'g') for s_ in (1, -1) for r, y in ((19.2, 40.2), (22.5, 36.0), (24.8, 31.2))]
# the lids are shut here; in the game it looks at you and blinks slowly
for q, sg, host in ((1, 'R', 'lobe2'), (-1, 'L', 'lobe12')):
    a = q * math.radians(30); C = at(a, 23.6, 35.4); m = rot(-14, -math.degrees(a), 0); w.seg('lid' + sg, tuple(C), host); P = lambda x, y, z: tuple(C + m @ Vector((x, y, z)))
    adds(w, host, [ball(P(0, 0, 0), (4.1, 4.1, 2.6), '#ffe9b8', m, 3), ring(4.28, .46, BRASS, P(0, 0, -.1), m @ rot(90, 0, 0), 26, 5)]); w.add(host, ball(P(-q * .3, -.3, -1.2), (2.5, 2.7, 1.6), '#e88a14', m, 3), 'g'); w.add(host, ball(P(-q * .3, -.3, -1.9), (.74, 2.0, 1.1), INKC, m, 2)); w.add(host, ball(P(-q * .3 + .8, .8, -2.5), .42, '#ffffff', None, 1), 'g')
    up_ = 'lid' + sg # a front half-shell: turned up it slips under the canvas
    F_ = []; T2 = lambda u, v: Vector(P(math.sin(v) * math.cos(u) * 4.34, math.sin(v) * math.sin(u) * 4.34, -math.cos(v) * 3.2)); n1, n2 = 18, 5
    for i in range(n1):
        for j in range(n2): u0, u1, v0, v1 = i / n1 * math.tau, (i + 1) / n1 * math.tau, j / n2 * 1.5, (j + 1) / n2 * 1.5; f_ = [T2(u0, v0), T2(u1, v0), T2(u1, v1), T2(u0, v1)]; F_ += outward([f_[1:] if j == 0 else f_], C)
    w.add(up_, surf(F_, _t('#c8a47c', '#fff0d4'), 60)); LS = [(-4.1, .3), (-2.8, -1.7), (0, -2.7), (2.8, -1.7), (4.1, .3)]; Z_ = lambda x, y: -3.2 * math.sqrt(max(0, 1 - (x * x + y * y) / 18.84)) - .1; w.add(up_, tube([P(x, y, Z_(x, y)) for x, y in LS], [.12, .3, .38, .3, .12], INKC, 5, 14)); [w.add(up_, tube([P(x, y, Z_(x, y)), P(x * 1.16, y - .8, Z_(x, y) - .9), P(x * 1.36, y - .9, Z_(x, y) - 1.9)], [.24, .2, .03], INKC, 4, 4)) for x, y in ((-3.2, -1.3), (-1.7, -2.35), (0, -2.7), (1.7, -2.35), (3.2, -1.3))]
w.add('lobe1', star5(at(0, 24.6, 34.6), 2.5, rot(-14, 0, 0), .3))
# the light it carries inside
adds(w, 'light', [tube([(0, 50, 0), (0, 42, 0), (0, 33, 0)], [.3] * 3, BRASS, 6, 3, 1, V3)] + [ring(r, .4, BRASS, (0, y, 0), None, 24, 5) for r, y in ((6.4, 28.6), (3.8, 31.4))] + [rod((0, 34.0, 0), at(j / 6 * math.tau, 6.4, 28.6), .14, BRASS, 4) for j in range(6)]); w.add('light', ball((0, 28.6, 0), (2.5, 3.0, 2.5), '#e89020', None, 2), 'g'); [w.add('light', octa(at(j / n_ * math.tau, r, y), .62, BULB), 'g') for n_, r, y in ((12, 6.4, 29.6), (8, 3.8, 32.3)) for j in range(n_)]
# silks: what a jellyfish would trail
def silk(P0, wd, amp, waves, col, back, u0, u1, n=14, acr=6, ph=0.0, tan=(1, 0, 0), nor=(0, 0, 1)):
    P = catmull(P0, 60); G = []; T_, N_ = Vector(tan), Vector(nor)
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n; x = u * 60; k = min(int(x), 59); c_ = P[k].lerp(P[k + 1], x - k); W = lerp_list(wd, u) / 2; G.append([c_ + T_ * (v * W) + N_ * (amp * abs(v) ** 1.4 * math.sin(u * waves * math.tau + ph + (1.5 if v > 0 else 0))) for v in [-1 + 2 * j / acr for j in range(acr + 1)]])
    F_ = [[G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]] for i in range(n) for j in range(acr)]; nn = (F_[0][1] - F_[0][0]).cross(F_[0][3] - F_[0][0]); F_ = F_ if nn.dot(N_) > 0 else [f[::-1] for f in F_]
    return [surf(F_, col, 80), surf([f[::-1] for f in F_], back, 80)]
SC = ((CREAMC, CREAMD), (SCAR, SCARD), (TEALC, TEALD), (GOLDS, BRASS))
for k in range(8):
    a = math.radians(54 + 36 * k); L = 1.4 + 1.9 * (k % 3); Q = [at(a, 7.4, 39), at(a + .1, 8.6, 28), at(a - .12, 9.0, 17), at(a + .1, 11.4, L + 3), at(a, 15.6, L)]; tn, nr = (math.cos(a), 0, math.sin(a)), (math.sin(a), 0, -math.cos(a)); A_, B_ = f'silkA{k + 1}', f'silkB{k + 1}'; w.seg(A_, tuple(Q[0]), 'light').seg(B_, tuple(Q[2]), A_)
    for sg, u0, u1 in ((A_, 0, .5), (B_, .485, 1)): adds(w, sg, silk(Q, [4.4, 7.4, 9.4, 8.4, 2.4], 1.7, 3.2, *SC[k % 4], u0, u1, ph=k * 1.3, tan=tn, nor=nr))
# guy ropes, with the pegs it pulled out on its way
for k in range(6):
    a = (k + .5) / 6 * math.tau; Q = [at(a, 26.0, 26.4), at(a, 27.6, 17), at(a, 29.6, 9), at(a, 31.6, 4.2 + 1.6 * (k % 2))]; sg = f'rope{k + 1}'; w.seg(sg, tuple(Q[0]), f'lobe{(2 * k + 2) % 12 + 1}'); w.add(sg, tube([tuple(q) for q in Q], [.24, .24, .24, .24], lambda p, n: mix(rgb('#a88858'), rgb('#fff0c8'), .5 + .3 * n[1] + .26 * math.sin(p[1] * 4)), 5, 14, 1, V3)); CT = catmull(Q, 10); [w.add(sg, octa(CT[j] - Vector((0, .5, 0)), .5, BULB), 'g') for j in range(1, 10, 2)]
    E = Q[-1]; d = (Q[-1] - Q[-2]).normalized(); m = turn_to(d); w.add(sg, lathe([(.02, -.9), (.75, -.8), (.6, -.3), (.55, 1.8), (.02, 3.6)], WOODC, 7, tuple(E), m, 30)); w.add(sg, ring(.62, .2, CREAMC, tuple(E), m, 9, 4)); w.add(sg, blob([ball(tuple(E + d * 2.4 + Vector((x, y, z))), r, grain('#3c2820', '#80563c')) for x, y, z, r in ((0, 0, 0, .9), (.6, .3, .2, .6), (-.5, .2, -.4, .65))], .2, 90, 1)); w.add(sg, ball(tuple(E + d * 1.7 + Vector((.1, .7, 0))), (.8, .3, .8), _t('#1c5c4c', '#5cb088'), None, 1))
# an empty trapeze under the lamps
adds(w, 'bar', [tube([(q * 2.4, 33, -8.0), (q * 2.4, 18.6, -8.4)], [.17] * 2, CREAMC, 4, 2, 1, V3) for q in (1, -1)] + [rod((-3.3, 18.6, -8.4), (3.3, 18.6, -8.4), .38, BRASS, 7)])
[w.add('motes', star4(at(j * 2.4, 15 + j % 4 * 3, 5 + j * 4.6), .9, FIREY, rot(0, 45 * j, 0)), 'g') for j in range(10)]
WIDE = 1.16 # the canvas is wider than it is high, or it looks like an umbrella
for g_ in w.segs.values():
    x, y, z = g_['pivot']; g_['pivot'] = (x * WIDE, y, z * WIDE)
    for L_ in g_['mats'].values():
        for i, sh in enumerate(L_):
            for v in sh.bm.verts: v.co.x *= WIDE; v.co.y *= WIDE
            L_[i] = Shape(sh.bm, lambda p, n, f=sh.color: f((p[0] / WIDE, p[1], p[2] / WIDE), n), sh.hard)
out['BigTop'] = w
finish(out, dict(CarouselHare=22, FirehoopLion=23, BigTop=62), sys.argv, (.10, .014, .03))
