"""The Rampage: everything here runs downhill, and at the bottom stands the ram that butts it all back up. Run from creatures_marble2.py."""
r_ = Asset('Rampage').seg('body', (0, 26, 6)).seg('head', (0, 40, -10), 'body').seg('jaw', (0, 32.5, -21.5), 'head').seg('bell', (0, 25.5, -17.5), 'body').seg('tail', (0, 34, 25), 'body').seg2('ear', (6.2, 42, -14.5), 'head').seg2('horn', (4.5, 47, -14), 'head')
for a, h, k in (('F', (8.2, 19, -6.5), (8.6, 10.2, -7.4)), ('B', (8.2, 20, 19.5), (8.8, 11, 16.8))): r_.seg2('leg' + a, h).seg2('shin' + a, k, 'leg' + a)
FLC, FLCD, FACE, FACED, HOOF = grain('#b48448', '#fcdca4', .35), grain('#7c4c28', '#bc8450', .35), _t('#33201e', '#86543c'), _t('#241618', '#5c3830'), _t('#7c1c1c', '#e4543c')
core = blob([ball((0, 31, -4), (14, 14.6, 11.6), FLCD), ball((0, 32, 10), (15, 14.4, 14), FLCD), ball((0, 32.5, 19), (13, 12.8, 9.4), FLCD), ball((0, 38, -8), (9.4, 9.4, 8), FLCD)], 1.1, 1300, 2); r_.add('body', core)
# the fleece is wood shavings, every one of them rolled up
def coat(sg, sh, n, k, seed, keep=lambda p, nn: True, gap=1.55, w=.95):
    bm = sh.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); q = random.Random(seed); fs = [f for f in bm.faces]; ws = [f.calc_area() for f in fs]; P = []; tries = 0
    while len(P) < n and tries < n * 60:
        tries += 1; f = q.choices(fs, ws)[0]; a, b = sorted((q.random(), q.random())); v = [x.co for x in f.verts]; p, nn = Vector(R(v[0] * a + v[1] * (b - a) + v[2] * (1 - b))), Vector(R(f.normal)); r = k * q.uniform(.8, 1.2)
        if not keep(p, nn) or any((p - o).length < (r + ro) * gap * .5 for o, ro in P): continue
        P.append((p, r)); d = (nn + Vector((q.uniform(-.35, .35), q.uniform(-.15, .4), q.uniform(-.35, .35)))).normalized(); cs = [(FLC, FLCD, FLCD), (FLCD, FLC, FLC), (FLC, WALNUT, BEECHD)][q.choices((0, 1, 2), (5, 2, 2))[0]]
        s = curl(p + nn * r * .12, r, r * w, d, (0, 1, 0), 1.5, cs, .19, 13, q.uniform(0, 6.28))
        for v_ in s.bm.verts: # pulled out in the middle like a rose
            x = Vector(R(v_.co)) - p; h = x.dot(d); rr = (x - d * h).length; v_.co = B(p + x + d * (1 - rr / r) * r * .4)
        s.bm.normal_update(); r_.add(sg, s)
    bm.free()
