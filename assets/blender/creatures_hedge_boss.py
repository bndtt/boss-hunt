"""The Dead End: rules the Hedge Fund. Its wings are the two halves of the maze. Run from creatures_hedge2.py."""
z_ = Asset('DeadEnd'); GRAV = _t('#c4a884', '#fff0d0', .3); SH = Vector((7.0, 30.5, 1.0))
z_.seg('body', (0, 26, 4)).seg('neck', (0, 31, -6.5), 'body').seg('head', (0, 42.5, -9), 'neck').seg('jaw', (0, 42.8, -12.6), 'head').seg('key', (0, 34.2, -14.6), 'neck').seg('tail', (0, 30, 23), 'body').seg('tuft', (0, 42, 33), 'tail').seg2('ear', (3.3, 48.6, -7.6), 'head').seg2('wing', tuple(SH), 'body').seg2('fan', tuple(SH), 'wing').seg2('legF', (6.6, 24, -6.5)).seg2('shinF', (7.4, 12.6, -8.2), 'legF').seg2('legB', (6.4, 25, 16)).seg2('shinB', (7.0, 10.8, 20.6), 'legB')
# ---- the wings: a maze in rings and spokes, wider with every ring; the left one is the right one in a mirror, so nobody can say he took the wrong one
A0, A1, N_ = -20.0, 84.0, [2, 4, 8, 8, 8]; RINGS = [.2, .35, .51, .67, .83, .985]; WM = rot(-7, -11, 0)
def RM(a): return lerp_list([25, 34.5, 40.0, 40.6, 38.6, 36.0, 32.5, 27.5], (a - A0) / (A1 - A0))
def rim(a): u = ((a - A0) / (A1 - A0) * 8) % 1; return RM(a) * (.945 + .085 * math.sqrt(max(0, 1 - (2 * u - 1) ** 2))) # eight feathers
def pol(a, s, k=1.0): r = (RM(a) if s < .9 else rim(a)) * s * k; return (math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r)
HALF = A0 + (A1 - A0) / 2; ZF = 2.2 # the upper half opens like a fan, from behind the lower one
def MW(back=0): return lambda x, y, z: SH + WM @ Vector((x, y, z + back))
CELLS = [(k, i) for k in range(5) for i in range(N_[k])]; LK_ = {c: [] for c in CELLS}; ang = lambda k, i: A0 + (A1 - A0) * i / N_[k]
for k, i in CELLS:
    if i + 1 < N_[k]: LK_[(k, i)].append((k, i + 1)); LK_[(k, i + 1)].append((k, i))
    if k < 4:
        for j in ([2 * i, 2 * i + 1] if N_[k + 1] > N_[k] else [i]): LK_[(k, i)].append((k + 1, j)); LK_[(k + 1, j)].append((k, i))
