# ------------------------------------------------------------------ Harbinger (boss): the harbour thought the yellow light under the clouds was the evening. It was his throat
K = Asset('Harbinger').seg('ground', (0, 0, 6)).seg('body', (0, 6, 8)).seg('chest', (0, 22, 6), 'body').seg('head', (0, 44, 4), 'chest').seg('jaw', (0, 34, 3), 'head').seg('crown', (0, 56, 0), 'head').seg('sac', (0, 33, -4), 'chest').seg('bridge', (0, 35, -4), 'chest').seg('anchor', (26, 45, -4), 'chest')
K.seg2('arm', (22, 34, 5), 'chest').seg2('fore', (35.5, 21, 8), 'arm').seg2('hand', (33.5, 13.5, -9.5), 'fore').seg2('pad', (15, 38, 5), 'chest')
PAL, PALL, PALD = _t('#5c6864', '#b8b6a6'), _t('#7c847e', '#d0ccba'), _t('#3a484c', '#848c86'); PET, PETL, PETD = _t('#0c3038', '#3c848c'), _t('#184850', '#64acac'), _t('#081c24', '#24545c'); GLD, GLDL, GLDD = '#d8840c', '#f0ac20', '#b0540a'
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
# ---- the skull: wide and low, a brow like a cliff, and small eyes far apart in the shadow under it
H = lambda sh, mt='m': both2(K, 'head', sh, mt); X = lambda sh, mt='m': K.add('head', sh, mt); SKD, MTHD = _t('#0c1418', '#26343a'), _t('#4c1408', '#a8481c'); FNG = _t('#8c8068', '#e4d8b8')
SK = lambda *P: [*P, (P[-1][0] * .74, P[-1][1], 13), (0, P[-1][1] + 1, 15)]
SKR = [SK((0, 60.5, -5), (5, 60, -4), (10, 59, 0), (11, 58.4, 6)), SK((0, 57.6, -13), (6, 57, -12), (13, 56.4, -5.6), (15, 55.8, 4)), SK((0, 53.4, -20), (6, 54, -19), (15, 56, -11), (17.4, 55.6, 2)), SK((0, 51.4, -18), (5.4, 51, -14), (14, 52.6, -7), (16.4, 52.6, 2)), SK((0, 48.4, -21), (4.6, 47.6, -18), (14, 48, -9.6), (17, 48, 2)), SK((0, 46, -25.4), (7, 45.4, -23.4), (15.6, 43.6, -13.4), (18.4, 42, 1)), SK((0, 42.4, -26.4), (7, 41, -24.4), (14.6, 36.6, -15), (18.4, 32.4, -1.6))]
X(carved(SKR, [PAL, PALL, SKD, PET, PETL, MTHD], lambda i, j: 3 if i < 2 or j > 2 else 2 if i in (2, 3) else 1 if i == 5 and j < 2 else 0, 20, (3, None)))
for P, R_, c_ in (([(.4, 51.0, -22.6), (6.2, 53.6, -21.2), (14.2, 58.4, -14.2), (22.6, 67.4, -3.0)], [1.5, 2.8, 2.9, .1], PET),): H(tube(P, R_, c_, 6, 9, .74, (0, 1, 0), 20))
EM = rot(0, -32, 0) @ rot(0, 0, 26); EC = Vector((9.8, 50.6, -13.0)); H(plate([(-3.6, -.7), (-1.0, -1.5), (2.8, -1.1), (4.0, 1.1), (1.0, .9)], 1.0, INK, EM, tuple(EC))); H(plate([(-2.6, -.36), (-.6, -.86), (2.0, -.6), (2.9, .62), (.6, .3)], 1.0, GLDL, EM, tuple(EC + EM @ Vector((0, 0, -.4)))), 'g')
H(plate([(-1.3, -.2), (.2, -.55), (1.3, .5), (.1, .3)], .8, INK, rot(0, -14, 0) @ rot(10, 0, 30), (2.7, 45.0, -25.5))); [H(tube([(4.6 + i * 2.6, 46.8 - .8 * i, -22.8 + 2.3 * i), (4.2 + i * 2.8, 44.4 - .9 * i, -24.6 + 2.6 * i), (4.4 + i * 3.0, 42.2 - 1.6 * i, -24.6 + 2.8 * i)], [.05, .5, .05], PALD, 4, 5)) for i in range(1, 4)] # a snarl pulls the lip into folds
def lip(x, up): # height and depth of either lip, both falling away to the corners
    a = abs(x); return Vector((x, lerp_list([42.4, 42.0, 41.0, 39.0, 36.6, 32.6] if up else [32.8, 32.4, 31.4, 29.8, 28.2, 27.6], min(1, a / 18.4)), lerp_list([-26.0, -25.6, -24.2, -21.0, -15.0, -2.0] if up else [-24.8, -24.4, -22.8, -19.4, -13.6, -1.6], min(1, a / 18.4))))
