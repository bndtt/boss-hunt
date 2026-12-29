# ------------------------------------------------------------------ Fenrir (boss): the chain held for as long as the gods needed it to. Then he swallowed the sun, and it is still burning in his throat
F = Asset('Fenrir').seg('body', (0, 30, 6)).seg('neck', (0, 36, -6), 'body').seg('head', (0, 37, -14), 'neck').seg('jaw', (0, 34.5, -17), 'head').seg2('ear', (6.4, 46.5, -15), 'head').seg('mane', (0, 38, -6), 'neck').seg('back', (0, 42, 4), 'body').seg('tail', (0, 31, 32), 'body').seg('tailB', (6, 37, 44), 'tail').seg2('chain', (11, 29, -9), 'body').seg2('chainB', (27, 9, -13), 'chain')
WLF = [P3('#28344c', '#5c7090', '#b4c8d8'), P3('#1e283e', '#46587a', '#8ca4bc'), P3('#566884', '#94a8bc', '#e8f0f4'), P3('#8090a4', '#c0ccd4', '#f4f8f8'), P3('#4c2c30', '#b05c30', '#f0a04c'), P3('#141c30', '#30405c', '#5c7490')] # slate, dark, silver, white, lit by what he swallowed, black
SKW, SKWD = _t('#28344c', '#5c7090'), _t('#141c30', '#34445e'); WHT = _t('#70808f', '#dce6ea'); EYE, EYEL = '#f8a010', '#ffe08c'; SUNC, SUNH = '#f07c10', '#fcb42c'
# ---- body
B1 = blob([ball((0, 31, -2), (12.5, 13.5, 11.5), SKW), ball((0, 40, 0), (8.5, 7, 9), SKW), ball((9.5, 30, -2), (6, 11, 8), SKW), ball((-9.5, 30, -2), (6, 11, 8), SKW), ball((0, 25, -8), (8, 8, 5), SKW)], 1.3, 700, 3)
B2 = blob([ball((0, 30, 12), (9.6, 10, 12), SKW), ball((0, 30, 24), (9, 10, 9), SKW), ball((7, 28, 25), (5, 9, 8), SKW), ball((-7, 28, 25), (5, 9, 8), SKW)], 1.2, 460, 3); F.add('body', B1); F.add('body', B2)
back_ = lambda p: (p.x * .02, -.35 if p.y < 34 else -.1, 1)
tn = lambda p, k: (0 if k < .5 else 1) if p.y > 40 else (5 if k < .3 else 1 if k < .8 else 0)
F.add('body', pelt(B1, 210, 2.9, lambda p: (p.x * .03, -.75, .7) if p.z < 2 else back_(p), lambda p: 10.5 - 2.6 * smooth(32, 18, p.y), tn, WLF, 11, lambda p, n: p.y > 16 and not (p.z < -4 and abs(p.x) < 8 and p.y > 30), .3, -.08, .5, .34)); F.add('body', pelt(B2, 180, 2.8, back_, lambda p: 10, tn, WLF, 12, lambda p, n: p.z > 5, .26, -.08, .5, .34))
# the chest: fur that the fire in his throat shines on
F.add('body', pelt(B1, 90, 2.0, lambda p: (p.x * .1, -1, .1), lambda p: 7.0 if p.y > 26 else 4.0, lambda p, k: 4 if (Vector(p) - Vector((0, 34, -14))).length < 13 + 5 * k else 3 if k < .5 else 2, WLF, 13, lambda p, n: p.z < -6 and abs(p.x) < 10 and p.y > 17, .34, -.1, .5, .36))
# hackles from his neck to his tail
def crest(sg, P, n, L, wd, seed, tones, spread=(-2, -1, 0, 1, 2), up=.9):
    q = random.Random(seed); A = []
    for i in range(n):
        u = i / (n - 1); p, t = P.pos(u), P.frame(u)[0]
        for s in spread: A.append((p + Vector((s * 1.9, -abs(s) * .9, q.uniform(-.6, .6))), Vector((s * .22, up - .1 * abs(s), 0)) + t * .75, Vector((s * .4, .5, -.6)), L(u) * q.uniform(.8, 1.15) * (1 - .12 * abs(s)), wd * q.uniform(.85, 1.15), -.14, tones[(i * 2 + s) % len(tones)], .36))
    F.add(sg, locks(A, WLF))
