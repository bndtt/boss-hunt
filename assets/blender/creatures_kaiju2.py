"""Kaiju Bay's two strongest and the boss.   sh tools/try.sh creatures_kaiju2.py Stormweaver   (draws)   sh tools/blender.sh creatures_kaiju2.py [-- look back Harbinger]   (exports)"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from kaiju_kit import *
from kaiju_kit import _t, _shape
from rail_kit import faced
out = {}

# ------------------------------------------------------------------ Stormweaver: a blue sea dragon the size of a storm front, holding the lightning between its fingers
w = Asset('Stormweaver').seg('body', (0, 18, 0)).seg('neck', (0, 20.6, -4.6), 'body').seg('head', (0, 22.4, -9.4), 'neck').seg('jaw', (0, 21.4, -10.2), 'head').seg('hornR', (1.4, 24.6, -9.6), 'head').seg('hornL', (-1.4, 24.6, -9.6), 'head')
w.seg2('armA', (2.6, 20.0, -3.0), 'body').seg2('fanA', (8.6, 21.6, -5.4), 'armA').seg2('lowA', (8.6, 21.2, -5.4), 'armA').seg('hind', (0, 16.0, 7.0), 'body').seg2('armB', (2.2, 15.6, 9.0), 'hind').seg('tail', (0, 13.6, 16.0), 'hind').seg2('armC', (1.3, 13.4, 18.4), 'tail').seg('tip', (0, 14.6, 23.6), 'tail').seg('mast', (0, 18.6, 30.0), 'tip')
NV, NVL, SLV = _t('#0c1c54', '#2c5cb4'), _t('#1c3c8c', '#5c94dc'), _t('#6c8cb0', '#e0f0f8'); EL, ELL = '#1c9cf0', '#8cdcff'
def seak(y0=.0): # blue on the back, silver below, a torn border between them
    return lambda p, n: mix(SLV(p, n), mix(NV(p, n), NVL(p, n), .5 + .5 * math.sin(p[2] * 1.9 + math.sin(p[0] * 2))), smooth(-.12, .1, n[1] + y0 + .16 * math.sin(p[2] * 1.7)))
BL = Limb([(0, 22.6, -9.6), (0, 21.6, -5.4), (0, 18.6, .6), (0, 15.8, 7.6), (0, 13.6, 14.6), (0, 14.2, 21.0), (0, 18.4, 27.4), (0, 21.6, 30.6)], [2.4, 3.1, 4.0, 3.2, 2.3, 1.6, .9, .2], (1, 0, 0), 1.18, 12)
for sg, a, b in (('neck', 0, .22), ('body', .19, .44), ('hind', .42, .64), ('tail', .62, .82), ('tip', .8, 1)): w.add(sg, skin(BL, a, b, 6, seak(), 14, 60))
for sg, a, b, n in (('neck', .04, .22, 5), ('body', .22, .44, 6), ('hind', .45, .64, 5)): # plates of silver over its belly
    F = [[], []]
    for i in range(n):
        u0, u1 = a + (b - a) * i / n, a + (b - a) * (i + 1.14) / n
        for j in range(5):
            A = [math.radians(128 + 104 * (j + q) / 5) for q in (0, 1)]; W = lambda u, a_, k: BL.pos(u) + (BL.frame(u)[1] * math.cos(a_) * BL.flat ** 0 + BL.frame(u)[2] * math.sin(a_) * BL.flat) * BL.r(u) * k; nr = W(u0, (A[0] + A[1]) / 2, 1) - BL.pos(u0); F[0].append(facing([W(u0, A[0], 1.03), W(u0, A[1], 1.03), W(u1, A[1], 1.1), W(u1, A[0], 1.1)], nr)); F[1].append(facing([W(u1, A[0], 1.1), W(u1, A[1], 1.1), W(u1, A[1], .98), W(u1, A[0], .98)], BL.frame(u1)[0]))
    w.add(sg, _shape(F[0], _t('#b8d0e0', '#f4fcfe', .22))); w.add(sg, _shape(F[1], _t('#345c98', '#6c9cd0')))
def sail(sg, L, u0, u1, n, h, lean=.8): # a torn sail down its back
    P = [L.pos(u0 + (u1 - u0) * i / n) + L.frame(u0 + (u1 - u0) * i / n)[1] * L.r(u0 + (u1 - u0) * i / n) * .85 for i in range(n + 1)]; T_ = [p + (L.frame(u0 + (u1 - u0) * i / n)[1] + L.frame(u0 + (u1 - u0) * i / n)[0] * lean) * h(i / n) * (1 if i % 2 == 0 else .55) for i, p in enumerate(P)]; F = []
    for i in range(n): F += [facing([v + Vector((.05 * s, 0, 0)) for v in (P[i], P[i + 1], T_[i + 1], T_[i])], (s, 0, 0)) for s in (1, -1)]
    w.add(sg, _shape(F, lambda p, n_: mix(_t('#1c3c9c', '#3c74d4')(p, n_), rgb('#7cc4f0'), smooth(0, 1, math.sin(p[1] * 2.2 + p[2] * 1.3) * .5 + .3)))); [w.add(sg, tube([p, t], [.26, .05], NV, 5, 2, 1, (1, 0, 0))) for i, (p, t) in enumerate(zip(P, T_)) if i % 2 == 0]
sail('neck', BL, .03, .2, 4, lambda x: 2.4 + 2 * x); sail('body', BL, .22, .42, 6, lambda x: 4.6); sail('hind', BL, .45, .62, 6, lambda x: 4.4 - x); sail('tail', BL, .66, .8, 4, lambda x: 3.2 - x)
for sg, a, b in (('neck', .04, .2), ('body', .22, .42), ('hind', .45, .62), ('tail', .65, .8)): # a line of light along each flank
    both2(w, sg, tube([BL.pos(u) + (BL.frame(u)[2] * math.cos(.18) + BL.frame(u)[1] * math.sin(.18)) * BL.r(u) * 1.18 * (.99 + .02 * (i % 2)) for i, u in enumerate([a + (b - a) * k / 6 for k in range(7)])], [.06, .22, .24, .22, .06], EL, 4, 8), 'g')
def fan_(sg, C, m, fingers, r=1.0, g=.34, bend=(-3.2, 1.4), arcs=None):
    """Fingers round C in m's x/y plane: [(degrees, length)...]; they hook forwards. Their ends glow, and between two of them hangs a flash."""
    C = Vector(C); E = []
    for i, (a, L) in enumerate(fingers):
        a = math.radians(a); d = m @ Vector((math.cos(a), math.sin(a), 0)); f = m @ Vector((0, 0, 1)); P = [C + d * .5, C + d * L * .3 - f * bend[1] * -.35, C + d * L * .68 + f * bend[1] * .3, C + d * L + f * bend[0] * .55, C + d * L * 1.04 + f * bend[0] * 1.2]; R_ = [.62 * r, .86 * r, .74 * r, .42 * r, .05]
        c = lambda p, n, C=C, L=L: mix(mix(_t('#8cb0cc', '#e8f4f8')(p, n), _t('#143484', '#3c78dc')(p, n), smooth(.12, .34, (Vector(p) - C).length / L)), _t('#1c7cc8', '#6cccf8')(p, n), smooth(.6, .86, (Vector(p) - C).length / L)); FL = Limb(P, R_, tuple(m @ Vector((0, 0, 1)))); w.add2(sg, tube([FL.pos(u) for u in (0, .15, .3, .45, .6, 1 - g * .8)], [FL.r(u) for u in (0, .15, .3, .45, .6, 1 - g * .8)], c, 7, 8, .8, tuple(m @ Vector((0, 0, 1))), 50))
        w.add2(sg, tube([FL.pos(u) for u in (1 - g, 1 - g * .7, 1 - g * .3, 1)], [FL.r(1 - g) * 1.04, FL.r(1 - g * .7) * 1.16, FL.r(1 - g * .3) * 1.16, .03], EL, 6, 6, .84, tuple(m @ Vector((0, 0, 1)))), 'g'); E.append(FL.pos(.93))
    for i, j in arcs or (): p, q = E[i], E[j]; w.add2(sg, zig(p, q - p, (q - p).length, .62, 6, i + 3, tuple(m @ Vector((0, .1, -1))), ELL), 'g')
