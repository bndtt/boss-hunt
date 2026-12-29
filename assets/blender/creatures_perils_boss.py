# Taotie, the boss of the Four Perils; read by creatures_perils2.py. It has eaten everything there was, in the end its own body too. What is left is the mouth.
# From straight ahead: a gate of teeth with a furnace behind it, two spirals of bronze above, and between them eyes that are already looking at you.
b = Asset('Taotie').seg('body', (0, 26, 16)).seg('head', (0, 28, 2), 'body').seg('jaw', (0, 17, -1), 'head').seg2('brow', (9.0, 40.0, -15.0), 'head').seg2('ear', (20.0, 40.0, -2.0), 'head').seg2('bell', (33.6, 44.0, -7.0), 'head').seg('fire', (0, 16, -3), 'head').seg2('legF', (22, 25, 6)).seg2('legB', (15, 18, 32)).seg('tail', (0, 26, 42), 'body')
BZ, BZD, BZL = aged(.12, .72, .085, _t('#54300e', '#c88a3c', .42), PAT, 3.0), aged(-.05, .6, .085, _t('#2c1a0e', '#7c5024', .42), PATD, 3.0), _t('#94580f', '#ecb458', .40); HOT = _t('#5c1408', '#e06018'); GUM, GUMD = _t('#30101c', '#84303c'), _t('#180812', '#481824')
FUR = [P3('#120f20', '#342e54', '#6c6494'), P3('#1c1830', '#4c4474', '#9088b8'), P3('#0a0914', '#221e38', '#443c68'), P3('#1c1428', '#7c2c1c', '#f0882c')]; FS, FSD = _t('#141124', '#3c345c'), _t('#0c0a18', '#241f3c')
# ---- the mask: cast in one piece, and polished where the world has rubbed against it
UH = [row(50.5, (0, -8), (5, -8), (10.5, -5.5), (13.5, 0), back=8), row(46, (0, -15), (6, -15.6), (14, -11.5), (18, -2), back=12), row(41.4, (0, -19.6), (6, -21.4), (15, -17.4), (21, -4.5), back=14), row(39.0, (0, -20.4), (5.4, -20.2), (14.4, -15.6), (20.8, -4.0), back=14), row(35, (0, -20.8), (4.6, -17.4), (14, -12.8), (20.2, -3.4), back=14), row(31.4, (0, -24.4), (5.6, -20.8), (14.6, -14.8), (20.4, -3.2), back=13), row(28.0, (0, -28.6), (7.4, -26.4), (15.8, -18.4), (21, -3), back=12), row(24.4, (0, -29.8), (8.2, -27.6), (17, -19.4), (21.2, -2.6), back=12), row(21.6, (0, -27.4), (7.6, -25.2), (16, -17.4), (19.6, -2), back=10)]
UH = [[(x, y - (x / 21) ** 2 * (5.2, 4.4, 2.2)[8 - i] if i > 5 else y + (.9 * (x / 21) ** 2 if i in (2, 3) else 0), z) for x, y, z in r_] for i, r_ in enumerate(UH)] # the lip falls away at its corners
hd = carved(UH, [BZ, BZD, BZL, _t('#4c1418', '#a43c28')], lambda i, j: 1 if i in (3, 4) and j < 2 else 2 if i in (1, 6) and j < 2 else 1 if j >= 3 else 0, 22, (0, 3)); b.add('head', hd); HK = on_skin(hd)
LJ = [row(12.4, (0, -26.4), (8.0, -24.4), (16, -16), (19.4, 0), back=6), row(9.6, (0, -29.8), (9.2, -27.4), (17.8, -17.8), (20.6, 0), back=6), row(5.4, (0, -28.8), (8.6, -26.2), (16, -16.6), (18.4, 0), back=6), row(1.2, (0, -22), (6, -20), (11.6, -12.4), (13.6, 0), back=4)]
LJ = [[(x, y - 1.6 - (x / 20) ** 2 * (2.6, 2.2, 1.0, 0)[i] if i < 3 else y - .6, z) for x, y, z in r_] for i, r_ in enumerate(LJ)]
jw = carved(LJ, [BZ, BZD, BZL, GUM], lambda i, j: 1 if j >= 3 else 2 if i == 0 else 0, 22, (3, 1)); b.add('jaw', jw); JK = on_skin(jw)
# ---- what is cast on it: spirals, in the lines of the old workshops, but none of theirs
def spiral_on(K, sg, x, y, r, a, q, w, h=.55, col=BZL, turns=1.6, tail=(), z=-30): # drawn on the skin from straight ahead
    P = [Vector((px, py, z)) for px, py in tail] + scroll(lambda i, j: (x + i, y + j, z), r, turns, a, q, (), 13); Q_ = []
    for p in P:
        best = None
        for k in range(14): # walk towards the skin along +z
            s_, n_ = K(p); d_ = s_ - p
            if best is None or d_.length < best: best = d_.length
            if abs(d_.x) + abs(d_.y) < .25 and d_.length < .6: break
            p = Vector((p.x, p.y, p.z + max(.2, d_.length * .72)))
        Q_.append(K(p))
    N = [v for _, v in Q_]; s_ = ridge([p + v * .05 for p, v in Q_], N, w, col, h); b.add(sg, s_); b.add(sg, mirror(s_))
