# Axiom, the boss of Xenith; read by creatures_xeno2.py. Everything that lives here is one of its thoughts: along the insides of its two horns burn the colours of all five.
# From straight ahead it is a bowl with a flame in it: two horns that rise from its shoulders, and between them the head with one spire.
a = Asset('Axiom').seg('body', (0, 26, 0)).seg('head', (0, 35, -2), 'body').seg('spire', (0, 46, -1), 'head').seg2('cheek', (6.4, 41, -3), 'head').seg2('horn', (5, 25, 1), 'body').seg('root', (0, 13, 1), 'body').seg2('hand', (21, 11, -14)).seg('orbit', (0, 5, 0))
DUS, DUSL, DUSD = enamel('#10104a', '#4a3cb0'), enamel('#201c74', '#7060d8'), enamel('#08082c', '#2c2470'); CPG, CPGD = _t('#94683c', '#fce4b8'), _t('#6c4828', '#d0ac7c')
HUES = [(LIM, LIML), ('#0a9c5c', '#2cd498'), (CYA, CYAL), (VIO, VIOL), (MAG, MAGL), ('#d84c10', '#f88c40'), (GLO, GLOL)]
hue = lambda u: HUES[min(6, max(0, int(u * 7)))]
WHT, WHTL = '#8cc8e0', '#d8f0f8'
# ---- the body: a bud that hangs, wrapped in long petals
SP = Limb([(0, 34, 1.6), (0, 29, 1.8), (0, 23, 1.2), (0, 16, .8), (0, 10, 1.0), (0, 6, 1.4)], [4.0, 7.2, 7.4, 4.8, 2.4, 1.0], (1, 0, 0), 1, 18); a.add('body', skin_(SP, 0, .8, 12, DUS, 18), 'c')
a.add('body', ball((0, 33.5, 1.4), (6.4, 3.2, 5.6), PRLD, None, 2))
def petal(ang, u0, u1, w, k0, k1, col, flare=0.0, n=6):
    R_ = []
    for i in range(n): t = i / (n - 1); u = u0 + (u1 - u0) * t; ww = w * (math.sin(math.pi * (.2 + .78 * t)) ** .8 if i else .62); R_.append([ring_at(SP, u, math.radians(ang + q_ * ww), k0 + (k1 - k0) * t - .03 * abs(q_)) + out_at(SP, u, math.radians(ang)) * flare * t ** 3 for q_ in (-1, -.5, 0, .5, 1)])
    return armor(R_, SP.pos((u0 + u1) / 2), col, CPG, .5, 6, 4, .4, None)
for row, (n_, u0, u1, w, k0, k1, fl) in enumerate(((5, .60, .98, 40, 1.10, 1.9, 1.2), (6, .40, .82, 36, 1.12, 1.6, 3.0), (7, .10, .62, 31, 1.14, 1.32, 3.4))):
    for i in range(n_): an = 180 + (i + (.5 if row % 2 else 0)) * 360 / n_; a.add('body' if row else 'root', petal(an, u0, u1, w, k0, k1, (DUSL, PRLD, PRL)[row], fl))
ST = []
for i in range(9): t = i / 8; u = .02 + .90 * t; w = (15 - 7 * t) * (1 + .5 * (1 - t) ** 3); ST.append([ring_at(SP, u, math.radians(180 + q_ * w), 1.40 + .42 * t ** 1.5 - .05 * abs(q_)) for q_ in (-1, -.5, 0, .5, 1)])
ST.append([p + Vector((0, -2.6, -.6)) * (1 - abs(q_) * .6) - Vector((p.x * .5, 0, 0)) for p, q_ in zip(ST[-1], (-1, -.5, 0, .5, 1))]); a.add('body', armor(ST, (0, 20, 2), DUS, CPG, .5, 12, 4, .45, None))
for i in range(7): t = .08 + .125 * i; c = catmull([r_[2] for r_ in ST], 40)[int(t * 40)]; one(a, 'body', organs([(c + Vector((0, 0, -.6)), (0, .12, -1), 1.35 - .11 * i, 1.45, UP)], hue(i / 6.99)[0]), organs([(c + Vector((0, 0, -1.0)), (0, .12, -1), .62 - .05 * i, 1.45, UP)], hue(i / 6.99)[1])[1:])
# ---- its roots: torn out of the ground once, and still looking for it
rn = random.Random(4)
for i in range(11):
    an = i / 11 * math.tau; r_ = (6.5, 10.5, 8.2)[i % 3]; D = Vector((math.cos(an), 0, math.sin(an))); P = [Vector((0, 15, 1)) + D * 1.2, Vector((0, 11, 1)) + D * 2.8, Vector((0, 8.4, 1)) + D * (r_ * .62) + Vector((rn.uniform(-1, 1), 0, rn.uniform(-1, 1))), Vector((0, 4.4, 1)) + D * r_ * .95, Vector((0, (1.2, 2.0, .8)[i % 3], 1)) + D * r_ * (.8, 1.25, 1.0)[i % 3]]
    a.add('root', gnarl(P, [1.5, 1.2, .85, .5, .06], DUSL if i % 2 else DUS, 7, 11, .12, 1.6)); L_ = Limb(P, [1.5, 1.2, .85, .5, .06]); one(a, 'root', organs([(L_.pos(u) + D * L_.r(u) * .9, D + UP * .2, .42 * (1.2 - u), 1.6, L_.frame(u)[0]) for u in (.4, .58, .74)], hue(i / 11)[0]))
