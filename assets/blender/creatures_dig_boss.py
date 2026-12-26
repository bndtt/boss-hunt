"""The Hydraulic Hydra: rules the Big Dig. Take one arm off it and it orders two. Run from creatures_dig2.py."""
MACH = _t('#b46804', '#f4b81c') # a third darker than the other yellow: nothing else here stands so much in the sun
y = Asset('HydraulicHydra'); BUCK, GUM, TNG = _t('#4c1420', '#8c2c38'), _t('#5c1828', '#a83c48'), _t('#b83460', '#ff7ca0')
PITCH = tracks(y, 'track', [14.6], 5.3, -9.5, 12.5, 4.6, 8.2, 10, TAR, TARL, ORNG, MACH, None)
y.seg('base', (0, 6, 1.5)).seg('house', (0, 10.5, 2.0), 'base').seg('tail', (0, 13.5, 15), 'house')
for q in (1, -1): # the frames of the tracks
    y.add('base', box((q * 14.6, 5.3, 1.6), (6.0, 5.6, 21), ORNG, None, .5), 'c'); y.add('base', box((q * 18.75, 5.3, 1.6), (.5, 3.4, 15), ORNGD, None, 0)); adds(y, 'base', hazard((q * 19.05, 5.3, 1.6), 14, 2.2, rot(0, -90 * q, 0), (TAR, CREAM), 12, .05, q))
    for i in range(4): y.add('base', lathe([(.02, -4.3), (1.5, -4.3), (1.5, 4.3), (.02, 4.3)], MACHD, 9, (q * 14.6, 1.9, -5.4 + i * 4.7), rot(0, 0, 90), 30))
y.add('base', box((0, 6.4, 1.5), (23, 3.6, 13), TARL, None, .4)); y.add('base', lathe([(.02, 7.6), (9.4, 7.6), (9.6, 8.4), (9.0, 9.2), (9.0, 10.6), (.02, 10.6)], TAR, 26, (0, 0, 2), None, 30)); [y.add('base', ball((math.cos(a) * 9.3, 9.0, 2 + math.sin(a) * 9.3), .6, STEEL, None, 1), 'c') for a in [i / 14 * math.tau for i in range(14)]]
# ---- the house: engine, larder and belly
HS = lambda w, z0, z1, h, c: [Vector(p) for p in ((w, h, z0 + c), (w, h, z1 - c), (w - c, h, z1), (c - w, h, z1), (-w, h, z1 - c), (-w, h, z0 + c), (c - w, h, z0), (w - c, h, z0))]
y.add('house', loft([HS(11.6, -8.6, 13.5, 10.6, 3), HS(13.4, -9.8, 15.4, 12.6, 3.4), HS(13.4, -9.8, 15.4, 17.6, 3.4), HS(11.4, -7.4, 14.4, 21.6, 3.2), HS(9.4, -4.6, 13.0, 23.0, 3)], MACH, 32), 'c')
y.add('house', loft([HS(13.65, -10.05, 15.65, 13.2, 3.5), HS(13.65, -10.05, 15.65, 14.9, 3.5)], ORNG, 32), 'c'); y.add('house', box((0, 14.6, 16.6), (19, 6.4, 3.4), CONC, None, .8)); adds(y, 'house', hazard((0, 14.6, 18.3), 17, 2.0, rot(0, 180, 0), (TAR, CREAM), 14, .06))
for q in (1, -1):
    [y.add('house', box((q * 13.46, 16.7, -3 + i * 2.1), (.3, 2.6, 1.1), TAR)) for i in range(6)]; [y.add('house', box((q * 8.9, 16.0 + i * 1.05, -9.75 + max(0, i - 1) * .55), (4.4, .5, .5), TAR)) for i in range(4)]
    y.add('house', tube([(q * 8.4, 21, 11), (q * 8.4, 28, 11.2), (q * 8.6, 31.5, 12.6)], [1.25, 1.2, 1.4], TARL, 10, 6, 1, (1, 0, 0)), 'c'); y.add('house', tube([(q * 8.4, 24, 11), (q * 8.4, 27.6, 11.1)], [1.75, 1.75], STEEL, 10, 1, 1, (1, 0, 0)), 'c')
    y.add('house', tube([(q * 12.6, 21.4, -3), (q * 12.6, 24, -3), (q * 12.4, 24, 12), (q * 12.4, 21.4, 12)], [.22] * 4, CREAM, 5, 9, 1, (1, 0, 0))); [y.add('house', rod((q * 12.5, 20.6, zz), (q * 12.5, 24, zz), .2, CREAM, 5)) for zz in (2, 7)]
    L0, L1 = Vector((q * 14.0, 9.4, 7.5)), Vector((q * 13.7, 18.4, 7.5)); [y.add('house', strut(L0 + Vector((0, 0, d)), L1 + Vector((0, 0, d)), .3, CREAM)) for d in (0, 2.6)]; [y.add('house', strut(L0.lerp(L1, (i + .5) / 6), L0.lerp(L1, (i + .5) / 6) + Vector((0, 0, 2.6)), .26, CREAM)) for i in range(6)] # climb aboard
