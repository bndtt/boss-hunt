"""The Big Dig's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_dig1.py [-- look back JackHamster]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from dig_kit import *
from dig_kit import _t, _shape
out = {}
BG = (.40, .66, .92)

# ------------------------------------------------------------------ Jack Hamster: has been told to make one hole. Is at number four thousand
h = Asset('JackHamster').seg('drill', (0, 2.4, -1.7)).seg('bit', (0, 2.2, -1.7), 'drill').seg('body', (0, 4.0, .9), 'drill').seg('head', (0, 6.9, .8), 'body').seg('pack', (0, 5.6, 3.0), 'body').seg('chips', (0, 0, -1.7)).seg2('cheek', (1.5, 7.9, -.6), 'head').seg2('ear', (1.5, 10.6, 1.0), 'head')
FUR, FURD, PEACH, NOSE = _t('#b8602c', '#ffb468'), _t('#84401c', '#d88040'), _t('#d4a47c', '#fff0d8'), _t('#c85c64', '#ffb0a8')
h.add('body', blob([ball((0, 5.0, 1.3), (2.55, 2.9, 2.35), FUR), ball((0, 4.8, .1), (1.9, 2.2, 1.7), PEACH), ball((1.75, 3.5, .7), (1.15, 1.2, 1.3), FUR), ball((-1.75, 3.5, .7), (1.15, 1.2, 1.3), FUR), ball((0, 3.6, 3.5), .55, PEACH)], .2, 1000, 2))
h.add('head', blob([ball((0, 8.9, .8), (2.75, 2.35, 2.35), FUR), ball((0, 8.1, -.9), (1.5, 1.2, 1.3), PEACH), ball((0, 10.0, -.7), (.62, 1.0, 1.1), PEACH)], .18, 900, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    h.add('cheek' + sg, blob([ball((q * 2.0, 7.75, -.6), (1.6, 1.45, 1.6), PEACH), ball((q * 2.5, 8.3, .3), (1.1, 1.1, 1.2), FUR)], .17, 420, 2)) # full of gravel. You never know
    h.add('head', ball((q * 1.12, 9.35, -1.5), (.46, .54, .34), INKD, rot(0, -q * 22, 0), 2), 'c'); h.add('head', ball((q * 1.0, 9.58, -1.84), .15, '#ffffff', None, 1), 'g'); h.add('head', tube([(q * .55, 9.95, -1.85), (q * 1.2, 10.2, -1.72), (q * 1.8, 10.08, -1.3)], [.1, .2, .08], FURD, 5, 4))
    h.add('head', box((q * .22, 7.3, -2.12), (.4, .62, .2), IVORY, rot(8, 0, 0), .05)); [h.add('head', tube([(q * .75, 8.2 + d * .2, -2.0), (q * 2.6, 8.45 + d * .75, -2.2), (q * 3.7, 8.3 + d * 1.3, -1.7)], [.045, .04, .01], CREAM, 3, 4)) for d in (0, 1)]
    h.add('ear' + sg, ball((q * 1.55, 11.2, 1.1), (.95, 1.0, .34), FUR, rot(0, -q * 18, -q * 16), 2)); h.add('ear' + sg, ball((q * 1.55, 11.2, .92), (.64, .7, .26), NOSE, rot(0, -q * 18, -q * 16), 2))
    m = rot(0, 0, 90); h.add('head', ball((q * 2.95, 9.1, .8), (.72, 1.25, 1.2), SIGN, None, 2), 'c'); h.add('head', ring(1.12, .24, TAR, (q * 2.62, 9.1, .8), m, 16, 5)); h.add('head', ball((q * 3.5, 9.1, .8), (.3, .55, .52), CREAM, None, 1))
    h.add('body', tube([(q * 2.1, 6.3, .9), (q * 3.05, 5.5, -.2), (q * 2.35, 6.0, -1.5)], [.72, .62, .5], FUR, 9, 6)); h.add('body', ball((q * 2.2, 6.15, -1.75), (.62, .5, .55), NOSE, None, 2))
    h.add('body', blob([tube([(q * 1.7, 2.75, .6), (q * 1.55, 2.62, -.8), (q * 1.5, 2.72, -2.5)], [.52, .5, .42], NOSE, 8, 5, .8), ball((q * 1.5, 2.8, -2.5), (.6, .42, .5), NOSE)], .13, 240, 1))
h.add('head', ball((0, 8.55, -2.15), (.34, .26, .26), NOSE, None, 2), 'c'); h.add('head', tube([(-2.95, 9.2, .8), (-2.6, 10.7, .75), (0, 11.55, .7), (2.6, 10.7, .75), (2.95, 9.2, .8)], [.2, .24, .3, .24, .2], SIGN, 6, 14, 1, V3), 'c')
D = (0, 0, -1.7)
h.add('drill', lathe([(.55, 2.0), (.9, 2.15), (.9, 2.6), (1.15, 2.75), (1.2, 3.1), (1.0, 3.3)], MACH, 14, D, None, 30), 'c'); h.add('drill', lathe([(1.0, 3.2), (1.12, 3.5), (1.12, 5.0), (.95, 5.4), (.6, 5.7), (.6, 6.2), (.02, 6.3)], TEAL, 14, D, None, 32), 'c')
for y in (3.75, 4.2, 4.65): h.add('drill', ring(1.12, .13, TEALD, (0, y, -1.7), None, 14, 4))
h.add('drill', rod((-2.1, 2.45, -1.9), (2.1, 2.45, -1.9), .24, STEEL, 7), 'c'); h.add('drill', rod((-2.9, 6.1, -1.7), (2.9, 6.1, -1.7), .26, STEEL, 7), 'c'); h.add('drill', ball((0, 6.1, -1.7), (.75, .55, .7), MACH, None, 2), 'c')
for q in (1, -1): h.add('drill', rod((q * 1.5, 6.1, -1.7), (q * 3.05, 6.1, -1.7), .4, TAR, 8))
h.add('bit', lathe([(.44, 2.4), (.44, 1.7), (.6, 1.6), (.6, 1.35), (.4, 1.25), (.36, .7)], STEEL, 8, D, None, 30), 'c'); h.add('bit', box((0, .36, -1.7), (.95, .75, .34), STEEL, None, 0, 1.0), 'c'); h.add('bit', plate([(-.48, 0), (.48, 0), (.3, -.5), (-.3, -.5)], .26, STEEL, None, (0, .52, -1.7)), 'c')
h.add('pack', box((0, 5.7, 4.2), (3.3, 3.5, 1.7), MACH, None, .3), 'c'); adds(h, 'pack', hazard((0, 4.55, 5.07), 2.6, .6, rot(0, 180, 0), (TAR, CREAM), 7)); h.add('pack', lathe([(.02, 0), (.62, 0), (.62, .22), (.5, .26), (.02, .22)], CREAM, 14, (.75, 6.4, 5.0), rot(90, 0, 0), 30)); h.add('pack', box((.88, 6.5, 5.27), (.1, .55, .06), SIGN, rot(0, 0, -35)))
for x in (-.95, -.5, -.05): h.add('pack', box((x, 6.4, 5.06), (.2, 1.1, .1), TAR))
h.add('pack', rod((-1.1, 7.2, 4.4), (-1.1, 8.3, 4.6), .24, TARL, 7));
h.add('pack', tube([(1.3, 4.4, 4.6), (3.2, 3.6, 4.6), (4.2, 3.4, 2.2), (3.6, 4.2, -.4), (2.0, 4.9, -1.7), (.9, 4.9, -1.75)], [.22] * 4, ORNG, 6, 20)) # the hose
q_ = random.Random(3)
for i in range(9): a = i / 9 * math.tau + q_.uniform(-.2, .2); r = q_.uniform(1.3, 2.7); s = q_.uniform(.45, .95); h.add('chips', rock((math.cos(a) * r, s * .3, -1.7 + math.sin(a) * r), (s, s * .8, s), (CONC, CONCD, OCHRE)[i % 3], i, 9))
out['JackHamster'] = h

# ------------------------------------------------------------------ Inchworm: measures everything twice. It is always exactly one Inchworm long
w = Asset('Inchworm'); LK, WD, A0, FQ = 4.0, 3.1, 46.0, [-1, -.66, -.33, 0, .33, .66, 1]; dr = lambda t: Vector((0, math.sin(math.radians(t)), -math.cos(math.radians(t))))
TH = [A0 * f for f in FQ]; GR = 1.35; H_ = GR + LK * sum(math.sin(math.radians(t)) for t in TH[4:]) # the ends stand this far above the ground
C0 = Vector((0, H_, 0)); MID = {3: C0}; FRT = {3: C0 + dr(0) * LK / 2}; BCK = {3: C0 - dr(0) * LK / 2}
for i in (2, 1, 0): BCK[i] = FRT[i + 1]; FRT[i] = BCK[i] + dr(TH[i]) * LK; MID[i] = (BCK[i] + FRT[i]) / 2
for i in (4, 5, 6): FRT[i] = BCK[i - 1]; BCK[i] = FRT[i] - dr(TH[i]) * LK; MID[i] = (BCK[i] + FRT[i]) / 2
w.seg('link3', tuple(C0))
for i in (2, 1, 0): w.seg(f'link{i}', tuple(BCK[i]), f'link{i + 1}')
for i in (4, 5, 6): w.seg(f'link{i}', tuple(FRT[i]), f'link{i - 1}')
w.seg('head', tuple(FRT[0]), 'link0').seg('feetF', tuple(FRT[0]), 'link0').seg('feetB', tuple(BCK[6]), 'link6').seg2('pen', (.9, FRT[0].y + 3.4, FRT[0].z - .9), 'head')
RULE, EDGE = _t('#c88008', '#ffcc2c', .34), _t('#9c5c08', '#e8a824')
for i in range(7):
    m = rot(TH[i], 0, 0); c = MID[i]; W = lambda x, y, z, c=c, m=m: c + m @ Vector((x, y, z)); sg = f'link{i}'
    w.add(sg, box(tuple(c), (WD, .56, LK * .97), RULE, m, .1), 'c'); w.add(sg, box(tuple(W(0, -.3, 0)), (WD * .94, .1, LK * .9), EDGE, m))
    F = []
    for k in range(10):
        z = LK * (-.42 + .84 * k / 9); L_ = .95 if k in (0, 9) else .8 if k % 3 == 0 else .5
        for q in (1, -1): F.append([W(q * WD * .475, .3, z - .06), W(q * WD * .475, .3, z + .06), W(q * (WD * .475 - L_), .3, z + .06), W(q * (WD * .475 - L_), .3, z - .06)])
    w.add(sg, _shape(outward(F, W(0, -50, 0)), INKD)); w.add(sg, digits(str(i + 1), W(0, .28, 0), 2.5, m @ rot(90, 0, 0), SIGN if i % 2 == 0 else INKD, .6, .17, .05))
    for J, on in ((BCK[i], i <= 3), (FRT[i], i >= 3)): # hinges, each on the link that turns
        if on: w.add(sg, tube([J - Vector((WD * .54, 0, 0)), J + Vector((WD * .54, 0, 0))], [.52, .52], BRASS, 10, 1, 1, V3), 'c'); [w.add(sg, ball(tuple(J + Vector((q * WD * .55, 0, 0))), (.18, .34, .34), ORNGD, None, 1)) for q in (1, -1)]
for sg, J, zs in (('feetF', FRT[0], (-1.0, .15, 1.3)), ('feetB', BCK[6], (-.8, .7))):
    w.add(sg, box((0, J.y - .28, J.z + sum(zs) / len(zs)), (1.9, .5, zs[-1] - zs[0] + .7), EDGE, None, .1))
    for z in zs:
        for q in (1, -1): w.add(sg, tube([(q * .8, J.y - .3, J.z + z), (q * 1.45, J.y - .45, J.z + z), (q * 1.6, .55, J.z + z)], [.26, .26, .3], RULE, 7, 4)); w.add(sg, blob([ball((q * 1.6, .36, J.z + z - .26), (.44, .36, .62), ORNG), ball((q * 1.6, .62, J.z + z + .08), (.4, .46, .38), ORNG)], .1, 130, 1)); w.add(sg, box((q * 1.6, .09, J.z + z - .22), (.86, .18, 1.16), TAR))
HC = FRT[0] + Vector((0, 1.75, -.9)); HP = lambda x, y, z: tuple(HC + Vector((x, y, z)))
w.add('head', blob([ball(tuple(HC), (2.0, 1.75, 1.6), RULE, None, 3), ball(HP(0, -.75, -.9), (1.35, .85, 1.0), CREAM, None, 3)], .16, 700, 2), 'c')
for q, sg in ((1, 'R'), (-1, 'L')): # spectacles, or it would be out by a hair
    w.add('head', ball(HP(q * .86, .42, -1.32), (.72, .74, .3), CREAM, rot(0, -q * 12, 0), 2)); w.add('head', ball(HP(q * .78, .36, -1.58), (.3, .36, .16), INKD, rot(0, -q * 12, 0), 2), 'c'); w.add('head', ball(HP(q * .72, .52, -1.72), .11, '#ffffff', None, 1), 'g'); w.add('head', ring(.84, .13, SIGN, HP(q * .88, .42, -1.44), rot(0, -q * 12, 0) @ rot(90, 0, 0), 18, 5), 'c'); w.add('head', tube([HP(q * 1.66, .5, -1.2), HP(q * 2.0, .5, -.3), HP(q * 1.9, .3, .3)], [.09] * 3, SIGN, 5, 4))
    b, e = Vector(HP(q * .75, 1.45, -.1)), Vector(HP(q * 1.9, 4.6, -.6)); w.segs['pen' + sg]['pivot'] = tuple(b); d = (e - b).normalized(); mm = turn_to(d); col = SKYB if q > 0 else SIGN # a carpenter's pencil for each hand it does not have
    w.add('pen' + sg, lathe([(.27, 0), (.27, 2.5)], col, 6, tuple(b), mm, 20)); w.add('pen' + sg, lathe([(.27, 2.5), (.1, 3.1), (.02, 3.1)], PINE, 6, tuple(b), mm, 20)); w.add('pen' + sg, lathe([(.1, 3.08), (.02, 3.35)], INKD, 6, tuple(b), mm, 20)); w.add('pen' + sg, lathe([(.3, -.1), (.3, .3), (.02, .3)], BRASS, 6, tuple(b), mm, 20))
w.add('head', tube([HP(-.24, .5, -1.62), HP(0, .62, -1.7), HP(.24, .5, -1.62)], [.1, .1, .1], SIGN, 5, 4)); w.add('head', tube([HP(-.62, -.62, -1.72), HP(0, -.92, -1.9), HP(.62, -.62, -1.72)], [.05, .11, .05], INKD, 5, 7))
matte(w, (RULE, EDGE)); resize(w, list(w.order), 1.2, (0, 0, 0), (0, 0, 0)); out['Inchworm'] = w

# ------------------------------------------------------------------ Mixed Feelings: laughs, cries and rages in turn. What comes out is always concrete
c = Asset('MixedFeelings').seg('frame', (0, 2.6, .6)).seg('drum', (0, 7.2, 0), 'frame').seg('slop', (0, 11.4, 0), 'drum').seg('wheels', (0, 2.4, 1.6)).seg('caster', (0, 1.2, -4.0)).seg('crank', (-6.2, 7.2, .2), 'frame')
JOY, SAD, RAGE = _t('#cc8408', '#ffdc4c'), _t('#1c68b4', '#70c8fc'), _t('#a41c24', '#ff6450')
PRF = [(1.3, 2.7), (2.6, 3.1), (3.8, 4.1), (4.6, 5.5), (4.95, 7.2), (4.8, 8.7), (4.3, 10.0), (3.5, 11.2), (3.0, 11.9)]
DR = gores(PRF, 3, [JOY, SAD, RAGE], (0, 0, 0), None, 12, None, math.radians(-60), 60) # one third for each mood; joy looks forward first
adds(c, 'drum', DR, 'c'); tr = tree_of(*DR); c.add('drum', lathe([(1.5, 2.9), (1.2, 2.2), (.02, 2.2)], TARL, 14, (0, 0, 0), None, 30))
c.add('drum', lathe([(2.95, 11.7), (3.3, 11.9), (3.35, 12.3), (3.05, 12.5), (2.7, 12.3), (2.6, 11.4), (2.4, 10.6), (.02, 10.6)], STEEL, 24, (0, 0, 0), None, 40), 'c')
for i in range(3): a = math.radians(60 + i * 120); c.add('drum', tube([(math.sin(a) * r * 1.01, y, -math.cos(a) * r * 1.01) for r, y in PRF], [.2] * 9, CREAM, 5, 14, 1, (math.cos(a), 0, math.sin(a)))) # the seams
OV = lambda x, y, rx, ry, n=16: [(x + math.cos(t) * rx, y + math.sin(t) * ry) for t in [i / n * math.tau for i in range(n)]]
def face(yaw, parts):
    L_ = Look((0, 7.2, 0), yaw, 0)
    for kind, col, lift, *a in parts: c.add('drum', paint(a[0], L_, tr, col, lift, 1.0) if kind == 'p' else stroke(a[0], a[1], L_, tr, col, lift, 12), 'm')
WHT, MOUTH, TONG, TEAR = _t('#d8c8b0', '#fffaf0'), _t('#3c0c1c', '#7c1c30'), _t('#d0485c', '#ff98a0'), _t('#8cd0f0', '#e4faff')
MO = [(-2.3, -.5), (-1.2, -.72), (0, -.8), (1.2, -.72), (2.3, -.5), (1.95, -1.7), (1.1, -2.6), (0, -2.9), (-1.1, -2.6), (-1.95, -1.7)]
face(0, [('p', WHT, .1, OV(q * 1.45, 1.35, .95, 1.2)) for q in (1, -1)] + [('p', INKD, .2, OV(q * 1.3, 1.25, .5, .72)) for q in (1, -1)] + [('p', WHT, .28, OV(q * 1.3 + .16, 1.6, .17, .2, 8)) for q in (1, -1)] + [('p', MOUTH, .1, MO), ('p', TONG, .18, [(-1.2, -2.2), (-.6, -1.85), (0, -1.75), (.6, -1.85), (1.2, -2.2), (.7, -2.65), (0, -2.82), (-.7, -2.65)]), ('p', WHT, .18, [(-1.9, -.68), (0, -.92), (1.9, -.68), (1.7, -1.1), (0, -1.35), (-1.7, -1.1)])] + [('s', INKD, .12, [(q * .7, 2.95), (q * 1.5, 3.3), (q * 2.3, 2.9)], [.1, .22, .1]) for q in (1, -1)])
face(120, [('p', WHT, .1, OV(q * 1.5, 1.1, 1.0, 1.1)) for q in (1, -1)] + [('p', INKD, .2, OV(q * 1.4, .75, .55, .66)) for q in (1, -1)] + [('p', WHT, .28, OV(q * 1.4 + .2, 1.1, .2, .22, 8)) for q in (1, -1)] + [('s', INKD, .12, [(q * .55, 2.95), (q * 1.4, 2.6), (q * 2.5, 1.95)], [.12, .24, .1]) for q in (1, -1)] + [('s', INKD, .12, [(-1.5, -2.2), (-.8, -1.35), (0, -1.1), (.8, -1.35), (1.5, -2.2)], [.12, .24, .28, .24, .12])] + [('p', TEAR, .2, [(q * 2.0 + math.sin(t) * .5 * (1 if math.cos(t) < .2 else max(0, 1 - math.cos(t)) * 1.1), -1.1 + math.cos(t) * .85) for t in [i / 12 * math.tau for i in range(12)]]) for q in (1, -1)])
face(240, [('p', WHT, .1, [(q * .5, .9), (q * 2.5, 1.75), (q * 2.4, .5), (q * 1.6, .05), (q * .8, .2)]) for q in (1, -1)] + [('p', INKD, .2, OV(q * 1.35, .72, .4, .42, 12)) for q in (1, -1)] + [('s', INKD, .14, [(q * .3, 1.0), (q * 1.4, 1.75), (q * 2.8, 2.7)], [.36, .42, .16]) for q in (1, -1)] + [('p', MOUTH, .1, [(-2.0, -1.1), (0, -.9), (2.0, -1.1), (2.2, -2.3), (0, -2.1), (-2.2, -2.3)])] + [('p', WHT, .18, [(x - .34, -1.52), (x + .34, -1.52), (x + .34, -1.14), (x - .34, -1.14)]) for x in (-1.5, -.75, 0, .75, 1.5)] + [('p', WHT, .18, [(x - .34, -2.1), (x + .34, -2.1), (x + .34, -1.68), (x - .34, -1.68)]) for x in (-1.5, -.75, 0, .75, 1.5)])
SL = [(0, 11.9, 0, (2.7, .8, 2.7)), (.4, 12.8, -.2, (1.8, 1.0, 1.7)), (-.3, 13.7, .2, 1.15), (.15, 14.5, 0, .65)] + [(math.cos(a) * 2.9, 12.2, math.sin(a) * 2.9, .72) for a in (.3, 1.5, 2.8, 4.1, 5.2)]
c.add('slop', puffs(SL, .24, 900, WET, None, 2, CONCD), 'c')
for a, L in ((.3, 1.7), (1.5, 1.0), (2.8, 2.2), (4.1, 1.3), (5.2, 1.9)): P = [(math.cos(a) * r, y, math.sin(a) * r) for r, y in ((2.8, 12.3), (3.5, 12.1), (3.62 + .16 * L, 12.0 - L * .5), (3.7 + .3 * L, 12.0 - L))]; c.add('slop', tube(P, [.5, .48, .3, .42], WET, 7, 7), 'c')
TW = Vector((1.5, 13.0, .5)); d = Vector((.55, 1, .25)).normalized(); c.add('slop', rod(TW, TW + d * 1.2, .13, STEEL, 6), 'c'); c.add('slop', rod(TW + d * 1.1, TW + d * 2.7, .3, PINE, 8)) # somebody's trowel
# the frame: a yoke on an axle, and one small wheel in front that decides where to
for q in (1, -1):
    c.add('frame', girder([(q * 2.6, 2.6, .8), (q * 5.0, 3.6, .5), (q * 5.7, 5.4, .1), (q * 5.75, 7.4, 0)], [.9, .95, 1.0, 1.25], [.8, .7, .6, .7], TEAL, 8, (0, 0, 1)), 'c'); put(c, 'frame', pin((q * 5.5, 7.2, 0), .75, 1.0, TARL))
c.add('frame', box((0, 2.55, .9), (6.4, .9, 1.9), TEAL, None, .15), 'c'); c.add('frame', girder([(0, 2.6, .4), (0, 2.8, -2.0), (0, 2.5, -4.0)], [1.2, .9, .9], [.8, .7, .7], TEAL, 5), 'c');
c.add('frame', box((6.7, 6.2, .2), (1.5, 2.7, 2.6), MACH, None, .22), 'c'); [c.add('frame', box((7.48, 5.5 + i * .42, .2), (.08, .2, 1.7), TAR)) for i in range(4)]; c.add('frame', rod((6.8, 7.5, .9), (6.8, 8.9, 1.2), .24, TARL, 7)) # the motor
c.add('wheels', rod((-4.6, 2.4, 1.6), (4.6, 2.4, 1.6), .3, STEEL, 8), 'c')
for q in (1, -1):
    c.add('wheels', lathe([(1.5, -.75), (2.15, -.72), (2.4, -.4), (2.4, .4), (2.15, .72), (1.5, .75)], TAR, 20, (q * 4.5, 2.4, 1.6), rot(0, 0, 90), 30)); c.add('wheels', lathe([(.02, -.9), (1.35, -.9), (1.6, -.72), (1.6, .72), (1.35, .9), (.02, .9)], ORNG, 14, (q * 4.5, 2.4, 1.6), rot(0, 0, 90), 30), 'c'); c.add('wheels', lathe([(.02, -1.15), (.5, -1.1), (.55, -.8), (.55, .8), (.5, 1.1), (.02, 1.15)], CREAM, 8, (q * 4.5, 2.4, 1.6), rot(0, 0, 90), 30))
    for k in range(5): a = k / 5 * math.tau; c.add('wheels', ball((q * 5.38, 2.4 + math.cos(a) * 1.05, 1.6 + math.sin(a) * 1.05), .2, TARL, None, 1))
c.add('caster', lathe([(.02, -.5), (.6, -.5), (1.05, -.45), (1.2, -.2), (1.2, .2), (1.05, .45), (.6, .5), (.02, .5)], TAR, 14, (0, 1.2, -4.0), rot(0, 0, 90), 30)); [c.add('caster', ball((q * .5, 1.2, -4.0), (.14, .5, .5), CREAM, None, 1)) for q in (1, -1)]; [c.add('frame', box((q * .78, 1.8, -4.0), (.2, 1.6, .8), TEALD)) for q in (1, -1)]
c.add('crank', ring(1.5, .2, SIGN, (-6.5, 7.2, 0), rot(0, 0, 90), 20, 5), 'c'); [c.add('crank', strut((-6.5, 7.2, 0), (-6.5, 7.2 + math.cos(a) * 1.5, math.sin(a) * 1.5), .22, SIGN)) for a in (0, 2.094, 4.189)]; c.add('crank', rod((-6.5, 8.7, 0), (-7.6, 8.7, 0), .26, TAR, 7))
matte(c, (JOY, SAD, RAGE)); out['MixedFeelings'] = c
finish(out, dict(JackHamster=12.5, Inchworm=25, MixedFeelings=15.5), sys.argv, BG)