crest('back', Limb([(0, 44.5, -4), (0, 46, 2), (0, 42.5, 10), (0, 39.5, 18)], [1] * 4, (1, 0, 0)), 9, lambda u: 13 - 4.5 * u, 4.2, 5, (2, 0, 1, 2, 3)); crest('body', Limb([(0, 39.5, 18), (0, 39, 25), (0, 36.5, 31)], [1] * 3, (1, 0, 0)), 6, lambda u: 8 - 2 * u, 3.0, 6, (0, 1, 2), (-1, 0, 1), .6)
# ---- the head, modelled lying along -z, looking a little upwards
HM, HA, HS = rot(-13, 0, 0), Vector((0, 39.0, -16.0)), 3.05; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(F, 'head', at_h(sh), mt); X = lambda sh, mt='m': F.add('head', at_h(sh), mt)
MASK, MASKD, CHK, GUM = _t('#3c4c68', '#8ca0b8'), _t('#182238', '#40526e'), _t('#8494a4', '#e4ecee'), _t('#3c1420', '#90343c')
X(carved(WOLFH, [MASK, MASKD, CHK, GUM], lambda i, j: 3 if j == 4 else 2 if j == 3 or (j == 2 and i > 2) else 0 if j == 0 else 1, 22))
X(carved([[(0, .98, -7.72), (.34, .95, -7.7), (.5, .62, -7.7), (.26, .3, -7.6), (0, .26, -7.6)], [(0, 1.0, -8.02), (.3, .96, -8.0), (.42, .66, -8.0), (.2, .4, -7.95), (0, .36, -7.95)]], [INK], None, 40), 'c')
for i, (z, y) in enumerate(((-6.4, 1.1), (-5.7, 1.16), (-5.0, 1.22), (-4.3, 1.34))): H(tube([(.3, y + .22, z - .25), (.85, y + .1, z + .05), (1.32, y - .55, z + .5)], [.1, .22, .06], MASKD if i % 2 else MASK, 4, 4)) # he bares his teeth
# eyes under a brow like a cliff
m = rot(0, -40, 0) @ rot(0, 0, 25); C = Vector((1.72, 1.72, -2.5)); H(plate([(-1.15, -.2), (-.2, -.56), (.9, -.36), (1.3, .26), (.1, .4), (-.7, .2)], .4, INK, m, tuple(C))); H(plate([(-.94, -.17), (-.14, -.42), (.74, -.26), (1.06, .18), (0, .18)], .4, EYE, m, tuple(C + m @ Vector((0, 0, -.16)))), 'g'); H(plate([(-.12, -.34), (.3, -.3), (.34, .1), (-.06, .12)], .3, EYEL, m, tuple(C + m @ Vector((-.1, 0, -.27)))), 'g')
BR = Limb([(.5, 1.85, -4.0), (1.35, 2.45, -2.9), (2.5, 3.1, -1.6), (3.5, 4.0, .4)], [.2, .62, .66, .08], (0, 1, 0)); H(tube([(.5, 1.85, -4.0), (1.35, 2.45, -2.9), (2.5, 3.1, -1.6), (3.5, 4.0, .4)], [.2, .62, .66, .08], MASK, 6, 9, .8, (0, 1, 0), 24))
IVO = _t('#a89c84', '#fbf4e0')
for x, z, L, r_ in ((.3, -7.25, .8, .2), (.86, -6.75, 2.5, .42), (1.12, -5.75, .9, .28), (1.26, -5.0, 1.2, .32), (1.5, -4.2, 1.0, .32), (1.76, -3.4, 1.3, .36), (2.1, -2.6, .9, .34)): H(tube([(x, -.3, z), (x + .06, -.35 - L * .5, z - .14 * L), (x - .02, -.35 - L, z + .02)], [r_, r_ * .72, .02], IVO, 5, 3, 1, (0, 0, 1), 30))
# the ears, with fur along their edges
for q, sg in ((1, 'earR'), (-1, 'earL')):
    tip = Vector((4.9, 7.9, 1.4)); a_, b_, c_ = Vector((1.3, 3.0, -.2)), Vector((3.9, 1.9, .3)), Vector((2.6, 2.4, 2.2)); mid = Vector((2.7, 3.3, .6)); FA = [[a_, mid, tip], [mid, b_, tip]]; o_ = [facing([Vector((v.x * q, v.y, v.z)) for v in f], (q * .2, .1, -1)) for f in FA]; k_ = [facing([Vector((v.x * q, v.y, v.z)) for v in f], n_) for f, n_ in (([a_, c_, tip], (-q, .3, .5)), ([b_, c_, tip], (q, .2, .8)))]
    F.add(sg, at_h(_shape(o_, _t('#54323e', '#94606a')))); F.add(sg, at_h(_shape(k_, MASK)))
    E1 = [(a_.lerp(tip, u) + Vector((-.1, 0, .1)), (tip - a_) * 1.0 + Vector((-1.6, .4, -.3)), Vector((-.6, 0, -1)), 1.9 - .8 * u, .8, .1, 2 if i % 2 else 3, .3) for i, u in enumerate((0, .22, .44, .66))] + [(b_.lerp(tip, u) + Vector((.1, 0, .1)), (tip - b_) + Vector((1.8, .3, -.2)), Vector((.4, 0, -1)), 2.0 - .8 * u, .85, .1, 0 if i % 2 else 2, .3) for i, u in enumerate((0, .22, .44, .66))]
    sh = locks([(Vector((p.x, p.y, p.z - .06)), d, n_, L, wd, be, c, th) for p, d, n_, L, wd, be, c, th in E1], WLF); F.add(sg, at_h(sh if q > 0 else mirror(sh)))