OPEN_ = carve_maze(CELLS, LK_, (4, 2), 11); DEG = {c: sum(1 for d in LK_[c] if frozenset((c, d)) in OPEN_) for c in CELLS}
for part, lo, hi, bk in (('wing', A0, HALF, 0), ('fan', HALF, A1, ZF)):
    M = MW(bk); W_ = []; inside = lambda a: lo - .01 <= a <= hi + .01
    def arc(a, b, s, n=None): n = n or max(1, round((b - a) / 6.5)); return [pol(a + (b - a) * j / n, s) for j in range(n + 1)]
    for k, i in CELLS: # walls on the inner arc and on the first spoke of every cell, unless there is a way through
        a, b = ang(k, i), ang(k, i + 1)
        if not inside((a + b) / 2) and k > 0: continue
        a_, b_ = max(a, lo), min(b, hi)
        if b_ - a_ < 1: continue
        if k > 0:
            inn = (k - 1, i // 2 if N_[k] > N_[k - 1] else i)
            if frozenset(((k, i), inn)) not in OPEN_: W_.append((arc(a_, b_, RINGS[k]), 1.35))
        else: W_.append((arc(a_, b_, RINGS[0]), 1.7))
        if i > 0 and frozenset(((k, i), (k, i - 1))) not in OPEN_ and a > lo + 1: W_.append(([pol(a, RINGS[k] + (RINGS[k + 1] - RINGS[k]) * u) for u in (0, .5, 1)], 1.35))
    for e in (lo, hi): W_.append(([pol(e, u) for u in (.2, .5, .75, .985)], 1.9))
    rimp = [pol(lo + (hi - lo) * j / 24, .985) for j in range(25)]
    gate_ = [j for j in range(24) if part == 'wing' and 13 <= j <= 16] # the only way in
    W_ += [(rimp, 2.1)] if not gate_ else [(rimp[:14], 2.1), (rimp[17:], 2.1)]
    walls = [wall(M, p, w, .3, -3.0 if w < 1.6 else -3.5) for p, w in W_]; back = [wall(M, p, 2.1, 1.0, 3.3, YEW) for p in ([rimp] + [[pol(lo + (hi - lo) * j / 4, u) for u in (.22, .5, .75, .97)] for j in range(5)])]
    ex = 9 if part == 'fan' else 0; NA, NR = 12, 5; G = [[M(*pol(lo - ex + (hi - lo + ex) * i / NA, .1 + .875 * j / NR), 0) for j in range(NR + 1)] for i in range(NA + 1)]; F1 = [[G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]] for i in range(NA) for j in range(NR)]; off = WM @ Vector((0, 0, 1.4)); up_ = lambda F, d: [f if sum(((f[1] - f[0]).cross(f[2] - f[0]), (f[2] - f[0]).cross(f[3] - f[0])), Vector()).dot(d) > 0 else f[::-1] for f in F]
    gr = surf(up_(F1, -off), GRAV, 60); bk_ = surf(up_([[v + off for v in f] for f in F1], off), YEW.base, 60); z_.add2(part, gr); z_.add2(part, bk_)
    q = random.Random(5 if ex else 6)
    for w_ in walls + back: z_.add2(part, w_)
    for t_, (w_, gr_) in enumerate([(w_, MAZE) for w_ in walls] + [(w_, YEW) for w_ in back]):
        n = int(sum(e.calc_length() for e in w_.bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .7) * (.34 if gr_ is MAZE else .16)); z_.add2(part, leaves(w_, n, 1.35, gr_, t_, .85, (20, 60), .36))
    if gate_: # a gilded gate; it swings both ways and helps in neither
        for j in (13, 17): x, y = rimp[j]; z_.add2(part, ball(tuple(M(x, y, -3.8)), 1.25, GILD, None, 2), 'c')
    for (k, i) in CELLS: # where the way ends there is at least something to look at
        a, b = ang(k, i), ang(k, i + 1); c = (a + b) / 2
        if not inside(c) or DEG[(k, i)] != 1 or k == 0: continue
        x, y = pol(c, (RINGS[k] + RINGS[k + 1]) / 2); at = lambda h: tuple(M(x, y, -h)); mm = WM @ rot(-90, 0, 0); t = (k * 3 + i) % 3; r = 1.75
        if t == 0: z_.add2(part, lathe([(.02, 0), (r * 1.05, 0), (r * 1.05, 1.1), (r * .84, 1.1), (r * .8, .7), (.02, .7)], lambda p, n: MARBL(p, n), 14, at(0), mm, 30)); z_.add2(part, lathe([(.02, .74), (r * .8, .74), (r * .78, .8), (.02, .8)], WATER, 14, at(0), mm, 30)); z_.add2(part, lathe([(.5, .7), (.3, 1.6), (.75, 2.0), (.02, 2.6)], WATERL, 7, at(0), mm, 40))
        else: z_.add2(part, rose(at(1.0), r * 1.12, WM @ Vector((0, 0, -1)), ROSC if t == 1 else ROSL, 4))
    print(part, [c for c in CELLS if DEG[c] == 1])
