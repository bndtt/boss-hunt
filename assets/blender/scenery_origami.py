"""Foldaway Isles scenery and its boss gate: fortune meadow, party street, paper sea, cardboard quarter, crane grove; the thousandth crane at the end.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_origami.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from origami_kit import *
from origami_kit import _t, _shape
import region_kit
fresh()
S = Asset('OrigamiScenery')
def seg(n): S.seg(n, (0, 0, 0)); return n
def fo(nm, polys, pap, back=None, edge=.16, th=.14): F(S, nm, polys, pap, back, edge, th)
def pole(p0, p1, r, col, sides=5): return tube([p0, p1], [r, r], col, sides, 1, 1, V3)
WOODP, NEWS, AIR, SNOW = _t('#8a5a30', '#e6b078'), Paper('#9a948c', '#f0ebe0', 'line', ('#5c5868', '#7c7888'), .7), CREAM.but('stripe', ('#b02838', '#f05a58'), 2.2, 45), Paper('#a8b8d4', '#f8fbff')
PEACH, LEMON, PALE = Paper('#c87858', '#ffc49c'), Paper('#c8a040', '#fff0a0'), Paper('#5c94c4', '#c0e6fc')
PINE2, MINT, LILAC, SKYL = Paper('#1e6a4c', '#7cd68c'), Paper('#2c8c7c', '#9cf0d0'), Paper('#7a68b8', '#d0c0fa'), Paper('#3c7cb8', '#a0d8fa')
def cone(x, y, z, r, h, n=5, a0=.3): return outward([[(x + math.cos(a) * r, y, z + math.sin(a) * r), (x + math.cos(a + math.tau / n) * r, y, z + math.sin(a + math.tau / n) * r), (x, y + h, z)] for a in [a0 + k / n * math.tau for k in range(n)]], (x, y + h * .2, z))
def gem(at, r, h0, h1, n=6): x, y, z = at; return cone(x, y, z, r, h1, n) + outward([[(x + math.cos(a) * r, y, z + math.sin(a) * r), (x + math.cos(a + math.tau / n) * r, y, z + math.sin(a + math.tau / n) * r), (x, y - h0, z)] for a in [.3 + k / n * math.tau for k in range(n)]], at)
def pinwheel(nm, at, R_, m, cols, edge=.14):
    at = Vector(at); V = lambda a, r, z=0: at + m @ Vector((math.cos(math.radians(a)) * r * R_, math.sin(math.radians(a)) * r * R_, z * R_))
    for k in range(4): a = 90 * k + 20; c1, c2 = cols[k % len(cols)], cols[(k + 1) % len(cols)]; fo(nm, [[V(0, 0), V(a + 62, .98, .06), V(a, 1.0, .06)]], c1, c1, edge, .08); fo(nm, [[V(0, 0, -.1), V(a + 62, .98, .04), V(a + 26, .56, -.3)]], CREAM.but('dot', c2.a[:2], .2 * R_), c2, edge, .08)
    S.add(nm, disc(tuple(at + m @ Vector((0, 0, -.14 * R_))), .15 * R_, GOLDP, m, 8, .1 * R_))
def curl(nm, p0, d, k, pap, w=.4, turns=9, up=1):
    p0, d = Vector(p0), Vector(d).normalized(); y = Vector((0, 1, 0)); sd = d.cross(y).normalized(); C_ = p0 + d * k * 1.6 + y * k * up; P_ = catmull([p0, p0 + d * k * .8 + y * k * .1] + [C_ + d * math.cos(a) * r + y * math.sin(a) * r for j in range(turns) for a, r in ((math.radians(-60 + 52 * j), k * .85 * .9 ** j),)], turns * 2 + 2); fo(nm, [[a - sd * w, a + sd * w, b + sd * w, b - sd * w] for a, b in zip(P_, P_[1:])], pap, pap, 0, .1)
def star5(r, k=.45): return [(math.sin(i * math.pi / 5) * (r if i % 2 == 0 else r * k), math.cos(i * math.pi / 5) * (r if i % 2 == 0 else r * k), 0) for i in range(10)]

# ---- fortune meadow: whatever you pick, it knew
for nm, c1, c2, h in (('pineT', LEAF, PINE2, 22), ('pinfT', MINT, TEAL, 18)):
    seg(nm); fo(nm, tubep([(0, -.6, 0), (0, 5, 0)], [1.1, .8], 5), CARDD, edge=.12); [fo(nm, cone(0, 3.6 + h * .2 * k, 0, h * (.31 - .058 * k), h * .34, 6, .3 + .5 * k), (c1.but('stripe', c2.a[:2], 1.7) if k == 1 else c1 if k % 2 == 0 else c2), edge=.18) for k in range(4)]; fo(nm, moved([star5(1.5)], (0, 4.2 + h * .94, 0)), SUN, SUN, .12, .3)
nm = seg('wheelT'); fo(nm, tubep([(0, -.6, 0), (0, 15, 0)], [.5, .42], 6), CREAM.but('stripe', ('#b02838', '#f05a58'), 1.8, 40), edge=0); pinwheel(nm, (0, 15.4, .9), 6.2, rot(0, 180, 0), (CORAL, SUN, TEAL, VIOLET), .22); fo(nm, [[(0, 3.6, 0), (2.8, 6.4, .3), (1.6, 3.2, .3)], [(0, 2.6, 0), (-1.8, 2.4, .3), (-2.9, 5.4, .3)]], LEAF, PINE2, .12)
nm = seg('tulipL')
for x, z, h, p in ((0, 0, 2.5, CORAL), (1.3, .6, 1.8, SUN), (-1.1, .7, 1.6, ROSE)): S.add(nm, pole((x, -.1, z), (x, h, z), .1, LEAF.main, 4)); fo(nm, [[(x + math.cos(a) * .1, h, z + math.sin(a) * .1), (x + math.cos(a - .7) * .66, h + .7, z + math.sin(a - .7) * .66), (x + math.cos(a) * .62, h + 1.6, z + math.sin(a) * .62), (x + math.cos(a + .7) * .66, h + .7, z + math.sin(a + .7) * .66)] for a in [k / 4 * math.tau for k in range(4)]], p, p, .08, .08); fo(nm, [[(x, .1, z), (x + .7, 1.5 * h / 2.5, z - .3), (x + .5, .4, z - .2)]], LEAF, LEAF, 0, .08)
nm = seg('bladeL'); [fo(nm, [[(math.cos(a) * .2, -.1, math.sin(a) * .2), (math.cos(a + .5) * .8, L * .55, math.sin(a + .5) * .8), (math.cos(a) * L * .6, L, math.sin(a) * L * .6)]], (LEAF, PINE2, MINT)[i % 3], (LEAF, PINE2, MINT)[i % 3], .07, .08) for i, (a, L) in enumerate([(k * 1.05, 1.5 + .7 * (k * 7 % 3)) for k in range(7)])]
nm = seg('wheelL'); S.add(nm, pole((0, -.1, .1), (0, 2.9, .1), .1, CREAM.main, 4)); pinwheel(nm, (0, 3.0, .3), 1.4, rot(0, 180, 0), (ROSE, SUN, COBALT, LEAF), .07)
nm = seg('cottageB') # pop-up. Do not lean on it
fo(nm, boxp((0, 4.4, 1), (11, 8.8, 8)), CREAM.but('stripe', ('#c8a0b0', '#ffd4dc'), 2.0, 90), edge=.24); fo(nm, outward([[(-5.5, 8.8, z), (5.5, 8.8, z), (0, 14.4, z)] for z in (-3, 5)], (0, 10, 1)), ROSE, edge=.24); fo(nm, [[(q * 7.0, 7.6, -4.4), (q * 7.0, 7.6, 6.4), (0, 15.0, 6.4), (0, 15.0, -4.4)][::q] for q in (1, -1)], CORAL.but('check', ('#e8a030', '#ffdc6a'), 2.4), SUN, .3, .5); fo(nm, boxp((3.4, 14, 3), (1.6, 4.4, 1.6)), CARD, edge=.12); [curl(nm, (3.4, 16.0, 3), (1, .3, 0), 1.3, SNOW, .5, 8, 1.1)]
for z, s in ((-3.1, 1), (5.1, -1)): fo(nm, [[(-1.3, 0, z), (1.3, 0, z), (1.3, 3.8, z), (0, 5.0, z), (-1.3, 3.8, z)][::s]], VIOLET, VIOLET, .2, .2); [fo(nm, [[(x - 1.1, 4.0, z), (x + 1.1, 4.0, z), (x + 1.1, 6.4, z), (x - 1.1, 6.4, z)][::s]], Paper('#e8a020', '#ffd860'), SUN, .26, .2) for x in (-3.5, 3.5)]; fo(nm, moved([star5(1.1)], (0, 10.8, z)), SUN, SUN, .1, .2)
fo(nm, [[(-9.4, .1, -6.4), (-9.4, .1, 7), (0, .5, 7), (0, .5, -6.4)], [(0, .5, -6.4), (0, .5, 7), (9.4, .1, 7), (9.4, .1, -6.4)]], LEAF.but('tri', ('#d6f08c', '#f6ffd0'), 2.2), LEAF, .3, .2)
nm = seg('tellerB') # somebody left it open at "ask again later"
s_, D_ = 4.4, 9.0
for i, (sx, sz) in enumerate(((1, -1), (-1, -1), (-1, 1), (1, 1))):
    tl = rot(30 * sz, 0, -30 * sx); W = lambda ps: moved(ps, (0, 1.0, 0), tl); A, O, T, C0, B_ = (.1 * sx, .2, s_ * sz), (s_ * 1.14 * sx, 1.0, s_ * 1.14 * sz), (.7 * sx, D_, .7 * sz), (0, -.4, 0), (s_ * sx, .2, .1 * sz); mid = (1.6 * sx, 3, 1.6 * sz); c = (CORAL, SUN, TEAL, VIOLET)[i]; fo(nm, W(outward([[A, O, T], [O, B_, T]], mid)), c.but('dot', ('#e8dcc4', '#fffaf0'), 1.7), edge=.24); fo(nm, W(outward([[C0, A, T], [C0, B_, T]], mid)), (TEAL, VIOLET, SUN, CORAL)[i], edge=.24); fo(nm, W(outward([[A, C0, B_, O]], mid)), c, edge=.2)
    for d in range(i + 1): q = W([[(sx * .2, 2.6 + 1.1 * (d // 2), sz * (1.5 + 1.1 * (d % 2)))]])[0][0]; S.add(nm, ball(tuple(q), .42, '#fff6e0', sub=1))
fo(nm, [[(q * 7.4, .15, -3), (q * 7.4, .15, 3), (q * 5.0, .15, 4), (q * 5.0, .15, -4)][::q] for q in (1, -1)], ROSE, ROSE, .2)

# ---- party street: it has been going on for a while
def pom(nm, at, r, c): S.add(nm, lathe([(.02, -r), (r * .5, -r * .87), (r * .87, -r * .5), (r, 0), (r * .87, r * .5), (r * .5, r * .87), (.02, r)], c.main, 18, at, None, 12, lambda a, y: 1 if int(round(a / math.tau * 18)) % 2 else .84))
nm = seg('pomT'); S.add(nm, pole((0, -.6, 0), (0, 20, 0), .3, CREAM.main, 6)); [pom(nm, (dx, y, 0), r, c) for y, r, c, dx in ((4.6, 3.6, CORAL, 0), (10.6, 2.9, SUN, .3), (15.4, 2.3, TEAL, -.2), (19.2, 1.7, VIOLET, 0))]; [curl(nm, (0, 20.6, 0), (math.cos(a), 0, math.sin(a)), 1.5, c, .25, 7, .2) for a, c in ((.4, ROSE), (3.6, LEAF))]
nm = seg('flagT'); fo(nm, tubep([(0, -.6, 0), (0, 21, 0)], [.6, .5], 6), CREAM.but('stripe', ('#1c3c9c', '#6ea6ff'), 2.2, 40), edge=0); fo(nm, gem((0, 21.6, 0), 1.2, 1, 1.8, 5), SUN, edge=.1)
for y, L, sg_ in ((19.6, 9.5, 1), (17.4, 8.4, -1), (13.4, 7.4, 1)):
    P_ = [Vector((sg_ * L * u, y - 3.6 * u * (1.5 - u), .6 * math.sin(u * 5))) for u in [i / 6 for i in range(7)]]; S.add(nm, tube(P_, [.08] * 7, CUTL, 3, 6)); [fo(nm, [[a.lerp(b, .08), a.lerp(b, .92), (a + b) / 2 + Vector((0, -2.1, .3))]], HUES[(i + int(y)) % 7], HUES[(i + int(y)) % 7], .12, .08) for i, (a, b) in enumerate(zip(P_, P_[1:]))]
nm = seg('giftL'); m = rot(0, 24, 0); fo(nm, boxp((0, .9, 0), (2.4, 1.8, 2.4), m), TEAL.but('dot', ('#d8f4e8', '#f4fffa'), .8), edge=.1); fo(nm, boxp((0, .92, 0), (2.5, 1.84, .5), m) + boxp((0, .92, 0), (.5, 1.84, 2.5), m), CORAL, edge=0); fo(nm, [[(0, 1.9, 0), (q * 1.2, 2.7, .4), (q * 1.3, 2.2, -.5)] for q in (1, -1)] + [[(0, 1.9, 0), (.4, 2.8, q), (-.5, 2.3, q * 1.1)] for q in (1, -1)], CORAL, CORAL, .07, .08)
nm = seg('partyL'); fo(nm, cone(0, 0, 0, 1.0, 2.9, 7), VIOLET.but('stripe', ('#e0a820', '#ffe47a'), .8, 24), edge=.08); pom(nm, (0, 3.0, 0), .42, SUN); fo(nm, moved(cone(0, 0, 0, .8, 2.2, 7), (1.8, .75, .8), rot(0, 30, -98)), CORAL.but('dot', None, .6), edge=.07)
nm = seg('streamL'); [curl(nm, (x, .3, z), d, k, c, .22, 8, .7) for x, z, d, k, c in ((0, 0, (1, 0, .4), .85, ROSE), (-.4, .6, (-1, 0, .3), .7, SUN), (.2, -.6, (.2, 0, -1), .75, TEAL))]; [fo(nm, moved([[(-.2, 0, -.14), (.2, 0, -.14), (.2, 0, .14), (-.2, 0, .14)]], (math.cos(i * 2.4) * (.8 + .22 * i), .12, math.sin(i * 2.4) * (.8 + .22 * i)), rot(8 * i, 40 * i, 0)), HUES[i % 7], HUES[i % 7], 0, .05) for i in range(9)]
nm = seg('popperB') # it went off on Tuesday, and is rather proud of it
ax = Vector((-.62, .78, 0)).normalized(); b0 = Vector((4.6, 2.2, 0)); m = Matrix((ax.cross(V3_ := Vector((0, 0, 1))), ax, V3_)).transposed(); CN = [[b0 + m @ Vector((math.cos(a) * r, y, math.sin(a) * r)) for a in [k / 9 * math.tau for k in range(9)]] for r, y in ((1.3, -2.4), (1.7, .4), (3.4, 6.6), (4.0, 7.4))]
for i, pap in enumerate((SUN, COBALT.but('dot', ('#e0a830', '#ffe27a'), 1.9), SUN)): fo(nm, [p for j in range(9) for p in outward([[CN[i][j], CN[i][(j + 1) % 9], CN[i + 1][(j + 1) % 9], CN[i + 1][j]]], b0 + ax * (0, 3, 7)[i])], pap, VIOLET, .16, .16)
fo(nm, outward([CN[0]], b0), CORAL, edge=.2); e0 = b0 + ax * 6; q_ = random.Random(3)
for i in range(7): d = (ax + Vector((q_.uniform(-.7, .7), q_.uniform(-.3, .7), q_.uniform(-.8, .8)))).normalized(); curl(nm, e0 + d * 2, d, 1.6 + .3 * (i % 3), HUES[i], .34, 8, .3 * (-1) ** i)
for i in range(22): d = (ax + Vector((q_.gauss(0, .42), q_.gauss(.1, .4), q_.gauss(0, .5)))).normalized(); fo(nm, moved([[(-.34, -.22, 0), (.34, -.22, 0), (.34, .22, 0), (-.34, .22, 0)]] if i % 3 else [star5(.6)], e0 + d * q_.uniform(4, 11), rot(50 * i, 70 * i, 0)), HUES[i % 7], HUES[(i + 2) % 7], 0, .08)
fo(nm, boxp((3.4, .7, 0), (5, 1.6, 4.4)), CARD, edge=.16)
nm = seg('giftB')
for (x, z, w, h, y0, yaw), pap, rb in (((-3.6, 1.6, 7.4, 6.6, 0, 10), CORAL.but('tri', ('#e0a830', '#ffe27a'), 1.8), SUN), ((4.2, .8, 6.2, 5.0, 0, -14), TEAL.but('stripe', ('#d8f4e8', '#f4fffa'), 1.4, 45), VIOLET), ((-2.8, 1.4, 5.0, 4.4, 6.6, 24), VIOLET.but('dot', ('#e0a820', '#ffe47a'), 1.5), ROSE)):
    m = rot(0, yaw, 0); fo(nm, boxp((x, y0 + h / 2, z), (w, h, w), m), pap, edge=.2); fo(nm, boxp((x, y0 + h / 2 + .03, z), (w + .16, h + .1, w * .17), m) + boxp((x, y0 + h / 2 + .03, z), (w * .17, h + .1, w + .16), m), rb, edge=0)
    T = Vector((x, y0 + h, z)); [fo(nm, [[T, T + m @ Vector((math.cos(a - .5) * w * .42, w * .3, math.sin(a - .5) * w * .42)), T + m @ Vector((math.cos(a) * w * .5, w * .16, math.sin(a) * w * .5)), T + m @ Vector((math.cos(a + .5) * w * .42, w * .3, math.sin(a + .5) * w * .42))]], rb, rb, .1, .12) for a in [k / 5 * math.tau for k in range(5)]]
curl(nm, (5.0, 5.4, -2.6), (.2, 0, -1), 1.5, VIOLET, .3, 8, .5)

# ---- paper sea: folded this morning, dry since
WV = [(-6.4, -.4), (-5.6, 5.6), (-3.4, 11.4), (.4, 15.6), (4.6, 16.6), (8.0, 14.8), (9.4, 11.4), (7.4, 12.6), (4.8, 12.6), (2.8, 10.8), (2.0, 7.8), (2.8, 4.4), (5.0, 1.8), (8.4, -.4)]
FOAM = [(-5.6, 5.6), (-3.4, 11.4), (.4, 15.6), (4.6, 16.6), (8.0, 14.8), (9.4, 11.4), (8.8, 9.0), (7.7, 11.2), (6.9, 9.8), (6.2, 12.2), (5.2, 10.6), (4.4, 13.0), (3.0, 11.6), (2.6, 13.4), (.2, 11.8), (.2, 13.4), (-2.4, 9.4), (-3.2, 9.8), (-4.0, 6.0)]
def wave(nm, at, k, flip, pap, th=.5): # like the sea in a paper theatre: somebody at the side is turning a handle
    at = Vector(at)
    for O, z, p, bk in ((WV, 0, pap, pap), (FOAM, -.42, SNOW, SNOW), (FOAM, .42, SNOW, SNOW)): fo(nm, [[at + Vector((x * k * flip, y * k, z * k * .5)) for x, y in O]], p, bk, .2 * k ** .5 if O is WV else 0, th * (1 if O is WV else .5))
nm = seg('waveT'); wave(nm, (0, 0, 2.2), 1.28, 1, COBALT, .7); wave(nm, (1.4, 0, 0), .92, -1, SKYL, .6); wave(nm, (-3.4, 0, -2.0), .66, 1, TEAL, .5)
nm = seg('waveL'); wave(nm, (-.4, 0, .5), .2, 1, COBALT, .16); wave(nm, (1.0, 0, -.2), .14, 1, TEAL, .14)
nm = seg('kiteT'); P_ = catmull([(4, 0, 0), (1.4, 7, 0), (-1.4, 14, .4)], 8); S.add(nm, tube(P_, [.07] * 9, CUTL, 3, 8)); fo(nm, moved([[(0, -5.4, 0), (3.6, 1.4, .3), (0, 1.4, -.5)], [(0, -5.4, 0), (0, 1.4, -.5), (-3.6, 1.4, .3)], [(0, 1.4, -.5), (3.6, 1.4, .3), (0, 5.0, 0)], [(0, 1.4, -.5), (0, 5.0, 0), (-3.6, 1.4, .3)]], (-1.6, 17.6, 0), rot(-8, 180, 16)), CORAL.but('stripe', ('#e0a830', '#ffe27a'), 2.4, 45), TEAL, .2, .16)
for i in range(5): p = Vector((-3.3 - .5 * i - .4 * math.sin(i * 2), 11.4 - 1.7 * i, .4 * math.sin(i * 2))); fo(nm, [[p, p + Vector((q * .9, .5, 0)), p + Vector((q * .9, -.5, 0))] for q in (1, -1)], HUES[i], HUES[i], .07, .08); S.add(nm, pole(tuple(p), tuple(Vector((-3.3 - .5 * (i - 1) - .4 * math.sin(i * 2 - 2), 11.4 - 1.7 * (i - 1), .4 * math.sin(i * 2 - 2))) if i else (-3.2, 12.4, 0)), .05, CUTL, 3))
def boat(nm, at, k, yaw, pap, inn, sail, e=.12):
    m = rot(0, yaw, 0); W = lambda ps: moved(ps, at, m, k); K0, K1, R0, R1 = (-1.5, 0, 0), (1.5, 0, 0), (-2.9, 1.5, 0), (2.9, 1.5, 0)
    fo(nm, W([p for q in (1, -1) for p in outward([[K0, K1, (1.4, 1.1, q * 1.0), (-1.4, 1.1, q * 1.0)], [K1, R1, (1.4, 1.1, q * 1.0)], [K0, (-1.4, 1.1, q * 1.0), R0]], (0, .9, 0))]), pap, inn, e, .08 * k); fo(nm, W([[(-1.25, .6, .05), (1.25, .6, .05), (0, 3.1, 0)]]), sail, sail, e, .1 * k)
nm = seg('boatL'); boat(nm, (0, .05, 0), .9, 26, ROSE, CREAM, SUN, .08)
nm = seg('fishL'); fo(nm, moved(sections([[(-1.5, 0, 0)] * 4, [(-.4, .75, 0), (-.4, 0, .4), (-.4, -.7, 0), (-.4, 0, -.4)], [(.9, .3, 0), (.9, 0, .2), (.9, -.3, 0), (.9, 0, -.2)]], False), (0, 1.5, 0), rot(0, 20, 34)), CORAL.but('stripe', None, .5, 90), edge=.07); fo(nm, moved([[(.8, 0, 0), (1.9, .8, .1), (1.5, 0, 0)], [(.8, 0, 0), (1.5, 0, 0), (1.9, -.8, .1)]], (0, 1.5, 0), rot(0, 20, 34)), SUN, SUN, .06, .08); [S.add(nm, ring(r, .09, SNOW.main, (.5, .08, 0), None, 9, 3)) for r in (.7, 1.3)]
nm = seg('boatB') # the news is old, but she still floats
boat(nm, (0, .6, 0), 3.5, 14, NEWS, CREAM, NEWS.but('line', None, 1.1), .26); m = rot(0, 14, 0); fo(nm, moved([[(0, 10.6, .3), (0, 14.4, .3), (3.4, 12.6, .3)]], (0, .6, 0), m), CORAL, CORAL, .16); S.add(nm, pole((0, 10.6, 0), (0, 15.2, 0), .16, WOODP)); fo(nm, moved([star5(1.5)], tuple(Vector((0, .6, 0)) + m @ Vector((0, 5.6, -.5))), m), CORAL, CORAL, .12, .2); fo(nm, moved([star5(1.5)], tuple(Vector((0, .6, 0)) + m @ Vector((0, 5.6, .7))), m), CORAL, CORAL, .12, .2)
for z, x, h in ((-4.4, -2, 1.6), (4.6, 1.6, 1.9)): fo(nm, [[(x - 6 + 3 * i, 0, z), (x - 3 + 3 * i, 0, z), (x - 4.5 + 3 * i, h, z + .5)][::s] for i in range(5) for s in (1, -1)], SKYL, edge=.12)
nm = seg('whaleB') # he is not on any chart. He is a chart
WR = [[(x, y, z) for y, z in ((h, 0), (h * .7, d * .8), (h * .15, d), (0, d * .5), (0, -d * .5), (h * .15, -d), (h * .7, -d * .8))] for x, h, d in ((-8.0, 4.4, 1.8), (-6.4, 7.0, 3.6), (-1.6, 7.6, 4.2), (3.2, 5.4, 3.0), (6.8, 3.6, 1.2))]; ps = sections(WR); up = [p for p in ps if sum(v.y for v in p) / len(p) > 2.0]; fo(nm, up, COBALT, edge=.24); fo(nm, [p for p in ps if p not in up], CREAM.but('stripe', ('#9ab0cc', '#c8dcf0'), .7), edge=.2)
fo(nm, [[(6.4, 3.2, 0), (9.6, 6.6, q * 4.0), (9.0, 4.4, q * .4)][::q] for q in (1, -1)], COBALT, TEAL, .2, .3); fo(nm, [[(-3.4, 1.6, q * 3.8), (-1.0, 1.4, q * 3.9), (.4, .2, q * 7.4)][::q] for q in (1, -1)], COBALT, TEAL, .16, .2)
for q in (1, -1): eyep(S, nm, (-5.4, 4.0, q * 3.55), .62, rot(0, -100 if False else (180 if q > 0 else 0), 0) @ rot(0, 18 * q, 0), (0, 0)); [curl(nm, (-3.4, 7.4, 0), (s, .9, 0), 1.7, SKYL, .5, 8, .7) for s in ((q),)]
fo(nm, tubep([(-3.4, 7.2, 0), (-3.4, 9.0, 0)], [.5, .7], 5), SKYL, edge=.08); fo(nm, [[(-9 + 3 * i, 0, z), (-6 + 3 * i, 0, z), (-7.5 + 3 * i, 1.4, z + .4)][::s] for z in (-5.4, 5.4) for i in range(6) for s in (1, -1)], SKYL, edge=.1)

# ---- cardboard quarter: this side up, or thereabouts
def carton(nm, c, size, yaw=0, tilt=0, tape=TEAL, open_=False, pap=CARD, e=.18):
    m = rot(0, yaw, tilt); w, h, d = size; W = lambda ps: moved(ps, c, m); fo(nm, W([p for i, p in enumerate(boxp((0, h / 2, 0), size)) if not (open_ and i == 4)]), pap, edge=e); fo(nm, W(boxp((0, h / 2, 0), (w * .16, h + .08, d + .08))) if not open_ else W([[(-w * .08, h * .3, s * (d / 2 + .05)), (w * .08, h * .3, s * (d / 2 + .05)), (w * .08, 0, s * (d / 2 + .05)), (-w * .08, 0, s * (d / 2 + .05))][::s] for s in (1, -1)]), tape, edge=0)
    if open_: fo(nm, W([[(q * w / 2, h, -d / 2), (q * w / 2, h, d / 2), (q * w * .8, h * 1.16, d / 2.3), (q * w * .8, h * 1.16, -d / 2.3)][::-q] for q in (1, -1)] + [[(-w / 2, h, q * d / 2), (w / 2, h, q * d / 2), (w / 2.3, h * 1.24, q * d * .72), (-w / 2.3, h * 1.24, q * d * .72)][::q] for q in (1, -1)]), pap, CARDD, e, .2); fo(nm, W([[(-w / 2, h * .8, -d / 2), (-w / 2, h * .8, d / 2), (w / 2, h * .8, d / 2), (w / 2, h * .8, -d / 2)]]), Paper('#3a2414', '#5c3c24'), edge=0)
    a = min(w, h) * .13
    for s in (1, -1): fo(nm, W([[(w * .26 - a * .3, h * .62, s * (d / 2 + .06)), (w * .26 + a * .3, h * .62, s * (d / 2 + .06)), (w * .26 + a * .3, h * .3, s * (d / 2 + .06)), (w * .26 - a * .3, h * .3, s * (d / 2 + .06))][::s], [(w * .26 - a, h * .34, s * (d / 2 + .06)), (w * .26 + a, h * .34, s * (d / 2 + .06)), (w * .26, h * .1, s * (d / 2 + .06))][::-s]]), CORAL, edge=0)
def roll(nm, p0, p1, r, col=CARD, sides=12):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; y = d.normalized(); x = y.cross(Vector((.1, .2, 1))).normalized(); m = Matrix((x, y, x.cross(y))).transposed(); S.add(nm, lathe([(r * .8, L * .03), (r * .82, 0), (r, 0), (r, L), (r * .82, L), (r * .8, L * .97), (.02, L * .9)], col.main, sides, tuple(p0), m, 30)); S.add(nm, ring(r * .9, .1 * r, CUTL, tuple(p1), m, sides, 3))
nm = seg('boxT'); carton(nm, (0, -.2, 0), (8, 7, 7), 8, 0, TEAL); carton(nm, (.6, 6.8, .2), (6.4, 6, 5.6), -14, 0, CORAL, False, Paper('#96683a', '#f0c48e')); carton(nm, (-.3, 12.8, 0), (5, 4.6, 4.6), 18, 0, VIOLET); carton(nm, (.4, 17.4, .1), (3.6, 3.2, 3.2), -8, 0, SUN, True)
nm = seg('rollT'); [roll(nm, p, q, r, c) for p, q, r, c in (((-2.4, -.4, 0), (-2.4, 13, 0), 2.3, CARD), ((2.3, -.4, .6), (2.3, 18.6, .6), 2.2, Paper('#96683a', '#f0c48e')), ((.2, -.4, -3.2), (.2, 8.0, -3.2), 2.0, CARDD), ((.4, 8.0, -3.0), (.4, 12.0, -3.0), 1.5, CREAM))]; fo(nm, tubep([(2.3, 13, .6), (2.3, 15, .6)], [2.36, 2.36], 12, 0, V3, 1, False), TEAL.but('tri', ('#d8f4e8', '#f4fffa'), .9), edge=0); fo(nm, tubep([(-2.4, 7, 0), (-2.4, 8.6, 0)], [2.45, 2.45], 12, 0, V3, 1, False), CORAL.but('stripe', None, .7, 40), edge=0)
nm = seg('boxL'); carton(nm, (0, -.05, 0), (2.8, 2.0, 2.4), 24, 0, CORAL, True, CARD, .1); carton(nm, (2.2, 0, 1.0), (1.4, 1.2, 1.3), -20, 0, TEAL, False, Paper('#96683a', '#f0c48e'), .08)
nm = seg('rollL'); roll(nm, (-1.6, .62, .2), (1.5, .62, -.5), .62, CARD, 9); roll(nm, (.9, 0, 1.2), (.9, 2.2, 1.2), .56, Paper('#96683a', '#f0c48e'), 9)
nm = seg('tapeL'); m = rot(0, 20, 0) @ rot(76, 0, 0); S.add(nm, lathe([(.75, -.42), (1.45, -.42), (1.45, .42), (.75, .42), (.75, -.42)], TEAL.main, 14, (0, 1.42, 0), m, 30)); S.add(nm, lathe([(.7, -.44), (.8, -.44), (.8, .44), (.7, .44), (.7, -.44)], CARD.main, 12, (0, 1.42, 0), m, 30)); fo(nm, [[(1.0, .1, -.9), (1.0, .1, 0), (3.4, .1, .5), (3.2, .1, -.4)]], TEAL.but('stripe', None, .5, 45), TEAL, 0, .08)
nm = seg('robotB') # his batteries are drawn on. So far nobody has had the heart to tell him
carton(nm, (0, 3.2, 1.6), (7.6, 7.0, 5.4), 0, 0, SUN, False, CARD, .22); fo(nm, boxp((0, 13.0, 1.2), (6.4, 5.4, 5.2), rot(0, -10, 5)), Paper('#96683a', '#f0c48e'), edge=.2); fo(nm, tubep([(0, 10, 1.4), (0, 10.8, 1.4)], [1.6, 1.6], 8), CARDD, edge=.1); S.add(nm, pole((-.3, 15.6, 1.2), (-.6, 18.2, 1.2), .14, CUTL)); pom(nm, (-.6, 18.6, 1.2), .9, CORAL)
hm = rot(0, -10, 5); hp = lambda x, y, z: tuple(Vector((0, 13.0, 1.2)) + hm @ Vector((x, y, z)))
for s in (1, -1): # a face at the front, and one at the back, in case
    mm = hm @ rot(0, 0 if s > 0 else 180, 0); hs = lambda x, y, z: tuple(Vector((0, 13.0, 1.2)) + mm @ Vector((x, y, z))); [eyep(S, nm, hs(x, .6, -2.66), .95, mm, (.1, -.2)) for x in (-1.4, 1.4)]; fo(nm, [[hs(*a) for a in p] for p in ([(-1.2, -1.3, -2.7), (-.9, -1.0, -2.7), (.9, -1.0, -2.7), (1.2, -1.3, -2.7), (.6, -1.8, -2.7), (-.6, -1.8, -2.7)],)], CORAL, CORAL, 0, .1)
for z, s in ((-1.16, 1), (4.36, -1)): fo(nm, [[(-2.6, 5.4, z), (.9, 5.4, z), (.9, 8.4, z), (-2.6, 8.4, z)][::s]], CREAM, CREAM, .2, .12); [S.add(nm, disc((x, y, z - .1 * s), .42, c.main, rot(0, 0 if s > 0 else 180, 0), 8)) for x, y, c in ((-1.8, 7.5, CORAL), (-.8, 7.5, SUN), (.2, 7.5, TEAL))]; fo(nm, [[(-2.0, 6.0, z - .08 * s), (.4, 6.0, z - .08 * s), (.4, 6.5, z - .08 * s), (-2.0, 6.5, z - .08 * s)][::s]], COBALT, edge=0)
for q in (1, -1): roll(nm, (q * 4.0, 9.0, 1.6), (q * 5.8, 5.0, .4), 1.1); roll(nm, (q * 5.8, 5.4, .8), (q * 5.4, 1.6, -2.2), 1.0, Paper('#96683a', '#f0c48e')); roll(nm, (q * 2.2, 2.0, 0), (q * 2.8, 1.5, -5.4), 1.4); fo(nm, boxp((q * 2.9, 1.6, -6.2), (2.8, 3.2, 1.6)), CARDD, edge=.14)
nm = seg('fortB') # no grown-ups. No armadillos after six
carton(nm, (0, -.2, 2), (9, 8, 6), 0, 0, CORAL, False, CARD, .22); [fo(nm, boxp((x, 9.0, 2), (1.9, 2.2, 6.0)), CARD, edge=.14) for x in (-3.5, 0, 3.5)]
for q in (1, -1): roll(nm, (q * 6.6, -.3, 1), (q * 6.6, 11.6, 1), 2.4, Paper('#96683a', '#f0c48e')); fo(nm, cone(q * 6.6, 11.6, 1, 3.0, 5.0, 8), (VIOLET, COBALT)[q > 0].but('stripe', None, 1.6), edge=.16); S.add(nm, pole((q * 6.6, 16, 1), (q * 6.6, 19.4, 1), .12, CUTL, 4)); fo(nm, [[(q * 6.6, 19.2, 1), (q * 6.6 + 2.6, 18.4, 1), (q * 6.6, 17.4, 1)]], SUN, SUN, .1)
for z, s in ((-1.1, 1), (5.1, -1)): fo(nm, [[(-1.8, 0, z), (1.8, 0, z), (1.8, 4.2, z), (0, 5.6, z), (-1.8, 4.2, z)][::s]], Paper('#3a2414', '#5c3c24'), CARDD, .2, .14); [fo(nm, [[(x, y, z), (x + 1.2, y, z), (x + 1.2, y + .14, z), (x, y + .14, z)][::s]], CARDD, edge=0) for x, y in ((-4, 6.4), (-2.6, 5.4), (2.4, 6.6), (3.0, 4.4), (-4.1, 3.4), (2.6, 2.2))]

# ---- crane grove: nine hundred and ninety-nine, and they keep recounting
ICO = [(0, 1, 1.618), (0, -1, 1.618), (0, 1, -1.618), (0, -1, -1.618), (1, 1.618, 0), (-1, 1.618, 0), (1, -1.618, 0), (-1, -1.618, 0), (1.618, 0, 1), (-1.618, 0, 1), (1.618, 0, -1), (-1.618, 0, -1)]
IF = [t for t in ((i, j, k) for i in range(12) for j in range(i) for k in range(j)) if all(abs((Vector(ICO[a]) - Vector(ICO[b])).length - 2) < .01 for a, b in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])))]
def puff(at, r, m=None): return moved(outward([[Vector(ICO[i]) / 1.902 for i in t] for t in IF], (0, 0, 0)), at, m or rot(20, 30, 10), r)
nm = seg('cherryT'); fo(nm, tubep([(0, -.6, 0), (.8, 5, 0), (-.6, 9.6, .4), (.6, 13, 0)], [1.9, 1.2, .9, .6], 5, 0), CARDD, edge=.14); [fo(nm, tubep([a, b], [.7, .4], 4), CARDD, edge=.1) for a, b in (((.4, 6, 0), (4.8, 10.4, .6)), ((-.4, 8.6, .3), (-4.8, 12.4, -.6)))]
for i, (x, y, z, r) in enumerate(((5.2, 12.0, .6, 3.7), (-5.0, 14.0, -.6, 4.0), (.4, 17.2, 0, 4.6), (.4, 13.0, -2.8, 3.0))): fo(nm, puff((x, y, z), r, rot(30 * i, 50 * i, 0)), (ROSE, Paper('#c04c84', '#ffbcd6'), ROSE.but('tri', ('#ffd0e0', '#fff0f6'), 1.7), Paper('#c04c84', '#ffbcd6'))[i], edge=.2)
for i in range(8): p = Vector((math.cos(i * 2.4) * (3 + .5 * i), 10 + (i * 3.1) % 9, math.sin(i * 2.4) * 3.4)); fo(nm, moved([star5(.8, .55)], p, rot(30 * i, 60 * i, 0)), CREAM, ROSE, 0, .1)
nm = seg('stringT'); fo(nm, tubep([(3.6, -.6, 0), (3.4, 11, 0), (2.0, 18.4, 0), (-1.4, 21.6, 0), (-5.6, 20.8, 0)], [.7, .56, .48, .4, .3], 5, 0), CARDD, edge=.1)
for i, (x, y0, n) in enumerate(((1.0, 19.6, 6), (-1.6, 21.4, 7), (-4.0, 21.2, 6), (-5.6, 20.6, 5))): # wishes, by the metre
    S.add(nm, pole((x, y0, 0), (x, y0 - 2.1 * n - .8, 0), .05, CUTL, 3)); [add_crane(S, nm, (x, y0 - 1.9 - 2.1 * k, 0), 1.15, HUES[(i + k) % 7], rot(0, 40 * k + 70 * i, 0), 26) for k in range(n)]; fo(nm, gem((x, y0 - 2.1 * n - 1.4, 0), .5, .7, .6, 5), SUN, edge=.06)
nm = seg('lotusL'); [fo(nm, [[(0, .1, 0), (math.cos(a - .42) * r * .7, h * .5, math.sin(a - .42) * r * .7), (math.cos(a) * r, h, math.sin(a) * r), (math.cos(a + .42) * r * .7, h * .5, math.sin(a + .42) * r * .7)] for a in [o + k / n * math.tau for k in range(n)]], c, c, .08, .08) for r, h, n, o, c in ((1.9, .7, 6, 0, LEAF), (1.5, 1.3, 6, .5, ROSE), (.9, 1.7, 5, 0, Paper('#c04c84', '#ffd0e4')))]; fo(nm, gem((0, 1.0, 0), .36, .3, .5, 5), SUN, edge=0)
nm = seg('screenL'); [fo(nm, [[(x0, 0, z0), (x1, 0, z1), (x1, 3.4, z1), (x0, 3.4, z0)]], (TEAL.but('tri', ('#d8f4e8', '#f4fffa'), .9), VIOLET.but('dot', ('#e0a820', '#ffe47a'), .8), CORAL.but('stripe', None, .7, 45))[i], (CORAL, TEAL, VIOLET)[i], .12, .14) for i, (x0, z0, x1, z1) in enumerate(((-2.6, .5, -.9, -.5), (-.9, -.5, .9, .5), (.9, .5, 2.6, -.5)))]
nm = seg('craneL'); add_crane(S, nm, (0, .5, 0), 1.5, SUN.but(), rot(0, 200, 0), 40, CREAM, .07); add_crane(S, nm, (2.2, .3, .9), .9, TEAL, rot(0, 150, 0), 34, CREAM, .05)
nm = seg('fansB') # for hot days, and for hiding a smile
for (x, y, z, R0, R1, yaw), c1, c2, a0, a1 in (((-3.4, 1.0, 1.4, 4.0, 13.4, 170), TEAL, ('#d8f4e8', '#f4fffa'), 26, 166), ((5.0, .8, -1.2, 3.0, 9.6, 192), VIOLET, ('#e0a820', '#ffe47a'), 14, 150)):
    m = rot(0, yaw, 0); n = 12; at = Vector((x, y, z)); V = lambda i, r: at + m @ Vector((math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r, .5 if i % 2 else -.5))
    for (ra, rb), pap in zip(((R0, R0 + (R1 - R0) * .3), (R0 + (R1 - R0) * .3, R0 + (R1 - R0) * .72), (R0 + (R1 - R0) * .72, R1)), (c1, Paper(c1.a[0], c1.a[1]).but('dot', c2, 1.1), Paper(*c2))): fo(nm, [[V(i, ra), V(i + 1, ra), V(i + 1, rb), V(i, rb)] for i in range(n)], pap, c1, .1, .12)
    [fo(nm, tubep([at, V(i, R0 * 1.1)], [.26, .3], 4), CARDD, edge=0) for i in range(0, n + 1, 2)]; S.add(nm, ball(tuple(at), .7, GOLDP, sub=1))
nm = seg('nestB') # somebody has to
q_ = random.Random(8)
for i in range(26): a = i * 2.4; r = 5.4 + .7 * math.sin(i * 1.7); y = .6 + 1.9 * ((i * 5) % 7) / 7; c = Vector((math.cos(a) * r, y, math.sin(a) * r)); t = Vector((-math.sin(a), q_.uniform(-.25, .25), math.cos(a))) * 2.6; n_ = Vector((math.cos(a), .3, math.sin(a))) * .5; o = Vector((0, .42, 0)); fo(nm, [[c - t - o, c - o + n_, c + o + n_, c - t + o], [c - o + n_, c + t - o, c + t + o, c + o + n_]], CREAM, (HUES + (CREAM, NEWS))[i % 9], .07, .1)
add_crane(S, nm, (0, 5.2, .6), 7.0, CREAM, rot(0, 196, 0), 40, CORAL.but('tri', ('#e0a830', '#ffe27a'), 1.8), .2, 'm', TEAL.but('dot', ('#d8f4e8', '#f4fffa'), 1.6)); [fo(nm, gem((x, 2.4, z), 1.2, 1.4, 1.9, 6), p, edge=.1) for x, z, p in ((-2.8, -2.6, SUN), (3.0, -2.4, TEAL), (.2, -3.6, ROSE))]; add_crane(S, nm, (3.4, 4.6, 2.6), 1.5, ROSE, rot(0, 230, 0), 46, CREAM, .06)

# ---- edges: cut-out hills, one sheet behind the other
def hill(nm, x, w, h, z, pap, cap=None, dx=0, bulge=4.0):
    A, L, R_, M = Vector((x, h, z)), Vector((x - w, -1.4, z + .6)), Vector((x + w, -1.4, z + .6)), Vector((x + dx, -1.4, z - bulge)); fo(nm, [p if (p[1] - p[0]).cross(p[2] - p[0]).z < 0 else p[::-1] for p in ([L, M, A], [M, R_, A])], pap, edge=.26)
    if cap: u = .68; l, m_, r = A.lerp(L, 1 - u), A.lerp(M, (1 - u) * 1.25), A.lerp(R_, 1 - u); f = Vector((0, 0, -.12)); fo(nm, [p if (p[1] - p[0]).cross(p[2] - p[0]).z < 0 else p[::-1] for p in ([l + f, A.lerp((L + M) / 2, .24) + f, m_ + f, A + f], [m_ + f, A.lerp((R_ + M) / 2, .24) + f, r + f, A + f])], cap, edge=0)
for nm, sd in (('cliffO1', 0), ('cliffO2', 1)):
    seg(nm); B1, B2, B3, F1, F2 = ((PALE, MINT, PEACH, LEAF, PINE2), (PALE, PEACH, LEMON, MINT, TEAL))[sd]
    [hill(nm, x, w, h, 6.6 + .5 * (i % 2), B1, SNOW, dx) for i, (x, w, h, dx) in enumerate((((-17, 15, 33, 2), (2, 16, 38, -3), (19, 13, 31, 1)), ((-19, 13, 30, -1), (-3, 15, 34, 3), (16, 16, 39, -2)))[sd])]
    [hill(nm, x, w, h, 3.8 + .4 * (i % 2), B2 if i % 2 else B3.but('stripe', ('#e0c8a4', '#fff6e0'), 2.6), None, dx) for i, (x, w, h, dx) in enumerate((((-22, 10, 20, 1), (-9, 11, 24, -2), (8, 11, 22, 2), (21, 10, 25, 0)), ((-21, 11, 24, 0), (-7, 10, 20, 2), (7, 11, 25, -1), (21, 10, 21, 1)))[sd])]
    [hill(nm, x, w, h, 1.6 + .3 * (i % 2), F1.but('tri', ('#e4f0b0', '#faffe0'), 2.6) if i % 2 else F2, None, dx, 3) for i, (x, w, h, dx) in enumerate((((-23, 8, 11, 0), (-12, 9, 14, 1), (0, 9, 10, -1), (12, 9, 13, 2), (23, 8, 12, 0)), ((-22, 9, 13, 1), (-10, 8, 10, 0), (2, 9, 14, -2), (13, 8, 11, 1), (23, 8, 14, -1)))[sd])]
nm = seg('ledgeO'); N_ = 14; X = [-13.3 + 26.6 * i / N_ for i in range(N_ + 1)]; Z = [(-.9 if i % 2 else .3) for i in range(N_ + 1)]; fo(nm, [[(X[i + 1], -.4, Z[i + 1]), (X[i], -.4, Z[i]), (X[i], 5.9, Z[i]), (X[i + 1], 5.9, Z[i + 1])] for i in range(N_)][::2], TEAL, edge=.14); fo(nm, [[(X[i + 1], -.4, Z[i + 1]), (X[i], -.4, Z[i]), (X[i], 5.9, Z[i]), (X[i + 1], 5.9, Z[i + 1])] for i in range(1, N_, 2)], CREAM, edge=.14); fo(nm, boxp((0, 6.15, .5), (26.7, .6, 3.0)), CREAM.but('stripe', ('#b02838', '#f05a58'), 1.9, 45), edge=0)
nm = seg('lampO'); fo(nm, tubep([(0, -.4, 0), (.1, 5.6, 0), (.5, 8.6, 0), (2.2, 9.8, 0)], [.36, .3, .24, .18], 5, 0), CREAM.but('stripe', ('#b02838', '#f05a58'), 1.3, 40), edge=0); S.add(nm, pole((2.2, 9.8, 0), (2.2, 9.2, 0), .06, CUTL, 3)); [S.add(nm, s, 'g') for s, _ in fold(gem((2.2, 7.9, 0), .95, 1.2, 1.2, 6), Paper('#e88a14', '#f8b040'), edge=0)]; fo(nm, [[Vector((2.2, 7.9, 0)) + Vector((math.cos(a + d) * r, y, math.sin(a + d) * r)) for d, r, y in ((-.1, 1.02, 0), (.1, 1.02, 0), (0, .1, s * 1.34))] for a in [.3 + k / 6 * math.tau for k in range(6)] for s in (1, -1)], CORAL, CORAL, 0, .06); fo(nm, [[(2.2, 6.6, 0), (2.5, 5.0, .1), (1.9, 5.0, -.1)]], CORAL, SUN, 0, .06); fo(nm, cone(0, -.2, 0, 1.1, 1.0, 6), TEAL, edge=.1)
def rail(x, tilt):
    for q in (1, -1):
        F(S, 'stairs', boxp((x * q, 2.4, -8), (1.6, 1.0, 17.4), rot(tilt, 0, 0)), TEAL, edge=.12); F(S, 'stairs', boxp((x * q, 4.7, -8), (.5, .5, 17.2), rot(tilt, 0, 0)), CREAM.but('stripe', ('#b02838', '#f05a58'), 1.3, 45), edge=0)
        for k, z in enumerate((.2, -8.0, -16.2)): y = -z * 6 / 16; F(S, 'stairs', boxp((x * q, y + 2.2, z), (1.2, 6.0, 1.2)), CREAM, edge=.12); F(S, 'stairs', gem((x * q, y + 6.1, z), .95, .9, 1.2, 6), (SUN, CORAL, VIOLET)[k], edge=.1)
region_kit.stairs(S, ('#a83240', '#e06a5c'), ('#a07018', '#d8a840'), ('#94846c', '#b8a688'), rail)

# ---- far off: clouds on strings, and the islands nobody has finished yet
nm = seg('farcloud')
for i, (x, y, z, k, h) in enumerate(((0, 62, 0, 1.0, 60), (-9, 40, 5, .66, 76))): # who holds the other end is not known
    C_ = [(-11, 0), (-9.4, 3.4), (-6.4, 3.0), (-4.6, 6.4), (-.6, 7.4), (2.4, 5.4), (5.6, 6.0), (7.6, 2.8), (10.8, 2.0), (11, 0)]; fo(nm, moved([[(a, b, 0) for a, b in C_][::-1]], (x, y, z), rot(0, 0, 0), k), SNOW, SNOW, .7, 1.4); fo(nm, moved([[(a * .7 + 1.4, b * .62, -1.8) for a, b in C_][::-1]], (x, y - .4, z), rot(0, 0, 0), k), SKYL, SNOW, .6, 1.0); S.add(nm, pole((x - 2 * k, y + 6 * k, z), (x - 2 * k, y + h, z), .22, CUTL, 3))
for nm, c1, c2, h in (('farisleA', LEMON, LEAF, 46), ('farisleB', PALE, ROSE, 58)):
    seg(nm); g_ = [(math.cos(a) * 13, h, math.sin(a) * 13) for a in [k / 7 * math.tau for k in range(7)]]; fo(nm, outward([[g_[k], g_[(k + 1) % 7], (math.cos(k * .9) * 3, h - 20 - 4 * (k % 2), math.sin(k * .9) * 3)] for k in range(7)], (0, h - 4, 0)), c1, edge=.5); fo(nm, [[(x * 1.06, y + .3, z * 1.06) for x, y, z in g_][::-1]], c2, edge=.8); fo(nm, cone(-2, h, 0, 9, 21, 5), SNOW if h > 50 else c1, edge=.5); fo(nm, cone(6, h, 2, 5, 12, 5), c2, edge=.4); add_crane(S, nm, (2, h + 26, -4), 5, CORAL if h > 50 else SUN, rot(0, 60, 0), 34, CREAM)
nm = seg('farpeak'); fo(nm, cone(0, -8, 0, 17, 66, 5, .1), PALE, edge=.7); fo(nm, cone(0, 32.4, 0, 6.9, 25.8, 5, .1), SNOW, edge=.4); fo(nm, cone(9, -8, -5, 11, 42, 5, .5), MINT.but('stripe', ('#e0c8a4', '#fff6e0'), 5), edge=.6)

# ---- behind the arena: the thousandth crane, folded out of a scrap of everything
nm = seg('thousandth'); Q = [CORAL.but('tri', ('#e0a830', '#ffe27a'), 7), SUN.but('dot', ('#e07a3c', '#ff9c5c'), 7), TEAL.but('stripe', ('#d8f4e8', '#f4fffa'), 5, 45), VIOLET.but('check', ('#8060c8', '#d8c0ff'), 7), COBALT.but('tri', ('#a8c8f0', '#e8f4ff'), 7), ROSE.but('dot', ('#ffd0e0', '#fff0f6'), 6), LEAF.but('stripe', ('#d6f08c', '#f6ffd0'), 5)]
def big(ps, pap, back=None): fo(nm, [p if back is None or (Vector(p[1]) - Vector(p[0])).cross(Vector(p[2]) - Vector(p[0])).z < 0 else p[::-1] for p in ps], pap, back, 1.1, 1.2)
for q in (1, -1):
    g = (lambda p: p) if q > 0 else mx; T = Vector((92, 112, 10)); R0, R1 = Vector((7, 40, -14)), Vector((7, 44, 26)); E = [(26, 84), (45, 101), (64, 110)]; hi = [Vector((x, y, 8)) for x, y in ((8, 50), (30, 78), (52, 98), (74, 109))] + [T]; lo = [Vector((7, 30, -6)), Vector((32, 34, 2)), Vector((56, 50, 6)), Vector((79, 78, 9)), T]
    mid = [a.lerp(b, .5) + Vector((0, 0, -7 * (1 - i / 4))) for i, (a, b) in enumerate(zip(hi, lo))]
    for i in range(4): big(g([[mid[i], mid[i + 1], hi[i + 1], hi[i]]] if i < 3 else [[mid[i], T, hi[i]]]), Q[(i + (q > 0) * 3) % 7], CREAM); big(g([[lo[i], lo[i + 1], mid[i + 1], mid[i]]] if i < 3 else [[lo[i], T, mid[i]]]), Q[(i + 2 + (q > 0) * 2) % 7], CREAM)
    big(g([[(0, 6, -20), (15, 30, -4), (0, 48, -26)], [(0, 6, -20), (0, 6, 10), (15, 30, -4)], [(0, 48, -26), (15, 30, -4), (0, 54, 10)]]), CREAM.but(), CREAM)
big(outward([[(-5.4, 42, -17), (5.4, 42, -17), (0, 104, -34)], [(5.4, 42, -17), (0, 46, 0), (0, 104, -34)], [(0, 46, 0), (-5.4, 42, -17), (0, 104, -34)]], (0, 60, -16)), CORAL); big(outward([[(-3.4, 98, -35), (3.4, 98, -35), (0, 84, -62)], [(3.4, 98, -35), (0, 105, -33), (0, 84, -62)], [(0, 105, -33), (-3.4, 98, -35), (0, 84, -62)]], (0, 97, -42)), SUN); [eyep(S, nm, (q * 2.7, 98.4, -41), 1.3, rot(0, -q * 62, 0)) for q in (1, -1)]; big(outward([[(-7, 40, 8), (7, 40, 8), (0, 96, 44)], [(7, 40, 8), (0, 30, 14), (0, 96, 44)], [(0, 30, 14), (-7, 40, 8), (0, 96, 44)]], (0, 50, 18)), VIOLET)
for i, (x, w, h, z, p) in enumerate(((-58, 34, 44, 2, PALE), (58, 34, 40, 2, PALE), (-30, 26, 26, -14, MINT), (32, 28, 30, -14, LEAF), (0, 26, 17, -30, TEAL), (-74, 20, 24, -10, PINE2), (76, 20, 26, -10, MINT))): hill(nm, x, w, h, z, p, SNOW if h > 36 else None, 4 * (-1) ** i, 12)
for i in range(16): a = math.radians(-20 + 220 * i / 15); add_crane(S, nm, (math.cos(a) * (62 + 9 * (i % 3)), 66 + math.sin(a) * (52 + 6 * (i % 2)), -30 - 5 * (i % 4)), 5.4, HUES[i % 7], rot(0, 30 * (i % 5) - 60, 0), 34, CREAM)

# ---- the gate: a letter, and it is addressed to you. Five stamps, please
g = Asset('OrigamiGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0))
def G(sg, ps, pap, back=None, e=.3, th=.3): F(g, sg, ps, pap, back, e, th)
AIRB = CREAM.but('stripe', ('#b02838', '#f05a58'), 3.6, 45)
G('frame', boxp((0, 33.6, .2), (41, 5.0, 4.2)), CREAM, e=.4); [G('frame', boxp((0, y, .2), (41.4, .9, 4.5)), AIRB, e=0) for y in (31.4, 35.8)]
for q in (1, -1):
    gm = (lambda p: p) if q > 0 else mx
    G('frame', tubep([(q * 17.4, -1, .2), (q * 17.2, 37.6, .2)], [3.7, 3.3], 8, 22.5), COBALT, e=.34); [G('frame', tubep([(q * 17.4, y, .2), (q * 17.4, y + 2.6, .2)], [3.95, 3.95], 8, 22.5, V3, 1, False), p.but('tri', ('#e0a830', '#ffe27a'), 1.4), e=0) for y, p in ((5, CORAL), (14.6, TEAL), (24.2, CORAL))]; G('frame', boxp((q * 14.2, 15.4, 1.6), (1.4, 31.4, 1.6)), CREAM, e=.2)
    G('frame', gem((q * 17.2, 40.4, .2), 3.4, 3.4, 5.6, 6), SUN.but('stripe', ('#e07a3c', '#ff9c5c'), 1.8), e=.3)
    for i, (x, w, h, z, p) in enumerate(((27, 8, 27, 4.6, PEACH), (36, 9, 20, 5.4, PALE), (24.6, 6, 16, 1.6, MINT), (32, 7, 12, 1.0, LEAF), (40, 6, 9, 2.0, TEAL))): A, L, R_, M = Vector((q * x, h, z)), Vector((q * (x - w), -1, z + .6)), Vector((q * (x + w), -1, z + .6)), Vector((q * (x + 1), -1, z - 3.6)); G('frame', [p_ if (p_[1] - p_[0]).cross(p_[2] - p_[0]).z < 0 else p_[::-1] for p_ in ([L, M, A], [M, R_, A])], p if i % 2 else p.but('stripe', ('#e0c8a4', '#fff6e0'), 2.6))
    sg = 'doorR' if q > 0 else 'doorL'; G(sg, boxp((6.5 * q, 15, 1.5), (12.9, 30, .8)), CREAM, e=0); f = lambda ps, z, p, e=.3: G(sg, [o if (o[1] - o[0]).cross(o[2] - o[0]).z < 0 else o[::-1] for o in ([Vector((q * x, y, z)) for x, y in o_] for o_ in ps)], p, CREAM, e, .3)
    f([[(12.9, .1), (12.9, 29.9), (1.6, 15)]], .9, Paper('#b85a7c', '#ffb0c8')); f([[(.05, 15.8), (12.9, .1), (.05, .1)]], .5, Paper('#a84a70', '#ff9cba')); f([[(.05, 29.9), (12.9, 29.9), (.05, 11.4)]], .1, Paper('#c86488', '#ffc2d4')); f([[(12.95, 0), (12.95, 30), (11.7, 28.8), (11.7, 1.2)], [(.05, 0), (12.95, 0), (11.7, 1.2), (.05, 1.2)], [(.05, 28.8), (11.7, 28.8), (12.95, 30), (.05, 30)]], -.12, AIRB, 0)
    f([[(math.sin(a) * 3.7 * (1 + .05 * math.sin(a * 7)) + .04, 12.2 + math.cos(a) * 3.7 * (1 + .05 * math.sin(a * 7))) for a in [math.pi * k / 8 for k in range(9)]]], -.45, Paper('#9c1c2c', '#f0485a'), .3); f([[(.05, 14.6), (.62, 13.05), (2.3, 12.95), (1.0, 11.9), (1.4, 10.3), (.05, 11.2)]], -.9, Paper('#c8323c', '#ff8478'), .16)
    # what they wrote on it
    [f([[(3.0, y), (3.0 + L, y), (3.0 + L, y + .34), (3.0, y + .34)]], -.02, Paper('#5c2454', '#8c447c'), 0) for y, L in (((6.4, 6.8), (5.0, 5.2), (3.6, 6.0)) if q < 0 else ())]
f_ = [[(x * 4.2, y * 4.8) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]]
# and on top the one who delivers
b_, w_ = crane(18, 34, .78, .72); top_ = (0, 40.4, .6); G('frame', moved(b_, top_), CREAM, e=.3); G('frame', moved(w_[:2], top_), CORAL.but('tri', ('#e0a830', '#ffe27a'), 2.6), COBALT.but('dot', ('#e0a830', '#ffe27a'), 2.6), .4, .5); G('frame', moved(w_[2:], top_), CORAL.but('tri', ('#e0a830', '#ffe27a'), 2.6), COBALT.but('dot', ('#e0a830', '#ffe27a'), 2.6), .4, .5)
region_kit.sockets(g, _t('#1c3c9c', '#6ea6ff'))
region_kit.finish(S, g, [(['pineT', 'pinfT', 'wheelT', 'cottageB', 'tellerB', 'tulipL', 'bladeL', 'wheelL', 'pomT', 'flagT'], 2, (0, 24, -.95), 8), (['giftL', 'partyL', 'streamL', 'popperB', 'giftB', 'waveT', 'kiteT', 'waveL', 'boatL', 'fishL'], 2, (0, 24, -.95), 8), (['boatB', 'whaleB', 'boxT', 'rollT', 'boxL', 'rollL', 'tapeL', 'lampO'], 2, (0, 24, -.95), 8), (['robotB', 'fortB', 'cherryT', 'stringT', 'lotusL', 'screenL', 'craneL'], 2, (0, 24, -.95), 8), (['fansB', 'nestB', 'stairs', 'ledgeO'], 2, (0, 24, -.95), 8), (['cliffO1', 'cliffO2', 'farcloud', 'farisleA', 'farisleB', 'farpeak'], 4, (0, 40, -1.0), 40), (['thousandth'], 0, (0, 60, -1.2), 60)], 'origami', (.42, .66, .78), sys.argv)