F.add('earR', at_h(ring(.62, .13, GOLD, (4.05, 3.1, .1), rot(70, 0, 30), 12, 5)), 'c'); F.add('earR', at_h(ring(.62, .13, GOLD, (4.3, 3.9, .1), rot(70, 0, 20), 12, 5)), 'c')
# ---- the jaw, wide open, and the sun behind it
JM = rot(-31, 0, 0); at_j = lambda sh: at_h(moved(sh, JM, (0, -.1, 0), 1, (0, -.5, .6))); J = lambda sh, mt='m': both2(F, 'jaw', at_j(sh), mt)
F.add('jaw', at_j(carved(WOLFJ, [CHK, MASKD, GUM], lambda i, j: 2 if j == 0 else 1 if j == 1 else 0, 24)))
for x, z, L, r_ in ((.24, -6.7, .7, .18), (.72, -6.25, 2.1, .38), (.98, -5.2, .8, .26), (1.15, -4.4, 1.0, .3), (1.35, -3.5, .9, .3), (1.6, -2.7, 1.0, .32)): J(tube([(x, -.7, z), (x + .08, -.6 + L * .5, z - .1 * L), (x, -.6 + L, z + .06 * L)], [r_, r_ * .72, .02], IVO, 5, 3, 1, (0, 0, 1), 30))
F.add('jaw', at_j(tube([(0, -.6, -1.4), (0, -.35, -3.4), (0, -.5, -5.2), (0, -.2, -6.1)], [.85, .8, .66, .2], _t('#80202c', '#e0584c'), 8, 8, .35, (1, 0, 0))))
X(ball((0, -1.5, -.5), (1.9, 1.7, 1.5), SUNC, None, 2), 'g'); X(ball((0, -1.5, -1.3), (1.25, 1.1, 1.1), SUNH, None, 2), 'g'); X(locks([(Vector((math.cos(a) * 1.3, -1.5 + math.sin(a) * 1.0, -1.2)), (math.cos(a) * .8, math.sin(a) * .6, -1.0), (0, 0, -1), 1.7 if i % 2 else 2.4, .8, .1, i % 2, .5) for i, a in enumerate([k / 10 * math.tau + .2 for k in range(10)])], [GL(SUNC, EMB), GL(SUNH, EMB)]), 'g')
J(locks([((.75, -1.9, -3.2), (.2, -1, .5), (.4, -.5, -1), 1.7, .8, 0, 4), ((1.2, -1.9, -1.8), (.4, -1, .6), (.6, -.4, -1), 2.2, 1.0, 0, 4), ((.3, -2.1, -2.4), (.05, -1, .5), (.2, -.5, -1), 2.2, .9, 0, 3), ((2.0, -1.7, -.8), (.8, -.8, .6), (.8, -.2, -1), 2.4, 1.1, 0, 3)], WLF))
# cheeks
H(locks([((3.1, 2.0, .2), (1.2, .5, 1), (.6, .3, -1), 3.4, 1.3, -.08, 0), ((3.4, 1.2, -.1), (1.3, .1, .9), (.6, .2, -1), 3.8, 1.5, -.08, 2), ((3.4, .4, -.2), (1.3, -.25, .8), (.6, .1, -1), 3.8, 1.5, -.08, 3), ((3.0, -.4, -.5), (1.1, -.6, .7), (.6, 0, -1), 3.4, 1.4, -.08, 3), ((2.6, -.9, -1.1), (.8, -.95, .5), (.6, 0, -1), 2.6, 1.1, -.08, 2), ((2.7, .5, -1.8), (1.1, -.15, .9), (.5, .3, -1), 2.2, .9, -.04, 3), ((1.7, 3.2, .4), (.3, .8, 1), (0, .8, -.8), 2.6, 1.2, -.1, 2), ((.6, 3.4, .2), (.1, .7, 1), (0, .8, -.8), 2.4, 1.1, -.1, 0)], WLF))
# ---- the mane, ring behind ring
rnd = random.Random(21); N0 = blob([tube([(0, 39, -2), (0, 38, -8), (0, 38, -13)], [10.5, 10, 8.4], SKWD, 12, 5)], 1.2, 260, 2); F.add('neck', N0)
def ruff(sg, c, rx, ry, n, L, wd, lean, tones, seed, a0=-90, a1=270, shift=0.0):
    q = random.Random(seed); A = []; c = Vector(c)
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * (i + shift) / n + q.uniform(-3, 3)); o = Vector((math.cos(a), math.sin(a), 0)); up = max(0, math.sin(a)); le = L * (1 + .35 * up - .1 * max(0, -math.sin(a))) * q.uniform(.85, 1.15); t_ = tones(math.degrees(a), q.random())
        A.append((c + Vector((o.x * rx, o.y * ry, 0)), o + Vector((0, -.12 * (1 - up), lean + q.uniform(-.1, .1))), Vector((o.x * .3, o.y * .3, -1)), le, wd * q.uniform(.85, 1.15), -.1, t_, .34))
    F.add(sg, locks(A, WLF))