for q in (1, -1): # where the wings grow out of its shoulders
    sg = 'R' if q > 0 else 'L'; b_ = blob([ball((q * 8.2, 31.0, 1.6), (5.2, 6.4, 4.4), YEW.base), ball((q * 12.0, 32.8, 2.4), (4.4, 4.8, 3.0), YEW.base)], .55, 420, 2); adds(z_, 'wing' + sg, clip(b_, YEW, 90, 1.3, 3, rim=0))
# ---- in front an eagle of yew, behind a lion of box
fr = blob([ball((0, 27.5, -5), (8.6, 9.6, 8.0), YEW.base), ball((0, 31, -6), (7.0, 7.0, 6.4), YEW.base), ball((0, 27, 2), (7.6, 7.6, 7.0), YEW.base)], .7, 1200, 3); adds(z_, 'body', clip(fr, YEW, 260, 1.3, 4, rim=0))
bh = blob([ball((0, 26.6, 8), (7.2, 7.2, 7.4), BOXG.base), ball((0, 27, 16.5), (7.9, 8.4, 8.0), BOXG.base)], .7, 1000, 3); adds(z_, 'body', clip(bh, BOXG, 300, 1.3, 5, rim=0))
qq = random.Random(8)
for i in range(22): a = i / 22 * math.tau; z_.add('body', rose((math.cos(a) * 8.0, 26.9 + math.sin(a) * 7.9, 3.6 + math.sin(a) * 1.2), 1.7 * qq.uniform(.85, 1.1), (math.cos(a), math.sin(a), -.35), (ROSW, ROSC, ROSL)[i % 3], 3, qq.uniform(0, 6))) # the seam, under roses
for k, (y0, r0, r1, h) in enumerate(((29.6, 8.6, 5.6, 6.4), (33.8, 7.6, 5.0, 6.0), (37.8, 6.6, 4.5, 5.6))): # three tiers of neck, clipped like an old cedar
    t_ = cone_([(.02, .4), (r0 * .8, .2), (r0, 0), (r0 * 1.03, .7), (r1 * 1.12, h * .8), (r1, h), (.02, h + .2)], (0, y0, -7.2 - k * .7), rot(-7, 0, 0), 18, 40); adds(z_, 'neck', clip(t_, YEW, 150, 1.25, 6 + k, rim=.6))
