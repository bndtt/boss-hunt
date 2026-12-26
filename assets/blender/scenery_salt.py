"""Saltlick Observatory's scenery and its boss gate: the field where they come down, the workshop, the instruments, the salt garden, the ladders; at the end the observatory itself.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_salt.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from salt_kit import *
from salt_kit import _t, _shape
import region_kit
fresh()
S = Asset('SaltScenery'); I3 = Matrix.Identity(3); UP = Vector((0, 1, 0)); W2 = 26.7
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, shapes, mt='m'): [S.add(nm, s, mt) for s in shapes]
def P_(nm, things): put(S, nm, things)
# sand at night: turquoise where the sky looks at it, violet where nobody does
def SAND(p, n): return mix(mix(rgb('#3a2a68'), rgb('#5c4c98'), .5 - .4 * n[2]), rgb('#4c9ca4'), smooth(-.05, .85, n[1]))
def SANDL(p, n): return mix(rgb('#4c4488'), rgb('#78bcb8'), smooth(-.1, .85, n[1]))
def STRATA(p, n): # rock in layers, the way old sea beds are
    k = .5 + .5 * math.sin(p[1] * .95 + .5 * math.sin(p[0] * .11)); c = mix(mix(rgb('#30245c'), rgb('#54448c'), .5 - .4 * n[2]), rgb('#7c5490'), .6 * smooth(.62, .8, k)); c = mix(c, rgb('#346c8c'), .6 * smooth(.3, .12, k)); return mix(c, rgb('#4c9ca4'), smooth(.35, .85, n[1]))
SLT = [_t('#6c68a4', '#c4bce0'), _t('#4c7c98', '#9cd0d4'), _t('#8c6c90', '#d8b4c4')]; CACT, CACTL = _t('#14503c', '#4ca880'), _t('#2c7858', '#84d0a4')
CANV, CANVD = _t('#a08468', '#e8d0ac'), _t('#705468', '#b08c94')
def st(at, r, m=None, lit=True, odd=None, back=True, th=.3): # a star for the crowd: 30 to 60 triangles
    at, m = Vector(at), m or I3; o = [(s, 'm') for s in fstar(tuple(at), r, m, th, .46, STR, STRD, odd, (TEAL_, TEA) if (odd or 0) % 2 == 0 else (_t('#b46070', '#ffb8b0'), _t('#84384c', '#d87c80')), back)]
    if lit: o += [(x, 'g') for x in fstar(tuple(at + m @ Vector((0, 0, -(th * .5 + .05) * r))), r * .5, m, th, .46, STG, '#c8780c', None, back=False)]
    if lit and back: o += [(x, 'g') for x in fstar(tuple(at + m @ Vector((0, 0, (th * .5 + .05) * r))), r * .5, m @ rot(0, 180, 0), th, .46, STG, '#c8780c', None, back=False)]
    return o
def dots(nm, n, box_, seed, r=.3): # the stars that are still up
    q = random.Random(seed); (x0, x1), (y0, y1), (z0, z1) = box_; A_(nm, [octa((q.uniform(x0, x1), q.uniform(y0, y1), q.uniform(z0, z1)), r * q.choice([.6, .8, 1.3]), q.choice(['#d8c890', '#a8c8d8', '#c0b0e0']), 1.5) for _ in range(n)], 'g')
def mound(at, r, h, n=11, seed=1, d=1.0, col=SAND, rows=4): # a little dune with a crest
    q = random.Random(seed); x, y, z = at; k = [q.uniform(.86, 1.12) for _ in range(n)]; G = [[Vector((x + math.cos(i / n * math.tau) * r * k[i % n] * e + r * .16 * (1 - e), y + h * (1 - e ** 1.7) * (1 + .1 * math.sin(i * 1.7)), z + math.sin(i / n * math.tau) * r * d * k[i % n] * e)) for i in range(n + 1)] for e in [1 - j / rows for j in range(rows)] + [.02]]; return grid(G, col, 60, (0, 1, 0))
def string(nm, p0, p1, sag, n, r, seed=1, lit=True, w=.12, back=False, long_=1.0, m=None): # mended stars on a line
    p0, p1 = Vector(p0), Vector(p1); q = random.Random(seed); f = lambda u: p0.lerp(p1, u) - Vector((0, sag * 4 * u * (1 - u), 0)); A_(nm, [tube([f(i / 8) for i in range(9)], [w] * 3, IVOD, 3, 10, 1, (0, 1, 0))])
    for i in range(n): u = (i + .5) / n; p = f(u); k = r * q.uniform(.8, 1.15); L = q.uniform(.4, 1.6) * long_; A_(nm, [rod(p, p - Vector((0, L + k * .1, 0)), w * .7, IVOD, 3)]); P_(nm, st(tuple(p - Vector((0, L + k, 0))), k, (m or I3) @ rot(0, q.uniform(-25, 25), q.uniform(-16, 16)), lit, q.choice([None, None, 1, 2, 3, 4]), back))
def crate(at, size, m=None, seed=1, n=4, r=.9): # planks, straw, stars
    at, m = Vector(at), m or I3; w, h, d = size; q = random.Random(seed); W = lambda x, y, z: at + m @ Vector((x, y, z)); o = [(box(tuple(W(0, h * .45, 0)), (w * .92, h * .8, d * .92), WODD, m), 'm')]
    for y in (.18, .55, .92): o += [(box(tuple(W(0, h * y, s * d / 2)), (w, h * .26, .2), WOD, m), 'm') for s in (1, -1)] + [(box(tuple(W(s * w / 2, h * y, 0)), (.2, h * .26, d), WOD, m), 'm') for s in (1, -1)]
    for i in range(n): x = (i + .5) / n - .5; o += st(tuple(W(x * w * .8, h + r * .35, (-.15 if i % 2 else .2) * d)), r * q.uniform(.85, 1.1), m @ rot(q.uniform(-20, 10), q.uniform(-20, 20), q.uniform(-30, 30)), i % 2 == 0, i if i % 3 == 0 else None)
    return o
def scp(at, L, r, yaw, tilt, cols, seg=9, fine=True, h=0, glow=LENS): d = rot(0, yaw, 0) @ rot(tilt, 0, 0) @ Vector((0, 0, -1)); at = Vector(at); return scope(at - d * L * .4, at + d * L * .6, r * .62, r, cols, seg, BRS, fine, glow)

# ---- 1: the field where they come down
nm = seg('hookT') # shepherd's crooks, and the night's catch on them
P_(nm, [(tube([(0, 0, 0), (0, 12, 0), (.2, 21, 0), (2.6, 24.6, 0), (6.0, 23.4, 0), (6.6, 20.6, 0)], [.62, .5, .44, .4, .36, .3], WOD, 7, 14, 1, V3), 'm'), (tube([(0, 14, 0), (-3.4, 16.4, 0), (-6.2, 15.4, 0), (-6.4, 13.6, 0)], [.36, .34, .3, .26], WOD, 6, 8, 1, V3), 'm'), (mound((0, 0, 0), 4.0, 1.4, 9, 2), 'm')]); A_(nm, [rod((6.6, 20.8, 0), (6.6, 18.6, 0), .1, IVOD, 3), rod((-6.4, 13.7, 0), (-6.4, 12.2, 0), .1, IVOD, 3)]); P_(nm, mended((6.6, 15.2, 0), 3.5, rot(0, 12, 6), 2) + mended((-6.4, 9.8, 0), 2.6, rot(0, -14, -8), 3)); P_(nm, lamp((0, 1.0, -2.4), 1.3))
nm = seg('netT') # nets on long poles, for those that come down slowly
for x, L, a, tz in ((-1.6, 25, 14, 0), (2.6, 19, -18, 1)):
    d = Vector((math.sin(math.radians(a)), math.cos(math.radians(a)), -.06)).normalized(); p0, p1 = Vector((x, 0, tz)), Vector((x, 0, tz)) + d * L; c = p1 + d * 2.7; m = turn_to(d); A_(nm, [rod(p0, p1, .32, WOD, 6), ring(2.7, .26, BRS, tuple(c), m @ rot(90, 0, 0), 16, 4)]); B_ = lambda t, k: c + m @ Vector((math.cos(t) * 2.6 * k, math.sin(t) * 2.6 * k, 0)) + Vector((0, -2.8 * (1 - k * k), 5.2 * (1 - k)))
    A_(nm, [tube([B_(t, k) for k in (1, .7, .4, .15)], [.09] * 2, CANV, 3, 4, 1, (.1, 1, .2)) for t in [i / 8 * math.tau for i in range(8)]] + [tube([B_(i / 10 * math.tau, k) for i in range(11)], [.09] * 2, CANV, 3, 10, 1, (0, .2, 1)) for k in (.72, .42)]); P_(nm, st(tuple(c + Vector((0, -1.6, 1.8))), 1.7, rot(0, 0, 20), True, 1 if x > 0 else None))
A_(nm, [mound((.4, 0, .4), 4.6, 1.2, 9, 5)])
nm = seg('emberL') # still warm
A_(nm, [mound((0, 0, .4), 3.6, 1.1, 10, 3), ring(2.0, .34, SANDL, (0, .95, 0), None, 12, 4, 70, .7)]); P_(nm, mended((0, 1.9, 0), 2.1, rot(24, 10, 28), 4)); A_(nm, [octa((x, y, z), .2, HOT, 1.2) for x, y, z in ((-1.9, .75, -.9), (1.6, .7, -1.3), (2.5, .5, .6), (-2.7, .45, .7), (.3, .7, -2.2))], 'g')
nm = seg('duneL'); A_(nm, [mound((-.8, 0, 0), 4.2, 2.6, 12, 7, .7), mound((2.6, 0, -1.2), 2.4, 1.2, 9, 8, .8)] + [box((x, y, -1.9 - .5 * i), (3.2 - .7 * i, .16, .22), SANDL, rot(0, 8, -6)) for i, (x, y) in enumerate(((-1.4, 1.25), (-1.0, .75), (-.6, .3)))]); P_(nm, st((2.6, 1.5, -1.6), 1.0, rot(40, 0, 12), True, None, False))
nm = seg('pailL'); P_(nm, [(lathe([(1.2, 0), (1.55, 2.5), (1.7, 2.5), (1.7, 2.75), (1.4, 2.75), (1.3, 2.2), (.02, 2.2)], TEA, 12), 'm'), (tube([(-1.6, 2.5, 0), (-1.2, 3.9, .5), (0, 4.5, .7), (1.2, 3.9, .5), (1.6, 2.5, 0)], [.12] * 4, BRS, 5, 8), 'm')] + st((-.5, 3.1, -.3), 1.15, rot(-10, 10, 20), True, 2) + st((.6, 3.0, .3), 1.0, rot(8, -20, -24), False) + st((2.7, .55, -1.0), .9, rot(70, 0, 30), True, None, True)); A_(nm, [bar((-3.2, .2, .4), (-1.7, 3.6, .6), .3, WOD), box((-3.3, .3, .4), (1.6, .9, .3), BRSD, rot(0, 0, 24))])
nm = seg('craterB') # a big one. Two people and a rope since Tuesday
n = 18; q = random.Random(4); k = [q.uniform(.9, 1.1) for _ in range(n)]; RG = [(11, 0), (8.6, 2.0), (7.4, 2.5), (6.4, 1.9), (4.4, .7), (.4, .4)]
A_(nm, [grid([[Vector((math.cos(i / n * math.tau) * r * k[i % n], h * (1 + .14 * math.sin(i * 2.1)), math.sin(i / n * math.tau) * r * .8 * k[i % n])) for i in range(n + 1)] for r, h in RG], SAND, 60, (0, 1, 0)), rock((-7.6, 1.9, -4.4), (3.4, 2.6, 2.8), STRATA, 3), rock((8.4, 1.6, 2.4), (3.0, 2.6, 2.6), STRATA, 6)]); P_(nm, mended((0, 5.6, .2), 6.0, rot(-10, 8, 16), 3)); A_(nm, [tube([(-2.6, 7.4, -1.6), (-7, 5.6, -4.4), (-11, 2.6, -6.6)], [.2] * 3, IVOD, 5, 6), rod((-11, 0, -6.8), (-11.6, 3.6, -7.0), .36, WOD, 5), tube([(3.0, 7.0, -1.6), (7.4, 5.0, -4.0), (10.6, 2.6, -5.6)], [.2] * 3, IVOD, 5, 6), rod((10.6, 0, -5.6), (11.2, 3.6, -5.8), .36, WOD, 5)] + [octa((math.sin(a) * 5.2, 1.3, -math.cos(a) * 4.4), .3, HOT, 1.2) for a in [i * .9 for i in range(7)]][:4]); A_(nm, [octa((math.sin(a) * 5.4, 1.5, -math.cos(a) * 4.4), .26, HOT, 1.2) for a in [.3 + i * .8 for i in range(8)]], 'g')
nm = seg('cartB') # home with the catch
A_(nm, [box((0, 3.6, 0), (11, .5, 6.6), WOD)] + [box((0, 4.9 + 1.0 * i, s * 3.4), (11.4, .7, .3), WOD) for i in (0, 1) for s in (1, -1)] + [box((s * 5.6, 5.0, z), (.4, 3.0, .4), WODD) for s in (1, -1) for z in (-3.3, 3.3)] + [bar((5.6, 3.6, z), (11.4, 1.6, z * .7), .4, WODD) for z in (-1.8, 1.8)] + [mound((0, 3.7, 0), 5.2, 2.0, 10, 3, .56, CANV)])
for x in (-3.4, 3.4):
    for z in (-4.0, 4.0): A_(nm, [ring(2.6, .3, WODD, (x, 2.8, z), rot(90, 0, 0), 16, 4), lathe([(.6, -.4), (.6, .4), (.02, .4)], BRS, 8, (x, 2.8, z), rot(90, 0, 0), 30)] + [bar(Vector((x, 2.8, z)), Vector((x + math.cos(a) * 2.5, 2.8 + math.sin(a) * 2.5, z)), .24, WOD) for a in [i / 6 * math.tau for i in range(6)]])
q = random.Random(9)
for i, (x, y, z, r) in enumerate(((-3.4, 6.0, -.8, 2.0), (-.6, 6.9, .2, 2.6), (2.6, 6.2, -.6, 2.1), (4.2, 5.8, 1.0, 1.6), (.9, 5.8, -2.2, 1.6), (-2.2, 5.8, -2.4, 1.5))): P_(nm, st((x, y, z), r, rot(q.uniform(-20, 20), q.uniform(-20, 20), q.uniform(-30, 30)), i % 3 != 2, (2, None, 3, 1, None, 4)[i]))
P_(nm, lamp((-5.6, 6.6, -3.3), 1.1))

# ---- 2: the workshop
nm = seg('forgeT') # a stove on which nothing is ever quite finished
A_(nm, [lathe([(4.4, 0), (4.6, 1.2), (4.0, 1.4), (3.9, 7.4), (3.2, 9.6), (1.7, 11.4), (1.5, 21.4), (2.1, 21.6), (2.1, 22.6), (1.3, 22.6), (1.2, 21), (.02, 21)], STRATA, 14, hard=35), ring(4.0, .34, BRS, (0, 7.2, 0), None, 16, 4), ring(1.64, .24, BRS, (0, 14, 0), None, 12, 4), ring(1.62, .24, BRS, (0, 18, 0), None, 12, 4), box((0, 4.0, -3.7), (4.4, 4.2, 1.0), BRSD, None, .3)] + [box((-1.35 + .9 * i, 4.0, -4.35), (.28, 3.2, .3), PLUMD) for i in range(4)]); A_(nm, [box((0, 4.0, -4.1), (3.4, 3.2, .3), LMP)] + [octa((x, y, z), .22, STG, 1.5) for x, y, z in ((.4, 24, 0), (-.5, 25.6, .3), (.8, 27.2, -.2), (-.2, 29, 0))], 'g'); P_(nm, scope((1.6, 9.6, -2.2), (6.4, 12.4, -3.4), .4, .8, (COR, COR), 7, BRS, False, None)); A_(nm, [box((4.6, 1.0, -2.6), (2.0, 2.0, 2.0), WODD), box((-4.6, .8, -2.8), (1.8, 1.6, 1.8), WOD, rot(0, 24, 0))]); P_(nm, st((4.6, 2.8, -2.8), 1.3, rot(-70, 0, 0), True, 2, False))
nm = seg('rackT') # points, sorted by length
A_(nm, [box((s * 4.4, 11, z), (.6, 22, .6), WODD) for s in (1, -1) for z in (-1.2, 1.2)] + [box((0, y, 0), (9.6, .5, 3.2), WOD) for y in (3, 8, 13, 18)] + [box((0, 22, 0), (10.4, .6, 3.8), WODD), box((0, 11, 1.4), (8.8, 21, .2), PLUMD)])
q = random.Random(5)
for j, y in enumerate((3.25, 8.25, 13.25, 18.25)):
    for i in range(4):
        x = -3.3 + 2.2 * i + q.uniform(-.2, .2); c = (STR, TEA, COR, IVO, NITL, STR)[(i * 2 + j) % 6]
        if (i + j) % 3 == 0: P_(nm, st((x, y + 1.35, -.6), 1.4, rot(-8, q.uniform(-14, 14), 0), True, i % 5, False))
        elif (i + j) % 3 == 1: A_(nm, [lathe([(.75, 0), (.85, 1.4), (.6, 1.8), (.6, 2.2), (.02, 2.3)], c, 8, (x, y, -.4)), ring(.66, .12, BRS, (x, y + 1.85, -.4), None, 8, 3)])
        else: A_(nm, [_shape(outward([[Vector((x - .7, y, -.9)), Vector((x + .7, y, -.9)), Vector((x, y + 3.2, -.3))], [Vector((x + .7, y, -.9)), Vector((x + .5, y, .6)), Vector((x, y + 3.2, -.3))], [Vector((x - .5, y, .6)), Vector((x - .7, y, -.9)), Vector((x, y + 3.2, -.3))]], (x, y + 1, -.2)), c)])
P_(nm, lamp((3.6, 22.3, -.8), 1.4) + scp((-2.4, 24.0, 0), 7, .9, 30, 24, (IVO, PLUM, IVO), 8, False))
nm = seg('crateL'); P_(nm, crate((0, 0, 0), (4.6, 2.4, 3.0), rot(0, 8, 0), 3, 3, 1.15) + crate((-3.6, 0, -1.2), (2.4, 1.5, 2.2), rot(0, -22, 0), 6, 2, .7))
nm = seg('anvilL') # five-pointed, naturally
A_(nm, [lathe([(1.7, 0), (1.5, .5), (1.35, 1.9), (.02, 1.9)], WOD, 9), box((0, 2.3, 0), (2.4, .8, 1.5), PLUM, None, .15), box((0, 3.1, 0), (1.5, 1.0, 1.1), PLUM), box((-.2, 3.95, 0), (3.8, .9, 1.6), PLUML, None, .15), tube([(1.6, 4.0, 0), (2.6, 4.05, 0), (3.6, 4.25, 0)], [.62, .44, .06], PLUML, 7, 4, .8, (0, 1, .01)), bar((-2.6, 0, -1.6), (-1.5, 3.6, -1.0), .26, WOD), box((-1.4, 3.9, -1.0), (.8, .8, 1.6), BRSD, rot(0, 20, 16))]); P_(nm, st((-.3, 4.75, -.1), 1.7, rot(-78, 0, 10), True, 3, False)); A_(nm, [octa((x, y, z), .16, STG, 1.6) for x, y, z in ((-1.8, 5.4, -.6), (1.2, 5.6, -.8), (.2, 6.3, .3), (-.9, 6.0, .6))], 'g')
nm = seg('toolL'); A_(nm, [box((0, .9, 0), (4.0, 1.8, 2.0), COR, None, .15), box((0, 1.9, 0), (4.2, .3, 2.2), CORD), tube([(-1.5, 2.0, 0), (-1.4, 3.2, 0), (1.4, 3.2, 0), (1.5, 2.0, 0)], [.16] * 4, BRS, 5, 9)] + [rod((x, 1.9, z), (x * 1.3 + .2, 3.0 + h, z), .15, c, 5) for x, z, h, c in ((-1.1, .5, .8, IVO), (-.3, -.4, .3, MUS), (.6, .5, 1.1, TEA), (1.2, -.3, .5, WOD))] + [box((2.9, .3, -1.4), (1.6, .3, .5), BRS, rot(0, 30, 0)), ring(.6, .18, BRS, (3.9, .3, -.8), None, 8, 3)])
nm = seg('spoolL'); A_(nm, [lathe([(1.7, 0), (1.7, .4), (.9, .5), (1.25, .9), (1.3, 1.6), (1.25, 2.3), (.9, 2.7), (1.7, 2.8), (1.7, 3.2), (.02, 3.2)], lambda p, n: WOD(p, n) if p[1] < .55 or p[1] > 2.65 else tuple(x * (.86 + .14 * math.sin(p[1] * 16)) for x in IVO(p, n)), 12, hard=30), tube([(1.2, 1.4, -.4), (2.4, .5, -1.0), (3.0, .14, .2), (1.9, .12, 1.4), (3.6, .12, 1.9)], [.13] * 3, IVO, 4, 12), rod((-.6, 3.2, 0), (1.0, 6.0, -.4), .14, BRSL, 5, .03)]); P_(nm, st((-2.6, .5, -.6), 1.2, rot(-76, 0, 0), True, 1, False)) # for sewing them back on
nm = seg('benchB') # the patient is doing well
A_(nm, [box((0, 4.6, 0), (15, .8, 6.6), WOD, None, .15)] + [box((s * 6.6, 2.2, z), (.9, 4.4, .9), WODD) for s in (1, -1) for z in (-2.4, 2.4)] + [box((0, 1.4, 0), (13.4, .4, 5.0), WODD), box((-4.6, 2.8, -.6), (3.6, 2.4, 3.4), PLUM, None, .1), box((-4.6, 2.8, -2.4), (2.8, .3, .2), BRS), box((3.0, 5.4, 1.6), (2.2, .8, 1.6), BRSD), box((-1.8, 5.8, .2), (.9, 2.0, 1.4), BRSD), box((2.0, 5.8, .2), (.9, 2.0, 1.4), BRSD), rod((2.4, 6.0, .2), (4.4, 6.0, .2), .3, BRS, 6), rod((4.4, 5.2, .2), (4.4, 6.8, .2), .16, BRSL, 5)]); P_(nm, mended((.1, 9.2, .2), 4.4, rot(-6, 0, 8), 1))
A_(nm, [tube([(6.2, 5.0, 1.6), (6.6, 9.6, 1.8), (4.8, 13.0, .8), (2.4, 13.6, -1.0)], [.26, .22, .22, .2], BRS, 6, 9, 1, V3), lathe([(1.7, -1.0), (1.8, -.9), (.8, .5), (.4, .8), (.02, .8)], TEA, 12, (2.2, 13.4, -1.2), rot(24, 0, 16), 30)]); P_(nm, [(lathe([(.02, -.9), (1.2, -.9), (.8, -.5), (.02, -.4)], LMP, 10, (2.2, 13.3, -1.2), rot(24, 0, 16), 30), 'g')] + lamp((-6.4, 5.0, 1.8), 1.2)); A_(nm, [rod((x, 5.05, z), (x + dx, 5.3, z - 1.4), .14, c, 5) for x, z, dx, c in ((-5.6, -1.4, .6, IVO), (-4.4, -1.6, .2, COR), (5.0, -1.4, -.5, MUS))] + [plate(star(1.4, .46), .3, TEA, rot(-90, 0, 0), (-4.4, 5.2, 1.2)), plate([(0, 1.6), (.7, -.4), (-.7, -.4)], .4, STR, rot(-90, 0, 40), (4.8, 5.2, -1.9))])
nm = seg('grindB') # until you can see your face in it
A_(nm, [bar((s * 3.4, 0, z), (s * .6, 8.4, z), .8, WODD) for s in (1, -1) for z in (-1.9, 1.9)] + [lathe([(.02, -1.0), (4.6, -1.0), (5.0, -.7), (5.0, .7), (4.6, 1.0), (.02, 1.0)], lambda p, n: mix(rgb('#5c4c84'), rgb('#a898c0'), .5 + .4 * n[1]), 22, (0, 7.6, 0), rot(90, 0, 0), 35), ring(3.0, .14, BRS, (0, 7.6, -1.05), rot(90, 0, 0), 18, 3), rod((0, 7.6, -3.6), (0, 7.6, 2.8), .5, BRS, 7), bar((0, 7.6, -3.5), (1.8, 9.8, -3.5), .5, BRSD), rod((1.8, 9.8, -3.5), (1.8, 9.8, -5.2), .36, WOD, 6), box((0, 1.6, 0), (8.6, .6, 4.6), WOD), lathe([(1.4, 0), (1.6, 1.6), (1.3, 1.6), (1.2, 1.2), (.02, 1.2)], TEA, 10, (-5.6, 0, -2.4))]); P_(nm, mended((5.4, 10.6, 0), 3.0, rot(0, 0, -30), 4)); A_(nm, [octa((6.6 + .7 * i, 7.2 + .9 * math.sin(i * 2.2) - .3 * i, -.6 + .5 * (i % 3)), .2, STG, 1.7) for i in range(7)], 'g'); P_(nm, st((-5.4, 2.0, -2.5), 1.2, rot(-20, 10, 20), False, 2, False))

# ---- 3: the instruments
nm = seg('scopeT'); A_(nm, tripod((0, 0, 0), 14.6, 5.4, .42, WOD, 0) + [ring(2.0, .16, BRS, (0, 6.6, 0), None, 9, 3)]); P_(nm, [(ball((0, 15.4, 0), 1.1, BRSD, None, 2), 'm')] + scp((0, 17.0, 0), 19, 2.1, 24, 34, (LEA, IVO, TEA), 12) + scp((1.9, 18.6, .4), 6.4, .55, 24, 34, (BRSL, BRS), 7, False, 0, None)); A_(nm, [box((3.2, 1.0, 3.0), (2.4, 2.0, 2.4), WODD, rot(0, 20, 0))])
nm = seg('dishT') # listens. So far: one cough, in 1911
A_(nm, [bar((math.cos(a) * 3.4, 0, math.sin(a) * 3.4), (math.cos(a) * 1.1, 14.6, math.sin(a) * 1.1), .5, BRSD) for a in [math.radians(45 + 90 * i) for i in range(4)]] + [bar(Vector((math.cos(a) * r0, y0, math.sin(a) * r0)), Vector((math.cos(a + math.pi / 2) * r1, y1, math.sin(a + math.pi / 2) * r1)), .26, BRS) for a in [math.radians(45 + 90 * i) for i in range(4)] for r0, y0, r1, y1 in ((3.3, .8, 2.3, 7.4), (2.3, 7.4, 1.3, 13.8))] + [lathe([(1.7, 14.4), (1.7, 15.4), (1.0, 16.4), (.02, 16.4)], BRS, 9)])
DM = rot(38, 20, 0); DC = Vector((0, 18.6, -.8)); DPt = lambda a, r: DC + DM @ Vector((math.cos(a) * r, math.sin(a) * r, 1.4 - .05 * r * r))
for r0, r1, c, c2 in ((.4, 2.4, COR, CORD), (2.4, 6.4, IVO, IVOD)): G = [[DPt(i / 16 * math.tau, r) for i in range(17)] for r in (r0, r1)]; A_(nm, [grid(G, c, 60, tuple(DM @ Vector((0, 0, -1)))), grid([[p + DM @ Vector((0, 0, .16)) for p in r] for r in G], c2, 60, tuple(DM @ Vector((0, 0, 1))))])
A_(nm, [tube([DPt(i / 16 * math.tau, 6.45) for i in range(17)], [.22] * 3, RUS, 4, 16, 1, (0, 1, .1))] + [rod(DPt(a, 6.2), DC + DM @ Vector((0, 0, -5.4)), .13, BRSD, 4) for a in [math.radians(90 + 120 * i) for i in range(3)]] + [ball(tuple(DC + DM @ Vector((0, 0, -5.4))), .7, BRS, None, 1)]); A_(nm, [octa(tuple(DC + DM @ Vector((0, 0, -6.4))), .4, '#e02c1c', 1)], 'g')
nm = seg('globeL'); A_(nm, [lathe([(1.3, 0), (1.4, .4), (.4, .7), (.4, 1.3), (.02, 1.4)], WOD, 9), ball((0, 3.3, 0), 1.75, NIT, None, 2), ring(2.05, .16, BRS, (0, 3.3, 0), rot(90, 26, 0), 18, 4), ring(2.0, .14, BRSL, (0, 3.3, 0), rot(14, 0, 20), 18, 4)]); A_(nm, [octa(tuple(Vector((0, 3.3, 0)) + Vector((math.sin(a) * math.cos(b), math.sin(b), -math.cos(a) * math.cos(b))) * 1.8), .15, '#d8c890', 1) for a, b in ((.2, .3), (.7, -.2), (-.5, .5), (-.9, 0), (0, -.5), (1.3, .5), (2.4, .2), (3.4, .4), (-2.2, -.1), (-1.6, .6))], 'g')
nm = seg('lensL') # for finding the scratch
A_(nm, [lathe([(1.5, 0), (1.5, .35), (.5, .6), (.3, 1.4), (.02, 1.4)], BRSD, 9), rod((0, 1.2, 0), (0, 2.6, 0), .28, BRS, 6), ring(2.0, .32, BRS, (0, 4.7, 0), rot(90, 14, 0), 18, 5), lathe([(1.8, -.12), (1.2, -.3), (.02, -.4), (.02, .4), (1.2, .3), (1.8, .12)], _t('#3c8ca8', '#b8ecf0'), 14, (0, 4.7, 0), rot(90, 14, 0), 60)]); P_(nm, st((2.0, .8, -1.8), 1.0, rot(-60, 0, 10), True, 2, False))
nm = seg('ballsL'); A_(nm, [world((x, r, z), r, c, d, None, 2, i * 3 + 1) for i, (x, z, r, c, d) in enumerate(((-1.5, .2, 1.5, COR, MUS), (1.2, -.6, 1.05, MUS, RUS), (2.6, .8, .8, TEA, TEAL_), (.4, -1.9, .6, NITL, TEAL_)))] + [ring(2.2, .16, BRSL, (-1.5, 1.5, .2), rot(28, 0, 24), 16, 3)]) # planets, for spare
nm = seg('sextL'); m = rot(0, 24, -6); at = Vector((0, .5, 0)); W = lambda x, y, z=0: tuple(at + m @ Vector((x, y, z))) # a sixth of a circle on a stand
A_(nm, [bar(W(0, 4.6), W(-2.2, .6), .34, BRS), bar(W(0, 4.6), W(2.2, .6), .34, BRS), tube([W(math.sin(a) * 4.5, 4.6 - math.cos(a) * 4.5) for a in [math.radians(-34 + 68 * i / 8) for i in range(9)]], [.34] * 3, BRSL, 4, 9, 1.2, V3), bar(W(0, 4.8, -.25), W(.9, .2, -.25), .24, COR), box((0, .3, .2), (3.6, .6, 2.6), WODD)] + [bar(W(math.sin(a) * 4.2, 4.6 - math.cos(a) * 4.2, -.2), W(math.sin(a) * 4.7, 4.6 - math.cos(a) * 4.7, -.2), .12, PLUMD) for a in [math.radians(-30 + 12 * i) for i in range(6)]]); P_(nm, scope(W(-1.5, 3.4, -.4), W(1.7, 3.8, -.4), .3, .5, (LEA, BRS), 7, BRS, False, None))
nm = seg('orreryB') # wind once a year, on a quiet day
A_(nm, [lathe([(5.0, 0), (5.2, .8), (4.2, 1.2), (3.6, 2.2), (1.2, 3.0), (.8, 7.0), (.02, 7.0)], WOD, 16, hard=30), ring(4.4, .26, BRS, (0, 1.2, 0), None, 18, 4), rod((0, 6.6, 0), (0, 12.6, 0), .5, BRS, 8)]); P_(nm, mended((0, 14.6, 0), 3.4, rot(0, 0, 0), None))
for a, r, y, k, c in ((20, 6.4, 9.6, 1.2, COR), (150, 8.6, 8.6, 1.7, TEA), (255, 10.6, 7.6, 1.3, MUS), (320, 9.4, 10.6, 1.0, NITL)): d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); A_(nm, [rod((0, y - .8, 0), d * r + Vector((0, y - .8, 0)), .2, BRS, 5), rod(d * r + Vector((0, y - .8, 0)), d * r + Vector((0, y + 1, 0)), .18, BRS, 5), world(tuple(d * r + Vector((0, y + .8 + k, 0))), k, c, TEAL_ if c is NITL else MUS if c is COR else IVO, None, 2, a), ring(k * 1.6, .12, BRSL, tuple(d * r + Vector((0, y + .8 + k, 0))), rot(20, 0, 16), 14, 3)])
nm = seg('domeB'); P_(nm, dome((0, 0, 0), 7.6, None, TEAL_, BRS, 36, 14, .62, PLUM)); A_(nm, [box((s * 4.6, 2.2, -6.4), (2.0, 3.0, .6), BRSD, rot(0, -s * 36, 0)) for s in (1, -1)] + [lathe([(9.0, 0), (9.0, .7), (.02, .8)], STRATA, 16)]); P_(nm, scope((0, 7.6, -1.0), (0, 14.4, -10.6), 1.0, 1.7, (IVO, PLUM, IVO), 10)); A_(nm, [box((s * 4.75, 2.2, -6.75), (1.3, 2.2, .2), WINS, rot(0, -s * 36, 0)) for s in (1, -1)], 'g'); A_(nm, ladder((8.8, 0, -3.2), (6.6, 9.6, -2.2), 1.9, 7, .2, WOD, None, (.4, 0, 1)))

# ---- 4: the salt garden. It flowers at night, or not at all
nm = seg('saltT'); q = random.Random(3); y = 0
for i in range(8): s = 5.6 - .56 * i; A_(nm, [box((q.uniform(-.5, .5), y + s * .42, q.uniform(-.4, .4)), (s, s * .9, s), SLT[i % 3], rot(q.uniform(-7, 7), 24 * i, q.uniform(-7, 7)), 0, 1, 10)]); y += s * .8
for x, yy, z, s in ((3.4, 1.2, -1.4, 2.4), (-3.4, 1.4, .6, 2.8), (2.4, 5.8, -1.6, 1.8), (-2.6, 9.6, -.8, 1.6), (1.6, 14.4, .6, 1.2)): A_(nm, [box((x, yy, z), (s, s, s), SLT[int(yy) % 3], rot(20, x * 20, 24), 0, 1, 10)])
P_(nm, st((0, y + 1.3, 0), 1.9, rot(0, 0, 8), True, 2))
def flower(at, r, d=(0, .4, -1), n=9): # opens for one night
    at = Vector(at); m = turn_to(d); O = []
    for ring_, k, up, c in ((0, 1.0, .25, PLUML), (1, .82, .5, IVO)):
        for i in range(n): a = (i + .5 * ring_) / n * math.tau; w = math.pi / n * .9; p = [at + m @ Vector((math.cos(a + e) * r * k * f, r * h, math.sin(a + e) * r * k * f)) for e, f, h in ((0, .12, 0), (w, .6, up * .5), (0, 1.0, up), (-w, .6, up * .5))]; O.append((c, p))
    o = [(_shape([f for c_, p in O if c_ is c for f in ([p[0], p[1], p[2], p[3]], [p[3], p[2], p[1], p[0]])], c), 'm') for c in (PLUML, IVO)]; return o + [(octa(tuple(at + m @ Vector((0, r * .3, 0))), r * .24, STG, 1.2), 'g')]
def arm(pts, r, col=CACT, seg=8, n=9): # ribbed
    return tube(pts, r, lambda p, q: tuple(x * (.8 + .3 * (.5 + .5 * math.sin(math.atan2(q[2], q[0]) * 8))) for x in col(p, q)), seg * 2, n, 1, V3, 60, 0, .1)
nm = seg('cactT') # queen of the night
A_(nm, [arm([(0, 0, 0), (0, 9, 0), (0, 18, 0), (0, 22.4, 0), (0, 23.4, 0)], [2.0, 2.3, 2.1, 1.5, .2], seg=6), arm([(1.4, 8, 0), (5.0, 8.6, -.3), (6.2, 12, -.4), (6.2, 16.4, -.4), (6.2, 17.4, -.4)], [1.2, 1.4, 1.4, 1.1, .2], seg=5), arm([(-1.4, 11.4, 0), (-4.4, 12, 0), (-5.4, 15, 0), (-5.4, 19, 0), (-5.4, 19.8, 0)], [1.1, 1.3, 1.3, 1.0, .2], seg=5), mound((0, 0, 0), 4.6, 1.0, 9, 4)])
for at, r, d in (((0, 23.6, -.4), 2.6, (0, .8, -.6)), ((6.2, 17.6, -.8), 2.2, (.3, .7, -.7)), ((-5.4, 20.0, -.4), 2.2, (-.3, .7, -.7)), ((.4, 14.4, -2.0), 2.0, (.2, .2, -1)), ((-1.0, 7.0, -2.0), 1.8, (-.3, .2, -1)), ((6.4, 12.0, -1.8), 1.6, (.3, .2, -1))): P_(nm, flower(at, r, d))
nm = seg('saltL'); A_(nm, salt((0, 0, 0), 2.6, 5, 3, SLT) + salt((3.0, 0, -1.0), 1.4, 3, 6, SLT))
nm = seg('pearL') # prickly pears, and what grows on them
A_(nm, [ball(c, r, CACTL if i % 2 else CACT, rot(tx, ty, tz), 2, 80) for i, (c, r, tx, ty, tz) in enumerate((((0, 1.7, 0), (1.5, 1.9, .5), 0, 14, 0), ((-1.6, 3.8, .1), (1.1, 1.5, .42), 0, 24, 28), ((1.5, 4.0, -.1), (1.2, 1.6, .45), 0, -6, -24), ((2.8, 1.5, -.6), (1.0, 1.4, .4), 0, -30, -12), ((.2, 5.6, .2), (.9, 1.2, .38), 0, 10, 6)))]); [P_(nm, flower(at, .95, d, 7)) for at, d in (((-2.4, 5.2, 0), (-.5, 1, -.3)), ((2.3, 5.5, -.2), (.5, 1, -.3)), ((.3, 6.8, .1), (0, 1, -.3)))]
nm = seg('agavL')
for i in range(13): a = i / 13 * math.tau * 2.0 + .2; k = 1 - .3 * (i / 13); el = .35 + .8 * i / 13; d = Vector((math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el))); s = Vector((-math.sin(a), 0, math.cos(a))); p0 = Vector((0, .2, 0)); L = 3.9 * k; mid = p0 + d * L * .45 - Vector((0, .15, 0)); u = s.cross(d).normalized() * .3; u = u if u.y > 0 else -u; A_(nm, [_shape(outward([[p0 + s * .4, mid + s * .62, mid - u], [p0 - s * .4, mid - s * .62, mid - u], [mid + s * .62, p0 + d * L, mid - u], [mid - s * .62, p0 + d * L, mid - u], ], tuple(p0 + d * L * .5 + u * 6)) + outward([[p0 + s * .4, p0 - s * .4, mid - s * .62, p0 + d * L, mid + s * .62]], tuple(p0 + d * L * .5 - u * 6)), TEAL_ if i % 2 else TEA)])
nm = seg('lickL') # worn smooth, over the years, by visitors
A_(nm, [rod((0, 0, 0), (0, 2.2, 0), .55, WOD, 6), box((0, 2.3, 0), (3.6, .4, 3.0), WODD), lathe([(1.6, 0), (1.7, .4), (1.6, 1.6), (1.0, 1.9), (.5, 1.5), (.02, 1.35)], SLT[2], 9, (0, 2.5, 0), None, 30), ring(1.75, .14, BRS, (0, 3.1, 0), None, 12, 3)] + salt((2.4, 0, -1.4), .9, 3, 2, SLT))
nm = seg('geodB') # one of them has grown round a star. They are leaving it in
A_(nm, [box((x, y, z), (s, s, s), SLT[i % 3], rot(rx, ry, rz), 0, 1, 10) for i, (x, y, z, s, rx, ry, rz) in enumerate(((-4.6, 4.0, 1.4, 7.4, 8, 20, -14), (4.8, 3.4, 1.8, 6.4, -8, 52, 12), (0, 7.8, 3.4, 7.0, 14, 40, 8), (-7.4, 2.0, -3.0, 4.0, 12, 60, 10), (7.2, 1.8, -3.0, 3.6, 10, 30, -14), (0, 1.4, -4.4, 3.0, 24, 44, 0), (3.0, 11.6, 3.0, 3.4, 20, 10, 30), (-3.6, 10.4, 2.4, 3.0, -20, 70, 20)))]); P_(nm, mended((.2, 6.6, -3.2), 3.6, rot(6, 0, -12), 2))
nm = seg('poolB') # brine, and as much sky in it as fits
n = 18; k = [random.Random(i).uniform(.9, 1.08) for i in range(n)]; RW = lambda r, h, j=0: [Vector((math.cos(i / n * math.tau) * r * k[i % n], h, math.sin(i / n * math.tau) * r * .72 * k[i % n])) for i in range(n + 1)]; A_(nm, [grid([RW(10.4, 0), RW(9.4, 1.3), RW(8.4, 1.4), RW(8.0, .8)], SLT[0], 40, (0, 1, 0)), grid([RW(8.1, .85), RW(.05, .85)], lambda p, q: mix(rgb('#14407c'), rgb('#48b0bc'), smooth(3, 8.4, math.hypot(p[0], p[2] / .72))), 60, (0, 1, 0))] + salt((-8.0, .4, -3.4), 2.4, 3, 2, SLT) + salt((8.0, .4, 2.8), 3.0, 4, 5, SLT) + salt((3.6, .4, -6.4), 1.5, 3, 8, SLT)); A_(nm, [octa((math.cos(a) * r, .95, math.sin(a) * r * .7), .2, '#d8c890', .4) for a, r in [(i * 2.4, 1.2 + .42 * i) for i in range(14)]], 'g'); P_(nm, st((-1.6, 1.3, -1.6), 1.9, rot(-86, 0, 0), True, 1, False) + st((3.6, 1.2, 1.2), 1.3, rot(-86, 0, 40), True, None, False))

# ---- 5: up they go
nm = seg('stepT') # hold it steady
for s in (1, -1): A_(nm, ladder((0, 0, s * 4.6), (0, 21, s * .5), 4.4, 9, .36, WOD, WODD))
A_(nm, [box((0, 21.2, 0), (5.4, .6, 2.4), WODD), rod((0, 21.4, 0), (0, 27.4, 0), .24, BRS, 6), tube([(0, 27.0, 0), (.6, 28.4, 0), (1.8, 28.4, 0), (2.0, 27.2, 0)], [.2] * 3, BRS, 5, 6, 1, V3), rod((-1.7, 7.4, -3.2), (-1.7, 7.4, 3.2), .12, IVOD, 3)]); P_(nm, mended((2.0, 24.4, 0), 2.7, rot(0, 6, -6), 1) + lamp((-1.8, 21.6, -.3), 1.2))
nm = seg('craneT') # for the heavy ones
A_(nm, [bar((s * 3, 0, 0), (0, 15.4, 0), .8, WODD) for s in (1, -1)] + [bar((0, 0, 4.2), (0, 15.4, 0), .8, WODD), bar((-3.4, 12.6, 1.2), (6.4, 24.6, -2.2), .7, WOD), box((0, 1.0, 0), (6.8, .7, 1.0), WOD), lathe([(1.0, -1.7), (1.0, 1.7), (.02, 1.7)], IVOD, 9, (0, 5.0, 1.4), rot(0, 0, 90), 30), ring(1.3, .24, BRS, (6.2, 24.4, -2.2), rot(90, 0, 0), 12, 4), tube([(0, 6.0, 1.4), (-2.6, 13.6, .9), (6.2, 25.6, -2.2)], [.12] * 2, IVO, 3, 5), rod((6.9, 24.4, -2.2), (6.9, 17.8, -2.2), .13, IVO, 3)]); P_(nm, mended((6.9, 14.0, -2.2), 3.8, rot(0, -10, 10), 4)); P_(nm, crate((-3.6, 0, -2.6), (3.0, 1.8, 2.4), rot(0, 20, 0), 4, 2, .9))
nm = seg('coilL'); A_(nm, [ring(1.9 - .1 * i, .34, IVO if i % 2 else IVOD, (0, .3 + .5 * i, 0), None, 12, 4) for i in range(4)] + [tube([(1.8, 1.0, 0), (2.8, .4, -.8), (3.6, .3, .4)], [.28] * 3, IVOD, 5, 5)]); P_(nm, st((0, 2.5, -.2), 1.4, rot(-70, 0, 14), True, 3, False))
nm = seg('pullL'); A_(nm, [ring(1.9, .4, BRS, (0, 2.1, 0), rot(90, 24, 0), 16, 4), lathe([(.02, -.5), (1.6, -.4), (1.6, .4), (.02, .5)], WOD, 12, (0, 2.1, 0), rot(90, 24, 0), 30), rod((.4, 2.1, -1.0), (-.4, 2.1, 1.0), .4, BRSD, 6), box((2.4, .5, .6), (2.4, 1.0, 1.4), WODD, rot(0, 10, 0)), tube([(-1.8, 1.4, .4), (-2.8, .4, -.4), (-1.6, .2, -1.6), (0, .2, -1.8)], [.16] * 3, IVO, 4, 8)])
nm = seg('baskL'); P_(nm, [(lathe([(1.2, 0), (1.6, 1.2), (1.75, 2.4), (1.5, 2.4), (1.4, 1.9), (.02, 1.9)], lambda p, n: mix(rgb('#7c4a20'), rgb('#dca060'), .5 + .3 * n[1] - .12 * n[2] + .16 * (1 if (int(math.floor(p[1] * 2.4)) + int(math.floor(math.atan2(p[2], p[0]) * 3.2))) % 2 else -1)), 14, hard=40), 'm'), (ring(1.65, .2, LEA, (0, 2.4, 0), None, 14, 4), 'm')] + st((-.4, 2.9, -.4), 1.2, rot(-14, 10, 12), True, 1) + st((.7, 2.8, .3), 1.0, rot(10, -20, -30), True, None, False) + st((2.8, .6, -.8), 1.0, rot(-60, 20, 0), False, 2, False))
nm = seg('liftB') # going up. No standing
A_(nm, [box((0, 2.2, 0), (13, .8, 8), WOD, None, .15)] + [box((x, 1.0, z), (1.2, 2.0, 1.2), WODD) for x in (-5, 5) for z in (-3, 3)] + [rod((x, 2.4, z), (x * .08, 23, z * .08), .2, IVO, 4) for x in (-6, 6) for z in (-3.6, 3.6)] + [ring(1.4, .3, BRS, (0, 24, 0), rot(90, 0, 0), 12, 4), rod((0, 25.2, 0), (0, 40, 0), .22, IVO, 4)] + [rod((x, 2.6, -3.7), (x, 5.6, -3.7), .2, BRS, 5) for x in (-6, -2, 2, 6)] + [bar((-6, 5.4, -3.7), (6, 5.4, -3.7), .3, BRS)]); P_(nm, mended((-2.8, 6.6, .4), 3.6, rot(-8, 12, 14), 3) + mended((3.0, 5.8, .8), 2.9, rot(-12, -14, -20), None) + lamp((5.8, 5.6, -3.7), 1.1))
nm = seg('towerB') # a tower for hanging the ones that are hard to reach
for a in range(4): t = math.radians(45 + 90 * a); A_(nm, [bar((math.cos(t) * 6.4, 0, math.sin(t) * 6.4), (math.cos(t) * 3.4, 22, math.sin(t) * 3.4), .7, WODD)] + [bar(Vector((math.cos(t) * r0, y0, math.sin(t) * r0)), Vector((math.cos(t + math.pi / 2) * r1, y1, math.sin(t + math.pi / 2) * r1)), .4, WOD) for r0, y0, r1, y1 in ((6.2, 1, 4.8, 11), (4.8, 11, 3.5, 21))])
A_(nm, [box((0, 11, 0), (7.4, .5, 7.4), WOD), box((0, 22.2, 0), (7.4, .7, 7.4), WOD)] + ladder((3.6, .4, -6.6), (2.0, 22, -3.6), 2.4, 12, .24, WOD, WODD) + [rod((x, 22.4, z), (x, 25.4, z), .2, BRS, 5) for x in (-3.4, 3.4) for z in (-3.4, 3.4)]); P_(nm, scp((-.6, 25.6, 0), 9, 1.2, -20, 40, (COR, IVO, COR), 9)); string(nm, (-3.4, 25.2, -3.4), (3.4, 25.2, -3.4), 1.0, 3, 1.3, 3)

# ---- the two sides of the road: old sea bed, and along its edge one line of mended stars that goes all the way to the end
RIMZ = [(-.6, -1.6), (2.2, -1.2), (2.4, -.5), (5.4, -.3), (5.6, .5), (8.6, .7), (8.9, 1.5), (11.2, 1.9), (11.4, 9.0)]
def mesa(nm, seed, top):
    q = random.Random(seed); n = 13; X = [-W2 + 2 * W2 * i / n for i in range(n + 1)]; j = [0] + [q.uniform(-.8, .8) for _ in range(n - 1)] + [0]; h = [0] + [q.uniform(-.5, .5) for _ in range(n - 1)] + [0]
    A_(nm, [grid([[Vector((x, y + (h[i] if y > 1 else 0), z + j[i] * (.4 + y / 14))) for i, x in enumerate(X)] for y, z in RIMZ], STRATA, 28, (0, .2, -1))])
    D = [(x, 11.2, 6.4 + q.uniform(-.6, .6), hh) for x, hh in top]; P = []
    for x, y, z, hh in D: A_(nm, [mound((x, y, z), 9.6, hh, 9, seed + int(x), .42, SAND, 3)])
PY, SAG = 22.4, 5.4 # where the line meets the next piece
def post(nm, x, s=1): A_(nm, ladder((x - .9 * s, 10.8, 1.4), (x, PY + .9, 1.4), 1.9, 7, .24, WOD, WODD, (1, 0, 0)) + [bar((x + .4 * s, 11, 5.6), (x, PY - 1.0, 1.6), .36, WODD)])
nm = seg('cliffS'); mesa(nm, 3, ((-14, 4.6), (12, 6.4))); post(nm, 0); string(nm, (-W2, PY, 1.4), (0, PY, 1.4), SAG, 4, 2.0, 5); string(nm, (0, PY, 1.4), (W2, PY, 1.4), SAG, 4, 2.0, 8); P_(nm, lamp((-7.6, 11.4, .8), 1.3))
A_(nm, [plate([(-1.6, 0), (-1.6, 2.6), (-1.0, 3.7), (0, 4.1), (1.0, 3.7), (1.6, 2.6), (1.6, 0)][::-1], .5, BRSD, None, (x, y, z)) for x, y, z in ((14.6, 2.3, -.8), (-19, 5.6, .1))]); A_(nm, [plate([(-1.1, .4), (-1.1, 2.5), (-.7, 3.2), (0, 3.5), (.7, 3.2), (1.1, 2.5), (1.1, .4)][::-1], .3, WINS, None, (x, y, z - .2)) for x, y, z in ((14.6, 2.3, -.8), (-19, 5.6, .1))], 'g'); dots(nm, 7, ((-26, 26), (34, 78), (4, 16)), 4, .4)
nm = seg('cliffT'); mesa(nm, 9, ((-12, 6.0), (17, 4.4))); post(nm, 0, -1); string(nm, (-W2, PY, 1.4), (0, PY, 1.4), SAG, 4, 2.0, 11); string(nm, (0, PY, 1.4), (W2, PY, 1.4), SAG, 4, 2.0, 14); P_(nm, dome((14, 11.0, 5.4), 4.2, rot(0, 0, 0), IVO, BRS, 40, 8, .6, PLUM, WINS, .95) + scope((14, 16.6, 3.0), (13, 21.8, -3.4), .6, 1.1, (TEA, IVO), 7, BRS, False, None)); dots(nm, 7, ((-26, 26), (34, 78), (4, 16)), 7, .4)
for p, L, r in (((-19, 0, 6), 40, 2.6), ((-7, 0, 9), 52, 2.2)): A_(nm, [rod((p[0], L + r * .9, p[2]), (p[0], 96, p[2]), .1, IVOD, 3)]); P_(nm, st((p[0], L, p[2]), r, rot(0, 10, 6), True, 2 if r > 2.4 else None)) # and some hang from higher up
nm = seg('ledgeS'); n = 7; q = random.Random(2); X = [-13.4 + 26.8 * i / n for i in range(n + 1)]; j = [0] + [q.uniform(-.4, .4) for _ in range(n - 1)] + [0]
A_(nm, [grid([[Vector((x, y, z + j[i] * (y > 1))) for i, x in enumerate(X)] for y, z in ((-.4, -1.6), (2.6, -1.3), (2.8, -.7), (5.0, -.5), (5.3, .1), (6.05, .5), (6.05, 6.2))], STRATA, 28, (0, .2, -1)), mound((-7.4, 5.9, 2.6), 4.6, 1.6, 8, 3, .5, SAND, 3)] + salt((7.8, 5.9, 1.8), 2.0, 3, 4, SLT)); P_(nm, st((.6, 7.0, 1.6), 1.6, rot(-20, 0, 16), True, 1, False) + st((-10.2, 3.6, -1.0), .9, rot(0, 0, 30), True, None, False))
nm = seg('lampS'); A_(nm, [lathe([(1.5, 0), (1.5, .5), (.8, 1.0), (.02, 1.0)], WODD, 8), rod((0, .8, 0), (0, 10.2, 0), .34, WOD, 6), bar((-2.6, 9.6, 0), (2.6, 9.6, 0), .4, WODD), bar((-1.8, 9.5, 0), (0, 7.4, 0), .26, WODD), bar((1.8, 9.5, 0), (0, 7.4, 0), .26, WODD)]); P_(nm, lamp((-2.2, 6.4, 0), 1.45) + lamp((2.2, 6.4, 0), 1.45) + st((0, 11.9, 0), 1.9, None, True, 2))
def rail(x, tilt):
    for q in (1, -1):
        A_('stairs', [tube([(x * q, y0 - .1, z0), (x * q, (y0 + y1) / 2 - .8, (z0 + z1) / 2), (x * q, y1 - .1, z1)], [.2] * 3, IVO, 5, 5, 1, (1, 0, 0)) for y0, z0, y1, z1 in ((4.0, .2, 7.1, -8.0), (7.1, -8.0, 10.2, -16.2))])
        for z in (.2, -8.0, -16.2): y = -z * 6 / 16; A_('stairs', [rod((x * q, y - .6, z), (x * q, y + 4.4, z), .42, BRS, 7), lathe([(.8, -.4), (.8, .5), (.42, .8), (.02, .8)], BRSD, 8, (x * q, y, z))]); P_('stairs', st((x * q, y + 5.6, z), 1.35, rot(0, 180, 0), True, None, z < 0))
region_kit.stairs(S, ('#8c3c50', '#b86c64'), ('#a87830', '#bc9048'), ('#3c4c84', '#5c90a0'), rail)

# ---- far off
nm = seg('farbutte') # somebody lives up there, for the seeing
A_(nm, [lathe([(12, 6), (10.8, 12), (9.4, 12.6), (9.0, 22), (7.8, 22.8), (7.5, 34), (6.6, 35), (6.4, 41), (.02, 41.4)], STRATA, 11, hard=25, wob=lambda a, h: 1 + .1 * math.sin(a * 3 + h * .2) + .05 * math.sin(a * 5 - h * .3))]); P_(nm, dome((0, 41, 0), 6.0, rot(0, 0, 0), IVO, BRS, 44, 9, .6, PLUM) + dome((0, 41, 0), 5.9, rot(0, 180, 0), IVO, BRS, 44, 9, .6, PLUM)[:1] + scope((0, 48, 0), (-3, 58, -8), .9, 1.7, (TEA, IVO), 7, BRS, False, None)); A_(nm, [box((math.sin(a) * r, y, -math.cos(a) * r), (1.6, 2.4, 1.0), WINS, rot(0, -math.degrees(a), 0)) for a, y, r in ((.3, 27, 7.8), (1.5, 18, 9.2), (2.8, 29, 7.7), (3.9, 17, 9.4), (5.0, 26, 7.9), (5.9, 16, 9.2))], 'g'); dots(nm, 12, ((-26, 26), (56, 120), (-10, 10)), 3, .7)
nm = seg('farscope') # and for the really far things
A_(nm, [lathe([(14, 6), (11, 11), (9, 12), (.02, 12.4)], STRATA, 10, hard=25, wob=lambda a, h: 1 + .1 * math.sin(a * 3))] + tripod((0, 11, 0), 20, 8.6, .8, WODD, 20)); P_(nm, scope((3.6, 22, 5.4), (-6.4, 58, -12), 2.0, 3.8, (PLUM, IVO, COR), 10, BRS, True)); dots(nm, 10, ((-26, 26), (60, 116), (-10, 10)), 6, .7)
nm = seg('farladder') # the longest one they have
A_(nm, [mound((0, 5, 0), 17, 11, 11, 4, .8, SAND, 4)] + ladder((3, 13, -2), (-3.4, 76, 1), 5.4, 19, .5, WOD, WODD) + [rod((-9, 41, 1), (-9, 104, 1), .13, IVOD, 3), rod((8.4, 57, 2), (8.4, 104, 2), .13, IVOD, 3)]); P_(nm, st((-3.8, 82, 1), 5.4, rot(0, 14, 8), True, 2) + st((-9, 37.4, 1), 3.6, rot(0, -20, -8), True, 3) + st((8.4, 54, 2), 3.0, rot(0, 30, 10), True, None)); dots(nm, 8, ((-24, 24), (60, 116), (-10, 10)), 9, .7)
nm = seg('fardune'); A_(nm, [mound((-4, 5, 0), 20, 17, 12, 8, .62, SAND, 5), mound((11, 5, -3), 12, 9, 10, 5, .7, SANDL, 4)]); [(A_(nm, [rod((x, y + r * .9, z), (x, 108, z), .13, IVOD, 3)]), P_(nm, st((x, y, z), r, rot(0, x * 9, 8), True, o))) for x, y, z, r, o in ((-12, 46, 0, 3.4, 1), (2, 62, 2, 4.2, None), (13, 39, -1, 2.8, 4))]; dots(nm, 14, ((-26, 26), (44, 118), (-10, 10)), 12, .7)

# ---- behind the arena: the observatory
nm = seg('obsy'); W_ = lambda *sh, mt='m': [S.add(nm, s, mt) for s in sh]
wb = lambda a, h: 1 + .05 * math.sin(a * 5 + h * .13) + .03 * math.sin(a * 9 - h * .2); SQ = Matrix.Diagonal((1, 1, .5))
W_(lathe([(66, 2), (63, 14), (58, 15.4), (56, 27), (51, 28.6), (48, 40), (43, 41.6), (.02, 42)], STRATA, 26, (0, 0, 8), SQ, 25, wb))
q = random.Random(8)
for y, r, n in ((21.6, 57.6, 9), (34.6, 50.2, 8), (9, 65.4, 10)): # lit windows, for everybody works at night
    for i in range(n):
        a = math.radians(-74 + 148 * (i + .5) / n + q.uniform(-4, 4)); m = rot(0, -math.degrees(math.atan2(math.sin(a), math.cos(a) * 2)) * .8, 0); k = wb(math.pi * 1.5 + a, y); c = Vector((math.sin(a) * r * k, y, 8 - math.cos(a) * r * .5 * k - .4)); W_(plate([(-2.0, -3.0), (-2.0, 1.6), (-1.2, 3.0), (0, 3.6), (1.2, 3.0), (2.0, 1.6), (2.0, -3.0)][::-1], 2.4, BRSD, m, tuple(c))); W_(plate([(-1.3, -2.3), (-1.3, 1.5), (-.8, 2.5), (0, 2.9), (.8, 2.5), (1.3, 1.5), (1.3, -2.3)][::-1], .5, WINS, m, tuple(c + m @ Vector((0, 0, -1.3)))), mt='g')
# the great dome, open as far as it will go
for s_, mt in dome((0, 41, 8), 34, None, IVOD, BRS, 40, 30, .34, PLUM, '#b05a0c', .95): W_(s_, mt=mt)
for a in [math.radians(20 + 32 * i) for i in range(11)]: # its ribs
    if abs(math.sin(a / 2)) < .25: continue
    W_(tube([(math.sin(a) * math.cos(e) * 34.3, 41 + 11.6 + math.sin(e) * 34.3, 8 - math.cos(a) * math.cos(e) * 34.3) for e in [math.radians(86 * j / 5) for j in range(6)]], [.55] * 3, BRS, 4, 7, 1, (.1, .1, 1)))
W_(ring(35.4, 1.3, BRS, (0, 53.4, 8), None, 40, 5), ring(36.6, .5, BRS, (0, 47.4, 8), None, 40, 4))
for s_, mt in scope((0, 56, 14), (-19, 118, -34), 5.4, 9.4, (LEA, IVO, TEA, BRS), 22): W_(s_, mt=mt)
for s_, mt in scope((9.4, 72, -4), (1.6, 97.6, -23.8), 1.4, 2.3, (BRSL, BRS), 10): W_(s_, mt=mt)
for x, y, z, r, c in ((-45, 27.6, -4, 11.6, TEAL_), (46, 27.6, -4, 13.4, COR), (-60, 14.6, -8, 6.4, IVO), (62, 14.6, -9, 5.6, TEAL_)): # its children
    for s_, mt in dome((x, y, z), r, rot(0, x * .3, 0), c, BRS, 40, 14, .62, PLUM, '#b05a0c'): W_(s_, mt=mt)
for s_, mt in scope((-45, 40, -6), (-54, 58, -22), 1.6, 2.7, (IVO, PLUM, IVO), 10) + scope((46, 42, -6), (54, 62, -24), 1.8, 3.0, (IVO, TEA, IVO), 10): W_(s_, mt=mt)
# ladders into the sky, and what is hung from it
for x0, y0, x1, y1, z in ((-34, 41, -47, 122, -2), (36, 41, 50, 134, 0), (66, 6, 74, 92, -4)): W_(*ladder((x0, y0, z), (x1, y1, z), 6.0, int((y1 - y0) / 5), .7, WOD, WODD))
for i, (x, y, z, r, o) in enumerate(((-47.6, 128, -2, 7.6, 1), (51, 141, 0, 8.6, 3), (75, 97, -4, 6.0, None), (-66, 84, -2, 6.4, 2), (-78, 60, 2, 4.4, 4), (28, 112, -6, 5.6, None), (80, 62, 0, 4.4, 1), (-26, 138, 2, 5.0, 3), (18, 150, 0, 5.6, 2))):
    for s_, mt in mended((x, y, z), r, rot(0, (i * 37) % 40 - 20, (i * 23) % 30 - 15), o): W_(s_, mt=mt)
    if i > 2: W_(rod((x, y + r * .9, z), (x, 190, z), .28, IVOD, 3))
for (p0, p1, sg_) in (((-34, 60, -20), (-45, 47, -12), 3), ((34, 60, -20), (46, 50, -14), 3)): string(nm, p0, p1, sg_, 3, 2.4, int(p0[0]) + 40, True, .3)
string(nm, (-46, 44, -20), (46, 46, -20), 14, 11, 3.2, 5, True, .3); dots(nm, 46, ((-110, 110), (70, 190), (6, 30)), 21, 1.0)
for x, k in ((-30, 3.0), (26, 3.0), (-54, 3.0), (52, 3.0)): put(S, nm, lamp((x, (28.8, 15.6)[abs(x) > 40], (-20, -23.4)[abs(x) > 40] - 1), k))
W_(*[mound((x, 0, -26), r, h, 11, i + 2, .5, SAND) for i, (x, r, h) in enumerate(((-58, 26, 9), (-14, 24, 5), (30, 26, 7), (66, 24, 10)))])

# ---- the gate: a dome that opens
g = Asset('SaltGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); G = lambda sg, *sh, mt='m': [g.add(sg, s, mt) for s in sh]; GP = lambda sg, L: put(g, sg, L)
G('frame', box((0, 32.4, 0), (31, 4.6, 5.4), PLUM, None, .5), box((0, 34.9, -.1), (33, 1.0, 6.4), BRS, None, .3), box((0, 30.3, -.1), (31, .7, 6.0), BRS, None, .2))
for q in (1, -1): # half a dome on either side, and the slit between them
    HD = lambda e, a: Vector((q * (3.2 + math.cos(e) * math.sin(a) * 26), 35 + math.sin(e) * 25, 2 - math.cos(e) * math.cos(a) * 8)); n = 8; R0 = [[HD(math.radians(88 * j / 5), math.radians(4 + 172 * i / n)) for i in range(n + 1)] for j in range(6)]
    G('frame', grid(R0, IVO if q > 0 else TEAL_, 50, None, (q * 10, 40, 2)), tube([HD(math.radians(90 * j / 6), math.radians(3)) for j in range(7)], [.75] * 3, BRS, 6, 9, 1, (0, 0, 1)), tube([HD(math.radians(90 * j / 6), math.radians(48)) for j in range(7)], [.4] * 3, BRS, 5, 8, 1, (0, 0, 1)), tube([HD(math.radians(90 * j / 6), math.radians(90)) for j in range(7)], [.5] * 3, BRS, 5, 8, 1, (0, 0, 1)), tube([HD(math.radians(2), math.radians(4 + 172 * i / 8)) for i in range(9)], [.8] * 3, BRS, 6, 10, 1, (0, 1, 0)))
    X = 18.2 * q; G('frame', lathe([(5.4, 0), (5.4, 1.6), (4.5, 2.2), (4.3, 29), (5.0, 29.8), (5.4, 31), (5.4, 34.6), (.02, 35)], lambda p, n_: STRATA(p, n_) if 2.3 < p[1] < 28.9 else BRSD(p, n_), 14, (X, 0, 0), Matrix.Diagonal((1, 1, .86)), 30), *[ring(4.5, .4, BRS, (X, y, 0), Matrix.Diagonal((1, 1, .86)), 14, 4) for y in (9, 22)])
    G('frame', plate([(-1.8, -3), (-1.8, 1.8), (-1.1, 3.2), (0, 3.7), (1.1, 3.2), (1.8, 1.8), (1.8, -3)][::-1], .8, BRSD, None, (X, 15.6, -3.8))); G('frame', plate([(-1.2, -2.4), (-1.2, 1.6), (-.7, 2.6), (0, 2.9), (.7, 2.6), (1.2, 1.6), (1.2, -2.4)][::-1], .4, WINS, None, (X, 15.6, -4.3)), mt='g')
    # a large telescope at each side, looking up and in
    P0, P1 = Vector((X + q * 14.6, 11.4, 2)), Vector((X + q * 5.6, 45, -5.4)); d = P1 - P0; GP('frame', scope(P0 - d * .16, P1, 1.9, 3.5, (PLUM, IVO, COR if q > 0 else TEA, IVO), 14)); G('frame', *tripod((X + q * 13.0, 0, 1.0), 16.8, 6.4, .6, WODD, 0)); G('frame', *[mound((X + q * 13, 0, 0), 9.4, 2.4, 11, 4, .7), *salt((X + q * 6.6, 0, -5.4), 2.8, 4, 3 + q, SLT)])
    GP('frame', crate((X + q * 13.4, 0, -7.4), (5.2, 2.8, 3.6), rot(0, q * 14, 0), 4, 3, 1.5) + lamp((X, 1.4 + .8, -6.0), 1.8)); G('frame', box((X, 1.1, -6.2), (3.0, 2.2, 2.4), WODD))
    sg = 'doorR' if q > 0 else 'doorL'; XC = q * 6.55 # doors with the night on them, and half a star each
    G(sg, box((XC, 15, 1.2), (12.6, 29.4, .8), lambda p, n: mix(mix(rgb('#2c8c98'), rgb('#4c389c'), smooth(2, 13, p[1])), rgb('#1c1c5c'), smooth(12, 27, p[1]))), *[box((XC, y, 1.0), (12.9, 1.0, 1.5), BRS, None, .15) for y in (.7, 29.3)], *[box((q * x, 15, 1.0), (1.0, 29.6, 1.5), BRS, None, .15) for x in (.62, 12.5)])
    c = Vector((0, 15.6, .5)); O = [Vector((math.sin(i * math.pi / 5) * 9.2 * (.46 if i % 2 else 1), math.cos(i * math.pi / 5) * 9.2 * (.46 if i % 2 else 1), 0)) for i in range(10)]; hv = [i for i in range(10) if (O[i].x + O[(i + 1) % 10].x) * q > 0]
    for k, L in ((0, [i for i in hv if i % 2 == 0]), (1, [i for i in hv if i % 2])): G(sg, _shape(outward([[c + O[i] + Vector((q * .1, 0, 0)), c + O[(i + 1) % 10] + Vector((q * .1, 0, 0)), c + Vector((q * .1, 0, -2.6))] for i in L], (0, 15.6, 30)), (STR, STRD)[k])); G(sg, _shape(outward([[c + O[i] * .5 + Vector((q * .1, 0, -1.42)), c + O[(i + 1) % 10] * .5 + Vector((q * .1, 0, -1.42)), c + Vector((q * .1, 0, -2.75))] for i in L], (0, 15.6, 30)), (STG, '#c8780c')[k]), mt='g')
    rs = random.Random(5 + q); G(sg, *[octa((q * rs.uniform(1.6, 11.6), rs.uniform(3, 28), .7), rs.choice([.16, .22, .3]), rs.choice(['#d8c890', '#a8c8d8', '#c0b0e0']), 1.4) for _ in range(16)], mt='g')
G('frame', rod((0, 60.4, 1.6), (0, 57.8, 1.6), .3, IVO, 4), bar((-5, 60.6, 1.8), (5, 60.6, 1.8), .9, BRSD), ring(1.1, .3, BRS, (0, 60.4, .8), rot(90, 0, 0), 12, 4)); GP('frame', mended((0, 49.4, -8.4), 7.8, None, 1)); G('frame', rod((0, 57.0, -8.4), (0, 60.2, 1.0), .2, IVO, 4)) # the one that is going up tonight
region_kit.sockets(g, BRSD)
resize(S, [n for n in S.segs if n.endswith('L')], 1.35, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
V_ = (0, 24, -.95); B1 = (0, 24, -.8)
region_kit.finish(S, g, [(['hookT', 'netT', 'craterB', 'cartB', 'emberL', 'duneL', 'pailL', 'forgeT', 'rackT', 'crateL', 'anvilL'], 2, B1, 8), (['toolL', 'spoolL', 'benchB', 'grindB', 'scopeT', 'dishT', 'globeL', 'lensL', 'ballsL', 'sextL', 'orreryB', 'domeB'], 2, B1, 8), (['saltT', 'cactT', 'saltL', 'pearL', 'agavL', 'lickL', 'geodB', 'poolB', 'stepT', 'craneT', 'coilL'], 2, B1, 8), (['pullL', 'baskL', 'liftB', 'towerB', 'lampS', 'ledgeS', 'stairs'], 2, V_, 8), (['cliffS', 'cliffT', 'farbutte', 'farscope', 'farladder', 'fardune'], 4, (0, 40, -1.0), 34), (['obsy'], 0, (0, 60, -1.3), 72)], 'salt', (.10, .16, .30), sys.argv)