AL = [(2.0, 20.0, -2.6), (5.2, 21.6, -3.6), (8.6, 21.4, -5.4)]; w.add2('armA', blob([tube(AL, [2.3, 1.7, 1.6], seak(.1), 10, 7), ball((9.0, 21.4, -5.6), (2.1, 2.3, 1.7), seak(.1))], .34, 300, 2)); MA = rot(-8, -14, 0)
fan_('fanA', (9.0, 21.6, -5.6), MA, [(122, 9.6), (99, 11.6), (76, 12.8), (54, 13.4), (33, 13.0), (13, 12.0)], 1.12, .34, (-4.0, 1.4), ((0, 1), (2, 3), (4, 5))); fan_('lowA', (9.0, 21.0, -5.6), MA, [(-8, 11.0), (-30, 10.0), (-53, 8.8), (-77, 7.4), (-102, 6.0)], 1.0, .34, (-3.6, 1.2), ((1, 2),))
w.add2('armB', blob([tube([(1.6, 15.6, 8.6), (4.4, 16.4, 9.0), (6.6, 16.2, 8.6)], [1.8, 1.3, 1.2], seak(.1), 9, 6), ball((6.8, 16.2, 8.6), (1.5, 1.6, 1.3), seak(.1))], .32, 200, 2)); fan_('armB', (6.9, 16.2, 8.4), rot(10, -24, 0), [(104, 7.0), (70, 8.6), (38, 9.2), (6, 8.6), (-28, 7.4), (-64, 6.0)], .92, .34, (-2.6, 1.0))
w.add2('armC', tube([(.9, 13.6, 18.2), (2.4, 14.0, 18.6), (3.6, 14.0, 18.6)], [1.1, .9, .8], seak(.1), 8, 4)); fan_('armC', (3.7, 14.0, 18.6), rot(16, -34, 0), [(92, 4.6), (52, 5.8), (12, 6.0), (-28, 5.0)], .7, .36, (-1.6, .6))
# the head: a wedge with lightning behind its teeth
HM, HA, HS = rot(-16, 0, 0), Vector((0, 23.2, -9.8)), 1.36; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(w, 'head', at_h(sh), mt); X = lambda sh, mt='m': w.add('head', at_h(sh), mt)
X(carved([[(0, .5, -6.0), (.7, .4, -5.8), (1.1, -.1, -5.6), (.8, -.6, -5.4), (0, -.5, -5.2)], [(0, 1.0, -4.8), (1.4, .8, -4.5), (2.1, 0, -4.3), (1.7, -.8, -4.1), (0, -.5, -4.1)], [(0, 1.5, -3.0), (1.5, 1.4, -2.8), (2.5, .3, -2.6), (2.2, -.9, -2.4), (0, -.5, -2.4)], [(0, 2.3, -1.2), (1.6, 2.1, -1.0), (3.2, .5, -.7), (2.7, -1.0, -.4), (0, -.7, -.6)], [(0, 2.3, 1.0), (1.4, 2.0, 1.2), (2.6, .4, 1.5), (2.2, -1.2, 1.5), (0, -1.2, 1.4)]], [NV, NVL, SLV, _t('#141c4c', '#34489c')], lambda i, j: 3 if j == 3 else 2 if j == 2 else 1 if j == 0 else 0, 26))
JM = rot(-24, 0, 0); at_j = lambda sh: at_h(moved(sh, JM, (0, 0, 0), 1, (0, -.8, .6))); w.add('jaw', at_j(carved([[(0, -.7, -5.4), (.7, -.6, -5.2), (.6, -1.1, -5.0), (0, -1.3, -4.9)], [(0, -.8, -4.0), (1.5, -.6, -3.7), (1.3, -1.4, -3.5), (0, -1.7, -3.4)], [(0, -.8, -1.6), (2.2, -.5, -1.3), (1.9, -1.6, -1.1), (0, -2.0, -1.0)], [(0, -.8, .6), (2.1, -.6, .8), (1.7, -1.7, .8), (0, -2.0, .8)]], [SLV, _t('#141c4c', '#34489c')], lambda i, j: 1 if j == 0 else 0, 28)))
w.add('jaw', at_j(ball((0, -.75, -2.6), (1.1, .4, 2.0), EL, None, 1)), 'g'); X(ball((0, -.9, -1.6), (1.4, .7, 1.2), EL, None, 1), 'g'); TT = _t('#9cb4c4', '#fafeff')
for x, z, L in ((.4, -5.7, 1.2), (.95, -5.1, 1.9), (1.5, -4.3, 1.1), (1.85, -3.4, 1.6), (2.15, -2.4, 1.0)): H(claw((x, -.5, z), (.08, -1, -.1), L, .22, TT, 0))
for x, z, L in ((.45, -5.0, 1.6), (1.0, -4.2, 1.0), (1.35, -3.3, 1.4), (1.7, -2.3, .9)): both2(w, 'jaw', at_j(claw((x, -.75, z), (.1, 1, -.1), L, .2, TT, 0)))
for s_, mt in glare((2.0, 1.02, -3.15), rot(0, -46, 0) @ rot(0, 0, 22), .92, ELL): H(s_, mt)
H(tube([(.7, 1.1, -4.6), (1.8, 1.9, -3.4), (2.8, 2.4, -1.6), (3.4, 3.6, .6)], [.16, .5, .46, .04], NVL, 6, 8, .8, (0, 1, 0), 26)); H(rune(1, lambda x, y: (1.0 + x * .8, 1.86 + .2 * abs(x), -2.0 + y), .7, .16, .1, EL, (.3, 1, -.3)), 'g')
for sg, q in (('hornR', 1), ('hornL', -1)): # two long feelers, swept back
    P = [(q * 1.6, 25.6, -10.2), (q * 3.6, 29.6, -9.4), (q * 4.0, 33.2, -5.6), (q * 6.6, 35.2, -1.0)]; w.add(sg, tube(P, [.95, .8, .55, .05], lambda p, n: mix(NVL(p, n), rgb('#7cd0f8'), smooth(29, 34, p[1])), 7, 10, 1, V3, 40)); L_ = Limb(P, [.95, .8, .55, .05], V3); [w.add(sg, ring(L_.r(u) * 1.16, .13, EL, tuple(L_.pos(u)), turn_to(L_.frame(u)[0]), 8, 3), 'g') for u in (.24, .36, .48, .6)]
