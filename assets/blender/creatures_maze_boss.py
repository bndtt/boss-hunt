# ------------------------------------------------------------------ Last Titan (boss): they could not kill him, so they built the maze on his shoulders. The thread that led you here is wound round his own hand
g = Asset('LastTitan').seg('base', (0, 0, 0)).seg('body', (0, 15, 6)).seg('torso', (0, 20, 6), 'body').seg('head', (0, 38, -4), 'torso').seg('beard', (0, 36.4, -14), 'head').seg2('arm', (15.5, 38, 1), 'torso').seg2('fore', (29.5, 30.5, -3), 'arm').seg('yoke', (0, 45, 8), 'torso').seg('chainL', (-27, 10, -11)).seg('chainR', (33, 40.6, -4), 'foreR')
MT = veined('#80706c', '#c8b8a0', '#645478', .16, .42, .10); MTL, MTD = _t('#8c7c74', '#d4c6ae'), _t('#5c5068', '#a4949c'); TEA, TEAL_, TEAD = _t('#0c3c48', '#2c8494'), _t('#14545c', '#4cacac'), _t('#082430', '#1c5868')
side = lambda p: max(-.62, min(.62, -.05 * (p.x + 3.5))) # his right is stone, his left is sky
GONE = patchy(.085, lambda p: side(p) - .10, 3.0)
def stone(sg, shape, d=.9, stars=0, gone=GONE, cuts=0, size=.6, seed=1): [g.add(sg, s, mt) for s, mt in broken(shape, gone, d, stars=stars, size=size, seed=seed, cuts=cuts)]
# the body of a statue
T0 = blob([ball((0, 20.5, 5.4), (9.4, 6.0, 7.0), MT), ball((0, 27.5, 3.6), (10.6, 6.0, 7.6), MT), ball((0, 33.5, 2.0), (14.5, 7.6, 8.4), MT), ball((6.4, 33.6, -3.6), (6.6, 5.0, 4.4), MT), ball((-6.4, 33.6, -3.6), (6.6, 5.0, 4.4), MT), ball((14.0, 37.4, 1.6), (6.4, 5.8, 6.4), MT), ball((-14.0, 37.4, 1.6), (6.4, 5.8, 6.4), MT), ball((0, 39.4, 3.0), (8.4, 4.6, 6.0), MT), *[ball((q * 2.7, 28.4 - 3.7 * i, -3.0 + .5 * i), (2.9, 2.1, 2.0), MT) for q in (1, -1) for i in range(3)], *[ball((q * 9.0, 27.0, 1.6), (3.0, 4.6, 4.4), MT) for q in (1, -1)]], .85, 2300, 3); T0.hard = 34
stone('torso', T0, 1.0, 60, seed=3)
g.add('torso', veins(T0, 7, 6, 2.2, .30, GLDL, 5, lambda p, n: n.z < -.3 and p.x > -1 and 20 < p.y < 40 and not GONE(p), .16, .8), 'g')
NK = tube([(0, 37, 1.0), (0, 40.6, -3.4), (0, 43, -6.4)], [6.2, 5.0, 4.8], MT, 12, 5, 1, (1, 0, 0), 34); stone('torso', NK, .8, 6)
# legs: one foot already on the ground
def limb(sg, P, R_, seg=12, n=8, stars=0, d=.8, seed=1, gone=GONE, up=(0, 0, 1)): stone(sg, tube(P, R_, MT, seg, n, 1, up, 34), d, stars, gone, 0, .6, seed)
TH = patchy(.10, lambda p: (-.42 if p.x > 0 else .02), 5.0)
def muscle(sg, *B_, tris=700, stars=6, gone=TH, d=.8, seed=1, voxel=.7): bl = blob([ball(c, r, MT, m) if len(q) == 3 else ball(c, r, MT) for q in B_ for c, r, m in [(*q, None)[:3]]], voxel, tris, 3); bl.hard = 32; stone(sg, bl, d, stars, gone, 0, .6, seed)
def rod_(p, q, *R_): p, q = Vector(p), Vector(q); n = len(R_); return [(tuple(p.lerp(q, i / (n - 1))), r) for i, r in enumerate(R_)]
muscle('base', *rod_((6, 14.5, 4), (14.6, 18.6, -9.5), 6.6, 6.9, 6.7, 5.8, 4.9), ((15.6, 18.0, -11.4), (4.5, 4.9, 4.7)), ((15.7, 18.8, -14.6), (2.9, 3.0, 2.0)), ((9.0, 19.6, -5.0), (4.2, 3.4, 5.6)), tris=620); muscle('base', *rod_((15.6, 16.6, -11.0), (16.0, 3.6, -9.4), 4.5, 4.7, 4.0, 3.0, 2.7), ((16.4, 12.0, -6.6), (3.6, 5.2, 3.4)), tris=420)
muscle('base', *rod_((-6, 14.5, 4), (-14.4, 5.0, -6.0), 6.6, 6.9, 6.4, 5.4, 4.8), ((-14.8, 4.4, -8.2), (4.2, 4.2, 4.0)), tris=560, stars=16, seed=4, gone=patchy(.10, lambda p: .22, 5.0)); muscle('base', *rod_((-14.6, 4.4, -5), (-14.0, 3.2, 16), 4.3, 4.4, 3.6, 2.8), tris=260, seed=5)
FT = blob([ball((16.0, 2.6, -9.4), (3.0, 2.8, 3.8), MTL), ball((16.4, 1.9, -14.0), (3.4, 1.9, 4.4), MTL), *[ball((14.0 + 1.25 * i, 1.1, -18.4 + .45 * abs(i - .8)), (.95 - .06 * i, 1.0, 1.5), MTL) for i in range(5)]], .5, 420, 2); g.add('base', FT); [g.add('base', s) for s in [greave((15.8, 16.0, -11.6), (16.0, 4.8, -9.4), [5.2, 5.4, 3.6], (0, .1, -1), 74, (.12, .04), .12, .35, BRZ, BRZL, 5, 6, .4)]]; g.add('base', ring(3.6, .55, BRZL, (16.0, 4.6, -9.6), None, 14, 5))
# a cloak that has stopped being stone in places
HIP = lambda a, v, k=1.0: Vector((math.sin(a) * (10.0 + 3.2 * v + .5 * math.sin(a * 11) * v) * k, 23.0 - 12.5 * v - 2.0 * math.sin(a * 2 + .6) * v, 5.6 - math.cos(a) * (7.6 + 3.8 * v + .5 * math.sin(a * 11) * v) * k))
[g.add('body', s) for s in cloth([[HIP(math.radians(15 * i), v) for i in range(25)] for v in (0, .35, .7, 1.0)], TEA, TEAD)]; g.add('body', tube([HIP(math.radians(15 * i), 1.0) for i in range(25)], [.36] * 3, BRZL, 4, 40, 1, (0, 1, 0)))
FP = [[(-8.6 + 2.35 * j + .3 * i * (j - 3.4) * .3, y + .4 * math.sin(j * 1.7 + i), z - .9 * math.sin(j * 2.1 + .5 * i)) for j in range(8)] for i, (y, z) in enumerate(((22.6, -4.0), (16.0, -7.4), (9.0, -8.4), (3.0, -9.0)))]; [g.add('body', s) for s in cloth(FP, TEAL_, TEAD, .12)]; g.add('body', tube(FP[-1], [.4] * 3, BRZL, 4, 18, 1, (0, 1, 0)))
g.add('body', ring(10.2, 1.25, BRZ, (0, 23.0, 5.4), None, 26, 6, 50, 1.1)); [g.add('body', ring(10.4, .34, BRZL, (0, y, 5.4), None, 26, 4)) for y in (21.8, 24.2)]; g.add('body', lathe([(.1, 1.0), (2.6, .8), (3.4, 0), (.1, -.4)], BRZL, 14, (0, 22.8, -5.2), rot(-88, 0, 0), 30)); g.add('body', maze(lambda x, y: (x, 22.8 + y, -6.45), (0, 0, -1), 2.3, 3, .15, GLDL, 11), 'g')
# the face. It has been looking at the same wall since before there were cities
HA, HM, HS = Vector((0, 42.8, -8.8)), rot(-9, 0, 0), 2.7; at_h = lambda sh: moved(sh, HM, HA, HS); H, X = head_of(g, 'head', HM, HA, HS)
FC_ = face(MTL, MTD, MT)
FG = lambda p: (lambda q: q.x < -.80 + .42 * math.sin(q.y * 2.3 + 1.4) + .22 * math.sin(q.y * 5.1) and q.y > -.95 + .3 * math.sin(q.x * 4))((HM.inverted() @ (p - HA)) / HS)
FC2 = at_h(FC_); stone('head', FC2, .55, 26, FG, 1, .42, 7)
# deep eyes, a brow like a cliff, a mouth that has nothing left to say
m = rot(0, -20, 0) @ rot(0, 0, 13); C = Vector((1.22, .82, -2.02)); EY = [(-.74, -.10), (-.2, -.30), (.42, -.27), (.86, .10), (.5, .26), (-.45, .13)]
H(plate([(x * 1.28, y * 1.45) for x, y in EY], .2, INK, m, tuple(C))); H(plate(EY, .2, GLDL, m, tuple(C + m @ Vector((0, 0, -.12)))), mt='g'); H(plate([(x * .42, y * .7) for x, y in EY], .1, '#f8c44c', m, tuple(C + m @ Vector((0, 0, -.24)))), mt='g')
BR = lambda q, col: moved(tube([(q * .22, 1.22, -2.75), (q * .95, 1.52, -2.95), (q * 1.9, 2.05, -2.4), (q * 2.7, 2.15, -1.2)], [.2, .4, .36, .05], col, 6, 7, .8, (0, 1, 0), 26), HM, HA, HS); g.add('head', BR(1, MTL)); g.add('head', BR(-1, NIGHT))
X(plate([(-.9, -.1), (-.3, .14), (0, .06), (.3, .14), (.9, -.1), (.4, -.24), (-.4, -.24)], .2, MTD, None, (0, -1.62, -2.42))); X(plate([(-.62, .02), (0, .07), (.62, .02), (0, -.07)], .2, GLDL, None, (0, -1.62, -2.48)), mt='g')
X(ball((0, 1.2, 1.0), (2.75, 3.0, 2.3), MTD, None, 2))
# tears of gold from the stone eye
X(tube([(1.15, .5, -2.12), (1.3, -.2, -2.28), (1.24, -1.0, -2.1), (1.32, -1.7, -1.95)], [.06, .12, .1, .03], GLDL, 5, 6), mt='g')
# hair and beard like waves, the left side made of night
HRR, HRN = _t('#74646c', '#d0c0b4'), NIGHT; q_ = random.Random(9)
def curl(sg, P, r, i, x): P = [Vector(p) for p in P]; g.add(sg, at_h(tube(P, [r * .8, r, r * .9, r * .5, .04], HRR if x > -.2 or i % 3 == 0 and x > -1.2 else HRN, 6, 8, .72, (0, 0, 1), 34)))
for i in range(9):
    a = math.radians(6 + 21 * i); c, s = math.cos(a), math.sin(a)
    if s < .05: continue
    for k, (z, L) in enumerate(((-1.0, 2.6), (.4, 3.4))): w_ = .5 * (1 if i % 2 else -1); curl('head', [(c * 1.9, 1.7 + s * 1.8, z - .4), (c * 2.7 - s * w_ * .4, 1.8 + s * 2.6, z + .1), (c * 3.5 + s * w_, 1.7 + s * 3.0 - .3, z + .9), (c * (2.6 + L * .5), 1.0 + s * 2.6 - .9 * abs(c), z + 1.6), (c * (2.6 + L * .72) + s * w_, .1 + s * 2.4 - 2.0 * abs(c), z + 1.9)], .72, i, c * 3)