spiral_on(HK, 'head', 5.4, 45.6, 3.0, -2.6, -1, .55, tail=((1.6, 41.6), (1.8, 44.0))); spiral_on(HK, 'head', 11.8, 45.2, 2.2, -2.2, 1, .45); spiral_on(HK, 'head', 17.0, 40.6, 2.4, 2.6, -1, .45); spiral_on(HK, 'head', 16.4, 29.4, 3.0, 2.4, -1, .55, tail=((9.0, 32.6), (12.0, 33.0))); spiral_on(HK, 'head', 18.6, 24.6, 1.9, .8, 1, .42)
spiral_on(JK, 'jaw', 5.2, 6.2, 2.4, 2.6, -1, .5, tail=((.9, 9.0), (1.6, 6.6))); spiral_on(JK, 'jaw', 11.4, 6.4, 2.2, .4, 1, .45); spiral_on(JK, 'jaw', 16.4, 6.6, 1.8, 2.6, -1, .4)
# the seam of the mould: a notched ridge from the lip up over the crown
one(b, 'head', flange([(0, 31.4, -24.4), (0, 35, -20.8), (0, 39.6, -20.4), (0, 45.6, -15.2), (0, 50.4, -8), (0, 52.4, 0)], lambda v: (0, .35 + .7 * v, -1 + .9 * v), lambda v: 2.2 + 3.4 * math.sin(math.pi * min(1, .12 + v * .8)), 9, .75, BZL, .20, .30)); one(b, 'jaw', flange([(0, 11.6, -28.4), (0, 8, -29.6), (0, 3.6, -26.4)], (0, -.1, -1), 1.7, 4, .7, BZL))
# the nose: wrinkled up over the teeth
NS = [row(35.0, (0, -22.0), (1.4, -21.6), (2.6, -18.8), back=-16), row(32.0, (0, -26.2), (2.0, -25.4), (3.8, -21.6), back=-18), row(29.4, (0, -30.0), (2.6, -29.2), (5.4, -25.6), back=-20), row(27.4, (0, -31.8), (2.6, -31.4), (7.0, -27.6), back=-20), row(26.0, (0, -31.2), (2.2, -30.4), (6.6, -27.4), back=-20), row(24.8, (0, -29.4), (1.8, -28.8), (4.0, -26.4), back=-20)]
b.add('head', carved(NS, [BZL, BZ, BZD], lambda i, j: 0 if j == 0 and i < 3 else 2 if i > 3 else 1, 22)); two(b, 'head', plate([(-2.0, -.5), (.2, -1.0), (1.9, .5), (1.2, 1.1), (-.6, .7)], .8, INK, rot(0, -38, 0) @ rot(10, 0, 8), (4.2, 26.9, -30.3), .2), tube([(2.0, 28.2, -31.9), (4.4, 28.9, -30.9), (6.8, 28.2, -28.8), (7.6, 26.4, -27.6), (6.2, 25.4, -28.4)], [.3, .7, .8, .6, .15], BZL, 6, 9))
for y0, y1, x1, y2, w_ in ((31.6, 32.6, 9.6, 31.4, .62), (29.6, 30.4, 11.4, 28.6, .55)): F0 = [HK((x, y, z)) for x, y, z in catmull([(3.4, y0, -25), (6.4, y1, -21), (x1, y2, -19), (x1 + 3.6, y2 - 2.6, -17)], 9)]; two(b, 'head', ridge([p + v * .05 for p, v in F0], [v for _, v in F0], w_, BZL, .8))
# ---- the eyes, deep in their hollows
EC, EM = Vector((10.8, 36.0, -16.4)), rot(0, -27, 0) @ rot(0, 0, 15); EW = lambda x, y, z=0.0: tuple(EC + EM @ Vector((x, y, z))); EY, EYL = '#c04c04', '#ec9010'
two(b, 'head', ember_eye(tuple(EC), EM, 4.5, 2.9, EY, EYL)); two(b, 'head', ridge([Vector(EW(x, y, z)) for x, y, z in ((-5.6, -.6, -.6), (-3.2, -3.0, -.8), (1.2, -3.2, -.6), (5.2, -.6, .6), (6.6, 2.4, 2.2))], [EM @ Vector((0, 0, -1))] * 5, .7, BZL, .9))
BRW = [[(1.8, 40.2, -21.6), (8, 42.4, -21.4), (15, 44.0, -17.4), (21.6, 45.6, -7.6)], [(1.6, 37.6, -22.8), (8, 39.6, -23.0), (15.4, 41.4, -18.8), (22.4, 43.8, -8.4)], [(2.2, 35.6, -21.0), (8, 37.4, -21.0), (15, 39.2, -17.0), (21.6, 42.0, -8.0)]]; two(b, 'brow', armor(BRW, (10, 38, -6), BZ, BZL, .7, 3, 7, .6, BZD)) # one line, from the root of the nose out to the horns
# ---- the horns: two spirals as high as houses, wound inwards
HP = [(9.0, 45.5, -1.5), (17.0, 44.5, -4.5), (27.0, 45.5, -6.5), (36.0, 51.0, -6.0), (39.6, 60.5, -4.5), (35.0, 69.4, -5.0), (25.6, 71.6, -7.4), (18.0, 66.6, -10.0), (18.4, 59.4, -11.6), (24.0, 57.6, -12.0), (27.0, 61.0, -11.6)]
HR = [5.0, 5.3, 5.3, 5.0, 4.6, 4.1, 3.5, 2.9, 2.2, 1.4, .08]; HL = Limb(HP, HR, (0, 0, 1), 1, 10); HC = Vector((27.0, 57.5, -8)); two(b, 'head', loft([[HL.pos(v) + (HL.frame(v)[1] * math.cos(a) + HL.frame(v)[2] * math.sin(a)) * HL.r(v) * (1.0 + (.055 if i % 2 else -.055)) for a in [j / 10 * math.tau for j in range(10)]] for i in range(37) for v in (i / 36,)], lambda p, n: mix(BZ(p, n), BZL(p, n), smooth(-9, -12, p[2])), 24))
two(b, 'head', *[band(HL, v, .012, 1.17, BZL, 12) for v in (.16, .23, .30, .38, .46, .54, .62, .70)])
for v in (.22, .30, .38, .46, .54, .62): p = HL.pos(v); o_ = p - HC; o_.z = 0; o_.normalize(); two(b, 'head', flange([HL.pos(v - .026) + o_ * HL.r(v) * .90, HL.pos(v + .026) + o_ * HL.r(v) * .90], tuple(o_), 2.8 - 1.6 * v, 2, .7, BZL))
# ears, long leaves of bronze
two(b, 'ear', armor([[(19.4, 43.0, -3.4), (19.6, 39.6, -4.4), (19.4, 36.6, -3.4)], [(26, 45.0, -4.6), (26.4, 40.4, -6.2), (25.6, 36.8, -4.6)], [(29, 41.0, -3.4), (29.4, 38.0, -4.4), (28.6, 35.0, -3.6)], [(33.4, 36.6, -1.8), (33.6, 35.6, -2.0), (33.2, 34.8, -1.8)]], (26, 41, 4), BZ, BZL, .5, 6, 3, .5, BZD), scrolls(lambda x, y: (25.4 + x, 40.8 + y, -6.4 + .03 * x * x), (0, 0, -1), [(0, 0, 2.0, -.4, 1)], .4, BZL, .4))
# a bell on each horn, so that everybody hears it coming. Nobody has ever been able to tell the others
two(b, 'bell', chain_([(33.6, 45.6, -7.4), (33.6, 40.0, -7.4)], 2.6, 1.5, .32, BZD, 8, 4), bell((33.6, 38.0, -7.4), 3.7, 8.6, rot(0, -8, 0), OLD, BZL, BZD, 2, 12))
# ---- the mouth: cheeks, a throat, and the furnace at its end
for q in (1, -1): b.add('head', _shape([facing([Vector((q * x, y, z)) for x, y, z in f], (-q, 0, 0)) for f in (((19.2, 22.4, -4), (15.8, 22.4, -16), (14.0, 10, -12), (17.0, 10, -2)), ((19.2, 22.4, -4), (17.0, 10, -2), (12, 9, 6), (13, 23, 6)))], GUMD)); b.add('head', tube([(q * 19.4, 24.0, -5), (q * 19.0, 17.0, -3.4), (q * 18.6, 9.4, -4)], [1.5, 1.9, 1.5], BZD, 7, 6))
TH = lambda k, z, dy=0.0: [Vector((math.cos(a) * 14.5 * k, 15.6 + dy + math.sin(a) * 9.4 * k, z)) for a in [i / 18 * math.tau for i in range(18)]]; TR = [(1.16, -13.5, _t('#3c1018', '#8c2c28')), (1.02, -9, _t('#641810', '#b43c18')), (.90, -4.5, _t('#8c2808', '#dc5410')), (.74, -1, _t('#b84408', '#f88420')), (.58, 2, None)]
for (k0, z0, c), (k1, z1, _) in zip(TR, TR[1:]): A_, B1 = TH(k0, z0), TH(k1, z1); b.add('head', _shape([facing([A_[i], A_[(i + 1) % 18], B1[(i + 1) % 18], B1[i]], Vector((0, 16.4, z0 - 6)) - (A_[i] + B1[i]) / 2) for i in range(18)], c))
one(b, 'fire', _shape([facing(TH(.60, 1.8), (0, 0, -1))], '#b43c04'), blaze((0, 8.6, -3.4), 15.5, 8.6, 15, (FIR, '#e0880c', FIRD), (0, 0, -.8), 4), mt='g')
b.add('jaw', tube([(0, 10.0, 0), (0, 11.4, -9), (0, 11.0, -18), (0, 9.8, -25)], [8.6, 8.4, 6.4, 1.8], _t('#4c1420', '#b04a48'), 10, 9, .26, (0, 1, 0)))
# what it had today: it always leaves the best for last
b.add('jaw', bell((-6.2, 15.6, -15.0), 2.6, 5.0, rot(10, 20, 32), BZ, BZL, BZD, 1, 10)[0]); one(b, 'jaw', bell((6.6, 15.4, -13.0), 2.8, 5.0, rot(-14, -10, -38), OLD, BZL, BZD, 1, 10), pillar((10.0, 11.4, -18.0), (-.95, .10, .28), 13, 1.1, 8), [lathe([(.02, 0), (r, 0), (r, .4), (.02, .4)], BZL, 8, (x, y, z), rot(rx, 0, rz), 30) for x, y, z, r, rx, rz in ((-1.6, 13.4, -17.6, 1.5, -30, 10), (1.4, 13.0, -19.4, 1.2, 14, -20), (3.4, 13.3, -16.4, 1.6, -24, 22), (-4.4, 12.7, -18.2, 1.2, 10, 30), (-8.2, 12.3, -14.0, 1.4, -10, 28))])
# ---- the teeth: no two alike, the great ones outside, shod in bronze where they broke
def tooth(sg, x, y, z, L, w, up, lean=0.0, cap=0, back=.12):
    P = [Vector((x, y - up * 1.4, z)), Vector((x + lean * .4, y + up * L * .45, z - .7)), Vector((x + lean, y + up * L, z + back * L))]; c = lambda p, n: mix(mix(rgb('#5c4830'), IVO(p, n), smooth(0, .4, abs(p[1] - y) / L)), IVO(p, n), .35); dy = (-(x / 21) ** 2 * 5.0 + .4 if up < 0 else -1.8 - (x / 20) ** 2 * 2.6); P = [p + Vector((0, dy, 0)) for p in P]; y += dy; K = Limb(P, [w, w * .82, .06], V3, .8, 7); two(b, sg, loft([[ring_at(K, v, j / 7 * math.tau) for j in range(7)] for v in (0, .22, .45, .7, .88, 1)], c, 34))
    if cap: two(b, sg, band(K, .20, .16, 1.16, BZL, 8), band(K, .34, .045, 1.24, BZL, 8))
