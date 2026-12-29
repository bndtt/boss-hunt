# ------------------------------------------------------------------ Leviathan (boss): everything you walked past on the way here was him
v = Asset('Leviathan').seg('body', (0, 4, 14)).seg('neck', (0, 24, 17), 'body').seg('head', (0, 38, 4), 'neck').seg2('jaw', (12.4, 33.5, 6), 'head').seg('crown', (0, 48, 8), 'head').seg('archA', (24, 2, 38)).seg('archB', (-28, 2, 56)).seg('archC', (24, 2, 78)).seg('fluke', (-14, 4, 96))
LVS = [P3('#1a2c60', '#3c64a4', '#84b0dc'), P3('#142250', '#2c4c8c', '#5c8cc0'), P3('#124450', '#24808c', '#6cc8bc')]; LV, LVD, LVL = _t('#1a2c60', '#4068a8'), _t('#0e1638', '#283c74'), _t('#2c4880', '#6c9cd0'); LB, LBD = _t('#4c6c7c', '#b4d0c8'), _t('#24404c', '#5c8488')
HRN = lambda a, b, L: (lambda p, n: mix(_t('#94805c', '#f4e4b8')(p, n), _t('#24303c', '#5c7480')(p, n), smooth(0, 1, (Vector(p) - a).length / L * 1.5 - .25))) # horn: bone at the root, sea-dark at the tip
MEM = (MB('#14305c', '#24789c', '#64d0c0'), MB('#101c44', '#1c5880', '#48a8a0')); SCT = lambda i, j: 2 if (i * 2 + j) % 9 == 0 else (i + j) % 2
def coil(sg, L, u0, u1, rows, per, sz, n=8, seg=14, bl=0, sp=0, sph=6.0, org=4, r=1.0, sail=True):
    """A stretch of his body: skin, scales, belly plates, a torn sail between thorns and his pattern of lights: one large, two small."""
    v.add(sg, skin_(L, u0, u1, n, LV, seg)); v.add(sg, scales(L, u0 + .01, u1 - .01, rows, per, sz, SCT, LVS, -122, 122, .15, 3))
    if bl: adds(v, sg, belly(L, u0 + .005, u1, bl, 54, 180, 1.04, (LB, LBD)))
    if sp:
        U = [u0 + (u1 - u0) * (i + .5) / sp for i in range(sp)]; P = [ring_at(L, u, 0, .9) for u in U]; T = [p + (out_at(L, u, 0) + L.frame(u)[0] * .55) * sph * (.8 + .3 * math.sin(i * 2.1 + 1)) * (.6 + .4 * L.r(u) / L.r(u0)) for i, (p, u) in enumerate(zip(P, U))]
        for p, t in zip(P, T): v.add(sg, tube([p, p.lerp(t, .5) + (t - p).cross(Vector((1, 0, 0))).normalized() * -.4, t], [sph * .13, sph * .1, .05], HRN(p, t, (t - p).length), 5, 5, .7, (1, 0, 0), 28))
        if sail: one(v, sg, fin(P, [p.lerp(t, .78) for p, t in zip(P, T)], MEM, None, .1, .34, lambda i: Vector((0, .3, .3)), 2, .09, tear=lambda i: (1, .7, .95, .55)[i % 4]))
    O_ = []
    for i in range(org):
        u = u0 + (u1 - u0) * (i + .5) / org
        for a in (98, -98): O_ += [(ring_at(L, u, math.radians(a), 1.08), out_at(L, u, math.radians(a)), 1.15 * r, 1.5, L.frame(u)[0])] + [(ring_at(L, u + du * (u1 - u0) / org, math.radians(a * .84), 1.1), out_at(L, u, math.radians(a * .84)), .58 * r, 1.4, L.frame(u)[0]) for du in (-.22, .22)]
    one(v, sg, organs(O_, AQUAL))
