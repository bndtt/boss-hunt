# The Night Post's boss; creatures_post2.py runs this file with everything it has imported.
# ------------------------------------------------------------------ Return to Sender: the moth that circled the last lit window until the light went out. Now it carries the light itself,
# and every letter that never arrived is sewn into its wings
b = Asset('ReturnSender').seg('thorax', (0, 38, 1)).seg('head', (0, 44.6, -3.4), 'thorax').seg2('quill', (1.9, 48.4, -4.4), 'head').seg('abdA', (0, 33.4, 2.4), 'thorax').seg('abdB', (0, 25.4, 4.2), 'abdA').seg('abdC', (0, 18.4, 5.0), 'abdB').seg2('fore', (3.4, 39.6, 1.6), 'thorax').seg2('hind', (3.0, 36.0, 2.4), 'thorax').seg2('trainA', (15.8, 16.8, 1.6)).seg2('trainB', (17.4, 8.6, .8)).seg('lamp', (0, 31.2, -11.0), 'thorax').seg2('gripA', (2.4, 37.4, -4.4), 'thorax').seg2('gripB', (2.6, 34.4, -3.6), 'thorax').seg2('eye', (2.3, 45.4, -5.6), 'head')
for q in 'RL': b.segs['trainA' + q]['parent'], b.segs['trainB' + q]['parent'] = 'hind' + q, 'trainA' + q
VLV, VLV2, FUZ, FUZ2 = _t('#1a2050', '#5064b4'), _t('#0e1236', '#303e88'), _t('#b48c60', '#fff0d0', .34), _t('#8a5c3c', '#e0b080', .36)
O_ = Vector((3.4, 38.6, 1.8))
def W(u, v, lift=0.0): return O_ + Vector((u, v, -.0062 * u * u + .1 * v - lift)) # the wings bend forward a little, round whoever stands before them
FO = [(-.6, -2.6), (1.0, 2.6), (8, 9.4), (17, 15.8), (27, 21.6), (35, 25.0), (39.6, 25.2), (41.4, 22.4), (40.4, 18.0), (37.6, 12.6), (36.2, 7.0), (33.8, 1.6), (28.6, -2.2), (20, -3.6), (10, -3.6)]
HI = [(-.8, -2.2), (10, -3.2), (21, -3.4), (28.4, -4.4), (31.0, -8.6), (30.0, -14.0), (26.0, -18.6), (20.4, -21.2), (16.4, -23.6), (12.6, -23.4), (9.0, -19.0), (5.0, -12.4), (1.2, -7.2)]
def membrane(o, lift, thick, col, colb, fine=3.4):
    """One wing: its outline filled with a skin that follows W, seen from both sides."""
    P = [(p.x, p.y) for p in catmull([(x, y, 0) for x, y in o] + [(*o[0], 0)], len(o) * 3)][:-1]; flat = bmesh.new(); flat.faces.new([flat.verts.new((x, y, 0)) for x, y in P]); bmesh.ops.triangulate(flat, faces=flat.faces)
    for _ in range(4):
        L = [e for e in flat.edges if e.calc_length() > fine and len(e.link_faces) == 2]
        if not L: break
        bmesh.ops.subdivide_edges(flat, edges=L, cuts=1); bmesh.ops.triangulate(flat, faces=flat.faces)
    T = [[tuple(v.co)[:2] for v in f.verts] for f in flat.faces]; return [sheet([facing([W(x, y, lift) for x, y in t], (0, 0, -1)) for t in T], col, 70), sheet([facing([W(x, y, lift - thick) for x, y in t], (0, 0, 1)) for t in T], colb, 70)], P
def dusk(p, n): # ink where the wing is sewn on, then blue, then the pale of paper at the rim
    u = math.hypot(abs(p[0]) - 3, (p[1] - 38) * 1.25); c = mix(rgb('#0e1444'), rgb('#2a3e9c'), smooth(2, 15, u)); c = mix(c, rgb('#6f8ade'), smooth(15, 27, u)); return mix(c, rgb('#efd6a4'), smooth(29, 38, u))