coat('body', core, 92, 4.1, 5, lambda p, nn: not (p.z < -13 and p.y > 41) and not (p.y < 20 and abs(p.x) < 9), 1.3, .8)
# head: long, dark, lowered
hd = blob([ball((0, 41.5, -14.5), (6.6, 6.2, 6.2), FACE), tube([(0, 42, -14), (0, 39.5, -20), (0, 34.5, -25.5), (0, 30.6, -28.6)], [6.2, 5.4, 4.0, 3.3], FACE, 14, 12, .92, (1, 0, 0)), ball((0, 31.2, -28.2), (3.7, 2.7, 3.2), FACED), tube([(0, 38, -8), (0, 41, -13)], [6.4, 5.8], FACE, 12, 2)], .5, 1700, 2); r_.add('head', hd)
r_.add('jaw', blob([tube([(0, 33, -20.5), (0, 29.8, -25), (0, 28.2, -27.8)], [3.3, 2.6, 2.1], FACED, 10, 6, .7, (1, 0, 0))], .4, 320, 1))
r_.add('head', tube([(-3.1, 30.4, -28.4), (-1.6, 29.4, -30.4), (0, 29.8, -31.0), (1.6, 29.4, -30.4), (3.1, 30.4, -28.4)], [.12, .26, .2, .26, .12], INKM, 5, 10))
for q, s in ((1, 'R'), (-1, 'L')):
    r_.add('head', ball(both(q, (1.5, 32.3, -30.7)), (.8, .5, .5), INKM, rot(20, 0, q * 34), 2)) # nostrils
    e = Vector(both(q, (4.7, 40.6, -19.2))); m = rot(10, -q * 40, 0); r_.add('head', ball(tuple(e), (2.1, 1.9, 1.6), SUNY, m, 2), 'c'); r_.add('head', ball(tuple(e + m @ Vector((0, 0, -.66))), (1.5, 1.35, 1.1), '#e88a14', m, 2), 'g'); r_.add('head', box(tuple(e + m @ Vector((0, 0, -1.66))), (2.0, .62, .5), INKM, m, .14)); put(r_, 'head', window(tuple(e), 2.05, (q * .1 - .1, .5, -.85), .15)) # a ram's pupil lies flat
    r_.add('head', tube([both(q, (2.1, 41.4, -22.6)), both(q, (4.7, 42.6, -21.2)), both(q, (7.0, 42.2, -17.4))], [.5, 1.1, .6], FACED, 8, 8, .8, (0, 0, 1)))
    er = Limb([both(q, (5.6, 42.4, -14.2)), both(q, (9.6, 40.4, -14.8)), both(q, (13.2, 36.6, -16.4))], [1.2, 2.1, .3], (0, .4, 1), .4, 10); r_.add('ear' + s, er.band(0, 1, FACE, 8, 0, 1, True)); r_.add('ear' + s, stroke([(-.9, 0), (0, 0), (.9, 0)], [.1, .8, .1], Look(er.pos(.55), (0, 0, 0)), tree_of(er.band(0, 1, FACE, 8, 0, 1, True)), PINKW, .1) if 0 else ball(both(q, (10.0, 39.7, -15.5)), (2.6, .9, .3), PINKW, rot(0, -q * 12, -q * 38), 2))
# the horns: two loops of the track, open towards the inside, so that marbles stay in by speed alone
def horn(q):
    A, E1, C = Vector((.6 * q, 0, -.8)), Vector((.8 * q, 0, .6)), Vector((q * 16.6, 41.5, -3.6)); f0, tr = math.radians(20), 1.63; N = 46; P, U = [], []
    for i in range(N + 1):
        u = i / N; f = f0 + u * tr * math.tau; r = 16.6 - 6 * u ** 1.15; o_ = -E1 * math.cos(f) + Vector((0, 1, 0)) * math.sin(f); P.append(C + o_ * r + A * (2 + 17.5 * u ** .9)); U.append(-o_)
    return P, U
for q, s in ((1, 'R'), (-1, 'L')):
    P, U = horn(q); g_ = gutter(P, 6.2, 2.4, BEECH, SUNY, n=46, th=.9, ups=U, deep=.5, under=TOM); r_.add('horn' + s, g_)
    for i in range(3, 46, 6): # yellow clamps
        t_ = (P[i + 1] - P[i - 1]).normalized(); sd = t_.cross(U[i]).normalized(); v = sd.cross(t_); r_.add('horn' + s, box(tuple(P[i] - v * .6), (7.1, 1.4, 1.6), SKYB, Matrix((sd, v, -t_)).transposed(), .22))
    t_ = (P[-1] - P[-3]).normalized(); adds(r_, 'horn' + s, funnel(tuple(P[-1] - t_ * 1.2 + U[-1] * 1.6), 3.7, 5.4, SUNY, TOM, BEECHD, 14, .62, turn_to(t_)))
    t0 = (P[1] - P[0]).normalized(); o0 = P[0] + U[0] * .9; r_.add('head', tube([both(q, (3.4, 41, -12)), tuple(o0 - t0 * 3), tuple(o0)], [5.4, 4.6, 3.9], FACE, 14, 4, 1, (1, 0, 0))); adds(r_, 'horn' + s, turned([(3.6, -2.4), (4.7, -2.0), (5.2, 1.2), (4.6, 1.9), (3.4, 1.9), (.02, .6)], [(0, SUNY), (1, TOM), (2, SUNY)], 18, tuple(o0), turn_to(t0), 30))
    for i in range(4): u = (i + .5) / 4; k_ = u * 46; p = P[int(k_)] + U[int(k_)] * 2.95; nm = f'm{i}' + s; r_.seg(nm, tuple(p), 'horn' + s); put(r_, nm, marble(tuple(p), 2.4, ('blue', 'sun', 'sea', 'violet')[i] if q > 0 else ('green', 'rose', 'sun', 'blue')[i], None, True, 6, shine=False))