# ---- the neck, straight up out of the abyss
NK = Limb([(0, -4, 12), (0, 8, 18), (0, 21, 20), (0, 31, 16), (0, 38, 11)], [11.5, 11.0, 9.8, 9.4, 9.0], (1, 0, 0), 1.05, 16); NK2 = NK
for sg, a, b, rows, bl in (('body', 0, .52, 6, 7), ('neck', .48, .96, 6, 6)): v.add(sg, skin_(NK, a, b, 6, LV, 16)); v.add(sg, scales(NK, b - .02, a + .03, rows, 11, 5.6, SCT, LVS, 180 - 122, 180 + 122, .2, 4)); adds(v, sg, belly(NK, a + .01, b, bl, 56, 0, 1.05, (LB, LBD)))
one(v, 'body', organs([(ring_at(NK, u, math.radians(a), 1.08), out_at(NK, u, math.radians(a)), s_, 1.4, NK.frame(u)[0]) for u, s_, k in ((.24, .75, .86), (.32, 1.4, 1), (.40, .75, .86)) for a in (72, -72)], AQUAL)); one(v, 'neck', organs([(ring_at(NK, u, math.radians(a), 1.08), out_at(NK, u, math.radians(a)), s_, 1.4, NK.frame(u)[0]) for u, s_ in ((.53, .75), (.59, 1.3), (.65, .75)) for a in (74, -74)], AQUAL))
# gills like a frilled shark's: collars of torn skin with light along the edge
for k, (u, L_) in enumerate(((.70, 6.4), (.77, 7.2), (.84, 7.8))):
    for q in (1, -1): A = [math.radians(q * a) for a in range(56, 153, 16)]; Bp = [ring_at(NK, u, a, .96) for a in A]; Tp = [ring_at(NK, u, a, 1.0) + (out_at(NK, u, a) * 1.0 - NK.frame(u)[0] * .95) * L_ * (.75 + .25 * math.sin(i * 2.3 + k)) for i, a in enumerate(A)]; one(v, 'neck', fin(Bp, Tp, MEM, LVL, .3, .3, lambda i, A=A, u=u: out_at(NK, u, A[i]) * 1.0, 3, .09, light=(AQUAL, .42)))
# ---- the head
HM, HA, HS = rot(-9, 0, 0), Vector((0, 37.0, 1.6)), 2.95; H, X = head_of(v, 'head', HM, HA, HS); at_h = lambda sh: moved(sh, HM, HA, HS)
LH = [[(0, 1.2, -8.6), (.6, 1.05, -8.5), (1.15, .6, -8.3), (1.35, 0, -8.1), (1.15, -.55, -8.0), (.85, -.35, -8.0), (0, -.1, -8.0)], [(0, 2.2, -7.4), (.95, 2.0, -7.2), (1.8, 1.2, -6.9), (2.1, .2, -6.7), (1.85, -.75, -6.6), (1.4, -.35, -6.6), (0, .3, -6.6)], [(0, 2.1, -5.5), (1.05, 1.95, -5.4), (2.1, 1.35, -5.2), (2.7, .3, -5.0), (2.4, -.9, -4.9), (1.85, -.3, -4.9), (0, .8, -4.9)],
      [(0, 2.8, -3.7), (1.3, 2.7, -3.6), (2.7, 2.1, -3.4), (3.5, .5, -3.2), (3.2, -1.0, -3.1), (2.4, -.2, -3.1), (0, 1.2, -3.1)], [(0, 3.7, -1.6), (1.7, 3.6, -1.5), (3.4, 2.9, -1.3), (4.5, .7, -1.1), (4.0, -1.3, -1.0), (3.0, -.2, -1.0), (0, 1.4, -1.0)], [(0, 4.2, .9), (2.0, 4.0, 1.0), (4.0, 3.0, 1.2), (5.2, .5, 1.4), (4.5, -1.9, 1.4), (3.3, -.6, 1.2), (0, 1.0, 1.2)], [(0, 3.8, 3.2), (1.9, 3.6, 3.2), (3.7, 2.5, 3.3), (4.6, .1, 3.4), (4.0, -2.4, 3.2), (3.0, -2.2, 3.0), (0, -1.6, 3.0)]]