def dusk2(p, n):
    u = math.hypot(abs(p[0]) - 3, (p[1] - 36) * 1.1); c = mix(rgb('#0e1444'), rgb('#2a3e9c'), smooth(2, 12, u)); c = mix(c, rgb('#6f8ade'), smooth(13, 21, u)); return mix(c, rgb('#efd6a4'), smooth(23, 29, u))
def wadd(sg, shapes, mt='m'):
    for s in shapes: b.add(sg + 'R', s, mt); b.add(sg + 'L', mirror(s), mt)
def nrm(u, v): return -(W(u + .2, v) - W(u - .2, v)).cross(W(u, v + .2) - W(u, v - .2)).normalized()
def sew(sg, u, v, ang, w, h, col, flapc, lift, seal=True, back=None, front=None):
    """A letter lying on the wing, its flap towards the angle ang (90 = up)."""
    N = nrm(u, v); N = N if N.z < 0 else -N; a = math.radians(ang); U = (W(u + math.cos(a) * .3, v + math.sin(a) * .3) - W(u, v)).normalized(); m = face(N, U); c = W(u, v) + N * lift; P = P_(c, m); S_ = [box(tuple(c), (w, h, .3), col, m)]
    if front: S_ += stamp_(tuple(P(.28 * w, .16 * h, -.17)), .28 * w, .4 * h, m, front, None, 3, 4) + smudge(tuple(P(-.14 * w, .02 * h, -.17)), .5 * w, m, INKL, int(u))
    else:
        S_ += [plate([(-w * .47, h * .46), (0, -h * .1), (w * .47, h * .46)], .12, flapc, m, tuple(P(0, 0, -.2)))] + [mark([(q * w * .485, -h * .485), (q * w * .455, -h * .485), (q * w * .02, -h * .06), (q * w * .05, -h * .03)], tuple(P(0, 0, -.17)), m, 1, PAPER3) for q in (1, -1)]
        if seal: S_ += [_open(lathe([(.13 * w, 0), (.135 * w, .16), (.1 * w, .3), (.02, .28)], WAX, 9, tuple(P(0, -h * .08, -.2)), m @ rot(-90, 0, 0), 60))]
    mb = m @ rot(0, 180, 0)
    if back: S_ += stamp_(tuple(P(-.3 * w, .14 * h, .17)), .26 * w, .4 * h, mb, back, None, 3, 4) + smudge(tuple(P(.14 * w, .02 * h, .17)), .5 * w, mb, INKL, int(v))
    wadd(sg, S_)
def along_(P, t):
    """Point and outward direction at length t (0..1) of an open line of (x, y)."""
    Q = [Vector((x, y, 0)) for x, y in P]; D = [0]
    for a, c in zip(Q, Q[1:]): D.append(D[-1] + (c - a).length)
    x = t * D[-1]
    for i in range(len(Q) - 1):
        if D[i + 1] >= x - 1e-9: d = (Q[i + 1] - Q[i]).normalized(); p = Q[i] + d * (x - D[i]); return p, d
MF, PF = membrane(FO, 0, .7, dusk, dusk); wadd('fore', MF); MH, PH = membrane(HI, -.9, .7, dusk2, dusk2); wadd('hind', MH)
# veins of brass wire, and a strong front edge
VE = lambda sg, pts, r, off=.1, col=BRASS: wadd(sg, [tube([tuple(W(u, v, off)) for u, v in pts], r, col, 5, 9, 1, V3)])
VE('fore', [(-.4, -.6), (8, 9.4), (17, 15.8), (27, 21.6), (35, 25.0), (39.6, 25.2), (41.3, 22.4)], [1.15, .95, .8, .7, .6, .5, .3], -.3, VLV)
for e in ((37.4, 12.6), (36.0, 7.0), (28.6, -2.0)): VE('fore', [(1, .4), (e[0] * .5, e[1] * .5 + 1.6), e], [.4, .3, .16])
for e in ((28.4, -5.0), (29.8, -13.8), (20.4, -21.0), (13, -23)): VE('hind', [(.6, -3.4), (e[0] * .5 + .6, e[1] * .5 - .4), e], [.36, .28, .16], -.75)
# red and blue bars along the front edge, as on every letter that has to fly
for i in range(9):
    u = 21.4 + 1.95 * i; e = min(PF, key=lambda q_: abs(q_[0] - u) + (0 if q_[1] > 4 else 99)); d = Vector((1, .62, 0)).normalized(); c = Vector((*e, 0)) + Vector((d.y, -d.x, 0)) * 2.3; N = nrm(c.x, c.y); N = N if N.z < 0 else -N; wadd('fore', [mark([(-.95, -1.25), (.35, -1.25), (.95, 1.25), (-.35, 1.25)], tuple(W(c.x, c.y) + N * .1), face(N, (W(c.x - d.y * .1, c.y + d.x * .1) - W(c.x, c.y))), 1, WAX if i % 2 else INKB)])