hd = blob([ball((0, 45.5, -8.8), (4.7, 4.4, 5.5), YEW.base), ball((0, 45.0, -12.8), (3.3, 3.0, 3.4), YEW.base), *[tube([(q * .5, 47.0, -16.6), (q * 3.3, 48.2, -13.8), (q * 5.6, 48.6, -8.0)], [.6, 1.5, .5], YEW.base, 9, 6) for q in (1, -1)]], .38, 1200, 1); adds(z_, 'head', clip(hd, YEW, 170, 1.05, 10, rim=0, keep=lambda p: p[2] > -14.0))
BK_ = _t('#b4700c', '#ffd858', .34); z_.add('head', tube([(0, 45.3, -13.6), (0, 45.6, -17.6), (0, 44.6, -21.2), (0, 40.6, -22.8)], [2.7, 2.25, 1.35, .08], BK_, 12, 12, .84, (1, 0, 0)), 'c'); z_.add('jaw', tube([(0, 42.9, -13.2), (0, 42.5, -16.6), (0, 42.5, -19.4)], [2.0, 1.35, .2], GILDD, 10, 6, .55, (1, 0, 0)), 'c'); z_.add('jaw', tube([(0, 43.4, -13.6), (0, 43.4, -16.4), (0, 43.4, -18.2)], [1.1, .9, .3], CORAL, 8, 5, .4, (1, 0, 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 3.0, 45.75, -14.0)); m = rot(0, -q * 42, 0); z_.add('head', ball(tuple(e), (1.4, 1.35, .9), _t('#c87808', '#ffe070'), m, 2), 'c'); z_.add('head', ball(tuple(e + m @ Vector((-q * .1, .02, -.72))), (.62, .8, .4), INKG, m, 2), 'c'); z_.add('head', ball(tuple(e + m @ Vector((q * .3, .5, -1.05))), .28, '#ffffff', None, 1), 'g'); z_.add('head', ball((q * 1.45, 46.3, -17.8), (.28, .3, .5), INKG, None, 1))
    er = cone_([(.02, -.6), (1.8, .2), (2.1, 1.8), (1.4, 5.6), (.02, 9.6)], (q * 3.3, 48.6, -7.4), rot(-6, 0, -q * 20), 8, 40); adds(z_, 'ear' + sg, clip(er, YEW, 40, 1.0, 11, rim=0)); z_.add('ear' + sg, plate([(0, -.2), (1.1, 1.7), (.8, 4.2), (0, 6.9), (-.8, 4.2), (-1.1, 1.7)], .3, CORAL, rot(-6, 0, -q * 20) @ rot(9, 0, 0), (q * 3.45, 48.9, -9.15), .4))
    # legs in front: feather trousers and gilded talons
    P = lambda x, y, z: (q * x, y, z); tr_ = blob([ball(P(6.6, 23.6, -6.4), (4.5, 6.4, 5.0), YEW.base), tube([P(6.8, 20, -6.8), P(7.4, 12.2, -8.2)], [4.0, 2.6], YEW.base, 12, 4)], .5, 620, 2); adds(z_, 'legF' + sg, clip(tr_, YEW, 120, 1.15, 12, rim=0))
    for i in range(10): a = i / 10 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); z_.add('legF' + sg, lock(tuple(Vector(P(7.2, 14.4, -7.8)) + d * 2.1), tuple(Vector(P(7.4, 9.8, -8.4)) + d * 3.0), 1.0, YEW.tips[i % 2], d * .5, 4, 3, .5, tuple(d), .05))
    z_.add('shinF' + sg, tube([P(7.4, 12.8, -8.2), P(7.5, 7.0, -8.6), P(7.5, 1.9, -8.8)], [1.9, 1.5, 1.9], GILD, 11, 5), 'c'); [z_.add('shinF' + sg, ring(1.62 + .06 * i, .3, GILDD, P(7.5, 9.6 - i * 2.1, -8.45 - i * .08), None, 11, 4)) for i in range(4)]
    for dx, dz, L in ((0, -1, 7.4), (.72, -.72, 6.6), (-.72, -.72, 6.6), (0, 1, 4.4)):
        d = Vector((dx, 0, dz)).normalized(); f = Vector(P(7.5, 1.5, -8.8)); z_.add('shinF' + sg, tube([tuple(f), tuple(f + d * L * .45 + Vector((0, .9, 0))), tuple(f + d * L * .8 + Vector((0, -.3, 0)))], [1.5, 1.2, 1.0], GILD, 9, 5), 'c'); z_.add('shinF' + sg, tube([tuple(f + d * L * .74 + Vector((0, .1, 0))), tuple(f + d * L * 1.0 + Vector((0, .3, 0))), tuple(f + d * L * 1.2 + Vector((0, -1.45, 0)))], [.95, .75, .06], MARBL, 8, 5))
    # legs behind: a lion's
    th = blob([ball(P(6.2, 23.6, 15.4), (4.8, 7.4, 6.4), BOXG.base), tube([P(6.6, 19, 14.6), P(6.9, 14.6, 17.6), P(7.0, 10.8, 20.4)], [4.2, 3.0, 2.3], BOXG.base, 11, 6)], .55, 700, 2); adds(z_, 'legB' + sg, clip(th, BOXG, 150, 1.15, 13, rim=0))
    sb = blob([tube([P(7.0, 11.4, 20.6), P(7.0, 6.2, 18.8), P(7.0, 2.6, 17.4)], [2.4, 2.0, 2.4], BOXG.base, 11, 5), ball(P(7.0, 2.0, 15.4), (3.3, 2.0, 4.4), BOXG.base)], .4, 520, 2); adds(z_, 'shinB' + sg, clip(sb, BOXG, 80, 1.05, 14, rim=0))
    for k in range(4): x = 7.0 + (k - 1.5) * 1.5; z_.add('shinB' + sg, ball(P(x, 1.25, 11.6 + abs(k - 1.5) * .4), (.95, 1.2, 1.5), BOXG.base, None, 2)); z_.add('shinB' + sg, tube([P(x, 1.3, 10.6), P(x, 1.1, 9.6), P(x, .1, 9.0)], [.5, .4, .04], MARBL, 6, 4))