FLH, FLHD = _t('#3c1c50', '#7c3c88'), _t('#241038', '#50245c')
X(carved(LH, [LV, LVL, LVD, FLH], lambda i, j: 3 if j >= 4 else 2 if j == 3 else 1 if j == 0 or (j == 2 and i % 2) else 0, 20))
# plates of horn over its snout, each lying on the next
for i, (z, y, w_) in enumerate(((-8.0, 1.75, .8), (-6.7, 2.35, 1.05), (-5.2, 2.55, 1.15), (-3.7, 3.25, 1.35), (-1.9, 4.05, 1.7))): X(carved([[(0, y - .3, z - 1.0), (w_ * .3, y - .4, z - .9), (0, y - .8, z - .8)], [(0, y + .35, z), (w_, y - .25, z + .1), (0, y - .6, z)], [(0, y + 1.1, z + 1.3), (w_ * .8, y + .2, z + 1.2), (0, y - .2, z + 1.0)]], [_t('#24405c', '#7ca4b8'), LVL], lambda a, j, i=i: i % 2, 22))
H(ball((.62, .82, -8.55), (.24, .2, .3), PIT, None, 1))
# eight eyes in two rows, and one long brow over them
for x, y, z, r_, yw in ((2.05, 1.05, -6.3, .42, -42), (2.6, 1.5, -4.95, .56, -40), (3.15, 2.05, -3.3, .82, -34), (3.95, 2.75, -1.35, .62, -34)):
    m = rot(0, yw, 0) @ rot(-4, 0, 0); c = Vector((x, y, z)); H(globe(c, r_, GOLDE, GOLDEL, m @ rot(0, 0, 16))); H(ring(r_ * 1.12, r_ * .3, LVD, tuple(c + m @ Vector((0, 0, -.25 * r_))), m @ rot(90, 0, 0), 9, 5, 24)); H(lid(c, r_, LVL, m, 20, 60, 12, 1.16, 9))