# the letters along the rim, like the scales of a moth
RIM = [(40.6, 20.6), (38.8, 14.2), (36.6, 7.4), (33.8, 1.4), (27.4, -2.4), (18.4, -3.5)]
for row, (n, k, w, h, cols, lift) in enumerate(((8, 1.0, 6.6, 4.8, ((PAPER, PAPER2), (PAPER2, PAPER3)), .3), (7, .84, 5.8, 4.3, ((INKL, INKB), (PAPER, PAPER2)), .55))):
    for i in range(n):
        p, d = along_(RIM, (i + .5) / n); p = Vector((p.x * k + (0 if row == 0 else .6), p.y * k + (1.0 if row else 0), 0)); a = math.degrees(math.atan2(3 - p.y, -p.x)) % 360; c, f = cols[(i + row) % 2]; sew('fore', p.x, p.y, a + (-5, 4, -3, 6)[i % 4], w, h, c, f, lift + .12 * (i % 2), row == 0 or i % 3 == 1, ('moon', 'fish', 'bird', 'flower', 'boat', 'key', 'peak', 'whale')[i] if row == 0 else None, 'house' if row == 0 and i == 5 else None)
RIMH = [(29.6, -5.4), (30.8, -10.4), (28.4, -16.4), (22.6, -20.6)]
for row, (n, k, w, h, cols) in enumerate(((5, 1.0, 6.0, 4.4, ((PAPER2, PAPER3), (PAPER, PAPER2))), (5, .78, 5.4, 4.0, ((PAPER, PAPER2), (INKL, INKB))))):
    for i in range(n): p, d = along_(RIMH, (i + .5) / n); p = p * k; a = math.degrees(math.atan2(-3 - p.y, -p.x)) % 360; c, f = cols[i % 2]; sew('hind', p.x, p.y, a + (5, -4, 3)[i % 3], w, h, c, f, -.55 + .25 * row + .12 * (i % 2), row == 0 or i % 3 == 1, ('peak', 'key', 'moon', 'heart', 'fish')[i] if row == 0 else None)
# four seals look at you
def eyespot(sg, u, v, r, off):
    N = nrm(u, v); N = N if N.z < 0 else -N; m = face(N); c = W(u, v, off); wadd(sg, [_open(lathe([(r * 1.62, 0), (r * 1.6, .16), (.02, .2)], VLV2, 24, tuple(c), m @ rot(-90, 0, 0))), ring(r * 1.6, .34, BRASS, tuple(c + N * .1), m @ rot(90, 0, 0), 26, 5)] + wax(tuple(c + N * .16), r, m, 'h', WAX, 22, u, .2)); wadd(sg, [ring(r * 1.27, .3, '#e8901c', tuple(c + N * .3), m @ rot(90, 0, 0), 24, 4)], 'g')
    mb = m @ rot(0, 180, 0); wadd(sg, stamp_(tuple(c - N * (1.5 if sg == 'fore' else 1.6)), r * 2.5, r * 3.0, mb @ rot(0, 0, 8), 'moon' if sg == 'fore' else 'house', .2, 6, 7))
