# ------------------------------------------------------------------ Siren: she holds up the light that every lost ship has steered for
r = Asset('Siren').seg('body', (0, 17.4, .4)).seg('chest', (0, 19.4, -.2), 'body').seg('head', (0, 25.0, -.8), 'chest').seg('mane', (0, 26.4, .4), 'head').seg2('arm', (2.5, 23.0, -.4), 'chest').seg2('fore', (5.6, 19.4, -.8), 'arm').seg2('veil', (1.8, 22.4, 1.2), 'chest').seg2('veilB', (1.8, 18.6, 1.4), 'chest').seg('tailA', (0, 13.4, -.2), 'body').seg('tailB', (-2.2, 5.4, 4.0), 'tailA').seg('tailC', (4.4, 3.4, 7.4), 'tailB').seg('fan', (10.8, 8.6, 4.4), 'tailC')
PRL, PRLD = _t('#7484b4', '#dce6f8'), _t('#4c5890', '#a8b8e0'); IND, INDL = _t('#1c1c54', '#4c4cac'), _t('#38389c', '#8c90e4'); SS = [P3('#1c1c5c', '#4444a8', '#9090e8'), P3('#141448', '#34348c', '#6c6cd0'), P3('#54205c', '#a83c90', '#f08cc4')]
VEIL = (MB('#28246c', '#a4348c', '#f490c4'), MB('#1c1c58', '#7c2c80', '#d870b0')); LONG = (MB('#2c2c80', '#6c40b0', '#e47cb8'), MB('#1c1c58', '#503090', '#b85ca0'))
TR = Limb([(0, 23.6, -.2), (0, 21.4, -.7), (0, 18.6, .2), (0, 15.8, .3), (0, 12.6, -.9), (-1.6, 8.2, .4), (-2.4, 5.0, 4.2), (.6, 3.4, 7.6), (5.0, 3.6, 7.6), (8.6, 5.6, 5.8), (11.2, 9.4, 4.4)], [2.0, 2.3, 1.55, 2.35, 2.5, 2.2, 1.9, 1.6, 1.25, .95, .6], (1, 0, .01), 1.12, 14)
SCT = lambda i, j: 2 if (i * 3 + j) % 11 == 0 else (i + j) % 2
for sg, a, b, rows, per, sz in (('chest', .02, .24, 0, 0, 0), ('body', .2, .42, 6, 11, 1.5), ('tailA', .39, .6, 7, 10, 1.55), ('tailB', .57, .82, 8, 8, 1.3), ('tailC', .79, 1, 7, 6, .95)):
    r.add(sg, skin_(TR, a, b, 6, PRL if sg == 'chest' else IND, 14))
    if rows: r.add(sg, scales(TR, a + .01, b - .012, rows, per, sz, SCT, SS, -180, 180, .13, 6))