warm = lambda a: math.sin(math.radians(a)) < -.55
ruff('mane', (0, 38.0, -12.0), 9.2, 9.0, 26, 9.5, 4.2, .62, lambda a, k: 4 if warm(a) else 3 if k < .7 else 2, 1)
ruff('mane', (0, 38.4, -9.0), 10.4, 10.0, 30, 13.0, 4.8, .5, lambda a, k: 4 if warm(a) and k < .4 else 2 if k < .6 else 3 if k < .8 else 0, 2, shift=.5)
ruff('mane', (0, 39.0, -5.4), 11.2, 10.6, 30, 15.0, 5.6, .42, lambda a, k: 1 if k < .6 else 0, 3)
ruff('mane', (0, 39.6, -1.6), 11.4, 10.8, 28, 15.5, 6.0, .42, lambda a, k: 5 if k < .7 else 1, 4, shift=.4)
# ---- the collar and what is left of the chain
CI = rot(42, 0, 0); CC = Vector((0, 30.0, -7.0)); W = lambda x, y, z: CC + CI @ Vector((x, y, z))
F.add('body', lathe([(12.2, -2.4), (13.6, -2.4), (14.1, -1.6), (14.1, 1.6), (13.6, 2.4), (12.2, 2.4), (12.2, -2.4)], IRON, 26, tuple(CC), CI, 30), 'c')
for s_ in (-2.0, 2.0): F.add('body', ring(13.9, .42, GOLD, tuple(W(0, s_, 0)), CI, 26, 5), 'c')
for i in range(9): a = math.radians(-90 + (i - 4) * 16); n_ = CI @ Vector((math.cos(a), 0, math.sin(a))); t_ = CI @ Vector((-math.sin(a), 0, math.cos(a))); u_ = CI @ Vector((0, 1, 0)); P0 = W(math.cos(a) * 14.15, 0, math.sin(a) * 14.15); F.add('body', rune(i + (i > 2), lambda x, y, P0=P0, t_=t_, u_=u_: P0 + t_ * x - u_ * y * 1.0, 1.25, .13, .12, EMB, n_), 'g')
for q, s_ in ((1, 'R'), (-1, 'L')):
    F.add('body', ring(1.9, .75, IRONL, (q * 12.6, 27.5, -12.2), rot(90, q * 30, 0), 14, 6), 'c')
    P = [(q * 13.4, 25.8, -13.0), (q * 18.5, 18.5, -13.6), (q * 25.5, 10.5, -13.4)]; adds(F, 'chain' + s_, chain_(P, 7.6, 5.0, 1.0, IRONL, 12, 6), 'c'); P = [(q * 25.5, 10.5, -13.4), (q * 31, 4.0, -13.0), (q * 36, 1.6, -11.6)]; adds(F, 'chainB' + s_, chain_(P, 7.6, 5.0, 1.0, IRON, 12, 6), 'c')
    d = Vector((q * .96, -.05, .28)); m2 = turn_to(d, (0, 1, .2)); F.add('chainB' + s_, link(Vector((q * 39.2, 1.9, -10.6)), m2, 8.2, 5.4, 1.05, IRONL, 16, 6, 1.0, (.0, .62)), 'c'); F.add('chainB' + s_, ball(tuple(Vector((q * 39.2, 1.9, -10.6)) + d * 3.4), (1.2, 1.2, 1.2), EMB, None, 1), 'g')