# the cab sits where its heart should be. The seat has been empty for years
y.add('house', box((0, 15.9, -10.2), (9.4, 8.6, 5.0), ORNG, None, .9), 'c'); y.add('house', box((0, 16.9, -12.68), (7.4, 5.0, .3), GLASS), 'c'); y.add('house', _shape(outward([[Vector((-x, h, -12.9)) for x, h in P] for P in ([(-2.9, 14.7), (-1.5, 14.7), (.7, 19.2), (-.7, 19.2)], [(-.7, 14.7), (-.1, 14.7), (2.1, 19.2), (1.5, 19.2)])], (0, 17, 50)), GLASSL)); y.add('house', box((0, 12.9, -12.7), (6.8, 1.0, .3), TAR)); y.add('house', box((0, 20.6, -10.2), (10, .9, 5.8), CREAM, None, .3), 'c')
for q in (1, -1): put(y, 'house', headlamp((q * 6.3, 12.0, -10.1), 1.15, None, TARL, LAMPW)); y.add('house', box((q * 4.76, 16.9, -10.4), (.2, 4.6, 3.4), GLASS), 'c')
put(y, 'house', beacon((3.2, 21.0, -10), 1.5))
y.add('tail', girder([(0, 13, 15), (0, 13.6, 21), (0, 18, 26.5)], [5, 4.4, 3], [4, 3.4, 2.6], ORNG, 6), 'c'); put(y, 'tail', pin((0, 13.4, 16.5), 1.6, 6.4, TARL)); y.add('tail', plate([(24.6, 16.4), (27.4, 19.6), (31, 18.4), (33, 13.6), (32.2, 7.6), (30.4, 12.6), (27.6, 14.6)], 1.8, STEEL, YZ), 'c') # the ripper

