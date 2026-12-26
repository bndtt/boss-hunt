# ------------------------------------------------------------------ The Rookery (boss): a rook is a bird, and a rookery is a quarter with too many people in it. Nobody has ever found out where one stops
R_ = Asset('Rookery').seg('body', (0, 20, 2)).seg('neck', (0, 40, -4), 'body').seg('head', (0, 46, -7), 'neck').seg('jaw', (0, 46.2, -12.5), 'head').seg('crest', (0, 51, -7), 'head').seg('tail', (0, 19, 10), 'body').seg('flock', (0, 57, 0))
R_.seg2('wing', (8.5, 39, 0), 'body').seg2('wingB', (27, 51, .5), 'wing').seg2('puff', (19, 56, .5), 'wing').seg2('leg', (6.6, 20, 0)).seg2('shin', (7.2, 10.2, 4.6), 'leg')
SL = [_t('#242c60', '#7088d0'), _t('#382c6c', '#8c78c8'), _t('#1c3c64', '#5890c0'), _t('#1a1e44', '#4c5494')]; SKN = _t('#12142c', '#343860')
VS = (0, .25, .5, .75, 1.0); CV = [Vector(p) for p in ((0, 44, -5), (0, 38, -3.6), (0, 30.5, -1), (0, 22.5, 2), (0, 15.5, 5.5))]; RX_, RZ_ = (5.6, 10.6, 13.2, 11.8, 5.6), (5.4, 9.6, 11.6, 10.6, 5.4)
def BP(u, v, k=1.0): v = max(0, min(1, v)); c = lerp_list(CV, v); a = u * math.tau; f = lambda L: L[min(3, int(v * 4))] + (L[min(3, int(v * 4)) + 1] - L[min(3, int(v * 4))]) * (lambda t: t * t * (3 - 2 * t) * .35 + t * .65)(v * 4 - min(3, int(v * 4))); return c + Vector((math.sin(a) * f(RX_) * k, 0, -math.cos(a) * f(RZ_) * k))
R_.add('body', grid([[BP(i / 20, j / 10, .97) for i in range(21)] for j in range(11)], SKN, 60, around=(0, 30, 0))); adds(R_, 'body', tiles(BP, 22, 13, SL, (0, 30, 0), 3, .55, 'point', True, False, drop=.38))
def at_body(a, v, out_=0.0): p = BP(a / 360, v); m = rot(0, -a, 0); return p + m @ Vector((0, 0, -out_)), m
RF = [TERRA, TERRAL, VERD, TERRAP, TERRA]; WL = [PLAST, PLASO, PLASR, PLAST, CRM]
for i, (a, v, w_) in enumerate(((0, .4, 3.8), (-37, .38, 3.2), (39, .36, 3.3), (-20, .57, 3.3), (22, .58, 3.6), (-60, .56, 3.0), (62, .57, 3.0), (0, .76, 3.2), (-42, .74, 3.0), (43, .77, 2.9), (180, .34, 3.6), (142, .5, 3.2), (-140, .52, 3.2), (178, .62, 3.4), (104, .4, 2.9), (-102, .42, 2.9))): # attic windows, all let
    p, m = at_body(a, v, 2.1); put(R_, 'body', dormer(tuple(p - Vector((0, w_ * .5, 0))), w_, w_ * .9, m, 6.0, WL[i % 5], RF[(i * 2) % 5], (WIN, WIN, WINR, WIN)[i % 4], ('arch', 'arch', 'round', 'rect')[i % 4], .78))
# trousers and legs
for q, s in ((1, 'R'), (-1, 'L')):
    TP_ = lambda u, v, q=q: (q * (6.7 + .5 * v) + math.sin(u * math.tau) * (6.2 - 3.4 * v), 23 - 13.0 * v, 0 + 3.4 * v ** 1.5 - math.cos(u * math.tau) * (6.6 - 3.8 * v)); R_.add('leg' + s, grid([[Vector(TP_(i / 14, j / 4)) * 1.0 for i in range(15)] for j in range(5)], SKN, 60, around=(q * 6.8, 17, 1))); adds(R_, 'leg' + s, tiles(TP_, 13, 6, SL, (q * 6.8, 17, 1), 7 + q, .5, 'point', True, False, drop=.42))
    LEAD2 = _t('#3c4468', '#98a4c8'); kn, an = Vector((q * 7.2, 10.2, 4.6)), Vector((q * 7.6, 1.5, -1.6)); R_.add('shin' + s, tube([kn + Vector((0, 1.6, -.6)), kn, kn.lerp(an, .5), an], [1.5, 1.45, 1.15, 1.35], LEAD2, 10, 9, 1, (1, 0, 0)), 'c')
    for u in (.18, .38, .58, .78): R_.add('shin' + s, tube([tuple(kn.lerp(an, u)), tuple(kn.lerp(an, u + .07))], [1.42, 1.42], LEAD, 10, 1, 1, (1, 0, 0))) # drainpipe, with its collars
    for a, L in ((-30, 7.4), (2, 8.6), (32, 7.4), (180, 5.4)):
        d = rot(0, -a * 1.0, 0) @ Vector((0, 0, -1)); R_.add('shin' + s, tube([an, an + d * L * .3 + Vector((0, .35, 0)), an + d * L * .68 + Vector((0, -.35, 0)), an + d * L * .84 + Vector((0, -.15, 0))], [1.3, 1.05, .95, .8], LEAD2, 8, 7, .9), 'c'); R_.add('shin' + s, tube([an + d * L * .78 + Vector((0, .1, 0)), an + d * L * .98 + Vector((0, -.1, 0)), an + d * L * 1.16 + Vector((0, -1.35, 0))], [.72, .55, .03], LEADD, 7, 5), 'c')
