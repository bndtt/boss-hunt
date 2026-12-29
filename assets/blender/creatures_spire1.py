"""Nightspire, the first three.   sh tools/blender.sh creatures_spire1.py [-- look back Umbra | -- try Umbra [views]]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from spire_kit import *
from spire_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Stonewrath: it sat on the same ledge for six hundred years and was angry the whole time. Half of it has got out so far
g = Asset('Stonewrath').seg('body', (0, 5.6, 3)).seg('chest', (0, 8.6, .6), 'body').seg('head', (0, 11.6, -3.6), 'chest').seg('jaw', (0, 10.8, -5.0), 'head').seg2('arm', (3.6, 10.6, -1.4), 'chest').seg2('fore', (6.3, 7.0, -.4), 'arm').seg2('wing', (1.7, 11.4, 1.8), 'chest').seg2('wingB', (8.6, 20.4, 3.0), 'wing').seg2('leg', (2.4, 5.8, 3.2)).seg('tail', (0, 5.2, 5.6), 'body').seg('shards', (-4, 10, -1), 'chest')
FL, FLD, FLL = _t('#34184c', '#9054ac'), _t('#1e0e30', '#583070'), _t('#54307c', '#c084d4'); AMB, AMBL = '#d86404', '#f8a428'; HORN = _t('#2a2434', '#b0a08c')
STN = (ASH, ASHD, ASH, ASHL)
def coat(sg, sh, n, gap, lift, seed, keep, **k): one(g, sg, crust(sh, n, gap, lift, STN, seed, keep, k.pop('crack', .14), AMB, sink=.16, **k))
BD = blob([ball((0, 5.6, 3.6), (3.2, 3.0, 3.0), FL), ball((0, 7.4, 1.4), (2.7, 2.7, 2.6), FL)], .34, 300, 3); g.add('body', BD); coat('body', BD, 26, 1.7, .34, 3, lambda p, n: p.x < .3)
CH = blob([ball((0, 9.6, -.6), (3.5, 3.0, 2.9), FL), ball((1.7, 9.7, -2.6), (1.9, 1.7, 1.3), FL), ball((-1.7, 9.7, -2.6), (1.9, 1.7, 1.3), FL), ball((3.4, 10.9, -.9), (1.9, 1.7, 1.9), FL), ball((-3.4, 10.9, -.9), (1.9, 1.7, 1.9), FL), ball((0, 11.4, -2.2), (1.9, 1.8, 2.2), FL)], .34, 640, 3); g.add('chest', CH); coat('chest', CH, 44, 1.6, .36, 5, lambda p, n: p.x < .5 or (p.x > 3 and p.y > 11.4 and n.y > .3))
g.add('chest', veins(CH, 7, 4, .8, .13, AMB, 4, lambda p, n: p.x > 1.0 and n.z < .2, .07), 'g')
for i, z in enumerate((-1.6, .2, 2.0)): one(g, 'chest', [(spike((0, 12.4 - .7 * i, z + .9), (0, 1, .7), 2.3 - .2 * i, .7, HORN, 5), 'm')])
# the head: a brow like a cornice, a broad nose, the lower fangs outside
HM, HA, HS = rot(-10, 0, 0), Vector((0, 12.3, -5.0)), 1.12; H, X = head_of(g, 'head', HM, HA, HS); J, JX = head_of(g, 'jaw', HM @ rot(-9, 0, 0), HA + Vector((0, -.1, 0)), HS)
HDS = carved([row(2.3, (0, -.7), (.9, -.6), (1.5, .1), (1.6, .9)), row(1.5, (0, -1.9), (1.1, -2.0), (2.1, -1.0), (2.3, .7)), row(.95, (0, -2.3), (1.2, -2.8), (2.6, -1.7), (2.6, .6)), row(.45, (0, -2.4), (.75, -1.9), (2.2, -1.2), (2.5, .6)), row(-.25, (0, -3.2), (.95, -2.5), (2.4, -1.7), (2.5, .5)), row(-.8, (0, -3.9), (1.25, -3.3), (2.3, -1.8), (2.3, .4)), row(-1.35, (0, -3.7), (1.35, -3.2), (2.0, -1.7), (2.1, .3))], [FL, FLD, FLL], lambda i, j: 1 if i == 3 and j < 3 else 2 if i in (1, 4) and j < 2 else 0, 24)
X(HDS); X(*[[(s, m)] for s, m in crust(HDS, 26, .9, .2, STN, 8, lambda p, n: p.x < .1 and not (.3 < p.y < 1.0 and p.x < -.6 and p.z < -1), .08, AMB, sink=.1)])
H(plate([(-.2, 0), (.25, -.2), (.4, .15), (.1, .3)], .3, INK, rot(-16, -14, 0), (.55, -.62, -3.6))); X(box((0, -1.5, -1.4), (3.2, .5, 2.8), INK))
for q in (1, -1): X(eye_((q * 1.42, .62, -2.05), rot(0, -24 * q, 0) @ rot(0, 0, 24 * q) @ (I3 if q > 0 else Matrix.Diagonal((-1, 1, 1))), .74, .5, AMB if q > 0 else '#3c1c10', AMBL if q > 0 else None))
for q, c in ((1, FLL), (-1, ASHL)): X([((lambda b: b if q > 0 else mirror(b))(tube([(.1, .95, -2.75), (1.15, 1.0, -3.15), (2.3, 1.7, -2.3), (3.2, 2.9, -.7)], [.34, .66, .6, .05], c, 6, 7, .85, UP, 26)), 'm')])
HN = Limb([(1.2, 2.0, -.6), (2.5, 3.5, -.2), (4.1, 4.1, 1.0), (5.2, 5.6, 1.6), (4.8, 7.3, 1.0)], [.8, .78, .62, .4, .04], V3, 1, 7); X([(skin(HN, 0, 1, 12, HORN, 7, 30), 'm'), (mirror(skin(HN, 0, .74, 9, ASH, 7, 24)), 'm')]); H(*[ring(HN.r(u) * 1.08, .1, ASHD, tuple(HN.pos(u)), turn_to(HN.frame(u)[0]), 8, 4) for u in (.1, .2, .3, .4, .5)])
H([(sh, mt) for sh, mt in fin([(2.2, .4, .2), (2.1, .0, .3), (2.0, -.5, .4)], [(5.6, 2.2, 1.6), (4.8, .5, 1.5), (3.7, -.9, 1.2)], (MB('#241034', '#8c4c84', '#c07cac'), MB('#1e0e30', '#583070', '#8054a0')), FLD, .13, .25, side=(0, 0, -1))])
JX(carved([row(-1.6, (0, -3.7), (1.2, -3.3), (1.9, -1.7), (2.0, .2)), row(-2.3, (0, -4.1), (1.2, -3.6), (1.9, -1.7), (1.9, .1)), row(-3.0, (0, -3.5), (.9, -3.1), (1.4, -1.4), (1.5, .1))], [FL, FLL, FLD], lambda i, j: 1 if i == 1 and j < 2 else 0, 24)); JX([(ball((0, -1.6, -1.9), (1.3, .3, 1.2), AMB, None, 1), 'g')])
for x, z, L, r_ in ((.35, -3.75, .7, .2), (1.15, -3.45, 2.1, .36), (1.65, -2.6, .8, .24)): J(claw((x, -1.75, z), (.12, 1, -.12), L, r_, IVK, 0, 6))
for x, z, L in ((.4, -3.6, .7), (.95, -3.35, 1.1), (1.6, -2.4, .7)): H(claw((x, -1.25, z), (0, -1, -.05), L, .24, IVK, 0, 6))
# arms that have pulled themselves out of the wall
def hand(sg, c, k, col, cl):
    g.add2(sg, blob([ball((c[0], .95 * k, c[2]), (1.45 * k, .95 * k, 1.35 * k), col)] + [ball((c[0] + dx * k, .7 * k, c[2] - 1.3 * k + .14 * dx * dx), (.55 * k, .62 * k, .95 * k), col) for dx in (-1.1, -.05, 1.0)], .26, 170, 2)); [g.add2(sg, claw((c[0] + dx * k, .78 * k, c[2] - 2.0 * k + .14 * dx * dx), (dx * .16, 0, -1), 1.9 * k, .36 * k, cl, .42)) for dx in (-1.1, -.05, 1.0)]
AR = blob([ball((4.0, 10.4, -1.2), (1.7, 1.8, 1.7), FL), tube([(3.8, 10.6, -1.3), (5.4, 8.8, -.6), (6.3, 7.0, -.4)], [1.5, 1.35, 1.0], FL, 9, 5)], .3, 220, 2); FA_ = tube([(6.3, 7.2, -.3), (6.2, 5.0, -2.0), (5.5, 1.6, -4.4)], [1.05, 1.45, .95], FL, 9, 6)
g.add2('arm', AR); g.add2('fore', FA_); g.add2('fore', spike((6.5, 6.8, .3), (.2, .4, 1), 2.0, .6, HORN, 5)); hand('fore', (5.3, 0, -5.0), 1.12, FL, HORN)
coat('armL', mirror(AR), 16, 1.2, .36, 6, lambda p, n: True); coat('foreL', mirror(FA_), 18, 1.2, .34, 7, lambda p, n: p.y > 1.6); coat('foreR', FA_, 14, 1.2, .3, 9, lambda p, n: p.y > 4.2 and n.x > .1); g.add('foreR', veins(FA_, 3, 4, .8, .13, AMB, 2, None, .07), 'g')
LG = blob([ball((3.0, 5.0, 2.6), (1.9, 3.1, 2.9), FL, rot(24, 0, 0)), tube([(3.4, 5.4, .4), (3.7, 3.6, 3.4), (3.7, 1.5, 3.4)], [1.4, 1.2, .95], FL, 8, 5)], .32, 260, 2); g.add2('leg', LG); hand('leg', (3.8, 0, 1.9), 1.15, FL, HORN); coat('legL', mirror(LG), 18, 1.4, .34, 11, lambda p, n: p.y > 1.4)
# the living wing and the one that is still architecture
WR, SH, EL = Vector((8.6, 20.4, 3.0)), Vector((1.7, 11.4, 1.8)), Vector((5.8, 14.8, 3.4))
def wing(stone):
    c = (MB('#5a667e', '#98a4b6', '#c8d0da', .2), MB('#465068', '#78849a', '#a0acbe', .2)) if stone else (MB('#4c1c5c', '#b04c94', '#f0a0a8'), MB('#2c1440', '#6c3484', '#9c5cb0')); ry, th, rr = (ASHL, .3, .42) if stone else (FLD, .06, .24); o = [[], []]
    B0 = [WR + Vector((-.05, -.1, 0)), WR.lerp(EL, .5), EL, EL.lerp(SH, .6)]; T0 = [(10.4, 8.0, 5.6), (7.6, 6.8, 5.4), (5.0, 6.9, 5.0), (2.4, 7.8, 3.8)]; T1 = [(20.0, 26.0, 1.4), (20.4, 18.0, 3.4), (16.4, 11.4, 5.0), (10.4, 8.0, 5.6)]
    o[0] += fin(B0, T0, c, ry, rr * .8, .16, (0, 0, .5), 3, th, (0, 0, -1)); o[1] += fin([WR] * 4, T1, c, ry, rr, .2, lambda i: Vector((0, .5 - .1 * i, .4)), 3, th, (0, 0, -1), None, (lambda i: (.62, 1.0, .8)[i]) if stone else None)
    k = 1.3 if stone else 1; bn = _t('#5a667e', '#ccd4de') if stone else FL; o[0] += [(tube([SH, EL, EL.lerp(WR, .5) + Vector((.2, -.2, .2)), WR], [.95 * k, .8 * k, .6 * k, .62 * k], bn, 7, 8), 'm')]; o[1] += [(claw(tuple(WR + Vector((0, .2, 0))), (-.1, 1, -.7), 2.6 * k, .55 * k, ASHD if stone else HORN, -.05), 'm'), (ball(tuple(WR), .82 * k, bn, None, 1), 'm')]
    return o
for q, st in (('R', False), ('L', True)):
    for sg, P in zip(('wing', 'wingB'), wing(st)):
        for s, mt in P: g.add(sg + q, s if q == 'R' else mirror(s), mt)
TL = Limb([(0, 5.0, 5.4), (.6, 2.4, 9.0), (3.6, 1.2, 12.2), (8.0, 1.4, 12.6), (11.0, 3.6, 11.4)], [1.3, .95, .7, .5, .3], (0, 1, 0)); g.add('tail', skin(TL, 0, 1, 12, FL, 7)); g.add('tail', plate([(0, -.6), (1.3, .6), (.9, 1.5), (0, 3.4), (-.9, 1.5), (-1.3, .6)], .5, HORN, turn_to((1, .75, -.4), (0, 0, 1)), (10.9, 3.5, 11.4), .4))
q_ = random.Random(4)
for i in range(11): a = q_.uniform(0, math.tau); r_ = q_.uniform(4.4, 7.6); p = (-3.0 - abs(math.cos(a)) * r_ * .8, 9 + math.sin(a) * 6.5, -2.4 + q_.uniform(-3, 2)); g.add('shards', rock(p, tuple(q_.uniform(.5, 1.35) for _ in 'xyz'), (ASH, ASHD, ASHL)[i % 3], i, 8, rot(i * 40, i * 70, 0)))
out['Stonewrath'] = g

# ------------------------------------------------------------------ Umbra: the shadow of a panther. Nobody has ever seen the panther. The mask is there so that people know where to look
u = Asset('Umbra').seg('body', (0, 8.4, 2)).seg('chest', (0, 8.6, -3), 'body').seg('neck', (0, 9.6, -6.0), 'chest').seg('head', (0, 9.2, -10.4), 'neck').seg('jaw', (0, 8.2, -11.2), 'head').seg('smoke', (0, 11, 0), 'body').seg('smokeB', (0, 10.4, 7), 'body').seg('tailA', (0, 9.6, 9.2), 'body').seg('tailB', (0, 9.2, 15.6), 'tailA').seg('tailC', (1.6, 13.4, 19.6), 'tailB')
RUBY, RUBYL = '#d01030', '#ff5c70'; SMK = [P3('#141838', '#383c94', '#6c60e4'), P3('#0e1028', '#24286c', '#4c48b4'), P3('#2c2c74', '#5c58c8', '#a49cff')]; SMG = [GL('#4030c0', '#8c70ff')]
BD = blob([ball((0, 8.3, 0), (2.5, 2.7, 4.4), VELV), ball((0, 8.7, 3.6), (2.0, 2.2, 3.4), VELV), ball((1.3, 8.6, 7.0), (1.7, 2.8, 2.6), VELV), ball((-1.3, 8.6, 7.0), (1.7, 2.8, 2.6), VELV)], .32, 460, 4); u.add('body', BD)
CH = blob([ball((0, 8.4, -4.0), (2.7, 3.2, 3.6), VELV), ball((1.7, 10.6, -3.6), (1.1, 1.9, 2.0), VELV), ball((-1.7, 10.6, -3.6), (1.1, 1.9, 2.0), VELV), ball((1.5, 7.6, -5.8), (1.4, 1.9, 1.6), VELV), ball((-1.5, 7.6, -5.8), (1.4, 1.9, 1.6), VELV), tube([(0, 9.4, -5.6), (0, 9.7, -7.4)], [2.5, 2.2], VELV, 10, 2)], .3, 560, 4); u.add('chest', CH)
NK = tube([(0, 9.3, -5.4), (0, 9.8, -7.6), (0, 9.4, -10.4)], [2.35, 1.95, 1.75], VELV, 10, 5); u.add('neck', NK)
for i, (z, r_) in enumerate(((-7.6, 2.06), (-8.5, 1.98))): u.add('neck', ring(r_, .2, SILV, (0, 9.72, z), rot(82, 0, 0), 16, 5))
u.add('neck', lathe([(.02, -.3), (.7, -.2), (.95, .2), (.6, .5), (.02, .6)], SILVD, 8, (0, 7.5, -8.4), rot(-100, 0, 0), 30)); u.add('neck', lathe([(.02, 0), (.55, .1), (.02, .5)], RUBY, 6, (0, 7.4, -8.9), rot(-100, 0, 0), 20), 'g')
# the head: long, flat, everything laid back
HM, HA, HS = rot(4, 0, 0), Vector((0, 9.3, -11.0)), 1.42; H, X = head_of(u, 'head', HM, HA, HS); JM = rot(-15, 0, 0); J, JX = head_of(u, 'jaw', HM @ JM, HA + Vector((0, -.35, .1)), HS)
X(carved([[(0, .22, -3.0), (.4, .16, -2.95), (.52, -.12, -2.95), (.42, -.44, -2.85), (0, -.5, -2.85)], [(0, .6, -2.55), (.62, .5, -2.45), (1.08, -.08, -2.4), (.98, -.66, -2.3), (0, -.7, -2.3)], [(0, 1.15, -1.55), (.8, 1.05, -1.5), (1.4, .1, -1.4), (1.32, -.76, -1.3), (0, -.7, -1.3)], [(0, 1.75, -.7), (1.2, 1.6, -.6), (2.15, .3, -.35), (1.8, -.9, -.3), (0, -.7, -.3)], [(0, 1.95, .6), (1.4, 1.75, .6), (2.3, .4, .7), (1.8, -.95, .7), (0, -.9, .7)], [(0, 1.6, 2.0), (1.2, 1.35, 2.0), (1.7, .2, 2.0), (1.3, -.95, 2.0), (0, -.95, 2.0)]], [VELV, NIGHTK, VELVL], lambda i, j: 1 if j == 3 else 2 if i < 2 and j == 2 else 0, 26))
X(plate([(-.34, .08), (0, .14), (.34, .08), (.14, -.16), (0, -.26), (-.14, -.16)], .3, NIGHTK, rot(-14, 0, 0), (0, .02, -2.94)))
JX(carved([[(0, -.5, -2.55), (.4, -.46, -2.5), (.44, -.72, -2.4), (0, -.86, -2.3)], [(0, -.6, -1.7), (.95, -.5, -1.6), (.86, -1.05, -1.5), (0, -1.2, -1.5)], [(0, -.6, 0), (1.7, -.4, .2), (1.4, -1.4, .3), (0, -1.6, .3)]], [VELV, _t('#4c1028', '#a83450')], lambda i, j: 1 if j == 0 else 0, 26)); JX(tube([(0, -.6, -.8), (0, -.42, -1.6), (0, -.5, -2.3)], [.5, .5, .2], _t('#7c1c38', '#d8607c'), 6, 4, .4))
H(claw((.68, -.5, -2.35), (.04, -1, -.06), .72, .18, IVK, 0, 6), claw((1.1, -.62, -1.6), (0, -1, 0), .5, .17, IVK, 0, 5), claw((.28, -.42, -2.65), (0, -1, 0), .34, .1, IVK, 0, 5)); J(claw((.52, -.56, -2.2), (.04, 1, -.08), .55, .15, IVK, 0, 6), claw((.98, -.56, -1.4), (0, 1, 0), .45, .16, IVK, 0, 5))
# the mask: silver as thin as a leaf, cut for a ball that never ended
MK = [[(0, .84, -2.55), (.42, .78, -2.45), (.62, .56, -2.36)], [(0, 1.4, -1.65), (.92, 1.3, -1.6), (1.62, .3, -1.42)], [(0, 2.0, -.95), (1.2, 1.85, -.85), (2.42, .5, -.5)], [(0, 2.5, -.5), (1.35, 2.2, -.3), (2.6, .9, .1)], [(0, 3.3, .3), (.6, 2.75, .4), (2.5, 1.5, .6)]]
H(grid(MK, SILV, 28, around=(0, -.6, .4))); H(grid([[tuple(Vector(p) - Vector((0, .1, -.12))) for p in r] for r in MK], SILVD, 28, around=(0, -.6, .4), inside=True)); H(tube([Vector(r[2]) for r in MK], [.09, .13, .14, .13, .08], SILVL, 5, 9)); X(tube([Vector(r[0]) + Vector((0, .04, -.04)) for r in MK], [.08, .14, .16, .18, .05], SILVL, 5, 9))
X([(lathe([(.02, 0), (.42, .06), (.3, .3), (.02, .42)], RUBY, 6, (0, 2.16, -1.12), turn_to((0, .75, -.7)), 20), 'g'), (ring(.5, .1, SILVL, (0, 2.12, -1.15), turn_to((0, .75, -.7)), 8, 4), 'm')])
H(eye_((1.32, .98, -1.42), rot(0, -38, 0) @ rot(-18, 0, 0) @ rot(0, 0, 26), .8, .46, RUBY, RUBYL))
for i, (a, L, w_) in enumerate(((70, 5.6, 1.0), (45, 6.2, 1.15), (20, 5.4, 1.05), (-4, 3.9, .8))): # the leaves of silver that sweep back from its cheeks
    d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0)); b = Vector((1.75, 1.5, -.3)) + d * .35 + Vector((.1 * i, -.28 * i, .1 * i)); K = Vector((0, 0, 1)); H(*blade([b, b + d * L * .32 + K * L * .16, b + d * L * .56 + K * L * .5, b + d * L * .7 + K * L * .95], [w_ * .7, w_ * 1.3, w_ * 1.05, .03], (.45, .35, -1), .1, (SILVD, SILV, SILVL), 1, True, .5, 0, 7))
H(plate([(-.8, 0), (.8, 0), (.55, 1.1), (0, 1.7), (-.55, 1.1)], .3, VELVL, rot(30, -24, -26), (1.35, 1.7, .5), .3))
def paw(sg, c, k):
    u.add2(sg, blob([ball((c[0], 1.05 * k, c[2] + .3 * k), (1.45 * k, 1.05 * k, 1.6 * k), VELV)] + [ball((c[0] + dx * k, .68 * k, c[2] - 1.15 * k + .1 * abs(dx)), (.56 * k, .66 * k, .95 * k), VELV) for dx in (-1.12, -.38, .38, 1.12)], .24, 230, 2)); [u.add2(sg, claw((c[0] + dx * k, .72 * k, c[2] - 1.8 * k + .1 * abs(dx)), (dx * .1, 0, -1), 1.35 * k, .26 * k, SILVL, .5)) for dx in (-1.12, -.38, .38, 1.12)]
def tongues(sg, P, gap=1.0, seed=1, two_=True): # smoke: (place, way, normal, length, width)
    q = random.Random(seed); A, G = [], []
    for i, (p, d, n, L, w) in enumerate(P): (G if i % 4 == 3 else A).append((p, d, n, L * q.uniform(.85, 1.2), w, q.uniform(.05, .28), 0 if i % 4 == 3 else i % 3, .3))
    f = u.add2 if sg + 'R' in u.segs else (lambda *t: both2(u, *t)) if two_ else u.add; f(sg, locks(A, SMK)); G and f(sg, locks(G, SMG), 'g')
for f, h, kn, an in (('F', (2.4, 9.0, -4.4), (3.5, 5.0, -2.0), (3.1, 1.4, -5.6)), ('B', (1.9, 8.8, 6.8), (2.9, 5.2, 4.2), (2.7, 1.4, 8.4))):
    h, kn, an = Vector(h), Vector(kn), Vector(an); u.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(kn), 'leg' + f)
    u.add2('leg' + f, blob([ball(tuple(h + Vector((.2, -.6, .1))), (1.4, 2.5, 2.0), VELV), tube([h, h.lerp(kn, .5) + Vector((.2, 0, .3 if f == 'F' else -.5)), kn], [1.8, 1.5, 1.05], VELV, 9, 5)], .28, 240, 3))
    mid = kn.lerp(an, .52) + Vector((0, 0, .2 if f == 'F' else 1.5)); u.add2('shin' + f, tube([kn, mid, an], [1.02, .84, .9], VELV, 9, 6)); u.add2('shin' + f, ball(tuple(kn), 1.1, VELV, None, 2)); paw('shin' + f, (an.x, 0, an.z - .4), 1.05); u.add2('shin' + f, ring(1.02, .2, SILV, (an.x, 2.3, an.z + .1), rot(6, 0, 0), 12, 5)); u.add2('shin' + f, ring(1.0, .12, SILVL, (an.x, 2.8, an.z + .15), rot(6, 0, 0), 12, 4))
    tongues('shin' + f, [(kn + Vector((dx, dy, .5)), (dx * .5, .15 + dy * .3, 1), (0, 1, -.2), L, .9) for dx, dy, L in ((-.6, .2, 2.6), (0, .5, 3.6), (.6, .1, 3.0), (.1, -.5, 2.8))], seed=3)
tongues('smoke', [((x, 11.2 - .3 * x - .02 * (z + 2) ** 2, z), (x * .45, .62, 1), (x * .2, 1, -.6), 5.2 - .5 * x, 1.5) for i, z in enumerate((-4.6, -2.8, -1.0, .8, 2.6)) for x in (.5, 1.5)], seed=5); tongues('smokeB', [((x, 11.0 - .3 * x, z), (x * .5, .5, 1), (x * .2, 1, -.5), 5.0 - .5 * x, 1.5) for z in (4.4, 6.2, 8.0) for x in (.45, 1.4)] + [((2.6, y, 7.6 - .3 * (9 - y)), (.6, .16, 1), (.5, .8, -.2), 4.0, 1.2) for y in (9.4, 8.0, 6.6)], seed=6)
TA = Limb([(0, 9.6, 8.6), (0, 8.6, 12.4), (0, 9.2, 16.0)], [1.0, .82, .78], (1, 0, 0)); TB = Limb([(0, 8.9, 15.2), (.6, 11.2, 18.6), (1.8, 14.0, 19.8)], [.78, .74, .7], (1, 0, 0)); u.add('tailA', skin(TA, 0, 1, 6, VELV, 8)); u.add('tailB', skin(TB, 0, 1, 6, VELV, 8))
q_ = random.Random(9); tongues('tailC', [(Vector((1.7, 13.6 + .5 * (i % 4), 19.7)) + Vector((math.cos(i * 2.4) * .4, 0, math.sin(i * 2.4) * .4)), (math.cos(i * 2.4) * .55 + .2, 1, math.sin(i * 2.4) * .55 - .1), (math.cos(i * 2.4), .2, math.sin(i * 2.4)), 4.4 + 1.6 * (i % 3), 1.5) for i in range(14)], seed=8, two_=False); tongues('tailB', [((q * .3, 10.0 + i * 1.3, 17.2 + .8 * i), (q * .8, .6, .9), (q, .4, -.4), 2.8, 1.0) for i in range(3) for q in (1, -1)], seed=9, two_=False)
for sh, sg, n, z0, z1, sd in ((BD, 'body', 96, -2.5, 8.5, 21), (CH, 'chest', 34, -5.4, 1.5, 22)): # the further back, the less of it is a body
    u.add(sg, pelt(sh, n, .95, lambda p: (p.x * .12, .22 if p.y > 8 else -.1, 1), lambda p, a=z0, b=z1: 2.0 + 3.6 * smooth(a, b, p.z), lambda p, r: 0 if r < .45 else 1 if r < .75 else 2, SMK, sd, lambda p, nr, a=z0, b=z1, q=random.Random(sd): q.random() < .25 + .9 * smooth(a, b, p.z) and p.z > a, .13, .1, .36, .3))
u.add2('legB', pelt(ball((2.1, 8.2, 6.9), (1.4, 2.5, 2.0), VELV), 26, .9, lambda p: (.1, .1, 1), lambda p: 3.6, lambda p, r: 0 if r < .5 else 2, SMK, 5, lambda p, nr: nr.x > .2 and nr.z > -.3, .13, .1, .38, .3))
for sg, c, m_, k in (('legF', (4.12, 8.7, -4.4), rot(0, -84, 0), .95), ('legB', (3.72, 8.2, 6.6), rot(0, -96, 0), .95)): # a line of silver on the shoulder and on the hip
    u.add2(sg, tube([Vector(c) + m_ @ Vector((math.cos(t) * r_ * k, math.sin(t) * r_ * 1.25 * k, .25 * abs(r_ - .9))) for t, r_ in [(-.6 + i * .52, 1.5 - .115 * i) for i in range(12)]], [.05, .16, .17, .12, .08], SILV, 5, 20, .7, (1, 0, 0)))
for i, (z, k) in enumerate(((-8.8, .8), (-7.4, 1.0), (-6.0, 1.15), (-4.4, 1.1))): # a mane that is no hair but the dark coming off it
    tongues('neck' if i < 2 else 'chest', [(Vector((math.sin(a) * 1.7 * k, 9.7 + math.cos(a) * 1.8 * k, z)), (math.sin(a) * .95, math.cos(a) * .8 + .15, .95), (math.sin(a), math.cos(a), -.5), (4.4 + 1.3 * ((i + j) % 3)) * k, 1.5) for j, a in enumerate([math.radians(-128 + 256 * (q_ + .5 * (i % 2)) / 9) for q_ in range(9)])], seed=30 + i, two_=False)
tongues('tailC', [(Vector((1.8 + .7 * math.sin(i), 14.0 + 1.1 * i, 19.6 - .5 * i)), (math.sin(i * 1.7) * .5 + .15, 1, -.3 + .4 * math.cos(i * 1.7)), (math.sin(i * 1.7), .2, math.cos(i * 1.7)), 5.4 - .3 * i, 1.7) for i in range(8)], seed=12, two_=False)
out['Umbra'] = u

# ------------------------------------------------------------------ Dirge: the organ of the great hall. When nobody came to listen any more, it went to look for them
d = Asset('Dirge').seg('body', (0, 6.4, 2)).seg('neck', (0, 7.4, -7), 'body').seg('head', (0, 8.2, -11.4), 'neck').seg('jaw', (0, 6.8, -12.0), 'head').seg('bellows', (0, 6, 2), 'body').seg('tail', (0, 6.0, 12), 'body').seg('tailB', (0, 4.6, 19.5), 'tail').seg2('legF', (4.0, 7.2, -4.6)).seg2('legB', (4.0, 6.4, 9.4))
MAH, MAHD, MAHL = _t('#3c1414', '#94483c'), _t('#240c10', '#5c2824'), _t('#6c2c24', '#c87c5c'); PIPE, PIPED = _t('#7c4c10', '#f4c860'), _t('#54340c', '#b88834'); TIN, TIND = _t('#5c6478', '#dce2ea'), _t('#3c4458', '#98a2b4'); VIOL, VIOLL = '#7c30e8', '#b484ff'
BL = Limb([(0, 7.6, -9.0), (0, 7.0, -4.6), (0, 6.6, 2.0), (0, 6.4, 8.6), (0, 6.0, 13.6)], [2.5, 3.7, 4.1, 3.6, 2.4], (1, 0, 0), 1.0, 14)
d.add('body', skin(BL, .04, 1, 9, MAHD, 12))
for i in range(6): two_ = .1 + i * .148; [d.add('body', s) for s in plate_(BL, two_, two_ + .17, 118, 1.04, .13, (MAH, MAHL)[i % 2], PIPED, 10, .16)]
d.add('bellows', tube([(0, 4.0, -5.4), (0, 2.9, -1.0), (0, 2.7, 4.0), (0, 3.5, 9.4)], [2.0, 2.7, 2.8, 1.9], CLARD, 10, 5, .72, (1, 0, 0))); [d.add('bellows', ring(2.95 - .06 * abs(i - 2.6) ** 2, .32, CLAR, (0, 3.25 + .05 * abs(i - 2.6) ** 2, -3.8 + 2.0 * i), rot(90, 0, 0), 12, 4)) for i in range(6)]
# the pipes: five ranks one behind the other, the tallest in the middle, spread like a fan
def pipe(p, dr, h, r, col, cold, lit=True):
    p, m = Vector(p), turn_to(dr); o = [(lathe([(r * .3, 0), (r * 1.0, r * 2.2), (r * 1.12, r * 2.3), (r * 1.0, r * 2.5), (r, h - r * .5), (r * 1.16, h - r * .45), (r * 1.16, h), (r * .8, h), (r * .72, h - r * 1.1), (.02, h - r * 1.1)], col, 9, tuple(p), m, 30), 'm')]
    W = lambda x, y, z: tuple(p + m @ Vector((x, y, z))); y0 = r * 2.7; f = Vector((0, 0, -1)); o.append((plate([(-r * .62, y0), (r * .62, y0), (r * .5, y0 + r * 1.1), (0, y0 + r * 2.0), (-r * .5, y0 + r * 1.1)], .2, VIOL if lit else NIGHTK, m, W(0, 0, -r * .92)), 'g' if lit else 'm')); return o
RK = [(-5.6, 8.0, 5, 10.5), (-2.4, 8.4, 6, 14.6), (.8, 8.6, 7, 17.0), (4.0, 8.2, 6, 13.4), (7.2, 7.8, 5, 9.6)]
for k, (z, y, n, H_) in enumerate(RK):
    sg = 'pipe' + 'ABCDE'[k]; d.seg(sg, (0, y, z), 'body')
    for i in range(n): a = (i - (n - 1) / 2) / ((n - 1) / 2); h = H_ * (1 - .34 * abs(a) ** 1.5); th = a * (32 + 2 * n); dr = (math.sin(math.radians(th)), math.cos(math.radians(th)), .16 + .03 * k); c = (PIPE, PIPED) if (i + k) % 3 else (TIN, TIND); one(d, sg, pipe((a * 2.7, y - .6 - 1.2 * abs(a), z), dr, h, .82 - .1 * abs(a), *c, lit=(i + k) % 2 == 0))
# the head: a long skull whose teeth are its keys
HM, HA, HS = rot(5, 0, 0), Vector((0, 9.0, -11.8)), 1.3; H, X = head_of(d, 'head', HM, HA, HS); JM = rot(-23, 0, 0); J, JX = head_of(d, 'jaw', HM @ JM, HA + Vector((0, -.8, .5)), HS)
d.add('neck', tube([(0, 7.4, -6.4), (0, 8.4, -9.4), (0, 8.8, -12.0)], [2.9, 2.5, 2.2], MAHD, 10, 5, 1, (1, 0, 0))); [d.add('neck', ring(2.75 - .1 * i, .34, (MAHL, MAH)[i % 2], (0, 8.0 + .3 * i, -8.0 - 1.0 * i), rot(72, 0, 0), 12, 5)) for i in range(4)]
X(carved([[(0, .55, -8.4), (.85, .45, -8.3), (1.1, 0, -8.3), (1.0, -.5, -8.2), (0, -.4, -8.2)], [(0, 1.15, -7.4), (1.1, 1.0, -7.3), (1.55, .1, -7.3), (1.5, -.6, -7.2), (0, -.45, -7.2)], [(0, .95, -5.4), (.95, .85, -5.4), (1.5, .1, -5.3), (1.7, -.62, -5.2), (0, -.45, -5.2)], [(0, 1.15, -3.4), (1.0, 1.05, -3.4), (1.8, .2, -3.2), (2.1, -.7, -3.0), (0, -.45, -3.0)], [(0, 2.0, -1.6), (1.4, 1.95, -1.5), (2.5, .7, -1.3), (2.6, -.8, -1.0), (0, -.45, -1.0)], [(0, 2.5, .4), (1.8, 2.3, .4), (2.9, .9, .5), (2.7, -1.0, .7), (0, -.8, .7)], [(0, 2.0, 2.2), (1.4, 1.8, 2.2), (2.2, .5, 2.2), (1.9, -1.0, 2.2), (0, -1.0, 2.2)]], [MAH, MAHL, _t('#2c1048', '#7c3cb4'), MAHD], lambda i, j: 2 if j == 3 else 1 if j == 0 else 3 if j == 2 and i > 2 else 0, 24))
JX(carved([[(0, -.75, -8.0), (.9, -.7, -7.9), (.95, -1.2, -7.8), (0, -1.35, -7.7)], [(0, -.85, -5.4), (1.5, -.7, -5.3), (1.4, -1.45, -5.2), (0, -1.65, -5.1)], [(0, -.85, -2.4), (2.0, -.7, -2.2), (1.8, -1.75, -2.0), (0, -2.0, -2.0)], [(0, -.85, .6), (2.4, -.6, .8), (2.1, -1.7, .9), (0, -2.0, .9)]], [MAH, _t('#2c1048', '#7c3cb4'), MAHL], lambda i, j: 1 if j == 0 else 2 if j == 2 else 0, 24)); JX([(ball((0, -1.0, -2.0), (1.0, .3, 2.0), VIOL, None, 1), 'g')])
edge = lambda P, t: lerp_list([Vector(p) for p in P], t)
for i in range(13): # keys: white ones for biting, black ones in between
    t = i / 12; p = edge([(.45, -.45, -8.15), (1.2, -.5, -7.9), (1.5, -.55, -6.4), (1.62, -.6, -4.8), (2.0, -.65, -2.6)], t); ln = 1.5 - .5 * t; yw = -60 * min(1, t * 6) if t < .2 else -84; bk = i % 3 == 1; H(box(tuple(p + Vector((0, -ln * (.34 if bk else .5), 0))), (.27 if not bk else .18, ln * (.72 if bk else 1.12), .17), NIGHTK if bk else IVK, rot(0, yw, 0), 0, 1.9))
    q = edge([(.42, -.72, -7.75), (1.1, -.72, -7.5), (1.35, -.72, -6.0), (1.5, -.72, -4.4), (1.9, -.7, -2.4)], t); J(box(tuple(q + Vector((0, ln * (.3 if bk else .44), 0))), (.5 if not bk else .34, ln * (.6 if bk else .95), .3), NIGHTK if bk else IVK, rot(0, yw, 0), 0, .42))
H(eye_((2.02, 1.1, -2.15), rot(0, -52, 0) @ rot(0, 0, 22), 1.0, .72, VIOL, VIOLL)); H(tube([(.5, 1.6, -3.0), (1.6, 1.9, -2.5), (2.7, 2.0, -1.2), (3.1, 2.4, .4)], [.2, .42, .46, .06], PIPE, 6, 7, .8, UP, 26)); H(plate([(-.28, 0), (.2, -.2), (.34, .2), (0, .36)], .2, NIGHTK, rot(-50, -30, 0), (.6, .95, -7.5)))
for b0, k, lean in ((Vector((1.5, 1.9, -1.0)), 1.25, .55), (Vector((2.5, 1.2, .3)), .95, 1.25)): # volutes, as on the case of an old organ
    ax, ay = Vector((math.sin(lean), math.cos(lean), .15)), Vector((math.cos(lean), -math.sin(lean), .25)); c = b0 + ax * 2.9 * k + ay * .5 * k; H(tube([b0 - ax * .3, b0 + ax * 1.3 * k - ay * .45 * k] + [c + (ax * math.sin(t) - ay * math.cos(t)) * k * (1.05 - .15 * j) for j, t in enumerate([i * 1.05 for i in range(7)])], [.42 * k, .36 * k, .3 * k, .24 * k, .2 * k], PIPE, 6, 22, 1, V3))
X(tube([(0, .7, -8.2), (0, 1.4, -6.8), (0, 1.3, -4.0), (0, 2.4, -1.4), (0, 2.9, .6)], [.1, .22, .2, .26, .1], PIPE, 5, 8))
# lion's feet, as under any good piece of furniture
for f, (h, kn, an) in dict(F=((3.4, 7.2, -4.4), (7.4, 6.8, -5.2), (8.6, 2.0, -6.6)), B=((3.2, 6.2, 9.4), (6.8, 5.8, 9.0), (7.8, 1.8, 10.0))).items():
    L = tube([h, kn, Vector(kn).lerp(Vector(an), .6) + Vector((.9, 0, 0)), an], [2.0, 1.75, 1.15, 1.0], MAH, 10, 9); d.add2('leg' + f, L); d.add2('leg' + f, ball(tuple(Vector(kn) + Vector((.5, .7, 0))), (1.5, 1.2, 1.5), PIPED, None, 2)); d.add2('leg' + f, ring(1.2, .26, PIPE, (an[0] + .05, 2.6, an[2]), None, 12, 5))
    d.add2('leg' + f, blob([ball((an[0], 1.2, an[2] - .3), (1.7, 1.2, 1.8), PIPE)] + [ball((an[0] + dx, .8, an[2] - 1.7 + .12 * dx * dx), (.68, .78, 1.0), PIPE) for dx in (-1.2, 0, 1.2)], .3, 200, 2)); [d.add2('leg' + f, claw((an[0] + dx, .9, an[2] - 2.4 + .12 * dx * dx), (dx * .16, 0, -1), 1.7, .36, IVK, .45)) for dx in (-1.2, 0, 1.2)]
TA, TB = Limb([(0, 6.2, 12.0), (0, 5.0, 16.0), (0, 4.6, 20.4)], [2.5, 1.8, 1.4], (1, 0, 0), 1, 12), Limb([(0, 4.7, 19.4), (0, 4.8, 23.0), (0, 6.4, 27.0)], [1.4, 1.0, .75], (1, 0, 0), 1, 12)
for sg, L, n in (('tail', TA, 4), ('tailB', TB, 4)): d.add(sg, skin(L, 0, 1, 5, MAHD, 10)); [[d.add(sg, s) for s in plate_(L, i / n, i / n + .27, 122, 1.05, .16, (MAH, MAHL)[i % 2], PIPED, 8, .2)] for i in range(n)]
d.add('tailB', lathe([(.7, 0), (.8, 1.0), (1.1, 2.6), (2.0, 4.2), (3.1, 5.0), (3.2, 5.15), (2.6, 4.9), (1.4, 3.6), (.02, 2.8)], PIPE, 14, (0, 6.3, 26.6), turn_to((0, .62, 1)), 40)); d.add('tailB', lathe([(.02, 0), (1.1, 0), (.02, .3)], VIOL, 10, tuple(Vector((0, 6.3, 26.6)) + Vector((0, .62, 1)).normalized() * 3.3), turn_to((0, .62, 1)), 40), 'g')
out['Dirge'] = d

SIZES = dict(Stonewrath=26, Umbra=24, Dirge=33)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], next((v for v in sys.argv if v.startswith('v=')), 'v=fqls')[2:])
    sys.exit()
finish(out, SIZES, sys.argv, BG)