# ---- the horns
HN = Limb([(3.5, 25.0, 1.2), (11.4, 18.8, 1.6), (22.5, 17.8, 1.0), (32, 25.8, 0), (36.4, 39.5, -1.4), (34.6, 53, -3.0), (27.6, 65, -5.0)], [4.4, 5.4, 5.2, 4.4, 3.3, 2.0, .08], (0, 0, 1), .86, 14)
a.add2('horn', skin_(HN, 0, 1, 26, DUS, 14), 'c')
for i in range(12): u = .06 + .072 * i; [a.add2('horn', s) for s in plate_(HN, u, u + .088, 112, 1.05, .14, (PRL, PRLL)[i % 2], CPG, 10, .14, at=8, saw=.10)]
for i in range(11):
    u = .13 + .072 * i; h_ = hue(i / 10.99); r_ = 1.45 * (1.12 - .62 * u); O_ = organs([(ring_at(HN, u, math.radians(212), 1.04), out_at(HN, u, math.radians(212)), r_, 1.35, HN.frame(u)[0])], h_[0]); two(a, 'horn', O_); two(a, 'horn', organs([(ring_at(HN, u, math.radians(212), 1.04) + out_at(HN, u, math.radians(212)) * r_ * .3, out_at(HN, u, math.radians(212)), r_ * .5, 1.35, HN.frame(u)[0])], h_[1])[1:])
for i, (u, L) in enumerate(((.24, 5.0), (.36, 7.0), (.48, 8.4), (.60, 7.6), (.72, 5.6))): n = out_at(HN, u, 0); P_ = ring_at(HN, u, 0, .9); t = HN.frame(u)[0]; two(a, 'horn', scythe([P_, P_ + (n * .55 + t * .4) * L, P_ + (n * .72 + t * 1.15) * L], [L * .30, L * .26, .05], (0, .05, -1), .7, (DUSL, PRLL, CPG), -1, 5))
# ---- the head
HM, HA, HS = rot(-9, 0, 0), Vector((0, 38.5, -4.2)), 1.12; H, X = head_of(a, 'head', HM, HA, HS)
rw = lambda y, *p, back=3.4: [(x, y + dy, z) for x, z, dy in p] + [(0, y, back)]
FA = [rw(12.4, (0, -1.4, 1.8), (.7, -1.5, 1.4), (1.9, -1.0, .6), (2.9, .3, 0), (2.4, 2.0, .2)), rw(8.6, (0, -3.2, .2), (.9, -3.8, 0), (2.8, -3.0, -.2), (4.4, -.9, .3), (3.8, 2.4, .4)), rw(4.6, (0, -3.8, -1.2), (.8, -5.2, -1.3), (2.6, -5.0, -.2), (5.2, -2.2, 1.9), (4.8, 2.2, 1.8)), rw(3.0, (0, -3.8, -.8), (.75, -4.9, -.9), (2.2, -3.8, -.4), (4.7, -1.6, 1.6), (4.6, 2.2, 1.6)),
      rw(.2, (0, -3.8, 0), (.7, -5.2, -.2), (2.0, -4.5, -.7), (4.4, -2.0, .3), (4.1, 2.0, .6)), rw(-3.4, (0, -3.7, 0), (.7, -5.1, 0), (2.0, -4.3, 0), (3.7, -2.3, .5), (3.1, 1.6, .4)), rw(-7.6, (0, -3.3, .6), (.7, -4.6, 0), (1.7, -3.9, 0), (2.7, -2.3, .5), (2.0, .8, .3), back=2.0), rw(-12.6, (0, -2.9, 3.6), (1.0, -3.6, 0), (1.35, -3.2, .5), (1.4, -2.6, 1.4), (1.0, -1.8, 2), back=-1.2)]