# a feather is a roof: a ridge down the middle, slates to both sides, somebody at home at the upper end
def feather(sg, p0, p1, w, seed, lit=True, fr=V3, n=7, ridge=TERRA, tip=.0):
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); nz = -(Vector(fr) - d * d.dot(Vector(fr))).normalized(); sd = d.cross(nz).normalized(); L = (p1 - p0).length; wd = lambda v: w * (.62 + .5 * math.sin(min(1, v * 1.25) * math.pi * .62)) * (1 if v < .72 else max(tip, 1 - ((v - .72) / .28) ** 1.7)); C = lambda v: p0 + d * L * v; rg = lambda v: nz * wd(v) * .62
    for q in (1, -1): adds(R_, sg, courses(lambda u, v, q=q: C(v) + rg(v) * (1 - u) + sd * q * wd(v) * u, n, [SL[(seed + q) % 4], SL[(seed + 1) % 4]], tuple(C(.5) - nz * 6), .3, 1, seed))
    R_.add(sg, _shape([facing([C(v0) + sd * wd(v0), C(v0) - sd * wd(v0), C(v1) - sd * wd(v1), C(v1) + sd * wd(v1)], -nz) for v0, v1 in ((0, .3), (.3, .72), (.72, .88), (.88, .985))], SL[3])); R_.add(sg, tube([C(.02) + rg(.02), C(.45) + rg(.45), C(.84) + rg(.84)], [w * .13, w * .13, w * .05], ridge, 4, 3, 1, tuple(sd)))
    if lit:
        m = Matrix((-sd, -d, -nz)).transposed(); m = m if m.determinant() > 0 else Matrix((sd, -d, -nz)).transposed()
        for q in (1, -1):
            c = C(.3) + rg(.3) * .5 + sd * q * wd(.3) * .5; nn = (nz * .85 + sd * q * .53).normalized(); m2 = Matrix((nn.cross(-d).normalized() * -1, -d, -nn)).transposed()
            put(R_, sg, window(tuple(c + d * w * .5 + nn * .34), w * .42, w * .95, m2 if m2.determinant() > 0 else Matrix((nn.cross(-d).normalized(), -d, -nn)).transposed(), 'arch', WIN if (seed + q) % 3 else WINR, CRM, w * .07, .16, 1, False, 6))
