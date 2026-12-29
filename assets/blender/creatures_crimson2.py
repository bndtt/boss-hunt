"""The Crimson Pass, the two strongest and the boss.   sh tools/blender.sh creatures_crimson2.py [-- look back ThunderNue | -- try ThunderNue]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from crimson_kit import *
from crimson_kit import _t, _shape
out = {}
BG = (.24, .15, .11)
row = lambda y, *p, back=1.6: [(x, y, z) for x, z in p] + [(0, y, back)] # half an outline at one height, from the middle in front round to the back

# ------------------------------------------------------------------ Thunder Nue: the face of an ape, the limbs of a tiger, a living snake for a tail, and it comes with the storm cloud
n = Asset('ThunderNue').seg('body', (0, 13, 1)).seg('neck', (0, 15, -5.4), 'body').seg('head', (0, 16.2, -9.6), 'neck').seg('jaw', (0, 14.6, -10.6), 'head').seg('mane', (0, 17, -6.6), 'neck').seg('back', (0, 17, 1.5), 'body').seg('tailA', (0, 14.6, 9.4), 'body').seg('tailB', (5.8, 25.0, 14.4), 'tailA').seg('snake', (11.0, 29.8, 4.6), 'tailB').seg('snakeJaw', (11.0, 29.0, 2.6), 'snake')
DK = [P3('#221c4c', '#4c4488', '#8c84c8'), P3('#181438', '#383268', '#6860a0'), P3('#343064', '#6c64ac', '#b4aee4')]; TG = [P3('#a87830', '#ecc478', '#fff0c4'), P3('#986824', '#d8a850', '#f8dc98'), P3('#1c1640', '#3c3470', '#5c5494')]
FUR = DK + TG; DKS, TGS = _t('#221c4c', '#4c4488'), _t('#a87830', '#e4b868'); BLT, BLTL = '#e89810', '#f8c438'
stripe = lambda p, r: 5 if math.sin(p.y * 1.5 + .3 * math.sin(p.z * .5)) > .22 else 3 if r < .6 else 4
bd = blob([ball((0, 14.0, -4.0), (4.0, 4.3, 4.6), DKS), ball((2.7, 13.4, -4.8), (2.2, 3.4, 2.9), DKS), ball((-2.7, 13.4, -4.8), (2.2, 3.4, 2.9), DKS), ball((0, 13.0, 2.4), (3.1, 3.2, 4.8), DKS), ball((0, 13.2, 7.6), (3.2, 3.3, 3.3), DKS), ball((2.4, 12.6, 8.0), (1.9, 2.9, 2.7), DKS), ball((-2.4, 12.6, 8.0), (1.9, 2.9, 2.7), DKS)], .4, 620, 3); n.add('body', bd)
n.add('body', pelt(bd, 165, 1.08, lambda p: (p.x * .08, -.5 if p.y < 13 else -.15, 1), lambda p: 3.0, lambda p, r: 0 if r < .5 else 1 if r < .85 else 2, FUR, 3, lambda p, nr: p.z > -6.6, .26, -.08, .52, .36))
# spikes of cloud down its back, and what lives between them
for sg, zs in (('mane', (-7.6, -6.2, -4.8)), ('back', (-3.0, -1.0, 1.0, 3.0, 5.0, 7.0))):
    for i, z in enumerate(zs): y = 18.0 - .16 * max(0, z + 3) - .05 * z * z * (z < -4) * .4; n.add(sg, locks([((x, y - .35 * abs(x), z), (x * .32, 1, .8), (0, .5, -1), 4.6 - .22 * i - .5 * abs(x), 1.9, -.2, (0, 2, 1)[(i + k) % 3], .4) for k, x in enumerate((-1.8, -.8, .2, 1.0, 1.9))], FUR))
for i, (z, L) in enumerate(((-2.0, 6.4), (.2, 5.6), (2.4, 6.0), (4.8, 4.6))): n.add('back', zig((0, 17.2 - .12 * i, z), (.34 * (1 if i % 2 else -1), 1, .55), L, 1.3, 4, i + 3, (.25, .1, -1), BLT), 'g')
NK = blob([tube([(0, 15.4, -5.0), (0, 16.4, -8.0), (0, 16.4, -10.0)], [3.4, 3.0, 2.6], DKS, 10, 4)], .4, 140, 2); n.add('neck', NK)
def ruff(sg, c, rx, ry, k, L, w, lean, tones, seed, shift=0.0):
    q = random.Random(seed); A = []; c = Vector(c)
    for i in range(k): a = math.radians(-90 + 360 * (i + shift) / k + q.uniform(-4, 4)); o = Vector((math.cos(a), math.sin(a), 0)); up = max(0, o.y); A.append((c + Vector((o.x * rx, o.y * ry, 0)), o + Vector((0, 0, lean + q.uniform(-.1, .1))), Vector((o.x * .3, o.y * .3, -1)), L * (1 + .3 * up) * q.uniform(.85, 1.15), w * q.uniform(.85, 1.15), -.12, tones(q.random()), .36))
    n.add(sg, locks(A, FUR))
ruff('mane', (0, 16.4, -10.4), 2.7, 2.9, 20, 3.8, 1.8, .55, lambda r: 2, 1); ruff('mane', (0, 16.4, -9.0), 3.0, 3.1, 22, 5.4, 2.1, .5, lambda r: 0 if r < .6 else 2, 2, .5); ruff('mane', (0, 16.2, -7.2), 3.4, 3.4, 22, 6.4, 2.4, .5, lambda r: 1 if r < .6 else 0, 3)
[n.add('mane', zig((q * 3.4 * math.cos(a), 16.6 + 3.4 * math.sin(a), -9.4), (q * math.cos(a), math.sin(a), .25), L, 1.1, 4, i + 9, (0, 0, -1), BLT), 'g') for q in (1, -1) for i, (a, L) in enumerate(((.95, 7.6), (.25, 6.4), (-.45, 5.2)))]
# the mask
FA, FS = Vector((0, 16.4, -11.0)), 1.12; FM = rot(-6, 0, 0); at_f = lambda sh: moved(sh, FM, FA, FS); F_ = lambda sh, mt='m': both2(n, 'head', at_f(sh), mt); X = lambda sh, mt='m': n.add('head', at_f(sh), mt)
PO, POD, IND = _t('#b0a090', '#fff8ea'), _t('#90807c', '#dcccb8'), _t('#241c60', '#5044a8')
X(carved([row(3.5, (0, -.7), (.8, -.6), (1.6, -.1), (1.8, .6)), row(2.6, (0, -1.8), (1.0, -1.7), (2.3, -1.0), (2.8, .4)), row(1.7, (0, -2.2), (1.1, -2.7), (2.8, -1.7), (3.4, .4)), row(1.0, (0, -2.1), (.8, -1.7), (2.4, -1.2), (3.3, .4)), row(.2, (0, -2.4), (.8, -1.9), (2.5, -1.7), (3.3, .4)), row(-.4, (0, -3.0), (1.2, -2.9), (2.7, -1.9), (3.1, .4)), row(-1.2, (0, -3.5), (1.4, -3.2), (2.4, -1.9), (2.6, .4)), row(-1.9, (0, -3.2), (1.4, -3.0), (2.2, -1.8), (2.3, .4))], [PO, POD, IND], lambda i, j: 2 if (i == 3 and j in (1, 2)) or (i < 2 and j == 0) else 1 if i == 2 and j < 2 or j == 3 else 0, 24))
n.add('jaw', at_f(carved([row(-2.5, (0, -2.8), (1.3, -2.6), (2.0, -1.6), (2.2, .4)), row(-3.3, (0, -3.1), (1.2, -2.8), (1.8, -1.5), (2.0, .3)), row(-4.2, (0, -2.5), (.8, -2.2), (1.2, -1.2), (1.3, .3))], [PO, POD], lambda i, j: 1 if j > 1 else 0, 24))); X(box((0, -2.2, -.9), (3.6, 1.2, 1.8), INK)); n.add('jaw', at_f(ball((0, -2.45, -1.6), (1.3, .3, 1.0), BLT, None, 1)), 'g')
m = rot(0, -26, 0) @ rot(0, 0, 24); C = Vector((1.62, .72, -1.95)); F_(plate([(-1.06, -.24), (-.2, -.6), (.9, -.4), (1.3, .28), (.2, .5), (-.8, .24)], .4, INK, m, tuple(C))); F_(plate([(-.84, -.18), (-.14, -.42), (.7, -.28), (1.02, .18), (.1, .24)], .4, BLTL, m, tuple(C + m @ Vector((0, 0, -.14)))), 'g'); F_(box(tuple(C + m @ Vector((.0, -.06, -.34))), (.15, .44, .06), INK, m))
F_(tube([(.3, 1.5, -2.9), (1.4, 1.9, -3.0), (2.7, 2.7, -2.0), (3.5, 3.9, -.9)], [.24, .52, .48, .04], IND, 6, 8, .8, (0, 1, 0), 26)); F_(plate([(-.3, -.12), (.14, -.24), (.34, .1), (0, .24)], .3, INK, rot(0, -14, 10), (.52, -.72, -3.36)))
for i, (y, z, L) in enumerate(((.0, -2.35, 1.5), (-.6, -2.55, 1.3), (-1.2, -2.6, 1.0))): F_(tube([(1.9, y, z), (1.9 + L * .6, y + .1 + .12 * i, z + .55), (1.9 + L, y + .4 + .2 * i, z + 1.5)], [.05, .2, .04], IND, 4, 4)) # strokes of ink on its cheeks
for x, z, L, r_ in ((.35, -3.25, .5, .2), (1.15, -3.05, 1.9, .34), (1.75, -2.5, .6, .22)): F_(claw((x, -1.85, z), (.05, -1, -.06), L, r_, IVO, 0, 6))
for x, z, L, r_ in ((.4, -2.7, .5, .2), (1.0, -2.6, 1.5, .3), (1.6, -2.1, .6, .22)): both2(n, 'jaw', at_f(claw((x, -2.55, z), (.05, 1, -.05), L, r_, IVO, 0, 6)))
n.add('jaw', at_f(locks([((x, -4.0, -1.9 + .4 * abs(x)), (x * .3, -1, -.1), (x * .3, 0, -1), 2.6 - .5 * abs(x), .9, .1, 2 if i % 2 else 0, .5) for i, x in enumerate((-1.1, -.55, 0, .55, 1.1))], FUR))); F_(ball((3.35, .4, .5), (.5, .9, .7), POD, rot(0, 0, -12), 1)); F_(ring(.62, .14, GILT, (3.7, -.9, .5), rot(0, 0, 84), 10, 4))
# tiger's legs
def paw(sg, c, k, col=TGS):
    n.add2(sg, blob([ball((c[0], 1.35 * k, c[2] + .3 * k), (1.75 * k, 1.35 * k, 1.9 * k), col)] + [ball((c[0] + dx * k, .82 * k, c[2] - 1.35 * k + .1 * abs(dx)), (.68 * k, .8 * k, 1.05 * k), col) for dx in (-1.4, -.48, .48, 1.4)], .26, 260, 2)); [n.add2(sg, claw((c[0] + dx * k, .95 * k, c[2] - 2.1 * k + .1 * abs(dx)), (dx * .08, 0, -1), 1.7 * k, .34 * k, INKC, .5)) for dx in (-1.4, -.48, .48, 1.4)]
INKC = _t('#1c1640', '#4c4480')
for f, h, kn, an in (('F', (3.3, 13.8, -5.6), (5.0, 7.4, -2.2), (4.9, 2.0, -6.4)), ('B', (2.9, 13.0, 8.0), (4.2, 7.6, 4.0), (3.9, 2.0, 9.4))):
    h, kn, an = Vector(h), Vector(kn), Vector(an); n.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(kn), 'leg' + f)
    L1 = blob([ball(tuple(h + Vector((.3, -.4, 0))), (1.9, 3.0, 2.6), TGS), tube([h, h.lerp(kn, .5) + Vector((.4, 0, .3 if f == 'F' else -.6)), kn], [2.4, 2.1, 1.4], TGS, 10, 5)], .34, 260, 2); n.add2('leg' + f, L1); n.add2('leg' + f, pelt(L1, 78, .8, lambda p: (0, -1, .45), lambda p: 1.4, stripe, FUR, 7, lambda p, nr: nr.x > -.5 and p.y > kn.y + .4, .22, -.08, .56, .32))
    mid = kn.lerp(an, .55) + Vector((0, 0, .3 if f == 'F' else 1.6)); L2 = tube([kn, mid, an], [1.5, 1.15, 1.2], TGS, 9, 6); n.add2('shin' + f, L2); n.add2('shin' + f, pelt(L2, 56, .7, lambda p: (0, -1, .4), lambda p: 1.15, stripe, FUR, 9, lambda p, nr: p.y > 2.6, .2, -.06, .56, .32)); paw('shin' + f, (an.x, 0, an.z - .5), 1.12)
    n.add2('shin' + f, locks([(kn + Vector((dx, .1, .7)), (dx * .4, -.1, 1), (0, 1, .3), 2.6, 1.0, .1, i, .4) for i, dx in enumerate((-.6, .5, 0))], FUR)); n.add2('shin' + f, ring(1.42, .3, GILT, (an.x, 2.9, an.z + .25), rot(8, 0, 0), 14, 5), 'm')
# the snake
JD = [P3('#0c5c4c', '#1ca888', '#6ce4bc'), P3('#0a4444', '#147c74', '#38b8a0'), P3('#a87814', '#ecc04c', '#fff0a8')]; JDS, JDD = _t('#0c5c4c', '#1ca888'), _t('#0a3c40', '#14706c')
TA = Limb([(0, 14.4, 9.0), (-.6, 15.4, 13.4), (2.0, 20.4, 16.0), (7.0, 26.0, 13.6)], [1.7, 1.75, 1.7, 1.6], (1, 0, 0), 1, 11); TB = Limb([(5.4, 24.6, 14.8), (9.0, 28.4, 11.8), (10.8, 30.2, 7.6), (11.0, 29.6, 3.6)], [1.64, 1.6, 1.5, 1.4], (1, 0, 0), 1, 11)
for sg, L, r_ in (('tailA', TA, 10), ('tailB', TB, 8)): n.add(sg, skin(L, 0, 1, 7, JDS, 10)); n.add(sg, scales(L, .02, .94, r_, 9, 1.45, lambda i, j: 2 if (i + j) % 6 == 0 else (i + j) % 2, JD, -180, 180, .16, 3))
HA, HS = Vector((11.0, 29.4, 2.8)), 1.12; HM = rot(-16, 14, 0); at_s = lambda sh: moved(sh, HM, HA, HS); S2 = lambda sg, sh, mt='m': [n.add(sg, at_s(x), mt) for x in (sh, mirror(sh))]
n.add('snake', at_s(carved([[(0, .3, -4.4), (.42, .26, -4.3), (.5, 0, -4.3), (.4, -.24, -4.2), (0, -.26, -4.1)], [(0, .7, -3.4), (.85, .6, -3.3), (1.1, .1, -3.3), (.95, -.36, -3.2), (0, -.3, -3.2)], [(0, 1.15, -1.9), (1.3, 1.05, -1.8), (1.85, .3, -1.7), (1.6, -.45, -1.6), (0, -.35, -1.7)], [(0, 1.35, -.2), (1.4, 1.2, -.1), (2.3, .3, 0), (1.9, -.6, .1), (0, -.5, 0)], [(0, 1.0, 1.2), (.9, .8, 1.2), (1.3, 0, 1.2), (1.0, -.9, 1.2), (0, -.9, 1.2)]], [JDS, JDD, _t('#6c1c30', '#c05060')], lambda i, j: 2 if j == 3 else 1 if j == 0 else 0, 24)))
JM = rot(-26, 0, 0); at_j = lambda sh: at_s(moved(sh, JM, (0, -.1, 0), 1, (0, -.4, .2))); n.add('snakeJaw', at_j(carved([[(0, -.4, -4.0), (.36, -.36, -3.9), (.3, -.62, -3.8), (0, -.7, -3.8)], [(0, -.44, -2.6), (1.0, -.38, -2.5), (.85, -.85, -2.5), (0, -.95, -2.5)], [(0, -.44, -.2), (1.8, -.3, 0), (1.5, -1.0, 0), (0, -1.1, 0)]], [_t('#a87814', '#ecd070'), _t('#6c1c30', '#c05060')], lambda i, j: 1 if j == 0 else 0, 24)))
S2('snake', claw((.55, -.25, -3.7), (.05, -1, -.12), 1.5, .17, IVO, 0))
m = rot(0, -52, 0) @ rot(0, 0, 20); C = Vector((1.42, .78, -2.35)); S2('snake', plate([(-.6, -.1), (-.06, -.36), (.54, -.24), (.76, .16), (0, .28)], .3, INK, m, tuple(C))); S2('snake', plate([(-.44, -.06), (-.04, -.25), (.4, -.16), (.56, .1), (0, .15)], .3, '#e8c818', m, tuple(C + m @ Vector((0, 0, -.13)))), 'g'); S2('snake', tube([(.7, .75, -3.2), (1.35, 1.25, -2.0), (1.9, 1.7, -.3), (2.1, 2.3, 1.2)], [.12, .34, .34, .03], JDD, 5, 6, .8, (0, 1, 0), 26)); S2('snake', locks([((1.9, .3, .4), (1, .3, .9), (0, .8, -.6), 1.9, 1.0, .06, 0), ((1.8, -.3, .4), (1, -.25, .9), (0, .7, -.6), 1.7, .9, .06, 1), ((.7, 1.1, .6), (.4, .8, 1), (0, .8, -.6), 1.6, .8, .06, 2)], JD))
n.add('snakeJaw', at_j(tube([(0, -.4, -2.6), (0, -.2, -4.6), (.3, .1, -5.8)], [.14, .12, .02], _t('#a01c38', '#e8506c'), 4, 4))); n.add('snakeJaw', at_j(tube([(0, -.2, -4.6), (-.3, .1, -5.8)], [.11, .02], _t('#a01c38', '#e8506c'), 4, 2)))
out['ThunderNue'] = n

# ------------------------------------------------------------------ Silk Widow: she dressed for a wedding eight hundred years ago. The web between her hands is still waiting for the guests
w = Asset('SilkWidow').seg('body', (0, 10.5, 1)).seg('belly', (0, 12.6, 5.4), 'body').seg('torso', (0, 14.6, -2.4), 'body').seg('head', (0, 23.8, -3.4), 'torso').seg('hair', (0, 24.4, -1.8), 'head').seg2('arm', (2.7, 21.4, -2.6), 'torso').seg2('fore', (6.4, 19.4, -4.4), 'arm').seg('web', (0, 28.4, -2.4), 'torso')
LS = [('A', -3.0, (8.4, 18.4, -8.4), (15.0, 0, -15.0)), ('B', -1.0, (10.4, 19.6, -3.4), (19.4, 0, -6.0)), ('C', 1.4, (10.4, 19.8, 2.6), (19.6, 0, 5.4)), ('D', 3.4, (8.8, 19.0, 8.6), (15.4, 0, 16.0))]
[w.seg2('leg' + k, (3.0, 10.6, z)) for k, z, _, _ in LS]
BLK, BLKL = _t('#181430', '#5c5684'), _t('#28224c', '#7c74a8'); RO, ROD, ROL = _t('#3c1480', '#8c50d8'), _t('#240c54', '#5c30a0'), _t('#6c3cb8', '#b890f4'); TEA, CRE = _t('#0c5c6c', '#3cb0b4'), _t('#b09c88', '#fff4e0'); SLK, SLKD = '#8c98f8', '#6c70e0'
w.add('body', blob([ball((0, 10.6, .6), (3.8, 2.7, 4.4), BLK), ball((0, 10.4, -3.0), (2.9, 2.2, 2.0), BLK)], .4, 300, 2), 'c'); w.add('body', tube([(0, 11.4, 3.6), (0, 12.2, 5.4)], [1.7, 1.5], BLKL, 9, 2, 1, (1, 0, 0)))
AB = lambda u, v, k=1.0: (math.sin(math.radians(u)) * math.sin(math.radians(v)) * 5.6 * k, 14.2 + math.cos(math.radians(u)) * math.sin(math.radians(v)) * 5.0 * k, 11.6 - math.cos(math.radians(v)) * 7.2 * k)
w.add('belly', ball((0, 14.2, 11.6), (5.6, 5.0, 7.2), BLK, None, 3), 'c')
for i, v in enumerate((34, 58, 84, 112, 138)): w.add('belly', tube([AB(-104 + 26 * j, v + 5 * math.cos(math.radians(-104 + 26 * j)), 1.015) for j in range(9)], [.1] + [.2] * 7 + [.1], GILT, 4, 14, 1, (.1, .2, 1)))
w.add('belly', rune(5, lambda x, y: AB(-x * 11, 72 - y * 8.4, 1.03), 2.6, .13, .12, SLKD, lambda p: Vector(p) - Vector((0, 14.2, 11.6))), 'g'); w.add('belly', [lathe([(.9, 0), (.8, .8), (.02, 1.6)], GILT, 8, (0, 14.0, 18.4), turn_to((0, -.1, 1)), 30)][0])
[w.add('belly', spike(AB(a, v, .98), Vector(AB(a, v)) - Vector((0, 14.2, 11.6)), 1.9, .42, GILT, 5)) for a, v in ((-34, 46), (34, 46), (-42, 74), (42, 74), (-40, 104), (40, 104), (-30, 132), (30, 132))]
# eight legs: lacquer above, a blade below
for i, (k, z, kn, ft) in enumerate(LS):
    r0, kn, ft = Vector((2.8, 10.8, z)), Vector(kn), Vector(ft); cx = r0.lerp(kn, .3) + Vector((0, -.6, 0)); w.add2('leg' + k, tube([r0, cx, kn], [1.35, 1.25, .95], BLK, 8, 6, 1, V3), 'm'); w.add2('leg' + k, ball(tuple(kn), 1.18, GILT, None, 2))
    LL = Limb([r0, cx, kn], [1.35, 1.25, .95], V3); [w.add2('leg' + k, ring(LL.r(u) * 1.12, .2, GILT, tuple(LL.pos(u)), turn_to(LL.frame(u)[0]), 10, 4)) for u in (.4, .48, .78)]
    ow = Vector((kn.x - r0.x, 0, kn.z - r0.z)).normalized(); side = ow.cross(UP); mid = kn.lerp(ft, .42) + ow * 1.9; [w.add2('leg' + k, s) for s in blade([kn, mid, kn.lerp(ft, .78) + ow * .7, ft], [1.5, 2.0, 1.35, .05], side, .42, (BLK, BLKL, ROL), -1, True, .5, 0, 9)]; w.add2('leg' + k, spike(kn + UP * .5, ow * .55 + UP, 3.0, .62, BLKL, 5)); w.add2('leg' + k, ring(.98, .2, GILT, tuple(kn.lerp(ft, .1) + ow * .7), turn_to(ft - kn), 10, 4))
# twelve robes, one over the other
def robe(sg, y0, y1, r0, r1, z0, z1, col, lin, a0, a1, wave_=.12, n_=22, dz=.8, hem=GILT):
    P = lambda a, u: Vector((math.sin(a) * (r0 + (r1 - r0) * u ** 1.5) * (1 + wave_ * u * math.sin(a * 9)), y0 + (y1 - y0) * u, z0 + (z1 - z0) * u - math.cos(a) * (r0 + (r1 - r0) * u ** 1.5) * dz * (1 + wave_ * u * math.sin(a * 9)))); A = [math.radians(a0 + (a1 - a0) * i / n_) for i in range(n_ + 1)]
    [w.add(sg, s) for s in cloth([[P(a, u) for a in A] for u in (0, .3, .62, 1)], col, lin)]; hem and w.add(sg, tube([P(a, 1.0) for a in A[::1]], [.16] * 5, hem, 4, n_, 1, V3))
for i, (c, l_, h_) in enumerate(((CRE, CRE, None), (TEA, TEA, None), (ROL, ROD, None), (RO, ROD, GILT))): robe('body', 15.4 + .1 * i, 1.4 + 1.5 * i, 1.9 + .1 * i, 6.9 - .1 * i, -2.6, -2.8, c, l_, -128 + 9 * i, 128 - 9 * i, .1, 24, .82, h_)
w.add('torso', blob([ball((0, 16.6, -2.5), (1.9, 2.0, 1.5), RO), ball((0, 20.0, -2.8), (2.5, 2.1, 1.7), RO), ball((2.3, 21.4, -2.7), (1.0, .9, 1.0), RO), ball((-2.3, 21.4, -2.7), (1.0, .9, 1.0), RO)], .24, 380, 2)); w.add('torso', tube([(0, 21.6, -2.8), (0, 23.8, -3.3)], [.82, .74], CRE, 9, 2, 1, (1, 0, 0)))
for i, (c, k) in enumerate(((CRE, 0), (TEA, .3), (ROL, .6))): both2(w, 'torso', tube([(1.35 + k * .7, 22.6 - k * .3, -1.8), (1.25 + k * .6, 21.6 - k * .3, -4.1), (0, 18.6 - k, -4.65 + .1 * i), (-.9, 17.2 - k * .4, -4.3 + .1 * i)], [.2, .34, .34, .2], c, 5, 8, .5, (0, 0, 1)))
el = lambda c, r, k=0: (lambda u, v: (c[0] + math.sin(math.radians(u)) * r[0] * (1 + k * v), c[1] + r[1] * (.5 - v), c[2] - math.cos(math.radians(u)) * r[2] * (1 + k * v)))
w.add('torso', lathe([(2.3, 0), (2.5, .3), (2.5, 2.2), (2.3, 2.5)], TEA, 16, (0, 14.9, -2.5), None, 30)); [w.add('torso', ring(2.5, .2, GILT, (0, y, -2.5), None, 18, 4)) for y in (15.3, 16.2, 17.0)]; w.add('torso', rune(6, lambda x, y: (x, 16.2 + y, -5.15), .8, .16, .1, GILT))
[w.add('torso', s) for s in lacing(el((0, 18.8, -2.7), (2.75, 3.0, 2.05), -.08), 46, 314, 0, 1, 3, 11, (LAC, LACL), VIO, GILT, .14, .1, (0, 18.8, -2.7))]
both2(w, 'torso', tube([(0, 16.6, .0), (1.6, 18.2, 1.0), (3.2, 17.2, 1.6), (2.3, 15.6, 1.2), (0, 16.4, .2)], [.5, 1.2, 1.5, 1.2, .5], TEA, 6, 12, .3, (0, 0, 1))); w.add('torso', ball((0, 16.5, .4), (.9, 1.0, .7), RO, None, 2)) # her sash is tied like a moth
# head: porcelain, and older than anybody would guess
FA, FS = Vector((0, 25.4, -3.8)), .92; at_f = lambda sh: moved(sh, rot(3, 0, 0), FA, FS); F_ = lambda sh, mt='m': both2(w, 'head', at_f(sh), mt); X = lambda sh, mt='m': w.add('head', at_f(sh), mt); PO, POD = _t('#b8a498', '#fffaf0'), _t('#a08c90', '#e4d4cc'); HR = _t('#14122c', '#4c4880')
X(carved([row(2.6, (0, -.8), (.8, -.7), (1.4, -.1), (1.5, .6)), row(1.8, (0, -1.6), (.9, -1.5), (1.8, -.7), (2.0, .5)), row(.9, (0, -1.75), (.8, -1.75), (1.8, -.9), (2.1, .5)), row(.35, (0, -1.75), (.7, -1.4), (1.7, -.9), (2.05, .5)), row(-.3, (0, -2.1), (.6, -1.55), (1.6, -.95), (1.9, .5)), row(-.7, (0, -2.25), (.5, -1.65), (1.45, -.85), (1.7, .5)), row(-1.2, (0, -1.75), (.6, -1.55), (1.2, -.7), (1.4, .5)), row(-2.1, (0, -1.7), (.36, -1.5), (.7, -.7), (.8, .5))], [PO, POD], lambda i, j: 1 if j == 3 else 0, 40)); X(ball((0, .6, .5), (2.0, 2.2, 1.7), HR, None, 2))
m = rot(0, -24, 0) @ rot(0, 0, 16); C = Vector((1.02, .36, -1.52)); F_(plate([(-.62, -.12), (-.1, -.26), (.6, -.12), (1.05, .36), (.1, .22)], .2, INK, m, tuple(C))); F_(plate([(-.42, -.06), (-.06, -.16), (.42, -.06), (.62, .14), (.06, .12)], .2, '#c02ce0', m, tuple(C + m @ Vector((0, 0, -.1)))), 'g')
for x, y, r_ in ((.42, 1.36, .19), (1.05, 1.42, .16)): F_(ball((x, y, -1.68 + .5 * (x > .8)), (r_, r_ * 1.25, .12), '#c02ce0', None, 1), 'g')
X(plate([(-.42, .06), (0, .16), (.42, .06), (.2, -.16), (0, -.12), (-.2, -.16)], .16, _t('#7c0c28', '#d8304c'), None, (0, -1.2, -1.82))); [F_(claw((.3, -1.25, -1.76), (.02, -1, 0), .4, .07, '#fff8ea', 0))]
X(carved([[(0, 2.9, -.9), (.9, 2.7, -.8), (1.9, 1.7, -.4), (2.2, .4, .2), (0, 1.4, .6)], [(0, 3.4, .2), (1.2, 3.1, .3), (2.3, 1.9, .5), (2.4, .2, .6), (0, 0, 1.0)], [(0, 3.2, 1.6), (1.1, 2.9, 1.7), (2.0, 1.7, 1.8), (2.0, 0, 1.7), (0, 0, 1.7)], [(0, 2.0, 2.6), (.6, 1.8, 2.6), (1.0, 1.0, 2.6), (.9, .2, 2.4), (0, .2, 2.4)]], [HR], None, 40), 'c'); F_(plate([(0, 2.7), (.9, 2.4), (1.75, 1.5), (1.5, 1.3), (.8, 1.95), (0, 2.1)], .3, HR, None, (0, 0, -1.25)))
for i, (x, z, L) in enumerate(((2.0, -.7, 9.5), (2.3, .0, 11.5), (2.2, .8, 12.5))): F_(tube([(x * .8, 1.4, z), (x, -1.0, z - .1), (x * 1.1 + .1 * i, -4.0, z + .1 * i), (x * 1.2 + .3 * i, -L * .7, z + .3 + .6 * i)], [.5, .62, .62, .05], HR, 6, 10, .55, (0, 0, 1)), 'c')
for i, x in enumerate((-1.9, -1.0, 0, 1.0, 1.9)): P = [(x * .8, 26.6, -1.9), (x * 1.1, 24.2, -.4), (x * 1.5, 19.4, 1.2), (x * 2.0, 14.0 + .7 * abs(x), 3.0)]; w.add('hair', tube(P, [.8, 1.0, .9, .06], HR, 6, 10, .6, V3), 'c')
w.add('hair', box((0, 19.8, 1.35), (4.2, .7, 1.2), RO, None, .1))
for i, a in enumerate((12, 34, 56, 78)): a = math.radians(a); d = Vector((math.sin(a), math.cos(a), 0)); b = Vector((0, 1.5, .6)) + d * 2.1; F_(tube([b, b + d * 2.2 + Vector((.5, .7, .2)), b + d * 3.6 + Vector((1.3, .3, .1)), b + d * 4.6 + Vector((2.0, -1.4, -.1))], [.2, .24, .18, .03], GILT, 5, 8), 'c'); F_(ball(tuple(b + d * 2.2 + Vector((.5, .7, .2))), .36, (TEA, ROL)[i % 2], None, 1)) # eight gold pins that stand like legs
# arms, sleeves, and the web
UA, FA_ = Limb([(2.5, 21.4, -2.7), (4.6, 20.3, -3.4), (6.4, 19.6, -4.4)], [1.2, 1.1, .9], V3, 1, 9), Limb([(6.4, 19.6, -4.4), (7.6, 22.4, -4.6), (8.2, 25.4, -4.0)], [.8, .62, .42], V3, 1, 9)
w.add2('arm', UA.band(0, 1, RO, 5, start=True)); w.add2('fore', FA_.band(0, 1, CRE, 5, start=True)); w.add2('fore', ball((6.4, 19.6, -4.4), .86, RO, None, 2)); [w.add2('arm', s) for s in lacing(lambda u, v: (2.6 + 2.3 * v + .7 * math.cos(math.radians(u)), 22.7 - 2.9 * v + .3 * math.cos(math.radians(u)), -2.8 - .7 * v - 1.7 * math.sin(math.radians(u))), -70, 70, 0, 1, 3, 4, (LAC, LACL), ROL, GILT, .18, .1, (2.0, 19.4, -2.6))]
for i, (c, l_) in enumerate(((RO, ROD), (TEA, TEA), (CRE, CRE))): # sleeves that nearly touch the ground
    k = .22 * i; P = [[(5.2 - .1 * i, 21.0 - k, -3.4), (6.6, 20.4 - k, -4.6 + k), (7.7, 22.8 - k * 1.4, -4.7 + k), (8.05 - .1 * i, 24.2 - k * 2, -4.4 + k)], [(6.2, 17.4, -3.0 + k), (7.4, 16.8, -4.2 + k), (8.6, 17.6, -4.4 + k), (9.4, 19.4, -4.2 + k)], [(6.8, 12.8 - .8 * i, -2.4 + k), (8.2, 12.2 - .8 * i, -3.6 + k), (9.8, 12.6 - .8 * i, -3.8 + k), (10.8, 14.0 - .8 * i, -3.6 + k)]]; [w.add2('fore', s) for s in cloth(P, c, l_)]; i == 0 and w.add2('fore', tube([Vector(p) for p in P[-1]], [.16] * 3, GILT, 4, 6, 1, V3))
w.add2('fore', blob([ball((8.3, 26.1, -3.9), (.55, .8, .45), CRE)], .16, 60, 1)); [w.add2('fore', tube([(8.3 + dx * .5, 26.5, -3.9), (8.3 + dx * 1.2, 27.7 - .2 * abs(dx), -4.2), (8.2 + dx * 1.3 - .2, 28.8 - .5 * abs(dx), -4.0)], [.2, .17, .02], CRE, 5, 5)) for dx in (-.9, -.3, .3, .9)]
w.add('web', web((0, 29.0, -2.0), I3, 9.2, 13, 5, .085, .14, .2, 4), 'g'); w.add('web', web((0, 29.0, -1.7), rot(0, 0, 14), 7.0, 9, 3, .05, .1, .3, 7))
for q in (1, -1): [w.add('web', rod(a, b, .07, SLK, 3), 'g') for a, b in (((q * 8.2, 28.4, -4.0), (q * 6.8, 31.6, -2.0)), ((q * 8.2, 28.4, -4.0), (q * 8.8, 28.6, -2.0)), ((q * 8.2, 28.4, -4.0), (q * 6.4, 25.4, -2.0)))]
resize(w, ['torso', 'head', 'hair', 'armR', 'armL', 'foreR', 'foreL', 'web'], 1.16, (0, 15, -2.5), (0, 15, -2.5))
out['SilkWidow'] = w

bossf = pathlib.Path(__file__).parent / 'creatures_crimson_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_crimson_boss.py', 'exec'))
SIZES = dict(ThunderNue=28, SilkWidow=34, BoneShogun=64)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], 'fqsb' if nm != 'BoneShogun' else 'fhqs', BG)
    sys.exit()
finish(out, SIZES, sys.argv, BG)