both2(w, 'head', locks([(HA + Vector((2.6, y, 1.4)), (1, .1 + y * .3, .75), (0, 1, -.4), L, 1.5, .1, i % 2, .3) for i, (y, L) in enumerate(((1.6, 5.0), (.3, 5.8), (-1.0, 5.0), (-2.1, 3.6)))], [P3('#143484', '#3c78dc', '#8cdcff'), P3('#0c2468', '#2c5cb4', '#5cb4f0')]))
# it took the power line with it: a pylon still hangs from its tail
def pylon(at, m, h, r=.09, col=STL):
    at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); lv = [(0, 1.5), (.34, .86), (.66, .42), (1, .3)]; o = []
    for (a, ra), (b, rb) in zip(lv, lv[1:]):
        for i in range(4): c0, c1 = [(math.cos((i + q) / 4 * math.tau + .785), math.sin((i + q) / 4 * math.tau + .785)) for q in (0, 1)]; o += [tube([W(c0[0] * ra, h * a, c0[1] * ra), W(c0[0] * rb, h * b, c0[1] * rb)], [r, r], col, 3, 1), tube([W(c0[0] * ra, h * a, c0[1] * ra), W(c1[0] * rb, h * b, c1[1] * rb)], [r * .6, r * .6], col, 3, 1)]
    for y, x in ((.68, 2.0), (.82, 2.5), (.96, 1.7)): o += [tube([W(-x, h * y, 0), W(0, h * (y + .05), 0), W(x, h * y, 0)], [r, r * 1.4, r], col, 3, 2)] + [ball(tuple(W(q * x, h * y - .25, 0)), .2, _t('#8c5c3c', '#d8a47c'), None, 1) for q in (1, -1)]
    return o
