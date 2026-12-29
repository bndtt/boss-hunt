"""Xenith, its scenery and its boss gate: a planet nobody has ever stood on, at the height of its noon. Rock hovers with its roots hanging down, plants of glass and pearl open and close, and along the whole road a river flows through the air. Behind the arena a mountain hangs in the sky with its peak downwards, and the river climbs round it.
sh tools/blender.sh scenery_xeno.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from xeno_kit import *
from xeno_kit import _t, _shape
from chart_kit import resize
import region_kit
fresh()
S = Asset('XenithScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, *T, mt='m', a=S): [a.add(nm, s, q) for s, q in flat(T, mt)]
G_ = lambda nm, *t: A_(nm, *t, mt='g')
# petrol rock under a coral sky, moss in turquoise and lime, roots of pearl; rose, amber and violet glass; the black enamel of those who were here before
RK, RKL, RKD = _t('#1c4454', '#4c8c94'), _t('#2c5c6c', '#70acac'), _t('#122c40', '#306470'); TQ, TQL, TQV = _t('#127468', '#48c8a8'), _t('#3c8c3c', '#a8d85c'), _t('#4c4c9c', '#9c98e0')
RT, RTD = _t('#74689c', '#ccc0dc'), _t('#584880', '#a090bc'); ROS, ROSL, AMG, AMGL, VIG, VIGL = P3('#7c2058', '#d45c94', '#f8b0c4'), P3('#a03c70', '#ec84ac', '#fcd0d8'), P3('#8c4c10', '#e09c38', '#f8dc90'), P3('#a8681c', '#f0bc58', '#fcecb8'), P3('#442c94', '#8c6cdc', '#c8b8f8'), P3('#5c44ac', '#a88cec', '#dcd0fc')
TT = lambda f: (lambda p, n: f(p, n, .55)); BLK, BLKL = enamel('#10122a', '#38407c'), enamel('#1c2046', '#5460a4'); WA, WAL, WAD = _t('#1c68c0', '#44a4ec'), _t('#78bce0', '#c8ecf8'), _t('#0c3c94', '#2470cc'); LAQ, LAQL = '#0c94a8', '#3cc4cc'
def stone(c, size, seed=0, n=14, m=None, top=TQ, side=RK, k=.55): f = lambda p, nn: top(p, nn) if nn[1] > k else side(p, nn); return rock(c, size, f, seed, n, m)
def isle(c, r, h, seed=0, top=TQ, side=RK, roots=6, L=1.0, n=9, thin=False):
    """A piece of ground that hovers: green above, a torn cone of rock below, its roots still hanging from it."""
    q = random.Random(seed); c = Vector(c); O = [(i / n * math.tau, r * q.uniform(.78, 1.12)) for i in range(n)]; lv = ((1.0, 0), (1.04, -.16), (.74, -.42), (.36, -.76)); G = [[c + Vector((math.cos(a) * k * f, h * y + q.uniform(-.05, .05) * h, math.sin(a) * k * f)) for a, k in O] for f, y in lv]; T, B_ = [], [[], []]; mid = c + UP * h * .1; tip = c + Vector((q.uniform(-.2, .2) * r, -h, q.uniform(-.2, .2) * r))
    for i in range(n):
        j = (i + 1) % n; T.append(facing([mid, G[0][i], G[0][j]], UP))
        for a, b, w in zip(G, G[1:], (0, 1, 0)): o = (a[i] + b[j]) / 2 - c; (T if a is G[0] else B_[(i + w) % 2]).append(facing([a[i], a[j], b[j], b[i]], Vector((o.x, .1 * h, o.z))))
        B_[i % 2].append(facing([G[3][i], G[3][j], tip], (G[3][i] - c) - UP * h * .3))
    o = [_shape(T, top), _shape(B_[0], side), _shape(B_[1], RKD if side is RK else side)]
    for i in range(roots):
        a = q.uniform(0, math.tau); k = q.uniform(.15, .75); p = c + Vector((math.cos(a) * r * k, -h * (.45 - .1 * k) - h * .25 * (1 - k), math.sin(a) * r * k)); l_ = L * h * q.uniform(.6, 1.3); w = r * .045
        o.append(tube([p + UP * h * .15, p - UP * l_ * .4 + Vector((q.uniform(-.1, .1) * r, 0, q.uniform(-.1, .1) * r)), p - UP * l_ + Vector((q.uniform(-.2, .2) * r, 0, q.uniform(-.2, .2) * r))], [w * 1.5, w, w * .15], RT if i % 2 else RTD, 3 if thin else 4, 3 if thin else 5))
    return o
def stream(P, W_, n=None, seg=0, flat_=.13, foam=0, drops=0, seed=1, face=(0, -.3, -1), fish=0, slips=0):
    """Water that flows through the air: a wide flat band, deep blue in the middle and light along its torn edges, with slips of water that have left it, drops, and fish of light that swim in it. face = where its broad side looks, or f(point)."""
    L = Limb(P, W_, (0, 1, .01)); n = n or len(P) * 5; q = random.Random(seed); fc = face if callable(face) else (lambda p: face); ph = q.uniform(0, 6); S_ = (-1, -.76, 0, .76, 1); F = [[], [], []]
    def at(u):
        t = L.frame(u)[0]; f = Vector(fc(L.pos(u))); f = (f - t * f.dot(t)).normalized(); return L.pos(u), t.cross(f), f, L.r(u)
    G = []
    for i in range(n + 1):
        u = i / n; p, b, f, r = at(u); end = min(1, min(u, 1 - u) * 9); k = [1 + end * .20 * math.sin(i * 1.9 + ph + e * 1.3) for e in (-1, 1)]; G.append([(p + b * x * r * k[0 if x < 0 else 1] + f * r * .22 * end * math.sin(i * .8 + x * 1.6 + ph), f, r) for x in S_])
    for g, h in zip(G, G[1:]):
        for j in range(4):
            for s_ in (1, -1): th = [v[2] * flat_ * (0 if m_ in (0, 4) else 1) * s_ for v, m_ in ((g[j], j), (g[j + 1], j + 1), (h[j + 1], j + 1), (h[j], j))]; F[1 if j in (0, 3) else 0 if (j == 1) == (s_ > 0) else 2].append(facing([v[0] + v[1] * w_ for v, w_ in zip((g[j], g[j + 1], h[j + 1], h[j]), th)], g[j][1] * s_))
    for i in range(slips): # leaf-shaped slips beside the band, and light ones on it
        u0, ln, on = q.uniform(.06, .8), q.uniform(.07, .16), i % 2; o_ = q.choice((-1, 1)) * q.uniform(1.35, 1.8) if not on else q.uniform(-.4, .4); R_ = []
        for j in range(5): p, b, f, r = at(u0 + ln * j / 4); w = math.sin(math.pi * j / 4) * r * (.10 if on else .24); c = p + b * o_ * r + f * r * ((flat_ * 1.6 + .2) if on else 0); R_.append((c - b * w, c + b * w, f, r))
        for a_, c_ in zip(R_, R_[1:]): F[1 if on or i % 4 == 0 else 0] += [facing([v + a_[2] * s_ * .06 for v in (a_[0], a_[1], c_[1], c_[0])], a_[2] * s_) for s_ in ((1,) if on else (1, -1))]
    o = [_shape(f, c) for f, c in zip(F, (WA, WAL, WAD)) if f]
    for s in o: s.hard = 50
    for i in range(drops): u = q.uniform(.03, .97); p, b, f, r = at(u); o.append(ball(tuple(p + b * r * q.choice((-1, 1)) * q.uniform(1.25, 2.1) + f * r * q.uniform(-.4, .4)), r * q.uniform(.07, .17), WAL if i % 2 else WA, None, 1))
    for i in range(fish):
        u = (i + q.uniform(.25, .75)) / fish; p, b, f, r = at(u); t = L.frame(u)[0]; k = r * .34; c = p + f * r * (flat_ + .34) + b * r * q.uniform(-.35, .35); o.append((_shape([facing(X_, f) for X_ in ([c + t * k * 1.5, c + b * k * .55, c - t * k * .7, c - b * k * .55], [c - t * k * .5, c - t * k * 1.6 + b * k * .7, c - t * k * 1.6 - b * k * .7])], GLO if i % 2 else '#c8488c'), 'g'))
    return o
def ripple(r, y, w=.3, c=(0, 0, 0), n=18): return hoop(r, [(0, .06), (w, .06), (w, -.06), (0, -.06)], [WAL] * 4, None, tuple(Vector(c) + UP * y), n)
def reeds(c, n, r, h, cols, seed=1, w=.5, lean=.25): q = random.Random(seed); c = Vector(c); return locks([(c + Vector((math.cos(a) * k, -.3, math.sin(a) * k)), (math.cos(a) * lean + q.gauss(0, .08), 1, math.sin(a) * lean + q.gauss(0, .08)), (math.cos(a), .1, math.sin(a)), h * q.uniform(.6, 1.1), w * q.uniform(.8, 1.2), q.uniform(-.1, .04), i % len(cols), .3) for i in range(n) for a, k in [(q.uniform(0, math.tau), r * math.sqrt(q.random()))]], list(cols), 40)
def bell(p0, p1, r, cols, glow, n=7, up=1, stem=.3):
    """A flower of glass at p1 on a bent stem; up = 1 looks at the sky, -1 hangs."""
    p0, p1 = Vector(p0), Vector(p1); m = (p0 + p1) / 2 + Vector(((p1 - p0).x * .4 + .3, (p1 - p0).y * .16, 0)); D = Vector((((p1 - m).x) * .2, up, -.2)).normalized(); s = turn_to(D); o = [tube([p0, m, p1], [stem, stem * .8, stem * .6], RT, 6, 7, 1, V3)]
    L = [(p1 + s @ Vector((math.cos(a) * r * .2, 0, math.sin(a) * r * .2)), s @ Vector((math.cos(a) * .85, 1, math.sin(a) * .85)), s @ Vector((-math.cos(a), .6, -math.sin(a))), r * 1.75, r * 1.05, .22, i % len(cols), .16) for i, a in enumerate([k / n * math.tau for k in range(n)])]; o.append(locks(L, list(cols), 50))
    return o + [(lathe([(.02, -r * .1), (r * .26, r * .15), (r * .2, r * .6), (.02, r * .95)], glow, 6, tuple(p1), s), 'g'), lathe([(.02, -r * .4), (r * .3, -r * .05), (.02, r * .1)], RTD, 6, tuple(p1), s, 30)]
def mono(c, h, w, m=None, signs=2, seed=1, light=LAQ, d=.45, col=BLK):
    """A stone of the people who are gone: black enamel, smooth, curved like a tooth, with their round signs in it."""
    m = m or I3; c = Vector(c); W = lambda x, y, z: c + m @ Vector((x, y, z)); bow = lambda u: .16 * h * u * u; O = lambda u, k=1.0: [W(x * w * (.5 - .22 * u) * k, u * h, z * w * d * (.5 - .2 * u) * k + bow(u)) for x, z in ((-1, -.3), (-.55, -1), (.55, -1), (1, -.3), (.7, 1), (-.7, 1))]; o = [(loft([O(u) for u in (-.05, .3, .6, .88)] + [[W(x * w * .1, h * (1.0 + .05 * x), bow(1)) for x in (-1, -.5, .5, 1, .5, -.5)]], col, 24), 'm')]
    for i in range(signs): u = .30 + .24 * i; o.append((rune(seed + i * 3, lambda x, y, u=u: W(x, u * h + y, bow(u + y / h) - w * d * (.5 - .2 * (u + y / h))), w * .24, .15, .07, light, m @ Vector((0, .1, -1))), 'g'))
    return o
def orb(c, r, col, sub=2): return ball(tuple(c), r, col, None, sub)

# ---- step 1, the hunting ground: glass reeds, a rock that has let go, water that falls upwards
nm = seg('floatT'); A_(nm, stone((0, .5, 0), (6.4, 2.6, 5.4), 1), isle((.4, 11.6, 0), 4.4, 6.0, 3, TQ, RK, 7, .8), stone((-1.0, 12.6, .6), (3.4, 3.4, 3.0), 5), bell((1.8, 12.0, -.6), (2.8, 16.6, -.9), 1.0, (ROS, ROSL), GLO), reeds((-1.6, 12.0, -1.8), 7, 1.2, 2.6, (AMG, AMGL), 4, .4), [orb((x, y, z), r, RKL, 1) for x, y, z, r in ((1.4, 3.0, .6, .5), (-.9, 4.0, -.6, .36), (.4, 5.0, .2, .28))])
nm = seg('hornT'); A_(nm, [scythe([(x, -.6, z), (x + d * .2, h * .4, z - .4), (x + d, h * .8, z + .3), (x + d * 2.2, h, z + 1.0)], [w, w * .9, w * .6, .05], (0, .1, -1), .8, (RKD, RK, RKL), 1, 7) for x, z, d, h, w in ((-1.0, 0, 1.8, 15, 3.4), (2.0, .8, 2.2, 10, 2.4), (-3.0, .6, -1.4, 8, 2.2))], stone((0, .3, 0), (8, 2.2, 5), 6), reeds((0, 1.0, -1.6), 9, 2.8, 3.2, (AMG, AMGL), 6, .5))
nm = seg('reedL'); A_(nm, reeds((0, 0, 0), 12, 1.6, 4.4, (AMG, AMGL, ROSL), 2, .55, .35))
nm = seg('pebbL'); A_(nm, stone((0, .3, 0), (3.6, 1.6, 3.0), 3, 11), stone((-.4, 2.3, .1), (1.7, 1.0, 1.5), 4, 10), stone((.2, 3.6, 0), (1.0, .7, .9), 5, 9), reeds((1.2, .4, -.8), 4, .5, 1.6, (AMG, AMGL), 5, .3))
nm = seg('shellL'); A_(nm, tube([(math.cos(a) * r, .7 + r * .3 + math.sin(a) * r * .9, .2 + .5 * a / 6) for a, r in [(i * .7, 2.0 * math.exp(-.17 * i)) for i in range(13)]], [1.0, .75, .5, .3, .16, .05], PRL, 8, 26, 1, (0, 0, 1)), stone((0, .1, 0), (3.6, .9, 2.4), 2, 10))
nm = seg('archB'); A_(nm, tube([(-9.0, -1, .6), (-8.4, 6, .2), (-4.6, 13.0, 0), (2.0, 14.4, .3), (7.6, 9.4, 0), (9.4, -1, -.4)], [3.4, 2.4, 2.0, 1.9, 2.1, 3.2], lambda p, n: TQ(p, n) if n[1] > .6 else RK(p, n), 7, 14, .8, (0, 0, 1), 18), [tube([(x, y, .2), (x + .4, y - L * .5, -.3), (x - .2, y - L, .2)], [.32, .22, .03], RT if i % 2 else RTD, 5, 5) for i, (x, y, L) in enumerate(((-5.4, 11.0, 5.0), (-3.0, 12.4, 7.0), (-.4, 13.0, 4.4), (2.2, 12.8, 8.0), (4.6, 11.0, 5.0)))], isle((-1.6, 5.6, .4), 1.7, 2.6, 4, TQL, RKL, 3, .6, 7), bell((-1.6, 5.7, .4), (-1.2, 8.6, .2), .8, (ROS, ROSL), GLO), reeds((-6.4, 0, -2.6), 8, 1.6, 3.6, (AMG, AMGL), 7), stone((7.4, .2, -2.6), (4.4, 2.2, 3.4), 9), reeds((8.4, 1, -3.2), 6, 1.2, 3.0, (AMG, ROSL), 8))
nm = seg('riseB'); O_ = [(math.cos(i / 12 * math.tau) * 7.6 * (1 + .08 * math.sin(i * 3)), math.sin(i / 12 * math.tau) * 5.4 * (1 + .08 * math.cos(i * 2))) for i in range(12)]; A_(nm, [stone((x, .3, z), (3.8, 1.8 + .5 * (i % 3), 3.2), i, 10) for i, (x, z) in enumerate(O_)], lathe([(.02, .62), (7.4, .55), (7.4, .1)], WA, 14, (0, 0, 0)), [ripple(r, .66) for r in (2.6, 4.6)])
A_(nm, stream([(0, .4, 0), (.6, 5, .4), (-.6, 10, -.2), (.8, 15.4, .2)], [3.4, 1.8, 1.6, .9], 16, 0, .3, 0, 5, 3, (0, 0, -1), 2, 4), [orb((x, y, z), r, WAL if i % 2 else WA) for i, (x, y, z, r) in enumerate(((1.4, 17.6, 0, 1.0), (.2, 19.6, .4, .7), (1.2, 21.2, -.2, .45), (-2.2, 6.0, 1, .5), (2.8, 9, -.6, .55), (-2.0, 13.4, .4, .6)))], bell((-6.2, .6, -2.0), (-7.4, 6.4, -2.4), 1.2, (VIG, VIGL), GLO), bell((6.0, .6, 1.6), (7.6, 8.0, 1.8), 1.35, (ROS, ROSL), GLO))

# ---- step 2, the nursery: trees like shepherds' crooks with lights in their glass
def crook(c, h, k=1.0, flip=1, seed=1, lamps=3):
    c = Vector(c); P = [c - UP * .5, c + Vector((flip * -.5 * k, h * .35, 0)), c + Vector((flip * .2 * k, h * .72, 0))]; C = c + Vector((flip * 2.3 * k, h * .78, 0)); P += [C + Vector((-flip * math.cos(a) * r * k, math.sin(a) * r * k, 0)) for a, r in ((.35, 2.4), (1.2, 2.5), (2.2, 2.2), (3.3, 1.7), (4.4, 1.2), (5.6, .75))]; o = [tube(P, [.85 * k, .62 * k, .5 * k, .42 * k, .36 * k, .3 * k, .24 * k, .18 * k, .1 * k], PRL, 7, 24, 1, V3), [spike(c + UP * .2, (math.cos(a), .35, math.sin(a)), 2.4 * k, .5 * k, RTD, 4) for a in (0, 1.6, 3.2, 4.8)]]
    for i, (a, r) in enumerate(((1.0, 2.5), (2.4, 2.2), (-.1, 2.35))[:lamps]): p = C + Vector((-flip * math.cos(a) * r * k, math.sin(a) * r * k, 0)); L = (1.5, 2.2, 1.3)[i] * k; o += [rod(p, p - UP * L, .06 * k, GOLD, 3), (lathe([(.02, .5 * k), (.4 * k, .2 * k), (.6 * k, -.4 * k), (.3 * k, -1.0 * k), (.02, -1.5 * k)], GLO, 6, tuple(p - UP * (L + .5 * k))), 'g'), locks([(p - UP * L, (math.cos(b), -1.0, math.sin(b)), (math.cos(b), .8, math.sin(b)), 1.15 * k, .85 * k, -.15, j % 2, .2) for j, b in enumerate([x / 5 * math.tau for x in range(5)])], [VIG, VIGL], 50)]
    return o
nm = seg('crookT'); A_(nm, crook((-1.0, 0, 0), 14.6, 1.2, 1, 1), stone((-1.0, .1, 0), (4.4, 1.4, 3.6), 3, 11, None, TQV), reeds((-2.4, .2, -1.4), 6, .9, 2.4, (VIG, VIGL), 3, .4))
nm = seg('bellT'); A_(nm, bell((0, -.3, 0), (1.6, 13.0, 0), 2.6, (ROS, ROSL), GLO, 8, 1, .55), bell((-.4, -.3, .4), (-3.0, 8.4, .6), 1.7, (VIG, VIGL), GLO, 7, 1, .4), bell((.3, -.3, -.5), (3.6, 6.0, -1.0), 1.3, (ROS, ROSL), GLO, 7, 1, .3), stone((0, .1, 0), (4.2, 1.2, 3.4), 7, 11, None, TQV))
nm = seg('budL'); A_(nm, bell((0, -.2, 0), (.5, 3.0, 0), 1.0, (ROS, ROSL), GLO, 6), bell((.2, -.2, .3), (-1.2, 1.9, .4), .7, (VIG, VIGL), GLO, 6))
nm = seg('eggL'); A_(nm, stone((0, .1, 0), (3.8, 1.2, 3.2), 4, 11, None, TQV), [(orb((x, y, z), r, GLO, 1), 'g') if i == 1 else orb((x, y, z), r, PRL) for i, (x, y, z, r) in enumerate(((-.7, 1.2, 0, .9), (.7, 1.05, -.5, .7), (.2, 1.0, .8, .75)))], locks([(Vector((math.cos(a) * 1.5, .3, math.sin(a) * 1.4)), (math.cos(a) * .5, 1, math.sin(a) * .5), (math.cos(a), 0, math.sin(a)), 2.2, .7, -.25, i % 2, .3) for i, a in enumerate([k / 7 * math.tau for k in range(7)])], [VIG, VIGL]))
nm = seg('fernL'); A_(nm, [tube([(0, 0, 0), (math.cos(a) * .8, 2.0, math.sin(a) * .8), (math.cos(a) * 2.2, 2.6, math.sin(a) * 2.2), (math.cos(a) * 2.6, 1.7, math.sin(a) * 2.6), (math.cos(a) * 2.1, 1.6, math.sin(a) * 2.1)], [.24, .2, .14, .1, .05], RT if i % 2 else PRLD, 5, 9) for i, a in enumerate([k / 6 * math.tau for k in range(6)])])
nm = seg('groveB'); A_(nm, crook((-6.0, 0, 1), 15.4, 1.15, 1, 2), crook((6.6, 0, .4), 12.6, 1.0, -1, 3), crook((.4, 0, 2.6), 18.0, 1.1, 1, 4, 2), [stone((x, .2, z), (5, 1.8, 4), i, 11, None, TQV) for i, (x, z) in enumerate(((-6.0, 1), (6.6, .6), (.4, 2.4)))], bell((-1.4, 0, -2.6), (-2.2, 5.0, -3.0), 1.3, (ROS, ROSL), GLO), reeds((2.6, 0, -2.6), 9, 1.8, 3.4, (VIG, VIGL, ROSL), 9))
nm = seg('nestB'); A_(nm, isle((0, 9.4, 0), 6.6, 7.4, 8, TQV, RK, 9, .7, 11), [spike((math.cos(a) * 5.4, 9.2, math.sin(a) * 5.4), (math.cos(a) * .55, 1, math.sin(a) * .55), 5.0 + (i % 3), .8, PRL if i % 2 else PRLD, 5) for i, a in enumerate([k / 11 * math.tau for k in range(11)])], [(orb((x, 11.2, z), 1.7, GLO, 2), 'g') if i == 0 else orb((x, 11.0, z), 1.6, PRL) for i, (x, z) in enumerate(((0, -1.6), (-2.2, .8), (2.2, .6)))], [stone((x, .3, z), (5, 2.4, 4), i + 3, 11, None, TQV) for i, (x, z) in enumerate(((-4, 1), (4.4, 0), (0, -2)))], stream([(0, .5, .6), (.5, 2.6, .3), (0, 4.4, 0)], [1.6, .9, .4], 6, 0, .3))

# ---- step 3, the field of rings: whoever built them left the middle empty
def hring(c, R_, w, m, seed=1, col=BLK, rim=GOLD, part=None, seg_=26, light=LAQ): return [hoop(R_, [(w, .0), (w * .4, w * .62), (-w * .6, w * .5), (-w, 0), (-w * .6, -w * .5), (w * .4, -w * .62)], [col, col, BLKL, BLKL, col, col], m, c, seg_, None, part, 24), (hoop(R_, [(-w * .2, w * .60), (.1 * w, w * .64), (.1 * w, -w * .64), (-w * .2, -w * .60)], [light] * 4, m, c, seg_, None, (part[0] + .01, part[1] - .01) if part else None), 'g') if light else []]
nm = seg('ringT'); A_(nm, hring((0, 6.6, 0), 6.4, 1.5, rot(90, 0, 0), 1, BLK, GOLD, (.02, .80)), stone((-1, .2, .2), (8, 2.4, 4.4), 4, 12, None, TQL), stone((-5.2, .6, -.6), (3, 3, 3), 5, 11, None, TQL), reeds((3, .6, -1.6), 6, 1.2, 2.4, (AMG, AMGL), 2, .4))
nm = seg('monoT'); A_(nm, mono((0, 0, 0), 16.5, 5.2, rot(0, 0, 4), 2, 1), mono((3.8, 0, 1.6), 8.6, 3.2, rot(0, -14, -9), 1, 4), stone((.8, .1, -.4), (7.4, 1.6, 4.6), 3, 12, None, TQL))
nm = seg('discL'); A_(nm, hring((0, .7, 0), 1.9, .5, rot(14, 0, 10), 1, BLK, GOLD, None, 16), orb((0, 1.5, 0), .62, GOLD, 1))
nm = seg('toothL'); A_(nm, mono((0, 0, 0), 5.4, 2.4, rot(0, 10, -8), 1, 2), stone((.2, .05, -.2), (3, .9, 2.4), 6, 10, None, TQL))
nm = seg('ballL'); A_(nm, orb((0, 1.9, 0), 1.3, BLKL), (ring(1.36, .12, LAQ, (0, 1.9, 0), rot(20, 0, 14), 14, 4), 'g'), stone((0, 0, 0), (2.8, .8, 2.4), 7, 10, None, TQL))
nm = seg('orreryB'); A_(nm, hring((0, 10.4, 0), 9.0, 1.3, rot(74, 24, 0), 1, BLK, GOLD, None, 30), hring((0, 10.4, 0), 6.4, 1.0, rot(28, 0, 16), 2, BLKL, GOLD, None, 26, GLO), orb((0, 10.4, 0), 2.5, GOLD), orb((6.1, 8.8, 2.2), .9, PRL), stone((0, .2, 0), (10, 2.6, 6), 9, 13, None, TQL), mono((0, 0, 1.2), 7.0, 3.0, rot(8, 0, 0), 0, 1))
nm = seg('courtB'); A_(nm, [mono((math.sin(a) * 8.0, 0, math.cos(a) * 5.4 + .6), h, 3.6, rot(0, math.degrees(a) * .55, 0), 1 if abs(a) < 1.7 else 0, i) for i, (a, h) in enumerate(((-1.5, 11.0), (-.75, 14.5), (0, 18.0), (.75, 14.0), (1.5, 9.0)))], lathe([(.02, .7), (4.6, .7), (5.0, .3), (5.0, -.3)], BLKL, 16), (ring(3.4, .16, LAQ, (0, .72, 0), None, 18, 4), 'g'), orb((0, 4.4, 0), 1.5, GOLD), [stone((x, .1, z), (3.4, 1.4, 2.6), i, 10, None, TQL) for i, (x, z) in enumerate(((-6.4, -2.4), (6.6, -2.0)))])

# ---- step 4, the mirror marsh: splinters as tall as trees, and drops that have not fallen yet
nm = seg('mirrorT'); A_(nm, pane([(-3.0, -.6, .4), (2.4, -.6, .4), (3.4, 8.6, .9), (.6, 15.6, 1.6), (-2.6, 10.0, 1.0)], (0, .1, -1), None, .02, 0, .35, .7, 4), pane([(2.6, -.5, -.8), (5.6, -.5, -.2), (5.0, 7.6, .2), (3.4, 8.4, -.4)], (.3, .1, -1), None, .02, 0, .3, .5, 6), stone((0, .1, 0), (7, 1.4, 4), 4, 12), reeds((-3, 0, -1), 6, .9, 2.8, (ROS, ROSL), 7, .4))
def drop(c, r, m=None): return lathe([(a * r, b * r) for a, b in ((.02, 1.9), (.18, 1.45), (.52, .9), (.86, .35), (1.0, -.15), (.92, -.52), (.66, -.84), (.32, -.98), (.02, -1.0))], CHR, 14, tuple(c), m, 60)
nm = seg('dropT'); A_(nm, (drop((0, 10.4, 0), 2.6), 'c'), (drop((2.8, 5.6, .6), 1.3), 'c'), (drop((-2.4, 4.4, -.4), .9), 'c'), lathe([(.02, .5), (4.4, .42), (4.8, 0), (.02, -.3)], WA, 14), [ripple(r, .5, .24, n=14) for r in (1.4, 2.8)], [stone((math.cos(a) * 4.8, 0, math.sin(a) * 4.4), (2.8, 1.5, 2.2), i, 10) for i, a in enumerate((.4, 1.9, 3.4, 5.0))])
nm = seg('glintL'); A_(nm, pane([(-1.2, -.2, 0), (.9, -.2, 0), (1.3, 3.0, .4), (-.3, 4.8, .7)], (0, .2, -1), None, .02, 0, .2, .35, 3), pane([(1.0, -.2, -.5), (2.2, -.2, -.2), (1.7, 2.4, 0)], (.3, .2, -1), None, .02, 0, .16, .3, 5))
nm = seg('dripL'); A_(nm, (drop((0, 2.0, 0), .95), 'c'), (drop((1.3, 3.4, .3), .5), 'c'), lathe([(.02, .3), (1.9, .25), (2.1, 0)], WA, 11))
nm = seg('poolL'); A_(nm, lathe([(.02, .34), (2.4, .28), (2.6, 0)], WAD, 12), ripple(1.0, .36, .2, n=12), reeds((1.8, 0, .8), 6, .7, 3.0, (ROS, ROSL), 4, .4), stone((-1.8, 0, .8), (1.8, 1.1, 1.5), 3, 9))
nm = seg('giantB'); A_(nm, (drop((0, 9.0, 0), 5.2), 'c'), [(drop((x, y, z), r), 'c') for x, y, z, r in ((6.6, 5.0, 1, 1.5), (-6.4, 6.4, .6, 1.2), (5.4, 13.0, 0, 1.0))], lathe([(.02, .6), (8.0, .5), (8.6, 0)], WA, 18), [ripple(r, .64, .35) for r in (2.4, 5.0)], [stone((math.cos(a) * 8.4, .1, math.sin(a) * 6.4), (3.6, 2.0, 3.0), i, 10) for i, a in enumerate((.3, 1.3, 2.4, 3.5, 5.6))], reeds((-6, .4, -3.4), 8, 1.2, 3.6, (ROS, ROSL), 6))
nm = seg('shardB'); A_(nm, pane([(-4.4, -.8, .6), (.6, -.8, .4), (2.4, 10, 1.4), (-.6, 20.4, 2.6), (-3.8, 13, 1.6)], (-.1, .1, -1), None, .0, 0, .45, .9, 8), pane([(1.6, -.6, -1.0), (7.0, -.6, .4), (8.4, 9.0, 1.2), (4.6, 13.6, 1.2)], (.25, .1, -1), None, .02, 0, .4, .8, 11), pane([(-9.0, -.6, .2), (-5.0, -.6, -.8), (-5.4, 7.0, 0), (-8.6, 9.6, .8)], (-.3, .1, -1), None, .02, 0, .35, .7, 14), stone((0, .2, .4), (16, 1.8, 6), 5, 14), reeds((3.6, .4, -2.4), 9, 2.0, 3.0, (ROS, ROSL), 3))

# ---- step 5, where the world-ship came down: its hull is still white, and the moss has not dared to touch it
HL, HLD, HLA = _t('#646490', '#c0bcd6'), _t('#4c4c78', '#9490b0'), _t('#94400c', '#e88438')
nm = seg('ribT'); A_(nm, [scythe([(x, -.8, z), (x - 2.6 * k, 6 * k, z), (x - 1.8 * k, 12.4 * k, z), (x + 2.6 * k, 16.4 * k, z)], [2.0 * k, 2.3 * k, 1.8 * k, .1], (0, 0, 1), 1.5 * k, (HLD, HL, HLA), 1, 8) for x, z, k in ((-.6, 0, 1.0), (3.4, .8, .72))], stone((.8, .1, 0), (7, 1.5, 4), 5, 12), (rune(5, lambda x, y: (-1.9 + x, 6.6 + y, -.8), .9, .16, .06, CYA), 'g'))
nm = seg('finT'); A_(nm, armor([[(-3.4, -.6, .4), (0, -.6, -.6), (3.4, -.6, .4)], [(-2.6, 7, .8), (.6, 7, -.2), (3.8, 7, .8)], [(-.2, 14.6, 1.8), (1.8, 14.8, 1.2), (3.6, 14.2, 1.8)]], (0, 7, 6), HL, HLA, .7, 5, 4, .5, HLD), stone((0, .1, .4), (8, 1.6, 4.6), 6, 12), (tube([(-1.4, 2.4, -.75), (-.8, 6.4, -.5), (1.6, 9.4, .1), (2.0, 12.6, .6)], [.16] * 3, CYA, 4, 8), 'g'))
nm = seg('plateL'); A_(nm, armor([[(-2.2, 0, -.8), (0, .5, -1.0), (2.2, 0, -.6)], [(-2.0, 1.5, .8), (.2, 2.1, .6), (2.4, 1.3, .9)], [(-1.2, 2.2, 2.2), (.6, 2.8, 2.2), (2.2, 1.8, 2.4)]], (0, -3, 2), HL, HLA, .3, 3, 3, .3, HLD))
nm = seg('cellL'); A_(nm, lathe([(.9, 0), (1.05, .4), (.7, .6), (.7, 2.4), (1.05, 2.6), (.9, 3.0), (.02, 3.0)], HL, 9, (0, 0, 0), rot(0, 0, -12), 24), (lathe([(.78, .75), (.78, 2.25)], CYA, 9, (0, 0, 0), rot(0, 0, -12)), 'g'))
nm = seg('sparL'); A_(nm, scythe([(-.8, -.3, 0), (-1.2, 2.6, 0), (.4, 5.4, 0)], [1.0, 1.1, .05], (0, 0, 1), .7, (HLD, HL, HLA), 1, 5), stone((-.4, 0, 0), (2.8, .9, 2.2), 8, 9))
nm = seg('hullB')
for i in range(5):
    y_ = lambda a: 9.0 * math.sin(a); x0 = -9 + 4.4 * i; k = 1 - .10 * i; A_(nm, hoop(9.4 * k, [(.9, .7), (.9, -.7), (-.7, -.6), (-.7, .6)], [HLA, HLD, HLD, HL], rot(0, 0, 90) @ rot(0, 90, 0), (x0, -.4, 1), 16, None, (.02, .48) if i % 2 else (.04, .42 + .02 * i), 24))
A_(nm, [armor([[Vector((x, math.sin(a) * 9.8 * k - .4, 1 - math.cos(a) * 9.8 * k)) for a in A] for x, k in ((x0, k0), (x0 + 4.2, k0 - .1))], (x0 + 2, 0, 1), HL, HLA, .4, 2, 4, .4, HLD) for x0, k0, A in ((-8.8, 1.0, (.2, .55, .9, 1.2)), (-4.4, .9, (.9, 1.25, 1.6, 1.95)), (0, .8, (.15, .5, .85, 1.1)), (4.4, .7, (.7, 1.1, 1.5, 1.8)))], stone((-4, .1, 2), (12, 2, 9), 4, 13), stone((6, .1, 1), (9, 1.6, 7), 5, 13), reeds((8, .4, -3), 7, 1.4, 3.2, (AMG, AMGL), 5)); G_(nm, orb((-2, 2.6, 1), 2.0, CYA, 1))
nm = seg('engineB'); EM = rot(66, 24, 0); A_(nm, lathe([(4.2, 7.0), (6.6, 5.0), (7.2, 1.0), (6.6, -2.6), (5.8, -2.8), (6.0, 1.0), (4.8, 4.2), (.02, 5.0)], HL, 18, (0, 8.0, 1), EM, 28), [lathe([(7.3 - .1 * i, y), (7.7 - .1 * i, y - .3), (7.7 - .1 * i, y - 1.0), (7.3 - .1 * i, y - 1.2)], HLA, 18, (0, 8.0, 1), EM, 28) for i, y in enumerate((2.4, -.6))], [blade([Vector((0, 8.0, 1)) + EM @ Vector((math.cos(a) * r, h, math.sin(a) * r)) for r, h in ((1.0, .6), (3.2, .3), (5.6, .8))], [.8, 1.5, 1.2], EM @ UP, .3, (HLD, HLD, HL), 1) for a in [k / 7 * math.tau for k in range(7)]], stone((0, .2, 2), (13, 3.4, 9), 7, 14)); G_(nm, lathe([(.02, -.6), (1.4, .2), (1.4, 1.4), (.02, 1.6)], CYA, 9, (0, 8.0, 1), EM))

# ---- to both sides: torn ledges, and above them the river that has never touched the ground
END = (30.0, -3.6)
for nm, sd in (('cliffR', 2), ('cliffS', 9)):
    seg(nm); q = random.Random(sd); R_ = nm == 'cliffR'; N = 6; XS = [-26.6 + 53.2 * i / N for i in range(N + 1)]; H1 = [6.4] + [q.uniform(4.6, 8.4) for _ in range(N - 1)] + [6.4]; H2 = [14.4] + [q.uniform(11.0, 18.0) for _ in range(N - 1)] + [14.4]; Z1 = [0] + [q.uniform(-1.6, .8) for _ in range(N - 1)] + [0]; F = [[], [], []]
    for i in range(N):
        a, b = XS[i], XS[i + 1]; m_ = (a + b) / 2; v = Vector; f = lambda P, d, k: F[k].append(facing([v(p) for p in P], d)); za, zb = Z1[i], Z1[i + 1]; ha, hb, ja, jb = H1[i], H1[i + 1], H2[i], H2[i + 1]; mz = min(za, zb) - q.uniform(.4, 1.6); my = (ha + hb) / 2 * q.uniform(.35, .6)
        c = (m_, my, mz); [f(t, (0, 0, -1), k) for t, k in ((((a, -.5, za), (b, -.5, zb), c), 1), (((b, -.5, zb), (b, hb, zb + .8), c), 0), (((b, hb, zb + .8), (a, ha, za + .8), c), 0), (((a, ha, za + .8), (a, -.5, za), c), 1))]
        f([(a, ha, za + .8), (b, hb, zb + .8), (b, hb + .4, 4.4), (a, ha + .4, 4.4)], (0, 1, -.1), 2); c = (m_ + q.uniform(-1.5, 1.5), (ha + jb) / 2 + .8, 3.2)
        [f(t, (0, .1, -1), k) for t, k in ((((a, ha + .4, 4.4), (b, hb + .4, 4.4), c), 1), (((b, hb + .4, 4.4), (b, jb, 5.6), c), 0), (((b, jb, 5.6), (a, ja, 5.6), c), 0), (((a, ja, 5.6), (a, ha + .4, 4.4), c), 1))]; f([(a, ja, 5.6), (b, jb, 5.6), (b, jb - .5, 10), (a, ja - .5, 10)], (0, 1, 0), 2); f([(a, -.5, 10), (b, -.5, 10), (b, jb - .5, 10), (a, ja - .5, 10)], (0, 0, 1), 1)
    for e in (-1, 1): F[1].append(facing([Vector((e * 26.6, -.5, 0)), Vector((e * 26.6, 6.4, .8)), Vector((e * 26.6, 6.8, 4.4)), Vector((e * 26.6, 14.4, 5.6)), Vector((e * 26.6, 13.9, 10)), Vector((e * 26.6, -.5, 10))], (e, 0, 0)))
    A_(nm, _shape(F[0], RK), _shape(F[1], RKD), _shape(F[2], TQ), [stone((e * 23.7, y, z), sz, sd + e, 12) for e in (-1, 1) for y, z, sz in ((4.0, .4, (6.4, 11.5, 5.6)), (10.6, 6.4, (6.4, 12, 7.4)))]); y0, z0 = END
    P = [(-26.8, y0, z0), (-19, 32.4, -3.0), (-9, 37.0, -1.0), (2, 33.0, -3.2), (12, 25.4, -4.0), (20, 26.6, -3.8), (26.8, y0, z0)] if R_ else [(-26.8, y0, z0), (-19, 27.6, -4.0), (-9, 24.0, -3.4), (1, 28.4, -1.4), (11, 36.0, -2.0), (19, 34.4, -3.2), (26.8, y0, z0)]
    A_(nm, stream(P, [3.9, 3.4, 4.4, 3.3, 4.4, 3.5, 3.9], 26, 0, .13, 0, 6, sd, (0, -.35, -1), 3, 7))
    if R_: A_(nm, isle((-15, 24.6, 3), 5.4, 6.4, 3, TQ, RK, 6, .9, 9), bell((-14, 24.8, 1.4), (-13, 29.6, .6), 1.1, (ROS, ROSL), GLO, 6), isle((15, 35.6, 5), 4.2, 5.0, 6, TQL, RKL, 5, .9, 8), mono((8, 6.6, 1.6), 13, 4.2, rot(0, 0, 5), 1, 2), bell((-4, 6.2, 1.4), (-5, 12.6, 0), 1.7, (ROS, ROSL), GLO, 7), reeds((-20, 6.4, 1.4), 8, 2, 4.2, (AMG, AMGL), 3, .7), reeds((21, 13.6, 7), 7, 2, 4.4, (VIG, VIGL), 5, .7))
    else: A_(nm, isle((6, 17.8, 3), 4.6, 5.4, 5, TQL, RKL, 6, .9, 8), crook((-13, 6.2, 1.8), 13.5, 1.2, 1, 3, 3), stream([(18, 6.8, .8), (18.8, 13, -.6), (18.4, 20, -1.6), (17.4, 27.6, -2.6), (19.0, 33, -3.0)], [2.0, 1.3, 1.2, 1.3, 1.8], 14, 0, .2, 0, 4, 5, (0, 0, -1), 1, 2), bell((-22, 13.4, 7), (-21, 21, 6), 1.7, (VIG, VIGL), GLO, 7), reeds((0, 5.6, 1.4), 8, 2.4, 4.0, (ROS, ROSL), 4, .7), isle((-20, 38, 5), 3.4, 4.2, 9, TQ, RK, 4, .9, 7))
nm = seg('ledgeR'); q = random.Random(5); A_(nm, [stone((-11.6 + 4.62 * i, 1.4 + .5 * (i % 2), .1), (5.6, 5.0 + 1.4 * q.random(), 3.4), i, 12) for i in range(6)], reeds((-8, 3.6, -.3), 6, 1.2, 3.0, (AMG, AMGL), 2, .5), bell((3.4, 3.6, 0), (3.9, 7.4, -.3), .95, (ROS, ROSL), GLO, 6), reeds((10, 3.6, -.3), 5, 1.0, 2.6, (VIG, VIGL), 6, .5))
nm = seg('lampR'); A_(nm, tube([(0, -.3, 0), (-.7, 5, 0), (.4, 10.4, 0), (1.9, 12.6, 0), (3.4, 11.8, 0), (3.6, 10.6, 0)], [.7, .46, .36, .28, .2, .1], PRL, 7, 14, 1, V3), [spike((0, .2, 0), (math.cos(a), .3, math.sin(a)), 2.0, .5, RTD, 4) for a in (.4, 1.9, 3.5, 5.1)], locks([(Vector((3.6, 10.9, 0)), (math.cos(b), -1.0, math.sin(b)), (math.cos(b), .8, math.sin(b)), 2.2, 1.6, -.15, j % 2, .2) for j, b in enumerate([x / 6 * math.tau for x in range(6)])], [ROS, ROSL], 50)); G_(nm, lathe([(.02, .9), (.75, .4), (1.1, -.7), (.6, -1.8), (.02, -2.8)], GLO, 8, (3.6, 9.9, 0)))
def rail(x, tilt):
    for e in (1, -1): A_('stairs', [stone((e * x, 1.0 + 6 * u, 1.0 - 17.4 * u), (2.6, 3.6, 2.6), int(u * 9) + e, 11) for u in (0, .33, .66, 1)]); A_('stairs', stream([(e * x, 2.8, 1.6), (e * x, 4.6, -3.6), (e * x, 6.6, -9.0), (e * x, 9.4, -16.4)], [.8] * 3, 10, 0, .2, 0, 0, 1, (-e, .7, 0)))
region_kit.stairs(S, ('#5c2474', '#9454b0'), ('#8c5418', '#d09440'), ('#285868', '#5c9ca4'), rail)

# ---- on the skyline: more ground that has let go, arches, the stones of the others
F1, F2, F3 = _t('#3c6c84', '#80b4bc'), _t('#2c5874', '#6498ac'), _t('#4c8c94', '#98d0c4'); PLN = _t('#c89cac', '#f4dcd4')
nm = seg('farisle'); A_(nm, isle((0, 50, 0), 12, 20, 2, F3, F1, 6, .9, 9, True), isle((-9, 24, 4), 6.5, 11, 4, F3, F2, 4, .9, 8, True), isle((8, 84, -3), 7, 12, 6, F3, F1, 4, .9, 8, True), stream([(6, 32, 0), (10, 48, -4), (4, 64, -6), (8, 80, -4)], [2.6, 2.3, 2.3, 1.0], 10, 0, .15))
nm = seg('fararch'); A_(nm, tube([(-14, -4, 0), (-13, 26, 0), (-5, 48, 0), (6, 47, 0), (13, 24, 0), (14, -4, 0)], [7, 5, 4, 4, 4.6, 6.4], lambda p, n: F3(p, n) if n[1] > .6 else F1(p, n), 6, 12, .8, (0, 0, 1), 18), [tube([(x, y, 0), (x + 1, y - L * .5, 1), (x, y - L, 0)], [.9, .6, .1], F3, 4, 3) for x, y, L in ((-5, 44, 16), (1, 46, 22), (6, 43, 13))])
nm = seg('farmono'); A_(nm, [mono((x, -3, z), h, w, rot(0, 0, r), 0, i, None, .5, _t('#2c3c6c', '#6c7cb0')) for i, (x, z, h, w, r) in enumerate(((0, 0, 74, 14, 3), (-9, 4, 48, 10, 9), (10, 3, 40, 10, -8)))]); G_(nm, ring(5.0, .7, LAQ, (-1.6, 38, -2.0), rot(82, 0, 0), 16, 4))

# ---- behind the arena: the mountain that hangs with its peak downwards, and the river on its way up
nm = seg('hangmount'); T = lambda *t: A_(nm, *t); CX = Vector((76, 0, 0)); q = random.Random(8); NN = 20; LV = ((16, 1.5), (27, 9), (40, 17), (54, 27), (69, 37), (84, 49), (98, 58), (107, 60)); G = []
for k, (y, r) in enumerate(LV): G.append([CX + Vector((math.cos(i / NN * math.tau) * r * (1 + .15 * math.sin(i * 2.3 + k * .9)) + 5 * math.sin(k * .8), y + (q.uniform(-2.5, 2.5) if k else 0), math.sin(i / NN * math.tau) * r * .8 * (1 + .12 * math.cos(i * 1.7 + k)))) for i in range(NN)])
F = [[], [], [], []]
for k, (a, b) in enumerate(zip(G, G[1:])):
    for i in range(NN):
        j = (i + 1) % NN; o = (a[i] + b[j]) / 2 - CX; o = Vector((o.x, -14, o.z)); c = (a[i] + a[j] + b[i] + b[j]) / 4 + o.normalized() * q.uniform(.5, 3.4); kk = 3 if k == 6 else (i + k) % 2
        for t, d in (((a[i], a[j], c), 0), ((a[j], b[j], c), 1), ((b[j], b[i], c), 1), ((b[i], a[i], c), 0)): F[3 if kk == 3 else (kk + d) % 3].append(facing(list(t), o))
F[3] += [facing([CX + Vector((2, 110, 0)), G[-1][i], G[-1][(i + 1) % NN]], UP) for i in range(NN)]; T([_shape(f, c) for f, c in zip(F, (RK, RKD, RKL, TQ))])
for i in range(26): # roots
    k = q.randrange(1, 6); a = q.uniform(0, math.tau); p = G[k][int(a / math.tau * NN) % NN]; L = q.uniform(12, 34); T(tube([p + UP * 5, p + Vector((q.uniform(-2, 2), -L * .45, q.uniform(-2, 2))), p + Vector((q.uniform(-4, 4), -L, q.uniform(-4, 4)))], [1.5, 1.0, .1], RT if i % 2 else RTD, 5, 6))
# what stands on top of it, right way up
for i, (x, z, h, w, r) in enumerate(((0, -14, 62, 15, 2), (-22, -10, 44, 12, 10), (22, -12, 48, 12, -8), (-40, -4, 26, 9, 14), (41, -4, 30, 9, -14))): T(mono(CX + Vector((x, 104, z)), h, w, rot(0, 0, r), 2 if i < 3 else 1, i + 1, LAQ, .5))
T([crook(CX + Vector((x, 107, z)), h, h / 13, f, i, 0) for i, (x, z, h, f) in enumerate(((-52, -14, 26, 1), (54, -16, 24, -1), (-10, -34, 20, 1), (12, -36, 17, -1)))], [stone(CX + Vector((x, 108, z)), (18, 14, 14), i, 13) for i, (x, z) in enumerate(((-32, -22), (34, -24), (6, -28), (-50, 4)))])
def coil(a0, a1, y0, y1, n, k=1.0): return [CX + Vector((math.cos(a0 + (a1 - a0) * i / n) * (lerp_list([r for _, r in LV], max(0, min(1, (y0 + (y1 - y0) * i / n - 16) / 91))) * 1.12 + 13 * k), y0 + (y1 - y0) * i / n, math.sin(a0 + (a1 - a0) * i / n) * (lerp_list([r for _, r in LV], max(0, min(1, (y0 + (y1 - y0) * i / n - 16) / 91))) * .95 + 13 * k))) for i in range(n + 1)]
T(stream([CX + Vector((-62, 2, -30)), CX + Vector((-34, 6, -40))] + coil(-math.pi * .62, math.pi * 3.2, 14, 108, 22) + [CX + Vector((-44, 114, 0))], [8.0, 7.4, 6.4, 6.0, 6.0, 6.4, 7.0, 7.4], 96, 0, .12, 0, 22, 4, lambda p: (p.x - CX.x, -14, p.z), 8, 26), lathe([(.02, 1.2), (40, 1), (44, -3)], WA, 22, tuple(CX + Vector((-60, 0, -14)))), [ripple(r, 1.5, 1.6, CX + Vector((-60, 0, -14)), 22) for r in (14, 27)])
for i, (x, y, z, r, h) in enumerate(((-86, 58, -10, 13, 17), (-108, 86, 14, 10, 13), (-64, 92, 6, 8, 11), (72, 46, -14, 11, 15), (92, 76, 0, 9, 12))): T(isle(CX + Vector((x, y, z)), r, h, i + 3, TQ if i % 2 else TQL, RK, 6, .9, 10, True))
# two worlds, high and to one side
def planet(c, r, cols, m, belt=None):
    """A pale world in soft bands, half of it in its own shade. belt = the tones of its ring."""
    c = Vector(c); L = [rgb(x) for x in cols]; inv = m.inverted()
    def f(p, n): v = inv @ ((Vector(p) - c) / r); x = max(0, min(.999, (v.y + 1) / 2 + .02 * math.sin(v.x * 5))) * (len(L) - 1); a = mix(L[int(x)], L[int(x) + 1], smooth(.3, .7, x - int(x))); return mix(a, rgb('#a87c98'), .62 * smooth(-.1, .75, (Vector(n)).dot(Vector((.75, -.5, .1)))))
    o = [ball(tuple(c), r, f, None, 3)]
    if belt: o += [hoop(r * a, [(0, .012 * r), (r * (b - a), .012 * r), (r * (b - a), -.012 * r), (0, -.012 * r)], [col] * 4, m, tuple(c), 44) for a, b, col in belt]
    return o
T(planet((-86, 172, 70), 40, ('#c08ca8', '#e4b8bc', '#f0d0c4', '#d8a4b4', '#f0d8c8', '#c494b0'), rot(24, 0, -20), ((1.34, 1.56, _t('#a87c9c', '#ecd0cc')), (1.62, 1.82, _t('#c49cac', '#f4e0d4')))), planet((146, 196, 60), 15, ('#7cb0b8', '#b4d8d0', '#90c0c4'), rot(10, 0, 14)))

# ---- the gate: the two horns of whoever is waiting behind it, and an eye that opens for five souls
g = Asset('XenithGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); GF = lambda *t, mt='m': A_('frame', *t, mt=mt, a=g); CPG, CPGD = _t('#7c4c20', '#e4b470'), _t('#583818', '#b88c54')
HG = Limb([(16.4, -1.0, 1), (22.0, 8.0, 1), (29.0, 20.0, 1), (31.6, 34.0, .6), (27.4, 48.0, 0), (17.6, 58.6, -1.2)], [5.0, 5.2, 4.6, 3.7, 2.4, .08], (0, 0, 1), .8, 14); TWOS = lambda T: [(x, m_) for s, m_ in flat(T) for x in (s, mirror(s))]
HU = [LIM, '#0a9c5c', CYA, VIO, MAG, '#d84c10', GLO]
GF(TWOS([(skin_(HG, 0, 1, 20, BLK, 14), 'c')] + [plate_(HG, .03 + .105 * i, .03 + .105 * i + .125, 112, 1.05, .15, (PRL, PRLL)[i % 2], CPG, 9, .15, at=8, saw=.12) for i in range(8)] + [organs([(ring_at(HG, .16 + .105 * i, math.radians(214), 1.04), out_at(HG, .16 + .105 * i, math.radians(214)), 1.25 - .09 * i, 1.35, HG.frame(.16 + .105 * i)[0])], HU[i]) for i in range(7)]))
GF(TWOS([scythe([ring_at(HG, u, 0, .9), ring_at(HG, u, 0, .9) + (out_at(HG, u, 0) * .55 + UP * .5) * L, ring_at(HG, u, 0, .9) + (out_at(HG, u, 0) * .6 + UP * 1.3) * L], [L * .3, L * .26, .05], (0, .05, -1), .6, (BLKL, PRLL, CPG), -1, 5) for u, L in ((.34, 5.4), (.5, 6.4), (.66, 5.2))] + [box((15.0, 13.4, 1.0), (4.0, 27.6, 5.4), BLK, None, .5), box((13.4, 13.4, -1.9), (1.0, 26.6, .8), CPG), stone((23, 1.2, -2.6), (11, 5.4, 6), 3, 13), stone((31, .8, .6), (9, 4.6, 7), 4, 13), bell((27.6, 2.0, -3.6), (29.6, 9.4, -4.6), 1.7, (ROS, ROSL), GLO, 7), reeds((22, 3.2, -4.4), 9, 2, 4.4, (AMG, AMGL), 4, .6), isle((38, 26, 1), 4.6, 6.4, 5, TQ, RK, 6, .9, 9), isle((13.6, 52.4, 3.4), 3.2, 4.6, 7, TQL, RKL, 4, .9, 8)]))
GF(box((0, 29.8, -2.6), (31.4, 7.8, 3.4), BLK, None, .4), box((0, 25.7, -2.9), (32, 1.0, 4.2), CPG, None, .2), box((0, 34.0, -2.7), (32, 1.0, 4.0), CPG, None, .2), box((0, 30.0, 1.2), (37, 9.0, 5.0), BLKL, None, .4))
# the eye over the door
EO = lambda k, h=1.0: [(-12.0 * k, 0), (-6.6 * k, -4.6 * k * h), (0, -6.4 * k * h), (6.6 * k, -4.6 * k * h), (12.0 * k, 0), (6.6 * k, 4.6 * k * h), (0, 6.4 * k * h), (-6.6 * k, 4.6 * k * h)]; E0 = Vector((0, 42.6, -.8)); GF(plate(EO(1.0), 3.0, CPG, None, tuple(E0), .2), plate(EO(.86), 3.6, PRL, None, tuple(E0), .2), plate(EO(.70), 4.2, INDD, None, tuple(E0), .1)); GF(lathe([(.02, 1.5), (3.0, .9), (4.0, 0), (.02, -.5)], LAQ, 16, tuple(E0 + Vector((0, 0, -1.9))), rot(-90, 0, 0), 30), mt='g'); GF(ring(4.0, .45, CPG, tuple(E0 + Vector((0, 0, -2.0))), rot(90, 0, 0), 18, 5), plate([(-.55, -2.7), (.55, -2.7), (.95, 0), (.55, 2.7), (-.55, 2.7), (-.95, 0)], .7, INK, None, tuple(E0 + Vector((0, 0, -3.4)))))
GF([scythe([(x, 48.0 - abs(x) * .32, 0), (x * 1.25, 48.0 + L * .5, .2), (x * 1.32, 48 + L, 0)], [1.0 + L * .08, 1.2 + L * .08, .05], (0, 0, -1), .9, (BLKL, PRLL, CPG), 1 if x >= 0 else -1, 6) for x, L in ((-7.6, 8), (-4.0, 12), (4.0, 12), (7.6, 8))], spike((0, 47.0, -.4), (0, 1, 0), 19, 2.4, PRLL, 6)); GF(plate([(-1.0, 0), (0, -1.8), (1.0, 0), (0, 3.4)], .9, '#a8d8e8', None, (0, 51.0, -2.4), .5), mt='g')
# doors: orbits, and the seam runs through the middle of them
for e in (1, -1):
    sg = 'doorR' if e > 0 else 'doorL'; GD = lambda *t, mt='m': A_(sg, *t, mt=mt, a=g); GD(box((e * 6.55, 12.9, .8), (12.9, 25.8, 1.4), IND, None, .2), [box((e * 6.55, y, .0), (12.6, 1.0, .7), CPG) for y in (.9, 24.9)], box((e * 12.4, 12.9, 0), (1.0, 24, .7), CPG)); P = lambda a, r: Vector((e * math.sin(a) * r, 12.9 + math.cos(a) * r, -.1))
    for i, r in enumerate((3.2, 5.6, 8.0, 10.4)): GD(tube([P(math.pi * j / 12, r) for j in range(13)], [.3 - .03 * i] * 3, CPG if i % 2 else PRLL, 4, 14, 1, V3)); a = (1.0, 2.2, .7, 1.9)[i] if e > 0 else (2.4, .9, 2.0, 1.0)[i]; GD(ball(tuple(P(a, r)), .85 + .1 * i, (PRL, CPG, PRLL, CPGD)[i], None, 2)); 
    GD(plate([(0, -1.9), (e * 1.3, -1.35), (e * 1.9, 0), (e * 1.3, 1.35), (0, 1.9)][::e], .5, LAQ, None, (e * .1, 12.9, -.3), 0, 20, (e * .7, 0)), mt='g')
region_kit.sockets(g, CPG)
resize(S, [n for n in S.segs if n.endswith('L')], 1.4, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
V_ = (0, 24, -.95)
region_kit.finish(S, g, [(['floatT', 'hornT', 'reedL', 'pebbL', 'shellL', 'crookT', 'bellT', 'budL', 'eggL', 'fernL'], 2, V_, 8), (['ringT', 'monoT', 'discL', 'toothL', 'ballL', 'mirrorT', 'dropT', 'glintL', 'dripL', 'poolL'], 2, V_, 8), (['ribT', 'finT', 'plateL', 'cellL', 'sparL', 'lampR', 'stairs', 'ledgeR'], 2, V_, 8), (['archB', 'riseB', 'groveB', 'nestB', 'orreryB'], 3, (0, 22, -.7), 9), (['courtB', 'giantB', 'shardB', 'hullB', 'engineB'], 3, (0, 22, -.7), 9), (['cliffR', 'cliffS', 'farisle', 'fararch', 'farmono'], 3, (0, 40, -1.0), 32), (['hangmount'], 0, (0, 60, -1.4), 100)], 'xeno', (.75, .30, .20), sys.argv)