for x, L, r_ in ((-16.6, 2.6, .7), (-14.6, 5.4, 1.0), (-12.2, 3.0, .8), (-9.6, 7.8, 1.3), (-6.6, 3.8, .9), (-4.0, 5.6, 1.05), (-1.4, 3.0, .8), (1.6, 6.6, 1.15), (4.4, 2.4, .8), (7.0, 5.0, 1.0), (10.0, 8.8, 1.4), (12.8, 3.4, .85), (15.0, 4.8, .9), (17.0, 2.2, .6)): X(claw(tuple(lip(x, True) + UP * .6), (x * .006, -1, -.05), L, r_, FNG, -.05, 6))
XS = [-18, -14.6, -11, -7.4, -3.7, 0, 3.7, 7.4, 11, 14.6, 18]; X(grid([[lip(x, True) + UP * .4 for x in XS], [lip(x, True) * .5 + Vector((x * .42, 23.6, -6.5)) for x in XS], [Vector((x * .86, 45.5 - .02 * x * x, -8.2 + .016 * x * x)) for x in XS]], MTHD, 40, to=(0, -1, 0))) # the roof of his mouth
MTH = lambda p, n: mix(mix(rgb('#f0a41c'), rgb('#cc6c0c'), smooth(3, 9, math.hypot(p[0], (p[1] - 36) * 1.4))), rgb('#7c2406'), smooth(8, 15, abs(p[0]) + max(0, p[1] - 38)))
X(grid([[(x, y, -7.6 + 6.0 * (abs(x) / 16) ** 2) for x in (-16, -12.5, -9, -6, -3, 0, 3, 6, 9, 12.5, 16)] for y in (46, 42, 38.4, 35, 31.5, 27)], MTH, 60, to=(0, 0, -1)), 'g')
for k_, c_ in ((1.0, '#a83c08'), (.66, '#d06c10'), (.34, '#ffc440')): X(tube([(math.cos(a) * 11.0 * k_, 35.6 + math.sin(a) * 6.0 * k_, -8.6 + 5.2 * (math.cos(a) * k_ * .7) ** 2) for a in [i / 14 * math.tau for i in range(15)]], [.42 * k_ + .22] * 3, c_, 5, 20, 1, V3), 'g')
X(blob([tube([(0, 36, 7), (0, 45, 6), (0, 54, 4)], [11.5, 12.5, 9.0], hide, 12, 6)], 1.0, 200, 2, 1.0, 14))
KEL = [P3('#143c24', '#2c6c3c', '#6c9c4c'), P3('#0c2c24', '#1c5440', '#3c8454'), P3('#081c1c', '#143c38', '#2c5c50')]
A1('head', locks([(Vector((q * (13.6 + 1.0 * (i % 3)), 55.5 - 2.2 * i, 5 - 1.1 * (i % 3))), (q * (.42 - .05 * i), -1, .06), (q, .1, -.5), 24 - 1.6 * i + 3 * (i % 2), 4.0, .05, (i + (q > 0)) % 3, .24) for q in (1, -1) for i in range(7)], KEL, 30, True)) # wet weed hangs down on both sides of the face
# ---- the lower jaw, heavier than everything above it
JL = lambda *P: [*P, (P[-1][0] * .7, P[-1][1] + 1, 8), (0, P[-1][1] + 1, 8)]
A1('jaw', carved([JL((0, 32.8, -24.8), (7, 31.6, -23.0), (14.0, 28.4, -14.2), (18.2, 27.4, -1.4)), JL((0, 28.4, -28.0), (7.6, 27.2, -26.0), (15.6, 24.6, -15.6), (19.2, 24.2, -.6)), JL((0, 24.0, -26.6), (7.4, 23.0, -24.6), (14.6, 21.0, -14.6), (17.6, 21.2, 0)), JL((0, 20.6, -20.0), (6.4, 20.0, -18.6), (11.6, 19.4, -10.6), (13.4, 19.6, 0))], [PAL, PALL, PALD, MTHD], lambda i, j: 2 if i == 2 or j > 2 else 1 if i == 0 and j < 2 else 0, 20, (3, 2)))
for x, L, r_ in ((-15.4, 3.0, .8), (-12.6, 7.6, 1.35), (-9.4, 3.2, .9), (-6.4, 5.2, 1.1), (-3.2, 2.6, .8), (-.4, 4.4, .95), (3.0, 3.0, .85), (5.8, 6.4, 1.2), (8.8, 2.4, .8), (11.8, 5.0, 1.1), (14.6, 3.6, .9)): A1('jaw', claw(tuple(lip(x, False) - UP * .7 + Vector((0, 0, .5))), (x * .01, 1, -.1), L, r_, FNG, -.05, 6))
A1('jaw', barnacles([(Vector(p), Vector(n)) for p, n in (((-9.4, 26.4, -23.6), (-.4, 0, -1)), ((-12.0, 24.4, -19.6), (-.6, -.1, -1)), ((4.4, 24.8, -26.0), (.2, -.2, -1)), ((14.6, 26.4, -15.6), (.8, 0, -.7)), ((7.4, 27.4, -25.8), (.3, .1, -1)))], 1.5, 8))
A1('jaw', locks([(Vector((x, 21.6 + .1 * abs(x) - .02 * x * x, -23.4 + .034 * x * x)), (x * .006, -1, .05), (x * .04, .1, -1), L, w_, .03, i % 3, .24) for i, (x, L, w_) in enumerate(((-13, 9, 2.6), (-10.4, 14, 3.0), (-7.4, 10, 2.8), (-4.6, 16, 3.0), (-1.6, 12, 3.0), (1.6, 18, 3.2), (4.8, 11, 2.8), (7.6, 15, 3.0), (10.4, 9, 2.8), (13, 12, 2.6)))], KEL, 30, True))
# ---- one horn, all the way round over his head. The other is broken off, and the storm jumps the gap
HG = lambda a, L: (lambda p, n: mix(_t('#3c2010', '#9c6830')(p, n), _t('#94540c', '#ffc458')(p, n), smooth(.25, .95, (Vector(p) - Vector(a)).length / L)))
HP = [(-11, 56, 0), (-21, 58, -1), (-27.6, 67, -2), (-25, 79, -3), (-12.6, 87.6, -4), (2.0, 87.4, -5), (12.6, 80.6, -6.6), (15.6, 72.4, -9)]; HR_ = [5.0, 5.3, 5.0, 4.4, 3.7, 2.8, 1.7, .08]; HL_ = Limb(HP, HR_, V3); A1('crown', tube(HP, HR_, HG(HP[0], 42), 9, 30, .84, V3, 26)); RID = _t('#2c1810', '#785030')
A1('crown', [ring(HL_.r(u) * 1.03, .42 - .2 * u, RID, tuple(HL_.pos(u)), turn_to(HL_.frame(u)[0], V3) @ Matrix.Diagonal((1, 1, .86)), 11, 4) for u in [.14 + .052 * i for i in range(13)]]); A1('crown', [spike(HL_.pos(u) + (HL_.pos(u) - Vector((-5, 70, -3))).normalized() * HL_.r(u) * .7, HL_.pos(u) - Vector((-5, 70, -3)) + HL_.frame(u)[0] * 9, L, 1.5, HG((0, 0, 0), 1), 5) for u, L in ((.24, 7.0), (.38, 8.0), (.52, 6.6))])
BP_ = [(11, 56, 0), (20.4, 57.6, -1), (25.6, 63.4, -2)]; BR_ = [5.0, 5.3, 4.9]; A1('crown', tube(BP_, BR_, HG(BP_[0], 60), 9, 8, .84, V3, 26), [ring(5.35, .4, RID, tuple(Limb(BP_, BR_, V3).pos(u)), turn_to(Limb(BP_, BR_, V3).frame(u)[0], V3) @ Matrix.Diagonal((1, 1, .86)), 11, 4) for u in (.36, .54, .72)])
SD_ = Vector((.62, .78, -.1)).normalized(); A1('crown', locks([(Vector(BP_[2]) + turn_to(SD_) @ Vector((math.cos(a) * 3.5, -.6, math.sin(a) * 3.0)), SD_ + turn_to(SD_) @ Vector((math.cos(a) * .14, 0, math.sin(a) * .14)), turn_to(SD_) @ Vector((math.cos(a), 0, math.sin(a))), L, 3.4, 0, 0, .4) for a, L in [(i / 8 * math.tau, 3.0 + 2.6 * ((i * 5) % 8) / 8) for i in range(8)]], [P3('#54300c', '#a8702c', '#e0b060')], 24, True)); A1('crown', ball(tuple(Vector(BP_[2]) + SD_ * .6), (3.2, 2.4, 2.8), GLDL, None, 2), mt='g')
TIP = Vector(HP[-1]); ST_ = Vector(BP_[2]) + SD_ * 2; A1('crown', *[zig(TIP + Vector((0, dy, -.4)), ST_ + Vector((dx, 0, -.6)) - TIP - Vector((0, dy, 0)), (ST_ + Vector((dx, 0, 0)) - TIP).length, w_, n_, sd_, (0, 0, -1), GLDL) for dy, dx, w_, n_, sd_ in ((0, 0, 2.6, 5, 4), (3.6, 1.4, 1.6, 7, 9), (1.0, -3.0, 1.3, 6, 2))], mt='g')
# ---- shoulders under plates like the hull of a wreck
for sh in lames((20.4, 35.0, 5.4), (11.2, 10.6, 11.4), (-74, 100), (74, -14), 4, (PET, PETL), BNC, 1.06, None, 8, .12): A2('pad', sh)
A2('pad', barnacles([(Vector((20.4 + math.cos(a) * math.cos(b) * 12.9, 35.0 + math.sin(b) * 12.2, 5.4 - math.sin(a) * math.cos(b) * 13.0)), Vector((math.cos(a) * math.cos(b), math.sin(b), -math.sin(a) * math.cos(b)))) for a, b in [(qk.uniform(-.9, 1.6), qk.uniform(.1, 1.1)) for _ in range(6)]], 1.5, 4))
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
A2('fore', fall('fore', [tuple(el.lerp(wr, u) + Vector((dx, -3.4, 0))) for u, dx in ((.02, 2.4), (.02, -1.6), (.2, .6), (.42, 2.6), (.5, -.8), (.75, 1.0), (.95, -1.0))], 7.0, 2.1, 3)); A2('hand', fall('hand', [tuple(p1 - UP * 1.6) for _, p1, _ in FT[1:4]], 7.0, .9, 5)); A1('jaw', fall('jaw', [(x, 24.0, z) for x, z in ((-14.6, -14), (-8.8, -24), (6.2, -25.6), (12.6, -18.4))], 7.0, 1.0, 7)); A2('pad', fall('pad', [(29.0, 32, -3.6), (25.4, 31.6, -6.0), (31.0, 32.4, 1.0)], 8.0, 2.0, 9))
# ---- the anchor they tried to hold him with. One fluke is still in his shoulder, and the chain still runs down into the harbour
FEO, FEOL = _t('#241c20', '#6c5450'), _t('#5c2c1c', '#b0603c'); AN = lambda *x, mt='m': A1('anchor', *x, mt=mt); AO = Vector((29.6, 45.6, -9.4)); Dn = Vector((-.10, -1, -.30)).normalized(); Sd = Vector((1, -.08, -.10)); Sd = (Sd - Dn * Sd.dot(Dn)).normalized(); W = lambda x, y, z=0: AO + Sd * x + Dn * y + Sd.cross(Dn) * z
AN(tube([W(0, -2.4), W(0, 10), W(0, 22)], [2.3, 1.7, 1.5], FEO, 8, 6, 1, V3, 30), spike(W(0, -1.4), -Dn, 5.0, 2.2, FEO, 6))
for q in (1, -1):
    P = [W(0, 0), W(q * 6.4, 1.2), W(q * 11.4, 5.6), W(q * 13.6, 11.4)]; AN(tube(P, [2.3, 2.1, 1.7, 1.2], FEO, 8, 10, 1, V3, 30)); m = Matrix((Sd, Dn, Sd.cross(Dn))).transposed() @ rot(0, 0, -q * 14); AN(plate([(0, 9.4), (-2.6, 5.2), (-5.0, .8), (-1.6, 1.4), (-1.2, -2.0), (1.2, -2.0), (1.6, 1.4), (5.0, .8), (2.6, 5.2)], 2.2, FEOL if q > 0 else FEO, m, tuple(W(q * 13.4, 9.6)), .6, 18, (0, 2.4)))