adds(w, 'mast', pylon((0, 9.6, 31.4), rot(6, 24, 8), 7.0)); w.add('mast', tube([(0, 21.2, 30.4), (.2, 18.6, 30.6), (-.2, 16.4, 31.2)], [.1, .1, .1], STLD, 4, 4)); w.add('mast', tube([(0, 20.4, 30.0), (.9, 18.0, 30.0), (1.5, 15.4, 30.4)], [.1, .1, .1], STLD, 4, 4)); w.add('mast', tube([(-1.4, 15.4, 32.2), (-2.4, 11.0, 34.0), (-2.0, 6.0, 35.0), (-3.6, 3.0, 37.0)], [.1] * 4, STLD, 4, 7)); w.add('mast', zig((-3.6, 3.0, 37.0), (.2, -1, .2), 2.4, .5, 3, 5, (0, 0, -1), ELL), 'g')
out['Stormweaver'] = w

# ------------------------------------------------------------------ Cindercrag: a volcano that would not stay where it was put. Six limbs of basalt, and a crater where others have a head
c = Asset('Cindercrag').seg('hips', (0, 13, 7)).seg('chest', (0, 15, 2), 'hips').seg('face', (0, 20, -7), 'chest').seg('jaw', (0, 16.6, -6.6), 'face').seg('fire', (0, 26, 0), 'chest').seg('cinder', (0, 33, 0), 'chest')
BS = [_t('#2c2228', '#7c6864'), _t('#3c3034', '#947c74'), _t('#201a22', '#5c4c50'), _t('#6c5c58', '#c0aca0')]; MAG, MAGD = _t('#982404', '#f0540c'), _t('#4c1008', '#a83010'); LAVA, LAVL = '#e04806', '#f88c14'; q_ = random.Random(5)
def bundle(sg, p0, p1, r, n, spread, over=(0, 0), two=True, seed=1, rings=1, hot=True, up=(0, 0, 1)):
    """A limb of columns packed round one in the middle, each a little longer or shorter than the next; glowing rock shows between them."""
    q = random.Random(seed); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; m = turn_to(d, up); C = [(0, 0)] + [(math.cos(i / n * math.tau + .3) * spread, math.sin(i / n * math.tau + .3) * spread) for i in range(n)]; H_ = []
    for x, z in C: a, b = q.uniform(0, 1) * over[0], q.uniform(0, 1) * over[1]; H_.append((p0 + m @ Vector((x, -a, z)), d, L + a + b, r * q.uniform(.9, 1.08), q.uniform(-.2, .2), q.randrange(3)))
    f = c.add2 if two else c.add; f(sg, hexes(H_, BS)); f(sg, hexes([(p + dd.normalized() * .05, -dd, .1, rr, tw, 0) for p, dd, l_, rr, tw, k in H_], [BS[2], BS[3]]))
    if hot: f(sg, tube([p0 + d * .04, p1 - d * .04], [spread * .95] * 2, MAG, 8, 1, 1, up))