# a coronet, and roses under its chin
z_.add('head', lathe([(3.0, 0), (3.25, .1), (3.25, 1.2), (3.0, 1.3), (2.8, 1.2), (2.8, .1), (3.0, 0)], GILD, 20, (0, 49.4, -8.8), rot(-8, 0, 0), 30), 'c')
for i in range(7): a = i / 7 * math.tau - math.pi / 2; c = Vector((0, 49.4, -8.8)) + rot(-8, 0, 0) @ Vector((math.cos(a) * 3.05, 1.2, math.sin(a) * 3.05)); z_.add('head', plate([(-.95, 0), (.95, 0), (0, 2.6)], .34, GILD, rot(-8, math.degrees(-a) - 90, 0), tuple(c)), 'c'); z_.add('head', ball(tuple(c + Vector((0, 2.9, 0))), .55, (CORAL, MARBL)[i % 2], None, 1), 'c')
for i in range(20): a = i / 20 * math.tau; z_.add('neck', rose((math.cos(a) * 8.3, 32.4 - math.sin(a) * -1.6, -7.4 + math.sin(a) * 7.6), 1.85 * qq.uniform(.88, 1.1), (math.cos(a), .25, math.sin(a)), (ROSC, ROSL, ROSC, ROSW)[i % 4], 4, qq.uniform(0, 6)))
# round its neck the key to the way out. It has never told anybody that there is none
KP = Vector((0, 34.2, -15.4)); z_.add('key', ring(2.3, .5, GILD, tuple(KP + Vector((0, -3.6, 0))), rot(90, 0, 0), 20, 6), 'c'); z_.add('key', ring(.8, .3, GILDD, tuple(KP + Vector((0, -.8, 0))), rot(90, 0, 0), 12, 5), 'c'); z_.add('key', rod(tuple(KP + Vector((0, -5.8, 0))), tuple(KP + Vector((0, -13.6, 0))), .58, GILD, 9), 'c'); z_.add('key', lathe([(.02, -.5), (1.0, -.4), (1.0, .4), (.02, .5)], GILD, 10, tuple(KP + Vector((0, -6.2, 0))), None, 30), 'c')
for y, w in ((-10.4, 2.2), (-12.6, 3.0)): z_.add('key', box(tuple(KP + Vector((-w / 2 - .3, y, 0))), (w, 1.1, .7), GILD, None, .12), 'c')
# tail: a stem and a ball
TL = [(0, 29, 22.5), (0, 27.5, 28), (0, 33, 33), (0, 42.5, 33)]; z_.add('tail', tube(TL, [2.0, 1.3, 1.1, 1.0], BARK, 9, 14, 1, (1, 0, 0))); bl = ball((0, 45.6, 33), 4.4, BOXG.base, None, 3); adds(z_, 'tuft', clip(bl, BOXG, 150, 1.2, 15, rim=0)); adds(z_, 'tuft', rosebush(bl, 9, 1.3, [ROSC, ROSL, ROSW], 3, 3))
for i, (z, h) in enumerate(((7, 7.0), (13, 6.0), (18.6, 5.0))): c = cone_([(.02, -1.5), (2.3, -1.2), (2.5, 0), (1.3, h * .55), (.02, h)], (0, 33.6 + .3 * i, z), None, 10, 45); adds(z_, 'body', clip(c, IVY, 40, 1.0, 16 + i, rim=0)); z_.add('body', ball((0, 33.7 + .3 * i + h, z), .6, GILD, None, 1), 'c')
resize(z_, list(z_.order), .95, (0, 0, 0), (0, 0, 0)); out['DeadEnd'] = z_
