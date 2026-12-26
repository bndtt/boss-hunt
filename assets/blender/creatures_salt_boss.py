"""The Great Telescopine: Saltlick Hill itself, some say. Every quill is a telescope, and all of them look up, until something moves. Run from creatures_salt2.py."""
b = Asset('Telescopine'); QC = Vector((0, 13, 7)) # all quills point away from here
b.seg('body', (0, 14, 6)).seg('head', (0, 15, -17), 'body').seg('jaw', (0, 11.6, -23), 'head').seg2('brow', (4.0, 21.6, -25.5), 'head').seg2('tash', (2.4, 12.6, -30), 'head').seg2('earb', (7.4, 21.4, -18), 'head').seg('loupe', (4.4, 18.4, -26.4), 'head').seg('lids', (-4.3, 18.4, -26.2), 'head')
for F_, x, z in (('F', 9.6, -9), ('B', 13, 15)): b.seg2('leg' + F_, (x, 9, z))
COAT, COATD, COATL = _t('#5a2c48', '#b8788c'), _t('#2c1734', '#6c4460'), _t('#8c5464', '#ecb8ac')
CB = lambda p, n: mix(mix(COAT(p, n), COATD(p, n), .7 * smooth(20, 27, p[1])), COATL(p, n), .55 * smooth(.05, -.7, n[1]))
b.add('body', blob([ball((0, 14.5, 7), (19.5, 14.0, 21), CB, None, 3), ball((0, 14.0, -9), (14.2, 11.6, 10.5), CB, None, 3), ball((8.5, 9.5, -8), (6.4, 7.4, 6.6), CB, None, 3), ball((-8.5, 9.5, -8), (6.4, 7.4, 6.6), CB, None, 3)], 1.05, 2100, 3))
# an old scholar's face
HB_ = lambda p, n: mix(COAT(p, n), COATL(p, n), .75 * smooth(-23.5, -28, p[2]))
b.add('head', blob([ball((0, 16.8, -20), (8.6, 7.6, 7.6), HB_, None, 3), ball((0, 13.8, -27), (5.6, 4.4, 5.0), HB_, None, 3), ball((4.6, 13.0, -23.6), (4.4, 4.2, 4.6), HB_, None, 3), ball((-4.6, 13.0, -23.6), (4.4, 4.2, 4.6), HB_, None, 3)], .62, 1500, 3))
b.add('head', blob([ball((0, 16.2, -31.6), (2.7, 2.0, 1.7), INKN, None, 3)], .4, 300, 1), 'c'); b.add('head', ball((.9, 17.2, -32.8), (.7, .36, .3), '#ffffff', rot(-20, 0, 12), 1), 'g')
b.add('jaw', blob([ball((0, 10.6, -26.2), (3.9, 1.7, 4.2), COATL, None, 3)], .45, 420, 1)); b.add('head', ball((0, 11.6, -26.6), (3.4, 1.2, 4.2), _t('#7c1c3c', '#d8587c'), None, 2))
for x in (-1.02, 1.02): b.add('head', box((x, 10.4, -30.4), (1.9, 3.6, .9), _t('#c06c14', '#ffc454'), rot(-7, 0, 0), .3), 'c') # orange, as a rodent's should be
for q, sg in ((1, 'R'), (-1, 'L')):
    for i, (dx, dy, L, r) in enumerate(((0, 0, 11.5, 1.35), (.4, -.9, 9.0, 1.15), (-.2, .8, 8.4, 1.0), (.2, -1.7, 6.4, .95))): # a moustache that took forty years
        p = Vector((q * (1.7 + dx), 13.2 + dy, -31.2 + .2 * i)); b.add('tash' + sg, tube([p, p + Vector((q * L * .34, -1.3 - .3 * i, -.9)), p + Vector((q * L * .72, -1.5 - .5 * i, .4)), p + Vector((q * L, 1.6 - .9 * i, 1.8))], [r * .8, r, r * .7, .08], (WOL, IVO)[i % 2], 8, 9, .72, V3))
    for i in range(5): p = Vector((q * (2.2 + 1.35 * i), 21.4 + .55 * math.sin(i * .9), -26.8 + .52 * i)); b.add('brow' + sg, tube([p + Vector((0, -.7, .4)), p + Vector((q * .6, .8, -1.0)), p + Vector((q * (1.6 + .2 * i), 2.3 + .15 * i, -.5))], [.9, .95, .06], (IVO, WOL)[i % 2], 7, 6, .8, V3))
    b.add('earb' + sg, ball((q * 8.6, 22.2, -17.8), (2.9, 3.1, 1.3), COAT, rot(0, -q * 18, -q * 26), 2)); b.add('earb' + sg, ball((q * 8.7, 22.2, -18.7), (1.9, 2.1, .8), _t('#a8505c', '#f4a498'), rot(0, -q * 18, -q * 26), 2))