X(carved(FA, [PRLL, PRL, DUSD, DUS], lambda i, j: 2 if j == 0 or (i == 2 and j in (1, 2)) or (i == 3 and j == 2) else 3 if j >= 4 else 1 if j == 3 else 0, 24)); X(tube([(0, 6.6, -3.75), (0, 1.0, -4.1), (0, -4.0, -4.0), (0, -8.6, -3.5)], [.12, .3, .36, .1], WHT, 5, 10, 1, (1, 0, 0)), mt='g')
for y_, z_ in ((-1.4, -4.6), (-4.4, -4.5), (-7.4, -4.1)): H(claw((.75, y_, z_), (-1, -.25, -.1), .85, .3, PRLL, 0, 4))
m = rot(0, -31, 0) @ rot(0, 0, 25); C_ = (2.95, 3.7, -4.3); H(plate([(-1.9, -.45), (-.6, -.82), (.6, -.7), (2.2, .5), (.7, .62), (-.9, .22)], .5, WHT, m, C_), plate([(-1.0, -.2), (-.1, -.46), (.7, -.3), (1.4, .26), (.2, .28)], .5, WHTL, m, (C_[0], C_[1], C_[2] - .22)), mt='g')
H(tube([(.35, 2.6, -5.5), (2.0, 4.2, -5.6), (4.4, 6.3, -3.3), (6.2, 9.6, -.2)], [.3, .7, .75, .05], CPG, 6, 9, .8, (0, 1, 0), 26), tube([(.9, 1.6, -5.2), (2.8, 2.2, -4.2), (4.6, 4.4, -2.2)], [.12, .34, .06], CPG, 5, 7, .8, (0, 1, 0), 26))
for y_, x_, z_, k_ in ((.55, 3.0, -4.35, .62), (-1.75, 2.75, -4.15, .44)): m2 = rot(0, -38, 0) @ rot(0, 0, 20); H(plate([(-1.5 * k_, -.5 * k_), (.3 * k_, -.8 * k_), (1.6 * k_, .4 * k_), (.2 * k_, .5 * k_)], .5, DUSD, m2, (x_, y_, z_))); H(plate([(-1.15 * k_, -.3 * k_), (.3 * k_, -.52 * k_), (1.2 * k_, .3 * k_), (.2 * k_, .3 * k_)], .5, WHT, m2, (x_ + .05, y_, z_ - .16)), mt='g')
# the third eye: a gem in which all of its thoughts meet
G0 = [(0, 7.4, -4.5), (1.25, 9.2, -4.0), (0, 12.6, -2.9), (-1.25, 9.2, -4.0)]; X(plate([(-1.75, 0), (0, -2.5), (1.75, 0), (0, 4.2)], .7, CPG, rot(17, 0, 0), (0, 9.2, -3.45), .3)); X(plate([(-1.15, 0), (0, -1.7), (1.15, 0), (0, 3.0)], .9, WHT, rot(17, 0, 0), (0, 9.2, -3.7), .5), plate([(-.55, .1), (0, -.7), (.55, .1), (0, 1.5)], .9, WHTL, rot(17, 0, 0), (0, 9.3, -3.95), .5), mt='g')
# cheeks of pearl that stand off the face; light falls through the gap
CK = lambda s, mt='m': a.add2('cheek', moved(s, HM, HA, HS), mt)
for y0, dx, w, L in ((0, 0, 1.0, 1.0), (2.2, 1.7, .8, .84), (4.4, 3.2, .62, .66)):
    P = [(5.0 + dx, 8.2 + y0 * 1.6, 1.0 + dx * .5), (6.5 + dx, 3.4 + y0, -.8 + dx * .6), (5.9 + dx, -3.0 * L + y0, -1.8 + dx * .6), (3.4 + dx * 1.1, -9.6 * L + y0, -2.6 + dx * .6)]
    for s, mt in scythe(P, [1.0 * w, 2.7 * w, 2.4 * w, .06], (.75, 0, -.65), .6, ((PRLL, PRL, PRLD)[int(dx > 0) + int(dx > 2)], PRLL, CPG), -1, 9): CK(s, mt)
CK(tube([(4.6, 6.4, -1.0), (5.1, 2.0, -2.0), (4.4, -3.0, -2.6), (2.6, -9.0, -3.0)], [.1, .32, .3, .05], VIOL, 5, 10), 'g')
# the spire, and four blades that rise with it
SR = Limb([(0, 48.0, -2.4), (0, 53.0, .8), (0, 59.0, 2.2), (0, 66.5, .4)], [3.9, 3.3, 2.0, .06], (1, 0, 0), .8, 10); a.add('spire', skin_(SR, 0, 1, 10, DUS, 10), 'c'); [a.add('spire', s) for u in (0, .17, .34, .51, .68) for s in plate_(SR, u, u + .2, 118, 1.06, .22, PRLL, CPG, 8, .16, saw=.2, at=0)]
for q_ in (1, -1):
    for x, y, dx, L in ((2.4, 47.4, .30, 12.5), (4.0, 45.6, .62, 9.6)): D = Vector((q_ * dx, 1, .14)).normalized(); P_ = Vector((q_ * x, y, -.6)); one(a, 'spire', scythe([P_ - D, P_ + D * L * .45 + Vector((q_ * 1.0, 0, .4)), P_ + D * L + Vector((-q_ * .6, 0, -.6))], [1.0, 1.7, .05], (.1 * q_, 0, -1), .5, (PRL, PRLL, CPG), q_, 6))