JW, JD = Vector((0, 45.4, -19.2)), Vector((0, .5, -1)).normalized() # the one marble it never lets go
r_.add('head', ring(3.3, .8, SUNY, tuple(JW), turn_to(JD), 20, 6)); put(r_, 'head', marble(tuple(JW + JD * .3), 3.2, 'red', swirl(JD, 20), rows=8))
# bell and collar
adds(r_, 'body', turned([(9.2, -1.5), (10.4, -1.3), (10.4, 1.3), (9.2, 1.5)], [(0, TOM)], 22, (0, 34.2, -12.6), rot(-52, 0, 0), 30))
for k in range(9): a = math.radians(-80 + 20 * k); m = rot(-52, 0, 0); r_.add('body', ball(tuple(Vector((0, 34.2, -12.6)) + m @ Vector((math.sin(a) * 10.4, 0, -math.cos(a) * 10.4))), .8, SUNY, None, 1), 'c')
put(r_, 'bell', [(x, 'c') for x in bell_((0, 26.2, -19.2), 4.6, rot(-6, 0, 0), 16)])
for a, zt in (('F', -6.5), ('B', 19.5)):
    for q, s in ((1, 'R'), (-1, 'L')):
        b_ = a == 'B'; H, K, F_ = Vector(both(q, (8.2, 21, zt))), Vector(both(q, (8.8, 11, zt - (2.7 if b_ else .9)))), Vector(both(q, (8.8, 2.6, zt + (.4 if b_ else -.6))))
        th = blob([ball(tuple(H), (4.9, 6.2, 5.4), FLCD), ball(tuple(H.lerp(K, .5)), (4.1, 5.2, 4.3), FLCD)], .6, 300, 2); r_.add('leg' + a + s, th); coat('leg' + a + s, th, 9, 3.1, 20 + q + 3 * b_, lambda p, nn: p.y < 24 and nn.y < .75, 1.3, .8); r_.add('leg' + a + s, tube([tuple(H.lerp(K, .6)), tuple(K)], [3.2, 2.7], FACE, 10, 2, 1, V3))
        r_.add('shin' + a + s, ball(tuple(K), 2.9, FACE, None, 2)); r_.add('shin' + a + s, tube([tuple(K), tuple(K.lerp(F_, .5)), tuple(F_)], [2.6, 2.1, 2.5], FACE, 10, 5, 1, V3))
        for x in (-1, 1): r_.add('shin' + a + s, plate([(-1.65, 0), (1.65, 0), (1.35, 3.0), (-1.35, 3.0)], 5.6, HOOF, rot(0, 0, 0), (F_.x + x * 1.75, 0, F_.z - .9), .12))
        adds(r_, 'shin' + a + s, turned([(2.4, -.7), (3.1, -.5), (3.1, .5), (2.4, .7)], [(0, SUNY)], 14, (F_.x, 3.7, F_.z), None, 30))
tl = blob([ball((0, 36, 28.5), (3.6, 4.4, 3.6), FLCD), ball((0, 33, 30.4), (2.9, 3.8, 2.7), FLCD)], .6, 240, 2); r_.add('tail', tl); coat('tail', tl, 7, 2.9, 40, lambda p, nn: nn.z > -.3, 1.3, .8)
out['Rampage'] = r_
