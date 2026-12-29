"""The two strongest of the Four Perils and their boss.   sh tools/blender.sh creatures_perils2.py [-- look back Hundun | -- try Hundun fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from perils_kit import *
from perils_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Hundun: six legs, four wings, and where every other animal has a face, nothing at all
u = Asset('Hundun').seg('body', (0, 18, 1)).seg('whirl', (0, 18.4, -8.0), 'body').seg('face', (0, 18.4, -9.0), 'body').seg('tail', (0, 19, 11), 'body').seg2('wingU', (6.0, 25.0, 1.0), 'body').seg2('tipU', (16.0, 33.4, 3.4), 'wingU').seg2('wingD', (8.6, 19.6, 4.6), 'body')
RD = [P3('#3c0814', '#a01824', '#e04c2c'), P3('#5c0c14', '#c82c20', '#f88040'), P3('#2c0612', '#7c1020', '#b8302c'), P3('#8c1c0c', '#ec5c1c', '#ffc050')]; RDS, RDD = _t('#4c0a16', '#a01c22'), _t('#2c0610', '#5c0e1a'); DK, DKL = [P3('#0c0a18', '#241c3c', '#4c3c6c')], _t('#141024', '#3c3458')
cl = blob([ball((0, 18.6, 1.0), (9.0, 8.2, 10.0), RDS), ball((0, 21.6, 3.4), (7.0, 6.6, 8.0), RDS), ball((0, 18.0, 7.0), (6.4, 6.0, 7.0), RDS)], .7, 420, 3); u.add('body', cl)
def round_(p, k=1.0): # the fur lies in a whirl round the place where the face should be, and further back it blows away
    a = math.atan2(p[1] - 18.4, p[0]); f = smooth(-10, 6, p[2]); return Vector((-math.sin(a) * (1 - .55 * f) + math.cos(a) * .34, math.cos(a) * (1 - .55 * f) + math.sin(a) * .34, .30 + 1.0 * f))
u.add('body', pelt(cl, 230, 1.55, round_, lambda p: 5.0 + .10 * (p.z + 9), lambda p, r: 2 if p.y < 13 and r < .7 else 0 if r < .5 else 1 if r < .84 else 3, RD, 3, lambda p, n: p.z > -8.6, .30, -.10, .50, .42, False))
# curls of cloud: the fur rolls up where the storm turns
def curl(sg, at, m, r, th, way=1, col=None, turns=1.35, tail=2.0, n=15):
    at = Vector(at); P = [at + m @ Vector((-r * tail * way, -r * 1.02 - r * .25 * tail, 0)), at + m @ Vector((-r * tail * .45 * way, -r * 1.10, r * .1))]
    for i in range(9): q = i / 8; a = -math.pi / 2 + way * q * turns * math.tau; k = r * (1 - .72 * q); P.append(at + m @ Vector((math.cos(a) * k, math.sin(a) * k, r * .22 * q)))
    one(u, sg, tube(P, [.05, th * .85, th * 1.1, th, th * .9, th * .8, th * .6, th * .35, .05], col or RDS, 6, n, .9, tuple(m @ Vector((0, 0, 1))), 50))
CR = [_t('#7c1418', '#ec5024'), _t('#941c14', '#f8742c'), _t('#5c0c18', '#c42c24')]
for i, (x, y, z, ry, rz, r, w_) in enumerate(((8.8, 25.0, -7.6, -22, 24, 3.0, 1), (11.0, 14.6, -6.6, -26, -24, 2.9, -1), (9.6, 25.6, 5.0, -74, 10, 2.6, 1), (4.6, 28.6, -2.4, -24, 50, 2.0, 1), (10.8, 17.4, 8.0, -96, -10, 2.7, 1), (5.6, 10.8, -5.0, -30, -80, 1.9, -1))):
    for q in (1, -1): m = rot(0, ry * q, 0) @ rot(0, 0, rz * q); curl('body', (x * q, y, z), m, r, r * .42, w_ * q, CR[i % 3])
# the ember that is always inside a storm
one(u, 'body', locks([(p - n * .2, round_(p) + n * .55, n, 4.6, 1.3, -.1, 0, .5) for p, n in scatter(cl, 26, 3.0, 9, lambda p, n: p.z > -7 and abs(n.z) < .9)], [GL('#c43804', '#e88c14')], 60, False), mt='g')
# the whirl: three rings that turn against each other in one sense only
for j, (n, k, L, w_, z, c) in enumerate(((22, 6.6, 7.6, 2.4, -6.6, (0, 1)), (18, 5.5, 5.4, 2.1, -8.0, (1, 0)), (15, 4.7, 4.0, 1.7, -9.0, (4, 4)))):
    A_ = []
    for i in range(n): a = i / n * math.tau + j * .2; o_ = Vector((math.cos(a), math.sin(a) * 1.16, 0)); t_ = Vector((-math.sin(a), math.cos(a), 0)); A_.append((Vector((0, 18.4, z)) + o_ * k, o_ * (.62 - .10 * j) + t_ * .85 + Vector((0, -.55 * max(0, -o_.y) + .3 * max(0, o_.y), 0)) * (j < 2) + Vector((0, 0, -.10 + .10 * j)), Vector((o_.x * .35, o_.y * .35, -1)), L * (1 + .20 * math.sin(i * 2.1) + (.26 * max(0, -o_.y) ** 2 + .42 * max(0, o_.y) ** 3 if j < 2 else 0)), w_, .12, c[i % 2], .42))
    u.add('whirl' if j else 'body', locks(A_, RD + DK))
# the face. Somebody once wanted to be kind and drilled eyes into it. It did not like that
GF = gloss('#5c2c08', '#c47c1c', '#fcd070', 0, 1); u.add('face', ball((0, 18.4, -9.6), (4.7, 6.3, 3.4), GF, rot(4, 0, 0), 3), 'c'); one(u, 'face', loft([[Vector((math.cos(a) * 4.95 * k, 18.4 + math.sin(a) * 6.6 * k, z)) for a in [j / 22 * math.tau for j in range(22)]] for k, z in ((.93, -8.2), (1.03, -9.0), (1.0, -9.7), (.93, -9.9))], DKL, 30))
# its tail, the end of the storm
TQ = Limb([(0, 19.0, 9.0), (0, 21.4, 14.4), (2.6, 25.6, 17.6), (5.0, 30.4, 15.6), (2.6, 33.2, 13.2), (.6, 31.2, 13.8)], [5.4, 4.6, 3.4, 2.4, 1.5, .3], (1, 0, 0), 1, 10); u.add('tail', skin_(TQ, 0, 1, 9, RDD, 9)); u.add('tail', locks([(ring_at(TQ, v, a, .9), TQ.frame(v)[0] + out_at(TQ, v, a) * .30, out_at(TQ, v, a), 4.6 * (TQ.r(v) / 5) ** .4, .9 + .42 * TQ.r(v), -.05, (0, 1, 2, 3)[i % 4], .4) for i in range(62) for v, a in ((.02 + .92 * i / 62, i * 2.4),)], RD, 60, False))
# six legs: three pairs, one behind the other, each further out
LK = _t('#1c1428', '#54446c')
for nm, hx, hz, kx, ky, kz, fx, fz in (('A', 5.0, -3.6, 6.4, 8.8, -8.4, 6.2, -6.2), ('B', 7.2, 2.6, 10.6, 8.8, .2, 11.2, 2.2), ('C', 7.0, 8.4, 12.6, 8.8, 6.6, 15.4, 9.6)):
    u.seg2('leg' + nm, (hx, 14.2, hz)).seg2('shin' + nm, (kx, ky, kz), 'leg' + nm); th = blob([ball((hx, 14.4, hz), (3.2, 3.6, 3.4), RDD), tube([(hx, 14, hz), ((hx + kx) / 2, 11.4, (hz + kz) / 2 - .4), (kx, ky, kz)], [2.9, 2.3, 1.7], RDD, 9, 4)], .5, 110, 2); u.add2('leg' + nm, th)
    u.add2('leg' + nm, pelt(th, 30, 1.4, lambda p: (.25, -1, .3), lambda p: 3.8, lambda p, r: 2 if r < .5 else 0, RD, 5, lambda p, n: n.x > -.6, .24, -.05, .56, .4, False)); S_ = Limb([(kx, ky, kz), (kx + (fx - kx) * .6, ky * .5, (kz + fz) / 2 + .9), (fx, 1.6, fz)], [1.8, 1.45, 1.7], V3, 1, 8); u.add2('shin' + nm, skin_(S_, 0, 1, 4, LK, 8)); two(u, 'shin' + nm, band(S_, .50, .22, 1.32, OLD, 9), band(S_, .38, .04, 1.5, BRZL, 9), band(S_, .62, .04, 1.5, BRZL, 9)); u.add2('shin' + nm, ball((fx, 1.2, fz - .5), (2.2, 1.2, 2.5), LK, None, 1))
    for a in (-34, 0, 34): d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); u.add2('shin' + nm, claw(Vector((fx, 1.2, fz - .5)) + d * 1.9, d, 2.6, .72, BRZL, .32))
# four wings of night, edged in bronze
NT, NTD = _t('#1c1c3c', '#50548c'), _t('#0e0e22', '#2c2c54')
def wing_(sg, P, R_, feathers, cov, w_): # an arm of bone and feathers, spread for whoever stands before it
    two(u, sg, tube(P, R_, NT, 7, 7)); C = catmull(P, 40)
    for i, (v, a, L) in enumerate(feathers): a = math.radians(a); two(u, sg, plume(C[int(v * 40)] + Vector((0, 0, .32 * (i % 2))), (math.cos(a), math.sin(a), .12), L, w_, (0, -.05, -1), (NT, NTD, BRZL), .11, .05, ((.24, 0), (.80, .3), (1.0, .68), (.62, .9), (0, 1)), .17))
    two(u, sg, locks([(C[int(v * 40)] + Vector((0, .3, -.8)), (math.cos(math.radians(a)), math.sin(math.radians(a)), -.06), (0, 0, -1), L, 2.0, .02, i % 2, .3) for i, (v, a, L) in enumerate(cov)], [P3('#141430', '#343868', '#6c74b0'), P3('#0c0c20', '#24264c', '#4c5490')]))
wing_('wingU', [(5.0, 24.0, 1.4), (10.4, 28.0, 4.0), (16.2, 33.6, 3.4)], [2.0, 1.5, 1.2], [(.34, -38, 10.5), (.60, -30, 12.6), (.84, -22, 14.4)], [(v, a, L) for v, a, L in ((.2, -48, 5.4), (.36, -42, 5.8), (.52, -36, 6.2), (.68, -30, 6.4), (.84, -25, 6.6))], 4.7)
wing_('tipU', [(16.0, 33.4, 3.4), (18.6, 37.4, 3.0), (20.0, 41.4, 2.6)], [1.2, .9, .3], [(.02, -12, 15.6), (.28, 4, 16.2), (.52, 21, 16.0), (.76, 39, 15.0), (.98, 60, 13.4)], [(.05, -18, 6.6), (.3, 2, 6.6), (.55, 22, 6.2), (.8, 42, 5.6)], 4.8)
wing_('wingD', [(7.6, 19.8, 4.8), (13.4, 22.6, 6.6), (19.4, 23.0, 5.8)], [1.7, 1.3, .7], [(.35, -62, 9.4), (.56, -48, 11.6), (.75, -34, 13.0), (.90, -18, 13.8), (1.0, 0, 13.4), (1.0, 18, 11.6)], [(.25, -70, 4.6), (.45, -56, 5.2), (.65, -42, 5.4), (.85, -26, 5.4), (.98, -6, 5.2)], 4.3)
out['Hundun'] = u

# ------------------------------------------------------------------ Qiongqi: a tiger as black as lacquer, with the horns of a bull and wings like an armoury. In a quarrel it eats the one who is right
z = Asset('Qiongqi').seg('body', (0, 17, 2)).seg('head', (0, 23.6, -10.4), 'body').seg('jaw', (0, 22.0, -11.8), 'head').seg2('ear', (3.4, 28.4, -11.0), 'head').seg2('wing', (3.6, 22.4, -1.6), 'body').seg2('hand', (13.6, 33.6, 1.6), 'wing').seg('tailA', (0, 18.4, 13.4), 'body').seg('tailB', (1.4, 26.4, 21.6), 'tailA').seg2('legF', (4.4, 17.0, -5.4)).seg2('shinF', (5.6, 10.0, -2.8), 'legF').seg2('legB', (4.2, 16.4, 9.6)).seg2('shinB', (5.4, 9.2, 6.4), 'legB')
NB, NBD, NBL = _t('#12131f', '#474b66'), _t('#0a0b14', '#262a3e'), _t('#24273a', '#7278a0'); BF = [P3('#0e0f1a', '#30344c', '#686e96'), P3('#181a2a', '#454a68', '#8c93bc'), P3('#7c4408', '#d89430', '#ffe08c')]; GO = _t('#a05c0c', '#ffcc58', .36)
hd = blob([ball((0, 18.0, -4.6), (5.0, 5.8, 5.4), NB), ball((3.2, 18.6, -5.0), (3.1, 4.4, 4.2), NB), ball((-3.2, 18.6, -5.0), (3.1, 4.4, 4.2), NB), ball((0, 17.6, 3.2), (4.2, 4.5, 6.4), NB), ball((0, 17.6, 9.8), (4.6, 5.0, 4.8), NB), ball((0, 21.8, -7.6), (3.7, 4.0, 4.0), NB)], .42, 760, 4); z.add('body', hd); SKB = on_skin(hd)
ST = []
for i, zz in enumerate((-6.6, -4.0, -1.4, 1.2, 3.8, 6.4, 9.0, 11.6)): d = 1 if i % 2 else -1; ST.append([(.2, 25, zz + .4), (3.4, 22.6, zz - .5), (5.2, 18.6, zz + .7 * d), (4.8, 15.4 + (i % 3), zz + 1.7 * d)]); ST.append([(6, 19.4 - (i % 2) * 1.6, zz + 1.4), (5.8, 16.6, zz + 1.2 + .5 * d), (4.4, 13.8, zz + 2.0 * d + 1.2)])
for L in ST: two(z, 'body', brand(SKB, [L], .40, GO, 7, .12))
z.add('body', locks([(SKB((0, 27, zz))[0] + Vector((x * .8, -.2, 0)), (x * .55, .95, .95), (x, .5, -.6), 3.6 - .13 * abs(zz + 6), 1.5, -.12, (0, 1)[(i + int(x)) % 2], .4) for i, zz in enumerate([-9 + 1.5 * j for j in range(14)]) for x in (-1, 0, 1)], BF)) # a crest along its back
z.add('body', pelt(hd, 46, 1.35, lambda p: (p.x * .3, -1, -.1), lambda p: 4.4, lambda p, r: 0 if r < .5 else 1 if r < .85 else 2, BF, 7, lambda p, n: p.z < -6.0 and p.y < 24, .30, -.06, .5, .4, False))
# the head, on the point of a roar
HM, HA, HS = rot(-13, 0, 0), Vector((0, 24.8, -12.6)), 1.50; H, X = head_of(z, 'head', HM, HA, HS); HJ, XJ = head_of(z, 'jaw', HM, HA, HS); THR = _t('#3c0c1c', '#9c3440')
X(carved([row(3.0, (0, .6), (1.1, .6), (2.2, 1.2), (2.6, 2.4), back=4.4), row(2.4, (0, -.9), (1.3, -.8), (2.8, .3), (3.4, 2.2), back=4.8), row(1.6, (0, -1.9), (1.1, -1.7), (3.0, -.3), (3.7, 2.0), back=5.0), row(.9, (0, -2.5), (.8, -2.0), (2.6, -.5), (3.7, 1.9), back=5.0), row(.2, (0, -4.1), (1.1, -3.6), (2.6, -1.2), (3.6, 1.8), back=4.8), row(-.5, (0, -4.7), (1.7, -4.1), (2.8, -1.7), (3.5, 1.6), back=4.4), row(-1.3, (0, -4.3), (1.8, -3.9), (2.8, -1.7), (3.2, 1.4), back=4.0), row(-1.7, (0, -3.6), (1.4, -3.3), (2.4, -1.4), (2.8, 1.2), back=3.6)], [NB, NBD, NBL, GO], lambda i, j: 1 if i in (2, 3) and j < 2 else 2 if i in (4, 5) and j == 0 else 0, 24))
JO = rot(-17, 0, 0); JP = Vector((0, -1.6, 1.6)); jr = lambda s_: moved(s_, JO, (0, 0, 0), 1, tuple(JP)); XJ(jr(carved([row(-1.9, (0, -3.7), (1.2, -3.4), (2.2, -1.4), (2.7, 1.4), back=3.2), row(-2.7, (0, -4.0), (1.3, -3.6), (2.2, -1.4), (2.6, 1.4), back=3.0), row(-3.5, (0, -3.2), (.9, -2.9), (1.6, -1.0), (1.9, 1.2), back=2.4)], [NBD, NB], lambda i, j: 0 if j > 1 else 1, 24)))
X(ball((0, -1.6, .2), (2.2, 1.3, 2.6), THR, None, 2)); XJ(jr(tube([(0, -1.6, 1.0), (0, -1.5, -1.6), (0, -1.9, -3.4)], [.95, .95, .4], _t('#8c2c3c', '#e0707c'), 6, 4, .4, (0, 1, 0))))
H(ball((.92, -.75, -4.2), (1.05, .80, .85), NBL, None, 1)); X(plate([(-.72, .42), (.72, .42), (.36, -.30), (0, -.52), (-.36, -.30)], .5, _t('#7c4408', '#e8a83c'), rot(-14, 0, 0), (0, .15, -4.7), .3))
for x, z_, L, r_ in ((1.25, -3.8, 2.9, .44), (.42, -4.3, .8, .20), (2.0, -2.6, 1.0, .28)): H(fang((x, -1.4, z_), (.04, -1, -.05), L, r_, IVO))
for x, z_, L, r_ in ((1.05, -3.4, 2.0, .38), (.35, -3.6, .6, .18), (1.75, -2.2, .9, .26)): HJ(jr(fang((x, -2.0, z_), (.05, 1, -.05), L, r_, IVO)))
H(ember_eye((1.72, 1.25, -1.75), rot(0, -30, 0) @ rot(0, 0, 17), .98, .54, '#0a9450', '#48dc98')); H(tube([(.3, 1.35, -2.6), (1.5, 2.0, -2.5), (2.9, 2.7, -1.2), (3.9, 3.6, .8)], [.30, .52, .48, .06], NBL, 6, 7, .8, (0, 1, 0), 26))
HK = on_skin(carved([row(3.0, (0, .6), (1.1, .6), (2.2, 1.2), (2.6, 2.4), back=4.4), row(2.4, (0, -.9), (1.3, -.8), (2.8, .3), (3.4, 2.2), back=4.8), row(1.6, (0, -1.9), (1.1, -1.7), (3.0, -.3), (3.7, 2.0), back=5.0), row(.2, (0, -4.1), (1.1, -3.6), (2.6, -1.2), (3.6, 1.8), back=4.8), row(-1.7, (0, -3.6), (1.4, -3.3), (2.4, -1.4), (2.8, 1.2), back=3.6)], [NB]))
H(brand(HK, [[(.25, 2.0, -3), (.6, 2.8, -2), (.45, 3.4, 0)], [(1.0, 2.6, -2), (1.6, 3.2, -.6), (1.7, 3.6, 1)], [(3.8, 1.4, -.6), (4.2, 1.0, 1.0), (4.2, 1.2, 2.6)], [(3.4, .2, -1.2), (4.2, -.2, .6), (4.4, .1, 2.4)], [(3.2, -.9, -1.0), (4, -1.2, .6), (4, -1.1, 2.0)]], .17, GO, 5, .07))
H([tube([(1.5, -.7, -4.6), (3.2, -.5, -5.0), (5.0, -1.0 + dy, -4.6), (6.2, -1.9 + dy * 1.7, -3.8)], [.07, .07, .06, .02], IVO, 3, 5) for dy in (.7, .0)])
MN = []
for j, (z_, k, L) in enumerate(((1.5, 1.0, 2.9), (2.8, 1.12, 3.9), (4.2, 1.16, 4.6))):
    for i in range(13): a = math.radians(-66 + 312 * (i + .5 * (j % 2)) / 12.5); o_ = Vector((math.cos(a), math.sin(a), 0)); MN.append((Vector((o_.x * 3.3 * k, .8 + o_.y * 2.9 * k, z_)), o_ + Vector((0, -.12, .4 + .15 * j)), (o_.x * .3, o_.y * .3, -1), L * (1.15 - .25 * o_.y), 1.8, -.10, (2, 0, 1)[(i + j) % 3 if j < 2 else 1 + i % 2], .4))
X(locks(MN, BF)); XJ(locks([((x, -3.0, -2.6 + .5 * abs(x)), (x * .3, -1, .1), (x * .2, 0, -1), 2.6 - .5 * abs(x), .9, .1, 2 if i % 2 else 1, .4) for i, x in enumerate((-1.2, -.6, 0, .6, 1.2))], BF))
two(z, 'ear', [moved(s_, HM, HA, HS) for s_ in (carved([[(0, .0, -.35), (.9, .0, 0), (0, .0, .35)], [(0, 1.1, -.25), (.75, 1.1, .1), (0, 1.1, .3)], [(0, 2.3, .1), (.10, 2.3, .12), (0, 2.3, .16)]], [NBD, GO], lambda i, j: 0),)] ) if False else two(z, 'ear', moved(plate([(-.9, 0), (.9, -.2), (1.1, 1.2), (.5, 2.2), (-.6, 1.4)], .6, NBD, rot(-10, -30, -34), (2.55, 2.9, 1.4), .35), HM, HA, HS))
# horns of old bronze: they come out to the sides, and then they mean you
HR = Limb([(1.7, 2.7, .9), (4.0, 4.3, 1.2), (6.3, 6.2, -.2), (6.7, 8.8, -2.6), (5.2, 10.6, -4.8)], [1.0, .95, .8, .52, .03], (0, 0, 1), 1, 9); GH = aged(.1, .9, .5, BRZL, PAT); H(tube([HR.pos(i / 8) for i in range(9)], [1.0, .98, .94, .88, .78, .66, .48, .28, .03], GH, 9, 12, 1, (0, 0, 1)), [band(HR, v, .035, 1.18, BRZL, 9) for v in (.10, .20, .30, .40, .50)])
# wings: feathers like drawn blades, a guard of green bronze over the bone
FN, FND, FNR = _t('#181b2c', '#4c5478'), _t('#0c0e18', '#2a3048'), GO; S0, E0, W0, T0 = Vector((3.2, 22.2, -1.6)), Vector((9.2, 26.0, 3.0)), Vector((13.6, 33.6, 1.6)), Vector((15.6, 41.0, .4)); BC = catmull([S0, E0, W0], 40); bone = lambda v: BC[int(v * 40)]
two(z, 'wing', tube([S0 - Vector((1.4, 0, 0)), S0 + Vector((2.4, .8, 1.6)), E0, E0.lerp(W0, .5) + Vector((.5, 0, .1)), W0], [2.2, 1.9, 1.5, 1.25, 1.1], NB, 8, 10)); two(z, 'hand', tube([W0, W0.lerp(T0, .5) + Vector((.4, 0, 0)), T0], [1.2, .9, .3], NB, 7, 5))
def quill(sg, p, a, L, w_, i): a = math.radians(a); d = Vector((math.cos(a), math.sin(a), .13)).normalized(); c = rainbow(p, d, L, ('#0c0e1a', '#1c2036', '#285058', '#7c6424', '#e8a83c'), (0, .42, .68, .86, 1.0), .28); two(z, sg, plume(Vector(p) + Vector((0, 0, .36 * (i % 2))), d, L, w_, (0, -.05, -1), (c, FND, FNR), .13, .04, ((.26, 0), (.86, .26), (1.0, .70), (.55, .9), (0, 1)), .13))
for i, (v, a, L) in enumerate(((.14, -82, 8.0), (.30, -76, 10.4), (.45, -70, 12.6), (.60, -62, 14.6), (.75, -53, 16.2), (.89, -43, 17.4))): quill('wing', bone(v), a, L, 4.5, i)
for i, (v, a, L) in enumerate(((.0, -31, 18.6), (.17, -17, 19.4), (.34, -2, 19.6), (.51, 13, 19.2), (.68, 29, 18.2), (.84, 46, 16.6), (1.0, 64, 14.6))): quill('hand', W0.lerp(T0, v), a, L, 4.4, i)
two(z, 'wing', locks([(bone(v) + Vector((0, .2 - .8 * k, -1.2)), (math.cos(math.radians(-70 + 24 * v)), math.sin(math.radians(-70 + 24 * v)), -.06), (0, 0, -1), 5.4 + 2.0 * v - k, 2.3, .02, k, .3) for k in (0, 1) for v in [j / 9 for j in range(10)]], BF)); two(z, 'hand', locks([(W0.lerp(T0, v) + Vector((0, 0, -1.0)), (math.cos(a), math.sin(a), -.05), (0, 0, -1), 7.4 - 1.6 * v, 2.3, .02, i % 2, .3) for i, (v, a) in enumerate([(j / 7, math.radians(-34 + 98 * j / 7)) for j in range(8)])], BF))
for v0, v1, r_, sg in ((.16, .50, 1.75, 'wing'), (.56, .92, 1.5, 'wing')):
    a_, b_ = bone(v0), bone(v1); d = (b_ - a_).normalized(); s_ = d.cross(Vector((0, 0, -1))).normalized(); s_ = -s_ if s_.y < 0 else s_; Rr = [[a_.lerp(b_, k) + (Vector((0, 0, -1)) * math.cos(t) + s_ * math.sin(t)) * r_ * (1.0 + .22 * math.sin(k * math.pi)) for t in (-.7, 0, .8, 1.6)] for k in (0, .5, 1)]; two(z, sg, armor(Rr, tuple((a_ + b_) / 2 + Vector((0, 0, .6))), OLD, BRZL, .28, 3, 4, .3, None)); c = a_.lerp(b_, .5) + (Vector((0, 0, -1)) * .92 + s_ * .38) * r_ * 1.36; two(z, sg, scrolls(lambda x, y, c=c, d=d, s_=s_: c + d * x + s_ * y, (0, 0, -1), [(0, 0, r_ * .52, -1.2, 1)], .15, BRZL, .14))
two(z, 'hand', flint_ := [spike(tuple(W0 + Vector((-.3, .6, -.8))), (-.35, 1, -.75), 5.4, .85, BRZL, 6)])
# legs of a hunter
LG = lambda P, R_: blob([tube(P, R_, NB, 10, 6), ball(tuple(P[0]), (R_[0] * .98, R_[0] * 1.22, R_[0] * 1.15), NB)], .4, 210, 2)
for sg, sh_, P, R_, SP, SR, ft in (('legF', 'shinF', [(4.4, 17.0, -5.4), (5.4, 13.4, -4.4), (5.6, 10.0, -2.8)], [2.9, 2.4, 1.75], [(5.6, 10.2, -2.8), (5.8, 5.8, -4.0), (5.8, 1.7, -6.2)], [1.75, 1.45, 1.35], (5.8, -6.4)), ('legB', 'shinB', [(4.0, 16.2, 9.6), (5.2, 12.6, 7.6), (5.4, 9.2, 6.4)], [3.3, 2.8, 1.8], [(5.4, 9.4, 6.4), (5.6, 5.8, 10.4), (5.7, 1.7, 9.0)], [1.75, 1.2, 1.3], (5.7, 8.6))):
    g_ = LG([Vector(p) for p in P], R_); z.add2(sg, g_); f_ = on_skin(g_); y0 = P[0][1]; two(z, sg, brand(f_, [[(P[0][0] + 3, y0 - dy, P[0][2] - 3.2), (P[0][0] + 4, y0 - dy - .9, P[0][2]), (P[0][0] + 3, y0 - dy - .2, P[0][2] + 3.0)] for dy in (.2, 2.4, 4.4)], .34, GO, 6, .12)); two(z, sg, locks([(Vector(P[2]) + Vector((x, .4, 1.2)), (x * .3, -.3, 1), (0, 1, .2), 3.2, 1.3, -.05, 1, .4) for x in (-.7, 0, .7)], BF))
    SL = Limb(SP, SR, V3, 1, 9); z.add2(sh_, skin_(SL, 0, 1, 6, NB, 9)); two(z, sh_, band(SL, .60, .20, 1.30, OLD, 9), band(SL, .48, .04, 1.44, BRZL, 9), band(SL, .72, .04, 1.44, BRZL, 9)); fx, fz = ft; z.add2(sh_, ball((fx, 1.25, fz - .7), (2.1, 1.25, 2.6), NB, None, 2))
    for i, x in enumerate((-1.35, -.45, .45, 1.35)): z.add2(sh_, ball((fx + x, .95, fz - 2.7 + .3 * abs(x)), (.62, .9, 1.1), NBL if i % 2 else NB, None, 1)); z.add2(sh_, claw((fx + x, 1.1, fz - 3.5 + .3 * abs(x)), (x * .12, -.1, -1), 1.7, .34, GO, .34, 4))
# the tail: rings of gold, and a leaf of bronze at its end
QT = Limb([(0, 18.6, 13.0), (.4, 18.6, 18.0), (1.4, 24.0, 22.0), (.2, 31.0, 22.6), (-3.4, 36.4, 20.2)], [1.6, 1.35, 1.15, .95, .6], (1, 0, 0), 1, 8)
for sg, a_, b_ in (('tailA', 0, .56), ('tailB', .5, 1)): z.add(sg, skin_(QT, a_, b_, 7, NB, 8)); [one(z, sg, band(QT, v, .045, 1.12, GO, 8)) for v in ([.12, .22, .32, .42] if a_ == 0 else [.60, .70, .80, .90])]
one(z, 'tailB', plume(QT.pos(.97), QT.frame(1)[0] + Vector((-.1, .1, 0)), 10.5, 5.0, (.3, .3, -1), (OLD, PATD, BRZL), .3, .08, ((.2, 0), (.9, .30), (.7, .55), (.42, .8), (0, 1)), .16), locks([(QT.pos(.95), QT.frame(.98)[0] + o_ * .7, o_, 3.6, 1.3, -.05, i % 2, .4) for i in range(6) for o_ in (out_at(QT, .95, i * 1.05),)], BF))
out['Qiongqi'] = z

exec((pathlib.Path(__file__).parent / 'creatures_perils_boss.py').read_text())

SIZES = dict(Hundun=38, Qiongqi=44, Taotie=62)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