# ---- its hands hang in the air on their own: three fingers and a thumb, long and patient
def hand3(sg):
    W = Vector((20, 12.5, -15)); T = lambda s, mt='m': [a.add2(sg, moved(x, rot(-14, 12, -10), tuple(W), 1.6), q_) for x, q_ in flat(s, mt)]
    T(tube([(0, -1.0, .2), (0, .8, 0), (0, 2.4, 0), (0, 3.6, .2)], [1.0, 1.7, 1.9, 1.5], DUS, 10, 7, .56, V3), 'c'); T(armor([[(-1.7, .2, .6), (0, 0, 1.2), (1.7, .2, .6)], [(-1.9, 2.0, .7), (0, 2.0, 1.4), (1.9, 2.0, .7)], [(-1.5, 3.8, .6), (0, 4.0, 1.2), (1.5, 3.8, .6)]], (0, 2, -.5), PRL, CPG, .25, 4, 4, .2, None)); T(ring(1.3, .3, CPG, (0, -1.3, .2), None, 14, 5)); T(tube([(0, -1.7, .2), (.2, -4.0, .8), (.6, -8.0, 2.4)], [1.2, .9, .05], PRLL, 7, 6, .8, V3, 26))
    for x, an, L, c in ((-1.3, -13, 1.0, 16), (0, 1, 1.14, 12), (1.3, 14, 1.0, 18), (-1.9, -58, .8, 14)):
        p = Vector((x, 3.4 if L > .85 else 1.2, 0)); d = Vector((math.sin(math.radians(an)), math.cos(math.radians(an)), -.12)); P = [p]
        for k, l_ in enumerate((2.3, 1.9, 1.7)): e = math.radians(c * k); P.append(P[-1] + Vector((d.x * (1 - .3 * k), d.y * math.cos(e), -math.sin(e) - .1)).normalized() * l_ * L)
        T(tube(P, [.56, .52, .44, .3], DUSL, 7, 7, 1, (1, 0, .1)), 'c'); T([ball(tuple(P[k]), .66 - .06 * k, CPG, None, 1) for k in (1, 2)]); D = (P[3] - P[2]).normalized(); T(tube([P[3] - D * .5, P[3] + D * 1.1 + Vector((0, 0, -.2)), P[3] + D * 2.4 + Vector((0, 0, -.9))], [.42, .32, .02], PRLL, 6, 5))
    T(organs([((0, 1.9, -1.05), (0, 0, -1), .75)], WHT))
hand3('hand')
# ---- five thoughts on their way from the horns to the head
for nm, (x, y, z), k, i in (('ideaA', (17.5, 43.5, -4.5), 1.25, 1), ('ideaB', (24.0, 50.0, -5.5), 1.0, 3), ('ideaC', (14.5, 54.0, -4.0), .85, 5)):
    a.seg2(nm, (x, y, z)); two(a, nm, lathe([(.02, 2.5 * k), (1.25 * k, .3 * k), (.02, -2.5 * k)], hue(i / 6.99)[0], 4, (x, y, z), None, 20), mt='g'); two(a, nm, ring(2.6 * k, .24 * k, CPG, (x, y, z), rot(24, 0, 22), 18, 4), [spike((x + q_ * 2.5 * k * math.cos(math.radians(22)), y + q_ * 2.5 * k * math.sin(math.radians(22)), z), (q_ * math.cos(math.radians(22)), q_ * math.sin(math.radians(22)), 0), 1.5 * k, .4 * k, PRLL, 4) for q_ in (1, -1)])
# ---- what it lifted without noticing
for i in range(12):
    an = i / 12 * math.tau + .2; r_ = 16.5 + 2.6 * math.sin(i * 2.4); a.add('orbit', rock((math.cos(an) * r_, 3.4 + 1.6 * math.sin(i * 1.9), math.sin(an) * r_), (3.4 + (i % 3) * 1.0, 2.4 + (i % 2) * 1.2, 3.0), (_t('#0c4850', '#3c9c94'), _t('#143c5c', '#4884a4'))[i % 2], i, 11, rot(i * 31, i * 47, 0)))
out['Axiom'] = a