for q in (1, -1):
    for i in range(4): curl('head', [(q * 2.5, 1.6 - .7 * i, -.5 + .2 * i), (q * 3.3, 1.1 - .8 * i, -.3), (q * 3.1, .1 - .9 * i, .1), (q * 3.8, -.9 - .9 * i, .2), (q * 3.5, -1.9 - .8 * i, -.2)], .56, i, q * 3)
for i, x in enumerate((-1.9, -1.4, -.95, -.48, 0, .48, .95, 1.4, 1.9)):
    L = 4.4 - .9 * abs(x); s = .32 * (1 if i % 2 else -1); z = -2.5 + .42 * abs(x) ** 1.3; y = -1.95 if abs(x) < 1.2 else -1.2; curl('beard', [(x, y, z), (x * 1.08 + s, y - L * .3, z - .35), (x * .95 - s, y - L * .58, z - .3), (x * .8 + s, y - L * .84, z - .1), (x * .62 - s * .4, y - L, z - .3)], .62 - .08 * abs(x), i, x)
for q in (1, -1): curl('beard', [(q * .12, -1.25, -2.7), (q * .7, -1.32, -2.8), (q * 1.25, -1.75, -2.5), (q * 1.6, -2.4, -2.3), (q * 1.4, -3.0, -2.4)], .34, 1, q) # moustache
# a crown shaped like a city wall
for i in range(11):
    a = math.radians(-14 + 20.8 * i); d = Vector((math.cos(a), 0, -math.sin(a))); M = Matrix((Vector((-d.z, 0, d.x)), UP, Vector((-d.z, 0, d.x)).cross(UP))).transposed(); tall = 1.5 if i % 2 else 1.05
    if i == 8: continue
    X(box(tuple(Vector((0, 3.05, .2)) + Vector((d.x * 2.75, tall / 2, d.z * 2.55))), (1.02, tall, .42), BRZL if i % 2 else BRZ, M)); i % 2 and X(plate([(-.2, -.4), (.2, -.4), (.2, .1), (0, .35), (-.2, .1)], .1, GLDL, M, tuple(Vector((0, 3.8, .2)) + Vector((d.x * 2.98, 0, d.z * 2.78)))), mt='g')
