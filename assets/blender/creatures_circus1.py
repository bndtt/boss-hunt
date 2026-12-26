"""The Velvet Circus's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_circus1.py [-- look back PopcornPoodle]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from circus_kit import *
from world_kit import Limb
from circus_kit import _t
out = {}

# ------------------------------------------------------------------ Popcorn Poodle: it won first prize at a dog show. Then somebody turned up the heat
b = Asset('PopcornPoodle').seg('body', (0, 4.7, 1.9)).seg('neck', (0, 5.6, -1.6), 'body').seg('head', (0, 8.0, -2.4), 'neck').seg('hat', (0, 10.3, -2.2), 'head').seg2('ear', (1.0, 8.9, -2.2), 'head').seg('tail', (0, 5.4, 2.9), 'body').seg('pops', (0, 7, -1), 'body')
for F_, z in (('F', -1.5), ('B', 2.1)): b.seg2('leg' + F_, (.85, 4.3, z))
SK = _t('#b4505c', '#ffb0a0')
b.add('body', blob([tube([(0, 5.0, -2.0), (0, 4.9, .2), (0, 5.0, 2.6)], [1.35, 1.0, 1.15], SK, 12, 8, 1, (1, 0, 0)), ball((0, 4.9, 2.2), (1.2, 1.2, 1.15), SK), ball((.8, 4.5, 2.1), (.82, 1.15, .95), SK), ball((-.8, 4.5, 2.1), (.82, 1.15, .95), SK)], .16, 620, 3)); b.add('body', puff((0, 5.0, -1.3), (1.95, 1.9, 1.75), 34, 3, .36, 1100)); b.add('body', puff((0, 5.5, 2.5), (1.12, .8, .9), 14, 5, .42, 320))
b.add('neck', tube([(0, 5.8, -1.7), (0, 7.0, -2.3), (0, 8.4, -2.4)], [.95, .72, .7], SK, 10, 5, 1, (1, 0, 0))); adds(b, 'neck', gores([(.62, 0), (1.5, -.24), (1.72, -.5)], 14, (TEALC, CREAMC), (0, 7.5, -2.35), rot(-12, 0, 0), 1, TEALD) + [ring(.74, .14, BRASS, (0, 7.56, -2.35), rot(-12, 0, 0), 12, 4)])
b.add('head', blob([ball((0, 8.8, -2.5), (.95, .95, 1.0), SK), tube([(0, 8.7, -3.0), (0, 8.75, -4.4), (0, 8.8, -5.5)], [.68, .46, .42], SK, 10, 6), ball((0, 8.55, -4.9), (.46, .4, .7), SK)], .11, 620, 2)); b.add('head', ball((0, 9.05, -5.8), (.34, .28, .28), INKC, None, 2)); b.add('head', puff((0, 9.9, -2.3), (1.22, 1.05, 1.15), 22, 8, .42, 620)); b.add('head', tube([(-.36, 8.45, -5.3), (0, 8.32, -5.5), (.36, 8.45, -5.3)], [.05, .06, .05], INKC, 4, 5))
for q, sg in ((1, 'R'), (-1, 'L')):
    put(b, 'head', eye((q * .62, 9.05, -3.25), .4, rot(6, -q * 34, 0), (-q * .1, -.1), lid=SK, iris='#2c1a3c')); [b.add('head', rod((q * (.86 + .13 * k), 9.12, -3.5 + .16 * k), (q * (1.12 + .2 * k), 9.4, -3.72 + .22 * k), .045, INKC, 3, .015)) for k in range(3)]
    b.add('ear' + sg, puff((q * 1.42, 8.1, -2.1), (.66, 1.12, .8), 16, 11 + q, .46, 380)); 
    for F_, z in (('F', -1.5), ('B', 2.1)):
        P_ = [(q * .85, 4.7, z), (q * .9, 3.0, z - .1 if F_ == 'F' else z - .25), (q * .9, 1.6, z + (.05 if F_ == 'F' else .35)), (q * .9, .4, z)]; b.add('leg' + F_ + sg, tube(P_, [.62 if F_ == 'F' else .78, .44, .32, .3], SK, 8, 7, 1, V3)); b.add('leg' + F_ + sg, puff((q * .9, 1.42, z + .08), (.72, .66, .72), 13, 20 + q, .44, 280)); b.add('leg' + F_ + sg, ball((q * .9, .27, z - .22), (.42, .27, .56), SK, None, 2))
adds(b, 'hat', [ball((0, 12.86, -1.9), .3, BRASS, None, 1)] + gores([(.86, 0), (.02, 2.35)], 8, (SCAR, CREAMC), (0, 10.62, -2.35), rot(12, 0, 0), 2) + [ring(.86, .13, BRASS, (0, 10.62, -2.35), rot(12, 0, 0), 14, 4)])
b.add('tail', tube([(0, 5.3, 2.9), (0, 6.3, 3.7), (0, 7.4, 3.8)], [.28, .2, .18], SK, 6, 5, 1, (1, 0, 0))); b.add('tail', puff((0, 8.0, 3.8), .82, 15, 31, .44, 340))
q_ = random.Random(6)
for i in range(6): a = i * 2.4; b.add('pops', puff((math.cos(a) * 2.7, 6.2 + .9 * i % 3.4, -1.0 + math.sin(a) * 2.5), .27, 5, i, .7, 60, .1))
out['PopcornPoodle'] = b

# ------------------------------------------------------------------ Loose Cannon: it slipped its chain and wants to play. Nobody else does
c = Asset('LooseCannon').seg('wheels', (0, 4.3, 0)).seg('body', (0, 4.3, 0)).seg('barrel', (0, 6.0, -.2), 'body').seg('ball', (0, 9.4, -5.6), 'barrel').seg2('eye', (1.46, 12.2, -3.4), 'barrel').seg('fuseA', (0, 4.8, 4.2), 'barrel').seg('fuseB', (0, 6.6, 5.8), 'fuseA').seg('spark', (0, 8.3, 5.4), 'fuseB').seg('chain', (-1.5, 2.2, 5.6), 'body').seg('smoke', (0, 10, -6), 'barrel')
D = Vector((0, .44, -.9)).normalized(); BM = turn_to(D, (1, 0, 0)); BC = Vector((0, 6.0, -.2)); U = lambda s: BC + D * s; UP = BM @ Vector((1, 0, 0)); UP = UP if UP.y > 0 else -UP
def bore(p, n): d = Vector(p) - BC; s = d.dot(D); return rgb(INKC) if s > 4.1 and (d - D * s).length < 2.14 else MIDN(p, n)
adds(c, 'barrel', [lathe([(.02, -5.5), (.7, -5.4), (.8, -4.9), (.5, -4.5), (1.7, -4.3), (2.5, -3.6), (2.7, -2.4), (2.55, 0), (2.2, 3.2), (2.05, 5.0), (2.5, 5.9), (2.75, 6.6), (2.75, 7.1), (2.3, 7.2), (2.12, 7.1), (1.95, 6.6), (1.9, 4.2), (.02, 4.2)], bore, 24, tuple(BC), BM, 32)] + [ring(r, .22, BRASS, tuple(U((a + e) / 2)), BM, 24, 4, 30, (e - a) / .44) for r, a, e in ((2.66, -3.0, -2.2), (2.44, 1.0, 1.6), (2.76, 6.5, 7.2))])
for i in range(9): # gold stars, painted by somebody who loved it
    a = math.radians(-160 + 40 * i); s = (-1.0, 3.2)[i % 2]; r = 2.66 if s < 0 else 2.24; side = BM @ Vector((math.cos(a), 0, math.sin(a))); z_ = side; x_ = D.cross(z_).normalized(); c.add('barrel', star5(tuple(U(s) + side * r), .78 if s < 0 else .6, Matrix((x_, D, z_)).transposed(), .3))
SIDE = Vector((1, 0, 0))
for q, sg in ((1, 'R'), (-1, 'L')):
    e0 = U(5.5) + UP * 4.35 + SIDE * q * 1.46; m = rot(-4, -q * 9, 0); c.add('barrel', tube([U(3.0) + UP * 1.4 + SIDE * q, U(4.4) + UP * 3.2 + SIDE * q * 1.3, e0 + Vector((0, -.2, .7))], [1.0, 1.0, 1.1], MIDN, 9, 6, 1, (1, 0, 0))); put(c, 'eye' + sg, eye(tuple(e0), 1.5, m, (-q * .25, .1), lid=MIDN, ring_=BRASS)); c.add('barrel', tube([U(-.7) + UP * 2.3 + SIDE * q * 1.5, U(-.2) + UP * 3.3 + SIDE * q * 1.9, U(1.0) + UP * 3.3 + SIDE * q * 1.8, U(1.5) + UP * 2.1 + SIDE * q * 1.4], [.24, .3, .3, .24], BRASS, 7, 8))
    put(c, 'wheels', [(s, 'm') for s in wheel((q * 3.7, 4.3, 0), 4.05, .8, None, SCAR, 10, 24, BRASS, False)]); c.add('wheels', star5((q * 4.5, 4.3, 0), 1.1, rot(0, 90 * q, 0), .3))
    c.add('body', tube([(q * 2.7, 5.9, -.6), (q * 2.4, 4.4, 1.6), (q * 1.5, 2.2, 5.2), (q * .6, 1.0, 7.4)], [.55, .62, .5, .42], SCAR, 6, 8, 1.1, (1, 0, 0))); c.add('body', ball((q * 2.9, 6.0, -.2), (.5, .8, .8), BRASS, None, 1))
adds(c, 'body', [rod((-4.4, 4.3, 0), (4.4, 4.3, 0), .36, BRASS, 8), box((0, 2.7, 4.2), (2.6, .5, .7), SCARD, rot(28, 0, 0)), box((0, 1.6, 6.2), (1.5, .5, .7), SCARD, rot(28, 0, 0)), ring(.62, .3, INKC, (0, .92, 7.6), rot(0, 0, 90), 12, 6), ball((0, .92, 7.6), (.5, .4, .4), BRASS, None, 1)])
adds(c, 'ball', gores([(1.95 * math.sin(a), -1.95 * math.cos(a)) for a in [math.pi * k / 8 for k in range(9)]], 8, (SCAR, CREAMC), tuple(U(6.5)), BM @ rot(64, 0, 20), 2, hard=70))
L1 = Limb([tuple(U(-5.0)), tuple(U(-6.4) + Vector((0, .5, .3))), tuple(U(-6.6) + Vector((0, 2.4, .7))), tuple(U(-5.8) + Vector((0, 4.4, .9)))], [.3, .3, .27, .24], (1, 0, 0)); ropec = lambda p, n: mix(rgb('#a88050'), rgb('#f8e4b0'), .5 + .3 * n[1] + .24 * math.sin(p[1] * 7 + p[2] * 7))
c.segs['fuseA']['pivot'] = tuple(L1.pos(0)); c.segs['fuseB']['pivot'] = tuple(L1.pos(.5)); c.segs['spark']['pivot'] = tuple(L1.pos(1))
for sg, u0, u1 in (('fuseA', 0, .54), ('fuseB', .5, 1)): c.add(sg, tube([tuple(L1.pos(u0 + (u1 - u0) * j / 4)) for j in range(5)], [L1.r(u0)] * 5, ropec, 7, 10, 1, (1, 0, 0)))
c.add('spark', star4(tuple(L1.pos(1)), 1.25, FIREY, rot(0, 90, 0)), 'g'); c.add('spark', star4(tuple(L1.pos(1)), 1.25, FIREY), 'g'); c.add('spark', star4(tuple(L1.pos(1)), .8, FIREO, rot(0, 45, 45)), 'g')
[c.add('chain', sh) for sh in chain([(-1.5, 2.2, 5.6), (-2.6, .9, 6.4), (-3.6, .3, 7.6), (-4.8, .3, 8.0)], .36, SILV, 9)]
for i, (x, y, z, r) in enumerate(((0, 0, 0, .9), (.9, .8, -.3, .7), (-.8, 1.0, .1, .75), (.2, 1.7, 0, .6))): c.add('smoke', ball(tuple(U(5.0) + Vector((x, y, z)) * .7), r * .9, SILV, None, 1))
out['LooseCannon'] = c

# ------------------------------------------------------------------ Trapeze Lemur: its ropes are tied to two stars. The owner of the stars has not noticed yet
t = Asset('TrapezeLemur').seg('stars', (0, 23, 0)).seg('swing', (0, 21.7, 0)).seg('body', (0, 12.6, 0), 'swing').seg('head', (0, 9.9, -.2), 'body').seg('hips', (0, 6.8, .1), 'body').seg2('arm', (1.0, 9.0, 0), 'body').seg('tailA', (0, 6.0, .7), 'hips').seg('tailB', (0, 3.4, 3.4), 'tailA').seg('tailC', (0, 4.2, 7.2), 'tailB').seg2('leg', (.75, 6.0, 0), 'hips').seg2('shin', (1.0, 3.7, -1.2), 'leg').seg('dust', (0, 14, 0))
FUR, FURD, WHI = _t('#74789c', '#dcdcf0'), _t('#181428', '#4c4468'), _t('#c8c0d4', '#ffffff')
for q in (1, -1): t.add('stars', star5((q * 3.4, 23.2, 0), 1.7, rot(0, 0, q * 8), .34, FIREY), 'g'); t.add('stars', ring(.5, .13, BRASS, (q * 3.4, 21.7, 0), rot(90, 0, 0), 10, 4)); t.add('swing', tube([(q * 3.4, 21.6, 0), (q * 3.4, 18.6, 0), (q * 3.4, 16.0, 0)], [.13] * 3, lambda p, n: mix(rgb('#b89868'), rgb('#fff0c8'), .5 + .3 * n[1] + .3 * math.sin(p[1] * 6)), 6, 12, 1, V3)); t.add('swing', ball((q * 4.1, 15.9, 0), .5, BRASS, None, 1)); t.add('swing', strip([(q * 3.4, 16.6, 0), (q * 4.0, 15.2, .5), (q * 3.7, 13.6, .9), (q * 4.5, 12.0, 1.1)], [.9, .8, .7, .1], .07, SCAR, (0, .2, 1), 8))
t.add('swing', rod((-4.0, 15.9, 0), (4.0, 15.9, 0), .32, BRASS, 8))
t.add('body', blob([ball((0, 8.6, .05), (1.25, 1.35, .95), TEALC), ball((0, 7.3, .1), (.95, 1.1, .82), TEALC), ball((0, 9.7, -.05), (.7, .7, .6), FUR)], .13, 480, 3)); t.add('body', star5((0, 8.5, -.93), .62, rot(6, 0, 0), .3)); t.add('body', ring(.72, .17, BRASS, (0, 9.6, -.05), None, 12, 4))
t.add('hips', blob([ball((0, 6.5, .15), (.98, .85, .85), TEALC), ball((0, 6.0, .3), (.86, .6, .76), TEALC)], .13, 240, 2)); adds(t, 'hips', gores([(.85, 0), (1.75, -.75)], 14, (CREAMC, TEALC), (0, 6.7, .15), None, 1, TEALD))
t.add('head', blob([ball((0, 10.9, -.35), (1.35, 1.2, 1.15), WHI), ball((0, 11.3, .1), (1.3, 1.05, 1.0), FUR), tube([(0, 10.6, -1.0), (0, 10.35, -1.8), (0, 10.3, -2.35)], [.72, .5, .36], WHI, 9, 4)], .11, 700, 2)); t.add('head', ball((0, 10.46, -2.62), (.3, .24, .22), INKC, None, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    t.add('head', ball((q * .66, 11.0, -1.12), (.62, .66, .36), FURD, rot(0, -q * 26, 0), 2)); put(t, 'head', eye((q * .68, 11.02, -1.36), .44, rot(0, -q * 22, 0), (0, 0), '#ffb428')); t.add('head', blob([ball((q * 1.3, 12.0, .0), (.56, .66, .3), FUR, rot(0, 0, -q * 34)), ball((q * 1.3, 12.0, -.14), (.36, .46, .26), WHI, rot(0, 0, -q * 34))], .09, 130, 2))
    t.add('arm' + sg, blob([tube([(q * 1.0, 9.2, 0), (q * 1.9, 10.6, -.05), (q * 1.9, 12.6, -.05)], [.5, .38, .34], FUR, 8, 7, 1, V3), ball((q * 1.9, 12.7, -.1), (.42, .5, .5), FURD)], .1, 330, 2)); t.add('arm' + sg, ring(.44, .1, BRASS, (q * 1.9, 11.7, -.05), None, 10, 4))
    t.add('leg' + sg, tube([(q * .62, 6.2, .1), (q * .95, 5.0, -.7), (q * 1.0, 3.7, -1.2)], [.72, .56, .42], FUR, 9, 5, 1, V3)); t.add('shin' + sg, blob([tube([(q * 1.0, 3.8, -1.2), (q * .95, 2.4, -.5), (q * .85, 1.3, .1)], [.43, .34, .27], FUR, 8, 5, 1, V3), ball((q * .82, .86, .12), (.3, .7, .34), FURD, rot(10, 0, 0))], .1, 260, 2)); t.add('shin' + sg, ring(.36, .1, BRASS, (q * .9, 1.8, -.2), rot(-20, 0, 0), 9, 4))
TL = Limb([(0, 6.0, .7), (1.2, 3.7, 2.4), (3.2, 2.5, 3.5), (5.2, 4.3, 4.0), (5.7, 7.8, 3.5), (4.5, 10.2, 2.8), (3.1, 9.4, 2.5)], [.5, .7, .84, .94, .98, .9, .3], (1, 0, 0), 1, 10)
# its rings, so that it can count its own tail
for sg, u0, u1 in (('tailA', 0, .36), ('tailB', .335, .69), ('tailC', .665, 1)):
    for i in range(15): # one piece per ring, so the edges stay sharp
        a, e = i / 15, (i + 1) / 15
        if u0 <= (a + e) / 2 < (u1 if u1 < 1 else 2): t.add(sg, tube([tuple(TL.pos(a + (e - a) * j / 2)) for j in range(3)], [TL.r(a) * (1.0), TL.r((a + e) / 2) * 1.12, TL.r(e)], FURD if i % 2 else WHI, 10, 3, 1, (1, 0, 0), 50))
t.segs['tailB']['pivot'] = tuple(TL.pos(.36)); t.segs['tailC']['pivot'] = tuple(TL.pos(.69))
resize(t, [sg for sg in t.segs if sg not in ('stars', 'swing', 'dust')], 1.27, (0, 12.6, 0), (0, 15.9, 0)) # it was made at the size of a cat
for i in range(8): a = i * 2.4; t.add('dust', star4((math.cos(a) * (3.4 + .3 * i), 6 + i * 1.7, math.sin(a) * 3.4), .34, FIREY, rot(0, 40 * i, 0)), 'g')
out['TrapezeLemur'] = t
finish(out, dict(PopcornPoodle=11, LooseCannon=12, TrapezeLemur=22), sys.argv, (.10, .014, .03))