def neck(n_, B_, V_, K_, H_, col, w, parent='house', dark=TARL):
    """Boom and stick of one head: segments boom<n>, stick<n>. V_ = the bend of the boom."""
    B_, V_, K_, H_ = Vector(B_), Vector(V_), Vector(K_), Vector(H_); s = (K_ - B_).cross(H_ - K_).normalized(); s = s if s.x > 0 else -s; Mx = Matrix((s, Vector((0, 1, 0)), s.cross(Vector((0, 1, 0))))).transposed()
    y.seg('boom' + n_, tuple(B_), parent).seg('stick' + n_, tuple(K_), 'boom' + n_); y.add('boom' + n_, girder([B_, B_.lerp(V_, .55) + (V_ - (B_ + K_) / 2) * .12, V_, V_.lerp(K_, .55) + (V_ - (B_ + K_) / 2) * .08, K_], [w * 1.25, w * 1.15, w * 1.05, w * .95, w * .9], [w * 1.0, w * 1.5, w * 1.6, w * 1.25, w * .8], col, 10, tuple(s)), 'c')
    d = (H_ - K_).normalized(); T_ = K_ - d * w * 1.5 + Vector((0, w * .2, 0)); y.add('stick' + n_, girder([T_, K_ + Vector((0, w * .25, 0)), K_.lerp(H_, .5) + Vector((0, w * .12, 0)), H_], [w * .7, w * .8, w * .75, w * .7], [w * .5, w * 1.35, w * 1.1, w * .7], col, 8, tuple(s)), 'c')
    put(y, 'boom' + n_, pin(tuple(B_), w * .52, w * 1.7, dark, Mx)); put(y, 'stick' + n_, pin(tuple(K_), w * .42, w * 1.35, dark, Mx)); up = (V_ - (B_ + K_) / 2).normalized()
    put(y, 'boom' + n_, piston(V_.lerp(K_, .12) + up * w * .85, K_.lerp(T_, .92) + up * w * .12, w * .27, dark, .5)); put(y, 'stick' + n_, piston(K_.lerp(H_, .16) + Vector((0, w * .85, 0)), K_.lerp(H_, .9) + Vector((0, w * .8, 0)), w * .2, dark, .55))
    for e in (.42, -.42): P_ = [B_.lerp(V_, .5), V_, V_.lerp(K_, .6)]; y.add('boom' + n_, tube([p + s * w * e * 1.45 - up * w * .2 for p in P_] + [K_ + s * w * e * 1.5 + d * w * .9 - Vector((0, w * .5, 0))], [w * .085] * 4, TAR, 5, 10))
    return s
def jaws(col, W, teeth=5, tongue=True, brow=16): # a bucket and its thumb: two halves of one mouth, the hinge at 0
    UP = [(1.6, -.8), (2.0, 3.2), (-1.6, 6.2), (-7, 6.4), (-11, 4.0), (-13.4, .9)]; o = [(strip([(0, h, z_) for z_, h in UP], [W, W, W * 1.03, W * 1.06, W * 1.1, W * 1.12], 1.1, col, (1, 0, 0), 14, 50), 'c')]; UPC = catmull([(z_, h, 0) for z_, h in UP], 14)
    o.append((strip([(0, h * .86 - .3, z_ * .93 - .2) for z_, h in UP[1:]], [W * .92] * 5, .3, BUCK, (1, 0, 0), 9, 50), 'm'))
    for q in (1, -1): o.append((plate([(p.x, p.y) for p in UPC] + [(-11.4, .2), (-6, 1.6), (-1.2, .2)], .9, col, YZ, (q * W * .52, 0, 0)), 'c')); o.append((box((q * W * .575, 3.4, -5.4), (.5, 2.0, 5.4), CREAM, rot(6, 0, 0), .1), 'm'))
    for i in range(teeth): x = (i - (teeth - 1) / 2) * W / (teeth - .55) * .98; o.append((tooth((x, 1.1, -13.0), W * .15, 3.6, rot(-22, 0, 0)), 'c'))
    for q in (1, -1): o += headlamp((q * W * .3, 7.6, -6.6), W * .15, rot(-6, -q * 6, 0), TARL, LAMPW, q * brow, 1.5)
    LOW = [(1.2, -1.4), (-2.6, -3.6), (-7.6, -4.2), (-11.2, -2.6)]; j = [(strip([(0, h, z_) for z_, h in LOW], [W * .82, W * .84, W * .86, W * .84], 1.1, col, (1, 0, 0), 8, 50), 'c'), (strip([(0, h + .75, z_) for z_, h in LOW], [W * .7] * 4, .3, BUCK, (1, 0, 0), 6, 50), 'm')]
    for q in (1, -1): j.append((plate([(1.2, -1.6), (1.4, .2), (-2.4, -1.9), (-7.4, -2.6), (-10.8, -1.4), (-11.4, -2.8), (-7.6, -4.6), (-2.6, -4.0)], .8, col, YZ, (q * W * .41, 0, 0)), 'c'))
    for i in range(teeth - 1): x = (i - (teeth - 2) / 2) * W * .82 / (teeth - 1.4); j.append((tooth((x, -2.5, -11.0), W * .13, 3.0, rot(34, 0, 0)), 'c'))
    if tongue: j.append((strip([(0, -1.6, 0), (0, -2.7, -4), (0, -2.4, -9), (0, -2.6, -13), (0, -5.2, -15.4), (0, -7.4, -15.2)], [W * .3, W * .36, W * .4, W * .42, W * .36, W * .16], .8, TNG, (1, 0, 0), 14, 60), 'm'))
    return o, j