X(tube([(math.cos(math.radians(-24 + 22.8 * i)) * 2.85, 3.0, .2 - math.sin(math.radians(-24 + 22.8 * i)) * 2.65) for i in range(11)], [.26] * 3, BRZL, 5, 22, 1, (0, 1, 0)))
# the right arm holds the burden, the left one has stopped trying and made a fist
LG = patchy(.10, lambda p: .20, 8.0); FR = Limb([(29.8, 30.0, -4.6), (32.0, 36.0, -3.0), (31.4, 42.4, 1.0)], [4.7, 4.6, 3.0], V3, 1, 12); FL = Limb([(-28.4, 25.8, -1.4), (-30.0, 18.0, -6.4), (-27.0, 9.6, -11.6)], [4.7, 5.0, 3.0], V3, 1, 12)
muscle('armR', ((15.4, 38.4, 1.2), (6.6, 6.4, 6.6)), ((18.4, 38.4, .8), (5.6, 5.6, 5.8)), *rod_((20.0, 36.2, .6), (29.4, 30.6, -3.8), 5.0, 4.9, 4.7, 4.3), ((23.6, 36.4, -2.2), (4.6, 3.4, 3.8), rot(0, 20, -30)), ((23.4, 32.0, .4), (4.8, 3.4, 4.2), rot(0, 20, -30)), tris=720); muscle('foreR', ((29.8, 30.2, -4.4), 4.4), *rod_((30.4, 32.0, -4.2), (31.4, 42.4, 1.0), 4.7, 4.9, 4.2, 3.3, 2.9), ((33.0, 34.6, -4.4), (3.2, 4.8, 3.4)), tris=560)
muscle('armL', ((-15.4, 38.4, 1.2), (6.6, 6.4, 6.6)), ((-18.4, 37.8, .8), (5.6, 5.8, 5.8)), *rod_((-20.0, 35.4, .6), (-28.2, 26.4, -1.4), 5.0, 4.9, 4.7, 4.4), ((-25.0, 32.6, -2.4), (3.8, 4.4, 3.8), rot(0, 0, 30)), ((-22.4, 29.8, .8), (3.8, 4.6, 4.2), rot(0, 0, 30)), tris=720, stars=30, gone=LG, seed=2); muscle('foreL', ((-28.4, 25.8, -1.6), 4.5), *rod_((-28.8, 23.6, -2.8), (-27.0, 9.6, -11.6), 4.8, 5.1, 4.4, 3.4, 2.9), ((-31.0, 20.6, -4.4), (3.2, 5.0, 3.6)), tris=560, stars=24, gone=LG, seed=3)
[g.add('foreR', moved(s, frame((-.06, .10, -1), (0, 1, .1)), tuple(FR.pos(1.0) + Vector((0, 2.0, .4))), 2.9)) for s in hand((MTL, MTD, MT), ((4, 48), (2, 48), (4, 48), (8, 50)), (62, 6, 14), 10, None, 8, 5, 1.1)]
[g.add('foreL', moved(mirror(s), frame((.12, -.9, -.4), (.55, .1, 1)), tuple(FL.pos(1.0)), 2.75)) for s in hand((MT, NIGHT, MTL), nail=None, seg=8, n=5, fat=1.12, **FIST)]
for sg, L, u0, u1 in (('foreR', FR, .66, .92), ('foreL', FL, .70, .96)): g.add(sg, skin_(L, u0, u1, 1, VERD, 14, 1.36)); [g.add(sg, ring(L.r(u) * 1.42, .5, BRZL, tuple(L.pos(u)), turn_to(L.frame(u)[0]), 14, 5)) for u in (u0, u1)]; g.add(sg, maze(lambda x, y, L=L: ring_at(L, .8, math.radians((-90 if L is FR else 90) + 0) + x * .26, 1.4) + L.frame(.8)[0] * y, (0, .1, -1), 1.35, 3, .17, GLDL, 13), 'g')
# chains
[g.add('chainL', s) for s in chain_([(-29.8, 9.4, -9.6), (-35, 4.6, -7.0), (-41, 1.2, -4.0), (-47, .9, -1.0)], 5.4, 3.5, .75, VERD, 10, 5)]; [g.add('chainR', s) for s in chain_([(33.4, 40.2, -4.4), (35.8, 36.5, -7.4), (36.2, 29.6, -8.0)], 4.6, 3.1, .66, VERD, 10, 5)]
[g.add('torso', s) for q in (1, -1) for s in chain_([(q * 13.0, 41.6, -4.4), (q * 9.4, 35.6, -8.8), (q * 4.0, 30.0, -7.6), (q * 0.6, 25.4, -4.6)], 4.4, 2.9, .6, BRZD, 10, 5)]; g.add('torso', ring(6.6, 1.0, VERD, (0, 38.6, -1.6), rot(-28, 0, 0), 18, 6)); [g.add('torso', ring(6.8, .3, BRZL, (0, 38.6 + dy, -1.6 - .3 * dy), rot(-28, 0, 0), 18, 4)) for dy in (-.9, .9)]
# the thread
TP = [(math.cos(i * .9) * 5.0 - 27.2, 5.8 + .42 * i - 1.4, math.sin(i * .9) * 4.6 - 13.4) for i in range(15)]; g.add('foreL', tube(TP, [.32] * 3, GLDL, 5, 60, 1, (0, 1, 0)), 'g'); g.add('base', tube([(-24.0, 1.4, -17.4), (-17, .5, -22), (-9, .4, -23.4), (-3, .4, -28), (3, .4, -31), (0, .4, -38)], [.32] * 3, GLDL, 5, 26, 1, (0, 1, 0)), 'g')
# the piece of the maze: a broken half ring across his shoulders
YC = Vector((0, 0, -5)); Yt = lambda s: moved(s, rot(0, 0, 4), (0, 47.0, 0)); Y = lambda s, mt='m': g.add('yoke', Yt(s), mt); Yy = lambda T, mt='m': [Y(s, mt) for s in T]
A0, A1, RI, RO_ = -6, 186, 13.5, 41.0; rn = random.Random(5); F, U_, T_ = [], [], []; N = 24; pr = lambda a, r, y: Vector((math.cos(math.radians(a)) * r, y, math.sin(math.radians(a)) * r)) + YC; Ro = [RO_ + rn.uniform(-2.6, 1.0) for _ in range(N + 1)]
for i in range(N):
    a, b = A0 + (A1 - A0) * i / N, A0 + (A1 - A0) * (i + 1) / N; o = pr((a + b) / 2, 1, 0) - YC; T_.append(facing([pr(a, RI, 2.6), pr(b, RI, 2.6), pr(b, Ro[i + 1], 2.6), pr(a, Ro[i], 2.6)], UP)); U_.append(facing([pr(a, RI + 3, -2.2), pr(b, RI + 3, -2.2), pr(b, Ro[i + 1] - 4, -1.4), pr(a, Ro[i] - 4, -1.4)], -UP)); F += [facing([pr(a, RI, 2.6), pr(b, RI, 2.6), pr(b, RI + 3, -2.2), pr(a, RI + 3, -2.2)], -o - UP * .3), facing([pr(a, Ro[i], 2.6), pr(b, Ro[i + 1], 2.6), pr(b, Ro[i + 1] - 4, -1.4), pr(a, Ro[i] - 4, -1.4)], o - UP * .3)]