# ---- legs
def paw(sg, c, k, n=4):
    c = Vector(c); F.add2(sg, blob([ball((c.x, 3.4 * k, c.z + 1.5 * k), (4.6 * k, 3.4 * k, 4.8 * k), WHT), *[ball((c.x + dx * k, 1.9 * k, c.z - (3.4 - .22 * abs(dx)) * k), (1.75 * k, 1.9 * k, 2.6 * k), WHT) for dx in (-4.0, -1.35, 1.35, 4.0)][:n]], .7, 340, 2))
    for dx in (-4.0, -1.35, 1.35, 4.0): z = c.z - (5.6 - .22 * abs(dx)) * k; F.add2(sg, tube([(c.x + dx * k, 2.4 * k, z + 1.0), (c.x + dx * 1.06 * k, 2.5 * k, z - 1.8 * k), (c.x + dx * 1.08 * k, .1, z - 3.9 * k)], [1.15 * k, .9 * k, .04], STEEL, 6, 5, 1, (1, 0, .01), 30), 'c')
    F.add2(sg, locks([(Vector((c.x + math.cos(a) * 3.4 * k, 5.4 * k, c.z + 1.6 * k - math.sin(a) * 3.2 * k)), (math.cos(a) * .7, -.7, -math.sin(a) * .7 + .2), (math.cos(a), .5, -math.sin(a)), 4.6 * k, 2.4 * k, -.1, (2, 3, 3)[i % 3], .34) for i, a in enumerate([j / 9 * math.tau for j in range(9)])], WLF))
