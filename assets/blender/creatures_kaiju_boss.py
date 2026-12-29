# ------------------------------------------------------------------ Harbinger (boss): the harbour thought the yellow light under the clouds was the evening. It was his throat
K = Asset('Harbinger').seg('ground', (0, 0, 6)).seg('body', (0, 6, 8)).seg('chest', (0, 22, 6), 'body').seg('head', (0, 45, 2), 'chest').seg('jaw', (0, 41, -1), 'head').seg('crown', (0, 60, -4), 'head').seg('sac', (0, 33, -4), 'chest').seg('bridge', (0, 35, -4), 'chest').seg('tail', (0, 4, 30))
K.seg2('arm', (22, 34, 5), 'chest').seg2('fore', (35.5, 21, 8), 'arm').seg2('hand', (33.5, 13.5, -9.5), 'fore').seg2('pad', (15, 38, 5), 'chest')
PAL, PALL, PALD = _t('#7c8884', '#e6e2d0'), _t('#a4aca4', '#fbf6e4'), _t('#4c5c60', '#a8b0a8'); PET, PETL, PETD = _t('#0c3038', '#3c848c'), _t('#184850', '#64acac'), _t('#081c24', '#24545c'); GLD, GLDL, GLDD = '#f09c10', '#ffcc48', '#c8640c'
HRNB = lambda a, L: (lambda p, n: mix(_t('#7c4408', '#eca83c')(p, n), _t('#2c1c14', '#74543c')(p, n), smooth(.45, 1, (Vector(p) - Vector(a)).length / L))) # bronze horn, black at the tips
A1 = lambda sg, *t, mt='m': [K.add(sg, s, mt) for x in t for s in (x if isinstance(x, (list, tuple)) else [x])]; A2 = lambda sg, *t, mt='m': [K.add2(sg, s, mt) for x in t for s in (x if isinstance(x, (list, tuple)) else [x])]; B2 = lambda sg, *t, mt='m': [both2(K, sg, s, mt) for x in t for s in (x if isinstance(x, (list, tuple)) else [x])]
qk = random.Random(11)
def hide(p, n): # pale in front like something that has never seen the sun, sea-green on its back
    v = noise.noise(Vector((p[0] * .16, p[1] * .16, p[2] * .16))); return mix(PAL(p, n), PET(p, n), smooth(-.15, .35, n[2] + .5 * n[1] + .5 * v - .12))
bd = blob([ball((0, 28, 7), (18.5, 11, 11), hide), ball((0, 13, 9), (18.5, 12, 13), hide), ball((19, 33.5, 5.5), (9, 8.5, 9), hide), ball((-19, 33.5, 5.5), (9, 8.5, 9), hide), ball((0, 40, 6), (11, 9, 8), hide)], 1.2, 900, 3, 1.5, 14); A1('body', bd)
SCA = [P3('#0c3038', '#2c6c74', '#6cb0ac'), P3('#143c44', '#3c848c', '#9cd0c4'), P3('#4c6c70', '#9cb4ac', '#e4e8d4')]; SCT_ = lambda p, q: (0 if q < .55 else 1) if p.z > 4 + abs(p.x) * .12 else 2 if q > .3 else 1
A1('body', pelt(bd, 190, 2.9, lambda p: (p.x * .02, -1, .1), lambda p: 5.4, SCT_, SCA, 6, lambda p, n: n.z > -.35 and p.y > 6, .2, -.05, .72, .2))
# ---- the pleats of a whale, from his chin down into the water, and between them the light
RX = lambda y: lerp_list([21.4, 20.4, 18.6, 16.8, 15.0, 12.0, 9.0], y / 38); RZ = lambda y: lerp_list([22.0, 21.6, 20.2, 18.6, 18.6, 20.0, 15.0], y / 38); PLP = lambda a, y, k=1.0: Vector((math.sin(math.radians(a)) * RX(y) * k, y, 7.5 - math.cos(math.radians(a)) * RZ(y) * k)); NP = 12
def pleat(sg, y0, y1, n, r_, glow):
    for i in range(NP + 1):
        a = -66 + 132 * i / NP; P = [PLP(a * (1 - .1 * (1 - k / n)), y0 + (y1 - y0) * k / n) for k in range(n + 1)]; m_ = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); A1(sg, tube(P, [r_ * (.62 + .38 * math.sin(math.pi * min(1, (k + 1) / (n + 1) * 1.02))) for k in range(n + 1)], PALL if i % 2 else PAL, 7, n * 2, .74, tuple(m_), 40))
    G_, D_ = [], []
    for i in range(NP):
        for k in range(n):
            a0, a1 = [(-66 + 132 * (i + q) / NP) for q in (0, 1)]; ya, yb = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n; f = facing([PLP(a0, ya, .985), PLP(a1, ya, .985), PLP(a1, yb, .985), PLP(a0, yb, .985)], (math.sin(math.radians(a0)), 0, -math.cos(math.radians(a0)))); (G_ if (ya + yb) / 2 > glow + 2.6 * abs(i - NP / 2 + .5) ** 1.15 else D_).append(f)
    if G_: A1(sg, _shape(G_, lambda p, n_: mix(rgb('#a83808'), rgb('#f8a81c'), smooth(glow - 1, glow + 17, p[1]))), mt='g')
    if D_: A1(sg, _shape(D_, _t('#5c200c', '#a84c18')))