for a in ((2.4, 22.4, -26.6, 4.6, 1.5), (6.2, 22.6, -25.2, 7.4, 1.9, .3), (9.6, 22.8, -22.6, 4.2, 1.5), (13.2, 23.2, -20.0, 13.6, 2.9, 1.4, 1), (16.6, 22.8, -14.4, 5.8, 1.8), (18.2, 23.0, -9.4, 4.0, 1.5)): tooth('head', *a[:5], -1, *a[5:])
for a in ((3.6, 11.6, -26.0, 5.6, 1.6, -.3), (7.6, 11.4, -24.4, 3.6, 1.4), (10.8, 11.4, -22.2, 7.0, 1.9, .4), (15.6, 11.0, -17.0, 14.4, 2.8, 3.4, 1), (17.8, 11.4, -10.6, 5.0, 1.7), (18.8, 11.4, -5.6, 3.4, 1.4)): tooth('jaw', *a[:5], 1, *a[5:])
# ---- the mane: night with embers in it
q_ = random.Random(5); MN = []
for j, (z, kx, ky, L, n) in enumerate(((-1, 18.6, 15.0, 14, 25), (5, 20.6, 16.6, 19, 25), (12, 21.0, 17.0, 20, 23), (19, 19.0, 16.4, 18, 19))):
    for i in range(n): a = math.radians(-52 + 284 * (i + .5 * (j % 2)) / (n - .5)); o_ = Vector((math.cos(a), math.sin(a), 0)); MN.append((Vector((o_.x * kx, 33 + o_.y * ky, z)), o_ + Vector((0, .10, (.55 + .22 * j) * (1 - .62 * max(0, o_.y)))), Vector((o_.x * .4, o_.y * .4, -1)), L * q_.uniform(.85, 1.2) * (1 + .14 * max(0, o_.y)), 5.0, -.10, 3 if o_.y < .05 and (i + j) % 2 == 0 else (0, 1, 2)[(i + j) % 3], .4))