eyespot('fore', 20.6, 7.2, 4.4, .35); eyespot('hind', 14.6, -10.6, 3.1, -.55)
# the trains: twine, and what was tied to it
TA = [W(13.4, -21.6, -.9), W(12.8, -26, -.6), W(14.0, -30, 0)]; TB = [W(14.0, -29.6, 0), W(17.0, -32.0, .6), W(16.6, -34.0, 1.4), W(12.6, -33.4, 2.4)]
for sg, T_, n in (('trainA', TA, 14), ('trainB', TB, 14)): wadd(sg, twine(T_, .8, n, STRW, STRR, 6))
def hung(sg, p, k, rz, col, f): m = rot(0, 14, rz); wadd(sg, [box(tuple(p), (4.4 * k, 3.2 * k, .3), col, m), plate([(-2.05 * k, 1.5 * k), (0, -.3 * k), (2.05 * k, 1.5 * k)], .12, f, m, tuple(P_(p, m)(0, 0, -.2))), _open(lathe([(.62 * k, 0), (.64 * k, .2), (.45 * k, .34), (.02, .3)], WAX, 9, tuple(P_(p, m)(0, -.25 * k, -.2)), m @ rot(-90, 0, 0), 60))])
hung('trainA', TA[1] + Vector((.3, .4, -.9)), 1.6, 16, PAPER, PAPER2); hung('trainA', TA[2] + Vector((-.4, 1.4, -1.5)), 1.4, -14, INKL, INKB); hung('trainB', TB[1] + Vector((0, .2, -1.0)), 1.3, 24, PAPER2, PAPER3); wadd('trainB', tag(tuple(TB[3] + Vector((0, .2, -.2))), 1.7, rot(0, 0, -34)))
# a body in a fur of torn paper
b.add('thorax', blob([ball((0, 38.6, 1.2), (4.6, 5.4, 4.6), VLV), ball((0, 35.0, 2.0), (3.6, 3.4, 3.6), VLV), ball((0, 41.6, -.4), (3.8, 3.4, 3.6), VLV)], .45, 800, 4))
for i, (y, r, z, n, L, k) in enumerate(((36.6, 4.2, .9, 13, 4.4, 1.0), (39.4, 4.5, .4, 14, 4.8, 1.1), (42.0, 4.0, -.6, 13, 4.6, 1.1), (43.6, 3.1, -1.4, 11, 3.6, 1.0))): # the ruff
    for j in range(n):
        a = (j + .5 * (i % 2)) / n * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); p = Vector((0, y, z)) + Vector((d.x * r, 0, d.z * r)); q = p + d * L * .5 + Vector((0, -L * .62, 0)); b.add('thorax', tube([tuple(p - d * .8 + Vector((0, .7, 0))), tuple(p + d * L * .36 - Vector((0, L * .16, 0))), tuple(q)], [.8 * k, 1.05 * k, .05], (FUZ, FUZ2, FUZ)[(i * 2 + j) % 3], 5, 4, .55, tuple(d.cross(Vector((0, 1, 0))))))
for sg, y0, r0, y1, r1, z0, z1, n in (('abdA', 34.0, 3.5, 25.0, 3.3, 2.4, 4.2, 4), ('abdB', 25.6, 3.3, 18.0, 2.6, 4.2, 5.0, 3), ('abdC', 18.6, 2.6, 11.4, .5, 5.0, 4.4, 3)):
    for i in range(n): u0, u1 = i / n, (i + 1) / n; g_ = lambda u: (y0 + (y1 - y0) * u, (r0 + (r1 - r0) * u), z0 + (z1 - z0) * u); (ya, ra, za), (yb, rb, zb) = g_(u0), g_(u1); b.add(sg, tube([(0, ya + .5, za), (0, ya - .5, za), (0, (ya + yb) / 2, (za + zb) / 2), (0, yb - .3, zb)], [ra * .7, ra * 1.12, max(rb, .6) * 1.14, max(rb * .7, .3)], VLV if (i + (sg == 'abdB')) % 2 else FUZ, 12, 6, 1, (1, 0, 0)))
