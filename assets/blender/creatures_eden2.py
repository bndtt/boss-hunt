"""Iron Eden's two strongest and its boss.   sh tools/blender.sh creatures_eden2.py [-- try Siegetail | -- look back Siegetail]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from eden_kit import *
from eden_kit import _t, _shape
out = {}
BG = (.42, .60, .54)

# ------------------------------------------------------------------ Siegetail: it was built to break one wall. The wall has been gone for nine hundred years; the gun is still loaded
s = Asset('Siegetail').seg('body', (0, 5, 0)).seg2('arm', (2.9, 4.9, -5.0), 'body').seg2('claw', (7.0, 5.4, -7.4), 'arm').seg2('pinch', (7.2, 4.4, -9.0), 'claw').seg('tailA', (0, 6.2, 5.4), 'body').seg('tailB', (0, 12.2, 9.4), 'tailA').seg('gun', (0, 18.4, 5.6), 'tailB').seg('core', (0, 17.6, .6), 'gun')
RED, REDL = '#e01418', '#ff4020'; POP, POPL = pet('#a00810', '#f03020'), pet('#c01c10', '#ff5a38')
HULL = [[(0, 5.5, -7.6), (1.2, 5.35, -7.5), (1.9, 4.6, -7.2), (1.3, 3.6, -7.0), (0, 3.4, -7.0)], [(0, 6.7, -5.2), (1.8, 6.3, -5.1), (3.0, 4.9, -5.0), (2.0, 3.0, -5.0), (0, 2.7, -5.0)], [(0, 7.6, -1.2), (2.3, 7.0, -1.2), (3.7, 5.1, -1.2), (2.4, 2.9, -1.2), (0, 2.5, -1.2)], [(0, 7.4, 2.8), (2.0, 6.8, 2.8), (3.2, 5.1, 2.8), (2.1, 3.1, 2.8), (0, 2.8, 2.8)], [(0, 6.9, 6.0), (1.1, 6.6, 6.0), (1.7, 5.6, 6.0), (1.1, 4.4, 5.8), (0, 4.2, 5.8)]]
s.add('body', loft(HULL, [DARK, IVOD, DARKD], lambda i, j: 2 if j == 3 else 1 if i == 0 and j < 2 else 0, 2, 26))
for i, (z, r, k) in enumerate(((-3.9, 3.5, 5.0), (-1.5, 3.95, 5.0), (.9, 3.8, 4.95), (3.1, 3.2, 4.9), (4.9, 2.5, 4.9))): s.add('body', greave((0, k - .75, z - 1.5), (0, k - .7, z + 1.3), [r * .96, r * 1.02, r * .92], UP, 97, (.12, .34), .14, .24, (CRIM[0], CRIM[1], IVO, CRIM[1], CRIM[0])[i], BRA, 3, 6, .16))
B2 = lambda sg, sh, mt='m': both2(s, sg, sh, mt)
# the face: a wedge under a brow, four eyes, two pairs of shears
s.add('body', armor([[(-1.7, 4.9, -7.7), (0, 5.2, -8.5), (1.7, 4.9, -7.7)], [(-2.3, 5.9, -6.8), (0, 6.5, -7.6), (2.3, 5.9, -6.8)], [(-2.5, 6.9, -4.9), (0, 7.9, -5.2), (2.5, 6.9, -4.9)]], (0, 4, -5), IVOL, BRA, .24, 5, 4, .15, lin=True))
for x, y, z, w in ((.85, 4.55, -7.7, 1.25), (1.75, 4.95, -7.15, .8)): [B2('body', sh, mt) for sh, mt in slit((x, y, z), rot(0, -24 if x < 1 else -50, 0) @ rot(0, 0, 16), w, .42, REDL, .35, .3)]
[B2('body', sh, mt) for sh, mt in blade([(.9, 3.9, -7.2), (1.7, 3.6, -8.6), (1.1, 3.1, -9.8), (.25, 3.0, -10.0)], [.7, .8, .5, .03], .16, (0, 1, .2), IVOL, BRAL, None, 7)]
# arms and the shields at their ends
AR = [Vector((2.9, 4.9, -5.0)), Vector((5.2, 6.6, -5.0)), Vector((7.0, 5.4, -7.4))]
s.add2('arm', tube(AR, [.95, .85, .8], DARK, 8, 6)); [s.add2('arm', sh, mt) for sh, mt in joint(AR[0], (.7, .5, 0), 1.05, 1.1)]; s.add2('arm', greave(AR[0] + Vector((.6, .5, 0)), AR[1] + Vector((.6, 0, -.7)), [1.2, 1.35, 1.2], (.2, 1, -.5), 100, (.1, .2), .14, .2, IVO, BRA, 3, 6, .13)); [s.add2('claw', sh, mt) for sh, mt in joint(AR[2], (0, 1, .2), 1.0, 1.7)]
CL = [[(5.9, 7.2, -6.6), (7.7, 8.0, -6.8), (9.4, 6.9, -7.2), (9.5, 5.0, -7.4)], [(5.1, 7.6, -8.9), (7.5, 9.1, -9.0), (9.9, 7.6, -9.2), (10.1, 5.1, -9.2)], [(4.9, 7.0, -11.4), (6.9, 8.6, -11.6), (9.1, 7.4, -11.8), (9.3, 5.4, -11.6)], [(4.6, 6.2, -13.4), (5.7, 7.0, -13.8), (7.0, 6.6, -14.0), (7.4, 5.6, -13.8)], [(4.2, 5.4, -15.4), (4.5, 5.6, -15.6), (4.8, 5.5, -15.7), (4.9, 5.3, -15.6)]]
s.add2('claw', armor(CL, (7.0, 5.0, -10), CRIM[1], BRA, .3, 6, 4, .2, seams=(('u', .3), ('v', .55)), tone=lambda u, v: u < .3 or v > .55, col2=IVO)); s.add2('claw', trace(CL, (7, 5, -10), [(.36, .28), (.5, .28), (.64, .28), (.78, .32), (.88, .4)], .5, REDL, .5), 'g')
s.add2('claw', loft([[(0, 1.6, -.6), (1.4, 1.2, -.6), (1.6, 0, -.6), (1.1, -1.0, -.6), (0, -1.3, -.6)], [(0, 1.9, -2.6), (1.7, 1.4, -2.6), (2.0, 0, -2.6), (1.3, -1.0, -2.6), (0, -1.2, -2.6)], [(0, 1.5, -5.2), (1.1, 1.1, -5.2), (1.3, .2, -5.2), (.8, -.4, -5.2), (0, -.5, -5.2)]], [DARK], None, 2, 28)); cp = s.segs['clawR']['mats']['m'].pop(); s.segs['clawL']['mats']['m'].pop(); s.add2('claw', moved(cp, rot(0, 12, 0), (7.2, 6.0, -6.6)))
[s.add2('claw', sh, mt) for sh, mt in blade([(6.6, 6.0, -10.2), (5.4, 5.6, -12.6), (4.4, 4.9, -14.8), (4.6, 4.2, -16.2)], [1.2, 1.4, .9, .03], .22, (.3, 1, 0), IVOL, BRAL, None, 8, .35)]
s.add2('pinch', armor([[(8.9, 5.2, -8.6), (8.6, 3.5, -8.7), (6.6, 2.7, -8.8)], [(9.0, 4.9, -10.8), (8.4, 3.0, -11.0), (6.0, 2.5, -11.0)], [(7.4, 4.4, -13.4), (6.9, 3.3, -13.6), (5.2, 3.0, -13.4)], [(4.9, 4.1, -15.4), (4.8, 3.8, -15.5), (4.4, 3.8, -15.3)]], (6.8, 5.4, -11), IVO, BRA, .26, 5, 3, .17)); [s.add2('pinch', sh, mt) for sh, mt in blade([(7.4, 4.3, -9.0), (6.4, 4.1, -11.6), (4.6, 4.1, -14.4), (3.6, 4.4, -15.6)], [1.5, 1.4, .9, .03], .24, (.2, -1, 0), IVOL, BRAL, None, 8, .4)]
# six legs like the feet of a gun carriage
for nm, h, k, f in (('A', (3.0, 4.8, -2.6), (7.4, 8.2, -4.0), (10.6, 0, -6.0)), ('B', (3.3, 4.8, .4), (8.2, 8.8, .8), (12.0, 0, 1.2)), ('C', (2.9, 4.8, 3.2), (7.6, 8.4, 5.6), (11.0, 0, 8.4))):
    h, k, f = Vector(h), Vector(k), Vector(f); sg = 'leg' + nm; s.seg2(sg, tuple(h), 'body' if False else None); s.add2(sg, tube([h, k], [.72, .6], DARK, 7, 2)); [s.add2(sg, sh, mt) for sh, mt in joint(h + (k - h) * .1, (k - h), .95, .7, seg=8)[:1] + joint(k, (0, .1, 1), .82, 1.1, seg=9)]; sd = Vector((0, 1, 0))
    s.add2(sg, greave(h + (k - h) * .22, k, [1.05, 1.2, .98], (-.5, 1, 0), 98, (.1, .2), .15, .2, IVO, BRA, 2, 4, .13)); m_ = k.lerp(f, .62); s.add2(sg, tube([k, m_, f.lerp(m_, .5)], [.55, .5, .4], DARK, 6, 3)); s.add2(sg, greave(k, m_, [1.05, 1.15, .7], (1, .55, 0), 100, (.2, .16), .18, .2, CRIM[0], BRA, 3, 4, .13)); [s.add2(sg, sh, mt) for sh, mt in blade([k + Vector((.3, .5, 0)), k + Vector((.9, 1.7, 0)), k + Vector((.9, 3.0, 0))], [.9, .8, .03], .14, (0, 0, 1), IVOL, BRAL, None, 3)]; s.add2(sg, lathe([(.02, 0), (.12, .1), (.62, 1.5), (.74, 2.6), (.5, 3.0), (.02, 3.0)], BRAL, 6, tuple(f), turn_to(m_ - f), 25), 'c')
# the tail, and at its end the gun
TL = Limb([(0, 6.2, 5.2), (0, 8.6, 8.4), (0, 12.6, 10.4), (0, 17.0, 9.0), (0, 18.8, 5.4), (0, 18.4, 3.0)], [1.5, 1.35, 1.2, 1.1, 1.05, 1.0], (1, 0, 0))
s.add('tailA', ribbed([tuple(TL.pos(u)) for u in (0, .22, .45)], [1.35, 1.2, 1.1], DARK, 8, 8, (1, 0, 0))); s.add('tailB', ribbed([tuple(TL.pos(u)) for u in (.44, .65, .86)], [1.1, 1.0, .9], DARK, 8, 8, (1, 0, 0)))
for i in range(8):
    u = .01 + i * .106; sg = 'tailA' if u < .42 else 'tailB'; t, o, _ = TL.frame(u + .05); o = o if o.dot(TL.pos(u) - Vector((0, 11, 3))) > 0 else -o; k = 2.0 - .1 * i; s.add(sg, greave(TL.pos(u), TL.pos(u + .1), [k, k * 1.02, k * .86], o, 118, (.12, .5), .14, .2, (CRIM[0], IVO, CRIM[1])[i % 3], BRA, 2, 4, .13)); q_ = TL.pos(u + .06) + o * k * .9; put(s, sg, blade([q_, q_ + o * 1.1 + t * .5, q_ + o * 1.7 + t * 1.8], [1.0, .8, .03], .14, (1, 0, 0), IVOL, BRAL, None, 4))
G = Vector((0, 17.4, .2)); gd = Vector((0, -.2, -1)).normalized(); gm = turn_to(gd)
s.add('gun', lathe([(.02, -4.4), (1.3, -4.3), (1.9, -3.2), (2.5, -1.4), (2.6, 0), (2.1, .3), (.02, .3)], DARK, 12, tuple(G), gm, 26)); [s.add('gun', ring(r, .24, BRA, tuple(G + gd * y), gm, 14, 5), 'c') for r, y in ((1.75, -3.6), (2.55, -1.5))]
for i in range(4):
    a = math.radians(45 + 90 * i); d = Vector((math.cos(a), math.sin(a), 0)); P = lambda y, r, w=0: G + gd * y + d * r + Vector((-d.y, d.x, 0)) * w; dk = i % 2; R_ = [[P(-3.6, 2.1, -1.0), P(-3.7, 2.5, 0), P(-3.6, 2.1, 1.0)], [P(-1.0, 2.8, -1.75), P(-1.0, 3.35, 0), P(-1.0, 2.8, 1.75)], [P(1.8, 2.9, -1.35), P(1.8, 3.35, 0), P(1.8, 2.9, 1.35)], [P(4.3, 1.9, -.4), P(4.6, 2.0, 0), P(4.3, 1.9, .4)]]; s.add('gun', armor(R_, G, (CRIM[1], IVOL)[dk], BRA, .24, 5, 2, .16, lin=True)); s.add('gun', trace(R_, G, [(.3, .5), (.45, .5), (.6, .5), (.85, .5)], .5, RED, .36), 'g'); put(s, 'gun', blade([P(3.4, 2.5), P(5.4, 2.2), P(7.0, .9)], [.9, .8, .03], .2, Vector((-d.y, d.x, 0)), IVOL, BRAL, None, 5))
put(s, 'gun', core(tuple(G + gd * .5), gd, 1.75, RED, REDL, 16, 6)); s.add('core', ball(tuple(G + gd * 2.0), .95, REDL, None, 2), 'g')
# a field of poppies on its back
q = random.Random(5)
for i, (x, y, z, r) in enumerate(((1.5, 8.05, -2.6, 1.9), (-1.6, 8.3, -.4, 2.1), (1.4, 8.1, 1.6, 1.8), (-1.2, 7.3, 3.6, 1.5))): nn = Vector((x * .22, 1, .05)); adds(s, 'body', moss((x, y, z), nn, r, .28, i + 2, n=12, leaf=.55)); adds(s, 'body', fern((x * 1.35, y + .2, z + .6), (x * .4, 1, .2), 2.4, 5, i + 3, leaf=5))
for i in range(15): x, z = q.uniform(-2.5, 2.5), q.uniform(-4, 4.4); y = 8.6 - .2 * x * x - .05 * z * z; L = q.uniform(1.2, 2.6); p = Vector((x, y - .5, z)); e = p + Vector((x * .25, L, q.uniform(-.5, .3))); s.add('body', tube([p, e], [.07, .06], FERNB, 3, 1)); adds(s, 'body', flower(e, (x * .2, .8, -.8), q.uniform(.7, 1.0), (POP, POPL)[i % 2], DARKD, 5, .45, i, True))
for sg, pts in (('tailA', [(1.6, 6.8, 5.4), (1.9, 9.2, 8.0), (.6, 10.6, 11.2), (-1.5, 12.0, 10.6)]), ): adds(s, sg, vine(pts, .13, 10, 1.0, seed=4, off=(0, 9.4, 8)))
[s.add2('claw', x) for x in moss((8.0, 9.0, -8.2), (.2, 1, .1), 1.5, .3, 9, n=10, leaf=.5) + fern((8.4, 9.0, -7.6), (.4, 1, .4), 2.0, 5, 8, leaf=5)]
out['Siegetail'] = s

# ------------------------------------------------------------------ Grovestrider: carried soldiers once. It has been carrying a garden since, and puts its feet down with care
g = Asset('Grovestrider').seg('body', (0, 17, 0)).seg('garden', (0, 18.5, 0), 'body').seg('treeA', (0, 20, -1.5), 'garden').seg('treeB', (-1.8, 20, 4.4), 'garden').seg('eye', (0, 15.4, -8.6), 'body').seg2('drop', (3.6, 17.0, 0), 'body').seg('roots', (0, 13.6, 2), 'body')
SUN, SUNL = '#f0a008', '#ffd848'; SUNG = Green('#c07808', '#ffd848', (('#d08c10', '#ffdc58'), ('#e8a818', '#fff08c'), ('#a86408', '#f0bc30')), .5)
HL = [[(0, 17.4, -10.8), (.5, 17.3, -10.7), (.7, 16.8, -10.4), (.4, 16.3, -10.2), (0, 16.2, -10.1)], [(0, 18.2, -8.6), (1.9, 18.0, -8.5), (2.6, 16.8, -8.2), (1.6, 14.4, -8.0), (0, 13.7, -7.9)], [(0, 19.0, -4.0), (3.2, 18.8, -4.0), (4.2, 17.3, -4.0), (2.6, 14.0, -4.0), (0, 12.9, -4.0)], [(0, 19.0, 2.0), (3.2, 18.8, 2.0), (4.2, 17.3, 2.0), (2.6, 14.1, 2.0), (0, 13.0, 2.0)], [(0, 18.6, 7.0), (2.0, 18.4, 7.0), (2.7, 17.2, 7.0), (1.7, 15.2, 7.0), (0, 14.4, 7.0)], [(0, 18.2, 10.6), (.4, 18.1, 10.6), (.6, 17.6, 10.6), (.4, 17.0, 10.5), (0, 16.8, 10.5)]]
g.add('body', loft(HL, [MOSSG.base, IVO, IVOD, DARK], lambda i, j: 0 if j == 0 else 1 if j == 1 else 2 if j == 2 else 3, 3, 26, (1, 1), (1.5, 2.5, 3.5)))
for q in (1, -1):
    for z0, z1, k in ((-9.4, -4.6, .9), (-4.7, .6, 1.0), (.5, 5.6, .96), (5.5, 10.0, .8)): R_ = [[(q * 2.6 * k + q * .5, 19.6, z0), (q * 4.0 * k + q * .5, 18.4, z0 + .2), (q * 3.5 * k + q * .4, 16.0, z0 + .6)], [(q * 2.8 * k + q * .5, 19.9, (z0 + z1) / 2), (q * 4.4 * k + q * .5, 18.5, (z0 + z1) / 2), (q * 3.5 * k + q * .4, 15.4, (z0 + z1) / 2 + .4)], [(q * 2.6 * k + q * .5, 19.7, z1), (q * 4.0 * k + q * .5, 18.4, z1 + .3), (q * 3.3 * k + q * .4, 16.2, z1 + .7)]]; g.add('body', armor(R_, (0, 16.5, (z0 + z1) / 2), WOODS[1] if k > .95 else WOODS[0], BRA, .3, 4, 4, .2)); g.add('body', trace(R_, (0, 16.5, (z0 + z1) / 2), [(.2, .62), (.5, .62), (.84, .62)], .3, SUN, .36), 'g')
# the prow is its brow, and under it is the eye
g.add('body', armor([[(-.6, 17.3, -11.4), (0, 17.4, -12.1), (.6, 17.3, -11.4)], [(-2.0, 18.0, -9.7), (0, 19.0, -10.4), (2.0, 17.6, -9.9)], [(-3.0, 18.7, -7.4), (0, 20.3, -7.9), (3.0, 18.7, -7.4)], [(-2.6, 19.9, -5.0), (0, 21.6, -4.8), (2.6, 19.9, -5.0)]], (0, 16, -7), IVOL, BRA, .32, 7, 4, .2, lin=True, seams=(('u', .5),), tone=lambda u, v: u > .5, col2=WOODS[1]))
put(g, 'eye', core((0, 14.9, -9.3), (0, -.26, -1), 1.95, SUN, SUNL, 18, 8))
for sh, mt in blade([(1.7, 16.4, -9.0), (3.0, 14.6, -10.4), (2.4, 12.4, -11.6), (.9, 10.9, -11.8)], [1.2, 1.4, .9, .03], .24, (.8, .2, .5), IVOL, BRAL, SUN, 9): both2(g, 'body', sh, mt)
for sh, mt in blade([(1.9, 17.0, -8.6), (4.3, 17.4, -10.6), (6.2, 19.0, -11.6)], [1.1, 1.0, .03], .2, (0, 1, -.4), IVOL, BRAL, None, 6): both2(g, 'body', sh, mt)
# what it carries
def tree(sg, base, H, r, green, seed, lean=(0, 0), n=6):
    b = Vector(base); t = b + Vector((lean[0], H, lean[1])); m_ = b.lerp(t, .5) + Vector((lean[1] * .5 + .5, 0, -lean[0] * .4)); g.add(sg, tube([b - UP * .5, m_, t], [r * .2, r * .12, r * .08], BARK, 7, 7, 1, (.1, 0, 1), 28, 2.0, .12)); rnd = random.Random(seed)
    adds(g, sg, crown(t + UP * r * .3, (r * .72, r * .46, r * .7), green, seed, 44, r * .2))
    for i in range(n): a = i * math.tau / n + seed; e = t + Vector((math.cos(a) * r * .86, r * rnd.uniform(-.34, .06), math.sin(a) * r * .8)); g.add(sg, tube([m_.lerp(t, .3 + .1 * (i % 4)), t.lerp(e, .5) - UP * .12 * r, e], [r * .08, r * .06, .05], BARK, 5, 3)); k = rnd.uniform(.4, .54); adds(g, sg, crown(e, (r * k, r * k * .62, r * k), green, seed + i + 1, 22, r * .2))
tree('treeA', (.3, 19.2, -1.0), 5.6, 5.6, SUNG, 3, (.8, .4)); tree('treeB', (-1.9, 19.0, 5.8), 2.8, 3.2, WOODG, 8, (-.9, .8), 4)
for z in (-6.9, 3.9): [g.add2('drop', w) for w in water([(3.6, 19.75, z), (5.2, 19.1, z), (5.5, 14, z), (5.6, 7.5, z), (5.7, 1.6, z)], [.8, 1.2, 1.1, 1.3, 1.6], 3, n=7, wide=(1, 0, .8))] # it waters every place it walks over
for i, (x, y, z, r) in enumerate(((1.6, 19.1, -5.2, 2.0), (-2.0, 19.2, -3.0, 2.3), (2.1, 19.2, 2.4, 2.4), (-1.6, 19.1, 1.4, 2.2), (.8, 18.8, 6.6, 1.9))): adds(g, 'garden', moss((x, y - .1, z), (0, 1, 0), r, .42, i, n=12, leaf=.6)); adds(g, 'garden', fern((x * 1.35, y + .3, z + .3), (x * .3, 1, -.1), 2.6, 5, i, leaf=5))
for i, (x, z, k) in enumerate(((2.9, -4.0, .8), (-3.0, -4.4, .9), (3.2, .6, .9), (-3.2, -.6, .75), (2.6, 4.8, .8), (-1.0, -6.4, .85), (1.2, -6.6, .7))): adds(g, 'garden', flower((x, 20.3, z), (x * .25, .8, -.8), k * 1.15, WHITEF if i % 2 else YOLK, YOLK, 5, .3, i))
for i, (x, z, L) in enumerate(((4.3, -6.2, 5.5), (4.7, -2.4, 8.0), (4.6, 2.2, 6.4), (4.1, 6.0, 4.6))): [g.add2('drop', w) for w in vine([(x - 1.0, 19.9, z), (x + .3, 18.6, z), (x + .2, 18.6 - L * .5, z + .2), (x, 18.6 - L, z)], .11, 8, .95, seed=i + 2)]; k_ = Vector((x, 18.6 - L, z)); g.add2('drop', crown(tuple(k_), (.5, .8, .5), SUNG, i, 9, .5, .1, 1)[0])
for i in range(5): a = i * 1.26; g.add('roots', tube([(math.cos(a) * 1.0, 13.8, 1 + math.sin(a) * 3.6), (math.cos(a) * 1.6, 11.8 - .3 * i, 1.2 + math.sin(a) * 3.9), (math.cos(a) * 1.2, 9.4 - .5 * (i % 3), 1 + math.sin(a) * 3.4)], [.42, .26, .04], BARK, 5, 5, 1, (.1, 0, 1), 30, 1, .1))
# legs like the piers of a bridge
for f, z, e in (('F', -4.6, -1), ('B', 4.8, 1)):
    h, k, a_ = Vector((3.4, 16.8, z)), Vector((8.8, 19.6, z + e * 6.0)), Vector((10.6, 1.0, z + e * 5.4)); g.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(k), 'leg' + f); L1 = lambda L, sg='leg' + f: [g.add2(sg, sh, mt) for sh, mt in L]; L2 = lambda L, sg='shin' + f: [g.add2(sg, sh, mt) for sh, mt in L]
    g.add2('leg' + f, tube([h, h.lerp(k, .5) + UP * .4, k], [1.15, 1.0, .85], DARK, 8, 4)); L1(joint(h + (k - h) * .12, k - h, 1.5, 1.0)); g.add2('leg' + f, greave(h + (k - h) * .2, k + (k - h) * .02, [1.5, 1.75, 1.4], (-.4, 1, 0), 105, (.1, .16), .16, .26, WOODS[0], BRA, 3, 4, .18)); L2(joint(k, (0, 0, 1), 1.25, 1.9)); L2(blade([k + UP * .7, k + Vector((.6, 2.6, e * .6)), k + Vector((.5, 5.0, e * 1.8))], [1.6, 1.4, .03], .22, (0, 0, 1), IVOL, BRAL, SUN, 6))
    m1, m2 = k.lerp(a_, .4), k.lerp(a_, .8); g.add2('shin' + f, tube([k, m1, a_], [.95, .7, .5], DARK, 8, 4)); g.add2('shin' + f, greave(k - UP * .2, m1, [1.5, 1.7, 1.25, .8], (.7, 0, -1), 92, (.2, .34), .2, .26, WOODS[1], BRA, 4, 4, .18, seams=(('u', .5),), tone=lambda u, v: u > .5, col2=IVO)); g.add2('shin' + f, greave(m1 - UP * .9, m2, [.95, 1.0, .66], (.7, 0, -1), 92, (.24, .24), .2, .2, IVO, BRA, 4, 4, .14)); [g.add2('shin' + f, ring(r, .16, BRAL, tuple(k.lerp(a_, u)), turn_to(a_ - k), 10, 4), 'c') for u, r in ((.84, .74), (.89, .7))]
    g.add2('shin' + f, lathe([(.02, 1.9), (.62, 1.9), (.95, 1.2), (1.7, .4), (1.85, 0), (.02, 0)], DARK, 10, (a_.x, 0, a_.z), None, 30))
    for i in range(4): a = math.radians(45 + 90 * i); d = Vector((math.cos(a), 0, math.sin(a))); g.add2('shin' + f, tube([Vector((a_.x, .9, a_.z)) + d * .9, Vector((a_.x, .95, a_.z)) + d * 2.0, Vector((a_.x, .12, a_.z)) + d * 2.9], [.5, .42, .03], BRAL, 5, 3, 1, (.1, 0, 1)), 'c')
    [g.add2('shin' + f, w) for w in vine([m1 + Vector((1.2, 1.4, 0)), m1 + Vector((0, .2, -1.3)), m1 + Vector((-1.0, -1.4, 0)), m1 + Vector((0, -3, 1.0)), m1 + Vector((1.0, -4.4, 0))], .11, 8, .95, seed=3, off=tuple(m1 - UP))]; [g.add2('leg' + f, w) for w in moss(h.lerp(k, .62) + UP * 1.75, (-.3, 1, 0), 1.4, .35, 4, n=8, leaf=.5)]
out['Grovestrider'] = g
_b = pathlib.Path(__file__).parent / 'creatures_eden_boss.py'
if _b.exists(): exec(compile(_b.read_text(), 'creatures_eden_boss.py', 'exec'))

if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index("try") + 1:] if n in out]: view(nm, out[nm], dict(Siegetail=22, Grovestrider=31, Heartwood=66)[nm])
    sys.exit()
finish(out, dict(Siegetail=24, Grovestrider=34, Heartwood=72), sys.argv, BG)