# the trunk: what is molten sits inside, what has cooled stands round it
c.add('hips', blob([ball((0, 13.0, 7.6), (5.4, 4.6, 6.4), MAG), ball((0, 14.0, 3.0), (5.6, 5.0, 4.0), MAG)], .8, 260, 2)); c.add('chest', blob([ball((0, 18.6, 0), (7.6, 7.2, 5.6), MAG), ball((5.6, 21.6, 0), (4.4, 4.6, 4.4), MAG), ball((-5.6, 21.6, 0), (4.4, 4.6, 4.4), MAG)], .8, 340, 2))
H_ = []; GX = 2.42
def clad(sg, fn, X, Z, way=(0, 1, 0), sx=GX, sz=2.1): # columns on a honeycomb grid; fn(x, z) = (foot, height) or None
    A = []
    for i in range(-X, X + 1):
        for j in range(-Z, Z + 1):
            x, z = (i + .5 * (j % 2)) * sx, j * sz; h = fn(x, z)
            if h: A.append(((x, h[0], h[2] if len(h) > 2 else z), way(x, z) if callable(way) else way, h[1] - h[0], 1.36, math.pi / 6 + q_.uniform(-.06, .06), q_.randrange(3)))
    c.add(sg, hexes(A, BS)); return A
def pipes(x, z): # two organs of stone on its shoulders, and between them the way down into the fire
    a = abs(x); y = 24.6 + 12.6 * math.exp(-((a - 9.6) / 3.6) ** 2) * math.exp(-((z - 1.4) / 5.2) ** 2) + q_.uniform(-1.2, 1.2) - (a > 13) * 3
    if a > 14.6 or abs(z - .6) > 7.4 - max(0, a - 10) * .5: return None
    if a < 3.7 and -2.4 < z < 4.2: return None
    return (16.0 + max(0, a - 8) * .8, y)