pleat('body', 4, 22, 5, 1.42, 6); pleat('sac', 21, 36, 4, 1.3, 6)
# ---- the skull: the bow of a ship
HM, HA, HS = rot(-4, 0, 0), Vector((0, 47.0, -6.6)), 3.05; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(K, 'head', at_h(sh), mt); X = lambda sh, mt='m': K.add('head', at_h(sh), mt); SKD = _t('#101a20', '#34444c')
def row(y, *P, back): return [(x, y, z) for x, z in P] + [(P[-1][0] * .72, y, back), (0, y, back + .5)]
SKR = [row(6.1, (0, -.3), (1.0, 0), (2.0, .9), (2.2, 2.0), back=3.2), row(5.0, (0, -2.2), (.9, -1.7), (2.9, -.5), (3.3, 1.7), back=3.6), row(3.9, (0, -3.4), (.9, -2.9), (3.6, -1.6), (4.1, 1.4), back=3.6), row(3.0, (0, -3.9), (.9, -3.0), (2.9, -1.4), (4.0, 1.2), back=3.6), row(1.9, (0, -4.9), (1.0, -4.1), (3.0, -2.0), (4.2, 1.0), back=3.4), row(1.2, (0, -5.7), (1.4, -5.0), (4.0, -2.7), (4.7, .9), back=3.2), row(.1, (0, -6.8), (1.7, -6.1), (4.0, -3.5), (4.6, .7), back=3.0), row(-1.0, (0, -7.4), (1.6, -6.8), (3.7, -3.9), (4.2, .5), back=2.8)]
X(carved(SKR, [PAL, PALL, SKD, PETL, PET, _t('#6c2408', '#c8641c')], lambda i, j: 2 if i in (2, 3) and j in (0, 1) else 3 if j in (1, 2) and i < 2 else 4 if j > 2 or i < 2 else 1 if i == 4 else 0, 20, (3, 5)))
KEEL = [(0, 6.4, -.5), (0, 5.1, -2.5), (0, 3.5, -3.8), (0, 1.9, -5.0), (0, .3, -6.75), (0, -.7, -7.45), (0, -1.15, -7.2)]; X(tube(KEEL, [.1, .3, .4, .42, .44, .4, .05], HRNB((0, 7, 0), 16), 6, 18, .8, (1, 0, 0), 24)) # a keel from the brow to the lip
BRW = [P3('#0c3038', '#34787f', '#7cc4bc'), P3('#184850', '#4c9a9c', '#b4e0cc'), P3('#081c24', '#24545c', '#4c8c90')]
BM_ = rot(0, -33, 0) @ rot(-16, 0, 0)
for O_, at_, th_b, c_ in (([(-.35, -.35), (1.5, .15), (3.0, .9), (4.2, 1.8), (5.6, 3.9), (3.6, 2.7), (1.8, 1.7), (.1, 1.1)], (.42, 2.95, -4.75), 1.5, PETL), ([(-.3, 0), (1.7, .7), (3.0, 1.5), (4.0, 3.2), (2.3, 2.3), (.2, 1.3)], (.35, 3.95, -3.6), 1.1, PET), ([(-.2, 0), (1.2, .5), (2.4, 1.9), (1.2, 1.6), (0, 1.0)], (.3, 5.0, -2.45), .9, PETL)): H(plate(O_, th_b, c_, BM_, at_, .5, 18))
for P, r_ in (([(3.8, 1.3, -2.4), (4.9, 1.5, -1.4), (6.0, 2.4, .6), (6.4, 4.1, 2.8)], .72), ([(3.8, -.1, -2.6), (4.9, -.2, -1.5), (5.8, .3, .4), (6.3, 1.6, 2.2)], .6)): H(tube(P, [r_, r_ * .95, r_ * .66, .05], HRNB(P[0], 7.5), 6, 9, 1, V3, 26)) # horns along his cheeks
A1('head', locks([(Vector((math.cos(a) * 9.0, 52 + math.sin(a) * 10.0, 3.0 + i % 3)), (math.cos(a) * 1.05, math.sin(a) * .5 - .55, .34), (math.cos(a), math.sin(a), -.3), 21 - 5 * abs(math.sin(a)) + 3 * (i % 2), 4.2, .10, i % 3, .3) for i, a in enumerate([-.9 + (math.pi + 1.8) * k / 25 for k in range(26)])], [P3('#0c2c28', '#1c5c4c', '#3c8c5c'), P3('#143c34', '#2c7454', '#6cb06c'), P3('#081c20', '#143c3c', '#24605c')], 30, True)) # weed for a mane
for s_, mt in glare((2.25, 2.55, -3.05), rot(0, -26, 0) @ rot(0, 0, 24), 1.4, GLDL, True, 1.12): H(s_, mt)
H(plate([(-.5, -.12), (.1, -.3), (.6, .1), (.1, .2)], .3, INK, rot(0, -28, 0) @ rot(24, 0, 28), (.95, .55, -6.25)))
FNG = _t('#a0947c', '#fffae8')
for x, z, L, r_ in ((.75, -7.1, 1.8, .32), (1.5, -6.6, 3.3, .5), (2.2, -5.8, 1.7, .34), (2.8, -5.0, 2.6, .44), (3.4, -4.1, 1.5, .32), (3.8, -3.0, 2.1, .38), (4.0, -1.8, 1.3, .3)): H(claw((x, -.8, z), (.05, -1, -.08), L, r_, FNG, -.04, 6))
MTH = lambda p, n: mix(mix(rgb('#ffc83c'), rgb('#e08410'), smooth(2, 7, abs(p[0]))), rgb('#a83c08'), smooth(6, 12, abs(p[0]))) # what the city sees when he opens it
A1('head', grid([[(x, y, -6.5 + 5.5 * (abs(x) / 12.4) ** 2 - .3 * (y - 36) * .4) for x in (-13, -10, -6.6, -3.3, 0, 3.3, 6.6, 10, 13)] for y in (45, 40, 35, 30, 25)], MTH, 60, to=(0, 0, -1)), mt='g')
for k_, c_ in ((1.0, '#b84808'), (.7, '#d87410'), (.42, '#ffdc70')): A1('head', tube([(math.cos(a) * 9.6 * k_, 35.6 + math.sin(a) * 6.4 * k_, -7.3 + 4.6 * (math.cos(a) * k_ * .78) ** 2) for a in [i / 14 * math.tau for i in range(15)]], [.42 * k_ + .2] * 3, c_, 5, 22, 1, V3), mt='g')
A1('head', blob([tube([(0, 36, 7), (0, 45, 6), (0, 54, 4)], [10.5, 10.5, 8.0], hide, 12, 6)], 1.0, 220, 2, 1.0, 14))
# ---- the jaw is an anchor. When he opens his mouth, all of it drops
AP = [(0, 26.4, -23.0), (8.4, 27.4, -21.0), (17.0, 30.8, -17.0), (24.0, 37.4, -12.6), (28.2, 45.6, -9.6), (30.0, 53.0, -8.4)]; AR = [3.7, 3.6, 3.1, 2.5, 1.9, 1.2]; AL_ = Limb(AP, AR, V3); HB_ = lambda p, n: mix(_t('#7c4408', '#f0b04c')(p, n), _t('#3c2010', '#94602c')(p, n), .5 + .5 * math.sin(abs(p[0]) * 1.5 + p[1] * .4))
B2('jaw', tube(AP, AR, HB_, 9, 22, .82, V3, 30)); B2('jaw', [ring(AL_.r(u) * 1.04, .34, _t('#3c2410', '#94683c'), tuple(AL_.pos(u)), turn_to(AL_.frame(u)[0], V3) @ Matrix.Diagonal((1, 1, .84)), 12, 4) for u in (.36, .42, .48, .54, .60, .66)])
FM = turn_to(Vector((.16, 1, .08))) @ rot(0, -16, 0); B2('jaw', plate([(0, 12.0), (-3.0, 6.4), (-6.6, 1.2), (-2.5, 1.8), (-1.5, -3.2), (1.5, -3.2), (2.2, 1.6), (4.6, 2.4), (2.4, 6.6)], 2.6, HRNB((29.6, 47, -7.6), 15), FM, (29.2, 49.6, -8.6), .62, 18, (0, 3.0)))
A1('jaw', tube([(0, 29.6, -21.0), (0, 25.6, -25.6), (0, 20.6, -27.6), (0, 16.0, -26.4)], [3.2, 3.3, 2.2, .06], HRNB((0, 30, -20), 16), 7, 9, .8, (1, 0, 0), 26)) # the crown of the anchor: his chin
A1('jaw', carved([[(0, 29.2, -22.4), (4.2, 29.6, -21.2), (4.6, 27.0, -20.2), (0, 26.0, -20.6)], [(0, 28.6, -16.6), (9.0, 31.4, -15.4), (9.0, 26.6, -14.0), (0, 25.4, -14.2)], [(0, 29.6, -9.0), (11.4, 35.6, -7.6), (11.0, 29.0, -6.0), (0, 27.0, -6.2)], [(0, 31.6, -2.0), (11.4, 41.0, -1.0), (11.0, 33.2, .6), (0, 29.0, .6)]], [PAL, _t('#8c3408', '#e88424'), PALD], lambda i, j: 1 if j == 0 else 2 if j == 2 else 0, 20)); B2('jaw', grid([[(11.4, 32.0, -9.0), (12.2, 36.0, -5.0), (12.6, 42.0, -2.0)], [(11.4, 38, -5.4), (12.0, 42.0, -3.4), (12.4, 47.0, -1.0)]], _t('#4c1408', '#a8481c'), 40, to=(0, 0, -1)))
B2('jaw', barnacles([(AL_.pos(u) + (AL_.frame(u)[1] * math.cos(a) + AL_.frame(u)[2] * math.sin(a) * .82) * AL_.r(u), AL_.frame(u)[1] * math.cos(a) + AL_.frame(u)[2] * math.sin(a)) for u, a in ((.12, 3.6), (.16, 4.4), (.21, 3.9), (.31, 4.3), (.71, 3.6), (.74, 4.6), (.78, 4.0))], 1.15, 8))
for x, u, L, r_ in ((2.4, .06, 4.0, .95), (5.4, .155, 8.4, 1.4), (9.0, .25, 5.0, 1.05), (12.6, .335, 6.8, 1.2), (16.4, .43, 4.2, .95), (19, .52, 3.0, .8)): p = AL_.pos(u); B2('jaw', claw(tuple(p + Vector((0, AL_.r(u) * .6, .6))), (-.12, 1, .08), L, r_, FNG, -.04, 6))
# ---- the ring above his brow, closed by lightning
for sg, q in (('crown', 1), ('crown', -1)): CP = [(q * 3.0, 63.4, -3.4), (q * 8.0, 66.4, -4.8), (q * 9.8, 72.0, -5.0), (q * 7.4, 77.4, -5.0), (q * 2.0, 80.0, -5.0)]; CR_ = [2.3, 2.2, 1.8, 1.25, .06]; CL = Limb(CP, CR_, V3); A1(sg, tube(CP, CR_, HRNB((q * 2, 58, -6), 26), 8, 16, 1, V3, 32), [ring(CL.r(u) * 1.1, .24, _t('#3c2410', '#94683c'), tuple(CL.pos(u)), turn_to(CL.frame(u)[0]), 9, 4) for u in (.18, .27, .36, .45)])
A1('crown', zig((-3.2, 79.2, -5.4), (1, .02, 0), 6.4, 1.6, 6, 4, (0, 0, -1), GLDL), zig((-8.0, 69.4, -5.6), (.62, 1, 0), 9.6, 1.3, 7, 8, (0, 0, -1), GLDL), zig((8.2, 70.0, -5.6), (-.7, .75, 0), 8.6, 1.1, 6, 12, (0, 0, -1), GLDL), mt='g')
# ---- shoulders under plates like the hull of a wreck
for sh in lames((20.4, 35.0, 5.4), (11.2, 10.6, 11.4), (-74, 100), (74, -14), 4, (PET, PETL), BNC, 1.06, None, 8, .12): A2('pad', sh)
A2('pad', barnacles([(Vector((20.4 + math.cos(a) * math.cos(b) * 12.9, 35.0 + math.sin(b) * 12.2, 5.4 - math.sin(a) * math.cos(b) * 13.0)), Vector((math.cos(a) * math.cos(b), math.sin(b), -math.sin(a) * math.cos(b)))) for a, b in [(qk.uniform(-.9, 1.6), qk.uniform(.1, 1.1)) for _ in range(15)]], 1.25, 4))
KEL = [P3('#143c24', '#347c3c', '#84b84c'), P3('#0c2c24', '#246444', '#4c9850')]
A2('pad', locks([((20.4 + math.cos(a) * 12.4, 31.6 + qk.uniform(-1, 1), 5.4 - math.sin(a) * 12.4), (math.cos(a) * .12, -1, -math.sin(a) * .12), (math.cos(a), .2, -math.sin(a)), qk.uniform(6, 13), 1.7, .06, i % 2, .16) for i, a in enumerate([-1.0 + 2.9 * k / 11 for k in range(12)])], KEL, 40, True))
# ---- arms spread, claws open, the harbour running off them
sh_, el, wr = Vector((23, 34, 5)), Vector((35.5, 21, 8)), Vector((33.5, 13.5, -9.5)); A2('arm', blob([tube([sh_, sh_.lerp(el, .5) + Vector((.8, 1.2, .4)), el], [7.0, 5.8, 4.6], hide, 11, 7), ball(tuple(el), 4.9, hide)], .8, 260, 2, 1.2, 14))
A2('fore', blob([tube([el, el.lerp(wr, .4) + Vector((1.0, .8, 0)), wr], [4.6, 5.4, 3.5], hide, 11, 8)], .8, 240, 2, 1.2, 14)); [A2('fore', tube([el.lerp(wr, u) + Vector((3.6, 1.6, 0)), el.lerp(wr, u) + Vector((7.4 - 1.6 * u, 4.4, 2.8)), el.lerp(wr, u) + Vector((9.6 - 3 * u, 9.2 - 3 * u, 7.0))], [1.8, 1.3, .06], HRNB(tuple(el.lerp(wr, u) + Vector((3, 1, 0))), 13), 6, 6, .6, (0, 0, 1), 24)) for u in (.0, .3, .6)]
for sh in lames(tuple(el.lerp(wr, .42) + Vector((.6, .4, 0))), (5.8, 5.4, 8.4), (-60, 80), (70, -24), 3, (PET, PETL), BNC, 1.04, rot(-20, 0, 0), 6, .12): A2('fore', sh)
PM = Vector((33.0, 12.4, -13.0)); A2('hand', blob([ball(tuple(PM), (4.4, 2.9, 4.4), hide), ball(tuple(PM + Vector((0, 1.0, 3.4))), (3.6, 3.0, 3.0), hide)], .7, 220, 2, 1.0, 14)); FT = []; aa = blob([tube([sh_, sh_.lerp(el, .5) + Vector((.8, 1.2, .4)), el, el.lerp(wr, .5)], [7.0, 5.8, 4.8, 5.0], hide, 9, 8)], 1.0, 200, 1); A2('arm', pelt(aa, 46, 2.3, lambda p: (.6, -1, .2), lambda p: 4.2, SCT_, SCA, 8, lambda p, n: p.z > 1.5 and p.y > 22, .2, -.05, .72, .2))
for i, (sp, L, dy) in enumerate(((-1.35, .74, -.1), (-.62, 1.0, .25), (-.12, 1.12, .4), (.40, 1.05, .25), (.95, .84, 0))): d = Vector((math.sin(sp), 0, -math.cos(sp))); b0 = PM + d * 3.2 + UP * .2; p1 = b0 + d * 5.2 * L + UP * (2.4 + dy * 2); p2 = p1 + d * 4.4 * L - UP * 2.2; e_ = p2 + d * 3.4 * L - UP * 5.0; A2('hand', tube([b0, b0.lerp(p1, .5) + UP * .4, p1, p2], [1.9, 1.55, 1.6, 1.2], hide, 8, 8, 1, V3, 24), tube([p2 - (p2 - p1).normalized() * .5, p2.lerp(e_, .5) + d * 1.5, e_], [1.35, 1.0, .05], HRNB(tuple(p2), 6.5), 6, 6, 1, (1, .2, .01), 28)); FT.append((b0, p1, p2))
WB = []
for a, b in zip(FT[1:], FT[2:]): # skin between the fingers
    for s in (1, -1): o_ = Vector((0, .12 * s, 0)); m1 = (a[1] + b[1]) / 2 - UP * .9 - (a[1] - a[0]).normalized() * .6; m2 = (a[2] + b[2]) / 2 - (a[2] - a[1]).normalized() * 2.4; WB += [facing([v + o_ for v in q], (0, s, 0)) for q in ([a[0], a[1], m1], [a[0], m1, b[0]], [b[0], m1, b[1]], [a[1], a[2], m2, m1], [m1, m2, b[2], b[1]])]
