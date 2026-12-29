"""The Obsidian Temple's first three.   sh tools/blender.sh creatures_obsidian1.py [-- look back Smokehowl | -- try Smokehowl fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from obsidian_kit import *
from obsidian_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Smokehowl: an ape of smoke that walks on two axes. Its howl is the only warm thing in it
s = Asset('Smokehowl').seg('body', (0, 14, 1)).seg('head', (0, 20.4, -3.6), 'body').seg('jaw', (0, 19.0, -5.2), 'head').seg('mane', (0, 20.5, -1.5), 'body').seg('smokeA', (0, 9.4, 2.6), 'body').seg('smokeB', (0, 6.6, 9.4), 'smokeA').seg('smokeC', (3.2, 12.4, 14.6), 'smokeB').seg2('leg', (5.6, 19.2, -1.0)).seg2('shin', (11.4, 14.2, 1.8), 'leg')
SM = [P3('#1c1a34', '#504c78', '#a09cc8'), P3('#2c2a4c', '#7470a0', '#c8c4e4'), P3('#46446c', '#9c98c4', '#ece8f8')]; SMS, SMD = _t('#1c1a34', '#524e78'), _t('#121024', '#34304e')
bd = blob([ball((0, 17.6, -.6), (4.9, 3.9, 3.7), SMS), ball((3.6, 18.6, -.6), (2.9, 2.7, 2.8), SMS), ball((-3.6, 18.6, -.6), (2.9, 2.7, 2.8), SMS), ball((0, 13.2, .6), (3.4, 3.8, 2.9), SMS), ball((0, 10.0, 1.8), (2.5, 2.8, 2.4), SMS)], .4, 620, 3); s.add('body', bd)
s.add('body', pelt(bd, 150, 1.15, lambda p: (p.x * .10, -1, .25 + .1 * p.z), lambda p: 3.1 if p.y > 14 else 3.7, lambda p, r: 0 if r < .5 else 1 if r < .86 else 2, SM, 3, None, .24, -.06, .52, .36, False))
# a collar of beaten gold with teeth of jade, and what burns under it
CL_ = lambda a, k, y: Vector((math.cos(a) * 4.5 * k, 19.6 + y - .55 * math.sin(a) * k * 2.3, -1.2 - math.sin(a) * 3.8 * k))
for i in range(11): a0, a1 = [math.radians(-4 + 188 * (i + q) / 11) for q in (.04, .96)]; am = (a0 + a1) / 2; o_ = Vector((math.cos(am), .5, -math.sin(am))); s.add('body', _shape([facing([CL_(a0, .86, .5), CL_(a1, .86, .5), CL_(a1, 1.16, -.6), CL_(a0, 1.16, -.6)], o_), facing([CL_(a0, 1.16, -.6), CL_(a1, 1.16, -.6), CL_(am, 1.30, -2.4 - .9 * math.sin(am))], o_)], GOLD if i % 2 else GOLDL)); s.add('body', flint([CL_(am, 1.24, -1.0), CL_(am, 1.38, -3.6 - 1.4 * math.sin(am))], [.62, .05], o_, .22, 2, i, (JADE, JADEL))[0] if i % 2 == 0 else ball(tuple(CL_(am, 1.24, -1.4)), .44, JADEL, None, 1))
s.add('mane', locks([((x * 2.6, 20.6 + 1.0 * (1 - abs(x)), z), (x * .55, 1, .75 + .3 * k), (0, .3, -1), (7.6 - 2.4 * abs(x)) * (1 - .10 * k), 2.6, -.32, (2, 1, 0)[k], .4) for k, z in enumerate((-1.8, -.4, 1.2)) for x in ((-1, -.55, -.12, .3, .75) if k % 2 else (-.8, -.35, .1, .5, 1))], SM))
# smoke instead of legs: it leaves the body, runs along the ground and rises behind it
def trail(sg, P, R_, u0, u1, n, L, seed):
    LM = Limb(P, R_, (1, 0, 0), 1, 10); sh = skin_(LM, 0, 1, 7, SMD, 9); s.add(sg, sh); q = random.Random(seed); A = []
    for i in range(n): u = u0 + (u1 - u0) * i / n; a = i * 2.4 + q.uniform(-.3, .3); t = LM.frame(u)[0]; nr = out_at(LM, u, a); A.append((ring_at(LM, u, a, .9), t + nr * .34, nr, L * q.uniform(.8, 1.2) * (LM.r(u) / R_[0]) ** .5, 1.15 * LM.r(u) ** .7 + .4, .12, (1, 2, 1, 0)[i % 4], .36))
    s.add(sg, locks(A, SM, 60, False)); return LM
trail('smokeA', [(0, 10.6, 1.6), (0, 7.6, 3.4), (0, 6.2, 6.6), (0, 6.6, 9.8)], [2.8, 2.9, 2.6, 2.3], .02, .95, 44, 4.2, 1); trail('smokeB', [(0, 6.6, 9.0), (.8, 7.4, 12.0), (2.4, 10.2, 14.4), (3.4, 13.2, 14.6)], [2.4, 2.2, 1.9, 1.6], .02, .95, 38, 4.0, 2); trail('smokeC', [(3.2, 12.4, 14.7), (3.9, 16.2, 14.0), (2.6, 19.6, 12.2), (-.2, 21.2, 11.6), (-2.2, 19.8, 12.4)], [1.7, 1.6, 1.3, .9, .1], .02, .92, 36, 3.6, 3)
one(s, 'smokeA', flies([(2.2, 9, 5), (-2.4, 7.6, 7), (1.4, 10.4, 7.4), (-1.6, 10.8, 4.6)], .26, FIR), mt='g'); one(s, 'smokeB', flies([(3.2, 9.4, 12), (-1.2, 11, 12.6), (4.4, 12.8, 13.4)], .24, FIRL), mt='g')
# the head: all brow and throat
HM, HA, HS = rot(-4, 0, 0), Vector((0, 20.6, -5.6)), 1.24; H, X = head_of(s, 'head', HM, HA, HS); HJ, XJ = head_of(s, 'jaw', HM, HA, HS)
FC, FCD, BRW = _t('#26203c', '#6c648c'), _t('#161226', '#403a5c'), _t('#38325c', '#8c84b4')
X(carved([row(4.6, (0, .2), (.8, .3), (1.7, .8), (1.9, 1.6), back=3.2), row(3.6, (0, -1.4), (1.2, -1.3), (2.6, -.3), (3.0, 1.4), back=3.6), row(2.9, (0, -2.3), (1.3, -2.5), (3.0, -1.4), (3.4, 1.2), back=3.6), row(2.2, (0, -2.0), (.9, -1.7), (2.5, -.7), (3.3, 1.2), back=3.6), row(1.3, (0, -2.5), (.8, -2.1), (2.4, -1.0), (3.2, 1.2), back=3.4), row(.5, (0, -3.3), (1.2, -3.0), (2.4, -1.7), (3.0, 1.0), back=3.2), row(-.4, (0, -3.7), (1.5, -3.3), (2.5, -1.9), (2.8, .8), back=2.8), row(-.9, (0, -3.3), (1.3, -3.0), (2.2, -1.7), (2.5, .8), back=2.6)], [FC, FCD, BRW], lambda i, j: 2 if i == 1 else 1 if i in (2, 3) and j < 3 else 0, 24))
XJ(carved([row(-4.3, (0, -3.2), (1.3, -2.9), (2.2, -1.5), (2.4, .6), back=1.8), row(-5.2, (0, -3.5), (1.3, -3.1), (2.1, -1.5), (2.2, .6), back=1.6), row(-6.2, (0, -2.8), (.9, -2.5), (1.5, -1.2), (1.6, .4), back=1.2)], [FC, FCD], lambda i, j: 0, 24)); [s.add('jaw', moved(sh, HM, HA, HS)) for q_ in (1, -1) for sh in [tube([(q_ * 2.4, .4, 1.2), (q_ * 2.5, -2.4, .7), (q_ * 2.1, -4.8, -.4)], [.9, .8, .7], FCD, 7, 4)]]
X(ball((0, -1.9, 1.0), (2.2, 2.6, 1.0), INK, None, 2)); XJ(blaze((0, -4.6, -.6), 4.2, 1.7, 9, (FIR, FIRL, FIRD), (0, 0, -.4), 5), mt='g'); XJ(ball((0, -4.35, -1.2), (1.6, .35, 1.5), FIR, None, 1), mt='g')
for x, z, L, r_ in ((.35, -3.3, .7, .24), (1.05, -3.1, .8, .26), (1.75, -2.5, 2.5, .44), (2.15, -1.6, .8, .26)): H(fang((x, -.7, z), (.05, -1, -.10), L, r_, SHELL))
for x, z, L, r_ in ((.4, -3.0, .6, .22), (1.45, -2.6, 2.0, .40), (1.95, -1.6, .7, .24)): HJ(fang((x, -4.5, z), (.04, 1, -.05), L, r_, SHELL))
H(eyeglow((1.55, 2.0, -1.75), rot(0, -24, 0) @ rot(0, 0, 14), .78, .5)); H(tube([(.15, 2.7, -2.6), (1.4, 3.0, -2.7), (2.9, 3.3, -1.4), (3.6, 3.9, .4)], [.42, .62, .55, .1], BRW, 6, 7, .8, (0, 1, 0), 26)); H(plate([(-.32, -.16), (.16, -.28), (.36, .14), (0, .26)], .3, INK, rot(0, -14, 10), (.5, .62, -3.3))); H(disc((3.2, .2, 1.4), (1, 0, -.35), .95, (GOLD, FIR, GOLDL), .3, 10))
s.add('head', moved(plate([(-1.7, .6), (-.9, 0), (0, -.9), (.9, 0), (1.7, .6), (1.0, 1.5), (0, 2.3), (-1.0, 1.5)], .45, GOLD, rot(-14, 0, 0), (0, 3.7, -1.75), .3), HM, HA, HS)); X(plate([(-.5, 0), (0, -.7), (.5, 0), (0, .9)], .5, JADEL, rot(-14, 0, 0), (0, 4.3, -1.95), .4), mt='c')
HL = []
for q_ in (1, -1):
    for i in range(9): a = math.radians(-62 + 172 * i / 8); o_ = Vector((q_ * math.cos(a), math.sin(a), 0)); HL.append((Vector((q_ * math.cos(a) * 2.7, 1.6 + math.sin(a) * 2.9, 1.5)), o_ + Vector((0, .25, .45)), (o_.x * .3, o_.y * .3, -1), 4.0 + 1.6 * max(0, math.sin(a)), 1.9, -.16, (1, 2, 0)[i % 3], .4))
X(locks(HL, SM)); SMF = SM + [P3('#c8500c', '#a4583c', '#b8b4dc')]
XJ(locks([((x, -5.8 + .2 * abs(x), -2.6 + .75 * abs(x)), (x * .28, -1, -.05), (x * .3, 0, -1), 4.6 - 1.0 * abs(x), 1.4, .1, 2 if i % 2 else 3, .4) for i, x in enumerate((-2.0, -1.4, -.7, 0, .7, 1.4, 2.0))], SMF))
# the arms, and the two axes it has instead of hands
def axe(at, m, w, h, th, seed, n=9, arc=68):
    """The head of a stone axe hanging from `at`: h down to its cutting edge, which is an arc w wide."""
    at = Vector(at); q = random.Random(seed); W = lambda x, y, z: at + m @ Vector((x, y, z)); C = []; F = [[], [], [], [], []]
    for i in range(n + 1):
        t = -1 + 2 * i / n; a = math.radians(arc * t); ex, ey = math.sin(a) / math.sin(math.radians(arc)) * w / 2, -h + (1 - math.cos(a)) * h * .62; j = (.10 if i % 2 else -.02) * (0 < i < n) * h * .5; C.append([(t * w * .15, 0, th), (ex * .62, ey * .52 - .1, th * q.uniform(.9, 1.15)), (ex * .90, ey * .86 + j * .3, th * .55), (ex, ey + j, 0)])
    for a, b in zip(C, C[1:]):
        for z in (1, -1):
            for k in range(3): F[2 if k == 2 else q.choice((k, k, 3, 4))].append(facing([W(p[0], p[1], p[2] * z) for p in (a[k], b[k], b[k + 1], a[k + 1])], m @ Vector((0, 0, z))))
    return [_shape(f, c) for f, c in zip(F, (OBS, OBSL, GEDGE, OBSD, OBS)) if f]
SH, EL, FI = Vector((5.4, 19.4, -1.0)), Vector((11.6, 14.0, 1.8)), Vector((11.0, 8.8, -3.0))
UA = blob([ball(tuple(SH + Vector((.6, 0, 0))), (2.9, 3.0, 2.8), SMS), tube([SH, SH.lerp(EL, .5) + Vector((.5, .4, .3)), EL], [2.6, 2.1, 1.7], SMS, 10, 5)], .36, 260, 2); s.add2('leg', UA); s.add2('leg', pelt(UA, 74, 1.0, lambda p: (.5, -1, .3), lambda p: 2.8, lambda p, r: 0 if r < .4 else 1 if r < .8 else 2, SM, 7, lambda p, nr: nr.x > -.7, .26, -.06, .5, .36, False))
FA = Limb([EL, EL.lerp(FI, .5) + Vector((.5, .1, .5)), FI], [1.9, 2.0, 1.5], V3, 1, 10); fa = skin_(FA, 0, 1, 6, SMS, 10); s.add2('shin', fa); s.add2('shin', locks([(ring_at(FA, .05 + .055 * i, i * 2.4, .95), FA.frame(.1)[0] + out_at(FA, .1, i * 2.4) * .4 + Vector((0, 0, .2)), out_at(FA, .1, i * 2.4), 2.5, 1.35, .06, (1, 2, 0)[i % 3], .4) for i in range(9)], SM, 60, False)); s.add2('shin', locks([(EL + Vector((dx, .2, .8)), (dx * .3, .35, 1), (0, 1, -.3), 3.6, 1.4, -.1, i % 3, .4) for i, dx in enumerate((-.8, 0, .8))], SM))
two(s, 'shin', band(FA, .62, .12, 1.10, GOLD, 10), band(FA, .80, .07, 1.12, JADE, 10), band(FA, .93, .12, 1.14, GOLD, 10), studs(FA, [.62], 8, .26, GOLDL, 1.2))
AM = rot(0, 38, 0) @ rot(4, 0, 0); AT = Vector((11.0, 8.9, -3.4)); [s.add2('shin', x) for x in axe(AT, AM, 13.0, 8.8, 1.0, 4)]; s.add2('shin', box(tuple(AT + Vector((0, .2, 0))), (4.4, 1.5, 2.7), GOLDD, AM, .25)); [s.add2('shin', tube([AT + AM @ Vector((x - .8 * q_, .95, -1.36)), AT + AM @ Vector((x, -.4, -1.44)), AT + AM @ Vector((x + .8 * q_, -2.0, -1.2))], [.2, .24, .2], BRKL, 4, 3)) for x in (-1.1, .1, 1.1) for q_ in (1, -1)]
for x, y, r_ in ((0, -4.6, .95), (-2.3, -4.3, .55), (2.3, -4.3, .55)): two(s, 'shin', disc(AT + AM @ Vector((x, y, -1.02)), AM @ Vector((0, .06, -1)), r_, (GOLD, JADE, GOLDL), .22, 10))
out['Smokehowl'] = s

# ------------------------------------------------------------------ Hollow King: a mask as large as a house, waiting for a king for a thousand years. Then the roots behind it got up
k = Asset('HollowKing').seg('body', (0, 17, 3)).seg('head', (0, 18, 1.5), 'body').seg('jaw', (0, 14.4, 1.0), 'head').seg2('ear', (9.0, 19.4, 0), 'head').seg('crown', (0, 28.6, -.6), 'head')
RL = [('A', 24, (8.0, 22, .5), (14.0, 30.5, -4.5), (18.4, 15, -8.5), (15.8, 0, -11.5)), ('B', 20, (8.4, 19, 3), (16.5, 27.0, 2.5), (21.6, 12.5, 2.0), (19.8, 0, .5)), ('C', 19, (6.8, 19, 6), (12.6, 28.0, 10.4), (16.6, 13, 15), (14.4, 0, 16.5))]
for n_, _, h_, *_r in RL: k.seg2('leg' + n_, h_)
ORC, ORCL = '#d82c98', '#f878c4'; PK, PKD, PKL = _t('#a82c84', '#f48cd0'), _t('#6c1458', '#c04c9c'), _t('#d868b4', '#ffd0ec')
KM = lambda q: (q[0], q[1] + 19.6, q[2] - 1.0)
KR = [row(9.4, (0, -3.4), (2.6, -3.3), (5.4, -2.2), (7.7, .8), back=1.8), row(6.4, (0, -4.6), (2.8, -4.9), (6.0, -3.5), (8.7, .5), back=1.8), row(4.9, (0, -4.9), (2.6, -6.3), (6.5, -4.7), (9.1, .3), back=1.8), row(3.9, (0, -4.5), (1.7, -3.3), (6.3, -2.5), (8.9, .5), back=1.8), row(.7, (0, -6.6), (1.7, -4.0), (6.1, -3.0), (8.8, .4), back=1.8), row(-.4, (0, -7.6), (2.3, -5.2), (6.1, -4.7), (8.6, .2), back=1.8), row(-2.9, (0, -8.4), (2.9, -5.6), (5.6, -4.6), (8.2, .2), back=1.8), row(-3.9, (0, -5.4), (2.6, -5.2), (5.4, -4.2), (7.8, .2), back=1.8), row(-4.9, (0, -6.3), (2.9, -5.5), (5.2, -4.0), (7.4, .2), back=1.8), row(-5.5, (0, -5.4), (2.8, -4.8), (5.0, -3.6), (7.2, .2), back=1.8)]
KJ = [row(-7.4, (0, -5.0), (2.7, -4.4), (4.9, -3.3), (6.9, .2), back=1.8), row(-8.0, (0, -6.0), (2.7, -5.2), (4.8, -3.7), (6.7, .2), back=1.8), row(-9.0, (0, -5.2), (2.5, -4.7), (4.5, -3.4), (6.3, .3), back=1.8), row(-11.6, (0, -5.2), (2.0, -4.6), (3.6, -3.2), (5.0, .6), back=1.8), row(-12.6, (0, -3.6), (1.6, -3.2), (2.9, -2.0), (4.0, .8), back=1.8)]
up_ = lambda R_: [[KM(p) for p in r] for r in R_]
k.add('head', carved(up_(KR), [GOLD, INK, GOLDL, GOLDD], lambda i, j: 1 if i in (3,) and j in (1,) else 2 if i == 2 or (i in (4, 5) and j == 0) or i == 8 else 3 if j >= 3 or i == 6 else 0, 24)); k.add('jaw', carved(up_(KJ), [GOLD, GOLDL, GOLDD], lambda i, j: 2 if j >= 3 else 1 if i in (0, 1) else 0, 24))
# its skin of jade: forehead, cheeks, chin
half = lambda R_, rs, js: [[KM(R_[i][j]) for j in js] for i in rs]
for q_ in (1, -1):
    fl_ = lambda sh, q_=q_: sh if q_ > 0 else mirror(sh)
    for sh in mosaic(half(KR, (0, 1), (0, 1, 2, 3)), (0, 26, 6), 4, 9, seed=3 + q_, lift=.12) + mosaic(half(KR, (5, 6, 7), (1, 2, 3)), (0, 17, 6), 4, 7, seed=5 + q_, lift=.12) + mosaic(half(KR, (3, 4, 5), (2, 3)), (0, 21, 6), 5, 3, seed=9 + q_, lift=.12): k.add('head', fl_(sh))
    for sh in mosaic(half(KJ, (2, 3), (0, 1, 2, 3)), (0, 9, 6), 4, 7, seed=7 + q_, lift=.12): k.add('jaw', fl_(sh))
# brows of black glass, a nose of gold with a bar of jade, teeth of shell
both2(k, 'head', armor([[KM((1.0, 5.9, -5.8)), KM((4.2, 6.9, -5.9)), KM((8.3, 7.6, -2.8))], [KM((.8, 4.8, -6.6)), KM((4.2, 5.4, -6.7)), KM((9.0, 6.0, -2.6))], [KM((1.0, 4.0, -5.9)), KM((4.2, 4.4, -6.0)), KM((8.8, 5.0, -2.4))]], KM((3, 5, 0)), OBS, OBSL, .5, 3, 5, .3, None), 'c')
k.add('head', tube([KM((-3.3, -3.6, -7.3)), KM((0, -3.8, -8.0)), KM((3.3, -3.6, -7.3))], [.62, .68, .62], JADEL, 8, 6)); [k.add('head', ball(KM((q_ * 3.5, -3.6, -7.3)), .85, GOLDL, None, 1)) for q_ in (1, -1)]; both2(k, 'head', ball(KM((1.35, -2.9, -6.9)), (1.25, .85, 1.1), GOLDL, None, 1))
k.add('head', box(KM((0, -5.6, -2.2)), (8.2, 1.8, 3.0), INK)); k.add('jaw', box(KM((0, -7.6, -2.2)), (7.8, 1.4, 2.8), INK))
for i, x in enumerate((.72, 2.1, 3.4, 4.5)): z = -4.7 + .13 * x * x * .55; both2(k, 'head', box(KM((x, -5.95, z)), (1.24, 1.5 if i != 2 else 2.2, .8), SHELL, rot(0, -9 * x, 0), .12, 1.12)); both2(k, 'jaw', box(KM((x * .96, -7.0, z + .3)), (1.2, 1.1, .8), SHELL, rot(0, -9 * x, 0), .12, .92))
# one eye is a light, in the other one something has begun to bloom
m = rot(0, -14, 0) @ rot(0, 0, 9); one(k, 'head', eyeglow(KM((4.0, 2.2, -3.1)), m, 2.1, 1.15, ORC, ORCL)); m2 = rot(0, 14, 0) @ rot(0, 0, -9); one(k, 'head', eyeglow(KM((-4.0, 2.2, -3.1)), m2, 2.1, 1.15, '#5c1444', '#8c2068', flip=-1))
def bloom(at, d, r, seed=0, kinds=(PK, PKL), heart=GOLDL, n=6):
    at, m = Vector(at), turn_to(d); o = []
    for ring_, (n_, r_, h_, c) in enumerate(((n, 1.0, .30, kinds[0]), (n - 1, .62, .55, kinds[1]))):
        F = []
        for i in range(n_): a = (i + .5 * ring_ + seed * .37) / n_ * math.tau; w = math.pi / n_ * .95; W = lambda x, q_, y: at + m @ Vector((math.cos(a + x) * q_ * r * r_, y * r, math.sin(a + x) * q_ * r * r_)); up = m @ UP; Q = [W(0, .08, 0), W(-w, .62, h_ * .7), W(0, 1.0, h_ * .8), W(w, .62, h_ * .7)]; F += [facing([Q[0], Q[1], Q[2]], up), facing([Q[0], Q[2], Q[3]], up), facing([v_ - up * .05 for v_ in (Q[0], Q[1], Q[2])], -up), facing([v_ - up * .05 for v_ in (Q[0], Q[2], Q[3])], -up)]
        o.append(_shape(F, c))
    return o + [lathe([(.02, .5 * r), (.18 * r, .34 * r), (.12 * r, .1 * r)], heart, 6, tuple(at), m, 60)]
one(k, 'head', bloom(KM((-4.0, 2.3, -4.0)), (-.25, .12, -1), 3.0, 1), bloom(KM((-6.6, .2, -4.0)), (-.6, .1, -1), 1.7, 2), bloom(KM((-2.4, 4.6, -6.6)), (.1, .5, -1), 1.5, 3))
# crown: a broken flight of steps
for x, h_, br in ((-6.2, 3.0, 0), (-3.2, 5.0, 0), (0, 7.4, 0), (3.2, 5.0, 0), (6.2, 2.4, 1)):
    z = -2.7 + .075 * x * x; R_ = rot(-6, -5 * x, 0); k.add('crown', box(KM((x, 9.7 + h_ / 2, z)), (3.1, h_, 1.7), GOLD, R_, .2)); [k.add('crown', box(KM((x, 9.4 + h_ + .45, z)), (3.7, .9, 2.2), GOLDL, R_, .15))]; k.add('crown', box(KM((x, 9.7 + h_ * .5, z - .75)), (1.7, max(1.2, h_ - 1.6), .6), JADEL if x == 0 else TILES[1], R_, .12)) if h_ > 2.5 else None
k.add('crown', armor([[KM((-8.6, 9.0, .4)), KM((-4.6, 9.6, -3.3)), KM((0, 9.8, -4.2)), KM((4.6, 9.6, -3.3)), KM((8.6, 9.0, .4))], [KM((-8.8, 11.0, .4)), KM((-4.8, 11.6, -3.5)), KM((0, 11.8, -4.4)), KM((4.8, 11.6, -3.5)), KM((8.8, 11.0, .4))]], KM((0, 9, 4)), GOLD, GOLDL, .4, 1, 8, .3, GOLDD))
one(k, 'crown', disc(KM((0, 10.8, -4.5)), (0, .1, -1), 1.5, (GOLDL, PK, GOLDL), .4, 12)); one(k, 'crown', disc(KM((4.7, 10.6, -3.7)), (.42, .1, -1), .95), disc(KM((-4.7, 10.6, -3.7)), (-.42, .1, -1), .95))
two(k, 'ear', disc((9.0, 18.6, -1.2), (.55, 0, -1), 3.1, (GOLD, JADE, GOLDL), .8, 14)); two(k, 'ear', [flint([(9.2, 15.6, -1.6), (9.3, 13.0, -1.7), (9.3, 10.6, -1.5)], [.5, 1.15, .06], (.4, 0, -1), .3, 3, 2, (JADE, JADEL)), ball((9.2, 15.3, -1.6), .6, GOLDL, None, 1)])
# behind the face: nobody. Roots, wound round each other, and what lives between them
k.add('body', blob([ball((0, 18.4, 5.4), (7.6, 8.8, 5.0), BRKD), ball((0, 21.5, 9.0), (5.6, 6.2, 4.6), BRKD)], .7, 260, 3))
rn = random.Random(3)
for i in range(11):
    a = i / 11 * math.tau; c_, s_ = math.cos(a), math.sin(a); P = [(c_ * 8.2, 18.6 + s_ * 10.0, 1.4), (c_ * 9.3 + .8 * s_, 18.8 + s_ * 10.4, 4.6), (math.cos(a + .35) * 6.8, 20 + math.sin(a + .35) * 8.2, 9.8), (math.cos(a + .9) * 2.2, 21.5 + math.sin(a + .9) * 2.4, 13.6)]; k.add('body', gnarl(P, [1.0, 1.35, 1.1, .4], (BRK, BRKL, BRKD)[i % 3], 7, 9, .13, 2.4)); one(k, 'body', cracks(P, [1.0, 1.35, 1.1, .4], 2, i + 3, ORC, .3), mt='g')
for n_, rr, h_, kn, mid, ft in RL:
    h_, kn, mid, ft = [Vector(v_) for v_ in (h_, kn, mid, ft)]; P = [h_ - Vector((3.0, 1, 0)), h_.lerp(kn, .55) + Vector((-.6, 1.6, 0)), kn, mid, ft]; two(k, 'leg' + n_, gnarl(P, [1.7, 1.8, 1.5, 1.05, .42], BRK, 8, 15, .13, 2.6)); two(k, 'leg' + n_, cracks(P, [1.7, 1.8, 1.5, 1.05, .42], 7, ord(n_), ORC, .24), mt='g')
    P2 = [h_ - Vector((2.4, 2.4, -.6)), h_.lerp(kn, .5) + Vector((.4, -1.2, 1.2)), kn + Vector((.9, -.2, .8)), mid + Vector((-1.0, .5, .9)), ft + Vector((-1.6, 0, 1.4))]; two(k, 'leg' + n_, gnarl(P2, [.8, 1.0, 1.0, .8, .14], BRKL, 6, 13, .12, -2.0)); two(k, 'leg' + n_, moss(kn + Vector((-.2, 1.2, 0)), (.1, 1, -.1), 2.1, .5, 4, MOSS, 9, .8))
    for dx, dz in ((1.5, -1.9), (2.4, .3), (-1.2, -2.0)): two(k, 'leg' + n_, tube([ft + Vector((0, 2.6, 0)), ft + Vector((dx * .7, 1.1, dz * .7)), ft + Vector((dx * 1.5, .12, dz * 1.5))], [.62, .5, .05], BRKD, 5, 4))
    two(k, 'leg' + n_, [frond(kn + Vector((-.4, 1.2, 0)), d_, 5.4, 2.0, .5, 6, c_) for d_, c_ in (((.7, .8, -.6), LEAF), ((-.5, 1, .5), LEAFL), ((.4, .7, .9), LEAF))])
one(k, 'body', moss((0, 27.4, 7.6), (0, 1, .25), 5.0, .45, 2, MOSS, 26, 1.0), bloom((2.6, 28.6, 9.6), (.4, 1, .7), 2.2, 4), bloom((-2.2, 27.4, 11.8), (-.2, .7, 1), 1.8, 5), bloom((0, 24.0, 14.0), (.1, .2, 1), 2.6, 6), bloom((-5.4, 20.6, 12.0), (-.5, .1, 1), 2.4, 8), bloom((5.0, 17.4, 11.6), (.5, 0, 1), 2.8, 9), bloom((.6, 15.0, 12.4), (0, -.1, 1), 2.0, 10), [frond((q_ * 2.0, 28.4, 7.6), (q_ * .8, 1, z_), 7.0, 1.6, .6, 7, c_) for q_, z_, c_ in ((1, .2, LEAFL), (-1, .5, LEAF), (.4, 1.0, LEAF), (-.5, -.3, LEAFL))])
# one root has taken hold of the crown
k.add('head', gnarl([(-9.4, 9.5, 2.4), (-10.6, 16, -.4), (-8.6, 23.0, -4.6), (-7.0, 28.6, -4.4), (-3.4, 32.4, -4.0), (-1.4, 35.4, -1.6)], [1.3, 1.2, 1.0, .95, .75, .1], BRKL, 7, 15, .13, 2.6)); one(k, 'head', vine([(-8.9, 22.4, -5.4), (-7.0, 27.9, -5.6), (-3.6, 32.0, -5.0)], .14, 9, 1.7, (LEAF, LEAFL, LEAFD), 2), bloom((-7.7, 25.6, -5.6), (-.4, .3, -1), 1.5, 7)); one(k, 'body', flies([(4, 30, 4), (-5, 31, 6), (7, 26, 9), (-8, 25, 10), (3, 24, 14), (-3, 30.5, 11)], .32, ORCL), mt='g')
out['HollowKing'] = k

# ------------------------------------------------------------------ Razorveil: a butterfly whose wings are knives. In the glass lies the last evening light, and it cuts too
z = Asset('Razorveil').seg('body', (0, 20, 0)).seg('head', (0, 24.2, -1.6), 'body').seg2('ant', (.8, 26.4, -2.4), 'head').seg('abA', (0, 17.6, .6), 'body').seg('abB', (0, 11.6, 1.4), 'abA').seg2('wingU', (1.6, 22.0, 1.0), 'body').seg2('wingD', (1.5, 19.0, 1.1), 'body').seg2('arm', (1.6, 20.6, -1.6), 'body')
EVE = lambda at, d, L: rainbow(at, d, L); EDG = _t('#c87828', '#ffd890'); AMB, AMBL = '#dc7008', '#f8b838'
def knife(sg, p, ang, L, w, seed, sweep_=.16, spot=0.0, z0=0.0):
    p = Vector(p); a = math.radians(ang); d = Vector((math.cos(a), math.sin(a), sweep_)).normalized(); s_ = Vector((-math.sin(a), math.cos(a), 0)); P = [p + d * 1.2 + Vector((0, 0, z0)), p + d * L * .36 + s_ * .4 + Vector((0, 0, z0)), p + d * L * .62 + s_ * .3 + Vector((0, 0, z0)), p + d * L * .82 + Vector((0, 0, z0)), p + d * L * 1.08 + Vector((0, 0, z0)) - s_ * .7]
    two(z, sg, flint(P, [.55, w * .92, w * .98, w * .62, .05], (0, 0, -1), .62, 10, seed, (EVE(p, d, L), EDG), .22, .17), mt='c'); two(z, sg, [lathe([(.02, 0), (.74, 0), (.9, .5), (.74, 1.5), (.5, 1.9), (.02, 1.9)], GOLD, 7, tuple(p + Vector((0, 0, z0)) + d * .3), turn_to(d), 25)])
    if spot:
        c = p + d * L * .60 + Vector((0, 0, z0 - .66)); A_ = lambda r0, dz, n=8: [c + (d * math.cos(i / n * math.tau) * 1.7 + s_ * math.sin(i / n * math.tau)) * r0 * spot + Vector((0, 0, dz)) for i in range(n)]
        for r0, dz, c_, mt in ((1.35, -.02, GOLDL, 'm'), (1.08, -.10, INK, 'm'), (.78, -.18, AMB, 'g'), (.40, -.26, AMBL, 'g')): two(z, sg, [_shape([facing(A_(r0, dz), (0, 0, -1)), facing([v_ + Vector((0, 0, 1.36 - 2 * dz)) for v_ in A_(r0, dz)], (0, 0, 1))], c_)], mt=mt)
for i, (an, L, w, sp) in enumerate(((80, 15.5, 2.3, 0), (62, 19.0, 2.8, 0), (44, 20.5, 3.1, .95), (26, 18.5, 2.9, 0), (9, 15.0, 2.5, 0))): knife('wingU', (1.8, 22.2, 1.2), an, L, w, i + 1, .20, sp, .34 * (i % 2))
for i, (an, L, w, sp) in enumerate(((-12, 13.0, 2.5, 0), (-31, 14.5, 2.8, .8), (-50, 14.0, 2.6, 0), (-69, 16.5, 2.0, 0))): knife('wingD', (1.6, 18.8, 1.4), an, L, w, i + 11, .22, sp, .34 * (i % 2) + .5)
# its body: glass, gold, and a collar of warm fur
RUF = [P3('#5c2808', '#c0741c', '#fcd478'), P3('#7c3c0c', '#dc9430', '#ffe8a8'), P3('#2c1440', '#6c3490', '#c07cd8')]
z.add('body', knapped(blob([ball((0, 21.4, 0), (2.3, 2.6, 2.1), OBS), ball((0, 18.6, .3), (1.8, 2.0, 1.7), OBS)], .3, 200, 2)), 'c')
z.add('body', locks([(Vector((math.cos(a) * 1.5, 23.4 - .5 * j, -math.sin(a) * 1.4 - .2)), (math.cos(a), -.35 - .25 * j, -math.sin(a) * .9), (math.cos(a) * .3, 1, -math.sin(a) * .3), 3.0 + .5 * j, 1.5, -.2, (1, 0, 2)[j], .42) for j in range(3) for i in range(13) for a in ((i + .5 * j) / 13 * math.tau,)], RUF))
AB_ = Limb([(0, 18.4, .5), (0, 14.4, .9), (0, 10.2, 1.8), (0, 6.2, 1.6), (0, 3.0, -.8)], [1.9, 1.95, 1.6, 1.05, .3], (1, 0, 0), 1, 10)
for sg, u0, u1, c_ in (('abA', 0, .5, 4), ('abB', .44, 1, 4)):
    z.add(sg, knapped(skin_(AB_, u0, u1, 5, OBS, 9)), 'c')
    for i in range(c_): u = u0 + .03 + (u1 - u0) * i / c_; one(z, sg, plate_(AB_, u, u + .125, 178, 1.02, .22, OBS, (GOLD, GOLDL)[i % 2], 10, .3)); one(z, sg, organs([(ring_at(AB_, u + .06, math.radians(180), 1.12), out_at(AB_, u + .06, math.radians(180)), .5 * (1.2 - .8 * u), 1.3, AB_.frame(u)[0])], AMB))
[z.add('abB', x, 'c') for x in flint([(0, 4.4, .4), (0, 2.0, -1.2), (0, .4, -4.2)], [.5, .95, .04], (1, 0, 0), .4, 5, 9, (OBSL, EDG))]
HM, HA, HS = rot(-6, 0, 0), Vector((0, 25.0, -2.2)), 1.0; H, X = head_of(z, 'head', HM, HA, HS)
X(carved([row(2.0, (0, -.6), (.8, -.4), (1.2, .4), back=1.4), row(1.0, (0, -1.6), (1.1, -1.3), (1.9, .2), back=1.8), row(-.2, (0, -1.9), (1.0, -1.7), (1.8, .1), back=1.8), row(-1.4, (0, -1.8), (.6, -1.6), (1.1, -.2), back=1.2), row(-2.6, (0, -1.7), (.22, -1.6), (.4, -1.0), back=-.2)], [OBSL, OBSD], lambda i, j: 0, 18), mt='c')
m = rot(0, -48, 0) @ rot(0, 0, 30); H(plate([(-1.35, -.9), (0, -1.35), (1.25, -.5), (1.6, .8), (.4, 1.2), (-1.0, .5)], .7, GOLDD, m, (1.35, .5, -.9), .3)); H(plate([(-1.05, -.65), (0, -1.0), (.95, -.35), (1.25, .55), (.3, .85), (-.75, .35)], .8, AMB, m, (1.42, .5, -1.05), .45), plate([(-.45, -.3), (0, -.45), (.5, 0), (.4, .32), (-.3, .15)], .8, AMBL, m, (1.6, .5, -1.25), .4), mt='g'); X(plate([(-.75, 0), (0, -1.0), (.75, 0), (0, 1.9)], .5, GOLDL, rot(-24, 0, 0), (0, 1.9, -1.0), .4)); H([(x, 'c') for x in flint([(.5, -1.6, -1.6), (.9, -2.9, -2.3), (.4, -4.2, -2.4)], [.2, .34, .02], (1, 0, -.6), .15, 3, 5, (OBSL, EDG))])
AN = Limb([(.8, 26.6, -2.9), (2.6, 30.2, -4.4), (6.0, 33.0, -4.6), (9.4, 33.4, -3.4)], [.26, .24, .2, .08], V3, 1, 6); two(z, 'ant', tube([AN.pos(u) for u in (0, .33, .66, 1)], [.26, .24, .2, .06], GOLD, 5, 9)); two(z, 'ant', locks([(AN.pos(u), out_at(AN, u, math.radians(s_)) + AN.frame(u)[0] * .7, (0, 0, -1), 2.6 * math.sin(math.pi * (.16 + .8 * u)), .5, 0, i % 2, .3) for i in range(11) for u in (.12 + .078 * i,) for s_ in (0, 180)], RUF))
for (sx, y0, ex, ey, ez, hx, hy, hz, sd) in ((1.5, 20.6, 4.6, 17.4, -4.4, 3.2, 12.6, -6.8, 1), (1.3, 18.6, 3.9, 14.2, -3.0, 2.2, 9.6, -4.6, 2)):
    two(z, 'arm', tube([(sx, y0, -1.2), (ex, ey, ez)], [.55, .42], OBSD, 6, 2)); two(z, 'arm', ball((ex, ey, ez), .62, GOLDL, None, 1)); two(z, 'arm', flint([(ex, ey, ez), ((ex + hx) / 2 + .7, (ey + hy) / 2, (ez + hz) / 2 - .5), (hx, hy, hz)], [.4, .95, .04], (1, 0, .3), .34, 5, sd, (OBSL, EDG)), mt='c')
out['Razorveil'] = z

SIZES = dict(Smokehowl=26, HollowKing=30, Razorveil=34)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
