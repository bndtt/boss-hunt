"""The Rubber Duchess: rules Sudsea, has never been wet.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_suds_boss.py [-- look back]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from suds_kit import *
from suds_kit import _t
from world_kit import tree_of, Look, paint, stroke
out = {}
BG = (.36, .68, .68)
b = Asset('RubberDuchess'); b.seg('skirt', (0, 2, 0)).seg('body', (0, 6, 2)).seg('head', (0, 25, -5), 'body').seg('jaw', (0, 32.2, -18.5), 'head').seg('wig', (0, 41.5, -6), 'head').seg('ship', (0, 56.5, -3.5), 'wig').seg('pearls', (0, 25, -5), 'body').seg2('lid', (5.6, 37.6, -16.6), 'head').seg2('curl', (11.6, 41, -6.4), 'head').seg2('wing', (18.6, 21, -3), 'body').seg('fan', (27.6, 23.6, -14.6), 'wingR').seg('tail', (0, 20, 19), 'body')
for n_, p in (('A', (-20, 5, -21)), ('B', (3, 4.6, -29)), ('C', (24, 5, -16))): b.seg('duck' + n_, p)
for n_, p in (('A', (-30, 20, -8)), ('B', (29, 33, 4)), ('C', (-24, 38, 8)), ('D', (22, 12, -22))): b.seg('bub' + n_, p)
# ---- the duck: rubber, hollow, and perfectly sure of itself
bd = blob([ball((0, 14.5, 2), (20.5, 13.2, 22), DUCK, None, 3), ball((0, 17.5, -8), (15.5, 12.5, 13), DUCK, None, 3), ball((0, 25, -7), (10.2, 9, 9.6), DUCK, None, 3)], 1.1, 2100, 3); b.add('body', bd, 'c')
b.add('tail', blob([tube([(0, 18, 17), (0, 22, 24), (0, 28.5, 28.5)], [8.5, 5.8, 1.4], DUCK, 14, 8, .72, (1, 0, 0)), tube([(4, 17, 17), (5.4, 19.6, 22), (5.6, 23, 25)], [4.6, 3.4, 1.0], DUCK, 10, 6, .8, (1, 0, 0)), tube([(-4, 17, 17), (-5.4, 19.6, 22), (-5.6, 23, 25)], [4.6, 3.4, 1.0], DUCK, 10, 6, .8, (1, 0, 0))], .7, 900, 2), 'c')
hd = blob([ball((0, 35.5, -8), (12.2, 11.4, 11.8), DUCK, None, 3), ball((6.2, 32, -11), (6, 5.4, 6), DUCK, None, 3), ball((-6.2, 32, -11), (6, 5.4, 6), DUCK, None, 3)], .75, 1600, 3); b.add('head', hd, 'c'); th = tree_of(hd)
b.add('head', blob([tube([(0, 33.8, -17), (0, 33.6, -21), (0, 34.4, -25), (0, 35.9, -28)], [5.6, 6.2, 6.0, 3.4], BEAK, 16, 8, .44, (0, 1, .02)), ball((0, 35.2, -19), (3.2, 2.6, 3.6), BEAK, None, 3)], .45, 1100, 2), 'c')
for q in (1, -1): b.add('head', ball((q * 1.5, 37.2, -21.2), (.5, .34, .8), BEAKD, rot(-20, 0, q * 20), 2))
b.add('jaw', tube([(0, 32.1, -17), (0, 31.4, -20.5), (0, 31.6, -24), (0, 32.7, -26.4)], [4.6, 5.0, 4.6, 2.4], BEAKD, 14, 8, .34, (0, 1, .02)), 'c'); b.add('jaw', tube([(0, 32.7, -18), (0, 32.3, -21), (0, 32.8, -24.4)], [3.2, 3.6, 2.4], RASP, 10, 5, .3, (0, 1, .02)))
CHK = _t('#d45c50', '#ff9c84')
for q, sg in ((1, 'R'), (-1, 'L')):
    L_ = Look((0, 35, -8), q * 62, -8); b.add('head', paint([(math.cos(a) * 2.5 + q * .6, math.sin(a) * 2.2 - 2.4) for a in [i / 16 * math.tau for i in range(16)]], L_, th, CHK, .16, 1.6)) # rouge
    if q > 0: b.add('head', paint([(math.cos(a) * .55 - 3.0, math.sin(a) * .55 - 3.6) for a in [i / 9 * math.tau for i in range(9)]], L_, th, INKS, .3, 1.2)) # a beauty spot, painted on every morning
    yaw, pit = 33, 10; d = Vector((q * math.sin(math.radians(yaw)) * math.cos(math.radians(pit)), math.sin(math.radians(pit)), -math.cos(math.radians(yaw)) * math.cos(math.radians(pit)))); m = rot(0, -q * yaw, 0) @ rot(pit, 0, 0); c = Vector((0, 35.8, -8)) + d * 11.2; RX, RY, RZ = 3.0, 3.9, 1.5; P = lambda x, y, z: tuple(c + m @ Vector((x, y, z)))
    b.add('head', ball(tuple(c), (RX, RY, RZ), IVOR, m, 3), 'c'); b.add('head', ball(P(-q * .5, -.5, -.72), (1.75, 2.5, 1.0), TURQ, m, 2), 'c'); b.add('head', ball(P(-q * .55, -.55, -1.25), (1.1, 1.7, .66), INKS, m, 2), 'c'); b.add('head', ball(P(-q * .1, .35, -1.8), (.5, .62, .22), '#ffffff', m, 1), 'g')
    b.segs['lid' + sg]['pivot'] = tuple(c); F = []; nu, nv = 14, 5; S = lambda u, v, k: P(-math.cos(math.pi * u) * RX * k * 1.03, math.sin(math.pi * u) * math.cos(math.radians(-4 + 94 * v)) * RY * k + .1, -(math.sin(math.pi * u) * math.sin(math.radians(-4 + 94 * v)) * (RZ + .9) * k)) # half a shell round the eye, already drawn half over it
    for k, s_ in ((1.05, 1), (.99, -1)):
        G = [[Vector(S(i / nu, j / nv, k)) for i in range(nu + 1)] for j in range(nv + 1)]; fs = [[G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]] for j in range(nv) for i in range(nu)]; fs = [[p for x, p in enumerate(f) if (p - f[x - 1]).length > 1e-4] for f in fs]; F += [f if s_ > 0 else f[::-1] for f in outward([f for f in fs if len(f) > 2], tuple(c))]
    b.add('lid' + sg, surf(F, LILA, 60)); b.add('lid' + sg, tube([Vector(S(i / 10, 1, 1.07)) for i in range(11)], [.2, .34, .34, .2], INKS, 5, 14))
    for i, (u, ln) in enumerate(((.98, 2.6), (.84, 2.9), (.68, 2.6), (.52, 2.1))): u = u if q > 0 else 1 - u; p = Vector(S(u, 1, 1.05)); o_ = m @ Vector((q * (1.0 - i * .22), .1 + .1 * i, -.8)).normalized(); b.add('lid' + sg, tube([p, p + o_ * ln * .55, p + o_ * ln * .9 + Vector((0, ln * .5, 0))], [.4, .3, .05], INKS, 5, 5))
    b.add('head', tube([P(-q * 2.4, 5.0, -.1), P(q * .2, 6.6, .0), P(q * 3.4, 5.7, 1.3)], [.2, .62, .14], _t('#9c5408', '#d88c1c'), 7, 8))
# ---- the hair: three hours of foam every morning, and the fleet has to be able to land on it
W0 = [(0, 45.5, -5.5, (10.8, 6.6, 9.8)), (0, 51, -4, (9.6, 6.6, 8.6)), (0, 56, -3, (6.8, 4.6, 6.4)), (6, 47.5, -10, 4.8), (-6, 47.5, -10, 4.8), (0, 48, -12.6, 4.8), (7.6, 52, -6, 4.6), (-7.6, 52, -6, 4.6), (3.6, 54, -10, 4.2), (-3.8, 53.6, -10, 4.4), (9, 46, -3, 4.8), (-9, 46, -3, 4.8), (5.6, 51, 3, 5), (-5.6, 51, 3, 5), (0, 46, 4.6, 6.4), (7, 44.5, 2.6, 5), (-7, 44.5, 2.6, 5), (4.4, 57.4, -5, 3), (-4.4, 57.4, -5, 3)]
W0 = [(x, 42.5 + (y - 42.5) * .84, z, r) for x, y, z, r in W0]
b.add('wig', suds(W0, .75, 3200, None, FOAM, 2)); wt = tree_of(b.segs['wig']['mats']['m'][0])
q_ = random.Random(5); SP = []
for i in range(46):
    a, y = q_.uniform(0, math.tau), q_.uniform(43, 57.5); o_ = Vector((0, y, -4)); h_ = wt.ray_cast(B(o_ + Vector((math.cos(a) * 30, 0, math.sin(a) * 30))), B((-math.cos(a), 0, -math.sin(a))), 40)
    if h_[0]: SP.append((*R(h_[0]), q_.choice([.5, .65, .8, 1.1, 1.45])))
adds(b, 'wig', fizz(SP, 2)); 
hl = [Vector((math.sin(a) * 11.0, 42.2 + 1.6 * math.cos(a), -7.2 - math.cos(a) * 10.4)) for a in [i / 22 * math.tau for i in range(23)]]; b.add('wig', tube(hl, [.95] * 4, CORAL, 7, 40, 1, (0, 1, 0)), 'c') # the ribbon
for q in (1, -1): b.add('wig', plate([(0, .7), (q * 2.2, 2.9), (q * 5.0, 2.7), (q * 5.4, -1.0), (q * 2.6, -2.3), (0, -.7)][::q], 1.9, CORAL, rot(14, 0, 0), (0, 44.4, -18.2), .35), 'c'); b.add('wig', plate([(0, 0), (q * 1.6, -.8), (q * 3.7, -4.6), (q * 1.9, -5.2)][::-q], .6, CORALD, rot(10, 0, 0), (0, 44.2, -18.0)))
b.add('wig', ball((0, 44.5, -18.7), (1.5, 1.6, 1.3), CORALD, None, 2), 'c')
for i in range(3): # swags of pearls
    y = 48.0 + i * 2.8; r = [11.6, 11.2, 9.2][i]
    for k in range(17): a = math.radians(-84 + 168 * k / 16); dy = -1.7 * abs(math.sin(a * 2.1)); o_ = Vector((0, y + dy, -4)); h_ = wt.ray_cast(B(o_ + Vector((math.sin(a) * 30, 0, -math.cos(a) * 30))), B((-math.sin(a), 0, math.cos(a))), 40); p = Vector(R(h_[0])) if h_[0] else o_; b.add('wig', ball(tuple(p + Vector((math.sin(a), 0, -math.cos(a))) * .35), .62 if k % 4 else .9, SUN if k % 4 else CORALL, None, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    for i, (x, y, z, r, L) in enumerate(((12.2, 41.2, -6.6, 3.9, 9.5), (13.4, 34.6, -5.2, 3.3, 8.4), (12.8, 28.9, -4.2, 2.7, 7.0))): adds(b, 'curl' + sg, roll((q * x, y, z), r, L, rot(0, -q * 14, 0) @ rot(0, 0, 0 if q > 0 else 180), LILA if i != 1 else CORAL, 16))
    b.segs['curl' + sg]['pivot'] = (q * 10.5, 43.0, -6.4)
# ---- a ship is all the rage this season
HU = [(-6.2, 2.3, .3), (-5.0, 0, 1.6), (-2, -1.3, 2.3), (2, -1.3, 2.3), (4.6, -.4, 1.9), (5.8, 1.0, 1.4)] # z, keel, half width
S0 = Vector((0, 59.4, -2.6)); RW = [[S0 + Vector((x * w, y, z)) for x, y in ((-1.0, 3.0 if i in (0, 5) else 2.3), (-.86, k + (2.3 - k) * .35), (0, k), (.86, k + (2.3 - k) * .35), (1.0, 3.0 if i in (0, 5) else 2.3))] for i, (z, k, w) in enumerate(HU)]
b.add('ship', loft([r for r in RW], RASP, 40), 'c'); b.add('ship', tube([r[4] + Vector((.1, 0, 0)) for r in RW], [.34] * 4, SUN, 5, 10)); b.add('ship', tube([r[0] - Vector((.1, 0, 0)) for r in RW], [.34] * 4, SUN, 5, 10)); b.add('ship', tube([RW[0][2] + Vector((0, .6, .5)), S0 + Vector((0, 3.6, -7.8)), S0 + Vector((0, 4.8, -9.8))], [.5, .34, .18], SUN, 6, 4))
for z, h_, w in ((-1.8, 9.4, 3.9), (2.9, 7.4, 3.2)):
    mst = S0 + Vector((0, 1.6, z)); b.add('ship', rod(mst, mst + Vector((0, h_, 0)), .3, PATENT, 7))
    for y0, y1, k in ((1.2, .56 * h_, 1.0), (.6 * h_, .92 * h_, .72)):
        SL = lambda u, v, mst=mst, y0=y0, y1=y1, w=w, k=k: mst + Vector(((u - .5) * 2 * w * k * (.86 + .14 * v), y1 + (y0 - y1) * v, -1.5 * math.sin(math.pi * v) * (1 - (2 * u - 1) ** 2 * .5) - .25)); adds(b, 'ship', towel(SL, [(0, .3, CORAL), (.3, .6, IVOR), (.6, 1, CORAL)] if k == 1 else [(0, .5, IVOR), (.5, 1, CORAL)], 6, .07, 0, None, 0, 2)); b.add('ship', rod(mst + Vector((-w * k, y1, -.2)), mst + Vector((w * k, y1, -.2)), .2, SUN, 5))
    b.add('ship', plate([(0, 0), (2.4, -.5), (0, -1.1)][::-1], .16, TURQ, rot(0, -60, 0), tuple(mst + Vector((0, h_ + 1.0, 0))))); b.add('ship', rod(mst + Vector((0, h_, 0)), mst + Vector((0, h_ + 1.1, 0)), .14, PATENT, 4))
TURN = rot(0, -40, 0) # three quarters round, or from the front it is a cake
for L in b.segs['ship']['mats'].values():
    for i, sh in enumerate(L):
        for v in sh.bm.verts: v.co = B(S0 + TURN @ (Vector(R(v.co)) - S0))
        sh.bm.normal_update(); L[i] = Shape(sh.bm, lambda p, n, f=sh.color: f(tuple(TURN.inverted() @ (Vector(p) - S0) + S0), n), sh.hard)
resize(b, ['ship'], 1.17, tuple(S0), (0, 55.4, -2.6))
# ---- round her neck: the largest bubbles of the season, on a string
for k in range(17): a = math.radians(-128 + 256 * k / 16); r = 1.35 + .75 * math.cos(a / 1.5) ** 2; p = Vector((math.sin(a) * 11.6, 25.6 - 3.4 * math.cos(a * .5) ** 4, -7.4 - math.cos(a) * 11.4)); b.add('pearls', ball(tuple(p), r, FOAMS[(0, 1, 3)[k % 3]], None, 2), 'c')
adds(b, 'pearls', shell((0, 19.0, -20.6), 4.2, rot(-14, 0, 180) @ rot(0, 0, 180), TURQD, MINTP, 7, 150, .3, 3))
# ---- the wings, and in one of them the fan
for q, sg in ((1, 'R'), (-1, 'L')):
    up = q > 0; A_ = [(q * 17.6, 21, -2), (q * 23.4, 22, -4), (q * 26.6, 22.6, -11.5)] if up else [(q * 17.4, 20.5, -3), (q * 22.6, 17.6, 4), (q * 23.4, 20, 14)]
    sh = [tube(A_, [5.2, 5.0, 2.7], DUCKD, 14, 8, .62, (q, .2, .2))] + [tube([Vector(A_[1]) + Vector((0, dy * .4, 0)), Vector(A_[1]).lerp(Vector(A_[2]), .6) + Vector((q * .8, dy, dz)), Vector(A_[2]) + Vector((q * .9, dy * 2.0, dz * 2.2))], [3.4, 2.5, .7], DUCKD, 9, 6, .66, (q, .2, .2)) for dy, dz in (((-1.9, .8), (-3.7, 2.4)) if up else ((-1.6, -1.4), (1.9, 1.0)))]
    b.add('wing' + sg, blob(sh, .6, 1100, 2), 'c')
FM = rot(4, -16, 0) @ rot(0, 0, -16); FB = Vector((27.4, 23.8, -15.0)); b.add('fan', rod(FB + FM @ Vector((0, -2.6, .3)), FB + FM @ Vector((0, 1.0, .3)), .7, CHROME, 9, .55), 'c'); adds(b, 'fan', shell(tuple(FB + FM @ Vector((0, .4, 0))), 10.5, FM, RASP, CORALL, 11, 160, .22, 4, .05)); b.segs['fan']['pivot'] = tuple(FB)
for i in range(6): a = math.radians(-66 + 132 * i / 5); b.add('fan', ball(tuple(FB + FM @ Vector((math.sin(a) * 9.6, .4 + math.cos(a) * 9.6, -.5))), .72, SUN, None, 1))
# ---- her skirt is what is left in the bath
q_ = random.Random(9); SK = []
for i in range(17): a = i / 17 * math.tau; SK.append((math.cos(a) * (22.5 + q_.uniform(-1, 1)), q_.uniform(2.2, 3.8), 1 + math.sin(a) * (24 + q_.uniform(-1, 1)), (q_.uniform(5.4, 7.0), q_.uniform(4.2, 5.6), q_.uniform(5.4, 7.0))))
for i in range(12): a = (i + .4) / 12 * math.tau; SK.append((math.cos(a) * 16.6, q_.uniform(5.8, 7.4), 1.4 + math.sin(a) * 17.8, q_.uniform(3.4, 4.6)))
b.add('skirt', suds(SK, 1.0, 2900, FOAMB, FOAM, 2, .05)); st = tree_of(b.segs['skirt']['mats']['m'][0]); SP = []
for i in range(44):
    a = q_.uniform(0, math.tau); r = q_.uniform(20, 29); h_ = st.ray_cast(B((math.cos(a) * r, 40, 1 + math.sin(a) * r)), Vector((0, 0, -1)), 60)
    if h_[0] and R(h_[0])[1] > .5: SP.append((*R(h_[0]), q_.choice([.6, .8, 1.0, 1.5, 1.9])))
adds(b, 'skirt', fizz(SP, 4))
for n_, k, y, tr in (('A', 2.5, 3.0, 24), ('B', 2.1, 2.2, -8), ('C', 2.3, 3.0, -34)): p = b.segs['duck' + n_]['pivot']; put(b, 'duck' + n_, duck((p[0], y + 2.6, p[2]), k, rot(0, tr, 0), DUCK, .9))
for n_, r in (('A', 3.4), ('B', 2.6), ('C', 2.0), ('D', 1.7)): put(b, 'bub' + n_, bubble(b.segs['bub' + n_]['pivot'], r, 3 if r > 2.2 else 2))
resize(b, list(b.order), .95, (0, 0, 0), (0, 0, 0)); out['RubberDuchess'] = b
finish(out, dict(RubberDuchess=66), sys.argv, BG)