H(tube([(.8, .95, -8.5), (2.0, 1.65, -6.8), (2.9, 2.35, -5.0), (3.9, 3.25, -3.0), (5.2, 4.7, -1.0), (6.0, 6.9, .8)], [.14, .4, .44, .58, .6, .05], LVL, 6, 13, .8, (0, 1, 0), 22))
# teeth: glass, as long as a mast in front, a second row behind
for x, z, L, r_ in ((.45, -8.2, 1.7, .24), (1.2, -7.8, 4.4, .46), (1.85, -6.6, 1.8, .28), (2.15, -5.6, 3.2, .42), (2.55, -4.4, 1.6, .28), (3.0, -3.2, 2.6, .38), (3.7, -1.7, 1.6, .3)): H(fang((x, -.55 - .03 * abs(z + 8), z), (.12, -1, -.1), L, r_, GLASS, (0, 0, .4), 5, 5), mt='c')
# the throat: ring behind ring, and somewhere down there it is day
for i, (z, k, y, c) in enumerate(((-2.6, 3.3, -2.2, AQUA), (-1.6, 2.8, -2.3, AQUAL), (-.6, 2.3, -2.4, AQUA), (.3, 1.8, -2.5, AQUAL))): X(ring(k, .2, c, (0, y, z), rot(82, 0, 0), 16, 4) if i > 1 else locks([(Vector((math.cos(a) * k * 1.05, y + math.sin(a) * k * 1.05, z)), (-math.cos(a), -math.sin(a), -.55), (0, 0, -1), 1.05 if (j + i) % 2 else .7, .62, .1, 0, .5) for j, a in enumerate([(q + .5 * i) / 18 * math.tau for q in range(18)])], [GL(c, AQUAL)]), mt='g'); X(ring(k + .42, .42, FLH if i % 2 else FLHD, (0, y, z + .4), rot(82, 0, 0), 16, 5))
X(lathe([(.02, 0), (3.1, .1), (3.1, -.3), (.02, -.3)], FLHD, 14, (0, -2.4, 1.0), rot(-90, 0, 0))); X(lathe([(.02, .9), (.5, .7), (1.15, .2), (1.2, 0), (.02, 0)], '#58d8bc', 9, (0, -2.5, .8), rot(-90, 0, 0), 24), mt='g')
# ---- the lower jaw is two halves, and between them hangs a sail of skin
JP = [(4.2, -1.9, 1.6), (5.6, -4.4, -.4), (5.9, -6.7, -3.2), (4.8, -8.0, -6.0), (2.9, -8.0, -8.4)]; JL = Limb(JP, [1.55, 1.7, 1.4, 1.0, .1], (0, 1, 0), 1.15, 10)
at_j = at_h; J = lambda T, mt='m': [v.add2('jaw', at_h(s), q) for s, q in (T if isinstance(T, list) else [(T, mt)])]
J(skin_(JL, 0, 1, 8, LV, 10)); J(scales(JL, .02, .9, 9, 6, 1.5, SCT, LVS, -96, 74, .18, 5))
for u, L, r_ in ((.3, 1.6, .28), (.41, 2.8, .4), (.52, 1.6, .28), (.63, 3.4, .42), (.74, 1.8, .28), (.86, 4.4, .46), (.95, 1.8, .26)): p, t = JL.pos(u), JL.frame(u)[0]; up_ = Vector((-.16, 1, -.05)); J(fang(p + up_ * JL.r(u) * .8, up_, L, r_, GLASS, (0, 0, .4), 5, 5), 'c')
for u, L in ((.3, 2.4), (.48, 2.8), (.66, 2.2)): p = JL.pos(u); J(tube([p, p + Vector((.7, -.7, .3)).normalized() * L * .5, p + Vector((.7, -.7, .9)).normalized() * L], [.5, .36, .03], HRN(p, p, L), 5, 4, 1, (0, 0, 1), 28))
U = [.08 + .15 * i for i in range(7)]; MB_ = [JL.pos(u) + Vector((-.4, -.5, 0)) for u in U]; MT = [Vector((0, JL.pos(u).y - 1.5 * math.sin(math.pi * (.1 + .75 * i / 6)), JL.pos(u).z + .3)) for i, u in enumerate(U)]
J(fin(MB_, MT, (MB('#3c1c50', '#7c3488', '#a45ca0'), MB('#0c1c40', '#1c5c84', '#48b8ac')), LVL, .2, .0, (0, -.3, 0), 3, .06, side=(0, 1, 0)))
for i in range(1, 6): a_, b_ = MB_[i], MT[i]; J([(tube([a_.lerp(b_, .25) + UP * .16, a_.lerp(b_, .6) + UP * -.02 , a_.lerp(b_, .95) + UP * .12], [.05, .15, .04], AQUA, 4, 5), 'g')]) # veins of light in it
J(organs([(JL.pos(u) + JL.frame(u)[1] * -JL.r(u) * 0 + Vector((1, -.15, -.1)).normalized() * JL.r(u) * 1.25, (1, -.15, -.1), .34 if k % 2 else .2, 1.4, JL.frame(u)[0]) for k, u in enumerate((.22, .34, .46, .58, .7, .8))], AQUAL)); H(organs([(Vector(((LH[i][3][0] + LH[i][4][0]) / 2 + .12, (LH[i][3][1] + LH[i][4][1]) / 2, LH[i][3][2])), (1, -.1, -.35), .26 if i % 2 else .16) for i in range(1, 6)], AQUAL))
# ---- the crown: horns that have grown for as long as there has been a sea, torn skin between them
HP = [([(1.2, 3.6, 1.4), (2.6, 5.7, 2.8), (3.7, 7.8, 2.8), (3.4, 9.6, 1.2)], .95), ([(2.8, 3.1, 1.6), (5.4, 4.8, 3.2), (7.8, 6.6, 3.2), (8.9, 9.2, 1.4)], 1.2), ([(4.2, 1.7, 1.8), (7.6, 2.4, 3.4), (11.0, 3.7, 3.0), (13.2, 6.8, .8)], 1.3), ([(4.6, -.9, 1.8), (8.2, -1.6, 2.2), (11.0, -1.0, .2), (12.0, 1.2, -3.0)], 1.05)]
HL = []
for P, r0 in HP:
    P = [Vector(p) for p in P]; L = Limb(P, [r0, r0 * .85, r0 * .55, .04], (0, 0, 1), 1, 8); HL.append(L); cl = HRN(P[0], P[-1], (P[-1] - P[0]).length); T = [(tube(P, [r0, r0 * .85, r0 * .55, .04], cl, 8, 12, 1, (0, 0, 1), 34), 'm')] + [(ring(L.r(u) * 1.04, r0 * .13, _t('#5c4c38', '#b09868'), tuple(L.pos(u)), turn_to(L.frame(u)[0]), 8, 4, 30), 'm') for u in (.08, .17, .26, .35, .44)]
    for s, mt in T: both2(v, 'crown', at_h(s), mt)