AN(ring(3.0, .8, FEO, tuple(W(0, 24.6)), turn_to(Sd), 14, 6)); AN(chain_([W(0, 27.0), W(-.6, 33, .4), W(-1.6, 47, 1.6)], 6.0, 3.8, .72, FEO, 12, 5))
A1('anchor', barnacles([(W(1.2, 6, 1.4), Vector((.3, .1, -1))), (W(-1.4, 13, 1.0), Vector((-.6, 0, -1))), (W(8, 2.0, 1.6), Vector((.1, .3, -1)))], 1.3, 5))
# ---- what is left of the bridge he walked through, over the other shoulder. Its lamps still burn
BR, BRD = _t('#7c1c14', '#e0583c'), _t('#5c1410', '#a83828'); DP = [(-25.0, 41.0, 1.0), (-25.6, 38.6, -8.0), (-22.6, 29.0, -14.0), (-20.0, 18.0, -17.4), (-18.8, 9.4, -18.4)]; DL = catmull(DP, 20); N = len(DL) - 1; D_, S_, E_, Ln, FR = [], [], [], [], []; wd = 2.1
for i, p in enumerate(DL): t = (DL[min(i + 1, N)] - DL[max(i - 1, 0)]).normalized(); n_ = Vector((-.34, .5 if i < 6 else .1, -1)); n_ = (n_ - t * n_.dot(t)).normalized(); FR.append((p, t, n_, t.cross(n_).normalized()))
for i, ((p, t, n_, s_), (p2, t2, n2, s2)) in enumerate(zip(FR, FR[1:])):
    w2 = wd if i < N - 1 else wd * .5; a, b, c_, d = p - s_ * wd, p + s_ * wd, p2 + s2 * w2, p2 - s2 * wd; D_.append(facing([a, b, c_, d], n_)); e0, e1 = -n_ * 1.1, -n2 * 1.1; S_ += [facing([a, d, d + e1, a + e0], -s_), facing([b, c_, c_ + e1, b + e0], s_)]; E_.append(facing([a + e0, b + e0, c_ + e1, d + e1], -n_)); Ln.append(facing([p + n_ * .08 - s_ * .14 + t * .2, p + n_ * .08 + s_ * .14 + t * .2, p.lerp(p2, .6) + n_ * .08 + s_ * .14, p.lerp(p2, .6) + n_ * .08 - s_ * .14], n_))
    for s in (1, -1): Z0 = p + s_ * wd * s; Z1 = p2 + s2 * wd * s; h0, h1 = (0, 2.0) if i % 2 else (2.0, 0); S_ += [f for z in (1, -1) for f in (facing([Z0 + n_ * h0 - t * .16 + s_ * .04 * z, Z0 + n_ * h0 + t * .16 + s_ * .04 * z, Z1 + n2 * h1 + t * .16 + s_ * .04 * z, Z1 + n2 * h1 - t * .16 + s_ * .04 * z], s_ * z),)]