AR = [(6.5, 37.5, .5), (13, 43.2, 0), (20, 48, 0), (27.4, 51.4, .4)]; AP = lambda u: catmull(AR, 24)[int(max(0, min(1, u)) * 24)]; CH = lambda u: 13 - 2.6 * u
for q, s in ((1, 'R'), (-1, 'L')):
    X = lambda p, q=q: Vector((q * p[0], p[1], p[2])); w_ = 'wing' + s; wb = 'wingB' + s
    for z, k, nn in ((-1, 'round', 12), (1, 'round', 10)): adds(R_, w_, tiles(lambda u, v, z=z: X(AP(u) + Vector((1.2 * v * u, -CH(u) * v, z * (.3 + 3.0 * v)))), nn, 6, SL, tuple(X((16, 38, 0))), 5 + z + q, .45, k, False, False, drop=.5))
    for z in (-1, 1): R_.add(w_, grid([[X(AP(i / 8) + Vector((1.2 * v * i / 8, -CH(i / 8) * v, z * (.2 + 2.8 * v)))) for i in range(9)] for v in (0, .5, .97)], SKN, 60, to=(0, .1, z)))
    for i in range(12): p, p2 = X(AP(i / 12) + Vector((0, .15, 0))), X(AP((i + 1.12) / 12) + Vector((0, .15, 0))); R_.add(w_, tube([p, p2], [.72, .56], (TERRA, TERRAL, TERRAD)[i % 3], 7, 1, 1, V3)) # ridge tiles
    for i, (u, L, lean) in enumerate(((.1, 13, 2), (.28, 15.5, 6), (.46, 17, 10), (.64, 18, 14), (.82, 19, 19))): p = AP(u) + Vector((0, -CH(u) * .74, 1.2 * (i % 2) - .4)); d = Vector((math.sin(math.radians(lean)), -math.cos(math.radians(lean)), 0)); feather(w_, X(p), X(p + d * L), 2.2, i, i % 2 == 1)
    for i, (y, a, L) in enumerate(((0, 25, 20.5), (.6, 36, 20.5), (1.4, 48, 20), (2.4, 61, 19), (3.4, 75, 17.5), (4.2, 89, 15.5))): p = Vector((27.0 + .3 * i, 42.8 + 1.35 * i, 1.0 * (i % 2) - .3)); d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0)); feather(wb, X(p), X(p + d * L), 2.25, i + 1, i % 2 == 0)
    # the tower at the wrist
    TW = X((27.6, 47.5, .4)); R_.add(wb, lathe([(3.3, -3.4), (2.6, -1.6), (3.0, -1.0), (3.0, 5.6), (3.7, 6.2), (3.7, 6.9), (3.1, 7.0)], PLASO, 12, tuple(TW), None, 30)); adds(R_, wb, onion(tuple(TW + Vector((0, 7.0, 0))), 3.6, 8.2, (VERD, VERDL), 12)); R_.add(wb, finial(tuple(TW + Vector((0, 14.8, 0))), 2.6, .55), 'c')
    for a in (-52, 0, 52, 128, 180, 232): m = rot(0, -a, 0); put(R_, wb, window(tuple(TW + Vector((0, .6, 0)) + m @ Vector((0, 0, -2.94))), 1.25, 3.4, m, 'arch', WIN, CRM, .2, .16, 1, False, 6))
    # chimneys along the arm, as along any good street
    for i, (u, h, w2, pots) in enumerate(((.18, 5.2, 2.6, 2), (.44, 7.4, 3.0, 3), (.72, 5.0, 2.2, 2))): p = X(AP(u)); adds(R_, w_, stack((p.x, p.y - 2.2, p.z), w2, h, 2.0, rot(0, q * 8 * (i - 1), 0), pots, BRICKS, PLASO, i + 3, 12, 1.9))
    p = X(AP(.31)); adds(R_, w_, aerial((p.x, p.y - .4, p.z), 5.4, rot(0, 90 + q * 30, 0), 1.1, 4, ZINCL, .13)); p = X(AP(.44)); R_.add('puff' + s, smoke((p.x + .9, p.y + 6.6, p.z), 8.6, 1.5, (.55, 0, .5), 4 + q, 260)); R_.segs['puff' + s]['pivot'] = (p.x + .9, p.y + 6.6, p.z)
# neck and head
NP = lambda u, v: Vector((math.sin(u * math.tau) * (4.2 + 3.9 * v), 47.5 - 10.5 * v, -7.4 + 3.0 * v - math.cos(u * math.tau) * (4.4 + 3.6 * v)))
R_.add('neck', grid([[NP(i / 16, j / 4) * 1.0 for i in range(17)] for j in range(5)], SKN, 60, around=(0, 41, -5.6))); adds(R_, 'neck', tiles(NP, 15, 6, SL, (0, 41, -5.6), 9, .8, 'point', True, False, drop=.5))
HC = Vector((0, 48, -9.2)); HQ = lambda u, v: HC + Vector((math.sin(u * math.tau) * math.sin(.2 + v * 2.0) * 5.4, math.cos(.2 + v * 2.0) * 4.9, -math.cos(u * math.tau) * math.sin(.2 + v * 2.0) * 5.8))
R_.add('head', blob([ball(tuple(HC), (5.2, 4.7, 5.6), SKN), ball((0, 47.4, -13.2), (3.6, 3.1, 2.8), _t('#6c7090', '#c8cce0'))], .45, 520, 2)); adds(R_, 'head', tiles(HQ, 17, 7, SL, tuple(HC), 11, .4, 'round', True, False, skip=lambda u, v: (u % 1 < .1 or u % 1 > .9) and v > .42 or (.1 < u % 1 < .22 or .78 < u % 1 < .9) and v > .5))
BL, BLD = _t('#5c6484', '#dce4f0'), _t('#343c60', '#9ca4c4')
R_.add('head', tube([(0, 47.7, -13.0), (0, 47.4, -17), (0, 45.9, -23.4), (0, 43.4, -30.0)], [2.5, 1.95, 1.2, .05], BL, 12, 10, .92, (1, 0, 0)), 'c'); R_.add('jaw', tube([(0, 45.9, -13), (0, 45.3, -17), (0, 44.1, -22.4), (0, 42.7, -27.6)], [1.8, 1.4, .8, .05], BLD, 10, 8, .8, (1, 0, 0)), 'c')
for q in (1, -1):
    R_.add('head', tube([(q * 2.3, 46.6, -14.6), (q * 1.9, 46.2, -18), (q * 1.05, 44.9, -22.2)], [.14, .16, .06], INKD, 4, 5)); R_.add('head', ball((q * 1.5, 48.5, -16.6), (.3, .2, .8), INKD, rot(0, q * 12, 0), 1))
    m = rot(0, -q * 58, 0) @ rot(6, 0, 0); C = Vector((q * 4.15, 49.0, -12.0)); T_ = m @ rot(-90, 0, 0) # a round window for an eye, and somebody looking out
    R_.add('head', lathe([(1.5, -1.2), (1.95, -.4), (2.1, .2), (1.85, .55), (1.5, .55), (1.45, .2)], BRS, 18, tuple(C), T_, 40), 'c'); R_.add('head', lathe([(.02, .16), (1.5, .16), (1.5, .24), (.02, .24)], WINL, 16, tuple(C), T_, 30), 'g'); R_.add('head', ball(tuple(C + m @ Vector((-q * .12, -.05, -.34))), (.62, .78, .2), INKD, m, 2)); R_.add('head', ball(tuple(C + m @ Vector((.16, .3, -.56))), .2, '#ffffff', None, 1), 'g')
    R_.add('head', plate([(-2.3, -.45), (2.3, -.45), (2.6, .3), (1.4, 1.3), (-1.4, 1.3), (-2.6, .3)], .7, SL[0], m @ rot(-14, 0, q * 17), tuple(C + m @ Vector((0, 1.45, -.75))), .2)) # the brow is a porch