A2('hand', _shape(WB, _t('#1c545c', '#6cb4b0')))
WAT, WATL, WATD = _t('#2c7484', '#88c4cc', .2), _t('#5ca0ac', '#c0e4e8', .2), _t('#1c5464', '#4c94a4', .2)
def fall(sg, tops, bot=.6, w0=1.2, seed=1): # water running off him: strips that break up on the way down
    q = random.Random(seed); F = [[], []]
    for k, p in enumerate(tops):
        p = Vector(p); w = w0 * q.uniform(.7, 1.3); n = 5; P = [p + Vector((q.uniform(-.25, .25) * i * .5, (bot - p.y) * (i / n) ** 1.0, .5 * math.sin(i))) for i in range(n + 1)]
        for i in range(n):
            a, b = P[i], P[i + 1]; ka, kb = w * (1 - .12 * i), w * (1 - .12 * (i + 1)) * (1.25 if i == n - 1 else 1)
            for s in (1, -1): F[k % 2].append(facing([a + Vector((-ka, 0, .07 * s)), a + Vector((ka, 0, .07 * s)), b + Vector((kb, 0, .07 * s)), b + Vector((-kb, 0, .07 * s))], (0, .2, s)))
    return [_shape(f, c_) for f, c_ in zip(F, (WAT, WATL)) if f]