# scales climb over her ribs and chest like a corselet, and run out on her shoulders
r.add('chest', scales(TR, .235, .075, 6, 13, 1.35, lambda i, j: 1 if i < 2 else 0 if i < 4 else 2 if j % 2 else 0, SS, -180, 180, .1, 8, .9)); CB = blob([ball((1.05, 21.0, -1.7), (1.35, 1.35, 1.15), IND), ball((-1.05, 21.0, -1.7), (1.35, 1.35, 1.15), IND), ball((0, 20.2, -1.2), (2.0, 1.2, 1.2), IND)], .22, 200, 3); r.add('chest', CB); r.add('chest', pelt(CB, 70, .5, lambda p: (p.x * .2, 1, 0), lambda p: 1.0, lambda p, k: 0 if k < .6 else 1, SS, 5, lambda p, n: n.z < .2, .1, -.05, .95, .26))
r.add('chest', tube([(0, 23.0, -.3), (0, 24.6, -.6), (0, 25.6, -.8)], [1.5, .85, .9], PRL, 10, 5)); both2(r, 'chest', tube([(.4, 23.3, -.8), (1.6, 23.2, -.8), (2.8, 22.8, -.4)], [.8, .95, .9], PRL, 9, 5))
one(r, 'chest', organs([((q * (.55 + .06 * i), 24.9 - .42 * i, -1.42 - .02 * i), (q * .5, 0, -1), .2, 1.8, (q, -.2, 0)) for i in range(3) for q in (1, -1)], ROSE)) # gills that light up when she sings
us = [.27 + .053 * i for i in range(13)]
for i, u in enumerate(us): sg = 'body' if u < .4 else 'tailA' if u < .58 else 'tailB' if u < .8 else 'tailC'; one(r, sg, organs([(ring_at(TR, u, math.radians(a), 1.1), out_at(TR, u, math.radians(a)), .3 - .01 * i, 1.5, TR.frame(u)[0]) for a in (62, 118)], ROSE)) # one row of lights down each side
# her face: pearl, narrow, no lips. The eyes do not blink
HM, HA, HS = rot(4, 0, 0), Vector((0, 26.6, -1.0)), 1.24; H, X = head_of(r, 'head', HM, HA, HS)
FC = [[(0, .25, -2.35), (.16, .1, -2.3), (.2, -.12, -2.25), (0, -.25, -2.2)], [(0, .9, -1.95), (.42, .8, -1.9), (.5, -.1, -1.92), (.42, -.75, -1.86), (0, -1.05, -1.85)][:4] + [(0, -1.1, -1.84)]]
FC = [[(0, .2, -2.4), (.14, .1, -2.35), (.2, -.12, -2.3), (.14, -.2, -2.2), (0, -.24, -2.2)], [(0, .95, -1.95), (.55, .8, -1.86), (.66, -.05, -1.8), (.42, -.85, -1.84), (0, -1.1, -1.95)], [(0, 1.75, -1.35), (1.05, 1.35, -1.15), (1.34, .1, -1.1), (.86, -1.15, -1.3), (0, -1.75, -1.65)], [(0, 2.2, -.2), (1.35, 1.7, 0), (1.62, .2, 0), (1.05, -1.2, -.3), (0, -1.6, -.7)], [(0, 1.8, 1.2), (1.1, 1.4, 1.3), (1.3, .1, 1.3), (.8, -.9, 1.0), (0, -1.1, .8)]]
X(carved(FC, [PRL, PRLD], None, 40)); m = rot(0, -30, 0) @ rot(0, 0, 24); H(glare((.76, .32, -1.86), m, .62, .56, ROSE, ROSEL, False)); H(tube([(.16, .55, -2.2), (.7, .95, -2.0), (1.3, 1.4, -1.4), (1.9, 2.2, -.4)], [.07, .17, .2, .02], INDL, 5, 7, .7, (0, 1, 0)))
X(plate([(-.62, .16), (-.3, .0), (0, -.05), (.3, .0), (.62, .16), (.3, .09), (0, .05), (-.3, .09)], .3, PIT, None, (0, -1.02, -1.9))); H(fang((.26, -.98, -2.02), (.02, -1, -.02), .42, .08, GLASS, seg=4, n=2), mt='c')
H(plate([(-.2, 0), (0, -.5), (.2, 0), (0, .5)], .2, ROSE, rot(0, -50, 0), (1.28, -.5, -1.12)), mt='g')
# spines for hair, with a skin between them
CR = [(.0, 28.8, -2.2), (.8, 28.7, -1.9), (1.5, 28.2, -1.4), (1.95, 27.4, -.9), (2.1, 26.5, -.5), (2.0, 25.7, -.3)]; CT = [(0, 35.0, 1.0), (3.4, 34.2, 1.6), (6.0, 32.2, 2.2), (7.6, 29.4, 2.6), (7.8, 26.2, 2.8), (6.8, 23.4, 2.8)]; both(r, 'mane', fin(CR, CT, VEIL, INDL, .2, .56, (0, .5, -.5), 4, side=(0, 0, -1), light=(ROSEL, .2)))
CB2 = [(p[0] * .9, p[1] - .3, p[2] + 1.6) for p in CR]; both(r, 'mane', fin(CB2[1:], [(q[0] * .82 + .3, q[1] - 1.6, q[2] + 3.4) for q in CT[1:]], LONG, INDL, .18, .5, (0, .5, .2), 4, side=(0, 0, -1)))
# two pairs of long rays, each a spine of its own with a ribbon of skin on it, like a lionfish's
def rays(sg, base, tips, k):
    for i, (b, t) in enumerate(zip(base, tips)):
        b, t = Vector(b), Vector(t); d = (t - b).normalized(); lo = Vector((0, -1, 0)); lo = (lo - d * lo.dot(d)).normalized() if abs(d.y) < .93 else Vector((-1, 0, 0)); bend = Vector((0, 1.6, -1.2)) * k; P = lambda u: b.lerp(t, u) + bend * 4 * u * (1 - u) * .5; N = 6; F = [[], []]; pts = [P(j / N) for j in range(N + 1)]
        r.add2(sg, tube([P(j / 4) for j in range(5)], [.3 * k, .27 * k, .22 * k, .15 * k, .04], (lambda p, n, b=b, L=(t - b).length: (PRL if int((Vector(p) - b).length / L * 7) % 2 else INDL)(p, n)), 5, 14)) # banded, a warning
        w = lambda u: (2.6 * k) * math.sin(math.pi * min(1, u * .82 + .16)) ** .8; bm = [(pts[j], pts[j] + lo * w(j / N) * (1.15 if j % 2 else .85)) for j in range(N + 1)]
        for sh, mt in fin([p for p, _ in bm], [q for _, q in bm], LONG if i % 2 else VEIL, None, .1, .0, (0, 0, 0), 2, side=(0, 0, -1), mid=False): r.add2(sg, sh, mt)
        two(r, sg, organs([(P(1), d, .34 * k)], ROSEL)); r.add2(sg, lathe([(.02, -.8 * k), (.34 * k, -.2 * k), (.02, 1.0 * k)], ROSEL, 5, tuple(P(1)), turn_to(d)), 'g')
