"""Leviathan Trench's first three.   sh tools/blender.sh creatures_trench1.py [-- look back Gloomfang | -- try Gloomfang]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from trench_kit import *
from trench_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Gloomfang: its teeth are too long for its mouth, so it can never close it
g = Asset('Gloomfang').seg('body', (0, 10.5, -1.5)).seg('head', (0, 10.6, -4.2), 'body').seg('jaw', (0, 9.4, -4.8), 'head').seg('lure', (0, 14.6, -6.0), 'head').seg('bodyB', (0, 11.6, 5.0), 'body').seg('bodyC', (0, 7.4, 11.0), 'bodyB').seg('tail', (0, 8.4, 16.6), 'bodyC').seg2('fin', (2.3, 9.6, -1.6), 'body')
SC = [P3('#141c4c', '#3448a0', '#6c88e0'), P3('#101640', '#283888', '#4c68c0'), P3('#0c3050', '#18708c', '#48b0b4')]; SK, SKD, SKL = _t('#141c4c', '#3448a0'), _t('#0c1030', '#20307c'), _t('#2c3c84', '#7c94dc')
BD = Limb([(0, 10.4, -5.2), (0, 12.6, -1), (0, 12.4, 4.0), (0, 8.4, 8.6), (0, 6.8, 13.2), (0, 9.4, 18.0), (0, 13.0, 21.2)], [2.9, 3.0, 2.7, 2.2, 1.7, 1.05, .4], (1, 0, 0), 1.0, 14)
for sg, a, b, rows, per, sz in (('body', 0, .36, 8, 10, 1.75), ('bodyB', .34, .58, 6, 10, 1.6), ('bodyC', .56, .8, 7, 8, 1.3), ('tail', .78, 1, 5, 6, .85)):
    g.add(sg, skin_(BD, a, b, 6, SK)); g.add(sg, scales(BD, a + .005, b - .015, rows, per, sz, lambda i, j: 2 if (i * 2 + j) % 5 == 0 else (i + j) % 2, SC, -128, 128, .16, 3))
    adds(g, sg, belly(BD, a + .005, b - .002, max(3, rows - 1), 46, 180, 1.03, (_t('#54649c', '#b4c4e4'), _t('#2c3868', '#6c7cb4'))))
    us = [a + (b - a) * (i + .5) / 4 for i in range(4)]; one(g, sg, organs(flank(BD, us, 118, lambda u: .40 - .2 * u), LIME) + organs([(p, n, r * .55, 1.2, t) for p, n, r, _, t in flank(BD, us, 84, lambda u: .40 - .2 * u)], LIMEL))
# a torn sail down its back and one below its tail
SAIL = (MB('#1c2860', '#2c60b4', '#54c0b8'), MB('#1c2860', '#2c60b4', '#54c0b8'))
def crest(sg, us, h, at=0, lean=.9, light=.0):
    P = [ring_at(BD, u, math.radians(at), .9) for u in us]; T = [p + (out_at(BD, u, math.radians(at)) + BD.frame(u)[0] * lean) * h(i) for i, (p, u) in enumerate(zip(P, us))]
    one(g, sg, fin(P, T, SAIL, SKD, .13, .34, lambda i: Vector((0, .3, .1)) * h(i) * .1, 3, light=(LIMEL, .12) if light else None))
crest('body', [.1 + .043 * i for i in range(7)], lambda i: 3.0 + 1.1 * math.sin(i * .6), light=1); crest('bodyB', [.36 + .043 * i for i in range(6)], lambda i: 3.5 - .28 * i, light=1); crest('bodyC', [.6 + .045 * i for i in range(5)], lambda i: 2.4 - .2 * i); crest('bodyC', [.62 + .045 * i for i in range(5)], lambda i: 1.5 + .35 * i, 180)
T0 = BD.pos(.95); TT = [T0 + Vector((0, 6.2, 2.2)), T0 + Vector((0, 5.2, 4.2)), T0 + Vector((0, 2.9, 4.4)), T0 + Vector((0, 1.2, 3.6)), T0 + Vector((0, -.8, 4.6)), T0 + Vector((0, -2.8, 4.9)), T0 + Vector((0, -4.6, 3.8))]; one(g, 'tail', fin([T0 + Vector((0, .5 - .16 * i, 0)) for i in range(7)], TT, SAIL, SKD, .13, .22, light=(LIMEL, .15)))
# long rays for arms
FB = [(2.4, 10.2, -2.4), (2.55, 9.9, -1.9), (2.6, 9.5, -1.5), (2.55, 9.1, -1.1), (2.4, 8.7, -.8)]; FT = [(10.4, 13.6, -4.4), (11.0, 10.4, -2.0), (10.2, 7.2, .2), (8.2, 4.6, 1.8), (5.6, 3.2, 2.4)]
two(g, 'fin', fin(FB, FT, SAIL, SKD, .2, .42, (0, 1.0, .5), 4, light=(LIMEL, .2)))
# the head, thrown back so that the jaw has room
HM, HA, HS = rot(24, 0, 0), Vector((0, 10.8, -4.6)), 1.22; H, X = head_of(g, 'head', HM, HA, HS)
VH = [[(0, .9, -7.3), (.5, .85, -7.2), (.85, .4, -7.1), (.9, 0, -7.0), (.7, -.25, -6.9), (0, 0, -6.9)], [(0, 1.8, -6.3), (.8, 1.65, -6.2), (1.35, .95, -6.1), (1.5, .1, -6.0), (1.25, -.4, -5.9), (0, 0, -5.9)], [(0, 2.4, -4.6), (1.0, 2.25, -4.5), (1.7, 1.5, -4.4), (2.05, .3, -4.3), (1.75, -.5, -4.1), (0, .1, -4.2)],
      [(0, 3.0, -2.5), (1.25, 2.9, -2.4), (2.3, 2.1, -2.2), (2.7, .4, -2.1), (2.25, -.75, -1.9), (0, .1, -2.0)], [(0, 3.3, -.2), (1.4, 3.1, 0), (2.6, 2.0, .2), (3.0, .1, .3), (2.4, -1.3, .4), (0, -.4, .2)], [(0, 2.8, 2.2), (1.3, 2.6, 2.3), (2.2, 1.4, 2.4), (2.4, -.3, 2.4), (1.8, -1.6, 2.3), (0, -1.4, 2.0)]]
X(carved(VH, [SK, SKL, GUMS, SKD], lambda i, j: 2 if j == 4 else 1 if j == 3 else 3 if j == 0 else 0, 24))
m = rot(0, -44, 0) @ rot(0, 0, 26); H(glare((1.98, 1.4, -3.5), m, 1.5, 1.5, LIME, LIMEL)); H(tube([(.5, 2.2, -5.2), (1.5, 2.5, -4.0), (2.5, 2.7, -2.4), (3.4, 3.5, -.2)], [.12, .42, .5, .04], SKL, 5, 7, .7, (0, 1, 0), 24))
for x, z, L, r_ in ((.5, -6.8, 2.6, .24), (1.2, -5.8, 3.8, .3), (1.55, -4.6, 1.7, .22), (1.75, -3.7, 2.2, .24), (2.0, -2.7, 1.2, .2)): H(fang((x, -.15, z), (.1, -1, -.12), L, r_, back=(0, 0, .45)), mt='c')
H(organs([((2.72, .2, -1.0 + .8 * i), (1, -.05, -.1), .3 - .05 * i) for i in range(3)], LIMEL)); H(locks([((2.6, 1.6, .8), (.9, .5, 1), (.4, .6, -.6), 2.8, 1.5, .02, 0), ((2.9, .4, .7), (1, 0, .9), (.4, .4, -.8), 3.0, 1.6, .02, 2), ((2.6, -.8, .8), (.9, -.5, .8), (.4, .3, -.8), 2.4, 1.4, .02, 1)], SC))
X(lathe([(.02, .2), (1.5, .2), (2.3, -.6)], GUMS, 9, (0, -.9, -1.6), rot(-90, 0, 0), 20))
for k, z, c in ((2.0, -2.5, LIME), (1.35, -2.2, LIMEL)): X(ring(k, .2, c, (0, -.9, z), rot(90, 0, 0), 12, 4, squash=.6), mt='g')
X(lathe([(.02, 0), (.75, .1), (.02, .5)], LIME, 7, (0, -.9, -1.8), rot(-90, 0, 0), 20), mt='g')
JM = rot(-52, 0, 0); at_j = lambda sh: moved(moved(sh, JM, (0, -.4, 0), 1, (0, -.4, .6)), HM, HA, HS)
VJ = [[(0, -.5, -8.0), (.5, -.35, -7.9), (.6, -.9, -7.8), (0, -1.2, -7.5)], [(0, -.6, -6.6), (1.35, -.3, -6.4), (1.45, -1.1, -6.2), (0, -1.8, -6.0)], [(0, -.6, -4.0), (1.9, -.3, -3.9), (2.0, -1.3, -3.8), (0, -2.2, -3.6)], [(0, -.5, -.8), (2.5, -.3, -.6), (2.5, -1.5, -.5), (0, -2.2, -.4)]]
Jw = lambda s, mt='m': (g.add('jaw', at_j(s), mt), g.add('jaw', mirror(at_j(s)), mt)); g.add('jaw', at_j(carved(VJ, [SKD, GUMS, SK], lambda i, j: 1 if j == 0 else 2 if j == 1 else 0, 24)))
for x, z, L, r_ in ((.35, -7.6, 1.5, .2), (1.05, -7.1, 5.6, .36), (1.4, -6.1, 1.6, .22), (1.6, -5.2, 2.8, .26), (1.8, -4.1, 1.4, .2), (2.0, -3.1, 1.9, .22)): Jw(fang((x, -.4, z), (.12, 1, -.1), L, r_, back=(0, 0, .5)), 'c')
for s, mt in organs([((1.75 + .12 * i, -1.0, -5.2 + 1.3 * i), (1, -.3, -.1), .26) for i in range(4)], LIME): Jw(s, mt)
g.add('jaw', at_j(tube([(0, -.5, -1.0), (0, .0, -3.4), (0, .3, -5.6)], [1.1, .9, .1], _t('#641c44', '#cc5c84'), 7, 6, .4, (1, 0, 0))))
for q in (1, -1): g.add('jaw', at_j(tube([(q * .3, -1.4, -7.0), (q * .7, -2.6, -6.2), (q * 1.3, -3.6, -4.4), (q * 2.2, -3.8, -2.6)], [.16, .12, .1, .06], SKL, 4, 7))); g.add('jaw', at_j(ball((q * 2.2, -3.8, -2.5), .26, LIMEL, None, 1)), 'g')
# what everybody follows
LP = [(0, 14.0, -5.6), (0, 18.6, -5.0), (0, 20.8, -9.6), (0, 18.6, -14.2)]; g.add('lure', tube(LP, [.3, .2, .15, .12], SKL, 5, 12, 1, (1, 0, 0))); LQ = Vector((0, 17.7, -14.6))
g.add('lure', lathe([(.02, 1.5), (.5, 1.1), (.85, .2), (.7, -.6), (.02, -1.2)], LIMEL, 7, tuple(LQ), None, 30), 'g'); g.add('lure', locks([(LQ + Vector((math.cos(a) * .4, .7, math.sin(a) * .4)), (math.cos(a), -.7, math.sin(a)), (math.cos(a), .6, math.sin(a)), 2.6, .7, -.3, i % 3, .3) for i, a in enumerate([k / 7 * math.tau for k in range(7)])], SC))
out['Gloomfang'] = g

# ------------------------------------------------------------------ Emberfist: a mantis shrimp hits so fast that the water in front of its fists burns
e = Asset('Emberfist').seg('body', (0, 6, 3)).seg('chest', (0, 6.6, .6), 'body').seg('head', (0, 12.2, -4.4), 'chest').seg2('eye', (1.3, 14.2, -6.0), 'head').seg2('paddle', (1.9, 12.6, -6.4), 'head').seg2('arm', (2.9, 9.4, -3.0), 'chest').seg2('fist', (6.4, 13.6, -3.6), 'arm').seg('belly', (0, 5.0, 7.6), 'body').seg('tail', (0, 5.0, 13.2), 'belly')
BRZ, BRZL, BRZD = _t('#6c3410', '#d08840'), _t('#985020', '#f0b468'), _t('#381c14', '#8c4c28'); PET, PETL, PETD = _t('#0c4450', '#2c9c98'), _t('#1c6c70', '#6cd0bc'), _t('#082c38', '#1c6470'); OX, OXL = _t('#4c1420', '#a83440'), _t('#782430', '#d8605c')
SP = Limb([(0, 13.0, -5.0), (0, 11.6, -2.6), (0, 8.0, -.4), (0, 5.4, 3.6), (0, 4.6, 8.4), (0, 4.7, 13.0), (0, 5.8, 16.4)], [2.0, 2.5, 2.9, 3.0, 2.9, 2.6, 1.9], (1, 0, 0), 1.22, 14)
for sg, a, b in (('chest', 0, .42), ('body', .38, .58), ('belly', .55, .82), ('tail', .79, 1)): e.add(sg, skin_(SP, a, b, 5, OX)); adds(e, sg, belly(SP, a + .01, b, max(3, int((b - a) * 16)), 62, 180, 1.02, (OXL, OX)))
for sg, a, b, k, cc in (('chest', .13, .25, 1.16, BRZL), ('chest', .23, .345, 1.13, BRZ), ('chest', .33, .45, 1.10, BRZL), ('body', .42, .54, 1.1, BRZ), ('belly', .52, .635, 1.09, BRZL), ('belly', .62, .735, 1.08, BRZ), ('belly', .72, .835, 1.07, BRZL), ('tail', .82, .95, 1.06, BRZ)):
    adds(e, sg, plate_(SP, a, b, 104, k, .16, cc, PETL if cc is BRZ else PET, 10, .26, saw=.2))
    if a > .3:
        for q in (1, -1): w_ = math.radians(q * 100); e.add(sg, spike(ring_at(SP, b - .02, w_, k + .02), out_at(SP, b, w_) + SP.frame(b)[0] * 1.1 - UP * .3, 2.4, .55, IVO, 5))
    one(e, sg, organs([(ring_at(SP, b - .05, math.radians(w_), k + .13), out_at(SP, b, math.radians(w_)), .36 if w_ else .5, 1.6, SP.frame(b)[0]) for w_ in (0, 40, -40)], FORGE))
# the tail: a fan of blades
TE = SP.pos(.97)
for i, (x, y, L, w_) in enumerate(((0, .5, 6.6, 2.0), (2.4, .2, 6.2, 1.7), (4.6, -.3, 5.2, 1.5))):
    for q in ((1, -1) if x else (1,)):
        d = Vector((q * x * .34, .62 - .14 * i, 1)).normalized(); O = [(-.3 * w_, 0), (.3 * w_, 0), (.62 * w_, L * .55), (.3 * w_, L * .86), (0, L), (-.3 * w_, L * .86), (-.62 * w_, L * .55)]; m = along(d, (q * .2, 1, 0)); e.add('tail', plate(O, .5, (PET, PETL, PET)[i], m, tuple(TE + Vector((q * x * .3, y, .2))), .5, 20)); e.add('tail', plate([(a_ * .3, .6 * L + b_ * .3 * L) for a_, b_ in ((-1, 0), (0, -1), (1, 0), (0, 1))], .62, FORGE, m, tuple(TE + Vector((q * x * .3, y, .2)))), 'g')
        for s_ in (-.3, .3): e.add('tail', spike(TE + Vector((q * x * .3, y, .2)) + m @ Vector((s_ * w_, L * .84, 0)), d, 1.5, .3, IVO, 4))
# six legs like spears
for nm, z, x, zf in (('A', .2, 7.4, -3.4), ('B', 2.8, 8.0, 2.2), ('C', 5.4, 7.4, 8.0)):
    h = Vector((2.6, 4.8, z)); e.seg2('leg' + nm, tuple(h)); K, F_ = Vector((x * .66, 7.6, z + (zf - z) * .5)), Vector((x + 1.4, 0, zf))
    e.add2('leg' + nm, tube([h, h.lerp(K, .5) + UP * .3, K], [1.0, .95, .75], OXL, 8, 5)); e.add2('leg' + nm, tube([K, K.lerp(F_, .45) + Vector((.5, .3, 0)), F_], [.86, .62, .05], BRZL, 7, 6)); e.add2('leg' + nm, ball(tuple(K), .92, PET, None, 1)); e.add2('leg' + nm, spike(K + UP * .5, (.35, 1, .3), 1.6, .4, IVO)); two(e, 'leg' + nm, organs([(K.lerp(F_, .3) + Vector((.5, .3, -.62)), (.2, .3, -1), .3)], FORGE))
# the head: a mask with a horn, eyes on stalks, two paddles like banners
HM, HA, HS = rot(4, 0, 0), Vector((0, 12.6, -4.8)), 1.12; H, X = head_of(e, 'head', HM, HA, HS)
MH = [[(0, .1, -4.4), (.3, 0, -4.2), (.35, -.5, -4.0), (0, -.8, -3.8)], [(0, 1.2, -3.2), (1.3, .7, -2.8), (1.5, -.6, -2.6), (0, -1.5, -2.7)], [(0, 2.2, -1.2), (2.0, 1.4, -.8), (2.2, -.7, -.7), (0, -2.0, -1.0)], [(0, 2.4, 1.2), (2.2, 1.5, 1.5), (2.3, -.8, 1.5), (0, -2.0, 1.0)]]
X(carved(MH, [BRZ, OXL, PET], lambda i, j: 1 if j == 2 else 2 if i == 0 else 0, 24)); X(tube([(0, 2.0, -1.4), (0, 2.6, -3.4), (0, 3.6, -5.2), (0, 5.6, -6.2)], [1.0, .7, .45, .04], BRZL, 6, 7, .8, (1, 0, 0), 24)); H(tube([(.7, 1.9, -2.4), (1.9, 2.3, -1.4), (2.9, 3.2, .6), (3.2, 4.8, 2.6)], [.3, .55, .5, .04], PETL, 5, 8, .7, (0, 1, 0), 24))
H(tube([(.9, -1.0, -3.0), (1.5, -1.9, -3.8), (1.0, -3.2, -4.2), (.2, -3.8, -3.8)], [.5, .6, .4, .05], IVO, 6, 6, .7)); X(ball((0, -1.6, -3.0), (.9, .7, .5), FORGE, None, 1), mt='g')
for i in range(3): H(tube([(.7 + .4 * i, -1.6, -1.6), (1.6 + .6 * i, -3.0, -3.4 + .3 * i), (1.1 + .5 * i, -4.4, -4.8 + .5 * i), (.5 + .5 * i, -5.6, -3.8 + .5 * i)], [.34, .3, .24, .04], OXL, 5, 6))
EC = Vector((2.7, 16.4, -7.4)); e.add2('eye', tube([(1.2, 13.9, -5.8), (2.0, 15.0, -6.6), tuple(EC)], [.6, .5, .7], OXL, 7, 4, 1, V3)); two(e, 'eye', globe(EC, 1.6, FORGE, FORGEL, rot(-4, -14, 14), PET) + lid(EC, 1.6, BRZ, rot(-4, -14, 0), 24, 66, 14, edge=PETL)); e.add2('eye', spike(EC + Vector((.5, 1.5, .4)), (.35, 1, .5), 1.8, .45, IVO))
PB = [(1.9, 13.4, -6.6), (2.3, 12.9, -6.7), (2.4, 12.3, -6.7), (2.2, 11.8, -6.6)]; PT = [(7.0, 19.4, -5.6), (8.8, 17.2, -6.2), (9.0, 14.4, -6.8), (7.2, 12.0, -7.0)]; two(e, 'paddle', fin(PB, PT, (MB('#0c4450', '#2c9c98', '#ec9438'), MB('#0c4450', '#2c9c98', '#d87820')), BRZL, .22, .16, (.3, .4, 0), 4, side=(0, 0, -1), light=(FORGEL, .2)))
e.add2('paddle', tube([(2.6, 12.4, -7.6), (6.6, 14.8, -10.0), (10.2, 20.0, -9.0), (11.4, 24.6, -4.0)], [.22, .17, .12, .05], OXL, 4, 11))
# arms folded like a boxer's, and what glows is the water that has not cooled yet
SH, EL = Vector((2.9, 9.4, -3.0)), Vector((6.9, 14.0, -3.4)); AR = tube([SH, SH.lerp(EL, .5) + Vector((.6, -.5, .3)), EL], [1.5, 1.7, 1.2], PET, 9, 6); e.add2('arm', AR); e.add2('arm', ball(tuple(EL), 1.45, BRZ, None, 2))
for s in lames(EL + Vector((-.3, -.1, .1)), (1.7, 1.8, 1.7), (-70, 120), (74, -10), 2, (BRZL, BRZ), PETL, 1.05): e.add2('arm', s)
for i in range(3): p = SH.lerp(EL, .3 + .24 * i) + Vector((.9, -.9, 0)); e.add2('arm', spike(p, (1, -.6, .1), 1.7, .4, IVO))
FC = Vector((5.5, 8.6, -9.0)); e.add2('fist', tube([EL, EL.lerp(FC, .4) + Vector((.5, .7, -.7)), FC + Vector((0, 1.0, .8))], [1.1, 1.35, 1.7], PETL, 9, 6))
CL = blob([ball(tuple(FC), (2.5, 3.2, 2.5), BRZ, rot(-28, 0, 0)), ball(tuple(FC + Vector((0, -1.7, -.9))), (2.1, 2.2, 2.1), BRZ), ball(tuple(FC + Vector((0, 1.9, .9))), (1.9, 1.9, 1.9), BRZD)], .34, 300, 2); CL.hard = 20; CL.color = BRZ; e.add2('fist', CL)
e.add2('fist', veins(CL, 16, 4, .95, .24, FORGE, 5, lambda p, n: n.z < .25), 'g'); e.add2('fist', veins(CL, 9, 2, .7, .16, FORGEL, 9, lambda p, n: n.z < -.3), 'g')
for a_ in (-1, 0, 1): e.add2('fist', spike(FC + Vector((a_ * 1.2, -.9 - .4 * abs(a_), -2.6)), (a_ * .3, -.35, -1), 1.7, .75, IVO, 5))
e.add2('fist', tube([FC + Vector((1.2, -3.0, -.4)), FC + Vector((1.0, -4.4, -.4)), FC + Vector((.2, -5.8, -1.6))], [.6, .5, .04], IVO, 6, 5))
out['Emberfist'] = e

# ------------------------------------------------------------------ Nightmantle: hangs in the dark like a cloak that nobody is wearing. Whoever comes closer sees the lining
n = Asset('Nightmantle').seg('body', (0, 12, 0)).seg('hood', (0, 15.6, .4), 'body').seg('hoodB', (0, 21.2, 4.0), 'hood').seg2('ear', (3.2, 17.6, .8), 'hood').seg('beak', (0, 9.6, -2.6), 'body').seg2('cloak', (2.0, 14.0, 1.8), 'body').seg2('hem', (7.0, 15.0, .2), 'cloak').seg2('cloakB', (1.2, 11.6, 1.8), 'body').seg2('hemB', (4.4, 7.4, .2), 'cloakB')
WIN, WINL, WIND = _t('#440a1c', '#901c34'), _t('#701828', '#c4484c'), _t('#2c0818', '#6c1830'); LIN, LINL = _t('#2c1048', '#74308c'), _t('#4c1c6c', '#a858b8'); CIR = _t('#8878b0', '#e8dcf4')
HD = Limb([(0, 9.6, -.4), (0, 13.4, -.8), (0, 17.4, .4), (0, 21.2, 3.4), (0, 23.4, 7.6), (0, 23.0, 11.0)], [3.0, 4.1, 3.7, 2.5, 1.2, .06], (1, 0, 0), 1.08, 16)
n.add('body', skin_(HD, 0, .32, 5, WIN, 16)); n.add('hood', skin_(HD, .28, .64, 5, WIN, 16)); n.add('hoodB', skin_(HD, .61, 1, 5, WIN, 12))
for sg, a, b in (('hood', .34, .46), ('hood', .44, .56), ('hood', .54, .665), ('hoodB', .645, .755), ('hoodB', .74, .83)): adds(n, sg, plate_(HD, a, b, 96 if a < .5 else 104, 1.03, .2, WIN if a in (.34, .54, .74) else WIND, WINL, 10, .2, saw=.34)) # the hood is folded in rings, each with a torn edge
for sg, us in (('hood', (.36, .45, .55)), ('hoodB', (.66, .75, .83))):
    for u in us: p, o_, t = ring_at(HD, u, 0, 1.0), out_at(HD, u, 0), HD.frame(u)[0]; n.add(sg, tube([p, p + o_ * 1.7 + t * .4, p + o_ * 2.6 + t * 1.9], [.6, .42, .03], CIR, 5, 4, 1, (1, 0, 0)))
one(n, 'hood', organs([(ring_at(HD, u, math.radians(q * a), 1.2), out_at(HD, u, math.radians(q * a)), .34) for u, a in ((.42, 118), (.52, 120), (.62, 122)) for q in (1, -1)], BLUE))
# two fins that steer it
EB = [(2.9, 20.0, 2.0), (3.3, 19.0, 1.6), (3.5, 18.0, 1.4), (3.5, 17.0, 1.4)]; ET = [(7.6, 24.6, 7.4), (9.6, 21.8, 6.4), (9.8, 18.8, 5.4), (8.0, 16.2, 4.4)]; two(n, 'ear', fin(EB, ET, (MB('#4c0c20', '#a83050', '#cc6cb0'), MB('#2c0818', '#7c1c38', '#c45c80')), WINL, .32, .3, (0, .5, -.5), 4, side=(0, 0, -1), light=(BLUEL, .24)))
# two eyes, the largest any animal has
EY = Vector((2.55, 13.4, -3.6)); EM = rot(0, -22, 0); both(n, 'body', globe(EY, 2.0, BLUE, BLUEL, EM @ rot(0, 0, 12), WIND) + lid(EY, 2.0, WIN, EM, 26, 70, 16, edge=WINL)); both2(n, 'body', tube([(.3, 13.6, -4.7), (1.5, 15.2, -5.2), (3.4, 16.4, -4.6), (5.6, 17.8, -2.4)], [.3, .62, .6, .04], WINL, 6, 8, .8, (0, 1, 0)))
both2(n, 'body', tube([(4.0, 14.8, -2.6), (4.5, 12.8, -2.6), (3.6, 11.2, -3.6), (1.6, 10.6, -4.2)], [.3, .7, .75, .3], WIN, 7, 8))
# the mouth in the middle of the arms
MC, MM = Vector((0, 9.0, -3.0)), rot(-78, 0, 0); n.add('beak', ring(1.95, .62, LINL, tuple(MC + MM @ Vector((0, .5, 0))), MM, 14, 6)); n.add('beak', lathe([(.02, .2), (1.9, .2), (1.9, 0), (.02, 0)], PIT, 12, tuple(MC), MM)); n.add('beak', lathe([(.02, .7), (.7, .45), (.95, .3), (.02, .2)], BLUE, 8, tuple(MC), MM), 'g')
for i in range(9): a = i / 9 * math.tau; o_ = MM @ Vector((math.cos(a), 0, math.sin(a))); n.add('beak', fang(MC + o_ * 1.8 + MM @ Vector((0, .9, 0)), -o_ * .7 + MM @ Vector((0, .8, 0)), 1.25, .3, CIR, tuple(MM @ Vector((0, -.5, 0)))), 'c')
# the cloak: arms with a skin between them, spread open towards whoever stands in front
CO, CI = MB('#4c0c20', '#9c2440', '#dc6c64'), MB('#3c1260', '#8436a4', '#cc84dc', .22)
CC = Vector((0, 13.4, 2.4))
def arm(a, u): # u = 0 at the head, 1 at the joint, 2 at the tip
    r_ = lerp_list([2.4, 7.4, 14.6], u / 2) * (1.0 + .06 * math.cos(math.radians(a * 3))); b = math.radians(a + 9 * max(0, u - 1) ** 2 * (1 if a > -20 else 0)); return CC + Vector((math.cos(b) * r_, math.sin(b) * r_ * .9, -.4 - 6.2 * (r_ / 14.6) ** 1.7))
nrm = lambda a: Vector((math.cos(math.radians(a + 60)) * .8, math.sin(math.radians(a + 60)) * .8, -.8)).normalized() # they lean to one side, or from the front they would be dots
for sg, hm, AN in (('cloak', 'hem', (40, 13, -14)), ('cloakB', 'hemB', (-10, -40, -68, -94))):
    for v0, seg_ in ((0, sg), (1, hm)):
        B0, B1 = [arm(a, v0) for a in AN], [arm(a, v0 + 1) for a in AN]; mid = [(arm(a, v0 + .5) - (arm(a, v0) + arm(a, v0 + 1)) / 2) for a in AN]; two(n, seg_, fin(B0, B1, (CI, CO), None, .1, .05 if not v0 else .3, lambda i, mid=mid: mid[i], 4, .08, side=(0, 0, -1)))
        for i, a in enumerate(AN):
            if a in (-10, -94): continue
            ax = Vector((0, 0, .15)); n.add2(seg_, tube([arm(a, v0 + u) + ax for u in (0, .33, .66, 1)], [.78, .7, .6] if not v0 else [.62, .44, .08], WINL, 7, 7, 1, (0, 0, 1)))
            for k in range(3): # what the lining is set with
                u = v0 + ((.42, .68, .94) if not v0 else (.2, .46, .72))[k]; p = arm(a, u); L = (2.0 + .4 * k if not v0 else 2.8 - .5 * k); n.add2(seg_, spike(p, nrm(a), L, .4, CIR, 5), 'c'); n.add2(seg_, lathe([(.02, 0), (.24, .3), (.02, 1.0)], BLUEL, 4, tuple(p + nrm(a) * (L - .35)), turn_to(nrm(a))), 'g')
            if v0: d = (arm(a, 2) - arm(a, 1.85)).normalized(); two(n, hm, [(lathe([(.02, -1.4), (.5, -.6), (.62, .2), (.02, 1.6)], BLUEL, 6, tuple(arm(a, 2)), turn_to(d), 30), 'g')])
            two(n, seg_, organs([(arm(a, v0 + u) + Vector((0, 0, .7)), (0, 0, 1), .36) for u in (.3, .75)], BLUE))
n.add('body', lathe([(3.1, 9.6), (3.8, 11.0), (3.4, 12.2), (2.6, 12.2), (2.4, 9.6)], WIN, 16, (0, 0, -.3), None, 50))
out['Nightmantle'] = n

SIZES = dict(Gloomfang=20, Emberfist=22, Nightmantle=26)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], 'fhqs', BG)
    sys.exit()
finish(out, SIZES, sys.argv, BG)
