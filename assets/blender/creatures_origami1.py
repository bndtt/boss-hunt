"""The Foldaway Isles' first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_origami1.py [-- look back Chatterfrog]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from origami_kit import *
from origami_kit import _t
out = {}

# ------------------------------------------------------------------ Chatterfrog: its mouth is a fortune-teller. Pick a colour. Pick a number. It has already picked you
f = Asset('Chatterfrog').seg('body', (0, 2.4, 1.6))
for nm_, y in (('U', 1), ('D', -1)): f.seg2('mouth' + nm_, (.05, 4.0 + .05 * y, -.6), 'body')
f.seg('tongue', (0, 3.9, -.8), 'body').seg2('front', (2.2, 2.6, -.6), 'body').seg2('hop', (2.3, 2.4, 3.0), 'body').seg('hearts', (0, 6, 0))
FROG = LEAF.but('dot', ('#d6f08c', '#f6ffd0'), 1.15); FR2 = Paper('#1e6a4c', '#7cd68c'); BEL = Paper('#c0a050', '#fff0b0')
C = Vector((0, 4.0, -.7)); s_ = 2.75; D_ = 5.0
for y, U in ((1, 'U'), (-1, 'D')):
    A, O, S, T, C0 = (.1, s_ * y, .1), (s_ * 1.16, s_ * 1.12 * y, .9), (s_, 0, .1), (.75, .02 * y, -D_), (.05, 0, .5); tilt = rot(25 * y, 0, 0); W = lambda ps: moved(ps, C, tilt)
    mid = Vector((1.2, 1.2 * y, -1.4)); o_ = W(outward([[A, O, T], [O, S, T]], mid)); b_ = W(outward([[A, C0, S, O]], mid)); i1, i2 = W(outward([[C0, A, T]], mid)), W(outward([[C0, S, T]], mid))
    for sg, k, (c1, c2) in (('R', 1, ((CORAL, SUN), (COBALT, ROSE))[y < 0]), ('L', -1, ((SUN, TEAL), (VIOLET, SUN))[y < 0])):
        g = (lambda p: p) if k > 0 else mx; F(f, 'mouth' + U + sg, g(o_), FROG if y > 0 else BEL.but('dot', ('#e8b84a', '#ffd97a'), 1.15), edge=.16); F(f, 'mouth' + U + sg, g(b_), FR2); F(f, 'mouth' + U + sg, g(i1), c1, edge=.16); F(f, 'mouth' + U + sg, g(i2), c2, edge=.16)
        for d in range({(1, 1): 1, (1, -1): 2, (-1, 1): 3, (-1, -1): 4}[(y, k)]): # the numbers, for those who cannot read yet
            q = W([[(.55 + .62 * (d % 2) + .1, .06 * -y, -1.1 - .75 * (d // 2) - .2 * (d % 2))]])[0][0]; q = Vector((q.x * k, q.y, q.z)); f.add('mouth' + U + sg, lathe([(.02, 0), (.22, 0), (.22, .05), (.02, .05)], '#fffaf0', 7, tuple(q), tilt @ rot(0 if y < 0 else 180, 0, 0), 20))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(6, -q * 24, -q * 6); e = Vector((q * 1.85, 7.7, -1.9)); F(f, 'mouthU' + sg, tubep([(q * 1.7, 6.5, .1), tuple(e + Vector((0, 0, 1.1)) * .5), tuple(e + m @ Vector((0, 0, -.1)))], [1.25, 1.3, 1.18], 7, 0, (0, 1, 0)), FROG.but(), edge=.1); eyep(f, 'mouthU' + sg, tuple(e + m @ Vector((0, 0, -.1))), 1.04, m, (-q * .2, .1), lid=FR2)
bd = [half((0, 6.5, .3), (2.5, 5.9, .1), (3.1, 3.6, 0), (2.0, 1.2, -.1), (0, .9, -.2)), half((0, 6.3, 2.0), (2.5, 5.3, 2.2), (3.3, 3.0, 2.4), (2.2, .7, 2.2), (0, .5, 2.0)), half((0, 4.4, 4.8), (1.7, 3.7, 4.7), (2.2, 2.1, 4.6), (1.5, .7, 4.4), (0, .5, 4.2)), half((0, 2.2, 6.6), (.5, 1.9, 6.6), (.6, 1.5, 6.6), (.4, 1.1, 6.6), (0, 1.0, 6.6))]
F(f, 'body', sections(bd), FROG, edge=.15)
F(f, 'tongue', [[(-.5, 3.6, -.6), (.5, 3.6, -.6), (.6, 2.9, -3.4), (-.6, 2.9, -3.4)], [(-.6, 2.9, -3.4), (.6, 2.9, -3.4), (.55, 3.6, -4.9), (-.55, 3.6, -4.9)], [(-.55, 3.6, -4.9), (.55, 3.6, -4.9), (.5, 2.9, -6.2), (-.5, 2.9, -6.2)]], ROSE, CORAL, .12, .1)
for q, sg in ((1, 'R'), (-1, 'L')):
    g = (lambda p: p) if q > 0 else mx
    F(f, 'front' + sg, g(tubep([(2.1, 2.9, -.3), (3.7, 1.9, -1.5), (3.6, .35, -1.9)], [.8, .62, .34], 4, 45)), FR2, edge=.1); F(f, 'front' + sg, g([[(3.6, .12, -1.5), (2.6, .12, -3.2), (3.3, .3, -3.0)], [(3.6, .12, -1.5), (3.3, .3, -3.0), (3.7, .12, -3.6), (4.1, .3, -3.0)], [(3.6, .12, -1.5), (4.1, .3, -3.0), (4.8, .12, -3.1)]]), LEAF, FR2, .1)
    # the spring: one strip, folded over and over
    Z = [(2.6, 3.4, 3.4), (4.9, 5.4, 1.4), (4.0, 2.7, 4.9), (5.2, 2.1, 1.8), (4.4, .6, 4.8), (5.0, .3, 2.6)]; F(f, 'hop' + sg, g([p for a, b in zip(Z, Z[1:]) for w in (.95,) for p in [[Vector(a) + Vector((-w * .8, -.1, 0)), Vector(a) + Vector((w * .8, .1, 0)), Vector(b) + Vector((w * .8, .1, 0)), Vector(b) + Vector((-w * .8, -.1, 0))]]]), FROG.but('stripe', ('#d6f08c', '#f6ffd0'), .9), FR2, .1, .16)
    F(f, 'hop' + sg, g([[(5.0, .14, 3.2), (3.9, .14, .6), (4.7, .32, .8)], [(5.0, .14, 3.2), (4.7, .32, .8), (5.2, .14, .1), (5.7, .32, .8)], [(5.0, .14, 3.2), (5.7, .32, .8), (6.5, .14, .7)]]), LEAF, FR2, .1)
for i, (x, y, z, k) in enumerate(((3.4, 9.4, -1.4, .5), (-3.8, 8.6, .6, .42), (1.4, 10.4, 2.0, .46))): c_ = (CORAL, SUN, ROSE)[i]; F(f, 'hearts', moved([[(0, -1, 0), (1, .2, 0), (.55, .9, 0), (0, .45, 0)], [(0, -1, 0), (0, .45, 0), (-.55, .9, 0), (-1, .2, 0)]], (x, y, z), rot(0, 40 * i - 30, 12), k * 1.1), c_, c_, .08, .08)
out['Chatterfrog'] = f

# ------------------------------------------------------------------ Chainipede: one more link for every party it was invited to. It was never not invited
c = Asset('Chainipede'); LK = [(0, 2.35, 12.6 - 2.62 * i) for i in range(6)] + [(0, 3.7, -2.7), (0, 6.2, -4.0)]; NM = ['ringF', 'ringE', 'ringD', 'ringC', 'ringB', 'ringA', 'neckA', 'neckB']
for i, nm_ in enumerate(NM): c.seg(nm_, LK[i], 'neckA' if nm_ == 'neckB' else None)
c.seg('head', (0, 7.4, -4.4), 'neckB').seg('blow', (0, 8.4, -6.6), 'head').seg('hat', (0, 11.0, -4.6), 'head').seg2('curl', (1.2, 10.6, -5.2), 'head').seg('tail', (0, 2.4, 14.6), 'ringF').seg('bits', (0, 8, 2))
for n_ in 'ABCDEF': c.seg2('leg' + n_, (1.3, 2.4, LK['FEDCBA'.index(n_)][2]))
HP = (CORAL, SUN, TEAL, VIOLET, ROSE, LEAF, COBALT, CORAL)
for i, nm_ in enumerate(NM):
    P_ = HP[i]; m = {6: rot(48, 0, 0), 7: rot(68, 0, 0)}.get(i, rot(0, 0, 0)) @ (rot(0, 0, 90) if i % 2 else rot(0, 0, 0)); R_ = 1.98 if i % 2 else 1.86; bs = band(LK[i], R_, 1.7, m, 12)
    F(c, nm_, bs[::2], P_.but('stripe' if i % 3 == 0 else None, ('#e8dcc4', '#fffaf0'), .55), CREAM, .12, .2); F(c, nm_, bs[1::2], P_.but('dot' if i % 3 == 1 else 'stripe' if i % 3 == 0 else None, ('#e8dcc4', '#fffaf0'), .8 if i % 3 else .55), CREAM, .12, .2)
for n_ in 'ABCDEF': # each step is a pleat
    z = LK['FEDCBA'.index(n_)][2]; P_ = HP['FEDCBA'.index(n_)]
    for q, sg in ((1, 'R'), (-1, 'L')):
        Z = [(1.5, 2.3, z), (2.7, 3.5, z), (3.5, 2.0, z), (4.3, 2.3, z), (4.7, .2, z), (5.4, .12, z - .1)]; g = (lambda p: p) if q > 0 else mx
        F(c, 'leg' + n_ + sg, g([[Vector(a) - Vector((0, 0, w)), Vector(a) + Vector((0, 0, w)), Vector(b) + Vector((0, 0, w2)), Vector(b) - Vector((0, 0, w2))] for (a, b), w, w2 in zip(zip(Z, Z[1:]), (.6, .55, .5, .45, .4), (.55, .5, .45, .4, .28))]), P_, CREAM, .1, .16)
H = Vector((0, 8.9, -4.8)); hd = lambda x, y, z: tuple(H + Vector((x, y, z)))
rows = [[(math.cos(a) * r, y, math.sin(a) * r) for a in [math.radians(22.5 + 45 * k) for k in range(8)]] for r, y in ((1.25, -2.1), (2.35, -1.0), (2.5, .5), (1.7, 1.9))]; F(c, 'head', moved(sections(rows), H), SUN, edge=.15)
F(c, 'head', moved(sections([[(x * 1.03, y, z * 1.03) for x, y, z in r] for r in ([(math.cos(a) * 2.42, -.98, math.sin(a) * 2.42) for a in [math.radians(22.5 + 45 * k) for k in range(8)]], [(math.cos(a) * 2.18, -1.3, math.sin(a) * 2.18) for a in [math.radians(22.5 + 45 * k) for k in range(8)]])]), H), CORAL, edge=0)
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 26, 0); eyep(c, 'head', hd(q * 1.06, .3, -2.12), .92, m, (-q * .3, -.1), lid=CORAL if q > 0 else None); c.add('head', disc(hd(q * 1.75, -.62, -1.72), .36, '#ff8aa0', rot(0, -q * 45, 0), 8))
    # ribbons, curled along a pair of scissors
    pts = [Vector((q * 1.3, 10.5, -5.3)), Vector((q * 2.0, 12.4, -6.0))] + [Vector((q * (3.0 + .16 * k + math.cos(a) * .95 * .93 ** k), 13.2 + math.sin(a) * .95 * .93 ** k, -6.2 - .06 * k)) for k in range(13) for a in (math.radians(150 - 48 * k),)]
    P0 = catmull(pts, 26); w = .3; F(c, 'curl' + sg, [[a - V3_ * w, a + V3_ * w, b + V3_ * w, b - V3_ * w] for V3_ in (Vector((0, 0, 1)),) for a, b in zip(P0, P0[1:])], (TEAL, ROSE)[q > 0], (TEAL, ROSE)[q > 0], 0, .1)
hat = [(math.cos(a), math.sin(a)) for a in [math.radians(20 + 40 * k) for k in range(9)]]; HT, tip = Vector((.35, 10.6, -4.6)), Vector((.95, 15.0, -4.3)); F(c, 'hat', outward([[HT + Vector((x * 1.55, 0, z * 1.55)), HT + Vector((x2 * 1.55, 0, z2 * 1.55)), tip] for (x, z), (x2, z2) in zip(hat, hat[1:] + hat[:1])], HT + Vector((0, 1, 0))), VIOLET.but('stripe', ('#e0a820', '#ffe47a'), 1.0, 26), edge=.1)
for i in range(14): a = i * 2.4; y = 1 - 2 * (i + .5) / 14; r = math.sqrt(1 - y * y); d = Vector((math.cos(a) * r, y, math.sin(a) * r)); u = d.cross(Vector((.1, 1, .2))).normalized() * .2; F(c, 'hat', [[tip + d * .1 - u, tip + d * .1 + u, tip + d * .95]], (SUN, CORAL)[i % 2], (SUN, CORAL)[i % 2], 0, .06)
F(c, 'head', tubep([hd(0, -.85, -2.0), hd(0, -1.0, -3.0)], [.34, .42], 6, 0, (0, 1, 0)), COBALT, edge=.07)
BL = [Vector((0, 7.86, -7.4))] + [Vector((0, 7.1 + math.sin(a) * r, -9.4 - math.cos(a) * r)) for k in range(17) for a, r in ((math.radians(92 - 42 * k), 1.5 * .925 ** k),)]; w = Vector((.52, 0, 0)); F(c, 'blow', [[a - w, a + w, b + w, b - w] for a, b in zip(BL, BL[1:])], CORAL.but('stripe', ('#e8dcc4', '#fffaf0'), .5), ROSE, .09, .12); F(c, 'blow', [[a - w, a + w, b + w, b - w] for a, b in zip([Vector((0, 7.86, z)) for z in (-4.4, -5.9)], [Vector((0, 7.86, z)) for z in (-5.9, -7.4)])], CORAL.but('stripe', ('#e8dcc4', '#fffaf0'), .5), ROSE, .09, .12)
F(c, 'tail', [[(q * .5 * (1 - u), 2.4, 14.2), (q * .5 * (1 - u) + .3, 2.4, 14.2), (dx + .5, y, z), (dx, y, z)] for q, u in ((1, 0),) for dx, y, z in ((-1.4, 3.6, 17.2), (-.2, 4.6, 17.8), (1.0, 3.4, 17.4), (.3, 2.2, 18.0))], SUN, CORAL, .09, .1)
for i in range(9): a = i * 2.4; F(c, 'bits', moved([[(-.3, -.2, 0), (.3, -.2, 0), (.3, .2, 0), (-.3, .2, 0)]], (math.cos(a) * (3 + .3 * i), 6 + (i * 2.7) % 5 - 1, math.sin(a) * (4 + .5 * i)), rot(40 * i, 70 * i, 20)), HUES[i % 7], HUES[i % 7], 0, .06)
out['Chainipede'] = c

# ------------------------------------------------------------------ Homework Hawk: the dog never ate it. It flew off, and took the red pen along
h = Asset('HomeworkHawk').seg('body', (0, 9.6, 0)).seg('head', (0, 10.0, -4.6), 'body').seg('beak', (0, 9.9, -7.6), 'head').seg2('wingA', (.5, 10.0, .6), 'body').seg('wingBR', (5.6, 11.2, 1.6), 'wingAR').seg('wingBL', (-5.6, 11.2, 1.6), 'wingAL').seg('tail', (0, 9.8, 5.6), 'body').seg('legs', (0, 8.2, 1.2), 'body').seg('sums', (0, 10, 0))
RL = RULED = Paper('#a8b0c8', '#f2f4fa', 'line', ('#3c6cc4', '#6c9cf0'), .74); RLB = RULED.but('line', None, .74, 90); RPEN = Paper('#a01428', '#ff4a50'); PENC = Paper('#b87808', '#ffd24a')
F(h, 'body', sections([half((0, 10.5, -5.0), (.5, 10.3, -5.0), (0, 8.9, -4.8)), half((0, 10.7, -2.0), (1.25, 10.2, -1.6), (0, 7.8, -1.2)), half((0, 10.5, 3.0), (1.15, 10.0, 3.0), (0, 7.9, 2.8)), half((0, 10.2, 6.6), (.4, 9.9, 6.6), (0, 9.1, 6.4))]), RLB, edge=.13)
# the mark, in red, where everybody can see it
def pen(sg, pts, w, up=Vector((0, 1, 0))): F(h, sg, [[a - s, a + s, b + s, b - s] for a, b in zip(pts, pts[1:]) for a, b in ((Vector(a), Vector(b)),) for s in ((b - a).cross(up).normalized() * w,)], RPEN, RPEN, 0, .34)
for q, sg in ((1, 'R'), (-1, 'L')):
    g = (lambda p: p) if q > 0 else mx; g1 = lambda p: (q * p[0], p[1], p[2])
    F(h, 'wingA' + sg, g([[(.35, 10.4, -4.4), (.35, 10.2, 5.4), (5.6, 11.3, 4.6), (5.6, 11.6, -.8)]]), RL, RL.but('line', None, .74, 0), .15, .14)
    F(h, 'wingB' + sg, g([[(5.6, 11.6, -.8), (5.6, 11.3, 4.6), (7.0, 11.8, 6.4), (8.2, 12.3, 3.9)], [(5.6, 11.6, -.8), (8.2, 12.3, 3.9), (9.6, 12.9, 6.2), (12.6, 13.8, 5.2)]]), RL, RL, .15, .14); F(h, 'wingB' + sg, g([[(8.2, 12.3, 3.9), (9.6, 12.9, 6.2), (10.4, 13.1, 4.6)], [(10.4, 13.1, 4.6), (12.0, 13.6, 7.2), (12.6, 13.8, 5.2)]]), RL, RL, .12, .14)
    on = lambda x, z: g1((x, 10.4 + (x - .35) * .222 + (z + 4.4) * -.025 + .02, z)); pen('wingA' + sg, [on(1.7, -3.6), on(1.7, 5.0)], .07); [h.add('wingA' + sg, lathe([(.02, -.1), (.24, -.1), (.24, .1), (.02, .1)], '#4a5c8c', 8, on(.95, z), rot(0, 0, q * 12.5), 20)) for z in (-1.6, 1.2, 4.0)]
    if q > 0: pen('wingAR', [on(2.8, 3.4), on(2.8, -.2), on(4.6, -.2)], .2); pen('wingAR', [on(2.8, 1.5), on(4.0, 1.5)], .2); P_ = [on(3.6 + math.cos(a) * 1.75, 1.5 + math.sin(a) * 2.5) for a in [k / 14 * math.tau for k in range(15)]]; pen('wingAR', P_, .09)
    else: P_ = [on(3.6 + math.cos(a) * 1.3, 1.5 + math.sin(a) * 1.3) for a in [k / 12 * math.tau for k in range(13)]]; pen('wingAL', P_, .09); pen('wingAL', [on(3.0, 1.9), on(3.6, 2.3), on(4.2, 1.9)], .09); [pen('wingAL', [on(x, 1.0), on(x, 1.35)], .11) for x in (3.2, 4.0)]
    F(h, 'body', tubep([(q * .5, 8.6, .6), (q * .8, 7.4, 1.4), (q * .8, 6.6, .9)], [.42, .34, .2], 4, 45), PENC, edge=0); [F(h, 'legs', outward([[(q * .8 - .14, 6.7, z0), (q * .8 + .14, 6.7, z0), (q * .8, 6.0, z0 + dz)], [(q * .8 - .14, 6.7, z0), (q * .8 + .14, 6.7, z0), (q * .8, 6.75, z0 + dz * .4)]], (q * .8, 6.4, .9)), PENC, PENC, 0, .1) for z0, dz in ((.6, -.8), (1.1, .8))]
hw = [half((0, 11.0, -4.4), (.9, 10.8, -4.4), (1.1, 9.9, -4.4), (.5, 9.0, -4.4), (0, 8.9, -4.4)), half((0, 12.1, -5.6), (1.25, 11.7, -5.7), (1.4, 10.4, -5.6), (.8, 9.4, -5.4), (0, 9.2, -5.4)), half((0, 11.9, -7.0), (.9, 11.5, -7.2), (1.05, 10.5, -7.2), (.65, 9.7, -7.0), (0, 9.6, -7.0))]; F(h, 'head', sections(hw), RLB, edge=.13); [F(h, 'head', outward([[(x - .4, 11.9, -5.2), (x + .4, 11.9, -5.2), (x, 12.0, -4.4)], [(x - .4, 11.9, -5.2), (x, 12.0, -4.4), (x * 1.6, 13.3 - abs(x), -3.4)], [(x + .4, 11.9, -5.2), (x, 12.0, -4.4), (x * 1.6, 13.3 - abs(x), -3.4)], [(x - .4, 11.9, -5.2), (x + .4, 11.9, -5.2), (x * 1.6, 13.3 - abs(x), -3.4)]], (x, 12.1, -4.8)), RPEN if x == 0 else RL, edge=.06) for x in (-.7, 0, .7)]
BKM = rot(-112, 0, 0); h.add('beak', lathe([(.8, 0), (.82, .5), (.72, .6), (.34, 1.9), (.02, 1.9)], lambda p, n: mix(rgb('#a86a38'), rgb('#ffdca8'), .5 + .4 * n[1] - .1 * n[2]), 7, (0, 10.45, -6.9), BKM, 20)); h.add('beak', lathe([(.8, -.1), (.86, .1), (.84, .56), (.74, .58)], _t('#b87808', '#ffd24a'), 7, (0, 10.45, -6.9), BKM, 20)); h.add('beak', lathe([(.36, 1.85), (.02, 2.8)], INKP, 7, (0, 10.45, -6.9), BKM, 20))
for q, sg in ((1, 'R'), (-1, 'L')): eyep(h, 'head', (q * 1.12, 11.0, -6.55), .56, rot(0, -q * 58, 0), (-q * .3, -.1), '#ffe690'); F(h, 'head', [[(q * .42, 11.15, -7.7), (q * 1.4, 11.65, -7.0), (q * 1.75, 12.35, -5.4), (q * .9, 11.95, -7.0)]], RPEN, RPEN, 0, .24)
F(h, 'tail', [[(0, 10.0, 5.4), (x0, 9.95, 9.6), (x1, 9.7 + .3 * k, 9.9), ] for k, (x0, x1) in enumerate(((-3.2, -1.6), (-1.5, 0), (1.5, 0), (3.2, 1.6)))], RL, RL, .13, .14); pen('tail', [(-2.5, 10.05, 8.4), (0, 10.25, 8.5), (2.5, 10.05, 8.4)], .08)
h.add('legs', lathe([(.02, -3.2), (.3, -3.2), (.3, 1.5), (.36, 1.5), (.36, 3.4), (.02, 3.4)], _t('#a01428', '#ff4a50'), 7, (0, 6.3, .9), rot(0, 0, 90) @ rot(0, 0, 4), 20)); h.add('legs', lathe([(.28, -3.2), (.05, -4.0), (.02, -4.3)], '#d8d4e0', 7, (0, 6.3, .9), rot(0, 0, 94), 20)); h.add('legs', box((-2.4, 6.55, .56), (1.9, .12, .12), '#f4ecdc', rot(0, 0, 4)))
for i, (x, y, z, kind) in enumerate(((6.4, 6.4, -3, 'x'), (-7, 7.4, 2, '='), (-4, 15.4, -2, '2'), (5, 16, 3, '='), (8.4, 9, 6, 'x'))): # sums that fell off
    m = rot(0, 25 * i, 10 * i); w = lambda *p: tuple(Vector((x, y, z)) + m @ Vector(p)); S2 = {'x': [((-.5, -.5, 0), (.5, .5, 0)), ((-.5, .5, 0), (.5, -.5, 0))], '=': [((-.5, .22, 0), (.5, .22, 0)), ((-.5, -.22, 0), (.5, -.22, 0))], '2': [((-.4, .6, 0), (.4, .6, 0)), ((.4, .6, 0), (.4, .05, 0)), ((.4, .05, 0), (-.4, -.05, 0)), ((-.4, -.05, 0), (-.4, -.6, 0)), ((-.4, -.6, 0), (.4, -.6, 0))]}[kind]; [F(h, 'sums', tubep([w(*a), w(*b)], [.12, .12], 4), COBALT, edge=0) for a, b in S2]
out['HomeworkHawk'] = h
finish(out, dict(Chatterfrog=10, Chainipede=16, HomeworkHawk=17), sys.argv, (.30, .52, .62))