A2('fore', fall('fore', [tuple(el.lerp(wr, u) + Vector((dx, -3.4, 0))) for u, dx in ((.02, 2.4), (.02, -1.6), (.2, .6), (.42, 2.6), (.5, -.8), (.75, 1.0), (.95, -1.0))], 7.0, 2.1, 3)); A2('hand', fall('hand', [tuple(p1 - UP * 1.6) for _, p1, _ in FT[1:4]], 7.0, .9, 5)); B2('jaw', fall('jaw', [tuple(AL_.pos(u) - UP * AL_.r(u) * .7) for u in (.5, .58, .66)], 16.0, 1.0, 7))
# ---- a suspension bridge for a chain of office, its lamps still burning
BR, BRD = _t('#7c1c14', '#e0583c'), _t('#5c1410', '#a83828'); DP = [(-25.0, 38.0, -6.4), (-19.4, 27.0, -13.2), (-9.6, 19.0, -17.2), (1.6, 16.4, -18.2), (12.6, 20.4, -16.4), (20.6, 28.6, -12.6), (25.6, 38.4, -6.0)]; DL = catmull(DP, 34); N = len(DL) - 1; D_, S_, E_, Lm, Ln = [], [], [], [], []
OUTN = lambda p: Vector((p.x * .5, 7.0, p.z - 8)).normalized(); wd, th_ = 1.7, .55; FR = []
for i, p in enumerate(DL): t = (DL[min(i + 1, N)] - DL[max(i - 1, 0)]).normalized(); n_ = OUTN(p); n_ = (n_ - t * n_.dot(t)).normalized(); s_ = t.cross(n_).normalized(); FR.append((p, t, n_, s_))
for (p, t, n_, s_), (p2, t2, n2, s2) in zip(FR, FR[1:]):
    a, b, c_, d = p - s_ * wd, p + s_ * wd, p2 + s2 * wd, p2 - s2 * wd; D_.append(facing([a, b, c_, d], n_)); e0, e1 = -n_ * th_ * 2, -n2 * th_ * 2; S_ += [facing([a, d, d + e1, a + e0], -s_), facing([b, c_, c_ + e1, b + e0], s_)]; E_.append(facing([a + e0, b + e0, c_ + e1, d + e1], -n_)); Ln.append(facing([p + n_ * .06 - s_ * .1 + t * .1, p + n_ * .06 + s_ * .1 + t * .1, p + (p2 - p) * .5 + n_ * .06 + s_ * .1, p + (p2 - p) * .5 + n_ * .06 - s_ * .1], n_))