adds(b, 'abdA', twine([(math.cos(a) * 3.9, 29.4, 3.3 + math.sin(a) * 3.9) for a in [i / 14 * math.tau for i in range(15)]], .34, 26, STRW, STRR, 5) + bow((0, 29.4, -.9), 2.5, None, .3, STRW, STRR, True, 9))
b.add('abdC', blob([tube([(0, 12.6, 4.6), (0, 10.4, 4.2), (0, 8.4, 4.4)], [1.5, 1.7, .3], FUZ2, 9, 5, 1, (1, 0, 0))], .3, 160, 1))
# a soft face; in its eyes there is a window that is still lit
b.add('head', blob([ball((0, 45.6, -3.4), (3.3, 3.0, 3.0), FUZ), ball((0, 44.2, -5.0), (1.9, 1.7, 1.7), FUZ), ball((0, 47.4, -3.2), (2.2, 1.6, 2.0), FUZ)], .3, 620, 3))
def night(p, n): return mix(rgb('#0a0c2a'), rgb('#26348c'), smooth(-.5, .9, n[1]))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, q * -30, 0); P = P_((q * 2.3, 45.6, -4.9), m); b.add('eye' + sg, ball((q * 2.3, 45.6, -4.9), (1.9, 2.15, 1.7), night, m, 2)); b.add('eye' + sg, ring(1.75, .26, BRASS, tuple(P(0, 0, -.6)), m @ rot(90, 0, 0), 16, 4))
    [b.add('eye' + sg, box(tuple(P(x, y, -1.62)), (.4, .48, .16), '#c8680c', m), 'g') for x in (-.27, .27) for y in (-.62, 0)]; b.add('eye' + sg, ball(tuple(P(-.6, .95, -1.42)), .26, '#ffffff', None, 1))
    b.add('quill' + sg, tube([(q * 1.6, 47.6, -4.2), (q * 2.1, 48.8, -4.6)], [.7, .5], FUZ2, 7, 2))
    for s in quill((q * 2.1, 48.4, -4.5), (q * 15.6, 63.4, -8.6), 3.4, (q * -2.6, 4.2, 0), Vector((.72, -.68, 0)) if q > 0 else Vector((-.72, -.68, 0)), PAPER, _t('#24389c', '#6c8cf0'), 14, False): b.add('quill' + sg, s)
b.add('head', tube([(0, 43.6, -6.0), (0, 42.6, -7.0), (0, 41.4, -7.0), (0, 40.9, -6.4), (0, 41.4, -5.9), (0, 41.9, -6.2)], [.34, .3, .27, .24, .2, .16], BRASS, 6, 16, 1, (1, 0, 0)))
# the lantern, and four thin legs that will not let go of it
LM, LG = lantern((0, 30.6, -11.0), 5.0, 13.4, '#dc7e10', BRASS2, 8); adds(b, 'lamp', LM); adds(b, 'lamp', LG, 'g'); adds(b, 'lamp', [ring(1.9, .5, BRASS, (0, 31.2, -11.0), rot(90, 0, 0), 14, 5), lathe([(5.5, 0), (5.7, .4), (5.5, .8)], BRASS, 16, (0, 17.4, -11.0)), ball((0, 16.6, -11), 1.1, BRASS, None, 1)])
for a in [i / 8 * math.tau + math.tau / 16 for i in range(8)]: b.add('lamp', plate(DIAM, .16, WAX, rot(0, math.degrees(-a) , 0) @ Matrix.Diagonal((.9, 1.2, 1)), (math.sin(a) * 4.9, 27.5, -11 - math.cos(a) * 4.9)))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('gripA' + sg, tube([(q * 2.6, 37.4, -3.4), (q * 4.9, 36.4, -8.0), (q * 3.6, 33.4, -10.6), (q * 1.6, 31.6, -11.1)], [.9, .6, .45, .42], VLV2, 7, 9)); b.add('gripB' + sg, tube([(q * 2.6, 34.0, -3.0), (q * 6.9, 31.8, -6.6), (q * 6.9, 27.6, -9.8), (q * 5.2, 24.8, -11.2)], [.9, .6, .45, .34], VLV2, 7, 9)); [b.add(s, ball(p, .62, BRASS, None, 1)) for s, p in (('gripA' + sg, (q * 4.9, 36.3, -8.2)), ('gripB' + sg, (q * 7.0, 31.4, -7.0)))]
for sg in ('head', 'eyeR', 'eyeL'): shift(b, sg, (0, 42.6, -2.0), 1.36)
for q, sg in ((1, 'quillR'), (-1, 'quillL')): shift(b, sg, (q * 2.1, 48.4, -4.5), 1.0, (q * .9, 2.3, -.8))
out['ReturnSender'] = b
