"""Saltlick Observatory's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_salt1.py [-- look back Gerbital]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from salt_kit import *
from salt_kit import _t
out = {}
BG = (.10, .16, .30)

# ------------------------------------------------------------------ Gerbital: keeps the planets going. Nobody has ever asked what happens when it stops
g = Asset('Gerbital'); C = Vector((0, 5.0, 0)); R0 = 4.7
g.seg('wheel', tuple(C)).seg('orbit', tuple(C)).seg('body', (0, 2.9, .3)).seg('head', (0, 4.2, -1.0), 'body').seg('tail', (0, 2.6, 2.0), 'body').seg2('ear', (.85, 5.7, -1.2), 'head').seg2('pawF', (.7, 2.2, -.9), 'body').seg2('pawB', (.95, 2.3, 1.3), 'body')
rw = 1.75; rr = math.sqrt(R0 ** 2 - rw ** 2)
for x in (rw, -rw): g.add('wheel', ring(rr, .2, BRS, (x, C.y, 0), rot(0, 0, 90), 30, 5), 'c')
for i in range(16): a = (i + .5) / 16 * math.tau; g.add('wheel', rod((-rw, C.y + math.cos(a) * rr, math.sin(a) * rr), (rw, C.y + math.cos(a) * rr, math.sin(a) * rr), .12, COP, 4))
for a in (30, 90, 150): g.add('wheel', ring(R0, .17, BRSL, tuple(C), rot(a, 0, 0), 30, 4), 'c') # meridians: they meet at both ends of the axle
for x in (3.5, -3.5): g.add('wheel', ring(math.sqrt(R0 ** 2 - 3.5 ** 2), .14, COP, (x, C.y, 0), rot(0, 0, 90), 20, 4), 'c')
for q in (1, -1): g.add('wheel', lathe([(.02, 0), (.5, 0), (.62, .18), (.3, .34), (.34, .7), (.02, .95)], BRS, 10, (q * 4.65, C.y, 0), rot(0, 0, -q * 90), 35), 'c')
OM = rot(-19, 0, -14); W = lambda r, a, y=0: tuple(C + OM @ Vector((math.sin(a) * r, y, -math.cos(a) * r)))
n = 40; G = [[Vector(W(r, i / n * math.tau, y)) for i in range(n + 1)] for r, y in ((6.0, .16), (6.75, .16), (6.75, -.16), (6.0, -.16), (6.0, .16))]
g.add('orbit', surf(outward([[G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]] for j in (0,) for i in range(n)], tuple(C - OM @ Vector((0, 40, 0)))), TEA, 30)); g.add('orbit', surf(outward([[G[2][i], G[2][i + 1], G[3][i + 1], G[3][i]] for i in range(n)], tuple(C + OM @ Vector((0, 40, 0)))), TEAD, 30))
g.add('orbit', surf(outward([[G[1][i], G[1][i + 1], G[2][i + 1], G[2][i]] for i in range(n)], tuple(C)), BRS, 60)); g.add('orbit', surf([f[::-1] for f in outward([[G[3][i], G[3][i + 1], G[4][i + 1], G[4][i]] for i in range(n)], tuple(C))], BRS, 60))
for i in range(20): a = i / 20 * math.tau; g.add('orbit', bar(W(6.1 if i % 5 else 6.0, a, .19), W(6.6 if i % 5 else 6.74, a, .19), .13, IVO, .1)) # the scale, engraved
for a, r, c, d in ((1.35, 1.1, COR, MUS), (2.7, .75, MUS, RUS), (4.1, .95, NITL, TEAL_), (5.45, .55, IVO, IVOD)): g.add('orbit', world(W(6.38, a, r * .72 + .16), r, c, d, None, 3 if r > 1 else 2, a), 'c'); g.add('orbit', rod(W(6.38, a, .1), W(6.38, a, .5), .3, BRSD, 6))
FUR, BEL = _t('#a8501c', '#ffb870'), _t('#c8a080', '#fff0d8')
FC = lambda p, n: mix(FUR(p, n), BEL(p, n), smooth(-.05, -.55, n[1]))
g.add('body', blob([ball((0, 2.95, .5), (1.4, 1.4, 1.95), FC), ball((0, 3.5, -.8), (1.05, 1.1, 1.1), FC), ball((0, 2.7, 1.5), (1.35, 1.25, 1.2), FC)], .15, 620, 2))
g.add('head', blob([ball((0, 4.75, -1.6), (1.28, 1.12, 1.3), FC), ball((0, 4.4, -2.55), (.72, .62, .75), BEL), ball((.62, 4.35, -2.2), (.6, .55, .6), BEL), ball((-.62, 4.35, -2.2), (.6, .55, .6), BEL)], .13, 620, 2)); g.add('head', ball((0, 4.62, -3.28), (.24, .18, .18), COR)); g.add('head', box((0, 3.93, -2.92), (.36, .42, .16), IVO, None, .05))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * .82, 5.02, -2.36)); g.add('head', ball(tuple(e), (.34, .4, .34), INKN, None, 2), 'c'); g.add('head', ball(tuple(e + Vector((q * .1, .16, -.26))), .12, '#ffffff', None, 1), 'g')
    m = rot(8, -q * 22, -q * 16); g.add('ear' + sg, ball((q * 1.05, 6.35, -1.15), (.8, .92, .24), FUR, m, 2)); g.add('ear' + sg, ball(tuple(Vector((q * 1.05, 6.3, -1.15)) + m @ Vector((0, -.05, -.14))), (.55, .66, .18), _t('#c06860', '#ffb0a0'), m, 2))
    g.add('pawF' + sg, tube([(q * .75, 2.5, -.9), (q * .8, 1.6, -1.35), (q * .75, .98, -1.75)], [.4, .3, .32], FC, 7, 5)); g.add('pawB' + sg, blob([ball((q * 1.0, 2.15, 1.35), (.62, .95, .95), FUR), tube([(q * 1.05, 1.4, 1.5), (q * 1.1, .95, 1.1), (q * 1.1, .85, .1)], [.36, .32, .28], BEL, 7, 5)], .12, 260, 1))
    for y, z in ((.06, 0), (-.1, .1)): g.add('head', tube([(q * .6, 4.35 + y, -2.9), (q * 1.5, 4.45 + y * 5, -3.0 + z)], [.045, .02], IVO, 3, 1))
g.add('tail', tube([(0, 2.6, 2.0), (0, 2.7, 3.0), (0, 3.8, 3.3), (0, 4.9, 2.9), (0, 5.6, 2.4)], [.24, .18, .16, .17, .15], FUR, 6, 10, 1, (1, 0, 0))); g.add('tail', ball((0, 5.95, 2.2), (.4, .75, .4), RUSD, rot(24, 0, 0), 2))
resize(g, ['body', 'head', 'tail', 'earR', 'earL', 'pawFR', 'pawFL', 'pawBR', 'pawBL'], 1.24, (0, .75, 0), (0, .72, .1)); out['Gerbital'] = g

# ------------------------------------------------------------------ Earwitness: a desert fox with two dishes for ears. Hears a crisp packet from two hundred miles away, and will say so in court
f = Asset('Earwitness').seg('body', (0, 5.6, .6)).seg('head', (0, 7.9, -2.2), 'body').seg('jaw', (0, 8.0, -4.0), 'head').seg2('dish', (1.25, 10.1, -2.0), 'head').seg('tailA', (0, 5.9, 3.6), 'body').seg('tailB', (0, 7.6, 7.6), 'tailA').seg2('foreA', (.95, 5.0, -1.3), 'body').seg2('foreB', (.95, 2.6, -1.0), 'foreA').seg2('hindA', (1.05, 5.4, 2.6), 'body').seg2('hindB', (1.15, 2.4, 3.6), 'hindA')
FX, FXD, FXB, SOCK = _t('#b45c20', '#ffc07c'), _t('#7c3418', '#cc7c40'), _t('#c8a07c', '#fff0d8'), _t('#3c1c24', '#80484c')
FC2 = lambda p, n: mix(FX(p, n), FXB(p, n), smooth(-.1, -.6, n[1] + .35 * n[2]))
f.add('body', blob([ball((0, 5.6, 2.2), (1.55, 1.7, 1.9), FC2, None, 3), ball((0, 5.5, .2), (1.4, 1.55, 2.0), FC2, None, 3), ball((0, 5.7, -1.4), (1.4, 1.65, 1.4), FC2, None, 3), ball((0, 5.0, -2.2), (1.0, 1.35, .8), FXB, None, 2), tube([(0, 6.2, -1.6), (0, 7.6, -2.4), (0, 8.6, -2.8)], [1.25, 1.05, 1.1], FC2, 12, 5, 1, (1, 0, 0))], .2, 1300, 2))
for x, y, z in ((0, 5.9, -3.0), (.55, 5.3, -2.8), (-.55, 5.3, -2.8), (0, 4.7, -2.7)): f.add('body', tube([(x * .8, y + .7, z + .4), (x, y, z - .15), (x * 1.1, y - 1.0, z + .1)], [.42, .5, .05], FXB, 6, 4, .7, (1, 0, 0))) # a bib of long hair
f.add('head', blob([ball((0, 9.1, -3.1), (1.6, 1.35, 1.5), FC2, None, 3), tube([(0, 8.8, -4.0), (0, 8.5, -5.2), (0, 8.35, -6.2)], [.95, .55, .3], FC2, 12, 5, .85, (1, 0, 0)), ball((1.05, 8.55, -3.3), (.85, .7, .9), FXB, None, 2), ball((-1.05, 8.55, -3.3), (.85, .7, .9), FXB, None, 2)], .15, 1000, 2)); f.add('head', ball((0, 8.5, -6.42), (.32, .26, .24), INKN, None, 2), 'c')
f.add('jaw', tube([(0, 8.05, -3.9), (0, 7.95, -4.9), (0, 7.98, -5.7)], [.6, .4, .16], FXB, 8, 5, .6, (1, 0, 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(6, -q * 40, -q * 14); e = Vector((q * .98, 9.35, -4.12)); f.add('head', ball(tuple(e), (.44, .36, .26), INKN, m, 2), 'c'); f.add('head', ball(tuple(e + m @ Vector((-q * .1, .12, -.22))), .11, '#ffffff', None, 1), 'g'); f.add('head', tube([(q * .5, 9.35, -4.75), (q * .95, 9.85, -4.2), (q * 1.6, 9.75, -3.5)], [.08, .15, .07], FXD, 5, 5))
    f.add('head', tube([(q * .55, 8.6, -5.0), (q * .75, 8.95, -4.6), (q * .8, 9.1, -4.3)], [.06, .14, .06], SOCK, 5, 4)) # the dark line under the eye
    for sgn in (0, 1): f.add('head', tube([(q * .4, 8.4 - .12 * sgn, -5.5), (q * 1.3, 8.35 - .3 * sgn, -5.5)], [.035, .015], INKN, 3, 1))
    # the ear: a bowl with the outline of a fox's ear, on a brass fork
    P0 = Vector((q * 1.05, 10.0, -2.3)); dm = rot(6, -q * 20, -q * 27); CC = P0 + dm @ Vector((0, 4.5, 0)); OUTL = lambda a: (3.35 + 1.5 * max(0, math.cos(a)) ** 7 - .35 * max(0, -math.cos(a)) ** 3) * (1 - .1 * abs(math.sin(a)))
    EP = lambda a, k, off=0: CC + dm @ Vector((math.sin(a) * OUTL(a) * k, math.cos(a) * OUTL(a) * k, 1.25 - 1.55 * k * k + off)); n = 24
    for k0, k1, col in ((.002, .34, COR), (.34, .4, BRS), (.4, .72, IVO), (.72, .76, BRSD), (.76, 1.0, IVO)): f.add('dish' + sg, grid([[EP(i / n * math.tau, k) for i in range(n + 1)] for k in (k0, k1)], col, 60, tuple(dm @ Vector((0, 0, -1)))))
    f.add('dish' + sg, grid([[EP(i / n * math.tau, k, .16) for i in range(n + 1)] for k in (.002, .4, .75, 1.0)], FX, 60, tuple(dm @ Vector((0, 0, 1))))); f.add('dish' + sg, tube([EP(i / n * math.tau, 1.0, .08) for i in range(n + 1)], [.2] * 3, FXD, 5, 26, 1, tuple(dm @ Vector((0, 0, 1)))))
    for i in range(10): a = i / 10 * math.tau; f.add('dish' + sg, tube([EP(a, k, -.03) for k in (.4, .7, .97)], [.055] * 2, COP, 3, 3, 1, tuple(dm @ Vector((0, 0, 1)))))
    fo = CC + dm @ Vector((0, 0, -2.7)); [f.add('dish' + sg, rod(EP(a, .8), fo, .075, BRSD, 4)) for a in (0, math.tau / 3, -math.tau / 3)]; f.add('dish' + sg, lathe([(.02, -.3), (.34, -.3), (.24, .25), (.02, .35)], BRS, 8, tuple(fo), dm @ rot(90, 0, 0), 30), 'c'); f.add('dish' + sg, ball(tuple(fo + dm @ Vector((0, 0, -.36))), .2, '#e82c1c', None, 1), 'g')
    f.add('dish' + sg, tube([P0 - dm @ Vector((0, .5, 0)), P0 + dm @ Vector((0, .8, .5)), CC + dm @ Vector((0, -1.6, 1.0))], [.62, .5, .3], BRSD, 8, 5, 1, V3)); f.add('head', lathe([(.85, -.35), (.95, 0), (.7, .3), (.02, .35)], BRS, 12, tuple(P0), dm, 35), 'c'); f.segs['dish' + sg]['pivot'] = tuple(P0)
    f.add('foreA' + sg, tube([(q * .95, 5.5, -1.3), (q * 1.0, 4.0, -1.35), (q * .95, 2.6, -1.0)], [.75, .52, .38], FC2, 9, 6, 1, V3)); f.add('foreB' + sg, tube([(q * .95, 2.75, -1.03), (q * .95, 1.4, -1.25), (q * .95, .45, -1.35)], [.38, .3, .32], SOCK, 8, 6, 1, V3)); f.add('foreB' + sg, ball((q * .95, .34, -1.7), (.42, .34, .72), SOCK, None, 2))
    f.add('hindA' + sg, blob([ball((q * 1.0, 4.9, 2.7), (.78, 1.35, 1.35), FX), tube([(q * 1.1, 4.0, 2.5), (q * 1.15, 3.1, 2.9), (q * 1.15, 2.4, 3.6)], [.7, .5, .36], FC2, 9, 5, 1, V3)], .15, 420, 1)); f.add('hindB' + sg, tube([(q * 1.15, 2.5, 3.65), (q * 1.15, 1.4, 3.3), (q * 1.15, .45, 2.9)], [.36, .29, .32], SOCK, 8, 6, 1, V3)); f.add('hindB' + sg, ball((q * 1.15, .34, 2.5), (.42, .34, .78), SOCK, None, 2))
TLF = Limb([(0, 5.9, 3.4), (0, 5.9, 5.4), (0, 7.6, 7.6), (0, 10.4, 8.4), (0, 12.6, 7.2)], [.45, 1.0, 1.45, 1.25, .06], (1, 0, 0)); TC = lambda p, n: mix(FC2(p, n), SOCK(p, n), smooth(10.0, 10.7, p[1] + .25 * math.sin(p[0] * 5)))
for sg, a, b_ in (('tailA', 0, .5), ('tailB', .46, 1)): f.add(sg, tube([tuple(TLF.pos(a + (b_ - a) * i / 8)) for i in range(9)], [TLF.r(a + (b_ - a) * i / 8) for i in range(9)], TC, 12, 11, 1, (1, 0, 0)))
f.segs['tailB']['pivot'] = tuple(TLF.pos(.48))
out['Earwitness'] = f

# ------------------------------------------------------------------ Weldebeest: joins what has come apart. The mask comes down before the sparks do
w = Asset('Weldebeest').seg('body', (0, 9, 0)).seg('neck', (0, 11.0, -4.6), 'body').seg('head', (0, 12.6, -7.0), 'neck').seg('mask', (0, 13.6, -8.0), 'head').seg2('ear', (1.5, 13.3, -6.9), 'head').seg('beard', (0, 9.6, -6.0), 'neck').seg('apron', (0, 10.0, -5.7), 'body').seg('tailA', (0, 9.6, 6.6), 'body').seg('tailB', (0, 14.4, 9.8), 'tailA').seg('spark', (0, 19, 7), 'tailB')
for F_, z in (('F', -3.4), ('B', 4.6)): w.seg2('leg' + F_, (1.95, 8.2 if F_ == 'F' else 7.8, z)).seg2('shin' + F_, (2.05, 4.2, -3.3 if F_ == 'F' else 5.5), 'leg' + F_)
HID, HIDD, HIDL = _t('#7c3830', '#e09c74'), _t('#341a2c', '#84485a'), _t('#a05c50', '#f0bc98')
HB = lambda p, n: mix(HID(p, n), HIDD(p, n), .72 * smooth(.45, .75, math.sin(p[2] * 2.7 + .5 * math.sin(p[1] * 1.6))) * smooth(-5.6, -3.6, p[2]) * smooth(2.8, .2, p[2]) * smooth(6.5, 8.0, p[1])) # the stripes on its shoulder
w.add('body', blob([ball((0, 10.3, -2.6), (2.75, 3.1, 3.3), HB, None, 3), ball((0, 9.0, 1.4), (2.35, 2.45, 3.4), HB, None, 3), ball((0, 8.7, 4.6), (2.2, 2.3, 2.3), HID, None, 3), ball((0, 12.3, -2.4), (1.35, 1.7, 2.4), HID, None, 2)], .3, 1700, 3))
w.add('neck', blob([tube([(0, 11.0, -3.8), (0, 11.9, -5.8), (0, 12.8, -7.4)], [2.1, 1.7, 1.35], HID, 12, 6, 1.1, (1, 0, 0))], .25, 420, 2))
FA = Vector((0, 8.1, -12.0)) - Vector((0, 13.9, -8.2)); FM = turn_to(-FA, (0, 0, 1)); FP = lambda x, y, z: Vector((0, 13.9, -8.2)) + FA.normalized() * (-y) + Vector((x, 0, 0)) + Vector((0, FA.z, -FA.y)).normalized() * (-z) # x across, y up the face, z out of it
nrmF = (FP(0, 0, 1) - FP(0, 0, 0)); FS = 1 if nrmF.z < 0 else -1; FQ = lambda x, y, z: tuple(FP(x, y, z * FS))
w.add('head', blob([ball((0, 13.1, -8.1), (1.55, 1.55, 1.7), HID, None, 3), tube([(0, 12.6, -8.6), (0, 10.6, -10.0), (0, 8.7, -11.2)], [1.4, 1.05, 1.12], lambda p, n: mix(HID(p, n), HIDD(p, n), smooth(10.6, 9.0, p[1])), 12, 6, 1, (1, 0, 0)), ball((0, 8.45, -11.35), (1.25, .95, 1.0), HIDD, None, 2)], .2, 1000, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    w.add('head', ball((q * .55, 8.75, -12.2), (.28, .24, .2), INKN, None, 1)); e = Vector((q * 1.32, 12.2, -9.5)); w.add('head', ball(tuple(e), (.3, .4, .42), INKN, None, 2), 'c'); w.add('head', ball(tuple(e + Vector((q * .2, .17, -.24))), .11, '#ffffff', None, 1), 'g'); w.add('head', tube([(q * .95, 12.75, -9.75), (q * 1.45, 12.75, -9.35), (q * 1.55, 12.35, -8.8)], [.1, .2, .1], HIDL, 5, 5))
    HO = [(q * .7, 14.2, -7.6), (q * 2.2, 14.4, -7.9), (q * 3.7, 13.5, -8.3), (q * 4.7, 14.0, -8.5), (q * 4.6, 15.9, -8.3), (q * 3.6, 17.4, -7.9)]
    HL = Limb(HO, [.95, .78, .66, .56, .42, .1], V3); w.add('head', tube([tuple(HL.pos(u / 13)) for u in range(14)], [HL.r(u / 13) for u in range(14)], lambda p, n: mix(_t('#5c2c1c', '#c87c4c')(p, n), _t('#c89458', '#ffe8b8')(p, n), smooth(14.0, 16.6, p[1])), 10, 18, 1, V3), 'c'); w.add('head', ring(.8, .16, BRS, tuple(HL.pos(.2)), turn_to(HL.pos(.22) - HL.pos(.18)), 12, 4), 'c')
    w.add('ear' + sg, tube([(q * 1.3, 13.2, -6.9), (q * 2.4, 12.6, -6.5), (q * 3.4, 11.7, -6.2)], [.3, .52, .06], HID, 7, 6, .5, (0, .5, 1)))
    w.add('legF' + sg, tube([(q * 1.8, 9.0, -3.4), (q * 1.95, 6.8, -3.4), (q * 2.05, 4.2, -3.3)], [1.35, .92, .62], HID, 10, 6, 1, V3)); w.add('shinF' + sg, ball((q * 2.05, 4.25, -3.3), .66, HIDD, None, 2)); w.add('shinF' + sg, tube([(q * 2.05, 4.3, -3.3), (q * 2.05, 2.5, -3.2), (q * 2.05, .9, -3.4)], [.62, .46, .5], HIDD, 9, 6, 1, V3))
    w.add('legB' + sg, tube([(q * 1.7, 8.6, 4.4), (q * 1.95, 6.6, 4.4), (q * 2.05, 4.2, 5.5)], [1.55, 1.15, .6], HID, 10, 6, 1, V3)); w.add('shinB' + sg, ball((q * 2.05, 4.25, 5.5), .64, HIDD, None, 2)); w.add('shinB' + sg, tube([(q * 2.05, 4.3, 5.55), (q * 2.05, 2.6, 5.2), (q * 2.05, .9, 4.8)], [.6, .46, .5], HIDD, 9, 6, 1, V3))
    for F_, z in (('F', -3.65), ('B', 4.55)): w.add('shin' + F_ + sg, lathe([(.86, 0), (.74, .55), (.56, 1.05), (.02, 1.1)], COP, 9, (q * 2.05, 0, z), None, 35), 'c')
    # a bottle on either side: one of each, and never the wrong way round
    BC = COR if q > 0 else TEA; y, z0 = 9.9, -.6; w.add('body', lathe([(.02, 0), (.8, 0), (1.12, .35), (1.12, 5.0), (.86, 5.7), (.42, 6.1), (.42, 6.35), (.02, 6.4)], BC, 14, (q * 3.05, y, z0), rot(90, 0, 0), 50), 'c')
    for z in (.4, 3.4): w.add('body', ring(1.14, .14, LEAD, (q * 3.05, y, z0 + z + .4), rot(90, 0, 0), 14, 4))
    w.add('body', lathe([(.02, 0), (.3, 0), (.3, .7), (.02, .75)], BRS, 8, (q * 3.05, y, z0 + 6.3), rot(90, 0, 0), 30), 'c'); w.add('body', lathe([(.62, 0), (.62, .22), (.02, .24)], IVO, 12, (q * 3.05, y + .75, z0 + 6.7), rot(90, 0, 0), 30)); w.add('body', ring(.62, .11, BRS, (q * 3.05, y + .75, z0 + 6.85), rot(90, 0, 0), 12, 4), 'c')
for z in (.2, 3.2): w.add('body', tube([(math.sin(a) * 2.8, 9.3 + math.cos(a) * 2.2, z) for a in [math.radians(-62 + 124 * i / 6) for i in range(7)]], [.3] * 7, LEA, 5, 8, .4, V3))
# the mask: one bent sheet, a window, two knobs to swing on
MW = lambda v: 2.25 - .95 * smooth(.55, 0, v) - .35 * smooth(.8, 1, v); MH = 6.9
def MP(u, v, d=0): x = (u * 2 - 1) * MW(v) * 1.02; return Vector(FQ(x, -5.9 + MH * v, 2.35 + .35 * math.sin(math.pi * v) + d - .5 * x * x * .55))
MC = MUS; G = [[MP(i / 10, j / 8) for i in range(11)] for j in range(9)]; TO = Vector(FQ(0, 0, 1)) - Vector(FQ(0, 0, 0))
w.add('mask', grid(G, MC, 60, tuple(TO)), 'c'); w.add('mask', grid([[MP(i / 10, j / 8, -.18) for i in range(11)] for j in range(9)], MUSD, 60, tuple(-TO)))
EDG = [MP(i / 10, 0, -.09) for i in range(11)] + [MP(1, j / 8, -.09) for j in range(1, 9)] + [MP(i / 10, 1, -.09) for i in range(9, -1, -1)] + [MP(0, j / 8, -.09) for j in range(7, -1, -1)]; w.add('mask', tube(EDG, [.17] * 4, BRSD, 5, 46, 1, tuple(TO)))
w1 = [[MP(.17 + .66 * i / 6, .6 + .19 * j, .14) for i in range(7)] for j in range(2)]; w.add('mask', grid(w1, '#2cb06c', 60, tuple(TO)), 'g'); w2 = [MP(.17 + .66 * i / 6, .6, .16) for i in range(7)] + [MP(.17 + .66 * i / 6, .79, .16) for i in range(6, -1, -1)]; w.add('mask', tube(w2 + [w2[0]], [.24] * 4, PLUMD, 5, 26, 1, tuple(TO)))
for j in range(3): w.add('mask', tube([MP(.3 + .4 * i / 4, .12 + .1 * j, .06) for i in range(5)], [.12] * 3, PLUMD, 4, 5, 1, tuple(TO))) # air
w.add('mask', surf(outward([[MP(.43, .84, .06), MP(.57, .84, .06), MP(.57, .99, .06), MP(.43, .99, .06)]], tuple(Vector(FQ(0, -2, -40)))), COR))
for q in (1, -1): w.add('mask', lathe([(.02, 0), (.62, 0), (.55, .3), (.3, .42), (.02, .5)], BRS, 12, (q * 1.75, 13.5, -8.3), rot(0, 0, -q * 90), 35), 'c'); w.add('mask', tube([(q * 1.85, 13.5, -8.3), tuple(MP(.5 + q * .5, .86, -.1))], [.22, .2], BRSD, 5, 1))
w.segs['mask']['pivot'] = (0, 13.5, -8.3)
q_ = random.Random(3)
for i in range(9): # a mane like a wire brush
    u = i / 8; p = Vector((0, 14.4, -6.6)).lerp(Vector((0, 13.6, -.4)), u) + Vector((0, .5 * math.sin(u * 3.1), 0)); sg = 'neck' if u < .4 else 'body'
    for x in (-.35, .35): w.add(sg, tube([p + Vector((x, -.9, 0)), p + Vector((x * 1.6, .7, .3)), p + Vector((x * 2.6, 2.0 - .5 * abs(u - .4), 1.0))], [.5, .42, .05], HIDD, 5, 4, .7, (1, 0, 0)))
for i in range(7): u = i / 6; p = Vector((0, 10.9, -8.3)).lerp(Vector((0, 8.9, -4.7)), u); [w.add('beard', tube([p + Vector((x, .5, 0)), p + Vector((x * 1.4, -1.2, -.2)), p + Vector((x * .8, -2.7 + .5 * abs(u - .45), .3))], [.42, .4, .05], HIDD, 5, 4, .7, (1, 0, 0))) for x in (-.4, .4)]
AP = lambda u, v: Vector(((u - .5) * 2 * (1.35 + 1.15 * smooth(.1, .5, v)), 10.4 - 6.0 * v, -6.0 + .4 * v + 1.5 * (2 * u - 1) ** 2 + .12 * math.sin(u * 12) * v)) # leather, and it has seen a lot
w.add('apron', grid([[AP(i / 8, j / 5) for i in range(9)] for j in range(6)], LEA, 60, (0, 0, -1))); w.add('apron', grid([[AP(i / 8, j / 5) + Vector((0, 0, .16)) for i in range(9)] for j in range(6)], LEAD, 60, (0, 0, 1))); w.add('apron', tube([AP(i / 8, 1) + Vector((0, 0, .08)) for i in range(9)], [.17] * 3, LEAD, 5, 10)); pk = [[AP(.3 + .4 * i / 3, .42 + .26 * j / 2) - Vector((0, 0, .16)) for i in range(4)] for j in range(3)]; w.add('apron', grid(pk, LEAD, 60, (0, 0, -1)))
for x, c in ((-.4, BRS), (.05, COP), (.45, IVO)): w.add('apron', rod((x, 7.2, -6.0), (x * 1.1, 8.7, -6.35), .15, c, 5)) # tools
TL = Limb([(0, 9.7, 6.2), (0, 10.2, 8.6), (0, 13.0, 10.2), (0, 16.0, 9.9), (0, 18.0, 8.0)], [.62, .5, .42, .42, .46], (1, 0, 0))
for sg, a, b in (('tailA', 0, .56), ('tailB', .54, 1)): w.add(sg, tube([tuple(TL.pos(a + (b - a) * i / 8)) for i in range(9)], [TL.r(a + (b - a) * i / 8) for i in range(9)], RUSD, 9, 12, 1, (1, 0, 0))); [w.add(sg, ring(TL.r(u) * 1.02, .11, BRS, tuple(TL.pos(u)), turn_to(TL.pos(u + .01) - TL.pos(u - .01)), 9, 4), 'c') for u in [a + (b - a) * (i + .5) / 6 for i in range(6)]]
w.segs['tailB']['pivot'] = tuple(TL.pos(.55)); d = (TL.pos(1) - TL.pos(.96)).normalized(); d = (d + Vector((0, .75, 0))).normalized(); p = TL.pos(1); w.add('tailB', lathe([(.4, -.3), (.66, 0), (.66, 1.0), (.42, 1.3), (.34, 2.3), (.46, 2.5), (.3, 2.6), (.02, 2.4)], BRS, 12, tuple(p), turn_to(d), 35), 'c')
from weather_kit import drop
w.segs['spark']['pivot'] = tuple(p + d * 2.4); w.add('spark', drop(tuple(p + d * 3.15), .62, '#e8740c', turn_to(d), 8), 'g'); w.add('spark', drop(tuple(p + d * 2.9), .36, '#7cc8e8', turn_to(d), 7), 'g')
for i in range(7): a = i / 7 * math.tau; s = (turn_to(d) @ Vector((math.cos(a), .9 + .5 * (i % 2), math.sin(a)))).normalized(); w.add('spark', octa(tuple(p + d * 2.7 + s * (1.3 + .5 * (i % 3))), .13, STG, 1.8), 'g')
out['Weldebeest'] = w
finish(out, dict(Gerbital=11, Earwitness=17, Weldebeest=20), sys.argv, BG)