# three spires for a crest
for i, (x, y, z, r, h, b, col) in enumerate(((0, 51.0, -8.6, 2.5, 11.4, 3.4, [VERD, VERDL, VERDD]), (3.0, 50.2, -7.4, 1.8, 8.0, 3.0, CLAYS), (-3.0, 50.2, -7.4, 1.8, 8.0, 3.0, CLAYS))):
    m = rot(6, 0, -x * 6.5); base = Vector((x, y, z)); W = lambda a, b_, c, m=m, base=base: tuple(base + m @ Vector((a, b_, c)))
    R_.add('crest', lathe([(r * .8, -1.6), (r * .8, 1.5), (r * .92, 1.8), (.02, 1.8)], (PLAST, PLASR, PLASR)[i], 10, W(0, 0, 0), m, 30)); adds(R_, 'crest', spire(W(0, 1.7, 0), r, h - 1.7, col, 9, 6, (0, b), 5 + i, 'point', .3, m=m)); R_.add('crest', finial(tuple(base + m @ Vector((0, h - .2, b * .99))), 1.6, .32), 'c')
    for a in (0, 90, -90, 180): m2 = m @ rot(0, a, 0); put(R_, 'crest', window(tuple(base + m2 @ Vector((0, .0, -r * .78))), r * .36, 1.35, m2, 'arch', WIN, CRM, .12, .1, 0, False, 5))
# tail
for i, a in enumerate((-34, -17, 0, 17, 34)): d = Vector((math.sin(math.radians(a)) * .8, -.62, .8)).normalized(); p = Vector((math.sin(math.radians(a)) * 5, 19.5, 9.0 - abs(a) * .03)); feather('tail', p, p + d * (17 - abs(a) * .06), 2.5, i, i % 2 == 0, (0, -.5, -1))
# the neighbours, who come out when it calls
for i in range(8):
    a = i / 8 * math.tau; r = 17 + 5 * (i % 3) * .5; c = Vector((math.cos(a) * r, 57 + 2.2 * math.sin(i * 2.4), math.sin(a) * r)); f = Vector((-math.sin(a), .06, math.cos(a))); sd = f.cross(UP).normalized(); k = .9 + .2 * (i % 2); BK = _t('#14142c', '#4c4c80')
    R_.add('flock', tube([c - f * 1.3 * k, c, c + f * .9 * k, c + f * 1.7 * k], [.16 * k, .42 * k, .34 * k, .03], BK, 5, 4))
    for q in (1, -1): T0, T1, T2, T3 = c + f * .5 * k, c + sd * q * 1.5 * k + UP * (.7 + .3 * (i % 2)) * k + f * .4 * k, c + sd * q * 2.7 * k + UP * (.5 - .5 * (i % 2)) * k - f * .5 * k, c - f * .5 * k; F_ = [[T0, T1, T3], [T1, T2, T3]]; R_.add('flock', _shape([facing(x, UP) for x in F_] + [facing([v - UP * .05 for v in x], -UP) for x in F_], BK))
out['Rookery'] = R_
