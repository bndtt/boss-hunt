"""The Last Stop's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_rail2.py [-- look back LevelCroc]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from rail_kit import *
from rail_kit import _t
from world_kit import Limb
out = {}

# ------------------------------------------------------------------ Level Croc: when the bell rings, you have about four seconds
k = Asset('LevelCroc').seg('body', (0, 4.6, 3)).seg('head', (0, 5.4, -3.6), 'body').seg('gate', (0, 7.4, -4.0), 'head').seg2('light', (2.7, 9.2, -4.6), 'head').seg('tailA', (0, 5.0, 9.6), 'body').seg('tailB', (0, 4.4, 15.6), 'tailA').seg('bell', (0, 5.6, 21.0), 'tailB').seg('plates', (0, 7.4, 3), 'body')
for F_, z in (('F', -1.6), ('B', 7.4)): k.seg2('leg' + F_, (2.6, 4.6, z))
BEL = _t('#b89c5c', '#fff0b8'); k.add('body', blob([ball((0, 5.0, 0), (3.8, 2.7, 4.2), EMER), ball((0, 5.0, 5.6), (3.7, 2.6, 4.8), EMER), ball((0, 4.0, 2.6), (3.2, 1.9, 6.6), BEL)], .3, 760, 4)); k.add('head', blob([ball((0, 5.6, -4.4), (3.3, 2.4, 2.8), EMER), tube([(0, 4.6, -4.6), (0, 4.0, -10), (0, 3.9, -16.6)], [2.9, 2.3, 1.7], BEL, 12, 7, .56, (0, 1, 0))], .26, 760, 3))
for q in (1, -1):
    [k.add('head', lathe([(.38, 0), (.02, 1.5)], CREAMR, 5, (q * (2.5 - .075 * i * 1.4), 4.7 - .05 * i, -6.0 - 1.36 * i), rot(0, 0, -q * 8), 30)) for i in range(8)]; k.add('head', tube([(q * 2.7, 4.95, -5.4), (q * 2.2, 4.45, -10.5), (q * 1.55, 4.3, -16.6)], [.2, .2, .2], NICKEL, 5, 6))
adds(k, 'head', [lathe([(.36, 0), (.02, 1.5)], CREAMR, 5, (x, 4.3, -17.3), None, 30) for x in (-.7, .7)])
# the upper jaw is the barrier
GM = rot(48, 0, 0); G0 = Vector((0, 7.4, -4.0)); GP = lambda x, y, z: tuple(G0 + GM @ Vector((x, y, z))); BL = []
for i in range(7): z0 = -2.6 - 2.05 * i; w = 1.5 - .1 * i; k.add('gate', box(GP(0, 0, z0 - 1.02), (w * 1.5, w, 2.06), RED if i % 2 == 0 else CREAMR, GM, .12))
adds(k, 'gate', [blob([ball(GP(0, .1, -.6), (2.5, 1.7, 2.7), EMER, GM), ball(GP(0, .2, 2.0), (1.8, 1.5, 1.5), EMER, GM)], .22, 420, 3), box(GP(0, .2, 3.9), (3.0, 2.2, 1.9), IRONR, GM, .25), box(GP(0, .2, 2.9), (1.0, .8, 1.6), IRONR, GM), faced(GP(0, .1, -17.0), 1.05, RED, GM, 12, .3), faced(GP(0, .1, -17.3), .56, CREAMR, GM, 10, .1)]); [k.add('gate', lathe([(.3, 0), (.02, 1.3)], CREAMR, 5, GP(q * (1.05 - .05 * i), -.5, -3.8 - 1.9 * i), GM @ rot(180, 0, 0), 30)) for i in range(7) for q in (1, -1)]
put(k, 'gate', [(ball(GP(q * .5, .85, -15.6), (.24, .16, .24), INKR, GM, 1), 'm') for q in (1, -1)] + lamp(GP(0, -.5, -16.2), .8, SIGR, IRONR))
for q, sg in ((1, 'R'), (-1, 'L')): # its eyes take turns
    c = Vector((q * 2.7, 9.6, -5.0)); m = rot(0, -q * 16, 0); put(k, 'light' + sg, [(tube([(q * 2.3, 6.4, -4.4), (q * 2.7, 8.4, -4.7)], [.5, .42], IRONR, 7, 1, 1, V3), 'm'), (faced(tuple(c + m @ Vector((0, 0, .1))), 1.75, INKR, m, 16, .34), 'm'), (faced(tuple(c + m @ Vector((0, 0, -.2))), 1.2, SIGR, m, 14, .2), 'g'), (plate([(0, -.8), (.26, 0), (0, .8), (-.26, 0)], .14, INKR, m, tuple(c + m @ Vector((-q * .16, -.04, -.44)))), 'm'), (tube([tuple(c + m @ Vector((math.cos(a) * 1.5, math.sin(a) * 1.5, -.6))) for a in [math.radians(10 + 32 * j) for j in range(6)]], [.16, .5, .56, .56, .5, .16], INKR, 5, 9, .3, tuple(m @ Vector((0, 0, 1)))), 'm')])
# and the line runs over its back
for i in range(8): z = -2.0 + 1.62 * i; y = 7.62 - .035 * (i - 3) ** 2; k.add('plates', box((0, y, z), (4.6 - .16 * abs(i - 3), .46, .8), WOODR, rot(0, 4 * (-1) ** i, 0), .08)); [k.add('plates', box((q * 1.35, y + .36, z), (.4, .3, .5), IRONR)) for q in (1, -1)]
[k.add('plates', tube([(q * 1.35, 7.0, -3.4), (q * 1.35, 7.98, -1.0), (q * 1.35, 8.06, 3), (q * 1.35, 7.1, 10.2)], [.2] * 4, NICKEL, 5, 10)) for q in (1, -1)]
k.add('tailA', tube([(0, 5.0, 8.4), (0, 4.8, 12.4), (0, 4.4, 16.4)], [3.0, 2.2, 1.6], EMER, 11, 6, .84, (0, 1, 0))); k.add('tailB', tube([(0, 4.4, 15.4), (0, 4.4, 18.6), (0, 5.4, 21.4)], [1.62, 1.0, .4], EMER, 10, 6, .84, (0, 1, 0)))
for sg, zs in (('tailA', (10.6, 12.4, 14.2)), ('tailB', (16.2, 17.9))): [k.add(sg, box((0, 6.9 - .17 * (z - 9.6), z), (3.0 - .16 * (z - 10), .4, .7), WOODR, rot(0, 5, 0), .07)) for z in zs]
adds(k, 'bell', [lathe([(.02, .5), (.9, .3), (1.1, -.5), (1.5, -1.2), (.02, -1.1)], BRASS, 12, (0, 5.0, 21.6), None, 40), ball((0, 3.8, 21.6), .36, IRONR, sub=1), rod((0, 5.3, 21.6), (0, 5.9, 21.3), .14, BRASS, 5)])
for F_, z, zf in (('F', -1.6, -3.0), ('B', 7.4, 8.4)):
    for q, sg in ((1, 'R'), (-1, 'L')): k.add('leg' + F_ + sg, tube([(q * 2.4, 4.8, z), (q * 5.0, 5.0, z), (q * 6.4, 3.0, (z + zf) / 2), (q * 6.5, .8, zf)], [1.5, 1.3, 1.0, .9], EMER, 10, 8)); k.add('leg' + F_ + sg, ball((q * 6.7, .6, zf - .6), (1.3, .6, 1.5), EMER, None, 2)); [k.add('leg' + F_ + sg, lathe([(.3, 0), (.02, 1.0)], CREAMR, 5, (q * 6.7 + dx, .4, zf - 1.8), rot(-94, 0, 0), 30)) for dx in (-.75, 0, .75)]
out['LevelCroc'] = k

# ------------------------------------------------------------------ Rush Hour: the station clock. It runs on its hands
r = Asset('RushHour').seg('body', (0, 14, 0)).seg('hourH', (0, 14.2, -2.6), 'body').seg('minH', (0, 14.2, -2.8), 'body').seg('eyes', (0, 16.0, -2.4), 'body').seg2('knee', (2.2, 19.6, .2), 'body').seg('shoeR', (3.2, 23.0, -.8), 'kneeR').seg('shoeL', (-3.2, 23.0, -.8), 'kneeL').seg('chain', (2.4, 9.8, -1.8), 'body').seg('ticks', (0, 14, 0)).seg2('leg', (4.4, 11.8, .4)).seg2('shin', (7.4, 6.6, 2.2), 'leg')
DZ = rot(90, 0, 0); adds(r, 'body', [lathe([(.02, -2.2), (5.3, -2.2), (5.7, -1.5), (5.7, 1.5), (5.3, 2.2), (.02, 2.2)], NAVY, 28, (0, 14.2, 0), DZ, 30)] + [ring(5.45, .42, BRASS, (0, 14.2, z), DZ, 28, 5) for z in (-2.0, 2.0)])
for s, m in ((1, None), (-1, rot(0, 180, 0))):
    m = m or Matrix.Identity(3); C_ = lambda x, y, z: tuple(Vector((0, 14.2, 0)) + m @ Vector((x, y, z))); r.add('body', faced(C_(0, 0, -2.2), 5.0, '#f0c878', m, 28, .1), 'm'); r.add('body', faced(C_(0, 0, -2.26), 4.72, _t('#e8c894', '#ffeac0'), m, 28, .1))
    for i in range(12): a = i / 12 * math.tau; q = i % 3 == 0; r.add('body', box(C_(math.sin(a) * 4.1, math.cos(a) * 4.1, -2.42), (.46 if q else .24, 1.05 if q else .7, .12), INKR, m @ rot(0, 0, math.degrees(a) if m[0][0] > 0 else math.degrees(a))))
adds(r, 'body', [plate([(-.2, -.8), (-.34, 1.6), (0, 4.0), (.34, 1.6), (.2, -.8)], .16, INKR, m @ rot(0, 0, 8), C_(0, 0, -2.6)), plate([(-.24, -.6), (-.42, 1.2), (0, 2.7), (.42, 1.2), (.24, -.6)], .16, INKR, m @ rot(0, 0, 122), C_(0, 0, -2.6)), faced(C_(0, 0, -2.6), .5, BRASS, m, 10, .2)])
# half past eight makes a moustache
HND = lambda L, w: [(-w * .5, 0), (-w, L * .42), (-w * .3, L * .56), (0, L), (w * .3, L * .56), (w, L * .42), (w * .5, 0)]
r.add('hourH', plate(HND(3.9, .72), .3, INKR, rot(0, 0, 116), (0, 14.0, -2.62), .3)); r.add('minH', plate(HND(4.5, .64), .3, INKR, rot(0, 0, -116), (0, 14.0, -2.86), .3)); r.add('minH', faced((0, 14.0, -2.86), .62, BRASS, None, 12, .3)); r.add('body', tube([(-.9, 12.2, -2.5), (0, 11.8, -2.6), (.9, 12.2, -2.5)], [.07, .16, .07], RED, 5, 5))
put(r, 'eyes', [t for q in (1, -1) for t in eye((q * 1.5, 16.3, -2.5), 1.02, None, (-q * .15, .1), lid=NAVY if q > 0 else None)])
adds(r, 'body', [box((q * 3.0, 9.4, 0), (1.6, 1.2, 2.6), BRASS, rot(0, 0, q * 30), .2) for q in (1, -1)] + [lathe([(.02, 0), (1.5, 0), (1.3, .8), (.02, .8)], BRASS, 12, (0, 19.6, 0), None, 30)])
STRP = lambda p, n: mix(*[rgb(x) for x in (('#3c4c68', '#8494b0') if math.sin((math.atan2(n[2], n[0])) * 5) > 0 else ('#1c2840', '#4c5c7c'))], .5 + .3 * n[1] - .2 * n[2])
for q, sg in ((1, 'R'), (-1, 'L')): # legs up, and no idea what to do with them
    r.add('knee' + sg, tube([(q * 1.5, 19.0, .2), (q * 2.6, 21.2, .9), (q * 3.2, 23.2, -.6)], [1.05, .95, .74], STRP, 12, 7, 1, V3)); r.add('shoe' + sg, blob([ball((q * 3.2, 24.0, -1.4), (.92, .72, 1.7), INKR), ball((q * 3.2, 23.8, -.3), (.8, .8, .84), INKR)], .16, 260, 2)); r.add('shoe' + sg, box((q * 3.2, 24.75, -1.1), (1.5, .26, 3.0), TAND, rot(-4, 0, 0), .08)); r.add('shoe' + sg, ring(.8, .16, CREAMR, (q * 3.2, 23.1, -.5), rot(20, 0, 0), 10, 4))
    r.add('leg' + sg, tube([(q * 4.2, 12.2, .2), (q * 6.6, 9.8, 1.2), (q * 7.6, 6.4, 2.2)], [1.7, 1.45, 1.2], NAVY, 12, 7, 1, V3)); r.add('leg' + sg, ball((q * 4.4, 12.2, .2), (2.0, 1.5, 1.8), BRASS, rot(0, 0, -q * 40), 2)); r.add('shin' + sg, tube([(q * 7.6, 6.9, 2.2), (q * 7.0, 4.6, 1.0), (q * 6.6, 2.6, -.2)], [1.24, 1.15, 1.2], NAVY, 12, 6, 1, V3)); adds(r, 'shin' + sg, [ring(1.2, .34, CREAMR, (q * 6.6, 2.5, -.2), rot(24, 0, q * 10), 13, 4)] + [ball((q * 8.05, 5.6 - 1.0 * j, 1.2 - .5 * j), .2, BRASS, sub=1) for j in range(3)])
    r.add('shin' + sg, blob([ball((q * 6.5, 1.3, -1.0), (1.35, .95, 1.5), CREAMR)] + [tube([(q * 6.5 + dx, 1.0, -1.8), (q * 6.5 + dx * 1.4, .9, -3.0), (q * 6.5 + dx * 1.6, .4, -4.1 + abs(dx) * .4)], [.44, .42, .38], CREAMR, 8, 4) for dx in (-.95, -.32, .32, .95)] + [tube([(q * 5.4, 1.0, -.9), (q * 4.5, .8, -1.5), (q * 4.0, .42, -2.2)], [.46, .42, .36], CREAMR, 8, 4)], .16, 560, 2))
adds(r, 'chain', [tube([(2.4, 9.9, -1.8), (1.8, 8.4, -2.0), (0, 7.8, -2.1), (-1.6, 8.6, -2.0), (-2.4, 9.9, -1.8)], [.13] * 5, BRASS, 5, 12), lathe([(.02, -.2), (.7, -.2), (.76, 0), (.7, .2), (.02, .2)], BRASS, 12, (0, 6.9, -2.1), DZ, 30)])
[r.add('ticks', star4((math.cos(a) * 9.4, 15 + 6 * math.sin(i * 2.2), math.sin(a) * 6), .5, rot(0, 40 * i, 0)), 'g') for i, a in enumerate([k_ / 5 * math.tau for k_ in range(5)])]
out['RushHour'] = r

# ------------------------------------------------------------------ The Iron Horse (boss): it ate the last mile of the line, so that nobody can leave. It meant that kindly
h = Asset('IronHorse').seg('body', (0, 31, 2)).seg('cab', (0, 39, 6), 'body').seg('chest', (0, 31, -12), 'body').seg('neckA', (0, 35.5, -11), 'body').seg('neckB', (0, 44.4, -16.4), 'neckA').seg('head', (0, 53.6, -19.4), 'neckB').seg('jaw', (0, 50.8, -21.6), 'head').seg('stalk', (0, 48.6, -31), 'jaw').seg2('ear', (1.7, 58.0, -18.6), 'head').seg('maneA', (0, 43, -8), 'neckA').seg('maneB', (0, 53, -13), 'neckB').seg('tailA', (0, 36, 18), 'body').seg('tailB', (0, 28, 28), 'tailA').seg('puff', (0, 44, -8), 'body').seg('sparks', (0, 2, 0))
for F_, z, zk in (('F', -9.0, -11.6), ('B', 13.0, 10.4)): h.seg2('drive' + F_, (8.6, 28.0, z), 'body').seg2('leg' + F_, (7.4, 27.0, z)).seg2('shin' + F_, (7.6, 14.4, zk if F_ == 'F' else 10.0), 'leg' + F_)
IVR = lambda p, n: mix(rgb('#ac9474'), rgb('#fff6e2'), .54 + .4 * n[1] - .13 * n[2]); BUR = _t('#6c1430', '#d8485c')
h.add('body', lathe([(.02, -15), (5.4, -15), (7.0, -12.6), (7.8, -8), (7.9, 6), (8.2, 12), (7.6, 16.4), (4.6, 19), (.02, 19.4)], IVR, 26, (0, 31, 0), rot(90, 0, 0), 38)); adds(h, 'body', [ring(R_, .5, BRASS, (0, 31, z), rot(90, 0, 0), 26, 5) for z, R_ in ((-12.4, 7.1), (-7.4, 7.85), (0, 7.9), (7.4, 8.05), (13.4, 8.1))] + [ball((math.cos(a) * 8.0, 31 + math.sin(a) * 8.0, z), .32, BRASS, sub=1) for z in (-10, -3.6, 3.6, 10.4) for a in [math.radians(20 + 28 * j) for j in range(6)]])
for q in (1, -1): # what is left of the fire
    h.add('body', box((q * 7.5, 26.0, 2.0), (1.6, 5.4, 9.4), IRONR, rot(0, 0, -q * 34), .4)); [h.add('body', box((q * 8.05, 25.6, -1.4 + 1.7 * j), (1.4, 4.0, .9), '#e8581c', rot(0, 0, -q * 34)), 'g') for j in range(5)]; h.add('body', tube([(q * 6.6, 36.6, -12), (q * 6.9, 37.0, 0), (q * 6.9, 37.0, 14)], [.36] * 3, BRASS, 6, 5))
adds(h, 'body', [lathe([(1.5, 0), (1.7, 2.6), (1.5, 5.0), (2.5, 7.2), (2.7, 7.8), (1.9, 7.8), (1.6, 6.8), (.02, 6.6)], IRONR, 14, (0, 37.4, -7.4), rot(-8, 0, 0), 35), ring(1.75, .4, BRASS, (0, 40.0, -7.8), rot(-8, 0, 0), 14, 4), lathe([(2.0, 0), (2.0, 1.6), (1.5, 2.8), (.02, 3.3)], BRASS, 14, (0, 38.2, -1.0), None, 40)])
# cab for a saddle: somebody is still sitting in there
adds(h, 'cab', [box((0, 42.4, 7.4), (11.0, 7.6, 11.4), BUR, None, .5), box((0, 39.2, 7.4), (12.2, .9, 12.6), BRASS), box((0, 45.9, 7.4), (11.6, .6, 12.0), BRASS), plate([(math.cos(a) * 6.8, math.sin(a) * 3.8) for a in [math.pi * j / 12 for j in range(13)]], 14.4, IVR, None, (0, 46.1, 7.4)), plate([(math.cos(a) * 7.0, math.sin(a) * 4.0) for a in [math.pi * j / 12 for j in range(13)]], .7, BRASS, None, (0, 46.1, .1)), plate([(math.cos(a) * 7.0, math.sin(a) * 4.0) for a in [math.pi * j / 12 for j in range(13)]], .7, BRASS, None, (0, 46.1, 14.7))])
for q in (1, -1):
    for z in (3.8, 7.4, 11.0): h.add('cab', box((q * 5.6, 43.0, z), (.3, 3.6, 2.6), WIN), 'g'); h.add('cab', box((q * 5.62, 43.0, z), (.34, 3.8, .24), BRASS)); h.add('cab', box((q * 5.6, 40.9, z), (.5, .4, 3.0), BRASS))
    adds(h, 'cab', [ball((q * 5.78, 42.6, 7.0), (.1, .8, .66), '#6a3a10', None, 1), ball((q * 5.78, 41.6, 7.0), (.1, .8, .95), '#6a3a10', None, 1)])
[h.add('cab', box((x, 43.0, z), (3.4, 3.6, .3), WIN), 'g') for x in (-2.6, 2.6) for z in (1.62, 13.18)]; [h.add('cab', box((0, 43.0, z), (.5, 3.8, .5), BRASS)) for z in (1.6, 13.2)]
# the grille it pushes in front of it
[adds(h, 'chest', [bar((q * (.5 + 1.15 * j), 35.0 - .3 * j, -15.2 + .5 * j), (q * (.3 + .72 * j), 21.4 + .9 * j, -21.0 + 1.7 * j), .7, BRASS)]) for q in (1, -1) for j in range(5)]; adds(h, 'chest', [tube([(-6.0, 34.6, -12.6), (0, 35.6, -15.8), (6.0, 34.6, -12.6)], [.8, 1.0, .8], IRONR, 8, 8), tube([(-4.0, 25.6, -13.6), (0, 21.6, -21.6), (4.0, 25.6, -13.6)], [.8, 1.0, .8], IRONR, 8, 10), blob([ball((0, 31, -11), (5.6, 6.4, 4.6), IVR), ball((0, 27, -12.4), (3.6, 3.6, 4.0), IVR)], .5, 420, 3)])
NK = [(0, 32.5, -8.6), (0, 38.6, -14.2), (0, 45.6, -17.2), (0, 54.0, -19.0)]; L1 = Limb(NK, [6.6, 5.2, 4.2, 3.4], (1, 0, 0), .8, 14)
for sg, u0, u1, n_ in (('neckA', 0, .56, 3), ('neckB', .54, 1.0, 3)): # plates that slide over one another
    for i in range(n_): a, b_ = u0 + (u1 - u0) * i / n_, u0 + (u1 - u0) * (i + 1.12) / n_; b_ = min(b_, 1); t = [a + (b_ - a) * j / 3 for j in range(4)]; h.add(sg, tube([tuple(L1.pos(x)) for x in t], [L1.r(x) * (1.06 - .1 * j / 3) for j, x in enumerate(t)], IVR, 14, 4, .8, (1, 0, 0), 40)); d_ = L1.frame(a + .012)[0]; h.add(sg, ring(L1.r(a) * 1.07, .34, BRASS, tuple(L1.pos(a + .012)), turn_to(d_) @ Matrix.Diagonal((.82, 1, 1)), 16, 4))
h.add('head', blob([ball((0, 54.4, -20.0), (3.5, 3.7, 3.9), IVR), tube([(0, 54.6, -21.4), (0, 52.0, -26.6), (0, 49.6, -31.4)], [3.1, 2.3, 2.0], IVR, 13, 7), ball((0, 49.4, -31.8), (2.1, 1.9, 1.7), PINKT)], .34, 1000, 3)); h.add('jaw', blob([tube([(0, 52.0, -20.6), (0, 49.4, -25.6), (0, 47.5, -30.4)], [2.3, 1.6, 1.4], IVR, 11, 6), ball((0, 47.2, -30.8), (1.6, 1.0, 1.3), PINKT)], .3, 420, 2)); adds(h, 'jaw', [box((x, 48.6, -31.2), (.8, .9, .5), CREAMR, rot(30, 0, 0), .12) for x in (-.85, 0, .85)])
adds(h, 'head', [tube([(-3.2, 55.6, -22.6), (-2.6, 51.6, -26.4), (0, 50.4, -28.6), (2.6, 51.6, -26.4), (3.2, 55.6, -22.6)], [.3] * 5, BRASS, 6, 12), tube([(-3.5, 53.0, -19.4), (-3.4, 56.6, -21.4), (0, 58.3, -21.8), (3.4, 56.6, -21.4), (3.5, 53.0, -19.4)], [.3] * 5, BRASS, 6, 12)])
put(h, 'head', [(lathe([(.9, 0), (1.6, .5), (1.7, 1.8), (1.4, 1.9), (.02, 1.7)], BRASS, 14, (0, 57.4, -21.8), rot(-72, 0, 0), 35), 'm'), (lathe([(1.36, 1.86), (1.0, 2.2), (.02, 2.34)], LAMPR, 14, (0, 57.4, -21.8), rot(-72, 0, 0), 60), 'g')])
for q, sg in ((1, 'R'), (-1, 'L')):
    put(h, 'head', eye((q * 2.95, 55.0, -23.2), 1.15, rot(0, -q * 62, 0), (-q * .1, -.1), '#ffd070', lid=IVR)); [h.add('head', rod((q * (3.4 + .2 * j), 55.0, -24.1 + .7 * j), (q * (4.1 + .2 * j), 54.4, -24.9 + .8 * j), .1, INKR, 3, .03)) for j in range(3)]; h.add('head', ball((q * 1.3, 50.0, -33.0), (.5, .4, .3), VELVETD, None, 1)); h.add('ear' + sg, lathe([(.7, 0), (.9, 1.0), (.6, 3.0), (.3, 4.4), (.02, 4.6)], BRASS, 9, (q * 1.8, 57.2, -18.4), rot(-6, 0, -q * 14), 40)); h.add('ear' + sg, box((q * 2.1, 59.2, -19.3), (.7, 1.5, .3), INKR, rot(-6, 0, -q * 14)))
# a stalk of railway, chewed at one end
ST = [(1.2, 48.4, -30.6), (5.0, 47.2, -32.6), (9.6, 47.8, -33.6), (13.6, 51.0, -33.4), (15.6, 55.6, -32.4)]; adds(h, 'stalk', track(ST, 2.2, .3, 9, None, (0, .3, 1), WOODR, 1.6, .44))
# steam for a mane, and for the tail the line it is laying again behind it
STM = lambda p, n: mix(rgb('#9cc4c8'), rgb('#fbfff8'), .56 + .4 * n[1] - .12 * n[2]); q_ = random.Random(4)
for sg, us in (('maneA', (.12, .26, .4, .52)), ('maneB', (.62, .74, .86, .97))): h.add(sg, blob([ball(tuple(L1.pos(u) + Vector((q_.uniform(-.8, .8), 2.6, L1.r(u) * .8 + 1.2 + j * 2.6))), (2.6 - .3 * j, 2.4 - .3 * j, 2.6 - .3 * j), STM) for u in us for j in (0, 1, 2)] , .5, 620, 3))
h.add('maneB', blob([ball((x, y, z), r_, STM) for x, y, z, r_ in ((0, 59.4, -17.0, 2.0), (.7, 60.6, -19.0, 1.5), (-.5, 59.6, -14.6, 2.1))], .4, 240, 3)); h.add('puff', blob([ball(p, r_, STM) for p, r_ in (((0, 47.4, -8.6), 1.9), ((.8, 50.0, -6.6), 2.5), ((-.6, 53.0, -3.6), 3.0), ((.6, 54.6, 1.2), 2.4))], .5, 380, 3))
adds(h, 'tailA', track([(0, 37.0, 16.6), (0, 39.4, 21.6), (0, 35.0, 27.0), (0, 27.6, 29.0)], 4.0, .42, 7, None, (0, 1, .4), WOODR, 1.5, .6)); adds(h, 'tailB', track([(0, 28.2, 28.9), (0, 18.0, 30.0), (0, 7.0, 32.6), (0, 1.6, 40.0), (0, 1.2, 45.0)], 4.0, .42, 9, None, (0, .4, 1), WOODR, 1.5, .6))
for F_, z in (('F', -9.0), ('B', 13.0)):
    zk = -11.6 if F_ == 'F' else 10.0
    for q, sg in ((1, 'R'), (-1, 'L')):
        adds(h, 'drive' + F_ + sg, wheel((q * 10.4, 28.0, z), 6.2, 1.6, None, BUR, 10, 22)); h.add('drive' + F_ + sg, rod((q * 10.6, 24.6, z), (q * 12.0, 24.6, z), .7, BRASS, 8))
        ZF = z + (0 if F_ == 'F' else 1.0); h.add('leg' + F_ + sg, tube([(q * 7.0, 27.5, z), (q * 7.6, 21.0, (z + zk) / 2), (q * 7.6, 14.4, zk)], [4.2, 3.4, 2.3], IVR, 13, 7, 1, V3)); adds(h, 'leg' + F_ + sg, [ball((q * 7.6, 14.4, zk), (2.7, 2.6, 2.7), BRASS, None, 2)])
        h.add('shin' + F_ + sg, tube([(q * 7.6, 14.4, zk), (q * 7.6, 9.0, (zk + ZF) / 2), (q * 7.6, 3.6, ZF)], [2.0, 1.45, 1.7], IRONR, 11, 6, 1, V3)); adds(h, 'shin' + F_ + sg, [tube([(q * 7.6, 12.6, zk + (ZF - zk) * .2), (q * 7.6, 7.2, zk + (ZF - zk) * .7)], [2.3, 2.1], IVR, 11, 1, 1, V3), ring(2.2, .34, BRASS, (q * 7.6, 7.2, zk + (ZF - zk) * .7), None, 12, 4), lathe([(3.4, 0), (3.5, .7), (2.7, 3.6), (1.9, 4.4), (.02, 4.4)], IRONR, 14, (q * 7.6, 0, ZF - .4), None, 35), lathe([(3.5, 0), (3.7, .1), (3.7, .8), (3.5, .9)], BRASS, 14, (q * 7.6, 0, ZF - .4), None, 30)]); h.add('shin' + F_ + sg, blob([ball((q * 7.6 + math.cos(a) * 2.6, 4.6, ZF + math.sin(a) * 2.6), 1.35, STM) for a in [j / 5 * math.tau for j in range(5)]], .4, 200, 2))
[h.add('sparks', star4((math.cos(a) * (15 + 2 * (i % 3)), 6 + 5.5 * i % 40, math.sin(a) * 20), .9 + .2 * (i % 2), rot(0, 45 * i, 0)), 'g') for i, a in enumerate([j / 7 * math.tau for j in range(7)])]
out['IronHorse'] = h
finish(out, dict(LevelCroc=20, RushHour=26, IronHorse=64), sys.argv, (.05, .17, .22))