A1('bridge', _shape(D_, ASPHL), _shape(S_, BR), _shape(E_, BRD), _shape(Ln, WHT), [tube([f[0] + f[3] * wd * s + f[2] * 2.0 for f in FR[::2]], [.26] * 3, BR, 4, 12, 1, V3, 50) for s in (1, -1)]); A1('bridge', [ball(tuple(FR[i][0] + FR[i][3] * wd * s + FR[i][2] * 2.4), .5, '#f0a020', None, 1) for i in range(5, N, 3) for s in (1, -1)], mt='g')
A1('bridge', *[tube([FR[N][0] + FR[N][3] * x, FR[N][0] + FR[N][3] * x * 1.2 - UP * L], [.2, .05], BRD, 4, 1) for x, L in ((-1.8, 4.4), (-.4, 2.4), (.8, 5.2))])
# ---- the harbour he stands in
A1('ground', lathe([(31, -.6), (30.2, .5), (27.5, .9), (24, .5), (.02, .6)], WATD, 26, (0, 0, 5), None, 40, lambda a, h: 1 + .05 * math.sin(a * 7))); A1('ground', ring(27.4, .55, WATL, (0, .95, 5), None, 30, 4, 60, .6)); A1('ground', ring(22.6, .5, WAT, (0, .8, 5), None, 26, 4, 60, .6))
for i in range(15): a = i / 15 * math.tau + .1; r_ = 29.5 + qk.uniform(-1, 1.6); A1('ground', moved(plate([(-2.6, 0), (-1.0, 2.6), (.6, 3.4), (2.6, 1.0), (3.0, 0)], .6, (WATL, WAT)[i % 2], None, (0, 0, 0), 0, 20), rot(0, -math.degrees(a) + 90, 0) @ rot(-24, 0, 0), (math.cos(a) * r_, -.1, 5 + math.sin(a) * r_), qk.uniform(.7, 1.15)))
for sg_, g_ in K.segs.items(): # he stands in it up to the ribs
    if sg_ == 'ground': continue
    g_['pivot'] = (g_['pivot'][0], g_['pivot'][1] - 6, g_['pivot'][2]); g_['mats'] = {m_: [moved(x, None, (0, -6, 0)) for x in L_] for m_, L_ in g_['mats'].items()}
out['Harbinger'] = K