for a, i, s_ in ((A0, 0, -1), (A1, N, 1)): F.append(facing([pr(a, RI, 2.6), pr(a, Ro[i], 2.6), pr(a, Ro[i] - 4, -1.4), pr(a, RI + 3, -2.2)], pr(a + s_ * 90, 1, 0) - YC))
Y(_shape(T_, _t('#6c6450', '#b0a48c'))); Y(_shape(U_, MARD)); Y(_shape(F, MAR))
for r_, h_, gp, cr, a0, a1, se in ((16.5, 8.0, ((66, 78),), 0, 4, 176, 1), (22.5, 6.6, ((28, 40), (120, 134)), 0, -3, 181, 2), (28.5, 9.0, ((84, 96),), 0, 2, 178, 3), (34.0, 6.4, ((46, 58), (150, 160)), 0, -4, 183, 4), (39.0, 7.6, (), 0, 6, 172, 5)): Yy(arcwall((0, 0, -5), r_, a0, a1, 2.6, h_, 1.7, MAR, MARL, None, cr, se, gp, .16))
for a, r0, r1 in ((14, 16.5, 22.5), (60, 28.5, 34), (100, 22.5, 28.5), (140, 34, 39), (170, 16.5, 22.5), (6, 28.5, 34)): p, q = pr(a, (r0 + r1) / 2, 6.0), pr(a, 1, 0) - YC; Y(box(tuple(p), (r1 - r0, 6.6, 1.5), MAR, Matrix((q, UP, q.cross(UP))).transposed()))
# what stands on it: a gatehouse on the right, a row of columns on the left, an olive tree that found some earth
for (x, z, w_, h_) in ((33.5, -8.6, 6.4, 13.5), (-20.4, -7.6, 4.6, 9.5)):
    Y(box((x, 2.4 + h_ / 2, z), (w_ * .8, h_, 3.4), MAR)); Yy([c for q in (1, -1) for c in column((x + q * w_ * .44, 2.4, z - 1.9), h_, w_ * .11, MARL, MARD, 6)]); Y(box((x, 3.1 + h_, z), (w_ * 1.2, 1.5, 5.6), MAR)); Y(box((x, 4.1 + h_, z), (w_ * 1.32, .6, 6.2), MARL)); Y(plate([(-w_ * .64, 0), (w_ * .64, 0), (0, w_ * .36)], 5.4, MARL, None, (x, 4.4 + h_, z))) # a small gatehouse: two columns and a gable
    AO = lambda k, h: [(-k, 0), (k, 0)] + [(math.cos(i / 5 * math.pi) * k, h - k + math.sin(i / 5 * math.pi) * k) for i in range(6)]; Y(plate(AO(w_ * .25, h_ * .72), .4, INK, None, (x, 2.6, z - 1.75))); Y(plate(AO(w_ * .16, h_ * .56), .4, GLD, None, (x, 2.6, z - 1.9)), 'g')