A1('bridge', _shape(D_, ASPHL), _shape(S_, BR), _shape(E_, BRD), _shape(Ln, WHT))
TOP = lambda i: 7.2 * (abs(i - N * .5) / (N * .5)) ** 2 + 1.0 # how high the cables run above the road
for s in (1, -1):
    C_ = [FR[i][0] + FR[i][3] * wd * s + (FR[i][2] * .4 + UP * .9) * TOP(i) for i in range(0, N + 1, 2)]; A1('bridge', tube(C_, [.3] * 4, BR, 5, 26, 1, V3, 50)); [A1('bridge', tube([FR[i][0] + FR[i][3] * wd * s, c_], [.11, .11], BRD, 3, 1)) for i, c_ in zip(range(0, N + 1, 2), C_)]
    A1('bridge', [ball(tuple(FR[i][0] + FR[i][3] * wd * s + FR[i][2] * .3), .42, '#f0a020', None, 1) for i in range(1, N, 3)], mt='g')
for q, p in ((1, FR[-1][0]), (-1, FR[0][0])): A1('bridge', *[box(tuple(p + Vector((q * .6 + dx, 3.4, 1.6 + dz))), (1.1, 12.0, 1.1), BR, rot(0, 0, -q * 14)) for dx, dz in ((0, -1.6), (0, 1.8))], *[box(tuple(p + Vector((q * (.6 + .24 * y), 3.4 + y, 1.7))), (.8, .9, 3.4), BR, rot(0, 0, -q * 14)) for y in (-1, 2.4, 5.4)])
A1('bridge', [ball(tuple(p + Vector((q * 2.3, 9.9, 1.7))), .6, '#e02818', None, 1) for q, p in ((1, FR[-1][0]), (-1, FR[0][0]))], mt='g')
# ---- the harbour he stands in
A1('ground', lathe([(31, -.6), (30.2, .5), (27.5, .9), (24, .5), (.02, .6)], WATD, 26, (0, 0, 5), None, 40, lambda a, h: 1 + .05 * math.sin(a * 7))); A1('ground', ring(27.4, .55, WATL, (0, .95, 5), None, 30, 4, 60, .6)); A1('ground', ring(22.6, .5, WAT, (0, .8, 5), None, 26, 4, 60, .6))
for i in range(15): a = i / 15 * math.tau + .1; r_ = 29.5 + qk.uniform(-1, 1.6); A1('ground', moved(plate([(-2.6, 0), (-1.0, 2.6), (.6, 3.4), (2.6, 1.0), (3.0, 0)], .6, (WATL, WAT)[i % 2], None, (0, 0, 0), 0, 20), rot(0, -math.degrees(a) + 90, 0) @ rot(-24, 0, 0), (math.cos(a) * r_, -.1, 5 + math.sin(a) * r_), qk.uniform(.7, 1.15)))
# ---- a tail like a second storm, far behind him
TL = Limb([(0, 1, 18), (6, 8, 30), (17, 8, 40), (28, 15, 46), (33, 31, 47), (32, 45, 44)], [9.5, 8.4, 6.8, 5.4, 3.8, 2.2], (1, 0, 0), 1, 10); A1('tail', skin(TL, 0, 1, 14, hide, 11, 20))
FK = [P3('#0c3038', '#3c848c', '#a4ccc0'), P3('#184850', '#64acac', '#d8e4cc')]; A1('tail', locks([((32 + q * 1.0, 44.6 + dy, 44.4), (q * sx - .1, sy, -.12), (0, 0, -1), L * .92, 6.0, -.05, i % 2, .2) for q in (1, -1) for i, (sx, sy, L, dy) in enumerate(((1, .34, 17, 0), (1, .68, 14, .6), (1, -.02, 12, -.8), (.7, 1, 9, 1)))], FK, 30))
for sg_, g_ in K.segs.items(): # he stands in it up to the ribs
    if sg_ == 'ground': continue
    g_['pivot'] = (g_['pivot'][0], g_['pivot'][1] - 6, g_['pivot'][2]); g_['mats'] = {m_: [moved(x, None, (0, -6, 0)) for x in L_] for m_, L_ in g_['mats'].items()}
out['Harbinger'] = K