aim = lambda yaw, pit, roll=0: rot(0, yaw, 0) @ rot(pit, 0, 0) @ rot(0, 0, roll)
# ---- the first head: yellow, and it does the talking
HC = Vector((0, 49.5, -8.5)); neck('C', (0, 21, 3), (0, 38, 13.5), (0, 55, 8), HC, MACH, 6.2); up_, lo_ = jaws(MACH, 14); M = aim(0, -9); y.seg('headC', tuple(HC), 'stickC').seg('jawC', tuple(HC), 'headC'); put(y, 'headC', place(up_, HC, M, 1.05)); put(y, 'jawC', place(lo_, HC, M @ rot(-9, 0, 0), 1.05)); put(y, 'headC', pin(tuple(HC), 1.9, 13.4, TARL))
# ---- the second: blue, all fingers
HL = Vector((-31, 45, -9)); neck('L', (-7, 21, 4), (-19.5, 37, 13), (-26, 54, 6), HL, SKYB, 4.9); y.seg('headL', tuple(HL), 'stickL'); M = aim(-22, -12)
put(y, 'headL', place([(lathe([(.02, 2), (2.6, 2), (3.4, .6), (4.4, -1), (4.6, -3), (3.6, -4.2), (.02, -4.2)], SKYD, 16, (0, 0, 0), rot(-90, 0, 0) @ rot(180, 0, 0), 35), 'c'), (lathe([(.02, 4.3), (3.0, 4.2), (3.4, 3.4), (.02, 3.4)], GUM, 14, (0, 0, 0), rot(-90, 0, 0), 35), 'm')] + [t for q in (1, -1) for t in headlamp((q * 2.5, 4.9, -1.6), 1.6, rot(0, -q * 6, 0), TARL, LAMPW, q * 16, 1.3)], HL, M))
for i, n_ in enumerate('ABCDE'):
    a = math.radians(i * 72 + 36); o_ = Vector((math.sin(a), math.cos(a), 0)); P = [o_ * 3.6 + Vector((0, 0, -2)), o_ * 7.4 + Vector((0, 0, -4.2)), o_ * 8.0 + Vector((0, 0, -9.4)), o_ * 5.2 + Vector((0, 0, -14))]; sd = Vector((o_.y, -o_.x, 0)); y.seg('claw' + n_, tuple(HL + M @ P[0]), 'headL')
    put(y, 'claw' + n_, place([(girder(P[:3] + [P[2].lerp(P[3], .5) + o_ * .5], [3.4, 3.4, 3.0, 2.4], [1.7, 1.9, 1.7, 1.2], SKYB, 7, tuple(sd)), 'c'), (girder([P[2].lerp(P[3], .4) + o_ * .4, P[3]], [2.7, .5], [1.5, .4], STEEL, 2, tuple(sd)), 'c')] + pin(tuple(P[0] + o_ * .4), .85, 4.2, TARL, Matrix((sd, o_, sd.cross(o_))).transposed(), 8), HL, M))
