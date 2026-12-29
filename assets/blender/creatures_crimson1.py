"""The Crimson Pass, the first three.   sh tools/blender.sh creatures_crimson1.py [-- look back GaleReaper | -- try GaleReaper]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from crimson_kit import *
from crimson_kit import _t, _shape
out = {}
BG = (.24, .15, .11)

# ------------------------------------------------------------------ Gale Reaper: the wind that cuts before it is heard. Its arms are two scythes, and below the waist there is only storm
g = Asset('GaleReaper').seg('body', (0, 6.4, 2.6)).seg('chest', (0, 8.0, .6), 'body').seg('head', (0, 13.5, -1.2), 'chest').seg('jaw', (0, 13.4, -2.2), 'head').seg2('arm', (1.7, 10.8, -.9), 'chest').seg2('blade', (5.0, 13.4, -1.3), 'arm').seg('scarf', (0, 12.3, 1.2), 'chest').seg('scarfB', (0, 14.2, 5.2), 'scarf').seg('tail', (0, 5.6, 4.6), 'body').seg('tailB', (0, 6.3, 10.6), 'tail').seg('windA', (0, 0, 1.4)).seg('windB', (0, 0, 1.4)).seg('windC', (0, 0, 1.4))
WHF = [P3('#94887c', '#ece2d2', '#fffaf0'), P3('#a89c8c', '#f6eee0', '#fffcf4')]; INF = [P3('#1c1c48', '#44488c', '#7c88cc'), P3('#141438', '#34386c', '#5c68a8')]; FURS = INF + WHF
SKI, SKW = _t('#201f4c', '#484c8c'), _t('#a09484', '#f0e8d8')
BD = Limb([(0, 5.4, 5.4), (0, 5.4, 3.2), (0, 7.4, 1.2), (0, 10.6, .7), (0, 13.6, -.8)], [1.0, 1.75, 1.8, 1.55, 1.25], (1, 0, 0), 1, 12)
def skin(L, u0, u1, n, col, seg=12): return loft([[L.pos(u) + (L.frame(u)[1] * math.cos(j / seg * math.tau) + L.frame(u)[2] * math.sin(j / seg * math.tau)) * L.r(u) for j in range(seg)] for u in [u0 + (u1 - u0) * i / n for i in range(n + 1)]], col, 50)
pale = lambda p, n: SKW(p, n) if n[2] < -.35 else SKI(p, n)
for sg, u0, u1, n in (('body', 0, .52, 54), ('chest', .47, 1, 84)):
    sk = skin(BD, u0, u1, 6, pale); g.add(sg, sk); g.add(sg, pelt(sk, n * 2, .62, lambda p: (p.x * .2, -1, .55 if p.z > .5 else .05), lambda p: 1.7, lambda p, r: 0 if r < .6 else 1, FURS, 3, lambda p, nr: nr.z > -.42, .3, -.08, .55)); g.add(sg, pelt(sk, n, .6, lambda p: (p.x * .35, -1, -.05), lambda p: 1.9 if sg == 'chest' else 1.4, lambda p, r: 2 if r < .4 else 3, FURS, 4, lambda p, nr: nr.z < -.38, .34, -.1, .6))
g.add('chest', blob([ball((q * 1.7, 10.8, -.8), (1.25, 1.35, 1.2), SKI) for q in (1, -1)] + [ball((0, 10.6, -.6), (1.5, 1.3, 1.3), SKW)], .2, 260, 2))
# the head
HA, HS = Vector((0, 14.6, -2.2)), 1.3; HM = rot(-6, 0, 0); at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(g, 'head', at_h(sh), mt); X = lambda sh, mt='m': g.add('head', at_h(sh), mt)
WZ = [[(0, .32, -5.1), (.28, .27, -5.1), (.36, .0, -5.05), (.24, -.26, -4.9), (0, -.28, -4.9)], [(0, .54, -4.3), (.44, .46, -4.25), (.62, .0, -4.2), (.5, -.42, -4.1), (0, -.34, -4.1)], [(0, .74, -3.0), (.62, .64, -2.9), (.92, .05, -2.9), (.82, -.52, -2.8), (0, -.38, -2.8)], [(0, 1.08, -1.8), (1.0, .98, -1.7), (1.6, .15, -1.7), (1.36, -.62, -1.6), (0, -.45, -1.6)],
      [(0, 1.34, -.2), (1.3, 1.16, -.2), (1.95, .2, -.1), (1.6, -.78, 0), (0, -.6, 0)], [(0, 1.28, 1.6), (1.2, 1.05, 1.6), (1.65, .1, 1.6), (1.25, -.88, 1.6), (0, -.9, 1.6)], [(0, .9, 3.0), (.8, .7, 3.0), (1.05, 0, 3.0), (.75, -.8, 2.9), (0, -.85, 2.9)]] # long and flat, as a marten's
X(carved(WZ, [SKI, SKW, _t('#5c1c38', '#a84868'), _t('#141434', '#34386c')], lambda i, j: 2 if j == 3 else 1 if j == 2 or (i < 2 and j == 1) else 3 if i > 1 and j == 0 else 0, 24)); X(ball((0, .22, -5.1), (.3, .22, .22), INK, None, 1))
m = rot(0, -50, 0) @ rot(0, 0, 20); C = Vector((1.3, .7, -2.0)); H(plate([(-.86, -.1), (-.1, -.34), (.7, -.24), (1.0, .18), (.1, .22)], .3, INK, m, tuple(C))); H(plate([(-.64, -.07), (-.06, -.24), (.52, -.16), (.76, .11), (.02, .1)], .3, '#3c9cf0', m, tuple(C + m @ Vector((0, 0, -.14)))), 'g'); H(box(tuple(C + m @ Vector((.06, -.05, -.31))), (.1, .24, .05), INK, m))
H(tube([(.28, .72, -3.6), (.95, 1.22, -2.5), (1.75, 1.5, -1.3), (2.35, 1.72, .3)], [.12, .4, .42, .04], _t('#141434', '#34386c'), 6, 8, .75, (0, 1, 0), 26)) # a heavy brow, and small ears laid flat back
H(locks([((1.5, 1.0, .5), (.62, .34, 1), (.3, 1, -.3), 2.1, 1.15, .02, 0, .34), ((1.52, 1.14, .52), (.62, .34, 1), (.3, 1, -.3), 1.4, .66, .02, 1, .3)], [SKI, _t('#5c2c4c', '#a86484')], 30))
H(locks([((1.6, .1, .2), (.75, .0, 1), (.8, .3, -.4), 1.8, .8, -.05, 0), ((1.6, -.35, 0), (.7, -.35, 1), (.8, .1, -.4), 1.8, .8, -.05, 1), ((1.2, -.75, -.4), (.5, -.8, .8), (.6, -.2, -.5), 1.4, .7, -.05, 0)], [WHF[0], WHF[1]]))
for x, z, L, r_ in ((.2, -4.85, .34, .1), (.42, -4.45, 1.35, .17), (.62, -3.7, .42, .13), (.76, -3.1, .55, .14), (.95, -2.5, .42, .13)): H(claw((x, -.3, z), (.05, -1, -.08), L, r_, '#fbf2de', 0))
for y0, y1 in ((.36, .5), (-.04, .0)): H(rod((.52, y0 - .3, -4.3), (2.3, y1, -4.0), .035, '#f8f0e0', 3))
X(tube([(.7, 1.42, -2.75), (1.2, 1.1, -2.62), (1.62, .3, -2.35), (1.72, -.3, -2.1)], [.03, .1, .1, .03], '#f0b8c4', 4, 6)) # the scar somebody paid for
JM = rot(-24, 0, 0); at_j = lambda sh: at_h(moved(sh, JM, (0, -.05, 0), 1, (0, -.5, .2)))
g.add('jaw', at_j(carved([[(0, -.4, -4.5), (.24, -.38, -4.4), (.2, -.64, -4.3), (0, -.7, -4.3)], [(0, -.42, -3.2), (.62, -.38, -3.1), (.5, -.82, -3.0), (0, -.92, -3.0)], [(0, -.46, -1.7), (1.0, -.4, -1.6), (.8, -1.0, -1.5), (0, -1.1, -1.5)], [(0, -.5, 0), (1.4, -.4, .1), (1.1, -1.15, .1), (0, -1.25, .1)]], [SKW, _t('#5c1c38', '#a84868')], lambda i, j: 1 if j == 0 else 0, 26))); [both2(g, 'jaw', at_j(claw((x, -.46, z), (0, 1, 0), L, r_, '#fbf2de', 0))) for x, z, L, r_ in ((.28, -4.25, .95, .14), (.52, -3.5, .36, .11), (.68, -2.9, .42, .11))]
# arms bound in black cord, and what they end in
AR = Limb([(1.6, 10.8, -.9), (3.4, 11.7, -.7), (5.0, 13.4, -1.3)], [1.15, .95, .62], V3, 1, 9); g.add2('arm', AR.band(0, 1, SKI, 5, start=True)); g.add2('arm', pelt(AR.band(0, .85, SKI, 4, start=True), 34, .6, lambda p: (1, .5, .1), lambda p: 1.5, lambda p, r: 0 if r < .6 else 1, INF, 5, None, .3, -.06)); [g.add2('arm', ring(AR.r(u) * 1.12, .13, (GILT, CORD, CORD)[i % 3], tuple(AR.pos(u)), turn_to(AR.frame(u)[0]), 10, 4)) for i, u in enumerate((.74, .81, .87, .93, .98))]
for sh in lames((1.9, 11.1, -.8), (1.5, 1.5, 1.5), (-60, 70), (72, 0), 3, (LAC, LACL), GILT, 1.1, None, 5, .16): g.add2('arm', sh)
for sh in blade([(4.6, 13.0, -1.2), (6.4, 15.8, -1.7), (9.0, 16.0, -2.7), (10.4, 12.6, -4.0), (10.0, 8.2, -5.2), (8.0, 4.4, -5.8)], [.7, 1.3, 2.1, 2.3, 1.8, .04], (.28, .1, -1), .3, (LAC, _t('#48587c', '#9cb0c8'), STLL), -1, True, .36, .07, 22): g.add2('blade', sh, 'm')
g.add2('blade', lathe([(.02, -.7), (.72, -.6), (.8, .1), (.6, .8), (.02, .9)], LAC, 8, (4.9, 13.4, -1.25), turn_to((.55, .83, -.1)), 30)); [g.add2('blade', ring(r_, .16, GILT, tuple(Vector((4.9, 13.4, -1.25)) + Vector((.55, .83, -.1)) * y), turn_to((.55, .83, -.1)), 9, 4)) for r_, y in ((.8, -.35), (.72, .65))]; g.add2('blade', gust([(6.4, 17.2, -2.0), (10.2, 17.8, -3.2), (12.4, 13.6, -4.6), (12.2, 9.4, -5.6)], .4, '#2c9c94', 12, (.2, .1, -1)), 'g')
# the scarf
SC = _t('#4c1c8c', '#a468e0'); SCD = _t('#34146c', '#7848bc'); g.add('scarf', ring(1.62, .5, SC, (0, 12.7, -.2), rot(24, 0, 0), 14, 6, 60)); g.add('scarf', ring(1.75, .36, SCD, (0, 12.0, .0), rot(16, 0, 6), 14, 6, 60))
def tails(z0, z1, n, amp): return [[[(q * (.55 + .16 * k) + x * (1.0 + .25 * k), 12.6 + .9 * math.sin(k * .8) + .62 * k ** .7 + q * .25 * k ** .5 + .25 * x, 1.0 + k * 1.05) for x in (-.8, 0, .8)] for k in [z0 + (z1 - z0) * i / n for i in range(n + 1)]] for q in (1, -1)]
for sg, a, b, n in (('scarf', 0, 4.1, 5), ('scarfB', 4, 9.4, 6)): [g.add(sg, sh) for i, P in enumerate(tails(a, b, n, 0)) for sh in cloth(P, (SC, SCD)[i], (SCD, SC)[i])]
# hind legs trailing, and a tail as long as the rest of it
for q in (1, -1): g.add('body', blob([ball((q * 1.6, 5.3, 3.6), (1.0, 1.5, 1.5), SKI), tube([(q * 1.8, 4.6, 4.0), (q * 2.0, 3.2, 5.2), (q * 2.1, 3.4, 7.0)], [.8, .5, .36], SKI, 8, 5)], .2, 150, 2)); [g.add('body', claw((q * 2.1 + dx, 3.4, 7.0), (dx * .5, .1, 1), .7, .12, IVO, .2)) for dx in (-.25, 0, .25)]
T1, T2 = Limb([(0, 5.6, 4.4), (0, 5.0, 7.6), (0, 6.4, 10.8)], [.8, .75, .8], (1, 0, 0)), Limb([(0, 6.2, 10.4), (0, 8.8, 13.6), (0, 13.4, 14.8)], [.8, 1.0, .3], (1, 0, 0))
for sg, L, n in (('tail', T1, 46), ('tailB', T2, 60)): sk = skin(L, 0, 1, 5, SKI, 9); g.add(sg, sk); g.add(sg, pelt(sk, n, .74, lambda p, L=L: L.frame(min(range(9), key=lambda i: (L.pos(i / 8) - p).length) / 8)[0], lambda p: 1.9, lambda p, r: (2 if r < .5 else 3) if p.y > 11 else 0 if r < .6 else 1, FURS, 6, None, .34, -.06, .55))
# the wind it stands on
WN, WNL = _t('#6cb0ac', '#d8f4ec'), _t('#90ccc4', '#f4fffa'); C0 = (0, 0, 1.4); q_ = random.Random(3)
for i, (sg, a0) in enumerate((('windA', 0), ('windB', 2.2), ('windC', 4.3))):
    g.add(sg, gust(coil(1.0, 6.0 - i * .5, .3, 5.4 + i * .9, .86, a0, C0), 1.7 - .2 * i, (WN, WNL)[i % 2], 18)); g.add(sg, gust(coil(4.6 - i * .5, 2.0, .5 + i * .5, 3.2, .7, a0 + 2.6, C0), .9, (WNL, WN)[i % 2], 14)); g.add(sg, gust(coil(.6, 4.6, .2, 7.6 - i, 1.1, a0 + 1.3, C0), .34, '#2c9c94', 18), 'g')
    g.add(sg, leafs([(Vector(coil(5.4, 6.4, 1.2, 7.5, 1, a0 + 1, C0, 5)[k]) + Vector((0, q_.uniform(-.6, .6), 0)), (q_.gauss(0, 1), 1, q_.gauss(0, 1)), .85, q_.uniform(0, 6)) for k in range(1, 6)], (_t('#a81c14', '#f0502c'), _t('#b8500c', '#f8a030'))[i % 2]))
out['GaleReaper'] = g

# ------------------------------------------------------------------ Hellwheel: a wheel off the war cart of a lord nobody remembers. The guardian carved into its hub never got down
h = Asset('Hellwheel').seg('body', (0, 10.6, 0)).seg('wheel', (0, 10.6, 0), 'body').seg('face', (0, 10.6, -.6), 'body').seg('jaw', (0, 9.4, -1.6), 'face').seg('browR', (1.2, 13.4, -3.6), 'face').seg('browL', (-1.2, 13.4, -3.6), 'face').seg('beard', (0, 7.2, -2.4), 'jaw')
HC = Vector((0, 10.6, 0)); FZ = rot(90, 0, 0); pol = lambda a, r, z=0: HC + Vector((math.cos(a) * r, math.sin(a) * r, z))
h.add('wheel', ring(6.9, 1.0, LAC, tuple(HC), FZ, 28, 6, 40, 1.15), 'c'); [h.add('wheel', ring(r, w, GILT, tuple(HC + Vector((0, 0, z))), FZ, 28, 4, 40)) for r, w, z in ((6.25, .22, -.95), (7.5, .24, -.9), (6.25, .22, .95), (7.5, .24, .9))]
for i in range(10):
    a = i / 10 * math.tau + .3; d = Vector((math.cos(a), math.sin(a), 0)); M = turn_to(d); h.add('wheel', lathe([(.02, 0), (.62, 0), (.44, 1.1), (.4, 2.4), (.6, 3.4), (.02, 3.4)], (LACL, LAC)[i % 2], 6, tuple(pol(a, 2.7)), M, 30)); h.add('wheel', ring(.52, .12, GILT, tuple(pol(a, 3.9)), M, 8, 4)); b = a + math.pi / 10
    h.add('wheel', box(tuple(pol(b, 6.95)), (1.1, 1.9, 2.5), IROND, turn_to(Vector((math.cos(b), math.sin(b), 0))), .12)); h.add('wheel', spike(tuple(pol(b, 7.8)), (math.cos(b), math.sin(b), 0), 1.7, .46, GILT, 5)); [h.add('wheel', ball(tuple(pol(b, 6.9, z)), .3, GILT, None, 1)) for z in (-1.3, 1.3)]
h.add('wheel', lathe([(.02, -1.1), (3.2, -1.1), (3.4, -.5), (3.4, .7), (2.4, 1.5), (1.2, 2.2), (.02, 2.3)], LAC, 18, tuple(HC), FZ, 30), 'c'); h.add('wheel', ring(3.35, .26, GILT, tuple(HC + Vector((0, 0, -.8))), FZ, 18, 4))
q_ = random.Random(8); L1, L2, n = [], [], 34
for i in range(n): # every tongue leans the way it turns
    a = i / n * math.tau; o = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-math.sin(a), math.cos(a), 0)); k = q_.uniform(.8, 1.2) * (1.35 if i % 3 == 0 else .9); (L1 if i % 3 else L2).append((pol(a, 7.5, q_.uniform(-.7, .7)), o + t * .85 + Vector((0, 0, q_.uniform(-.25, .25))), o * .4 + Vector((0, 0, -1)), 3.6 * k, 1.5, -.18, i % 2, .6))
SFT = [GL(SFL, SFD), GL(SF, SFD)]; h.add('wheel', locks(L1, SFT, 70), 'g'); h.add('wheel', locks(L2, [P3('#2430a8', '#4c5ce0', '#8c5cf0'), P3('#1c2490', '#3c48cc', '#7848e0')], 70))
# the face
FA, FS = HC + Vector((0, .5, -1.4)), 1.32; at_f = lambda sh: moved(sh, I3, FA, FS); F_ = lambda sh, mt='m': both2(h, 'face', at_f(sh), mt)
PLM, PLMD = _t('#48184c', '#a45090'), _t('#2c0e38', '#682c68')
row = lambda y, *p: [(x, y, z) for x, z in p] + [(0, y, 1.4)]
h.add('face', at_f(carved([row(3.7, (0, -.9), (.8, -.8), (1.6, -.4), (1.8, .3)), row(2.7, (0, -2.0), (1.0, -2.1), (2.2, -1.5), (2.9, .1)), row(1.75, (0, -2.6), (1.2, -3.2), (2.8, -2.2), (3.4, .1)), row(1.0, (0, -2.7), (.95, -2.1), (2.4, -1.6), (3.3, .1)), row(.25, (0, -3.7), (1.0, -2.6), (2.5, -2.3), (3.4, .1)), row(-.55, (0, -4.3), (1.35, -3.3), (2.9, -2.4), (3.2, .1)), row(-1.25, (0, -3.1), (1.3, -3.2), (2.6, -2.4), (2.9, .1))], [PLM, PLMD], lambda i, j: 1 if i == 2 and j < 3 else 0, 24)))
h.add('jaw', at_f(carved([row(-1.9, (0, -2.4), (1.2, -2.6), (2.3, -2.0), (2.7, .1)), row(-2.8, (0, -3.3), (1.2, -3.1), (2.1, -1.9), (2.4, .1)), row(-3.8, (0, -2.8), (.8, -2.5), (1.3, -1.6), (1.5, .1))], [PLMD, PLM], lambda i, j: 0 if i == 0 else 1, 24))); h.add('face', at_f(box((0, -1.6, -1.4), (4.2, 1.2, 1.6), INK))); h.add('jaw', at_f(ball((0, -1.75, -2.0), (1.6, .34, .8), SFL, None, 1)), 'g')
F_(carved([[(0, .3, -3.6), (.5, .2, -3.3), (.4, -.1, -3.2)], [(0, .1, -4.4), (1.15, -.2, -3.7), (.9, -.75, -3.4)], [(0, -.7, -4.5), (1.4, -.75, -3.5), (.9, -1.0, -3.2)]], [PLM], None, 22)); F_(plate([(-.26, -.1), (.1, -.2), (.28, .08), (0, .2)], .3, INK, rot(0, -28, 0), (.6, -.78, -4.2))); F_(tube([(1.3, -.1, -3.2), (2.2, .1, -2.75), (3.0, .7, -1.7)], [.18, .42, .06], PLM, 5, 5, .8, (0, 1, 0), 26))
m = rot(0, -24, 0) @ rot(0, 0, 20); C = Vector((1.62, 1.02, -2.35)); F_(plate([(-1.0, -.24), (-.2, -.56), (.8, -.36), (1.2, .26), (.2, .5), (-.7, .24)], .4, INK, m, tuple(C))); F_(ball(tuple(C + m @ Vector((.02, -.06, -.2))), (.74, .34, .16), '#f0a010', m, 2), 'g'); F_(ball(tuple(C + m @ Vector((-.08, -.06, -.34))), (.17, .24, .1), INK, m, 1))
for q, sg in ((1, 'browR'), (-1, 'browL')):
    s_ = lambda sh, q=q: sh if q > 0 else mirror(sh); h.add(sg, at_f(s_(tube([(.35, 1.55, -3.4), (1.5, 2.0, -3.3), (2.7, 2.9, -2.5), (3.3, 4.0, -1.8)], [.34, .62, .5, .04], PLMD, 6, 8, .8, (0, 1, 0), 26)))); h.add(sg, at_f(s_(locks([((.9 + .6 * i, 2.0 + .32 * i, -3.3 + .28 * i), (.5 + .18 * i, 1, -.05), (0, .2, -1), 1.9 + .3 * i, .8, -.1, i % 2, .5) for i in range(4)], SFT))), 'g')
F_(tube([(1.2, 3.1, -1.6), (2.3, 4.5, -1.9), (2.9, 6.2, -1.2), (2.7, 7.8, .2)], [.72, .6, .4, .04], IVO, 8, 10, .85), 'm'); F_(ring(.72, .15, GILT, (1.35, 3.35, -1.65), turn_to((.6, 1, -.1)), 10, 4))
for x, z, L in ((.4, -3.15, .5), (.85, -3.2, .55), (2.0, -2.7, .5)): F_(claw((x, -1.2, z), (0, -1, 0), L, .22, IVO, 0))
F_(claw((1.45, -1.1, -3.1), (.12, -1, -.12), 1.5, .32, IVO, 0, 6)); [both2(h, 'jaw', at_f(sh)) for sh in [claw((2.0, -2.1, -2.3), (.2, 1, -.25), 2.1, .36, IVO, 0, 6)] + [claw((x, -2.0, z), (0, 1, 0), .5, .2, IVO, 0) for x, z in ((.35, -2.5), (.85, -2.55), (1.35, -2.5))]]
h.add('beard', at_f(locks([((x, -3.0 - .1 * abs(x), -2.7 + .5 * abs(x)), (x * .28, -1, -.12), (x * .2, -.2, -1), 3.6 - .7 * abs(x), 1.1, .12, i % 2, .5) for i, x in enumerate((-2.0, -1.35, -.7, 0, .7, 1.35, 2.0))], SFT)), 'g'); h.add('beard', at_f(locks([((x, -2.7 - .1 * abs(x), -2.5 + .5 * abs(x)), (x * .34, -1, -.3), (x * .2, -.2, -1), 2.4 - .4 * abs(x), 1.1, .12, i % 2, .5) for i, x in enumerate((-1.7, -1.0, -.3, .3, 1.0, 1.7))], [P3('#2430a8', '#4c5ce0', '#8c5cf0'), P3('#1c2490', '#3c48cc', '#7848e0')])))
F_(locks([((3.1, .8 - .8 * i, -.6), (1, .5 - .55 * i, -.5), (.3, .3, -1), 2.0, .9, -.1, i % 2, .5) for i in range(3)], SFT), 'g')
out['Hellwheel'] = h

# ------------------------------------------------------------------ Storm Tengu: the lord of the pass. He beat the wind in a duel, and it has carried him ever since
t = Asset('StormTengu').seg('body', (0, 10.4, 0)).seg('torso', (0, 11.2, 0), 'body').seg('head', (0, 16.8, -.5), 'torso').seg('mane', (0, 18.6, .8), 'head').seg2('arm', (2.9, 15.6, -.1), 'torso').seg2('fore', (4.9, 12.6, .4), 'arm').seg('spear', (7.0, 13.0, -3.4), 'foreR').seg('fan', (-7.0, 13.2, -3.2), 'foreL').seg2('thigh', (1.5, 10.2, 0), 'body').seg2('calf', (2.2, 6.2, -1.6), 'thigh').seg2('wing', (1.6, 15.6, 1.5), 'torso').seg2('wingB', (8.6, 21.0, 2.8), 'wing').seg('coat', (0, 10.4, .8), 'body')
ROB, ROBD, ROBL = _t('#1c2460', '#4c5cb4'), _t('#121840', '#303c80'), _t('#34408c', '#7c8ce0'); CRM, CRMD = _t('#8c1014', '#e83c28'), _t('#5c0a14', '#a8202080'[:7]); SK = _t('#8c1014', '#e03c28')
t.add('body', blob([ball((0, 10.2, .1), (2.3, 1.6, 1.7), ROB), ball((1.3, 9.4, 0), (1.3, 1.4, 1.4), ROB), ball((-1.3, 9.4, 0), (1.3, 1.4, 1.4), ROB)], .24, 260, 2))
t.add('torso', blob([ball((0, 14.0, 0), (2.9, 2.6, 1.9), ROB), ball((0, 11.8, 0), (2.1, 1.7, 1.6), ROB), ball((2.4, 15.4, 0), (1.3, 1.2, 1.3), ROB), ball((-2.4, 15.4, 0), (1.3, 1.2, 1.3), ROB)], .26, 420, 2))
el = lambda c, r: (lambda u, v: (c[0] + math.sin(math.radians(u)) * r[0] * (1 - .16 * v), c[1] + r[1] * (.5 - v), c[2] - math.cos(math.radians(u)) * r[2] * (1 - .16 * v)))
[t.add('torso', s) for s in lacing(el((0, 13.6, 0), (3.15, 4.4, 2.35)), -100, 100, 0, 1, 4, 10, (LAC, LACL), CORDL, GILT, .16, .1, (0, 13.6, 0))]; [t.add('torso', s) for s in lacing(el((0, 13.6, .1), (3.1, 4.4, 2.2)), 100, 260, 0, 1, 3, 7, (LAC, LACL), CORD, GILT, .16, .1, (0, 13.6, 0))]
t.add('torso', rune(5, lambda x, y: (x, 14.6 + y, -2.62 + .1 * x * x), .95, .14, .12, GILT, (0, 0, -1))); t.add('body', ring(2.45, .42, GILT, (0, 11.0, 0), None, 18, 5, 50, 1)); t.add('body', ring(2.3, .5, VIO, (0, 11.5, 0), None, 18, 5, 50, 1))
for q in (1, -1): [t.add('body', s) for u0, u1 in ((q * 8, q * 52), (q * 60, q * 112), (q * 120, q * 168)) for s in lacing(lambda u, v: (math.sin(math.radians(u)) * (2.5 + 1.6 * v), 10.9 - 3.7 * v, -math.cos(math.radians(u)) * (2.1 + 1.5 * v)), min(u0, u1), max(u0, u1), 0, 1, 3, 4, (LAC, LACL), CORDL, GILT, .14, .1, (0, 11.5, 0))]
# the mask is his face, or his face is the mask
FA, FS = Vector((0, 18.2, -.9)), .84; at_f = lambda sh: moved(sh, rot(4, 0, 0), FA, FS); F_ = lambda sh, mt='m': both2(t, 'head', at_f(sh), mt)
t.add('head', ball((0, 18.2, .2), (1.9, 2.1, 1.9), ROBD, None, 2)); row = lambda y, *p: [(x, y, z) for x, z in p] + [(0, y, 1.6)]
t.add('head', at_f(carved([row(3.3, (0, -1.0), (.9, -.9), (1.7, -.4), (1.9, .4)), row(2.3, (0, -2.0), (1.0, -2.1), (2.1, -1.4), (2.7, .3)), row(1.35, (0, -2.4), (1.1, -2.9), (2.5, -1.9), (3.0, .3)), row(.6, (0, -2.6), (.8, -1.9), (2.1, -1.5), (2.9, .3)), row(-.3, (0, -2.8), (1.0, -2.3), (2.3, -2.0), (2.8, .3)), row(-1.3, (0, -2.6), (1.0, -2.5), (1.9, -1.7), (2.4, .3)), row(-2.0, (0, -1.9), (1.0, -1.9), (1.9, -1.3), (2.2, .3)), row(-2.7, (0, -2.7), (.9, -2.5), (1.6, -1.4), (1.9, .3)), row(-3.5, (0, -2.4), (.6, -2.0), (1.0, -1.1), (1.2, .3))], [CRM, CRMD, INK], lambda i, j: 2 if i == 5 and j < 2 else 1 if i == 2 and j < 3 else 0, 24)))
t.add('head', at_f(carved([[(0, .75, -2.0), (.52, .3, -1.9), (.62, -.45, -1.9), (0, -.75, -2.0)], [(0, .75, -3.6), (.44, .4, -3.5), (.5, -.2, -3.5), (0, -.5, -3.5)], [(0, 1.05, -5.6), (.34, .8, -5.5), (.36, .3, -5.5), (0, .1, -5.5)], [(0, 1.5, -7.4), (.12, 1.4, -7.4), (.12, 1.2, -7.4), (0, 1.12, -7.4)]], [CRM], None, 22)))
m = rot(0, -26, 0) @ rot(0, 0, 24); C = Vector((1.45, .72, -2.05)); F_(plate([(-.86, -.2), (-.2, -.5), (.7, -.34), (1.1, .24), (.2, .44)], .4, INK, m, tuple(C))); F_(plate([(-.66, -.16), (-.14, -.36), (.54, -.24), (.84, .15), (.12, .2)], .4, '#f8b41c', m, tuple(C + m @ Vector((0, 0, -.14)))), 'g')
F_(claw((.9, -1.35, -2.5), (.05, -1, -.1), .8, .2, IVO, 0)); F_(claw((1.1, -2.1, -2.4), (.1, 1, -.1), .9, .22, IVO, 0)); F_(ball((2.75, .1, .3), (.5, 1.0, .7), CRM, None, 1)); F_(ring(.42, .1, GILT, (2.95, -1.1, .2), rot(0, 0, 80), 10, 4))
MN = [P3('#94868c', '#ece2dc', '#fffaf4'), P3('#a89ca0', '#f8f0ea', '#fffdf8')]
F_(locks([((.6 + .5 * i, 1.75 + .28 * i, -2.8 + .3 * i), (1.0, .9 + .25 * i, .1), (0, .3, -1), 1.7 + .45 * i, .8, -.14, i % 2, .5) for i in range(4)], MN)); t.add('head', at_f(locks([((x, -3.0 - .1 * abs(x), -2.3 + .4 * abs(x)), (x * .24, -1, -.12), (x * .2, 0, -1), 4.4 - 1.0 * abs(x), 1.1, .16, i % 2, .5) for i, x in enumerate((-1.5, -.8, 0, .8, 1.5, -.4, .4))], MN)))
q_ = random.Random(4); A = [] # a white mane that the wind never lets go of
for a, z, L, le in ((14, 0, 13, .5), (42, .1, 14, .62), (68, .2, 14.5, .75), (90, 0, 15, .85)):
    for q in ((1, -1) if a < 90 else (1,)): o = Vector((math.cos(math.radians(a)) * q, math.sin(math.radians(a)), 0)); [A.append((Vector((0, 18.7, .3 + k * .5)) + o * 1.75 - Vector((0, .15 * k, 0)), o * (.8 - .12 * k) + Vector((0, .2, .75 + .5 * k)), o * .5 + Vector((0, .3, -.4)), L * .36 * q_.uniform(.85, 1.15) * (1 + .28 * k), 1.7, -.3, (k + int(a)) % 2, .4)) for k in range(4)]
t.add('mane', locks(A, MN)); t.add('mane', locks([(Vector((x, 18.6 - .5 * abs(x), 1.6)), (x * .1, -.55, .8), (0, .4, 1), 8.6 - abs(x), 1.6, -.24, i % 2, .4) for i, x in enumerate((-1.5, -.9, -.3, .3, .9, 1.5))], MN))
t.add('head', lathe([(.02, 0), (.75, 0), (.62, 1.1), (.02, 1.3)], LAC, 6, (0, 20.0, -1.6), rot(-12, 30, 0), 20), 'c'); t.add('head', ring(.76, .12, GILT, (0, 20.05, -1.6), rot(-12, 30, 0), 6, 4))
# arms, sleeves, plates
UA, FA_ = Limb([(2.8, 15.6, -.1), (4.1, 14.4, .4), (4.9, 12.6, .4)], [1.3, 1.2, .95], V3, 1, 9), Limb([(4.9, 12.6, .4), (6.0, 12.6, -1.4), (7.0, 13.0, -3.3)], [.95, .95, .6], (0, 1, 0), 1, 9)
for sg, L in (('arm', UA), ('fore', FA_)): t.add2(sg, L.band(0, 1, ROB if sg == 'arm' else LAC, 5, start=True))
t.add2('arm', ball((4.9, 12.6, .4), .97, ROB, None, 2)); [t.add2('arm', s) for s in lacing(lambda u, v: (3.0 + 2.5 * v + .9 * math.cos(math.radians(u)) * (1 - v * .3), 17.0 - 3.6 * v + .3 * math.cos(math.radians(u)), -.1 - 2.1 * math.sin(math.radians(u))), -72, 72, 0, 1, 4, 4, (LAC, LACL), CORDL, GILT, .2, .12, (2.2, 13.4, 0))]
[t.add2('fore', ring(FA_.r(u) * 1.1, .12, GILT, tuple(FA_.pos(u)), turn_to(FA_.frame(u)[0]), 9, 4)) for u in (.2, .5, .85)]; t.add2('fore', blob([ball((7.0, 13.0, -3.4), (.72, .8, .72), CRM), *[ball((7.0 + .55 * math.cos(a), 13.0 + dy, -3.4 - .5 * math.sin(a)), (.34, .24, .34), CRM) for dy in (-.45, 0, .45) for a in (.4, 1.6, 2.7)]], .14, 200, 1))
SL = [[(4.7 + .9 * i, 12.4 - y, .5 - 1.3 * i) for i in range(3)] for y in (0, 1.7, 3.4, 4.8)]; [t.add2('fore', s) for s in cloth(SL, ROBD, VIO)]; t.add2('fore', tube([SL[-1][0], SL[-1][1], SL[-1][2]], [.13, .13], GILT, 4, 2, 1, V3))
# a glaive, twice as tall as a man
PM = turn_to(Vector((-.08, 1, -.1))); P0 = Vector((7.0, 13.0, -3.5)); W = lambda y: P0 + PM @ Vector((0, y, 0)); t.add('spear', tube([W(-12), W(8)], [.3, .28], LAC, 7, 1, 1, V3), 'c'); [t.add('spear', ring(.36, .12, GILT, tuple(W(y)), PM, 8, 4)) for y in (-11, -9, -2.4, 2.6, 6, 6.8, 7.6)]
[t.add('spear', s) for s in blade([W(8) + PM @ Vector(v) for v in ((0, 0, 0), (-.1, 2.4, 0), (.2, 4.8, 0), (1.2, 7.0, 0), (2.8, 8.4, 0))], [1.0, 1.25, 1.55, 1.4, .05], PM @ Vector((0, 0, 1)), .2, (STLD, STL, STLL), -1, True, .4, .1, 10)]; t.add('spear', lathe([(.02, -.2), (1.0, -.2), (1.0, .1), (.02, .1)], GILT, 8, tuple(W(8)), PM, 30)); t.add('spear', tube([W(-12), W(-13.8)], [.34, .03], STL, 6, 1, 1, V3))
t.add('spear', locks([(W(7.4), (dx, -1, dz), (dx, 0, dz), 3.0, .7, 0, i % 2, .5) for i, (dx, dz) in enumerate(((.5, -.2), (-.2, -.5), (-.4, .4), (.3, .5)))], [P3('#3c1c80', '#7448c8', '#b48cf4'), P3('#2c1464', '#5c34a8', '#9468dc')]))
# the fan that starts the storm: nine white feathers
FP = Vector((-7.0, 13.2, -3.6)); M = rot(0, 14, 0); W = lambda x, y, z=0: FP + M @ Vector((x, y, z)); t.add('fan', tube([W(0, -2.6), W(0, 2.2)], [.3, .26], LAC, 6, 1, 1, V3), 'c')
def feather(p0, d, L, w, f, cols, notch=0.0, r=.45): # a kite-shaped feather with a keel, seen from both sides: tones light half, dark half, keel
    p0, d, f = Vector(p0), Vector(d).normalized(), Vector(f); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); O = [(.18, 0), (.8, .3), (1.0, .66), (.62, .9), (0, 1)]; F = [[], []]
    for sg in (1, -1):
        for (x0, y0), (x1, y1) in zip(O, O[1:]):
            for z in (1, -1): F[0 if sg * z > 0 else 1].append(facing([p0 + d * y0 * L + f * z * w * .13 * (1 - y0 * .8), p0 + d * y0 * L + s * sg * x0 * w * .5, p0 + d * y1 * L + s * sg * x1 * w * .5] + ([p0 + d * y1 * L + f * z * w * .13 * (1 - y1 * .8)] if y1 < 1 else []), f * z))
    return [_shape(F[0], cols[0]), _shape(F[1], cols[1])]
for i in range(9): a = math.radians(-76 + 19 * i); d = M @ Vector((math.sin(a), math.cos(a), 0)); tipc = lambda p, n, lo=rgb('#a8a0b4'), hi=rgb('#fbf6ee'), c=W(0, 2): mix(mix(lo, hi, .55 + .4 * n[1] - .2 * n[2]), rgb('#6c34c0'), smooth(4.9, 6.4, (Vector(p) - c).length)); [t.add('fan', s) for s in feather(W(math.sin(a) * .6, 1.9 + math.cos(a) * .6, .1 * (i % 2)), d, 5.4 + .9 * math.cos(a), 2.1, M @ Vector((0, 0, -1)), (tipc, tipc))]
t.add('fan', lathe([(.02, 0), (1.3, 0), (1.05, .35), (.02, .5)], GILT, 10, tuple(W(0, 2.2, -.15)), M @ rot(-90, 0, 0), 30)); t.add('fan', ball(tuple(W(0, 2.2, -.6)), .42, SFL, None, 1), 'g'); t.add('fan', gust([W(-6.4, 4.4, -.7), W(-3.5, 9.4, -.9), W(1.5, 10.6, -.9), W(6.2, 8.2, -.7)], .5, '#2c9c94', 12, (0, 0, -1)), 'g')
# legs: one drawn up, both on clogs with a single tooth
for q, sg in ((1, 'R'), (-1, 'L')):
    hp = Vector((q * 1.5, 10.2, 0)); kn = Vector((2.4, 7.0, -3.2)) if q > 0 else Vector((-2.1, 5.8, -1.0)); an = Vector((2.3, 3.0, -1.0)) if q > 0 else Vector((-2.3, .8, .8)); t.segs['calf' + sg]['pivot'] = tuple(kn)
    t.add('thigh' + sg, tube([hp, hp.lerp(kn, .5) + Vector((0, 0, .1)), kn], [1.5, 1.7, 1.25], ROB, 10, 5)); t.add('thigh' + sg, ball(tuple(kn), 1.2, ROB, None, 2)); u_ = (an - kn).normalized()
    t.add('calf' + sg, tube([kn, kn + u_ * 1.4, kn + u_ * 1.9, an], [1.25, 1.45, .8, .55], lambda p, n, y=(kn + u_ * 1.75).y: ROBD(p, n) if p[1] > y else CRM(p, n), 10, 6)); [t.add('calf' + sg, s) for s in lacing(lambda u, v: tuple(kn + u_ * (1.0 + 2.2 * v) + Vector((math.sin(math.radians(u)) * (1.3 - .5 * v), 0, -math.cos(math.radians(u)) * (1.3 - .5 * v)))), -70, 70, 0, 1, 2, 4, (LAC, LACL), CORDL, GILT, .14, .1, tuple(kn + u_ * 2))]
    fm = rot(-26, 0, 0) if q > 0 else rot(-34, 0, 0); G = lambda x, y, z: tuple(an + fm @ Vector((x, y, z))); t.add('calf' + sg, blob([ball(G(0, -.5, -.5), (.62, .45, 1.2), CRM)], .16, 90, 1)); t.add('calf' + sg, box(G(0, -1.1, -.5), (1.5, .3, 3.4), LACL, fm, .08)); t.add('calf' + sg, box(G(0, -2.1, -.3), (1.3, 1.8, .4), LAC, fm)); t.add('calf' + sg, tube([G(-.6, -.9, -.2), G(0, .15, -1.3), G(.6, -.9, -.2)], [.13, .13, .13], VIO, 4, 5))
# a torn coat behind him
CT = [[(x * (1 + .13 * k), 10.8 - 2.1 * k + .25 * math.sin(x * 2 + k), 1.5 + .7 * k + .35 * math.cos(x * 1.5 + k)) for x in (-2.4, -1.45, -.5, .5, 1.45, 2.4)] for k in range(4)]; [t.add('coat', s) for s in cloth(CT, ROBD, VIO)]; F = []
for i in range(5): a, b = Vector(CT[3][i]), Vector(CT[3][i + 1]); f = [a, b, (a + b) / 2 + Vector((.2 * (i - 2), -2.6 + .9 * (i % 2), .9))]; F += [facing(f, (0, 0, 1)), facing([v - Vector((0, 0, .08)) for v in f], (0, 0, -1))]
t.add('coat', _shape(F, ROBD))
# wings like a cloak of night: the bow of each stands higher than his head, and the feathers hang from it to the ground
WF, WFD, WFV = _t('#201c3c', '#585484'), _t('#14122a', '#3a3660'), _t('#3c2468', '#8058c0')
W1, W2 = Limb([(1.4, 15.4, 1.6), (4.6, 18.4, 2.8), (8.6, 21.0, 2.8)], [1.2, 1.0, .85], V3), Limb([(8.4, 21.0, 2.8), (10.8, 22.6, 2.0), (12.0, 24.6, .6)], [.9, .7, .1], V3)
t.add2('wing', W1.band(0, 1, WF, 6, start=True)); t.add2('wingB', W2.band(0, 1, WF, 5, start=True)); FC = ((WF, WFD), (WFD, WF), (WFV, WF))
for i in range(7): u = .08 + i * .145; a = math.radians(-2 + 4.2 * i); [t.add2('wing', s) for s in feather(W1.pos(u) + Vector((0, -.3, .3 * (i % 2))), (math.sin(a), -math.cos(a), .1), 10.5 + 1.0 * i, 2.7, (-.15, 0, -1), FC[(i % 3 == 1) * 2 if i % 2 else 0])]
for i in range(8): u = i / 7; a = math.radians(20 + 13.5 * i); [t.add2('wingB', s) for s in feather(W2.pos(.02 + .8 * u) + Vector((0, 0, .3 * (i % 2))), (math.sin(a), -math.cos(a), -.05), 16.0 - 5.6 * u ** 1.4, 2.7 - .5 * u, (-.2, 0, -1), FC[2 if i % 3 == 2 else i % 2])]
for L, sg, n in ((W1, 'wing', 7), (W2, 'wingB', 4)):
    for face in (-1, 1): t.add2(sg, locks([(L.pos((i + .5 * (r % 2) + .3) / n) + Vector((0, .5 - .75 * r, face * (.75 - .1 * r))), (.18 if sg == 'wing' else .5, -1, 0), (0, 0, face), 3.4 + .5 * r, 1.7, -.04, (i + r) % 2, .25) for r in (2, 1, 0) for i in range(n)], [P3('#201c3c', '#585484', '#8480b4'), P3('#181530', '#403c6c', '#6864a0')]))
t.add2('wingB', claw((8.6, 21.6, 2.6), (.1, 1, -.4), 2.0, .36, GILT, 0))
out['StormTengu'] = t

SIZES = dict(GaleReaper=18, Hellwheel=22, StormTengu=26)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], 'fqsb', BG)
    sys.exit()
finish(out, SIZES, sys.argv, BG)