clad('chest', pipes, 6, 4, lambda x, z: (x * .016, 1, z * .012))
clad('hips', lambda x, z: None if abs(x) > 7.2 - abs(z - 1) * .3 or z > 9 or z < -5 else (9.6 + abs(x) * .22, 17.4 + 2.6 * math.cos(x * .24) - .28 * max(0, z) + q_.uniform(-1, 1), z + 6.5), 3, 4)
A = [] # a skirt of hanging columns down its belly
for i in range(7): x = (i - 3) * 2.3; A.append(((x, 17.0 - abs(x) * .1, -4.6 + abs(x) * .22), (x * .012, -1, .12), 6.0 + 1.2 * math.cos(x * .9) + q_.uniform(-.8, .8), 1.32, .52, i % 3))
for i in range(6): x = (i - 2.5) * 2.4; A.append(((x, 13.0, -2.4), (0, -1, .1), 4.4 + q_.uniform(-.6, .8), 1.3, .52, 2))
c.add('chest', hexes(A, BS))
# the crater: a lake that boils over, and what it throws up
c.add('fire', lathe([(.02, 26.6), (3.4, 26.4), (4.6, 25.6), (4.4, 23.0), (.02, 23.0)], LAVA, 10, (0, 0, 1.0), None, 30), 'g'); c.add('fire', lathe([(.02, 26.9), (1.8, 26.75), (2.2, 26.4), (.02, 26.4)], LAVL, 9, (.3, 0, .6), None, 30), 'g')
c.add('fire', blaze((0, 25.8, 1.0), 13.5, 3.4, 13, (LAVA, LAVL, '#a82004'), (0, 0, 1.4), 4), 'g'); c.add('fire', locks([((math.cos(a) * 2.6, 26, 1 + math.sin(a) * 2.6), (math.cos(a) * .4, 1, math.sin(a) * .4 + .1), (math.cos(a), 0, math.sin(a)), 8.4 + 2.6 * (i % 3), 2.8, -.18, i % 2, .5) for i, a in enumerate([k / 9 * math.tau for k in range(9)])], [P3('#6c1408', '#c83c0c', '#4c1c1c'), P3('#8c2008', '#e8641c', '#5c2018')]))
for i, (x, y, z, k) in enumerate(((-2.4, 33.0, 1, 1.5), (2.2, 35.4, 2, 1.8), (-.6, 38.2, .4, 1.3), (5.2, 40.0, 1.2, 1.1), (-5.0, 41.2, 2.2, 1.0), (.8, 43.4, 1.0, .75))): c.add('cinder', rock((x, y, z), (k * 1.5, k * 1.3, k * 1.4), MAG if i % 2 else BS[1], i + 3, 10)); c.add('cinder', rock((x + .1, y - k * .35, z - .1), (k * 1.3, k * .8, k * 1.2), LAVL, i + 9, 8), 'g')
for P, r_ in (([(-2.4, 26.4, -2.4), (-3.0, 25.4, -6.8), (-3.4, 22.6, -8.2), (-6.8, 18.6, -8.6), (-7.2, 14.0, -7.4)], .9), ([(2.6, 26.4, -2.4), (2.6, 25.4, -6.8), (3.6, 22.8, -8.0), (7.0, 17.8, -8.2), (6.4, 12.4, -6.8), (6.9, 10.2, -6.0)], 1.05)): c.add('chest', tube(P, [r_, r_ * 1.1, r_, r_ * .9, .1], LAVA, 6, 14, .6, V3, 50), 'g')
# the face: a cliff with a mouth in it
SK, SKD = _t('#3c3034', '#8c7870'), _t('#201a22', '#5c4c50'); X = lambda sh, mt='m': c.add('face', sh, mt); H = lambda sh, mt='m': both2(c, 'face', sh, mt)
X(carved([[(0, 23.8, -9.4), (3.0, 23.6, -8.8), (5.2, 22.6, -7.2), (5.8, 20.6, -5.0)], [(0, 22.4, -10.8), (2.8, 22.2, -10.4), (5.6, 21.2, -8.4), (6.4, 19.6, -5.4)], [(0, 20.8, -10.0), (2.4, 20.4, -9.4), (5.2, 19.8, -7.8), (6.2, 18.8, -5.4)], [(0, 19.8, -11.6), (1.7, 19.4, -11.0), (5.0, 18.4, -9.0), (6.4, 17.6, -6.0)], [(0, 18.0, -11.4), (2.4, 17.8, -11.0), (5.2, 17.0, -9.0), (6.2, 16.6, -6.0)], [(0, 17.6, -7.0), (2.4, 17.4, -6.8), (5.0, 16.8, -5.8), (6.0, 16.6, -4.6)]], [SK, SKD, BS[1]], lambda i, j: 1 if i in (1, 4) else 2 if i == 2 else 0, 22))
for i, x in enumerate((1.0, 3.0, 5.0, 6.9)): y = 22.0 + .42 * x + (i % 2) * .4; c.add('face', hexes([((sg * x, y, -6.2 + .28 * x), (sg * .10 * i, -.10, -1), 6.6 - .72 * i, 1.24, .5, (i + (sg > 0)) % 3) for sg in (1, -1)], BS)) # a brow of columns, lying on their side
for s_, mt in glare((3.0, 20.35, -10.0), rot(0, -22, 0) @ rot(0, 0, 16), 1.7, LAVL, False): H(s_, mt)
X(hexes([((0, 21.4, -8.6), (0, -.5, -1), 4.2, 1.1, 0, 1)], BS)); JC = _t('#5c0c04', '#c02c08')
c.add('jaw', carved([[(0, 14.6, -12.6), (2.4, 14.7, -12.0), (2.8, 12.6, -11.4), (0, 12.2, -11.8)], [(0, 14.2, -10.6), (4.8, 15.0, -9.8), (5.0, 12.0, -9.2), (0, 11.2, -9.6)], [(0, 14.4, -7.4), (6.4, 16.2, -6.6), (6.2, 12.8, -5.8), (0, 11.4, -6.0)], [(0, 14.6, -4.4), (6.0, 16.6, -4.0), (5.6, 13.6, -3.4), (0, 12.2, -3.4)]], [SK, JC, SKD], lambda i, j: 1 if j == 0 else 2 if j == 2 else 0, 22)); X(ball((0, 15.6, -7.2), (5.0, 2.4, 2.4), LAVA, None, 2), 'g'); c.add('jaw', lathe([(.02, .5), (2.8, .3), (3.4, -.4), (.02, -.4)], LAVL, 9, (0, 14.6, -8.4), Matrix.Diagonal((1.25, 1, .9)), 30), 'g')
TB = [BS[1], BS[3], BS[0], _t('#8c7468', '#e0ccb8')]
c.add('jaw', hexes([((sg * x, 13.6 + .12 * x, z), (sg * .08, 1, -.1), L, (.7, 1.0, .8)[i], .5, i % 2) for i, (x, z, L) in enumerate(((1.0, -11.9, 1.8), (3.3, -11.0, 4.4), (5.2, -8.8, 2.4))) for sg in (1, -1)], TB)); X(hexes([((sg * x, 18.6, z), (sg * .06, -1, -.06), L, (.7, .92, .7, .84)[i], .5, i % 2) for i, (x, z, L) in enumerate(((0, -11.2, 1.3), (2.1, -11.0, 3.8), (3.8, -10.0, 1.3), (5.2, -8.4, 3.2))) for sg in ((1, -1) if x else (1,))], TB))
# arms: the two in front would be enough to move a harbour
sh_, el, fs = Vector((12.0, 23.4, -.6)), Vector((18.0, 15.4, 2.4)), Vector((16.4, 4.4, -7.0)); c.seg2('legA', tuple(sh_)).seg2('shinA', tuple(el), 'legA')
bundle('legA', sh_ + Vector((-1.6, .8, 0)), el, 1.5, 5, 2.3, (0, 2.2), seed=3); c.add2('legA', ball(tuple(el), 2.7, MAG, None, 2)); bundle('shinA', el + (el - fs).normalized() * .6, fs, 1.62, 6, 2.7, (4.6, .8), seed=8)
c.add2('shinA', rock((fs.x, 3.5, fs.z - .8), (8.6, 6.6, 7.2), BS[0], 5, 22)); FT = [_t('#4c3c3c', '#a08c80'), _t('#382c30', '#80706a'), _t('#4c3c3c', '#a08c80'), BS[3]]; c.add2('shinA', hexes([((fs.x + dx, 3.7 - abs(dx) * .12 + (i % 2) * .3, fs.z - 2.4), (dx * .05, -.16, -1), 4.0 - abs(dx - .4) * .22, 1.26, .5, i % 2) for i, dx in enumerate((-3.3, -1.1, 1.1, 3.3))], FT)); c.add2('shinA', hexes([((fs.x + dx, 1.3, fs.z - 2.0), (dx * .04, -.02, -1), 3.4, 1.2, .5, 2) for dx in (-3.1, -1.05, 1.05, 3.1)], BS)); c.add2('shinA', _shape([facing([(fs.x + x0, 5.5, fs.z - 3.4), (fs.x + x1, 5.5, fs.z - 3.4), (fs.x + x1, 2.4, fs.z - 5.6), (fs.x + x0, 2.4, fs.z - 5.6)], (0, .3, -1)) for x0, x1 in ((-2.4, -2.05), (-.16, .16), (2.05, 2.4))], LAVA), 'g')
for nm, h, kn, an, sd in (('B', (6.4, 13.6, 1.4), (9.4, 8.4, -2.0), (8.8, 0, 1.6), 11), ('C', (5.6, 13.0, 11.4), (8.4, 8.0, 8.4), (7.8, 0, 13.0), 14)):
    h, kn, an = Vector(h), Vector(kn), Vector(an); c.seg2('leg' + nm, tuple(h)).seg2('shin' + nm, tuple(kn), 'leg' + nm); bundle('leg' + nm, h + Vector((-.8, .4, 0)), kn, 1.42, 4, 1.9, (0, 1.2), seed=sd); c.add2('leg' + nm, ball(tuple(kn), 2.1, MAG, None, 2)); bundle('shin' + nm, kn + Vector((0, .6, 0)), an + Vector((0, 1.7, 0)), 1.42, 5, 2.0, (2.0, 0), seed=sd + 1); c.add2('shin' + nm, lathe([(.02, 0), (3.6, 0), (3.5, 1.0), (2.9, 1.7), (.02, 1.7)], BS[0], 6, (an.x, 0, an.z - .4), None, 20))