for a, b, k in ((HL[0], HL[1], .66), (HL[1], HL[2], .64), (HL[2], HL[3], .56)):
    N = 4; Bp = [a.pos(.05).lerp(b.pos(.05), i / N) for i in range(N + 1)]; Tp = [a.pos(k).lerp(b.pos(k), i / N) + Vector((0, 0, 0 if i in (0, N) else .5)) + (a.pos(k) - a.pos(0)).normalized() * (0 if i in (0, N) else (.9, -.6, .7)[i - 1]) for i in range(N + 1)]
    for s, mt in fin(Bp, Tp, MEM, LVL, .1, .34, (0, 0, .3), 3, .04, side=(0, 0, -1), light=(AQUAL, .13), tear=lambda i: (.95, .7, .9, .8)[i % 4]): both2(v, 'crown', at_h(s), mt)
for i in range(4): X(tube([(0, 3.6 + .1 * i, -.2 + 1.0 * i), (0, 5.2 + .5 * i, .5 + 1.2 * i), (0, 6.0 + .75 * i, 1.7 + 1.35 * i)], [.42, .3, .03], HRN(Vector((0, 3.6, 0)), 0, 3.4), 5, 5, .6, (1, 0, 0), 26))
# ---- and then it goes on: arch behind arch, each further away
A1 = Limb([(10, -6, 36), (13, 26, 36), (24, 45, 38), (34, 30, 40), (37, -6, 42)], [8.6, 9.2, 9.4, 8.6, 7.8], (0, 0, -1), 1, 14); A2 = Limb([(-9, -6, 56), (-13, 28, 56), (-24, 48, 58), (-33, 32, 60), (-36, -6, 62)], [7.6, 8.0, 8.0, 7.4, 6.8], (0, 0, 1), 1, 14); A3 = Limb([(12, -5, 78), (17, 28, 78), (28, 47, 80), (37, 30, 82), (40, -5, 84)], [6.4, 6.6, 6.4, 6.0, 5.6], (0, 0, -1), 1, 12)
for sg, L, rows, per, sz, sph in (('archA', A1, 13, 8, 7.4, 11.0), ('archB', A2, 12, 7, 7.2, 10.0), ('archC', A3, 11, 6, 6.4, 8.5)): coil(sg, L, .03, .97, rows, per, sz, 12, 12, 12, 8, sph, 4, 1.4)
A4 = Limb([(-8, -5, 94), (-10, 18, 96), (-16, 32, 100), (-24, 42, 102)], [5.0, 4.6, 3.2, 1.3], (0, 0, 1), 1, 10); coil('fluke', A4, .03, .97, 7, 6, 4.6, 8, 10, 8, 0, 0, 2, .9)
T0 = A4.pos(.97); FT_ = [T0 + Vector(q) for q in ((-16, -8, 2), (-20, 1, 2), (-19, 11, 1), (-12, 18, 0), (-3, 21, 0), (6, 20, 0), (14, 15, 1), (17, 6, 2))]; one(v, 'fluke', fin([T0 + Vector((-.9 + .26 * i, .2, 0)) for i in range(8)], FT_, MEM, LVL, .5, .26, lambda i: Vector((0, 1, 0)), 4, .1, light=(AQUAL, .6)))
# ---- the hole it came out of: broken floor round a black that has no bottom
v.add('body', lathe([(.02, .25), (15.5, .25), (16.5, -.6), (.02, -.6)], PIT, 26, (0, 0, 15), None)); rnd = random.Random(12)
for i in range(18): a = i / 18 * math.tau + rnd.uniform(-.1, .1); r_ = rnd.uniform(16.0, 18.5); w_ = rnd.uniform(5, 8.5); v.add('body', rock((math.sin(a) * r_, .5, 15 + math.cos(a) * r_), (w_, rnd.uniform(3.0, 6.0), rnd.uniform(4, 6.5)), _t('#243440', '#5c7c88'), i, 12, rot(rnd.uniform(-24, 10), math.degrees(a), rnd.uniform(-12, 12))))
v.add('body', ring(15.4, .32, AQUA, (0, .5, 15), None, 26, 4), 'g')
out['Leviathan'] = v
