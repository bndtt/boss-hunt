"""Xenith's two strongest and the boss.   sh tools/blender.sh creatures_xeno2.py [-- look back Paragon | -- try Paragon fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from xeno_kit import *
from xeno_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Mercurial: a mantle of mirrors with somebody inside. Whoever looks at it sees the whole planet, only not where it stands
q = Asset('Mercurial').seg('body', (0, 17, 0)).seg('head', (0, 21.5, -1.2), 'body').seg('tailA', (0, 11.6, .6), 'body').seg('tailB', (0, 6.8, 2.4), 'tailA').seg2('wing', (1.8, 18.4, .6), 'body').seg2('fold', (9.4, 21, 2.2), 'wing').seg2('tip', (17.4, 24, .2), 'fold').seg2('low', (1.6, 14.6, .8), 'body').seg2('lowB', (9.0, 11.0, 2.4), 'low').seg2('arm', (2.0, 18.0, -1.2), 'body')
STN, STND = enamel('#141c44', '#4858a8'), enamel('#0a0e28', '#26305c')
BD = Limb([(0, 21.6, -.4), (0, 19.2, .4), (0, 16.0, .6), (0, 12.8, .2), (0, 10.4, 1.2)], [1.1, 2.5, 2.1, 1.3, .7], (1, 0, 0), 1.0, 12); q.add('body', skin_(BD, 0, 1, 9, STN), 'c')
# its chest: a keel of mirror
for s_ in (1, -1): one(q, 'body', pane([(0, 21.2, -2.6), (s_ * 2.9, 20.2, -1.2), (s_ * 2.5, 16.6, -1.2), (0, 14.8, -2.9)], (s_ * .6, 0, -1), None, .05, 0, .2, .2, 3 + s_, STND)); one(q, 'body', pane([(0, 14.6, -2.5), (s_ * 1.9, 15.8, -1.0), (s_ * 1.2, 11.6, -.4), (0, 10.0, -1.3)], (s_ * .6, 0, -1), None, .05, 0, .16, .2, 7 + s_, STND))
q.add('body', tube([(0, 21.4, -2.8), (0, 18.4, -3.0), (0, 14.7, -3.05), (0, 12.6, -2.1), (0, 9.8, -1.3)], [.1, .22, .26, .2, .04], VIO, 5, 10, 1, (1, 0, 0)), 'g'); one(q, 'body', [spike(BD.pos(u) + V, Vector((0, .5, 1)), L, .7, STN) for u, L, V in ((.18, 3.6, Vector((0, 0, 1.6))), (.36, 4.2, Vector((0, 0, 1.8))), (.55, 3.2, Vector((0, 0, 1.2))))])
# wings that fold like a screen
W1 = [(1.6, 20.6, .2), (1.9, 15.6, .2), (9.8, 16.4, 2.4), (8.6, 25.4, 2.4)]; W2 = [(8.8, 25.6, 2.2), (10.0, 16.2, 2.2), (17.8, 18.4, .2), (16.6, 29.8, .2)]; W3 = [(16.8, 30.0, .2), (18.0, 18.2, .2), (22.4, 21.6, 2.0), (25.6, 33.6, 3.4)]
L1 = [(1.5, 15.2, .6), (1.4, 11.4, .6), (8.0, 6.8, 2.8), (9.6, 15.6, 2.4)]; L2 = [(9.8, 15.4, 2.4), (8.2, 6.6, 2.8), (13.4, 1.6, 1.4), (18.6, 13.0, .6)]
for sg, P, sd in (('wing', W1, 11), ('fold', W2, 5), ('tip', W3, 8), ('low', L1, 3), ('lowB', L2, 14)): two(q, sg, pane(P, (0, .1, -1), VIO, (0, -.02, .04, .06, -.04)[sd % 5], 0, .34, .34, sd))
for sg, A_, B_, r in (('wing', W1[0], W1[3], .5), ('fold', W2[0], W2[3], .42), ('tip', W3[0], W3[3], .34), ('low', L1[0], L1[3], .42), ('lowB', L2[0], L2[3], .34)): A_, B_ = Vector(A_), Vector(B_); q.add2(sg, tube([A_ - (B_ - A_) * .03, (A_ + B_) / 2 + Vector((0, .3, .5)), B_ + (B_ - A_).normalized() * (3.4 if sg in ('tip', 'lowB') else .7)], [r * 1.5, r * 1.2, .06 if sg in ('tip', 'lowB') else r], CHR, 8, 6, 1, V3))
for sg, P, s_ in (('fold', W2[0], 1.5), ('tip', W3[0], 1.2), ('lowB', L2[0], 1.1)): P = Vector(P); q.add2(sg, ball(tuple(P), s_ * .62, STN, None, 2), 'c'); two(q, sg, organs([(P + Vector((0, 0, -s_ * .6)), (0, 0, -1), s_ * .3)], VIOL)); q.add2(sg, spike(P + UP * .3, (.1, 1, .1), s_ * 2.6, s_ * .4, CHR))
# a mask of one fold, eyes like cuts
HM, HA, HS = rot(-8, 0, 0), Vector((0, 23.4, -1.8)), 1.4; H, X = head_of(q, 'head', HM, HA, HS)
M_ = [[(0, 9.4, 2.6), (.1, 9.2, 2.7), (.14, 9.0, 2.9), (0, 8.8, 3.0)], [(0, 5.2, -.4), (.8, 4.8, .3), (1.0, 4.4, 1.4), (0, 4.2, 2.0)], [(0, 2.4, -2.0), (1.6, 2.2, -.9), (2.1, 1.8, .9), (0, 1.4, 2.0)], [(0, .9, -2.7), (1.9, .9, -1.2), (2.3, .5, .7), (0, .2, 2.0)], [(0, .3, -2.75), (1.5, .1, -1.5), (1.9, -.3, .5), (0, -.4, 1.6)], [(0, -2.0, -3.0), (.8, -2.0, -2.1), (1.0, -1.8, -.6), (0, -1.6, .4)], [(0, -4.4, -2.7), (.06, -4.3, -2.6), (.1, -4.1, -2.4), (0, -4.0, -2.2)]]
X(carved(M_, [CHR, _t('#d0d0e8', '#ffffff'), STND], lambda i, j: 2 if j == 2 or i == 3 else 1 if j == 0 else 0, 20)); m = rot(0, -34, 0) @ rot(0, 0, 26); H(plate([(-1.1, -.22), (.1, -.36), (1.25, .22), (.1, .28)], .3, VIO, m, (.98, .62, -2.0)), plate([(-.6, -.12), (.1, -.2), (.7, .1), (.1, .14)], .3, VIOL, m, (.98, .62, -2.1)), mt='g')
for i, (x, y, dx, dy, L) in enumerate(((1.5, 2.6, .5, 1, 6.4), (2.0, 1.4, .95, .8, 5.6), (1.9, .1, 1, .15, 4.0))): D = Vector((dx, dy, .5)).normalized(); P_ = Vector((x, y, .5)); H(scythe([P_ - D * .5, P_ + D * L * .5 + Vector((.3, -.4, .2)), P_ + D * L], [.9, 1.2, .05], (.2, -.1, -1), .24, (STND, STN, CHR), 1, 5))
X(plate([(-.28, 0), (0, -.6), (.28, 0), (0, 2.0)], .3, VIOL, rot(20, 0, 0), (0, 3.2, -1.75)), mt='g')
# two thin arms that end in slivers of mirror
q.add2('arm', tube([(2.0, 18.4, -.8), (4.4, 17.6, -2.4), (4.6, 14.6, -4.6)], [.7, .6, .42], STN, 8, 7, 1, V3), 'c'); q.add2('arm', ball((4.6, 14.6, -4.6), .62, CHR, None, 1))
for D, L, w in (((.1, -1, -.35), 7.6, 1.2), ((.55, -.9, -.1), 5.4, .9), ((-.4, -.9, -.2), 5.0, .9)): D = Vector(D).normalized(); P_ = Vector((4.6, 14.4, -4.6)); two(q, 'arm', scythe([P_, P_ + D * L * .5 + Vector((D.x * .8, 0, -.5)), P_ + D * L], [w * .6, w, .04], (.2, .1, -1), .2, (CHRD, CHR, _t('#d0d0e8', '#ffffff')), 1, 5))
# the tail: a chain of splinters
for i, (y0, z0, k) in enumerate(((11.8, .4, 1.0), (9.2, 1.0, .86), (6.8, 2.0, .74), (4.6, 3.2, .6), (2.8, 4.4, .44))):
    sg = 'tailA' if i < 2 else 'tailB'; one(q, sg, pane([(0, y0 + .6 * k, z0 - .3), (2.3 * k, y0 - 1.2 * k, z0 + .1), (0, y0 - 5.2 * k, z0 + 1.2 * k), (-2.3 * k, y0 - 1.2 * k, z0 + .1)], (0, .25, -1), VIO, .1, 0, .22, .3, 20 + i)); q.add(sg, ball((0, y0 + .5 * k, z0), .6 * k, STN, None, 1), 'c')
out['Mercurial'] = q

# ------------------------------------------------------------------ Paragon: four arms of light round a chest with nothing in it but a star. It has never lost, and it is still polite
g = Asset('Paragon').seg('body', (0, 17.0, 0)).seg('chest', (0, 20.0, 0), 'body').seg('core', (0, 24.6, -.6), 'chest').seg('head', (0, 29.6, -.8), 'chest').seg('tailA', (0, 16.4, 2.2), 'body').seg('tailB', (0, 13.0, 8.4), 'tailA').seg2('armU', (4.6, 27.6, .4), 'chest').seg2('bladeU', (10.2, 29.0, -1.6), 'armU').seg2('armD', (3.8, 22.4, -.2), 'chest').seg2('bladeD', (8.6, 18.6, -4.0), 'armD').seg2('leg', (2.4, 16.4, .2)).seg2('shin', (4.6, 10.8, -3.6), 'leg')
NOX, NOXL = enamel('#0c0e1c', '#38405c'), enamel('#1c2034', '#5c6888'); PW, PWL = _t('#5c6484', '#d4d8e8'), _t('#8890ac', '#f0f0f6'); AMB = _t('#94400c', '#f08c3c')
# hips and waist
g.add('body', ball((0, 16.6, .4), (3.0, 1.9, 2.3), NOX, None, 2), 'c'); g.add('body', tube([(0, 17.0, .4), (0, 19.0, 1.0), (0, 21.0, .8)], [1.7, 1.25, 1.6], NOX, 10, 6, 1, V3), 'c')
for i in range(4): g.add('body', ring(1.55 - .1 * (i in (1, 2)), .26, PWL if i % 2 else AMB, (0, 17.8 + .8 * i, .7 + .1 * i), None, 12, 4))
for R_ in ([[(x, 17.6 - abs(x) * .1, -2.0 + abs(x) * .5) for x in (-1.6, -.6, .6, 1.6)], [(x * .8, 15.0, -2.9 + abs(x) * .4) for x in (-1.6, -.6, .6, 1.6)], [(x * .1, 11.6, -2.6) for x in (-1.6, -.6, .6, 1.6)]],): g.add('body', armor(R_, (0, 15, 0), PW, AMB, .26, 5, 3, .2, NOX))
[g.add('body', s if q_ > 0 else mirror(s)) for q_ in (1, -1) for s in lames((1.4, 16.6, .3), (2.2, 2.2, 2.4), (-70, 80), (62, -30), 3, (PW, PWL), AMB, 1.05)]
# the chest: two great ribs that do not touch, and the star between them
for q_ in (1, -1):
    for y0, w, k, t_ in ((27.6, 5.0, 1.0, .9), (25.0, 4.7, .9, .8), (22.6, 3.7, .7, .66)):
        P = [(q_ * .5, y0 + .9, 2.6), (q_ * w * .75, y0 + .7, 2.0), (q_ * w, y0, -.4), (q_ * w * .74, y0 - 1.1, -3.0), (q_ * 1.0, y0 - 2.3 * k, -4.0)]; one(g, 'chest', scythe(P, [1.4 * k, 2.6 * k, 2.8 * k, 2.2 * k, .06], (q_ * .6, .2, -.8), .5, (PW, PWL, AMB), q_, 10))
g.add('chest', tube([(0, 20.4, 1.2), (0, 23.4, 2.6), (0, 27.0, 2.6), (0, 29.4, .4)], [1.5, 1.2, 1.4, 1.0], NOX, 9, 9, 1, (1, 0, 0)), 'c'); [g.add('chest', spike((0, 22.0 + 2.0 * i, 3.2 + .3 * math.sin(i)), (0, .4, 1), 3.4 + .4 * i, .8, PWL)) for i in range(4)]
one(g, 'core', lathe([(.02, 2.6), (.9, 1.2), (1.7, 0), (.9, -1.4), (.02, -3.2)], CYA, 6, (0, 24.6, -.6), None, 20), lathe([(.02, 1.0), (1.9, .12), (1.9, -.12), (.02, -1.0)], CYAL, 14, (0, 24.6, -.6), rot(14, 0, 10), 20), mt='g'); g.add('core', ring(2.5, .2, AMB, (0, 24.6, -.6), rot(-20, 0, -14), 20, 4))
# the head: a sickle that flies backwards, a dark face, three lights
HM, HA, HS = rot(-9, 0, 0), Vector((0, 31.2, -1.7)), 1.42; H, X = head_of(g, 'head', HM, HA, HS); g.add('head', tube([(0, 29.0, .6), (0, 30.4, -.6)], [1.1, 1.0], NOX, 8, 3, 1, (1, 0, 0)))
HD = [[(0, .4, -3.6), (.5, .3, -3.3), (.9, .0, -2.6), (.5, -.5, -2.4), (0, -.6, -2.4)], [(0, 2.0, -3.0), (1.1, 1.8, -2.5), (1.9, 1.0, -1.5), (1.4, -.2, -1.2), (0, -.4, -1.4)], [(0, 3.4, -1.2), (1.4, 3.1, -.8), (2.3, 1.8, 0), (1.6, .0, .2), (0, -.4, 0)], [(0, 4.7, 1.8), (1.2, 4.3, 2.0), (1.8, 2.8, 2.2), (1.1, 1.2, 1.8), (0, .6, 1.4)], [(0, 6.6, 5.0), (.7, 6.2, 5.0), (1.0, 5.0, 4.8), (.6, 3.9, 4.2), (0, 3.6, 4.0)], [(0, 9.6, 8.0), (.08, 9.4, 8.0), (.12, 9.0, 7.8), (.08, 8.6, 7.6), (0, 8.5, 7.5)]]
X(carved(HD, [PWL, PW, NOX], lambda i, j: 1 if j >= 2 else 0, 26)); FC = [[(0, .55, -3.7), (.6, .4, -3.4), (1.2, .1, -2.5), (0, .1, -2)], [(0, -.9, -4.0), (.7, -1.0, -3.5), (1.5, -.9, -2.3), (0, -.8, -1.8)], [(0, -2.6, -3.7), (.5, -2.6, -3.3), (1.1, -2.3, -2.2), (0, -2.0, -1.6)], [(0, -4.0, -3.2), (.1, -3.9, -3.0), (.2, -3.6, -2.6), (0, -3.4, -2.4)]]; X(carved(FC, [NOX, NOXL], lambda i, j: 1 if j == 0 else 0, 20), mt='c')
m = rot(0, -30, 0) @ rot(0, 0, 24); H(plate([(-.85, -.2), (.1, -.3), (1.0, .26), (.05, .22)], .3, CYA, m, (.78, -.62, -3.62)), plate([(-.45, -.1), (.1, -.16), (.6, .12), (.05, .1)], .3, CYAL, m, (.78, -.62, -3.72)), mt='g'); X(plate([(-.24, 0), (0, -.5), (.24, 0), (0, 1.7)], .3, CYAL, rot(24, 0, 0), (0, 1.3, -3.35)), mt='g')
H(*scythe([(1.5, 1.2, -2.0), (2.7, .4, -1.8), (3.2, -1.6, -1.6), (2.0, -4.2, -2.2)], [.6, 1.1, .9, .04], (.8, 0, -.6), .3, (PW, PWL, AMB), -1, 7)); H(*scythe([(1.8, 2.6, -.4), (3.4, 4.2, .8), (4.0, 7.0, 3.2), (3.0, 9.6, 6.0)], [.7, 1.2, .9, .04], (.7, -.2, -.7), .3, (AMB, PWL, PW), 1, 7))
# upper arms: the elbow is a ring, and beyond the ring there is only light
def limb(sg, bl, S_, E_, hub, B_, w):
    S_, E_, hub = Vector(S_), Vector(E_), Vector(hub); g.add2(sg, tube([S_, S_.lerp(E_, .5) + UP * .3, E_], [1.2, 1.1, .7], NOX, 9, 6, 1, (.1, 0, 1)), 'c'); [g.add2(sg, s) for s in lames(S_ + Vector((.3, .1, 0)), (2.2, 2.1, 2.3), (-85, 95), (78, -18), 3, (PWL, PW), AMB, 1.05)]; g.add2(sg, tube([E_, E_.lerp(hub, .5), hub], [.72, .9, .8], PW, 9, 4)); d = (Vector(B_[1]) - Vector(B_[0])).normalized(); g.add2(bl, ring(1.25, .34, AMB, tuple(hub), turn_to(d), 14, 5)); g.add2(bl, ring(1.8, .16, PWL, tuple(hub + d * .9), turn_to(d), 14, 4)); two(g, bl, lathe([(.02, -.3), (.9, 0), (.4, 1.0), (.02, 1.4)], CYAL, 8, tuple(hub), turn_to(d)), mt='g')
    B0 = [Vector(p) for p in B_]; f = (B0[-1] - B0[0]).cross(B0[len(B0) // 2] - B0[0]).normalized(); f = f if f.z < 0 else -f; q0 = blade(B0, w, f, .5, (CYA, CYA, CYAL), 1, n=10); two(g, bl, q0, mt='g'); C2 = [p + (B0[0].lerp(B0[-1], i / (len(B0) - 1)) - p) * .16 for i, p in enumerate(B0)]
    for i, u in enumerate((.35, .6)): P = catmull(B0, 20)[int(u * 20)]; e = (catmull(B0, 20)[int(u * 20) + 1] - P).normalized(); n = e.cross(f); n = n if n.dot(P - (B0[0] + B0[-1]) / 2) > 0 else -n; two(g, bl, spike(P - n * .4, n + e * .8, w[1] * 1.5, w[1] * .3, CYA, 4), mt='g')
limb('armU', 'bladeU', (4.8, 27.8, .4), (8.6, 25.8, .6), (10.4, 28.6, -1.4), [(10.8, 29.6, -1.8), (13.8, 33.6, -2.6), (14.4, 39.6, -4.0), (10.2, 45.4, -6.0)], [1.2, 2.5, 2.0, .05])
limb('armD', 'bladeD', (4.0, 22.4, 0), (7.6, 19.6, -.6), (8.8, 17.6, -3.8), [(9.0, 17.0, -4.8), (11.8, 13.6, -7.0), (12.6, 8.6, -9.0), (9.6, 3.2, -10.6)], [1.1, 2.3, 1.9, .05])
# legs of a runner
h, k, q_, f = Vector((2.4, 16.4, .2)), Vector((4.6, 10.8, -3.6)), Vector((4.9, 5.2, 2.6)), Vector((5.4, 0, -.4))
g.add2('leg', tube([h, h.lerp(k, .45) + Vector((.3, .2, -.2)), k], [1.8, 1.9, 1.0], NOX, 10, 6, 1, (1, 0, 0)), 'c'); g.add2('leg', armor([[(2.6, 16.6, -2.6), (4.8, 16.6, -1.8), (5.4, 16.0, 1.4)], [(3.0, 14.0, -3.8), (5.9, 13.8, -3.0), (6.4, 13.6, .2)], [(3.9, 11.0, -5.4), (5.4, 11.2, -5.0), (6.2, 11.6, -2.6)]], (3.0, 13.6, -1.4), PW, AMB, .3, 5, 3, .22, NOX))
g.add2('shin', tube([k, k.lerp(q_, .5) + Vector((0, 0, .3)), q_, q_.lerp(f, .5), f + UP * .8], [1.0, 1.05, .7, .6, .7], NOX, 9, 9, 1, (1, 0, 0))); two(g, 'shin', scythe([tuple(k + Vector((0, 1.8, -1.0))), tuple(k.lerp(q_, .3) + Vector((.1, 0, -1.4))), tuple(q_ + Vector((.1, 1.0, -.9))), tuple(q_ + Vector((0, -.8, .4)))], [.8, 1.6, 1.2, .05], (1, 0, 0), .9, (PW, PWL, AMB), -1, 6)); g.add2('shin', armor([[(3.7, 10.6, -4.6), (4.7, 11.2, -5.0), (5.8, 10.6, -4.2)], [(4.0, 8.2, -2.6), (4.8, 8.0, -3.4), (6.0, 8.2, -2.2)], [(4.4, 5.0, 1.2), (4.95, 4.8, .8), (5.6, 5.0, 1.4)]], (4.8, 8, 2), PWL, AMB, .28, 4, 3, .2, None)); g.add2('shin', spike(q_ + Vector((0, .2, .3)), (0, .7, 1), 3.6, .7, PWL)); two(g, 'shin', organs([(k + Vector((.95, -.4, 0)), (1, 0, -.2), .44), (k.lerp(q_, .6) + Vector((.8, 0, 0)), (1, 0, -.2), .3)], CYA))
for d in ((-.4, -1), (.45, -1), (.05, 1)): D = Vector((d[0], 0, d[1])).normalized(); g.add2('shin', tube([f + UP * .9, f + D * 1.4 + UP * .8, f + D * 2.4 + UP * .4], [.75, .7, .46], PW, 7, 4)); g.add2('shin', claw(f + D * 2.2 + UP * .45, D, 1.8, .44, AMB, .22))
# a tail to turn with
TL = Limb([(0, 16.4, 1.6), (0, 14.4, 5.4), (0, 12.6, 9.4), (0, 13.6, 14.0), (0, 17.0, 17.4)], [1.4, 1.1, .85, .6, .1], (1, 0, 0), 1, 9); g.add('tailA', skin_(TL, 0, .55, 7, NOX), 'c'); g.add('tailB', skin_(TL, .5, 1, 7, NOX), 'c'); [g.add('tailA' if a < .5 else 'tailB', s) for a in (.08, .22, .36, .52, .66, .8) for s in plate_(TL, a, a + .12, 120, 1.06, .3, PW, AMB, 8, .22)]
one(g, 'tailB', scythe([(0, 14.6, 15.2), (0, 18.0, 18.0), (0, 22.4, 17.8), (0, 25.4, 14.4)], [.8, 1.7, 1.4, .05], (1, 0, 0), .4, (PW, PWL, AMB), -1, 7, CYA, .1))
out['Paragon'] = g

boss = pathlib.Path(__file__).parent / 'creatures_xeno_boss.py'
if 'try' not in sys.argv or 'Axiom' in sys.argv: exec(compile(boss.read_text(), boss.name, 'exec'))
SIZES = dict(Mercurial=37, Paragon=46, Axiom=66)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