rays('veil', [(1.6, 23.2, 1.0), (1.8, 22.8, 1.1), (1.9, 22.3, 1.2)], [(9.6, 32.6, 3.6), (13.4, 27.6, 2.6), (14.6, 21.6, 1.6)], 1.0); rays('veilB', [(1.7, 19.8, 1.2), (1.7, 19.0, 1.3), (1.6, 18.2, 1.4)], [(13.0, 15.8, 1.8), (10.4, 10.4, 2.4), (6.4, 6.8, 3.2)], .92)
# the arms: one hand beckons, the other holds the light
for q, sg, sh_, el, wr in ((1, 'R', (2.6, 22.9, -.4), (5.8, 19.6, .2), (6.6, 20.8, -5.6)), (-1, 'L', (-2.6, 22.9, -.4), (-5.6, 18.8, -.6), (-4.4, 15.6, -5.6))):
    sh_, el, wr = Vector(sh_), Vector(el), Vector(wr); r.add('arm' + sg, tube([sh_, sh_.lerp(el, .5) + UP * .2, el], [.98, .72, .56], PRL, 9, 6)); r.add('fore' + sg, tube([el, el.lerp(wr, .4), wr], [.6, .66, .36], PRL, 9, 6)); AL = Limb([sh_, sh_.lerp(el, .5) + UP * .2, el], [.98, .74, .58], (0, 0, 1), 1, 9); r.add('arm' + sg, scales(AL, .02, .5, 4, 7, 1.1, lambda i, j: 2 if (i + j) % 4 == 0 else (i + j) % 2, SS, -180, 180, .16, 7))
    d = (wr - el).normalized(); r.segs['fore' + sg]['pivot'] = tuple(el); r.segs['arm' + sg]['pivot'] = tuple(sh_)
    B_ = [el.lerp(wr, .02 + .2 * j) + Vector((q * .3, -.3, .2)) for j in range(5)]; T_ = [b + (Vector((q * 1.0, -.5, .7)) + d * -.25 * (4 - j)).normalized() * (5.6 - .75 * j) for j, b in enumerate(B_)]; one(r, 'fore' + sg, fin(B_, T_, VEIL, INDL, .13, .34, (0, .3, 0), 3, light=(ROSEL, .15)))
    up_ = Vector((0, 1, 0)); sd = d.cross(up_).normalized(); pal = wr + d * .55; r.add('fore' + sg, ball(tuple(pal), (.5, .34, .62), PRL, None, 2))
    for j, (a, L) in enumerate(((-34, 2.3), (-12, 2.7), (10, 2.6), (32, 2.2), (72, 1.7))): f = d * math.cos(math.radians(a)) + sd * math.sin(math.radians(a)); c_ = up_ * (.7 if q > 0 else -.25); r.add('fore' + sg, tube([pal + f * .3, pal + f * L * .5 + c_ * .25, pal + f * L * .85 + c_ * .9, pal + f * L * (.86 if q > 0 else 1.05) + c_ * (2.0 if q > 0 else 1.0)], [.24, .22, .17, .02], PRLD, 5, 7))
LQ = Vector((6.75, 23.4, -7.4)); r.add('foreR', lathe([(.02, -1.5), (.85, -.85), (1.2, 0), (.85, .85), (.02, 1.5)], ROSEL, 7, tuple(LQ), None, 30), 'g')
r.add('foreR', ring(2.0, .1, INDL, tuple(LQ), rot(62, 0, 16), 16, 4)); r.add('foreR', ring(2.3, .1, INDL, tuple(LQ), rot(-50, 0, -30), 16, 4)) # caught between two hoops
# the fan at the end of her tail
F0 = TR.pos(.99); one(r, 'fan', fin([F0 + Vector((-.5 + .14 * i, -.1 + .06 * i, .3 - .1 * i)) for i in range(8)], [F0 + Vector(v) for v in ((-6.6, 7.0, 3.6), (-4.4, 9.8, 2.8), (-1.2, 11.0, 1.8), (1.8, 10.4, .8), (4.2, 8.4, -.2), (5.8, 5.6, -1.0), (6.2, 2.4, -1.6), (5.2, -.4, -1.8))], VEIL, INDL, .24, .24, lambda i: Vector((0, .6, -.8)), 4, side=(0, 0, -1), light=(ROSEL, .26)))
for u0, u1, sg, a, L in ((.42, .58, 'tailA', 180, 3.6), (.62, .8, 'tailB', 0, 3.0)): U = [u0 + (u1 - u0) * i / 5 for i in range(6)]; P = [ring_at(TR, u, math.radians(a), .95) for u in U]; one(r, sg, fin(P, [p + (out_at(TR, u, math.radians(a)) + TR.frame(u)[0] * .8) * L * math.sin(math.pi * (.25 + .12 * i)) for i, (p, u) in enumerate(zip(P, U))], VEIL, INDL, .13, .3, (0, 0, 0), 3))
out['Siren'] = r
