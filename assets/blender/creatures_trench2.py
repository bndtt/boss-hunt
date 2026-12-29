"""Leviathan Trench's two strongest and the boss.   sh tools/blender.sh creatures_trench2.py [-- look back Dreadhelm | -- try Dreadhelm]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from trench_kit import *
from trench_kit import _t, _shape
out = {}
def seam(rows, line, r=.09, off=.05):
    """A lit line along points (i, j) of half outlines, for 'g'."""
    P = [Vector(rows[i][j]) + (Vector((rows[i][j][0], rows[i][j][1] - .5, 0)).normalized() * off) for i, j in line]; return tube(P, [r * .5, r, r * .5], RED, 4, max(3, 2 * len(P)))

# ------------------------------------------------------------------ Dreadhelm: older than the first bone. It has no teeth; the edges of its skull sharpen each other whenever it closes its mouth
d = Asset('Dreadhelm').seg('body', (0, 12, 3)).seg('head', (0, 13.6, -4.0), 'body').seg('jaw', (0, 11.4, -4.6), 'head').seg('back', (0, 10.6, 12.0), 'body').seg('tail', (0, 9.2, 19.0), 'back').seg('fluke', (0, 12.4, 25.0), 'tail')
BN, BNL, BND = _t('#5c4428', '#a48654'), _t('#745634', '#c4a468'), _t('#38281f', '#785c38'); FL, FLL = _t('#0c2c3c', '#247088'), _t('#144458', '#48a0a8'); FS = [P3('#0c2c40', '#1c6078', '#48a0a4'), P3('#082030', '#184c64', '#2c7c8c'), P3('#1c3c54', '#3c8098', '#7cc4bc')]
BD = Limb([(0, 13.6, -4.0), (0, 14.0, 1.0), (0, 13.0, 6.5), (0, 10.4, 12.5), (0, 8.8, 18.0), (0, 11.0, 23.6), (0, 15.4, 28.4)], [5.6, 6.2, 5.6, 4.2, 2.8, 1.7, .5], (1, 0, 0), 1.0, 16)
for sg, a, b in (('body', 0, .47), ('back', .44, .68), ('tail', .65, .9), ('fluke', .87, 1)): d.add(sg, skin_(BD, a, b, 5, FL, 16)); adds(d, sg, belly(BD, a + .01, b, max(2, int((b - a) * 18)), 52, 180, 1.03, (_t('#54748c', '#a4c8cc'), _t('#2c4c60', '#5c8c98'))))
for a, b, cc, w_ in ((-.02, .15, BN, 122), (.13, .29, BNL, 118), (.27, .42, BN, 108)):
    adds(d, 'body', plate_(BD, a, b, w_, 1.08, .1, cc, BND, 12, .16, saw=.12, thick=.2)); d.add('body', tube([ring_at(BD, b - .012, math.radians(x), 1.12) for x in range(-104, 105, 26)], [.2] * 3, RED, 4, 16), 'g')
for q in (1, -1): # and the seam along each shoulder
    d.add('body', tube([ring_at(BD, u, math.radians(q * 46), 1.13 + .06 * (i % 2)) for i, u in enumerate((.01, .08, .15, .22, .29, .36, .41))], [.18] * 3, RED, 4, 12), 'g')
    for u, a, L in ((.10, 82, 6.2), (.245, 90, 5.4), (.38, 96, 4.0)): p, o_, t = ring_at(BD, u, math.radians(q * a), .95), out_at(BD, u, math.radians(q * a)), BD.frame(u)[0]; d.add('body', tube([p, p + o_ * L * .5 + t * L * .12, p + o_ * L * .85 + t * L * .62], [1.15, .8, .05], BNL, 6, 5, .7, (0, 1, 0), 28))
for i, u in enumerate((.06, .15, .24, .33)): p, o_, t = ring_at(BD, u, 0, 1.0), out_at(BD, u, 0), BD.frame(u)[0]; L = 4.6 - .5 * abs(i - 1.2); d.add('body', tube([p, p + o_ * L * .6 + t * L * .1, p + o_ * L + t * L * .55], [1.2, .8, .05], BNL, 5, 5, .55, (1, 0, 0), 26))
SCT = lambda i, j: 2 if (i * 2 + j) % 7 == 0 else (i + j) % 2
for sg, a, b, rows, per, sz in (('back', .44, .67, 6, 10, 2.6), ('tail', .66, .89, 7, 8, 1.8), ('fluke', .88, .97, 3, 6, 1.1)): d.add(sg, scales(BD, a, b, rows, per, sz, SCT, FS, -126, 126, .16, 4))
for u, sg in ((.5, 'back'), (.56, 'back'), (.62, 'back'), (.7, 'tail'), (.76, 'tail'), (.82, 'tail')): one(d, sg, organs([(ring_at(BD, u, math.radians(a), 1.12), out_at(BD, u, math.radians(a)), .42 - .2 * (u - .5), 1.7, BD.frame(u)[0]) for a in (96, -96)], RED))
SAIL = (MB('#0c2c3c', '#1c6478', '#5cb4ac'), MB('#0c2c3c', '#1c6478', '#5cb4ac')); torn = lambda i: (1, .62, .9, .5, .95, .7)[i % 6]
def crest(sg, us, h, at=0, lean=.8): P = [ring_at(BD, u, math.radians(at), .9) for u in us]; T = [p + (out_at(BD, u, math.radians(at)) + BD.frame(u)[0] * lean) * h(i) for i, (p, u) in enumerate(zip(P, us))]; one(d, sg, fin(P, T, SAIL, BND, .26, .26, lambda i: Vector((0, .5, .2)) * h(i) * .08, 3, tear=torn))
crest('back', [.45 + .036 * i for i in range(7)], lambda i: 6.8 - .55 * i); crest('tail', [.7 + .04 * i for i in range(5)], lambda i: 2.4 - .1 * i, 180)
T0 = BD.pos(.95); one(d, 'fluke', fin([T0 + Vector((0, 1.0 - .34 * i, -.3 + .1 * i)) for i in range(8)], [T0 + Vector((0, y, z)) for y, z in ((12.0, 6.4), (9.4, 6.6), (6.6, 5.6), (4.0, 4.6), (1.6, 4.2), (-1.2, 4.6), (-4.0, 4.8), (-6.4, 3.6))], SAIL, BND, .28, .2, tear=torn))
# the helmet: plates of bone, and where they meet it glows
HM, HA, HS = rot(3, 0, 0), Vector((0, 14.4, -5.0)), 1.32; H, X = head_of(d, 'head', HM, HA, HS)
DH = [[(0, 1.0, -6.4), (.8, .9, -6.3), (1.4, .3, -6.0), (1.5, -.5, -5.8), (1.2, -1.0, -5.7), (0, -.8, -5.8)], [(0, 2.7, -5.4), (1.4, 2.5, -5.2), (2.4, 1.3, -4.8), (2.6, -.4, -4.6), (2.2, -1.1, -4.4), (0, -.8, -4.6)], [(0, 4.2, -3.2), (1.9, 3.9, -3.0), (3.3, 2.2, -2.7), (3.6, -.2, -2.4), (3.0, -1.3, -2.2), (0, -.7, -2.4)],
      [(0, 5.0, -.4), (2.3, 4.7, -.2), (4.0, 2.7, 0), (4.4, -.3, .2), (3.6, -1.9, .4), (0, -.8, .2)], [(0, 5.3, 2.6), (2.5, 5.0, 2.8), (4.4, 2.8, 3.0), (4.9, -.8, 3.0), (4.0, -3.0, 2.8), (0, -2.4, 2.4)], [(0, 5.9, 3.8), (2.8, 5.5, 4.0), (4.9, 3.0, 4.2), (5.4, -.9, 4.2), (4.4, -3.6, 4.0), (0, -3.0, 3.4)]]
X(carved(DH, [BN, BNL, GUMS, BND], lambda i, j: 2 if j == 4 else 3 if i == 4 else 1 if (i + j) % 2 else 0, 18))
for ln in ([(0, 1), (1, 1), (2, 1), (3, 1), (4, 1)], [(1, 2), (2, 2), (3, 2), (4, 2)], [(1, 0), (1, 1), (1, 2), (1, 3)], [(2, 1), (2, 2), (2, 3)], [(3, 0), (3, 1), (3, 2), (3, 3), (3, 4)], [(2, 3), (3, 3), (4, 3)]): H(seam(DH, ln, .15), mt='g')
# the eye, deep in a ring of bone
EC = Vector((2.5, 1.35, -4.55)); EM = rot(0, -36, 0) @ rot(-6, 0, 0); H(ring(1.12, .42, BNL, tuple(EC), EM @ rot(90, 0, 0), 9, 5, 24)); H(globe(EC + EM @ Vector((0, 0, .2)), .95, RED, REDL, EM @ rot(0, 0, 18))); H(tube([(.7, 1.6, -6.1), (1.8, 2.4, -5.6), (3.3, 3.3, -4.3), (4.7, 4.8, -2.2)], [.3, .72, .7, .05], BNL, 6, 8, .75, (0, 1, 0), 22))
# two blades instead of teeth, above and below, and behind them the edges that cut
TTH = _t('#b8a47c', '#fff6dc'); H(plate([(-.62, .5), (-.66, -.9), (-.45, -2.6), (.1, -4.9), (.5, -2.8), (.82, -1.2), (.9, .5)], .8, TTH, rot(0, -30, 0) @ rot(-8, 0, 0), (1.5, -.6, -5.6), .45, 16))
H(plate([(-2.1, .6), (-2.0, -1.0), (-1.5, -2.2), (-1.0, -.9), (-.5, -1.9), (0, -.8), (.5, -1.6), (.95, -.6), (1.4, -1.2), (2.0, -.2), (2.1, .6)], .7, TTH, rot(0, -68, 0), (2.75, -1.0, -3.3), .3, 16))
# a comb of bone from its nose to its neck, and the frill the neck hides under
X(carved([[(0, 1.5, -6.9), (.3, 1.2, -6.8), (0, .9, -6.6)], [(0, 3.5, -5.6), (.55, 2.7, -5.3), (0, 2.5, -5.2)], [(0, 5.4, -3.0), (.65, 4.1, -3.0), (0, 4.0, -3.0)], [(0, 6.4, -.2), (.7, 4.9, -.3), (0, 4.8, -.3)], [(0, 7.6, 3.6), (.5, 5.5, 3.2), (0, 5.4, 3.2)]], [BNL], None, 20))
for (x, y), (dx, dy), L in (((3.0, 5.3), (.62, 1.0), 6.6), ((4.9, 3.0), (1.0, .5), 6.4), ((5.4, -.2), (1.0, -.06), 5.4), ((4.8, -2.8), (.9, -.6), 4.0)): b = Vector((x, y, 3.8)); v = Vector((dx, dy, 0)).normalized(); H(tube([b - v * .8, b + v * L * .5 + Vector((0, 0, .9)), b + v * L * .85 + Vector((0, 0, 2.8)), b + v * L + Vector((0, 0, 4.4))], [1.25, 1.0, .6, .04], BNL, 6, 7, .6, (0, 0, 1), 24))
JM = rot(-33, 0, 0); at_j = lambda sh: moved(moved(sh, JM, (0, -.8, 0), 1, (0, -1.0, 2.0)), HM, HA, HS); Jw = lambda s, mt='m': (d.add('jaw', at_j(s), mt), d.add('jaw', mirror(at_j(s)), mt))
DJ = [[(0, -1.4, -6.0), (.7, -1.3, -5.9), (1.0, -2.2, -5.7), (.5, -3.0, -5.3), (0, -3.1, -5.2)], [(0, -1.6, -4.6), (1.9, -1.4, -4.4), (2.2, -2.6, -4.2), (1.3, -3.7, -3.8), (0, -3.9, -3.7)], [(0, -1.5, -2.2), (2.8, -1.3, -2.0), (3.1, -2.7, -1.8), (1.9, -4.1, -1.6), (0, -4.3, -1.6)], [(0, -1.2, 1.0), (3.6, -1.0, 1.2), (3.8, -2.6, 1.3), (2.4, -4.2, 1.2), (0, -4.4, 1.2)]]
d.add('jaw', at_j(carved(DJ, [BN, BND, GUMS], lambda i, j: 2 if j == 0 else 1 if j == 3 else 0, 20))); Jw(seam(DJ, [(0, 2), (1, 2), (2, 2), (3, 2)], .15), 'g')
Jw(plate([(-.42, -.6), (-.45, .8), (-.2, 2.0), (.05, 3.4), (.35, 1.9), (.5, .7), (.55, -.6)], .7, TTH, rot(0, -12, 0) @ rot(8, 0, 0), (.62, -1.4, -5.75), .45, 16))
Jw(plate([(-1.9, -.7), (-1.8, .5), (-1.3, 1.7), (-.8, .5), (-.3, 1.4), (.2, .4), (.7, 1.1), (1.2, .2), (1.9, -.7)], .6, TTH, rot(0, -66, 0), (2.2, -1.5, -3.6), .3, 16))
X(lathe([(.02, 0), (1.3, .2), (1.9, -.5), (.02, -.6)], RED, 9, (0, -2.0, -.6), rot(-90, 0, 0), 24), mt='g')
# it walks on its fins: armour outside, the joint of a crab, and a hand of bone rays
for nm, h, kn, an, k in (('F', (5.0, 11.6, -2.0), (10.2, 9.0, 3.4), (10.4, 1.7, -3.6), 1.0), ('B', (3.6, 9.0, 13.4), (7.2, 7.0, 18.0), (7.8, 1.3, 13.0), .7)):
    h, kn, an = Vector(h), Vector(kn), Vector(an); d.seg2('leg' + nm, tuple(h)).seg2('shin' + nm, tuple(kn), 'leg' + nm); LU = Limb([h - Vector((1.0, 0, 0)), h.lerp(kn, .5) + UP * .7, kn], [2.7 * k, 2.4 * k, 1.7 * k], (0, 1, 0), 1, 12); LS = Limb([kn, kn.lerp(an, .45) + Vector((.5, .2, .5)), an], [1.8 * k, 1.9 * k, 1.1 * k], (1, 0, 0), 1, 12)
    d.add2('leg' + nm, skin_(LU, 0, 1, 4, FL, 10)); d.add2('leg' + nm, ball(tuple(kn), 1.75 * k, BND, None, 1)); d.add2('shin' + nm, skin_(LS, 0, 1, 4, FL, 10))
    for a, b, cc in ((.22, .62, BN), (.56, .98, BNL)): [d.add2('leg' + nm, s) for s in plate_(LU, a, b, 118, 1.06, .12, cc, BND, 9, .2, at=80, saw=.14, thick=.16)]
    for a, b, cc in ((.04, .4, BNL), (.36, .7, BN), (.66, .97, BNL)): [d.add2('shin' + nm, s) for s in plate_(LS, a, b, 128, 1.06, .12, cc, BND, 9, .2, at=60, saw=.14, thick=.16)]
    d.add2('shin' + nm, tube([ring_at(LS, u, math.radians(60), 1.2) for u in (.36, .37, .7)], [.02, .18, .15], RED, 4, 5), 'g'); d.add2('shin' + nm, tube([ring_at(LS, .7, math.radians(x), 1.21) for x in range(-40, 170, 30)], [.18] * 3, RED, 4, 10), 'g')
    for j in range(4): p = LS.pos(.1 + .2 * j); d.add2('shin' + nm, tube([p, p + Vector((.7, .1, 1.9)) * k * 1.2, p + Vector((1.0, -.5, 3.8)) * k * (1.2 - .1 * j)], [.8 * k, .55 * k, .04], BNL, 5, 4, .5, (1, 0, 0), 26)) # a saw along its hind edge
    c = Vector((an.x, 1.0 * k, an.z)); d.add2('shin' + nm, ball(tuple(c + UP * .3), (1.7 * k, 1.1 * k, 1.8 * k), BND, None, 2)); tips = []; B_ = []
    for a in (-58, -30, -4, 22, 50): dr = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); b_ = c + dr * 1.0 * k; t_ = c + dr * 5.4 * k; t_.y = .12; B_.append(b_ + UP * .1); tips.append(c + dr * 3.9 * k + UP * (-.55 * k)); d.add2('shin' + nm, tube([b_, b_ + dr * 2.0 * k + UP * .55 * k, t_], [.72 * k, .55 * k, .05], BNL, 6, 5, .8, (0, 1, .01), 28), 'c')
    two(d, 'shin' + nm, fin(B_, tips, SAIL, None, .1, .2, (0, .35 * k, 0), 2, side=(0, 1, 0)))
out['Dreadhelm'] = d

bossf = pathlib.Path(__file__).parent / 'creatures_trench_siren.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_trench_siren.py', 'exec'))
bossf = pathlib.Path(__file__).parent / 'creatures_trench_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_trench_boss.py', 'exec'))
SIZES = dict(Dreadhelm=27, Siren=32, Leviathan=66)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], 'fhqs', BG, wide=.8 if nm == 'Leviathan' else 1.0)
    sys.exit()
finish(out, SIZES, sys.argv, BG)