b.add('head', locks(MN, FUR))
# ---- the rest of it, and there is not much: shoulders, a back with a ridge, two short hind legs
BD = blob([ball((0, 28, 14), (21, 15.5, 15), FS), ball((0, 26, 27), (17, 14.5, 15), FS), ball((16, 26, 8), (10.5, 11, 10), FS), ball((-16, 26, 8), (10.5, 11, 10), FS)], 1.5, 460, 4); b.add('body', BD)
b.add('body', pelt(BD, 150, 3.9, lambda p: (p.x * .02, -.42, 1), lambda p: 10.0, lambda p, r: 0 if r < .5 else 1 if r < .8 else 2 if r < .95 else 3, FUR, 3, lambda p, n: p.z > 6, .22, -.05, .52, .34, False)); one(b, 'body', flange([(0, 43.6, 16), (0, 42.6, 24), (0, 38.0, 33), (0, 30.0, 41)], lambda v: (0, 1 - .5 * v, .3 + .7 * v), lambda v: 6.4 - 2.6 * v, 6, .9, BZ, .20, .35))
for i, (z, y) in enumerate(((17, 41.4), (27, 39.0))): one(b, 'body', [armor([[(x * k + s * 2.0, yy, zz) for x, yy, zz in ((0, y + 2.0, z), (5, y + .6, z), (9.6, y - 4.0, z))] for k, s in ((1, 0),)][0:1] + [[(0, y + 1.2, z + 8), (5.4, y - .4, z + 8), (10.2, y - 5.2, z + 8)]], (0, y - 14, z), BZ, BZL, .5, 3, 4, .6, None) if False else None] if False else [])
b.add('tail', locks([(Vector((math.cos(a) * 3.0, 27 + math.sin(a) * 3.0, 39.0)), (math.cos(a) * .4, math.sin(a) * .4 + .35, 1), (math.cos(a), math.sin(a), 0), 15.0 + 3 * math.sin(i * 2.1), 5.2, .16, (0, 1, 3)[i % 3], .4) for i in range(11) for a in (i / 11 * math.tau,)], FUR))
# ---- forelegs like the pillars of a gate, in greaves of green bronze
def pillar_leg(sg, P, R_, ft, turn, seed, k=1.0):
    LM = Limb(P, R_, (0, 0, 1), 1, 12); b.add2(sg, skin_(LM, 0, 1, 8, FSD, 11)); S_ = skin_(LM, 0, .55, 5, FS, 11); b.add2(sg, pelt(S_, 54, 2.6 * k, lambda p: (.16, -1, .22), lambda p: 8.4 * k, lambda p, r: 0 if r < .5 else 1 if r < .84 else 3, FUR, seed, lambda p, n: n.x > -.75, .26, -.05, .52, .38, False))
    two(b, sg, band(LM, .74, .30, 1.24, BZ, 13, .05), band(LM, .575, .035, 1.42, BZL, 13), band(LM, .905, .035, 1.42, BZL, 13)); W = lambda x, y: ring_at(LM, .74 + y * .02, math.radians(-90) + x * .16, 1.30)
    t_, s1, o1 = LM.frame(.74); fw = -o1 if o1.z > 0 else o1; sd = fw.cross(t_).normalized(); C_ = lambda x, y: LM.pos(.74 - y / (LM.pos(1) - LM.pos(0)).length * .9) + (fw * math.cos(x / LM.r(.74) / 1.3) + sd * math.sin(x / LM.r(.74) / 1.3)) * LM.r(.74) * 1.30
    two(b, sg, scrolls(C_, lambda p: p - LM.pos(.74), [(3.0 * k, 0, 2.2 * k, -math.pi / 2, 1), (-3.0 * k, 0, 2.2 * k, -math.pi / 2, -1)], .42 * k, BZL, .42), flange([LM.pos(.60) + fw * LM.r(.6) * 1.22, LM.pos(.88) + fw * LM.r(.88) * 1.22], tuple(fw), 1.5 * k, 4, .5, BZL))
    F_ = Vector(ft); b.add2(sg, ball(tuple(F_ + UP * 2.8 * k), (6.0 * k, 3.4 * k, 6.4 * k), FSD, None, 2))
    for i, a in enumerate((-42, -14, 14, 42)): D = Vector((math.sin(math.radians(a + turn)), 0, -math.cos(math.radians(a + turn)))); b.add2(sg, tube([F_ + D * 3 * k + UP * 3.4 * k, F_ + D * 6.4 * k + UP * 3.4 * k, F_ + D * 8.2 * k + UP * 1.7 * k], [2.5 * k, 2.3 * k, 1.5 * k], FS, 7, 4)); two(b, sg, claw(F_ + D * 7.6 * k + UP * 2.4 * k, D, 5.6 * k, 1.35 * k, BZL, .40, 6))
pillar_leg('legF', [(17, 26, 7), (25, 25, 5), (31.4, 18, 1), (32.4, 9, -4), (32.2, 2.6, -6)], [10.0, 9.4, 7.4, 6.2, 5.8], (32.4, 0, -7.4), 5, 11); pillar_leg('legB', [(12, 19, 30), (18, 17, 30), (22, 11, 30), (22, 2.4, 30)], [8.6, 7.8, 5.4, 4.4], (22.2, 0, 28.6), 10, 13, .72)
# the chain it was held by
one(b, 'legFR', chain_([(39.0, 11.4, -4), (41.6, 6.4, -6), (43.6, 1.2, -11), (44.0, .9, -18)], 4.6, 2.8, .62, BZD, 9, 5)); one(b, 'legFL', chain_([(-39.0, 11.4, -4), (-41.4, 6.8, -3), (-43.6, 1.2, 1), (-43.0, .9, 7)], 4.6, 2.8, .62, BZD, 9, 5))
out['Taotie'] = b