# ---- the third: orange, bites through anything
HB = Vector((20.5, 38.5, -12.5)); neck('B', (7, 20, 2), (15.5, 32, 11), (20, 47.5, 4.5), HB, ORNG, 4.4); y.seg('headB', tuple(HB), 'stickB').seg('jawB', tuple(HB), 'headB'); M = aim(10, -10)
UPB = [(2.4, -.4), (2.6, 3.4), (-1.4, 5.8), (-6.4, 6.0), (-10.8, 3.8), (-13.4, -.6), (-13.8, -4.2), (-11.4, -2.4), (-9.0, -.6), (-7.6, -1.4), (-5.6, .2), (-4.0, -.8), (-2.0, .4)]; LOB = [(2.0, -1.0), (-1.4, .2), (-3.2, -1.0), (-4.8, -.4), (-6.8, -2.0), (-8.2, -1.2), (-10.6, -3.0), (-9.6, -5.0), (-5.6, -5.8), (-1.4, -5.0), (1.6, -3.4)]
put(y, 'headB', place([(plate(UPB, 4.6, ORNG, YZ, (0, 0, 0), .16), 'c'), (plate([(z_ * .8 - 1.0, h * .5 + 2.2) for z_, h in UPB[:6]] , 5.0, ORNGD, YZ), 'm')] + [t for q in (1, -1) for t in headlamp((q * 2.9, 5.0, -3.6), 1.7, rot(0, -q * 14, 0), TARL, LAMPW, q * 18, 1.3)], HB, M, 1.2)); put(y, 'jawB', place([(plate(LOB, 3.6, STEEL, YZ, (0, 0, 0), .16), 'c')], HB, M @ rot(-12, 0, 0), 1.2)); put(y, 'headB', pin(tuple(HB), 1.5, 6.4, TARL))
# ---- the fourth never had a head. It has a ball
J0, J1 = Vector((3, 22, 11)), Vector((35.5, 63, 3)); y.seg('jib', tuple(J0), 'house').seg('rope', tuple(J1), 'jib').seg('ball', (J1.x, 41, J1.z), 'rope'); adds(y, 'jib', lattice(J0, J1, 5.2, 11, .8, SIGN, CREAM, 2.4, V3, True, False, 1.1)); put(y, 'jib', pin(tuple(J0), 2.0, 7, TARL)); y.add('jib', lathe([(.02, -.9), (1.6, -.9), (2.1, -.5), (1.7, 0), (2.1, .5), (1.6, .9), (.02, .9)], MACH, 14, tuple(J1), rot(90, 0, 0), 30), 'c'); put(y, 'jib', beacon(tuple(J1 + Vector((.6, 1.6, 0))), 1.3, LAMPR))
BT = Vector((J1.x + 1.9, 33.4, J1.z)); y.add('rope', strut(J1 + Vector((1.9, 0, 0)), BT + Vector((0, 7.4, 0)), .5, TAR)); y.segs['ball']['pivot'] = tuple(BT + Vector((0, 7.4, 0)))
y.add('ball', ring(1.5, .45, STEEL, tuple(BT + Vector((0, 6.6, 0))), rot(90, 0, 0), 12, 6), 'c'); y.add('ball', lathe([(.02, 2), (2.2, 1.6), (2.4, .2), (3.4, -.6)], TARL, 14, tuple(BT + Vector((0, 4.4, 0))), None, 30)); BA = ball(tuple(BT - Vector((0, 1.6, 0))), 6.6, _t('#1c2230', '#747c90'), None, 3); y.add('ball', BA, 'c'); tb = tree_of(BA); q_ = random.Random(6)
for i, (yaw, pit, r, col) in enumerate(((-24, 16, 1.15, MACH), (30, -8, 1.3, SKYB), (0, -30, .95, PINK), (70, 20, 1.2, LIME), (-74, -8, 1.3, CREAM), (150, 6, 1.4, ORNG), (205, -20, 1.2, TEAL))):
    L_ = Look(tuple(BT - Vector((0, 1.6, 0))), yaw, pit); y.add('ball', paint([(math.cos(t) * r * k, math.sin(t) * r * k) for t, k in [(k / 18 * math.tau, 1.25 if k % 3 == 0 else .82) for k in range(18)]], L_, tb, col, .1, 1.4)); [y.add('ball', paint([(math.cos(a) * r * 1.75 + dx, math.sin(a) * r * 1.75 + dy) for dx, dy in circle(6, r * .2)], L_, tb, col, .1, 1.4)) for a in (.4 + i, 2.2 + i, 4.4 + i)] # a little of everything it has met
