"""Xenith's first three.   sh tools/blender.sh creatures_xeno1.py [-- look back Vyrax | -- try Vyrax fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from xeno_kit import *
from xeno_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Vyrax: three legs, four eyes, and jaws that open to the sides like a pair of doors
v = Asset('Vyrax').seg('body', (0, 10.6, 0)).seg('rear', (0, 10.2, 3.4), 'body').seg('neck', (0, 12.2, -4.6), 'body').seg('head', (0, 15.0, -7.6), 'neck').seg2('jaw', (1.9, 14.4, -8.2), 'head').seg2('tail', (.9, 10.6, 8.6), 'rear')
BD = Limb([(0, 11.4, -6.4), (0, 12.4, -3.4), (0, 11.6, .4), (0, 10.2, 4.2), (0, 10.4, 8.8)], [2.0, 3.5, 2.7, 2.0, 1.5], (1, 0, 0), .86, 14)
for sg, a, b in (('body', 0, .56), ('rear', .5, 1)):
    v.add(sg, skin_(BD, a, b, 7, IND), 'c'); adds(v, sg, belly(BD, a + .02, b, 6 if a else 7, 44, 180, 1.03, (_t('#2c3c74', '#7c98dc'), _t('#141c48', '#4458a4'))))
for i, (a, b) in enumerate(((.10, .25), (.22, .36), (.33, .46), (.43, .55), (.60, .71), (.68, .79), (.76, .87))): adds(v, 'body' if i < 4 else 'rear', plate_(BD, a, b, 76, 1.05, .2, CHR, INDD, 10, .16, saw=.16))
one(v, 'body', organs(flank(BD, [.16, .27, .38, .49], 98, .4), LIM)); one(v, 'rear', organs(flank(BD, [.63, .72, .81], 98, .32), LIM))
# quills of glass from its nape to its hips, raised when it hunts
QL = [P3('#0e1034', '#38449c', '#a8dc40'), GL('#58a808', '#b8e44c')]
L1 = [[], []]
for i in range(9):
    u = .08 + .052 * i; h = 5.6 - .42 * abs(i - 2.4)
    for s in (0, 1, -1): A = math.radians(s * 26); n = out_at(BD, u, A); L1[1 if (s == 0 and i % 2 == 0) else 0].append((ring_at(BD, u, A, 1.0), n * .72 + BD.frame(u)[0] * 1.0, n, h * (1 if s == 0 else .66), 1.05, .12, 1 if (s == 0 and i % 2 == 0) else 0, .34))
v.add('body', locks(L1[0], QL)); v.add('body', locks(L1[1], QL), 'g')
# neck and head
NK = Limb([(0, 12.0, -3.8), (0, 13.8, -5.8), (0, 15.2, -7.8)], [2.7, 2.1, 1.7], (1, 0, 0), .9, 12); v.add('neck', skin_(NK, 0, 1, 5, IND), 'c'); [adds(v, 'neck', plate_(NK, a, a + .34, 84, 1.05, .2, CHR, INDD, 9, .16, saw=.16)) for a in (.05, .33, .61)]
HM, HA, HS = rot(-7, 0, 0), Vector((0, 15.3, -8.2)), 1.18; H, X = head_of(v, 'head', HM, HA, HS)
SK = [[(0, .7, -7.6), (.25, .62, -7.5), (.3, .3, -7.4), (.2, .1, -7.3), (0, .1, -7.3)], [(0, 1.35, -5.6), (.85, 1.05, -5.4), (1.25, .35, -5.2), (.9, -.1, -5.2), (0, .1, -5.2)], [(0, 2.0, -3.4), (1.3, 1.7, -3.2), (2.15, .8, -2.8), (1.6, -.1, -2.8), (0, .1, -2.8)], [(0, 2.6, -1.0), (1.6, 2.3, -.7), (3.0, 1.3, -.2), (2.2, 0, -.2), (0, .1, -.4)], [(0, 3.4, 1.8), (1.2, 3.0, 2.0), (2.5, 1.9, 2.2), (1.7, .5, 1.8), (0, -.4, 1.2)], [(0, 5.0, 5.0), (.35, 4.7, 5.0), (.8, 3.9, 4.6), (.5, 3.0, 4.0), (0, 2.6, 3.6)]]
X(carved(SK, [CHR, CHRD, INDD], lambda i, j: 2 if j == 3 else 1 if j == 2 else 0, 24)); H(tube([(.5, 1.35, -6.4), (1.7, 1.95, -3.9), (3.2, 2.7, -1.2), (5.0, 4.2, 1.4), (5.6, 7.2, 3.4)], [.1, .5, .62, .5, .03], INDL, 6, 10, .7, (0, 1, 0), 26), mt='c')
m = rot(0, -40, 0) @ rot(0, 0, 24); H(almond((1.95, 1.15, -3.5), m, 1.35, .72, LIM, LIML)); H(almond((3.0, 1.35, -1.1), rot(0, -58, 0) @ rot(0, 0, 26), .9, .5, LIM, LIML, slit=False))
X(lathe([(.02, .3), (1.3, .3), (1.9, -.8)], INDD, 9, (0, -1.0, -1.0), rot(-90, 0, 0), 20)); X(ring(1.1, .16, LIM, (0, -1.0, -1.35), rot(90, 0, 0), 12, 4), mt='g'); X(lathe([(.02, .9), (.5, .1), (.02, -.2)], LIML, 7, (0, -1.0, -1.3), rot(-90, 0, 0), 30), mt='g'); X(*[fang((math.cos(i / 8 * math.tau) * 1.0, -1.0 + math.sin(i / 8 * math.tau) * 1.0, -1.3), (-math.cos(i / 8 * math.tau), -math.sin(i / 8 * math.tau), -1.2), .9, .18) for i in range(8)], mt='c')
# the doors: each half of the lower jaw hangs from its own cheek
MJ = lambda sh: moved(moved(sh, rot(0, -27, 0), (0, 0, 0), 1, (1.6, -.6, -.4)), HM, HA, HS); J2 = lambda s, mt='m': v.add2('jaw', MJ(s), mt)
JO = [[(1.5, .2, .8), (2.7, .1, .6), (2.9, -1.2, .4), (2.2, -2.4, .4), (1.5, -1.6, .6)], [(1.5, .2, -1.6), (2.7, .1, -1.8), (3.0, -1.4, -1.9), (2.2, -3.0, -1.8), (1.5, -1.8, -1.6)], [(1.2, .1, -4.2), (2.0, 0, -4.4), (2.3, -1.3, -4.6), (1.6, -2.8, -4.6), (1.1, -1.5, -4.2)], [(.75, .0, -6.6), (1.1, 0, -6.8), (1.3, -1.0, -7.0), (.9, -2.1, -7.2), (.6, -1.1, -6.8)], [(.2, -.3, -8.4), (.32, -.3, -8.5), (.36, -.7, -8.7), (.25, -1.1, -8.8), (.15, -.7, -8.5)]]
jw = loft(JO, INDL, 24); J2(jw, 'c'); J2(loft([[(1.5, .06, .4), (1.52, .06, .3), (1.5, -1.6, .3), (1.46, -1.6, .4)], [(1.48, .06, -1.6), (1.5, .06, -1.7), (1.48, -1.8, -1.7), (1.44, -1.8, -1.6)], [(1.14, .01, -4.2), (1.16, .01, -4.3), (1.08, -1.5, -4.3), (1.04, -1.5, -4.2)], [(.70, -.08, -6.4), (.72, -.08, -6.5), (.58, -1.05, -6.5), (.54, -1.05, -6.4)]], _t('#30103c', '#743480'), 30))
[J2(s_, q_) for s_, q_ in organs([((x - .02, -.8, z), (-1, 0, -.15), r_, 1.5, (0, .3, 1)) for z, x, r_ in ((-1.0, 1.46, .5), (-2.6, 1.3, .46), (-4.1, 1.03, .38), (-5.4, .76, .28), (-6.5, .5, .2))], LIM)]
J2(tube([(2.6, -.2, .2), (3.05, -1.0, -2.2), (2.35, -1.2, -4.8), (1.0, -.7, -7.8)], [.2, .34, .28, .04], CHR, 5, 8, .8, (0, 1, 0), 26))
for z, x, y, L in ((-8.0, .35, -.9, 1.5), (-7.0, .7, -1.9, 2.1), (-5.6, 1.0, -2.3, 1.5), (-4.2, 1.35, -2.6, 1.9), (-2.6, 1.7, -2.8, 1.3)): J2(fang((x, y, z), (-1, -.25, -.6), L * .8, .24, back=(0, 0, .3)), 'c')
for z, x, L in ((-6.6, .75, 1.2), (-5.2, 1.05, 1.6), (-3.8, 1.25, 1.1)): J2(fang((x, -.2, z), (-1, -.2, -.6), L * .8, .18), 'c')
# legs: one in front that takes all its weight, two behind that throw it forward
def leg(nm, hip, knee, hock, foot, r, two_=True):
    h, k, q, f = [Vector(x) for x in (hip, knee, hock, foot)]; ad = (lambda sg, s, mt='m': v.add2(sg, s, mt)) if two_ else (lambda sg, s, mt='m': v.add(sg, s, mt)); T, S = 'leg' + nm, 'shin' + nm
    v.seg2(T, hip) if two_ else v.seg(T, hip); v.seg2(S, knee, 'leg' + nm) if two_ else v.seg(S, knee, 'leg' + nm)
    ad(T, tube([h - UP * .2, h.lerp(k, .4) + Vector((r * .1, .2, 0)), k], [r * 1.1, r * 1.25, r * .66], IND, 10, 6, 1, V3 if abs((k - h).z) < 1 else (1, 0, 0)), 'c'); P = [k, k.lerp(q, .5), q, q.lerp(f, .5), f + UP * .7]; ad(S, tube(P, [r * .66, r * .7, r * .5, r * .42, r * .46], IND, 9, 9, 1, (1, 0, 0))); return ad, T, S, h, k, q, f, r
ad, T, S, h, k, q, f, r = leg('B', (2.0, 10.4, 6.4), (5.0, 8.0, 3.2), (5.2, 3.6, 8.2), (5.4, 0, 6.0), 1.75)
[ad(T, s) for s in lames(h.lerp(k, .4) + Vector((.2, .2, 0)), (2.0, 2.4, 2.6), (-85, 95), (70, -30), 3, (CHR, CHRD), INDD, 1.0)]; ad(S, spike(k + Vector((.1, .2, -.4)), (.3, .5, -1), 2.2, .62, CHR)); ad(S, blade([tuple(k.lerp(q, .1) + Vector((.3, 0, .5))), tuple(k.lerp(q, .6) + Vector((.3, .2, 1.4))), tuple(q + Vector((.2, 1.2, 2.8)))], [1.1, 1.3, .05], (1, 0, 0), .3, (IND, CHR, CHRD), 1, n=5)[1])
for sh in blade([tuple(k.lerp(q, .15) + Vector((.2, 0, .4))), tuple(k.lerp(q, .7) + Vector((.2, .5, 1.3))), tuple(q + Vector((.1, 2.0, 3.0)))], [1.2, 1.4, .05], (1, 0, 0), .4, (INDL, CHR, CHRD), 1, n=5): ad(S, sh)
[ad(S, s, mt) for s, mt in organs([(k.lerp(q, .35) + Vector((.95, 0, -.2)), (1, 0, -.2), .3), (k.lerp(q, .65) + Vector((.85, 0, -.1)), (1, 0, -.2), .24)], LIM)]
for d in ((-.55, -1), (.15, -1), (.9, -.75), (.1, 1)): F0 = f; ad(S, tube([F0 + UP * .8, F0 + Vector((d[0], 0, d[1])) * 1.1 + UP * .75, F0 + Vector((d[0], 0, d[1])) * 1.8 + UP * .4], [.7, .62, .46], INDD, 6, 4)); ad(S, claw(F0 + Vector((d[0], 0, d[1])) * 1.6 + UP * .42, (d[0], 0, d[1]), 1.7, .42, CHR, .2))
ad, T, S, h, k, q, f, r = leg('F', (0, 11.2, -4.6), (0, 6.6, -1.6), (0, 3.0, -4.0), (0, 0, -5.2), 2.2, False)
[v.add(T, x if e > 0 else mirror(x)) for e in (1, -1) for x in lames(h + Vector((.3, -.6, .5)), (2.5, 3.0, 2.6), (-85, 95), (74, -46), 3, (CHR, CHRD), INDD, 1.0)]
v.add(S, spike(k + Vector((0, .2, .5)), (0, .5, 1), 3.0, .8, CHR)); GR = [[(x * 1.0, y, z + abs(x) * .55) for x in (-1.25, -.5, .5, 1.25)] for y, z in ((6.3, -3.0), (4.6, -4.2), (2.6, -5.1), (1.2, -5.7))]; v.add(S, armor(GR, (0, 3.6, -1), CHR, INDD, .24, 4, 3, .2, None)); [v.add(S, s, mt) for s, mt in organs([((0, y, z), (0, .1, -1), .34, 1.5, (0, 1, .3)) for y, z in ((5.4, -4.05), (4.0, -4.9), (2.7, -5.45))], LIM)]
for d in ((-1, -.55), (-.42, -1), (.42, -1), (1, -.55), (0, 1)): v.add(S, tube([f + UP * .9, f + Vector((d[0], 0, d[1])) * 1.4 + UP * .95, f + Vector((d[0], 0, d[1])) * 2.2 + UP * .5], [.95, .82, .58], INDD, 6, 4)); v.add(S, claw(f + Vector((d[0], 0, d[1])) * 2.0 + UP * .55, (d[0], 0, d[1]), 2.2, .55, CHR, .22))
# two tails, two blades
TP = [(.7, 10.4, 7.8), (2.4, 10.6, 10.6), (6.6, 13.4, 12.8), (10.2, 18.0, 11.6)]; TL = Limb(TP, [1.15, .85, .6, .4], (1, 0, .1), 1, 9); v.add2('tail', skin_(TL, 0, 1, 10, IND), 'c'); 
for a in (.1, .27, .44, .61, .78): [v.add2('tail', s) for s in plate_(TL, a, a + .15, 100, 1.05, .3, CHRD, INDD, 7, .2)]
[v.add2('tail', s, mt) for s, mt in scythe([(10.0, 17.4, 11.8), (11.4, 20.8, 9.8), (10.6, 24.4, 6.4), (7.0, 26.6, 3.0)], [1.0, 2.1, 1.8, .05], (.35, .1, .9), .36, (INDL, CHR, CHRD), 1, 9, LIM, .1)]
out['Vyrax'] = v

# ------------------------------------------------------------------ Dawnbearer: it lives on one leg, wound up like a spring, and carries its young through the dark as lights
d = Asset('Dawnbearer').seg('coilA', (0, 1.4, 0)).seg('coilB', (0, 4.0, 0)).seg('coilC', (0, 6.6, 0)).seg('body', (0, 9.0, .4)).seg('head', (0, 19.0, -.6), 'body').seg2('horn', (1.9, 15.6, 2.6), 'body').seg2('lampA', (6.4, 26.0, 2.2), 'horn').seg2('lampB', (12.0, 27.0, .6), 'horn').seg2('arm', (2.7, 15.2, -.4), 'body').seg('child', (0, 11.6, -6.0), 'body')
AUB, AUBL, AUBD = enamel('#1c1040', '#5c3898'), enamel('#30186c', '#7c54c0'), enamel('#100828', '#382068'); GLD, GLDD = _t('#8c4c0c', '#f0b048'), _t('#5c300c', '#b8782c')
SPR = lambda t: Vector((math.cos(t * math.tau) * (3.0 - .3 * t), 1.05 + 2.75 * t, math.sin(t * math.tau) * (3.0 - .3 * t)))
CL = Limb([SPR(i / 8) for i in range(-1, 26)], [1.0, 1.15, 1.2, 1.15, 1.05], (0, 1, 0), 1, 10)
for sg, a, b in (('coilA', 0, .37), ('coilB', .33, .70), ('coilC', .66, 1)):
    d.add(sg, skin_(CL, a, b, 13, AUB, 10), 'c'); N = 14; W = lambda i, w_, k=1.05: ring_at(CL, a + (b - a) * i / N, math.radians(w_), k)
    d.add(sg, _shape([facing([W(i, lo), W(i, hi), W(i + 1, hi), W(i + 1, lo)], out_at(CL, a + (b - a) * (i + .5) / N, math.radians((lo + hi) / 2))) for i in range(N) for lo, hi in ((150, 180), (180, 210))], PRLL)); one(d, sg, organs([(W(2 * i + 1, 180, 1.07), out_at(CL, a + (b - a) * (2 * i + 1) / N, math.pi), .34) for i in range(7)], GLO))
for i in range(5):
    a = math.radians(-90 + 72 * i); D = Vector((math.cos(a), 0, math.sin(a))); d.add('coilA', tube([D * 1.4 + UP * 1.3, D * 3.4 + UP * 1.5, D * 5.2 + UP * .8], [1.2, 1.0, .62], AUBL, 7, 5)); d.add('coilA', claw(D * 4.8 + UP * .85, D, 2.2, .62, PRLL, .32))
d.add('coilA', lathe([(2.6, .3), (2.4, 1.6), (1.2, 2.3), (.02, 2.4)], AUB, 12))
# a body like a bud, pearl outside, night within
TB = Limb([(0, 7.4, .4), (0, 9.4, 1.0), (0, 12.8, 1.4), (0, 16.0, 1.0), (0, 18.4, -.2)], [1.7, 2.9, 3.4, 2.5, 1.5], (1, 0, 0), .94, 14); d.add('body', skin_(TB, 0, 1, 10, AUB), 'c')
for a_, w_, L_, x_ in ((0, 3.6, 12.6, 0), (62, 3.4, 11.8, .7), (-62, 3.4, 11.8, -.7), (122, 3.0, 9.0, 1.2), (-122, 3.0, 9.0, -1.2)):
    R_ = []
    for i in range(6): u = .02 + (.98 if abs(a_) < 100 else .66) * i / 5; w = math.sin(math.pi * min(1, .14 + .80 * i / 5)) * 33 + 3; k = 1.10 + .20 * (i / 5) ** 2; R_.append([ring_at(TB, u, math.radians(a_ + q * w), k - .02 * abs(q)) + (UP * 1.6 + out_at(TB, u, math.radians(a_)) * .9 if i == 5 else UP * 0) for q in (-1, -.5, 0, .5, 1)])
    d.add('body', armor(R_, (0, 13, 1), PRL, GLD, .24, 6, 4, .2, PRLD))
one(d, 'body', organs([(ring_at(TB, .18 + .12 * i, math.pi, 1.04), out_at(TB, .18 + .12 * i, math.pi), .62 - .07 * abs(i - 2), 1.3, UP) for i in range(6)], GLO))
# its face: a mask without a mouth, open at the top like a tulip
rw = lambda y, *p, back=2.0: [(x, y + dy, z) for x, z, dy in p] + [(0, y, back)]
MK = [rw(6.2, (0, -.1, -3.6), (.9, -.5, -1.2), (2.0, -.2, 1.0), (2.5, .5, 2.2), (2.0, 1.2, .6)), rw(4.2, (0, -1.0, -1.5), (1.0, -1.35, -.4), (2.2, -.9, .4), (2.9, .2, .9), (2.3, 1.4, .3)), rw(2.2, (0, -1.7, 0), (1.05, -1.75, 0), (2.3, -1.15, .2), (3.0, .1, .4), (2.4, 1.6, 0)), rw(.8, (0, -2.1, 0), (.75, -2.0, 0), (2.1, -1.3, .2), (2.9, .1, .3), (2.3, 1.6, 0)), rw(-.6, (0, -2.5, 0), (.62, -2.2, 0), (1.85, -1.35, 0), (2.5, .0, .1), (2.0, 1.4, 0)), rw(-2.4, (0, -2.6, 0), (.55, -2.3, 0), (1.3, -1.5, 0), (1.7, -.2, 0), (1.4, 1.0, 0)), rw(-4.6, (0, -2.5, 0), (.2, -2.4, 0), (.45, -2.0, .1), (.6, -1.2, .2), (.4, -.4, .2), back=-.2)]
HM, HA, HS = rot(-10, 0, 0), Vector((0, 19.6, -2.0)), 1.12; H, X = head_of(d, 'head', HM, HA, HS); X(carved(MK, [PRLL, PRLD, AUB], lambda i, j: 2 if j == 4 else 1 if (i == 2 and j == 1) or j == 3 else 0, 30))
m = rot(0, -30, 0) @ rot(0, 0, 24); H(almond((1.55, 1.15, -1.95), m, 1.42, .78, GLO, GLOL)); X(organs([((0, 2.6 - .02 * i + .95 * i, -1.62 + .3 * i), (0, .1, -1), .36 - .06 * i, 1.4, UP) for i in range(3)], GLO))
H(tube([(.3, 0, -2.45), (1.2, .2, -2.3), (2.5, 1.4, -1.35), (3.1, 3.4, -.4), (2.8, 6.2, .1), (2.4, 9.0, .5)], [.14, .26, .32, .34, .3, .03], GLD, 5, 13, 1, (.1, 0, 1), 40))
H(*[tube([(x, y, z), (x * 1.6, y - 1.8, z - .5), (x * 1.7 + .1, y - 4.2 - k, z + .4)], [.2, .14, .03], GLD, 4, 6) for x, y, z, k in ((.2, -4.2, -2.3, 1.6), (.55, -3.4, -1.9, .8), (.9, -2.6, -1.4, 0))]); H(*[t for x, y, z, k in ((.2, -4.2, -2.3, 1.6), (.55, -3.4, -1.9, .8), (.9, -2.6, -1.4, 0)) for t in [ball((x * 1.7 + .1, y - 4.2 - k, z + .4), .26, GLOL, None, 1)]], mt='g')
for i, (x, y, dx, dy, L) in enumerate(((2.7, 2.4, .62, 1, 6.6), (3.0, 1.0, 1, .86, 6.2), (2.9, -.6, 1, .36, 5.0))): D = Vector((dx, dy, .35)).normalized(); P_ = Vector((x, y, .8)); H(scythe([P_ - D * .5, P_ + D * L * .5 + Vector((.5, -.3, .2)), P_ + D * L], [1.0, 1.35, .05], (.2, -.1, -1), .2, (AUB, AUBL, GLD), 1, 5))
# the branches: two crescents of horn over its back, and the young ones hanging from them
HN = Limb([(1.6, 14.6, 2.6), (4.0, 19.6, 4.6), (6.4, 25.6, 3.8), (11.4, 28.0, 1.4), (15.8, 24.6, -.6), (16.6, 19.0, -1.4)], [1.35, 1.1, .9, .7, .48, .05], (0, 0, 1), 1, 9); d.add2('horn', skin_(HN, 0, 1, 18, PRL, 9)); [d.add2('horn', s) for a in (.1, .27, .44, .61) for s in plate_(HN, a, a + .06, 180, 1.05, .16, GLD, GLDD, 8, .3)]
for u, D, L in ((.34, (-.2, 1, .1), 5.0), (.48, (.15, 1, .1), 6.4), (.62, (.6, 1, 0), 5.2), (.76, (1, .75, 0), 3.8)): p = HN.pos(u); D = Vector(D).normalized(); d.add2('horn', tube([p - D * .3, p + D * L * .5 + Vector((.35, 0, .2)), p + D * L], [HN.r(u) * .85, HN.r(u) * .55, .04], PRLL, 6, 5)); two(d, 'horn', organs([(p + Vector((0, 0, -HN.r(u) * 1.1)), (0, 0, -1), .34)], GLO))
def young(sg, u, dr, r):
    p = HN.pos(u); q = p + Vector((0, -HN.r(u) - dr, -.2)); d.add2(sg, tube([p, (p + q) / 2 + Vector((.12, 0, 0)), q], [.14] * 3, GLD, 4, 3)); two(d, sg, bulb(q - UP * 1.6 * r, r, (lambda p, n, u: mix(rgb('#6c4ca8'), rgb('#e4b4d4'), u * .8 + .2 * n[1])), GLO, None, GLD))
young('lampA', .40, .8, 1.35); young('lampA', .52, 3.4, 1.75); young('lampB', .64, 1.2, 1.5); young('lampB', .75, 3.6, 1.3); young('lampB', .88, .8, 1.0)
# two thin arms round the youngest
d.add2('arm', tube([(2.6, 15.2, -.2), (4.6, 13.4, -.6), (5.6, 10.8, -2.4)], [.95, .8, .6], AUBL, 8, 7, 1, V3), 'c'); d.add2('arm', tube([(5.6, 10.8, -2.4), (5.0, 9.8, -4.4), (3.0, 9.8, -6.0)], [.62, .62, .4], PRL, 8, 6)); d.add2('arm', ball((5.6, 10.8, -2.4), .85, GLD, None, 1)); [d.add2('arm', s) for s in lames((2.9, 15.0, -.1), (1.7, 1.9, 1.7), (-80, 90), (74, -20), 2, (PRL, PRLL), GLD, 1.05)]
for P in ([(3.0, 9.8, -6.0), (2.6, 10.8, -7.2), (1.7, 12.4, -7.8)], [(3.0, 9.8, -6.0), (2.3, 9.6, -7.6), (1.1, 10.2, -8.6)], [(3.0, 9.8, -6.0), (2.0, 8.9, -6.8), (.6, 8.8, -7.4)]): d.add2('arm', tube(P, [.4, .32, .05], PRLL, 6, 5))
one(d, 'child', bulb((0, 11.6, -6.0), 1.75, (lambda p, n, u: mix(rgb('#6c4ca8'), rgb('#e4b4d4'), u * .8 + .2 * n[1])), GLO, None, GLD, 6))
out['Dawnbearer'] = d

# ------------------------------------------------------------------ Gyrath: three rings turn inside each other, and in the middle of them something looks at you and never blinks for long
y = Asset('Gyrath'); GC = Vector((0, 17, 0)); y.seg('body', tuple(GC)); [y.seg(n, tuple(GC), 'body') for n in ('eye', 'lidU', 'lidD')]; [y.seg(n, tuple(GC)) for n in ('ringA', 'ringB', 'ringC')]
PLU, PLUL, PLUD = enamel('#2c0830', '#8c2c7c'), enamel('#4c1050', '#b44c9c'), enamel('#180418', '#541c4c'); CPG, CPGD = _t('#94683c', '#fce4b8'), _t('#6c4828', '#d0ac7c')
HK = 1.42; y.add('body', ball(tuple(GC), 4.0, PLUD, None, 3), 'c'); [y.add('body', spike(GC + D * 3.4, D, L * 1.3, 1.1, PLUL, 5)) for D, L in [(Vector((math.cos(a) * .8, math.sin(a) * .8, .75)), 3.6) for a in [k / 6 * math.tau + .5 for k in range(6)]] + [(Vector((0, 0, 1)), 4.6)]]
EY = GC + Vector((0, 0, -2.4)); one(y, 'eye', globe(EY, 3.5, MAG, MAGL, None, None)); y.add('eye', ring(3.5, .4, CPG, tuple(EY + Vector((0, 0, -.6))), rot(90, 0, 0), 18, 5))
# its lids are jaws
def lids(sg, M, up):
    c = Vector((0, 0, -.5)); r = (3.7, 3.6, 4.4); T = lames(c, r, (-30, 210), (88, 13), 3, (PLUL, PLU), CPG, 1.0, None, 16, .1); E_ = lambda a, b, k=1.1: c + Vector((math.cos(math.radians(a)) * math.cos(math.radians(b)) * r[0] * k, math.sin(math.radians(b)) * r[1] * k, -math.sin(math.radians(a)) * math.cos(math.radians(b)) * r[2] * k))
    G = [(s, 'm') for s in T]
    for i, a in enumerate(range(28, 153, 14)): L = (1.3, 2.2, 1.5)[i % 3] * (1 if up else .9); G.append((fang(E_(a, 11), Vector((-math.cos(math.radians(a)) * .25, -1, .28)), L, .3, _t('#a89cb8', '#f4ecf4'), back=(0, 0, 0)), 'c'))
    if up:
        G += flat(scythe([(0, 2.4, -4.6), (0, 4.6, -4.4), (0, 7.6, -2.0), (0, 9.4, 2.6)], [.9, 1.7, 1.5, .05], (1, 0, 0), .5, (CPGD, CPG, CHR), -1, 8, MAG, .1))
        for q in (1, -1): G += flat(scythe([(q * .9, 1.7, -4.6), (q * 2.8, 2.7, -4.0), (q * 5.0, 5.0, -2.0), (q * 5.6, 8.6, .8)], [.6, 1.6, 1.4, .05], (.25 * q, -.5, -1), .4, (CPGD, CPG, CHR), q, 7))
    else:
        G += flat(scythe([(0, 2.4, -4.2), (0, 4.4, -4.4), (0, 7.4, -3.0)], [.8, 1.3, .05], (1, 0, 0), .44, (CPGD, CPG, PLUL), -1, 6))
        for q in (1, -1): G += flat(scythe([(q * 1.2, 1.7, -4.4), (q * 2.9, 3.1, -4.0), (q * 3.6, 6.0, -2.6)], [.5, 1.3, .05], (.25 * q, -.5, -1), .36, (CPGD, CPG, CHR), q, 5))
    for sh, mt in G: y.add(sg, moved(sh, M, tuple(GC), HK), mt)
lids('lidU', rot(24, 0, 0), True); lids('lidD', rot(0, 0, 180) @ rot(22, 0, 0), False)
def orbit(sg, R_, M, w, th, cols, seg, teeth, L, marks, light=MAG):
    out_c, in_c, rim = cols; prof = [(w, 0), (w * .25, th), (-w * .7, th * .8), (-w, th * .34), (-w * .8, 0), (-w, -th * .34), (-w * .7, -th * .8), (w * .25, -th)]
    y.add(sg, hoop(R_, prof, [rim, out_c, in_c, INK, INK, in_c, out_c, rim], M, tuple(GC), seg)); y.add(sg, ring(R_ - w * .86, th * .2, light, tuple(GC), M, seg, 4), 'g'); W = lambda a, r, h=0: GC + M @ Vector((math.cos(a) * r, h, math.sin(a) * r))
    for i in range(teeth):
        a = i / teeth * math.tau; P = [W(a, R_ - w * .2), W(a + L * .4 / R_, R_ + w + L * .30), W(a + L * 1.15 / R_, R_ + w + L * .62)]; one(y, sg, scythe(P, [L * .62, L * .46, .05], M @ UP, th * .9, (in_c, out_c, rim), 1, 5))
    one(y, sg, organs([(W((i + .5) / marks * math.tau, R_ + w * .1, s * th * 1.0), M @ Vector((0, s, 0)), th * .42, 1.8, M @ Vector((-math.sin((i + .5) / marks * math.tau), 0, math.cos((i + .5) / marks * math.tau)))) for i in range(marks) for s in (1, -1)], light))
orbit('ringA', 14.0, rot(-27, 0, 12), 1.5, .85, (CPG, CPGD, CHR), 40, 8, 5.4, 8); orbit('ringB', 11.6, rot(70, 0, 0) @ rot(0, 0, 30), 1.2, .7, (PLUL, PLU, CPG), 36, 6, 4.6, 12); orbit('ringC', 9.3, rot(76, 0, 0) @ rot(0, 0, -38), .95, .6, (CHR, CHRD, CPG), 32, 0, 1, 10)
out['Gyrath'] = y

SIZES = dict(Vyrax=24, Dawnbearer=31, Gyrath=34)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