def crack(sg, p, d, L, w_, sd, n=6): # light in the joint between two columns
    q = random.Random(sd); p, d = Vector(p), Vector(d).normalized(); P = [p + d * L * k / n + Vector((q.uniform(-.14, .14), 0, 0)) for k in range(n + 1)]; R_ = [.05] + [w_ * q.uniform(.6, 1.2) for _ in range(n - 1)] + [.05]; both2(c, sg, tube(P, R_, LAVA, 5, 8, 1, V3, 50), 'g') if sg == 'chest' else c.add2(sg, tube(P, R_, LAVA, 5, 8, 1, V3, 50), 'g')
for sg, p, d, L, w_ in (('chest', (8.5, 20, -6.9), (.02, 1, .06), 12, .36), ('chest', (11.0, 19, -6.2), (.03, 1, .1), 10, .42), ('chest', (6.2, 22, -7.4), (.01, 1, .1), 7, .3), ('chest', (13.4, 20, -4.0), (.04, 1, .05), 9, .34)): crack(sg, p, d, L, w_, int(L))
for sg, a, b, off in (('shinA', fs, el, (1.5, 1.6, -2.0)), ('shinA', fs, el, (-1.5, 1.6, -2.0)), ('shinA', fs, el, (2.8, .4, -.2)), ('legA', el, sh_, (-.6, .2, -2.3)), ('legA', el, sh_, (1.2, 1.2, -2.0))): d = Vector(b) - Vector(a); crack(sg, Vector(a) + Vector(off) + d * .16, d, d.length * .74, .34, int(10 * abs(off[0])))
# the radio mast that used to stand on its summit
MM, MP = rot(4, 20, -14), Vector((11.4, 34.6, 3.0)); W = lambda x, y, z: MP + MM @ Vector((x, y, z)); MH = 11.0
for i in range(3): a, b = i / 3 * math.tau, (i + 1) / 3 * math.tau; e = lambda t, u: W(math.cos(t) * .95 * (1 - .8 * u), MH * u, math.sin(t) * .95 * (1 - .8 * u)); c.add('chest', tube([e(a, 0), e(a, 1)], [.13, .1], RED_, 4, 1)); [c.add('chest', tube([e(a if k % 2 else b, k / 5), e(b if k % 2 else a, (k + 1) / 5)], [.07, .07], WHT, 3, 1)) for k in range(5)]
c.add('chest', ball(tuple(W(0, MH + .3, 0)), .5, '#e02818', None, 1), 'g'); c.add('chest', faced(tuple(W(.1, MH * .62, -.8)), 1.0, WHT, MM @ rot(-10, 20, 0), 8, .3))
c.segs['jaw']['mats'] = {m_: [moved(x, None, (0, -1.7, -.2)) for x in L_] for m_, L_ in c.segs['jaw']['mats'].items()}
out['Cindercrag'] = c

SIZES = dict(Stormweaver=36, Cindercrag=36, Harbinger=68)
bossf = pathlib.Path(__file__).parent / 'creatures_kaiju_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_kaiju_boss.py', 'exec'))
if 'try' in sys.argv: show(sys.argv[sys.argv.index('try') + 1:], out, SIZES); sys.exit()
finish(out, SIZES, sys.argv, BG)