# ---- and the two it walks on: down on the ground, still chewing
for q, sg, col in ((1, 'R', LIME), (-1, 'L', PINK)):
    HP_, KN, FT = Vector((q * 10.5, 17, -6)), Vector((q * 22.5, 29, -12.5)), Vector((q * 25.5, 7.2, -23)); w = 4.6; y.seg('leg' + sg, tuple(HP_)).seg('shin' + sg, tuple(KN), 'leg' + sg); s = (KN - HP_).cross(FT - KN).normalized(); s = s if s.x > 0 else -s; Mx = Matrix((s, Vector((0, 1, 0)), s.cross(Vector((0, 1, 0))))).transposed(); V_ = (HP_ + KN) / 2 + Vector((-q * 1.5, 5.4, 1.2))
    y.add('leg' + sg, girder([HP_, V_, KN], [w * 1.2, w * 1.1, w * .95], [w * 1.1, w * 1.6, w * .8], col, 9, tuple(s)), 'c'); T_ = KN + (KN - FT).normalized() * w * 1.3; y.add('shin' + sg, girder([T_, KN, KN.lerp(FT, .55), FT], [w * .8, w * .9, w * .85, w * .8], [w * .5, w * 1.4, w * 1.1, w * .7], col, 8, tuple(s)), 'c')
    put(y, 'leg' + sg, pin(tuple(HP_), 2.4, 7.4, TARL, Mx)); put(y, 'shin' + sg, pin(tuple(KN), 2.0, 6.2, TARL, Mx)); put(y, 'leg' + sg, piston(V_ + Vector((-q * .6, w * .9, 0)), T_.lerp(KN, .15) + Vector((-q * .4, .3, 0)), 1.2, TARL, .5)); put(y, 'shin' + sg, piston(KN.lerp(FT, .15) + Vector((0, 1.0, -3.0)), KN.lerp(FT, .86) + Vector((0, 1.2, -3.2)), .95, TARL, .55))
    BK = [(3.4, 5.2), (-1.0, 8.6), (-5.4, 7.2), (-7.4, 3.6), (-6.2, .9), (-2.6, .5)]; PB = catmull([(a, b, 0) for a, b in BK], 12); W = 11.5; o = [(strip([(0, b, a) for a, b in BK], [W] * 6, 1.1, col, (1, 0, 0), 12, 50), 'c'), (strip([(0, b * .9 + .3, a * .84 + .3) for a, b in BK], [W * .9] * 6, .3, BUCK, (1, 0, 0), 9, 50), 'm')] + [(plate([(p.x, p.y) for p in PB] + [(1.0, 1.8), (3.0, 3.4)], .9, col, YZ, (e * W * .5, 0, 0)), 'c') for e in (1, -1)]
    o += [(tooth(((i - 1.5) * W / 3.6, 1.1, -3.0), 1.9, 3.8, rot(0, 180, 0) @ rot(-14, 0, 0)), 'c') for i in range(4)] + [t for e in (1, -1) for t in headlamp((e * W * .27, 8.1, -5.6), 1.7, rot(14, -e * 6, 0), TARL, LAMPW, e * 16, 1.3)]
    put(y, 'shin' + sg, place(o, (FT.x, 0, FT.z), rot(0, -q * 8, 0))); put(y, 'shin' + sg, pin(tuple(FT + Vector((0, .3, 0))), 1.6, 6.0, TARL, Mx))
resize(y, list(y.order), .95, (0, 0, 0), (0, 0, 0)); print('track pitch', PITCH * .95, TRACK); out['HydraulicHydra'] = y