h, kn, an = Vector((12, 31, -3)), Vector((15.4, 17.5, 2.0)), Vector((16.4, 6.0, -4.0)); F.seg2('legF', tuple(h)).seg2('shinF', tuple(kn), 'legF')
L1 = blob([ball((11.5, 29.5, -2.5), (5.6, 9.5, 7.2), SKW), tube([(12, 31, -3), (15.0, 24, -.6), tuple(kn)], [7.4, 5.8, 4.0], SKW, 12, 6)], .9, 340, 2); F.add2('legF', L1)
dn = lambda p: (p.x * .01, -1, .5)
F.add2('legF', pelt(L1, 80, 2.6, dn, lambda p: 9.4, lambda p, k: 0 if k < .4 else 1 if k < .8 else 5, WLF, 31, lambda p, n: n.x > -.45 and p.y > 16, .28, -.08, .5, .34)); L2 = blob([tube([kn + UP * 1.5, kn.lerp(an, .5) + Vector((.2, 0, -.4)), an], [4.2, 3.3, 3.6], SKW, 11, 6)], .7, 150, 2); F.add2('shinF', L2)
F.add2('shinF', pelt(L2, 50, 2.0, lambda p: (0, -1, .35), lambda p: 5.2, lambda p, k: 2 if k < .45 else 3 if k < .75 else 0, WLF, 32, lambda p, n: p.y > 7, .24, -.08, .5, .34)); paw('shinF', (16.6, 0, -6.0), 1.12)
F.add2('shinF', lathe([(4.3, -1.7), (5.1, -1.7), (5.5, -1.1), (5.5, 1.1), (5.1, 1.7), (4.3, 1.7), (4.3, -1.7)], IRON, 16, (16.0, 10.0, -1.6), rot(-24, 0, 0), 30), 'c'); F.add2('shinF', ring(5.45, .34, GOLD, (16.0, 10.0, -1.6), rot(-24, 0, 0), 16, 5), 'c')
h, kn, an = Vector((9.5, 29, 25)), Vector((12.5, 17, 19.5)), Vector((12.8, 8.5, 29.5)); F.seg2('legB', tuple(h)).seg2('shinB', tuple(kn), 'legB')
L3 = blob([ball((9.0, 27, 25), (5.4, 9, 8.4), SKW), tube([(9.5, 29, 25), (11.8, 22, 21.5), tuple(kn)], [7.6, 6.0, 4.0], SKW, 12, 6)], .9, 300, 2); F.add2('legB', L3); F.add2('legB', pelt(L3, 66, 2.7, dn, lambda p: 9.0, lambda p, k: 0 if k < .4 else 1 if k < .8 else 5, WLF, 33, lambda p, n: n.x > -.45 and p.y > 16, .28, -.08, .5, .34))
L4 = blob([tube([kn + Vector((0, 1.2, -.4)), kn.lerp(an, .55), an, (12.8, 4.5, 28)], [4.0, 3.0, 2.8, 2.9], SKW, 11, 8)], .7, 170, 2); F.add2('shinB', L4); F.add2('shinB', pelt(L4, 40, 2.0, lambda p: (0, -1, .5), lambda p: 4.8, lambda p, k: 2 if k < .4 else 0, WLF, 34, lambda p, n: p.y > 6.5, .24, -.08, .5, .34)); paw('shinB', (12.8, 0, 25.6), 1.0)
# ---- the tail, up like a banner
TA, TB = Limb([(0, 33, 30), (3, 34.5, 37), (6.5, 38, 44)], [3.6, 4.0, 4.2], (1, 0, 0)), Limb([(6, 37.4, 43), (10, 43, 49), (12, 51, 52)], [4.2, 3.6, 1.0], (1, 0, 0))
for sg, L, n, ln in (('tail', TA, 46, 7.6), ('tailB', TB, 60, 9.0)): sk = tube([L.pos(i / 6) for i in range(7)], [L.r(i / 6) for i in range(7)], SKW, 10, 7, 1, (1, 0, 0)); F.add(sg, sk); F.add(sg, pelt(sk, n, 1.9, lambda p, L=L: L.frame(min(range(11), key=lambda i: (L.pos(i / 10) - p).length) / 10)[0], lambda p: ln, lambda p, k: (3 if k < .5 else 2) if p.y > 46 else 2 if k < .3 else 0 if k < .7 else 1, WLF, 35, None, .42, -.08, .5, .36))
out['Fenrir'] = F