em = rot(4, 20, 0); e = Vector((-4.3, 18.3, -26.0)); b.add('head', ball(tuple(e), (2.5, 2.5, 1.5), _t('#c47c14', '#ffd45c'), em, 3), 'c'); b.add('head', ball(tuple(e + em @ Vector((.2, -.1, -.85))), (1.35, 1.5, .9), INKN, em, 2), 'c'); b.add('head', ball(tuple(e + em @ Vector((-.5, .75, -1.5))), .48, '#ffffff', None, 1), 'g')
b.segs['lids']['pivot'] = tuple(e); b.add('lids', ball(tuple(e + Vector((0, 1.15, 0))), (2.8, 1.75, 1.95), COAT, em, 2)); b.add('head', ring(2.75, .3, BRS, tuple(e + em @ Vector((0, 0, -.55))), em @ rot(90, 0, 0), 22, 5), 'c') # one eye for what is near
lm = rot(2, -14, 0); LP = lambda z: Vector((4.5, 18.3, -25.0)) + lm @ Vector((0, 0, -z)); b.segs['loupe']['pivot'] = tuple(LP(0)); put(b, 'loupe', scope(LP(-.4), LP(7.6), 2.0, 2.9, (LEA, BRSL, LEA), 16)) # and one for what is far
HS = [Vector((math.sin(a) * 9.1, 18.9 + 1.5 * math.cos(a), -20.0 - math.cos(a) * 7.0)) for a in [math.radians(-140 + 280 * i / 18) for i in range(19)] if abs(math.degrees(a)) > 24]
for half in ([p for p in HS if p.x > 0], [p for p in HS if p.x < 0]): b.add('head', tube(half, [.62] * 3, LEAD, 6, 9, .4, (0, 1, .01)))
# feet that have not hurried since the last comet
for q, sg in ((1, 'R'), (-1, 'L')):
    for F_, x, z in (('F', 9.6, -10), ('B', 13.4, 15)):
        b.add('leg' + F_ + sg, blob([tube([(q * x * .93, 10.5, z + 1), (q * x, 6, z + .4), (q * x * 1.02, 2.6, z)], [5.0, 4.4, 3.5], COAT, 12, 6, 1, V3), ball((q * x * 1.02, 2.0, z - 1.4), (4.2, 2.1, 4.6), COATD, None, 3)], .62, 640, 2))
        for i in range(4): cx = q * x * 1.02 + (i - 1.5) * 2.0; cz = z - 5.0 + .35 * (i - 1.5) ** 2; b.add('leg' + F_ + sg, tube([(cx, 1.9, cz + .6), (cx, 1.5, cz - 1.1), (cx, .1, cz - 2.1)], [.75, .62, .1], IVO, 6, 5, 1, (1, 0, 0)), 'c')
q_ = random.Random(21)
for i in range(26): # a fringe of long hair where the quills end
    a = i / 26 * math.tau; s = Vector((math.sin(a), 0, -math.cos(a)));
    if s.z < -.72: continue
    p = Vector((0, 10.5, 6.5)) + Vector((s.x * 18.6, 0, s.z * 20.0)); L = q_.uniform(6.5, 9.0); b.add('body', tube([p + Vector((-s.x * 2.5, 3.0, -s.z * 2.5)), p + s * 1.2 + Vector((0, -1.0, 0)), p + s * .6 + Vector((q_.uniform(-1, 1), -L, q_.uniform(-1, 1)))], [1.3, 1.7, .1], (COATD, COAT)[i % 2], 5, 4, .7, tuple(s.cross(Vector((0, 1, 0)))), 90))
# ---- the quills. Banded like a porcupine's, which is how telescopes used to be
WAYS = [(PLUMD, IVO, PLUMD, IVO), (IVO, PLUMD, IVO, PLUM), (PLUMD, IVO, PLUM, IVO), (IVO, PLUMD, IVO, PLUMD), (PLUMD, IVO, TEAD, TEA), (PLUMD, IVO, CORD, COR), (IVOD, PLUMD, BRSL, BRS)]
def quill(phi, psi, d0, d1, r0, r1, sg, cols, fine=False, seg=7, piv=False):
    f, s = math.radians(phi), math.radians(psi); d = Vector((math.sin(f) * math.cos(s), math.cos(f) * math.cos(s), math.sin(s))); p0, p1 = QC + d * d0, QC + d * d1; put(b, sg, scope(p0, p1, r0, r1, cols, seg, BRS, fine, LENS if r1 > 1.3 else None))
    if piv: b.segs[sg]['pivot'] = tuple(QC + d * (d0 + 4))
    return p0, p1, d
