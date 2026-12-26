"""Sudsea's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_suds1.py [-- look back HareDryer]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from suds_kit import *
from suds_kit import _t
out = {}
BG = (.36, .68, .68)

# ------------------------------------------------------------------ Hare Dryer: full of hot air, and off before anybody has found a towel
h = Asset('HareDryer').seg('body', (0, 3.0, .6)).seg('head', (0, 6.9, .4), 'body').seg('gust', (0, 8.6, -6.6), 'head').seg2('earA', (.95, 10.5, .3), 'head').seg2('earB', (1.5, 13.0, 1.7), 'earA').seg('cordA', (0, 2.3, 2.0), 'body').seg('cordB', (0, 3.9, 5.4), 'cordA').seg2('arm', (1.25, 5.2, -.7), 'body').seg2('leg', (1.55, 2.5, .9), 'body').seg2('foot', (1.75, .75, 1.7), 'leg')
HY = 8.6; Zm = rot(90, 0, 0) # the barrel lies along z: lathe's y becomes +z
h.add('head', lathe([(.02, 3.5), (1.1, 3.45), (1.75, 3.1), (2.25, 2.2), (2.42, 1.0), (2.36, -.4), (2.1, -1.7), (1.72, -2.9), (1.55, -3.5)], RASP, 24, (0, HY, 0), Zm, 60), 'c')
h.add('head', lathe([(2.2, -1.42), (2.24, -1.52), (2.06, -2.2), (1.98, -2.2)], CREAM, 24, (0, HY, 0), Zm, 30)); h.add('head', lathe([(1.5, -3.3), (1.72, -3.35), (1.72, -3.75), (1.6, -3.85), (1.66, -5.2), (1.86, -6.2), (1.74, -6.28), (1.5, -5.6), (1.42, -4.6), (.02, -4.6)], CHROME, 24, (0, HY, 0), Zm, 35), 'c')
for r in (.55, 1.05): h.add('head', ring(r, .13, '#e8741c', (0, HY, -4.85), Zm, 14, 4), 'g') # warm inside
h.add('head', lathe([(1.35, 3.2), (1.45, 3.5), (1.3, 3.72), (1.1, 3.62)], CHROME, 18, (0, HY, 0), Zm, 40), 'c')
for i in range(5): x = (i - 2) * .42; w_ = math.sqrt(1.15 ** 2 - x * x); h.add('head', box((x, HY, 3.56), (.16, w_ * 2, .2), INKS)) # the air comes in at the back
h.add('head', blob([ball((0, HY + 1.55, -4.1), (.62, .5, .55), CORALL)], .12, 120, 1)); 
for q in (.36, -.36): h.add('head', box((q, HY - 1.75, -5.7), (.66, 1.5, .3), IVOR, rot(-8, 0, 0), .1)) # a hare's teeth
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(8, -q * 50, 0); e = Vector((q * 1.75, HY + .95, -1.55)); put(h, 'head', eye(tuple(e), .98, m, (-q * .3, .05), '#fbf4e4', INKS)); h.add('head', tube([(q * 1.0, HY + 2.05, -2.3), (q * 1.75, HY + 2.2, -1.75), (q * 2.3, HY + 1.85, -.9)], [.1, .24, .1], RASPD, 6, 5))
    EA = Limb([(q * .95, 10.3, .3), (q * 1.25, 12.0, .9), (q * 1.75, 14.0, 2.4), (q * 2.4, 15.6, 4.9)], [.62, .95, 1.12, .72, .12], (q * .35, .5, -1), .42, 10)
    IN = lambda u: EA.pos(u) + EA.frame(u)[2] * EA.r(u) * .3 * (1 if EA.frame(u)[2].z < 0 else -1)
    for sg2, u0, u1 in (('earA', 0, .47), ('earB', .43, 1)):
        us = [u0 + (u1 - u0) * j / 6 for j in range(7)]; h.add(sg2 + sg, tube([tuple(EA.pos(u)) for u in us], [EA.r(u) for u in us], RASP, 10, 7, .42, (q * .35, .5, -1)), 'c'); us = [max(.06, u0) + (min(u1, .93) - max(.06, u0)) * j / 5 for j in range(6)]; h.add(sg2 + sg, tube([tuple(IN(u)) for u in us], [EA.r(u) * .62 for u in us], CORALL, 8, 6, .3, (q * .35, .5, -1)))
    h.segs['earB' + sg]['pivot'] = tuple(EA.pos(.45))
    h.add('arm' + sg, tube([(q * 1.2, 5.4, -.6), (q * 1.75, 4.5, -1.3), (q * 1.35, 4.0, -2.3)], [.5, .44, .52], RASP, 8, 6), 'c')
    h.add('leg' + sg, blob([ball((q * 1.6, 2.3, 1.0), (.95, 1.55, 1.5), RASP, rot(-20, 0, 0)), ball((q * 1.75, 1.1, 1.7), (.6, .7, .7), RASP)], .15, 420, 2), 'c')
    h.add('foot' + sg, blob([tube([(q * 1.75, .62, 2.0), (q * 1.9, .5, .2), (q * 2.05, .48, -2.2)], [.5, .6, .62], CREAM, 9, 6, .75), ball((q * 2.05, .5, -2.3), (.78, .5, .7), CREAM)], .13, 360, 1)); [h.add('foot' + sg, tube([(q * 2.05 + x, .72, -2.95), (q * 2.05 + x, .85, -2.5)], [.05, .05], RASPD, 4, 1)) for x in (-.25, .25)]
h.add('body', tube([(0, 7.6, .1), (0, 5.8, .5), (0, 3.9, .8), (0, 2.2, 1.0)], [1.35, 1.25, 1.4, 1.55], RASP, 14, 10, 1.15, V3), 'c'); h.add('body', ball((0, 2.2, 1.0), (1.55, 1.1, 1.8), RASP, None, 2), 'c')
h.add('body', plate([(-.62, -1.5), (.62, -1.5), (.72, 0), (.62, 1.5), (-.62, 1.5), (-.72, 0)][::-1], .5, CREAM, rot(-9, 0, 0), (0, 5.0, -.78), .3)); 
for y, c in ((5.75, MINT), (4.95, SUN), (4.15, CORAL)): h.add('body', box((0, y, -1.06 + (5 - y) * -.16), (.74, .46, .5), c, rot(-9, 0, 0), .1)) # cool, warm, hare
CO = [(math.sin(a) * .62, 2.3 + .55 * a / math.tau + .62 * math.cos(a), 2.4 + a / math.tau * 1.0) for a in [j / 8 * math.tau for j in range(25)]]
h.add('cordA', tube([(0, 2.4, 1.8)] + CO, [.17] * 6, INKS, 5, 46)); h.segs['cordB']['pivot'] = CO[-1]; c0 = Vector(CO[-1])
h.add('cordB', tube([c0, c0 + Vector((0, .3, .8)), c0 + Vector((0, 1.5, 1.5)), c0 + Vector((0, 2.9, 1.3))], [.17] * 4, INKS, 5, 8)); pc = c0 + Vector((0, 3.3, 1.2)); h.add('cordB', lathe([(.3, -.7), (.62, -.2), (.95, .5), (.95, .85), (.02, .9)], CREAM, 14, tuple(pc), rot(-10, 0, 0), 35)); [h.add('cordB', rod(pc + rot(-10, 0, 0) @ Vector((x, .8, 0)), pc + rot(-10, 0, 0) @ Vector((x, 2.0, 0)), .19, CHROME, 8), 'c') for x in (-.42, .42)]
from weather_kit import curl
adds(h, 'gust', [curl((0, HY + .5, -6.3), (0, .12, -1), 3.6, .95, (0, 1, 0), .34, FOAMS[0]), curl((.6, HY - .2, -6.3), (.45, -.02, -1), 2.7, .7, (1, .2, 0), .28, FOAMS[3]), curl((-.6, HY - .5, -6.3), (-.45, -.12, -1), 2.9, .7, (-1, -.4, 0), .28, FOAMS[1])])
out['HareDryer'] = h

# ------------------------------------------------------------------ Tap Dancer: hot on the left, cold on the right, and both feet in time. Has never once been turned off
_CH = CHROME
def CHROME(p, n): return tuple(x ** 1.25 * .84 for x in _CH(p, n)) # darker than other chrome: it dances on a pale floor
d = Asset('TapDancer').seg('body', (0, 6.6, 0)).seg('neck', (0, 10.6, 0), 'body').seg('head', (0, 15.0, -2.3), 'neck').seg('drip', (0, 12.2, -4.6), 'head').seg2('arm', (1.3, 9.6, 0), 'body').seg2('hand', (4.0, 8.4, -.4), 'arm').seg2('leg', (.85, 6.0, 0)).seg2('shin', (.95, 3.45, -1.25), 'leg')
d.add('body', lathe([(.02, 5.4), (.9, 5.4), (1.25, 5.8), (1.15, 6.3), (.95, 6.7), (1.05, 7.2), (1.55, 8.4), (1.75, 9.3), (1.6, 10.0), (1.2, 10.35), (.02, 10.4)], CHROME, 22, (0, 0, 0), None, 60), 'c')
for i in range(3): d.add('body', ring(1.12 + .1 * i, .26, RASP, (0, 6.55 + .42 * i, 0), None, 20, 6)) # a cummerbund
d.add('body', lathe([(1.35, 10.1), (1.5, 10.2), (1.5, 10.62), (1.3, 10.8), (1.0, 10.85)], CHROME, 20, (0, 0, 0), None, 30), 'c')
for q in (1, -1): d.add('body', plate([(0, .22), (q * 1.55, .85), (q * 1.7, 0), (q * 1.55, -.85), (0, -.22)][::q], .5, SUN, rot(-6, 0, 0), (0, 9.7, -1.78), .3))
d.add('body', box((0, 9.7, -1.86), (.62, .62, .6), DUCKD, None, .12)); [d.add('body', ball((0, y, z), .17, INKS, None, 1)) for y, z in ((8.6, -1.6), (7.95, -1.38))]
NC = Limb([(0, 10.5, 0), (0, 12.6, .55), (0, 15.0, .35), (0, 16.7, -1.3), (0, 16.4, -3.6), (0, 14.6, -4.6), (0, 13.2, -4.7)], [.86, .74, .7, .7, .7, .74, .8], (1, 0, 0))
for sg, u0, u1, n in (('neck', 0, .42, 9), ('head', .38, 1, 14)): us = [u0 + (u1 - u0) * j / 8 for j in range(9)]; d.add(sg, tube([tuple(NC.pos(u)) for u in us], [NC.r(u) for u in us], CHROME, 14, n, 1, (1, 0, 0)), 'c')
d.segs['head']['pivot'] = tuple(NC.pos(.4)); d.add('neck', ring(.86, .2, CHROME, tuple(NC.pos(.4)), turn_to(NC.pos(.42) - NC.pos(.38)), 16, 6), 'c')
d.add('head', lathe([(.8, .5), (1.05, .35), (1.12, -.35), (.98, -.6), (.78, -.55), (.7, -.2), (.02, -.2)], CHROME, 18, (0, 13.0, -4.7), None, 30), 'c'); d.add('head', lathe([(.55, 0), (.55, .7), (.95, .85), (1.05, 1.15), (.85, 1.45), (.02, 1.55)], CHROME, 14, tuple(NC.pos(.62) + Vector((0, .45, 0))), None, 40), 'c') # the little pull on top of every good tap
d.segs['drip']['pivot'] = (0, 12.4, -4.7); d.add('drip', drop((0, 11.55, -4.7), .52, WATER, None, 10), 'c')
for q, sg, col, dot in ((1, 'R', SKYB, IVOR), (-1, 'L', CORAL, IVOR)):
    d.add('arm' + sg, tube([(q * 1.2, 9.5, 0), (q * 2.4, 9.2, .1), (q * 3.5, 8.3, .1), (q * 4.0, 8.0, -.2)], [.55, .5, .46, .5], CHROME, 12, 8, 1, V3), 'c'); d.add('arm' + sg, ring(.62, .2, CHROME, (q * 1.6, 9.45, 0), rot(0, 0, 90 - q * 12), 14, 5), 'c')
    E_, H_ = Vector((q * 4.0, 8.0, -.2)), Vector((q * 5.6, 10.4, -1.2)); d.segs['hand' + sg]['pivot'] = tuple(E_); d.add('hand' + sg, ball(tuple(E_), .62, CHROME, None, 2), 'c'); d.add('hand' + sg, tube([tuple(E_), tuple(E_.lerp(H_, .5) + Vector((q * .2, -.15, 0))), tuple(H_)], [.46, .4, .44], CHROME, 12, 5, 1, V3), 'c'); put(d, 'hand' + sg, knob(tuple(H_ + (H_ - E_).normalized() * .35), 1.5, col, turn_to((H_ - E_) + Vector((0, .6, -1.6))), dot))
    d.add('leg' + sg, tube([(q * .8, 6.0, 0), (q * .95, 4.8, -.8), (q * .95, 3.45, -1.25)], [.6, .46, .42], PATENT, 12, 6, 1, V3), 'c'); d.add('shin' + sg, ball((q * .95, 3.45, -1.25), .5, CHROME, None, 2), 'c'); d.add('shin' + sg, tube([(q * .95, 3.45, -1.25), (q * 1.0, 2.1, -.45), (q * 1.0, .9, .1)], [.42, .4, .5], PATENT, 12, 6, 1, V3), 'c')
    d.add('shin' + sg, blob([ball((q * 1.0, .72, .25), (.62, .6, .8), IVOR), tube([(q * 1.0, .75, .2), (q * 1.1, .5, -1.0), (q * 1.2, .42, -2.2)], [.6, .56, .5], PATENT, 9, 6, .8)], .1, 420, 1), 'c'); d.add('shin' + sg, plate([(-.42, .8), (-.6, -.2), (-.62, -2.0), (-.3, -2.8), (.3, -2.8), (.62, -2.0), (.6, -.2), (.42, .8)], .16, CHROME, rot(90, 0, 0), (q * 1.1, .08, 0), 0), 'c')
out['TapDancer'] = d; CHROME = _CH

# ------------------------------------------------------------------ Comb Jelly: wears a shower cap, because her hair is never quite finished
j = Asset('CombJelly'); Y = 13.2; j.seg('cap', (0, Y, 0)).seg('frill', (0, Y - .5, 0), 'cap').seg('bow', (0, Y + 4.4, -2.2), 'cap')
CAPC, DOTC = _t('#6c3cb0', '#cca0f8'), _t('#d4c0c8', '#fff0f0')
PL = lambda a, y: 1 + .028 * math.cos(16 * a) * smooth(5.2, .5, y); PR_ = [(4.55, .1), (5.0, .7), (5.35, 1.7), (5.3, 2.8), (4.8, 3.9), (3.9, 4.75), (2.6, 5.35), (1.2, 5.6), (.02, 5.65)]
CP = lathe(PR_, CAPC, 48, (0, Y - .4, 0), None, 60, PL); j.add('cap', CP, 'c')
from world_kit import Look, tree_of, paint
tr = tree_of(CP); q = random.Random(4)
for yaw, pit, r in [(a + o, p, r) for p, r, n, o in ((8, .72, 9, 0), (34, .68, 7, 20), (60, .6, 4, 10)) for a in [360 / n * i for i in range(n)]]: j.add('cap', paint([(math.cos(t) * r, math.sin(t) * r) for t in [i / 10 * math.tau for i in range(10)]], Look((0, Y + 1.6, 0), yaw, pit), tr, DOTC, .13, .7))
j.add('cap', lathe([(4.6, .15), (4.2, -.25), (2.0, -.7), (.02, -.8)], _t('#a83c88', '#f49cc4'), 24, (0, Y - .4, 0), None, 60))
G = []; n = 72 # the frill: one long wave all round
for r, y, k in ((4.55, 0, .1), (5.1, -.45, .3), (5.9, -1.15, .62)): G.append([Vector((math.cos(a) * (r + k * math.cos(18 * a)), Y - .5 + y - k * .35 * math.cos(18 * a + .6), math.sin(a) * (r + k * math.cos(18 * a)))) for a in [i / n * math.tau for i in range(n + 1)]])
from broth_kit import grid
FC = _t('#c89cb8', '#ffe4ec'); j.add('frill', grid(G, FC, 70, None, (0, Y + 6, 0), True)); j.add('frill', grid([[p + Vector((0, .07, 0)) for p in r] for r in G], FC, 70, None, (0, Y - 9, 0), True)); j.add('frill', ring(4.62, .26, SUN, (0, Y - .45, 0), None, 40, 5))
COLS = [CORAL, SUN, MINT, SKYB, RASP, TURQ, SUN, CORAL]; N = 6
for i in range(N): # six combs of two links each
    a = math.radians(30 + i * 60); D_ = Vector((math.sin(a), 0, -math.cos(a))); s = Vector((math.cos(a), 0, math.sin(a))); M = Matrix((s, Vector((0, 1, 0)), s.cross(Vector((0, 1, 0))))).transposed(); p = D_ * 3.3 + Vector((0, Y - .7, 0)); nm = 'ABCDEF'[i]; j.seg('comb' + nm, tuple(p), 'cap').seg('tine' + nm, tuple(p + Vector((0, -5.6, 0))), 'comb' + nm); L1, L2 = 4.9, 4.2
    j.add('comb' + nm, ring(.34, .12, CHROME, tuple(p + Vector((0, -.25, 0))), M @ rot(90, 0, 0), 10, 4), 'c'); adds(j, 'comb' + nm, comb(tuple(p + Vector((0, -.55, 0)) - s * 1.2), L1, 2.9, COLS[i], M, 9, .34), 'c'); j.add('tine' + nm, ring(.3, .11, CHROME, tuple(p + Vector((0, -5.75, 0))), M @ rot(90, 0, 0), 10, 4), 'c'); adds(j, 'tine' + nm, comb(tuple(p + Vector((0, -6.0, 0)) - s * .9), L2, 2.3, COLS[(i + 3) % 6], M, 8, .3), 'c')
for i, (x, z, L, col) in enumerate(((.9, -.5, 8.6, CORAL), (-1.0, -.3, 9.6, SUN), (.1, 1.0, 7.4, MINT))): # and hair ties, which nobody ever finds again
    nm = 'curl' + 'ABC'[i]; j.seg(nm, (x, Y - 1.0, z), 'cap'); T_ = 7; P = [(x + math.cos(a) * .75 * (1 - .3 * k), Y - 1.0 - L * k, z + math.sin(a) * .75 * (1 - .3 * k)) for k, a in [(u / (T_ * 7), u / 7 * math.tau) for u in range(T_ * 7 + 1)]]; j.add(nm, tube(P, [.2, .22, .2, .16], col, 5, 58, 1, (.1, 1, .1)))
bw = Vector((1.7, Y + 3.9, -4.5)); mb = rot(34, -20, 0) @ rot(0, 0, -12)
for q in (1, -1): j.add('bow', plate([(0, .3), (q * 1.1, 1.15), (q * 2.2, 1.0), (q * 2.3, -.7), (q * 1.1, -.95), (0, -.3)][::q], .7, CORAL, mb, tuple(bw), .35)); j.add('bow', plate([(0, 0), (q * .7, -.3), (q * 1.7, -1.9), (q * .8, -2.1)][::-q], .24, CORALD, mb, tuple(bw + mb @ Vector((0, 0, .1)))))
j.add('bow', ball(tuple(bw + mb @ Vector((0, 0, -.2))), (.52, .56, .5), CORALD, mb, 2)); j.segs['bow']['pivot'] = tuple(bw)
out['CombJelly'] = j
finish(out, dict(HareDryer=15, TapDancer=17.5, CombJelly=20), sys.argv, BG)