for i, (x, h_, br) in enumerate(((-27.0, 12.5, False), (-32.0, 12.5, False), (-37.0, 7.0, True))): Yy(column((x, 2.4, -7.6), h_, 1.15, MARL, MARD, 8, True, True, br, None, i))
Y(box((-29.6, 15.6, -7.6), (9.4, 1.6, 3.0), MAR, rot(0, 0, 2))); Yy(column((21.5, 2.4, -8.0), 8.5, 1.05, MARL, MARD, 8, True, True, True, None, 7))
OT = Vector((27.0, 2.6, 2)); Yy([gnarl([OT, OT + Vector((.8, 4, 0)), OT + Vector((-.8, 8, .5)), OT + Vector((1.4, 12, 0))], [1.5, 1.1, .9, .5], _t('#4c4038', '#8c7c68'))]); [Y(rock(tuple(OT + Vector(v)), s, _t('#24402c', '#7c9c64'), i, 14)) for i, (v, s) in enumerate((((1.4, 13.6, 0), (9, 5, 7)), ((-3.6, 11.0, 0), (6, 3.6, 5)), ((5.0, 11.4, 0), (5.4, 3.4, 5))))]
for i, (x, z, L) in enumerate(((16.5, -6.6, 9), (39.0, -6.0, 13), (-24.0, -7.4, 9), (-40.4, -5.6, 12), (-15.0, -6.0, 6))): Yy(ivy([(x, 3.2, z), (x + .6, 0, z - 1.0), (x + .2, -L * .5, z - .6), (x + .9, -L, z - .4)], 16, .95, i, stem=False))
# the thread runs through it too
Y(tube([pr(-5, 19.5, 3.4), pr(20, 19.5, 3.2), pr(33, 24, 3.2), pr(50, 25.5, 3.2)], [.3] * 3, GLDL, 5, 14, 1, (0, 1, 0)), 'g'); Y(tube([pr(-6, 25.5, 3.2), pr(-6, 26, 1.0), pr(-6, 26, -4), pr(-6.4, 25.6, -8.6)], [.3] * 3, GLDL, 5, 10), 'g')
# the floor he has knelt on for so long that it broke
rnd = random.Random(12)
for i in range(17): a = i / 17 * math.tau + rnd.uniform(-.1, .1); r_ = rnd.uniform(19, 23); g.add('base', rock((math.sin(a) * r_ * 1.1, .4, 2 + math.cos(a) * r_ * .84), (rnd.uniform(5, 9), rnd.uniform(1.8, 3.6), rnd.uniform(4, 6.5)), (MTL, MT, MTD)[i % 3], i, 11, rot(rnd.uniform(-14, 8), math.degrees(a), rnd.uniform(-8, 8))))
out['LastTitan'] = g