SECT = [('qA', -90, -50), ('qB', -50, -17), ('qC', -17, 17), ('qD', 17, 50), ('qE', 50, 90)]
for nm, a, c in SECT: b.seg(nm, tuple(QC), 'body').seg(nm + 'b', tuple(QC), 'body')
where = lambda f, back: next(nm for nm, a, c in SECT if a <= f <= c) + ('b' if back else '')
k = 0
for psi, n_, D, r1, spread, d0 in ((14, 11, 45, 1.75, 80, 15), (31, 12, 55, 2.1, 80, 16), (50, 9, 52, 1.9, 74, 18), (69, 6, 42, 1.7, 62, 19)):
    for i in range(n_):
        phi = (i / (n_ - 1) * 2 - 1) * spread + q_.uniform(-2.5, 2.5); j = (.92 if (i + k) % 2 else 1.0) * q_.uniform(.96, 1.04) * (1 - .1 * abs(phi / 80) ** 2); quill(phi, psi + q_.uniform(-3, 3), d0, D * j, .95, r1 * (.8 if (i + k) % 2 else 1.05), where(max(-89, min(89, phi)), psi > 40), WAYS[(i * 3 + k * 2) % len(WAYS)]); k += 1
for i in range(13): # young ones, thin and short, between them
    phi, psi = -84 + 168 * i / 12 + q_.uniform(-3, 3), (2, 22, 40)[i % 3]; quill(phi, psi, 16, 32 + 5 * (i % 3), .55, .95, where(max(-89, min(89, phi)), psi > 30), WAYS[i % 4][:3], False, 5)
# the five that can turn on their own; the middle one is the Great Refractor
for nm, phi, psi, D, r0, r1, cols in (('spyA', -64, -2, 38, 1.5, 2.7, (COR, BRSL, COR)), ('spyB', -33, 0, 41, 1.6, 2.9, (TEA, IVO, TEAD)), ('spyC', 0, 3, 50, 2.0, 3.8, (LEA, IVO, LEAD, BRS)), ('spyD', 33, 0, 41, 1.6, 2.9, (IVO, PLUM, IVO)), ('spyE', 64, -2, 38, 1.5, 2.7, (MUS, PLUMD, MUSD))):
    b.seg(nm, (0, 0, 0), 'body'); p0, p1, d = quill(phi, psi, 15, D, r0, r1, nm, cols, True, 12, True); P_ = Vector(b.segs[nm]['pivot']); m = turn_to(d)
    b.add('body', lathe([(3.0, -3.4), (2.6, -1.4), (1.5, -.6), (.02, -.6)], BRSD, 12, tuple(P_ - d * .6), m, 35)); b.add(nm, ring(r0 * 1.7, .5, BRS, tuple(P_), m @ rot(0, 0, 90), 14, 5), 'c'); b.add(nm, ball(tuple(P_), r0 * 1.35, BRSD, None, 2), 'c')
    a_ = p0.lerp(p1, .34) + m @ Vector((0, 0, -r0 * 1.9 if nm != 'spyC' else -3.4)); put(b, nm, scope(a_, a_ + d * (D - 15) * .3, .5, .75, (BRS, BRSL), 7, BRS, False, None)) # its finder
# two domes on its shoulders, with somebody at home
for q in (1, -1): put(b, 'body', dome((q * 13.2, 21.6, -8.5), 5.0, rot(0, -q * 16, 0) @ rot(0, 0, -q * 20) @ rot(-12, 0, 0), (IVO, TEAL_)[q < 0], BRS, 36, 12, .5, PLUM))
LA, LB_ = Vector((21.5, .2, -15.5)), Vector((16.6, 21.4, -12.4)); b.seg('ladder', tuple(LB_), 'body'); adds(b, 'ladder', ladder(LA + Vector((0, 1.2, 0)), LB_, 3.2, 10, .34, WOD, BRSD, (.8, 0, .6)))
for x, y, z in ((18.8, 20.6, -12.6), (-18.8, 20.6, -12.6)): put(b, 'body', lamp((x, y - 2.5, z), 1.35))
# stars it has mended, on a string between the telescopes
b.seg('string', (0, 38, -11), 'body'); S0, S1 = Vector((-16.6, 38.0, -10.8)), Vector((16.6, 38.0, -10.8)); SG = lambda u: S0.lerp(S1, u) + Vector((0, -3.4 * math.sin(math.pi * u), -4.0 * math.sin(math.pi * u))); [b.add('body', rod((q * 15.4, 28.0, -10.2), (q * 16.7, 38.6, -10.8), .3, BRSD, 5, .22)) for q in (1, -1)]; b.add('string', tube([SG(i / 16) for i in range(17)], [.17] * 3, IVO, 4, 16, 1, (0, 1, 0)))
for i, u in enumerate((.1, .26, .42, .58, .74, .9)): p = SG(u); r = (2.0, 2.5, 2.1)[i % 3]; put(b, 'string', [(rod(p, p - Vector((0, 1.2, 0)), .1, IVO, 4), 'm')] + mended(tuple(p - Vector((0, 1.0 + r, 0))), r, rot(0, (u - .5) * -50, (-8, 6, 10)[i % 3]), (3, None, 1, 4, 2, None)[i]))
P = np.concatenate([[R(v.co) for v in sh.bm.verts] for s in b.segs.values() for L in s['mats'].values() for sh in L]); print('boss', P.min(0).round(1), P.max(0).round(1)); out['Telescopine'] = b
