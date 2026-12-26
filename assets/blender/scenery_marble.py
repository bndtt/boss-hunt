"""The Marble Run's scenery and its boss gate: see-saws, bells, the air, skittles, spirals; along the road one track without an end, behind the arena the place where every marble starts.
sh tools/blender.sh scenery_marble.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from marble_kit import *
from marble_kit import _t, _shape
import region_kit
fresh()
S = Asset('MarbleScenery'); UP = Vector((0, 1, 0)); PASTEL = [TOM, SUNY, SKYB, MINT, ORAN, LILAW, LEAFG, PINKW]
def seg(n): S.seg(n, (0, 0, 0)); return n
def A_(nm, shapes, mt='m'): [S.add(nm, s, mt) for s in shapes]
def P_(nm, things): [S.add(nm, *(t if isinstance(t, tuple) else (t, 'm'))) for t in things]
def mb(at, r, k, m=None, small=True, shine=True, light=True): return [(sh, 'c') for sh, _ in marble(at, r, KINDS[k % 8] if isinstance(k, int) else k, m or rot(20 + 40 * (r % 1), 30, -34), small, 5 if small else 7, light=light, shine=shine)] # one mesh: no neon in what stands here a hundred times
def stripes(p0, p1, r, cols, seg_=10, cap=True, r1=None): # a rod in sharp bands of colour
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; n = len(cols); r1 = r if r1 is None else r1; R_ = lambda u: r + (r1 - r) * u; prof = [(.02, 0)] + [(R_(i / n), L * i / n) for i in range(n + 1)] + [(.02, L)]
    return turned(prof, [(0, cols[0])] + [(i + 1, cols[i]) for i in range(1, n)], seg_, tuple(p0), turn_to(p1 - p0), 40)
def arch_(at, r0, r1, d, col, n=12, a0=0, a1=180, back=True, inner=True, m=None, k=1.0):
    """Half a ring cut from a board, standing on its two ends, front towards -z; k stretches it upwards."""
    at, m = Vector(at), m or I3; V = lambda i, r, z: at + m @ Vector((math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r * k, z)); F = []
    for i in range(n):
        F += [([V(i, r0, -d / 2), V(i + 1, r0, -d / 2), V(i + 1, r1, -d / 2), V(i, r1, -d / 2)], m @ Vector((0, 0, -1))), ([V(i, r1, -d / 2), V(i + 1, r1, -d / 2), V(i + 1, r1, d / 2), V(i, r1, d / 2)], V(i + .5, r1, 0) - at)]
        if back: F.append(([V(i, r0, d / 2), V(i + 1, r0, d / 2), V(i + 1, r1, d / 2), V(i, r1, d / 2)], m @ Vector((0, 0, 1))))
        if inner: F.append(([V(i, r0, -d / 2), V(i + 1, r0, -d / 2), V(i + 1, r0, d / 2), V(i, r0, d / 2)], at - V(i + .5, r0, 0)))
    for i, s_ in ((0, -1), (n, 1)): F.append(([V(i, r0, -d / 2), V(i, r1, -d / 2), V(i, r1, d / 2), V(i, r0, d / 2)], (V(i + s_ * .01, r1, 0) - V(i, r1, 0))))
    return surf([f if (f[1] - f[0]).cross(f[2] - f[0]).dot(o) > 0 else f[::-1] for f, o in F], col, 40)
def quad(P, col, look): P = [Vector(p) for p in P]; return _shape([P if (P[1] - P[0]).cross(P[2] - P[0]).dot(Vector(look)) > 0 else P[::-1]], col)
def disc_(at, r, col, m=None, n=16): at, m = Vector(at), m or I3; return quad([at + m @ Vector((math.cos(i / n * math.tau) * r, math.sin(i / n * math.tau) * r, 0)) for i in range(n)], col, m @ Vector((0, 0, -1)))
def track_(P, w=2.6, h=1.0, n=10, col=TOM, rim=SUNY, inn=BEECH, ups=None, up=(0, 1, 0), th=.35): return gutter(P, w, h, inn, rim, up, n, th, ups, under=col)
def helix(c, r, y0, y1, turns, n, a0=0.0, r1=None): return [Vector((c[0] + math.cos(a0 + u * turns * math.tau) * (r + ((r1 or r) - r) * u), y0 + (y1 - y0) * u, c[1] + math.sin(a0 + u * turns * math.tau) * (r + ((r1 or r) - r) * u))) for u in [i / n for i in range(n + 1)]]
def skittle(at, h, col=CREAMW, band=TOM, m=None, seg_=11): k = h / 7; return turned([(.02, 0), (.85 * k, 0), (1.0 * k, .3 * k), (1.35 * k, 2.0 * k), (1.1 * k, 3.4 * k), (.56 * k, 4.6 * k), (.5 * k, 5.0 * k), (.56 * k, 5.35 * k), (.9 * k, 6.0 * k), (.78 * k, 6.7 * k), (.02, 7 * k)], [(0, col), (5, band), (7, col)], seg_, at, m, 50)
def top(at, k, cols, m=None, seg_=14): return turned([(.02, 0), (.2 * k, .5 * k), (1.9 * k, 2.0 * k), (2.2 * k, 2.5 * k), (2.0 * k, 3.0 * k), (.5 * k, 3.5 * k), (.3 * k, 3.7 * k), (.3 * k, 5.2 * k), (.42 * k, 5.4 * k), (.02, 5.6 * k)], [(0, cols[0]), (2, cols[1]), (4, cols[2]), (6, WALNUT)], seg_, at, m, 40)
def curl_(at, r, w, d, seed=0, col=(BEECH, BEECHD, BEECHD)): return curl(at, r, w, d, (0, 1, 0), 1.4, col, .16, 12, seed * 1.7)

# ---- step 1, the see-saws: nothing here has ever been level
nm = seg('sawT'); A_(nm, turned([(.02, 0), (2.0, 0), (2.1, .5), (.9, 1.1), (.7, 2), (.7, 9.6), (1.0, 10.2), (.02, 10.4)], [(0, SUNY), (3, BEECH), (5, SUNY)], 12)); m = rot(0, 0, -15); C = Vector((0, 11.4, 0)); A_(nm, turned([(.02, -1.3), (1.1, -1.3), (1.1, 1.3), (.02, 1.3)], [(0, LEAFG)], 14, tuple(C), rot(90, 0, 0), 30)); A_(nm, [gutter([C + m @ Vector((x, 1.25 + .012 * x * x, 0)) for x in (-6.6, -3, 0, 3, 6.6)], 2.4, .8, BEECH, SUNY, (0, 1, 0), 8, .36, under=TOM)]); P_(nm, mb(tuple(C + m @ Vector((4.6, 3.0, 0))), 1.5, 'blue')); A_(nm, [peg(tuple(C + m @ Vector((q * 6.6, 2.4, 0))), .9, m @ Vector((q, 0, 0)), SKYB, .3, 10) for q in (1, -1)])
nm = seg('topT'); A_(nm, top((0, 0, 0), 2.7, (TOM, SUNY, SKYB), rot(8, 0, 11), 18))
nm = seg('marbL'); P_(nm, mb((-1.0, .95, .2), .95, 'red') + mb((1.0, .8, -.4), .8, 'sun') + mb((.5, .62, 1.3), .62, 'sea'))
nm = seg('ringL'); A_(nm, turned([(.02, 0), (1.5, 0), (1.5, .4), (.02, .4)], [(0, BEECH)], 14) + [ring(1.02 - .14 * i, .34 - .02 * i, PASTEL[i], (0, .75 + .6 * i, 0), None, 12, 5) for i in range(4)] + [rod((0, .3, 0), (0, 3.2, 0), .16, BEECHD, 6), ball((0, 3.3, 0), .32, TOM, None, 1), ring(.92, .32, LILAW, (2.3, .33, .7), None, 12, 5)])
nm = seg('blockL'); A_(nm, [arch_((0, 0, 0), .75, 1.7, 1.3, TOM, 8), box((0, 2.1, 0), (1.3, .8, 1.2), SUNY, rot(0, 24, 0), .06), lathe([(.02, 0), (.62, 0), (.62, 1.5), (.02, 1.5)], SKYB, 10, (2.3, 0, .5), None, 30), lathe([(.02, 0), (.8, 0), (.02, 1.4)], LEAFG, 10, (2.3, 1.5, .5), None, 30)])
nm = seg('topL'); A_(nm, top((-.4, .5, 0), .62, (SKYB, SUNY, TOM), rot(0, 20, 66), 11))
nm = seg('sawB'); A_(nm, [plate([(-2.6, 0), (2.6, 0), (.5, 4.4), (-.5, 4.4)], 3.0, SKYB, None, (0, 0, 0), 0), peg((0, 3.5, -1.7), .7, (0, 0, -1), SUNY, .3, 10)]); m = rot(0, 0, 13); C = Vector((0, 4.4, 0)); A_(nm, [gutter([C + m @ Vector((x, .3, 0)) for x in (-9.4, 0, 9.4)], 3.4, 1.1, BEECH, SUNY, (0, 1, 0), 4, .45, under=TOM)])
for q, c, k in ((1, MINT, 'violet'), (-1, ORAN, 'green')): p = C + m @ Vector((q * 8.0, .6, 0)); A_(nm, turned([(.9, 0), (1.1, .4), (2.6, 2.2), (2.8, 2.7), (2.3, 2.7), (.02, 1.2)], [(0, c), (3, SUNY), (5, BEECHD)], 14, tuple(p), m, 40)); P_(nm, mb(tuple(p + m @ Vector((0, 3.1, 0))), 1.7, k))
nm = seg('stackB'); A_(nm, turned([(.02, 0), (5.4, 0), (5.6, .5), (5.3, 1.1), (.02, 1.1)], [(0, BEECH)], 22) + [s for i, c in enumerate((TOM, ORAN, SUNY, LEAFG, SKYB, LILAW)) for s in turned([(.02, 0), (4.4 - .52 * i, 0), (4.9 - .54 * i, .5), (4.9 - .54 * i, 1.3), (4.4 - .52 * i, 1.8), (.02, 1.8)], [(0, c)], 20, (.12 * (i % 2), 1.1 + 1.8 * i, .1 * (i % 3)), None, 50)] + [lathe([(.5, 11.9), (.5, 12.6), (1.0, 13.2), (1.15, 13.9), (.8, 14.7), (.02, 14.9)], WALNUT, 12, (0, 0, 0), None, 50), ring(2.9, 1.0, PINKW, (6.6, .95, -1.8), rot(0, 0, 9), 18, 6)])

# ---- step 2, everything that rings, swings and ticks
nm = seg('bellT'); A_(nm, turned([(.02, 0), (1.8, 0), (1.9, .5), (.8, 1.0), (.02, 1.0)], [(0, TOM)], 12) + [tube([(0, .8, 0), (0, 8, 0), (0, 13.0, 0), (1.4, 15.6, 0), (4.0, 15.6, 0), (5.0, 14.0, 0)], [.62, .55, .5, .46, .42, .4], SKYB, 8, 16, 1, V3)] + [ball((5.0, 13.8, 0), .6, SUNY, None, 1)]); A_(nm, bell_((5.0, 13.0, 0), 2.6, rot(0, 0, 7), 14), 'c')
nm = seg('metroT'); A_(nm, [box((0, .5, 0), (6.4, 1.0, 5.4), WALNUT, None, .12), box((0, 7.0, .2), (5.6, 12.0, 4.4), BEECH, None, .12, .42), plate([(-1.9, 0), (1.9, 0), (1.0, 9.4), (-1.0, 9.4)], .2, CREAMW, rot(5.6, 0, 0), (0, 2.0, -2.15), 0), box((0, 13.5, .2), (2.9, .9, 2.5), TOM, None, .12)]) # tick
A_(nm, [bar((0, 1.6, -2.7), (4.2, 14.4, -2.2), .3, BELLB)], 'c'); A_(nm, [lathe([(.02, -.35), (1.1, -.35), (1.1, .35), (.02, .35)], TOM, 14, (3.0, 10.8, -2.35), rot(90, 0, 0), 30)] + [box((0, 3.4 + i * 1.5, -2.2 + i * .14), (1.8 - .1 * i, .16, .1), INKM) for i in range(5)])
nm = seg('xyloL'); A_(nm, [bar((-2.6, .4, -.9), (2.6, .4, -.5), .4, WALNUT), bar((-2.6, .4, .9), (2.6, .4, .5), .4, WALNUT)] + [box((-2.3 + i * .92, .82, 0), (.72, .3, 3.0 - .26 * i), PASTEL[i], None, 0) for i in range(6)] + [rod((-1.2, 1.3, -1.6), (1.6, 1.3, .3), .1, BEECHD, 5), ball((-1.35, 1.34, -1.7), .36, TOM, None, 1)])
nm = seg('bellL'); A_(nm, bell_((0, 2.0, 0), 1.15, rot(0, 0, 10), 11, clap=False), 'c'); A_(nm, [ball((1.9, .5, -.4), .5, WALNUT, None, 1), ring(.8, .12, SKYB, (-1.6, .14, -.7), None, 12, 4)])
nm = seg('forkL'); A_(nm, turned([(.02, 0), (1.1, 0), (1.1, .5), (.02, .6)], [(0, WALNUT)], 10)); A_(nm, [rod((0, .5, 0), (0, 1.7, 0), .2, BELLB, 6), tube([(-.7, 4.6, 0), (-.7, 2.6, 0), (0, 1.7, 0), (.7, 2.6, 0), (.7, 4.6, 0)], [.17] * 5, BELLB, 6, 10, 1, V3)], 'c')
nm = seg('drumL'); A_(nm, turned([(.02, 0), (1.5, 0), (1.6, .2), (1.6, .5), (1.45, .55), (1.45, 1.7), (1.6, 1.75), (1.6, 2.05), (1.5, 2.2), (.02, 2.25)], [(0, SUNY), (4, SKYB), (5, SUNY), (8, CREAMW)], 14) + [bar((math.cos(a) * 1.5, .5, math.sin(a) * 1.5), (math.cos(a + .39) * 1.5, 1.8, math.sin(a + .39) * 1.5), .1, CREAMW) for a in [i / 8 * math.tau for i in range(8)]] + [rod((-1.9, 2.4, -.7), (.6, 2.5, .2), .1, BEECH, 5), ball((.7, 2.5, .24), .24, TOM, None, 1)])
nm = seg('cradB') # the newts learned it here
for z in (-1.9, 1.9): A_(nm, [tube([(-7.2, 1.0, z), (-7.2, 9, z), (-6.6, 11.4, z), (-4.8, 11.9, z), (4.8, 11.9, z), (6.6, 11.4, z), (7.2, 9, z), (7.2, 1.0, z)], [.42] * 8, SKYB, 8, 20, 1, V3, 60)])
A_(nm, [box((0, .6, 0), (16.4, 1.2, 6.4), BEECH, None, .16)])
for i, k in enumerate(('rose', 'sun', 'green', 'sea', 'blue')):
    x = (i - 2) * 2.5; a = math.radians(40 if i == 4 else 0); p = Vector((x + math.sin(a) * 7.0, 11.9 - math.cos(a) * 7.0, 0)); P_(nm, mb(tuple(p), 1.24, k, None, False)); A_(nm, [rod(tuple(p + Vector((-math.sin(a), math.cos(a), 0)) * 1.2), (x, 11.8, z), .07, CREAMW, 3) for z in (-1.9, 1.9)])
nm = seg('chimeB'); A_(nm, [box((q * 6.4, 5.0, 0), (1.1, 10, 1.6), WALNUT, None, .1) for q in (1, -1)] + [box((0, 10.4, 0), (15.0, 1.2, 1.8), TOM, None, .12)] + [box((q * 6.4, .4, 0), (2.4, .8, 5), BEECH, None, .1) for q in (1, -1)]); L_ = [8.0, 7.2, 6.5, 5.9, 5.4, 5.0]
A_(nm, [s for i in range(6) for s in (lathe([(.44, 0), (.62, 0), (.62, L_[i]), (.44, L_[i])], BELLB, 9, (-4.6 + i * 1.84, 9.2 - L_[i], 0), None, 30),)], 'c'); A_(nm, [rod((-4.6 + i * 1.84, 9.0, 0), (-4.6 + i * 1.84, 10, 0), .1, CREAMW, 3) for i in range(6)] + [gutter([(-7.6, 13.6, 0), (0, 12.4, 0), (7.6, 11.6, 0)], 2.0, .7, BEECH, SUNY, UP, 6, .3, under=SKYB)]); P_(nm, mb((-3.2, 14.0, 0), .95, 'red') + mb((4.0, 13.2, 0), .95, 'green'))

# ---- step 3, the air: whoever lays marbles needs a nest that holds
nm = seg('houseT'); A_(nm, stripes((0, 0, 0), (0, 9.6, 0), .45, (TOM, CREAMW, TOM, CREAMW, TOM), 8) + turned([(1.7, 0), (1.5, .6), (.02, .7)], [(0, SUNY)], 10) + [box((0, 12.0, 0), (4.4, 4.6, 4.0), MINT, None, .12), plate([(-2.2, 0), (2.2, 0), (0, 2.4)], 3.9, MINT, None, (0, 14.2, 0), 0), disc_((0, 12.4, -2.08), 1.15, INKM, None, 14), ring(1.2, .2, SUNY, (0, 12.4, -2.05), rot(90, 0, 0), 14, 4), rod((0, 10.7, -1.8), (0, 10.7, -3.4), .18, BEECHD, 6)] + [box((q * 1.62, 15.4, -.1), (4.4, .5, 5.0), TOM, rot(0, 0, -q * 47.5)) for q in (1, -1)] + [box((0, 9.8, 0), (5.2, .5, 5.0), BEECH)]); P_(nm, mb((0, 12.3, -1.9), .8, 'sun'))
nm = seg('millT'); A_(nm, stripes((0, 0, 0), (0, 12.6, 0), .4, (SKYB, CREAMW, SKYB, CREAMW, SKYB, CREAMW), 8) + turned([(1.6, 0), (1.4, .5), (.02, .6)], [(0, BEECH)], 10) + [peg((0, 12.6, -.9), .7, (0, 0, -1), SUNY, .5, 10)]) # a windmill on a stick
for i in range(8):
    m = rot(0, 0, i * 45 + 9); c = PASTEL[i % 4]; P = [Vector((0, 12.6, -.5)) + m @ Vector(v) for v in ((0, .2, 0), (1.9, 1.5, -.9), (.5, 4.7, 0), (-.25, 2.2, .25))]; A_(nm, [quad([P[0], P[1], P[2]], c, (0, 0, -1)), quad([P[0], P[1], P[2]], c, (0, 0, 1)), quad([P[0], P[2], P[3]], CREAMW, (0, 0, -1)), quad([P[0], P[2], P[3]], c, (0, 0, 1))])
nm = seg('nestL'); A_(nm, [curl_((math.cos(a) * 1.45, .55 + .2 * (i % 2), math.sin(a) * 1.45), .75, .9, (math.cos(a), .5, math.sin(a)), i, ((BEECH, BEECHD, BEECHD), (SUNY, BEECHD, BEECHD), (BEECH, WALNUT, BEECHD))[i % 3]) for i, a in enumerate([j / 8 * math.tau for j in range(8)])]); P_(nm, mb((-.5, .95, -.2), .62, 'sea') + mb((.55, .9, .2), .58, 'rose') + mb((0, .95, .7), .55, 'sun'))
nm = seg('cloudL'); A_(nm, turned([(.9, 0), (.8, .4), (.02, .5)], [(0, BEECH)], 9) + [rod((0, .3, 0), (0, 2.8, 0), .14, BEECHD, 5), blob([lathe([(.02, -.4), (r, -.4), (r, .4), (.02, .4)], CREAMW, 14, (x, y, 0), rot(90, 0, 0), 30) for x, y, r in ((-1.2, 3.1, .8), (0, 3.5, 1.15), (1.2, 3.1, .85), (0, 2.9, .8))], .14, 260, 1)])
nm = seg('laceL'); A_(nm, [lath((-1.9, .18, .4), (1.6, .3, -1.1), .9, .8, .16, SKYB), lath((-1.2, .34, -.9), (2.0, .4, 1.0), .8, .7, .16, TOM), lath((-.4, .5, 1.6), (.6, .5, -1.9), .8, .7, .16, CREAMW)]) # feathers of thin board
nm = seg('kiteL'); m = rot(-62, 20, 0); A_(nm, [plate([(0, -1.9), (1.3, .5), (0, 1.7), (-1.3, .5)], .14, SUNY, m, (0, .9, 0), 0), bar(tuple(Vector((0, .98, 0)) + m @ Vector((0, -1.9, -.1))), tuple(Vector((0, .98, 0)) + m @ Vector((0, 1.7, -.1))), .12, TOM), tube([tuple(Vector((0, .9, 0)) + m @ Vector((0, -1.9, 0))), (-.4, .2, 2.6), (.6, .15, 3.6), (-.2, .15, 4.6)], [.07] * 4, CREAMW, 3, 9)] + [box((x, .22, z), (.7, .1, .4), c, rot(0, a, 0)) for x, z, a, c in ((-.3, 2.7, 20, TOM), (.5, 3.5, -30, SKYB), (-.1, 4.5, 40, TOM))])
nm = seg('treeB'); A_(nm, turned([(.02, 0), (1.9, 0), (1.5, .8), (1.1, 1.6), (1.0, 7), (.02, 7)], [(0, WALNUT)], 10)) # a tree as somebody remembers it who has only ever seen wood
for x, y, r, c, z in ((0, 9.8, 4.0, LEAFG, 0), (-3.7, 7.6, 2.7, MINT, -.5), (3.6, 8.2, 2.9, SUNY, .5)): A_(nm, turned([(.02, -.9), (r * .92, -.9), (r, -.6), (r, .6), (r * .92, .9), (.02, .9)], [(0, c)], 18, (x, y, z), rot(90, 0, 0), 30) + [ring(r * .55, .12, CREAMW, (x, y, z - .92), rot(90, 0, 0), 16, 3)])
A_(nm, [curl_((x + math.cos(a) * 1.0, y + .2, -1.9 + math.sin(a) * 1.0), .62, .8, (math.cos(a), .4, math.sin(a)), i) for x, y in ((0, 6.7),) for i, a in enumerate([j / 6 * math.tau for j in range(6)])] + [box((0, 6.3, -1.7), (2.8, .3, 2.6), BEECHD)]); P_(nm, mb((-.4, 7.2, -2.0), .6, 'violet') + mb((.5, 7.2, -1.8), .55, 'green'))
nm = seg('slopeB'); PH = [(-7.4, 11.4, 0), (-5, 10.6, 0), (-2.6, 6.4, 0), (0, 4.6, 0), (2.8, 6.8, 0), (5.0, 7.0, 0), (7.6, 3.4, 0)]; A_(nm, [track_(PH, 3.2, 1.1, 18, SKYB)] + [bar((x, 0, z), (x, y, z * .6), .5, BEECH) for x, y in ((-6.4, 10.4), (-2.6, 5.8), (2.8, 6.2), (6.0, 5.0)) for z in (-1.9, 1.9)] + [bar((-6.4, 2.0, -1.7), (-2.6, 5.0, -1.4), .36, TOM), bar((2.8, 5.4, -1.3), (6.0, 1.6, -1.7), .36, TOM)]); P_(nm, mb((-5.6, 12.6, 0), 1.45, 'red') + mb((.2, 6.4, 0), 1.45, 'sun') + mb((4.0, 8.9, 0), 1.45, 'violet')); A_(nm, turned([(.02, 0), (2.4, 0), (2.7, .4), (2.7, 2.0), (2.4, 2.0), (2.3, .7), (.02, .6)], [(0, SUNY), (3, TOM), (4, BEECHD)], 14, (9.6, 0, 0)))

# ---- step 4, skittles: here somebody has been practising
nm = seg('skitT'); A_(nm, skittle((0, 0, 0), 14.6, CREAMW, TOM, None, 16)); A_(nm, turned([(2.86, 3.7), (2.92, 3.8), (2.92, 4.7), (2.86, 4.8)], [(0, SKYB)], 16))
nm = seg('aimT'); A_(nm, [bar((q * 3.6, 0, .8), (q * .9, 13.6, .2), .55, WALNUT) for q in (1, -1)] + [bar((0, 0, 4.4), (0, 11.4, .4), .5, WALNUT)] + [s for i, (r, c) in enumerate(((4.4, TOM), (3.4, CREAMW), (2.4, SKYB), (1.3, SUNY))) for s in [lathe([(.02, 0), (r, 0), (r, .3), (.02, .3)], c, 20 if i < 2 else 14, (0, 9.4, -.3 - .22 * i), rot(-90, 0, 0), 30)]]); P_(nm, mb((1.3, 10.4, -1.3), .85, 'ink'))
nm = seg('skitL'); A_(nm, skittle((-.8, .72, .8), 3.6, CREAMW, SKYB, rot(0, 30, 0) @ rot(-88, 0, 0), 9) + skittle((1.6, 0, .4), 3.6, CREAMW, TOM, None, 9)); P_(nm, mb((-1.4, .7, -1.2), .7, 'red'))
nm = seg('spoonL'); A_(nm, [strip([(0, 1.0, -1.4), (0, .5, -.2), (0, .8, 1.4), (0, 1.9, 3.0)], .2, .5, (BEECH, BEECHD, BEECHD), 7)] + turned([(.02, -.6), (.6, -.45), (1.0, 0), (1.06, .3), (.92, .3), (.5, -.2), (.02, -.3)], [(0, BEECH), (3, TOM), (4, BEECHD)], 11, (0, 1.2, -2.0), rot(-14, 0, 0)) + [box((0, .28, .5), (1.6, .56, .7), WALNUT)]); P_(nm, mb((0, 1.75, -2.0), .72, 'green'))
nm = seg('mouseL'); MS = _t('#64607c', '#b8b0d0'); A_(nm, [lathe([(.02, 0), (.55, .25), (.95, 1.0), (.9, 1.8), (.5, 2.5), (.02, 2.75)], MS, 11, (0, .95, 1.4), rot(-90, 0, 0), 60), tube([(0, .8, 1.3), (.2, .5, 2.6), (-.5, .4, 3.6), (.3, .5, 4.4)], [.1, .1, .09, .05], PINKW, 4, 9)] + [lathe([(.02, -.12), (.5, -.12), (.5, .12), (.02, .12)], PINKW, 11, (q * .62, 1.75, -.1), rot(76, q * 24, 0), 30) for q in (1, -1)] + [ball((0, .95, -1.35), .18, INKM, None, 1)] + [ball((q * .42, 1.35, -.72), .13, INKM, None, 1) for q in (1, -1)] + [lathe([(.02, -.2), (.45, -.2), (.45, .2), (.02, .2)], TOM, 10, (q * .8, .45, z), rot(0, 0, 90), 30) for q in (1, -1) for z in (-.1, 1.0)]) # on wheels, and glad of it
nm = seg('cupL'); A_(nm, turned([(.02, 0), (.5, 0), (.4, .4), (.24, 1.0), (.3, 1.7), (.9, 2.2), (1.05, 2.9), (.9, 2.9), (.7, 2.4), (.02, 2.2)], [(0, SKYB), (3, SUNY), (6, TOM), (7, BEECHD)], 12, (0, .5, 0), rot(0, 0, -74)) + [tube([(2.2, .9, 0), (2.8, .2, .9), (1.8, .12, 1.7), (.4, .2, 1.7)], [.06] * 4, CREAMW, 3, 8), ball((-.2, .6, 1.7), .6, TOM, None, 2)])
nm = seg('ninB')
for i, (x, z) in enumerate(((0, -2.8), (-2.2, -.6), (2.2, -.6), (-4.4, 1.6), (0, 1.6), (4.4, 1.6))): A_(nm, skittle((x, 0, z), 7.6 if i else 8.6, CREAMW, (SUNY, TOM, SKYB, TOM, SKYB, TOM)[i], rot(0, 0, 13) if i == 5 else None, 10))
P_(nm, mb((6.6, 2.0, -1.6), 2.0, 'ink', None, False)); A_(nm, skittle((-6.8, 1.35, -1.2), 7.2, CREAMW, LEAFG, rot(0, 40, 0) @ rot(-89, 0, 0), 10))
nm = seg('castB'); A_(nm, [arch_((0, 0, 0), 1.7, 3.4, 3.6, SKYB, 10), box((0, 4.2, 0), (7.6, 1.6, 3.4), SUNY, None, .1)] + [lathe([(.02, 0), (1.5, 0), (1.5, 6.6), (.02, 6.6)], TOM, 14, (q * 5.4, 0, 0), None, 30) for q in (1, -1)] + [box((q * 5.4, 7.3, 0), (3.6, 1.4, 3.6), BEECH, rot(0, 8 * q, 0), .1) for q in (1, -1)] + [lathe([(.02, 0), (2.0, 0), (.02, 3.6)], LEAFG, 14, (5.4, 8.0, 0), None, 30), lathe([(.02, 0), (2.0, 0), (.02, 3.6)], LEAFG, 14, (-3.6, 1.9, -4.4), rot(98, 30, 0), 30), arch_((0, 5.0, 0), 0.9, 2.4, 3.0, PINKW, 9), box((-8.4, 1.1, -2.6), (2.2, 2.2, 2.2), LILAW, rot(0, 32, 0), .1)]); P_(nm, mb((-5.4, 9.4, 0), 1.35, 'blue') + mb((0, 1.4, -.6), 1.4, 'red'))

# ---- step 5, the spirals: from here on it can only go round
nm = seg('spirT'); A_(nm, stripes((0, 0, 0), (0, 16.4, 0), .5, (WALNUT,), 8) + turned([(.02, 0), (3.4, 0), (3.4, .7), (.02, .8)], [(0, SUNY)], 16) + [track_(helix((0, 0), 2.9, 15.2, 1.5, 3.4, 26), 2.0, .7, 26, TOM, SUNY, BEECH, None, UP, .3)] + funnel((0, 14.6, 0), 2.5, 4.2, SKYB, SUNY, BEECH, 14, .3)); HX = helix((0, 0), 2.9, 15.2, 1.5, 3.4, 26); P_(nm, [t for i, k in ((4, 'sun'), (12, 'violet'), (20, 'blue')) for t in mb(tuple(HX[i] + UP * 1.05), .82, k)])
nm = seg('shavT'); A_(nm, [strip(helix((0, 0), 2.7, .2, 15.4, 3.1, 30, 0, 1.0), .26, 2.5, (BEECH, SUNY, BEECHD), 34, (0, 1, 0), 50, .85, 1.5)]) # one shaving, as tall as a tree
nm = seg('shellL'); A_(nm, [strip(spiral((0, 1.5, 0), .3, 1.5, 2.1, 1.2, ((1, 0, 0), (0, 1, 0)), 20), .2, 1.3, (TOM, CREAMW, SUNY), 26, (0, 0, 1))])
nm = seg('bowlL'); A_(nm, turned([(.02, 0), (.9, 0), (.9, .3), (1.5, .8), (1.9, 1.6), (1.7, 1.6), (1.3, 1.0), (.02, .9)], [(0, SKYB), (4, SUNY), (5, BEECHD)], 14)); P_(nm, mb((-.6, 1.55, -.3), .68, 'rose') + mb((.65, 1.5, -.25), .66, 'green') + mb((0, 1.6, .7), .66, 'sun') + mb((.05, 2.45, 0), .6, 'blue'))
nm = seg('funL'); A_(nm, funnel((0, .3, 0), 1.5, 2.8, ORAN, SUNY, BEECH, 12, .28, rot(0, 0, 24)) + [ring(.7, .16, TOM, (.15, .7, 0), None, 12, 4)]); P_(nm, mb((-1.1, 3.0, 0), .85, 'violet'))
nm = seg('shavL'); A_(nm, [curl_((-1.0, .85, 0), .85, 1.6, (1, 0, .4), 1), curl_((1.0, .6, .8), .6, 1.4, (.5, 0, 1), 2, (SUNY, BEECH, BEECHD)), curl_((.5, .55, -1.2), .55, 1.1, (1, .2, -.6), 3)])
nm = seg('bowlB'); A_(nm, turned([(.02, 0), (3.0, 0), (3.2, .8), (1.6, 1.8), (1.6, 2.6), (4.6, 4.0), (6.8, 6.2), (7.6, 8.6), (7.0, 8.6), (6.0, 6.4), (3.6, 4.6), (1.0, 3.9), (.02, 3.9)], [(0, WALNUT), (4, MINT), (7, SUNY), (8, BEECH)], 24, (0, 0, 0), None, 50)); P_(nm, [t for a, r, y, k in ((.4, 5.4, 7.0, 0), (1.5, 5.0, 6.7, 1), (2.7, 5.5, 7.1, 2), (3.9, 5.0, 6.7, 5), (5.1, 5.4, 7.0, 6)) for t in mb((math.cos(a) * r, y + .5, math.sin(a) * r), 1.3, k)]) # round and round, and nobody has ever seen one fall in
nm = seg('wheelB'); WC = Vector((0, 7.0, 0)) # the lift: cups on a wheel
A_(nm, [ring(5.2, .42, TOM, tuple(WC + Vector((0, 0, z))), rot(90, 0, 0), 22, 4) for z in (-1.1, 1.1)] + [bar(tuple(WC + Vector((math.cos(a) * 5.2, math.sin(a) * 5.2, 0))), tuple(WC - Vector((math.cos(a) * 5.2, math.sin(a) * 5.2, 0))), .5, BEECH) for a in (0, math.pi / 4, math.pi / 2, math.pi * .75)] + [peg(tuple(WC + Vector((0, 0, -1.3))), 1.2, (0, 0, -1), SUNY, .5, 14)] + [bar((q * 3.6, 0, z), (0, 7, z), .7, SKYB) for q in (1, -1) for z in (-1.9, 1.9)])
for i in range(8): a = (i + .5) / 8 * math.tau; c = WC + Vector((math.cos(a) * 6.0, math.sin(a) * 6.0, 0)); A_(nm, turned([(.02, -.9), (.9, -.7), (1.25, .4), (1.05, .4), (.02, -.3)], [(0, SUNY), (3, BEECHD)], 9, tuple(c))); (i in (0, 1, 6, 7)) and P_(nm, mb(tuple(c + UP * .7), .9, i))

# ---- both sides of the road: one track without an end. Through the hill, once round the loop, through the next hill
W2 = 26.7; HT = 6.6
def base_(nm, cols): A_(nm, [box((0, .1, 4.6), (W2 * 2, 2.2, 11.6), BEECH, None, 0)] + [quad([(-W2 + W2 * 2 * i / 8, -.4, -1.24), (-W2 + W2 * 2 * (i + 1) / 8, -.4, -1.24), (-W2 + W2 * 2 * (i + 1) / 8, .75, -1.24), (-W2 + W2 * 2 * i / 8, .75, -1.24)], cols[i % len(cols)], (0, 0, -1)) for i in range(8)])
def looped(R_, z0, z1, xs, n=20): # the straight run, the loop, the straight run: points and where the open side looks
    P, U = [], []
    for x in xs: P.append(Vector((-x, HT, z0))); U.append(UP)
    for i in range(1, n): a = i / n * math.tau; P.append(Vector((math.sin(a) * R_, HT + R_ - math.cos(a) * R_, z0 + (z1 - z0) * i / n))); U.append(Vector((-math.sin(a), math.cos(a), 0)))
    for x in xs[::-1]: P.append(Vector((x, HT, z1))); U.append(UP)
    return P, U
nm = seg('cliffS'); base_(nm, (TOM, CREAMW)); P, U = looped(11.2, 2.6, 7.4, (W2, 16, 6, 2)); A_(nm, [gutter(P, 4.6, 1.8, BEECH, SUNY, n=len(P) - 1 + 4, th=.6, ups=U, under=TOM)])
A_(nm, [bar((x, 1, z + dz), (x, HT - .4, z + dz * .5), .8, BEECHD) for x, z in ((-21.5, 2.6), (-11.5, 2.6), (11.5, 7.4), (21.5, 7.4)) for dz in (-1.9, 1.9)] + [rod((0, 1, 10.4), (0, HT + 24.4, 10.4), .8, SKYB, 8), bar((0, HT + 23.4, 10.4), (0, HT + 23.4, 5.0), .7, SKYB), ball((0, HT + 25.2, 10.4), 1.5, SUNY, None, 2)])
for i, k in ((9, 'blue'), (16, 'sun')): P_(nm, mb(tuple(P[i] + U[i] * 2.7), 2.2, k, None, False))
P_(nm, mb((-15.2, HT + 2.6, 2.6), 2.1, 'green') + mb((18.0, HT + 2.6, 7.4), 2.1, 'red'))
nm = seg('cliffT'); base_(nm, (SKYB, CREAMW)) # the hill is a rainbow that somebody has sawn out of wood
for r1, r0, c in ((15.6, 12.9, TOM), (12.9, 10.2, SUNY), (10.2, 7.5, MINT), (7.5, 4.8, SKYB)): A_(nm, [arch_((0, 1.0, 4.9), r0, r1, 10.4 - (15.6 - r1) * .16, c, 12, back=False, inner=r0 < 5)])
A_(nm, [gutter([Vector((math.cos(a) * 16.0, 1.0 + math.sin(a) * 16.0, 4.9)) for a in [math.radians(172 - 164 * i / 14) for i in range(15)]], 4.2, 1.5, BEECH, SUNY, n=14, th=.5, ups=[Vector((math.cos(a), math.sin(a), 0)) for a in [math.radians(172 - 164 * i / 14) for i in range(15)]], under=LILAW)]); P_(nm, mb((-2.0, 19.7, 4.9), 2.3, 'rose', None, False) + mb((9.4, 16.4, 4.9), 2.0, 'sea'))
for q in (1, -1): A_(nm, [arch_((q * 15.2, 1.0, 4.9), 4.3, 5.5, 2.6, ORAN, 8, back=False, inner=False, m=rot(0, -q * 90, 0), k=1.72), quad([Vector((q * 15.6, 1.0 + math.sin(a) * 7.4, 4.9 + math.cos(a) * 4.3)) for a in [math.pi * i / 8 for i in range(9)]], INKM, (q, 0, 0))])
for x, h, c in ((-22.4, 11.0, LEAFG), (21.6, 9.4, MINT), (25.0, 6.6, LEAFG)): A_(nm, [lathe([(.7, 0), (.7, 2.2)], WALNUT, 6, (x, 1, 7.6), None, 50), lathe([(.02, 2.0), (2.7, 2.0), (.02, h)], c, 9, (x, 1, 7.6), None, 40)])

nm = seg('ledgeS'); A_(nm, [box((0, 2.0, .3), (26.8, 5.2, 1.6), BEECH, None, 0)] + [quad([(-13.4 + 26.8 * i / 6 + .22, .2, -.56), (-13.4 + 26.8 * (i + 1) / 6 - .22, .2, -.56), (-13.4 + 26.8 * (i + 1) / 6 - .22, 3.9, -.56), (-13.4 + 26.8 * i / 6 + .22, 3.9, -.56)], PASTEL[i], (0, 0, -1)) for i in range(6)] + [gutter([(-13.4, 6.4, .1), (0, 6.4, .1), (13.4, 6.4, .1)], 2.6, 1.0, BEECH, SUNY, UP, 2, .4, under=TOM)] + [box((x, 5.2, .1), (1.0, 2.0, 1.2), WALNUT) for x in (-11, -3.7, 3.7, 11)]); P_(nm, [t for x, k in ((-9.0, 1), (-1.4, 0), (.9, 2), (7.6, 4)) for t in mb((x, 7.65, .1), 1.1, k, light=False)])
nm = seg('lampS'); A_(nm, turned([(.02, 0), (1.5, 0), (1.6, .5), (.6, 1.1), (.42, 2.0), (.42, 7.4), (.7, 7.9), (.42, 8.3), (1.3, 9.3), (1.4, 9.8), (.02, 9.6)], [(0, TOM), (3, CREAMW), (5, SUNY), (7, SKYB)], 11)); P_(nm, mb((0, 11.0, 0), 1.75, 'sea', None, False))
def rail(x, tilt):
    for q in (1, -1): A_('stairs', [gutter([(q * x, 1.7, 1.4), (q * x, 2.0, -.6), (q * x, 7.4, -15.4), (q * x, 7.9, -17.2)], 2.8, 1.1, BEECH, SUNY, UP, 6, .45, under=TOM)] + [box((q * x, .5 + y * .5, z), (1.6, y + 1.6, 1.0), WALNUT) for z, y in ((.6, .6), (-7.6, 3.4), (-15.8, 6.2))]); P_('stairs', mb((q * x, 3.6 + q, -1.6 - 2.7 * (1 + q)), 1.15, 'blue' if q > 0 else 'red') + mb((q * x, 7.4 - q * .3, -12.2 + q * .8), 1.15, 'green' if q > 0 else 'violet'))
region_kit.stairs(S, ('#3c6ca0', '#5c94c8'), ('#a87414', '#c89c30'), ('#94703c', '#b8945c'), rail)

# ---- far off: more of it
nm = seg('farzig') # to and fro and down
A_(nm, [bar((q * 7.4, 0, 0), (q * 7.4, 47 if q < 0 else 42, 0), 1.3, BEECH) for q in (1, -1)] + [ball((q * 7.4, 47.6 if q < 0 else 42.6, 0), 1.6, PMINT, None, 1) for q in (1, -1)])
for i in range(6): y = 41 - i * 6.6; q = 1 if i % 2 else -1; A_(nm, [track_([(q * 8.2, y, 0), (0, y - 2.0, 0), (-q * 8.2, y - 4.4, 0)], 4.4, 1.7, 2, (PPINK, PSKY, PSUN)[i % 3], CREAMW, BEECH, th=.7)]); i % 2 == 0 and P_(nm, mb((q * (3.2 - i * 1.6), y - .2, 0), 2.0, i + 1, light=False, shine=False))
nm = seg('fartower'); A_(nm, stripes((0, 0, 0), (0, 47, 0), 1.7, (CREAMW, PPINK, CREAMW, PPINK, CREAMW, PPINK), 9, True, 1.2) + [track_(helix((0, 0), 6.0, 45, 3, 3.6, 26, 0, 7.2), 4.2, 1.6, 26, PMINT, CREAMW, BEECH, None, UP, .7)] + funnel((0, 44, 0), 6.6, 11, PSKY, PSUN, BEECH, 12, .3)); HX = helix((0, 0), 6.0, 45, 3, 3.6, 26, 0, 7.2); P_(nm, [t for i, k in ((3, 'sun'), (11, 'red'), (18, 'green')) for t in mb(tuple(HX[i] + UP * 2.2), 1.8, k, light=False, shine=False)] + mb((0, 54, 0), 5.0, 'rose', None, False, light=False))
nm = seg('farglobe'); A_(nm, turned([(.02, 0), (6.6, 0), (6.8, 2), (3.0, 4.4), (1.8, 8), (2.8, 12), (1.6, 16), (1.6, 25), (3.2, 27.6), (6.4, 30.4), (6.6, 32), (.02, 31)], [(0, PSUN), (2, BEECH), (4, PLILA), (6, BEECH), (8, PSUN)], 14)); P_(nm, mb((0, 37.6, 0), 8.0, 'violet', None, False, shine=False))

# ---- behind the arena: the Top. Every marble has been here once
nm = seg('toptower'); G_ = lambda *sh, mt='m': [S.add(nm, s, mt) for s in sh]; ZT = 6
def big(P, U=None, w=9, h=3.4, n=30, col=TOM, rim=SUNY, inn=BEECH): return gutter(P, w, h, inn, rim, UP, n, 1.3, U, under=col)
# a tower of blocks: drums, a gallery of arches, and on top the largest funnel there is
G_(*turned([(.02, 0), (30, 0), (30.6, 2), (30, 5), (24, 5), (24, 6), (24, 30), (26, 31), (26, 35), (19, 35), (19, 36), (18, 62), (20.4, 63), (20.4, 67), (14, 67), (13.4, 90), (15.6, 91), (15.6, 95), (.02, 95)], [(0, SKYB), (4, BEECH), (6, SUNY), (9, MINT), (11, SUNY), (14, PINKW), (15, SUNY)], 28, (0, 0, ZT), None, 35))
for y, r, n, w, h in ((8, 24, 7, 3.6, 13), (39, 18.7, 6, 3.0, 11), (71, 13.8, 5, 2.2, 9)):
    for i in range(n):
        a = math.radians(-84 + 168 * i / (n - 1)); m = rot(0, -math.degrees(a), 0); c = Vector((math.sin(a) * (r - .3), y, ZT - math.cos(a) * (r - .3))); G_(arch_(tuple(c + Vector((0, h - w, 0))), w, w * 1.3, 2.6, TOM if y < 60 else SKYB, 8, back=False, m=m), *[box(tuple(c + m @ Vector((q * w * 1.15, (h - w) / 2, 0))), (w * .3, h - w, 2.6), TOM if y < 60 else SKYB, m) for q in (1, -1)]); O = [(-w, 0), (w, 0)] + [(math.cos(math.pi * j / 8) * w, h - w + math.sin(math.pi * j / 8) * w) for j in range(9)]; G_(quad([c + m @ Vector((x, yy, -.4)) for x, yy in O], INKM, m @ Vector((0, 0, -1))))
        (i + int(y)) % 2 and P_(nm, mb(tuple(c + m @ Vector((0, w * .82, -1.4))), w * .8, i + int(y / 30), None, False, light=False))
G_(*turned([(5, 95), (6.4, 100), (24, 116), (26.4, 118), (26.4, 122), (23.4, 122), (6, 106), (.02, 105)], [(0, SKYB), (3, SUNY), (5, BEECH)], 28, (0, 0, ZT), None, 40)); P_(nm, marble((0, 130, ZT), 17, 'red', swirl((0, -.1, -1), 28), False, 9))
# the two long ways down: out of the tower, round a loop, over a hill
for q, c in ((1, TOM), (-1, SKYB)):
    P, U = [], []; add = lambda x, y, z, u=UP: (P.append(Vector((q * x, y, z))), U.append(Vector((q * u[0], u[1], u[2]))))
    for x, y, z in ((8, 96, ZT - 12), (20, 93, ZT - 13), (32, 84, ZT - 13), (41, 70, ZT - 13), (48, 55.5, ZT - 13), (55.5, 43, ZT - 13)): add(x, y, z)
    R_ = 17; cx, cy = 75, 47
    for i in range(0, 25): a = math.radians(-36 + 396 * i / 24); add(cx + math.sin(a) * R_, cy - math.cos(a) * R_, ZT - 13 + 11 * i / 24, (-math.sin(a), math.cos(a), 0))
    for x, y, z in ((86, 30.4, ZT - 1), (96, 34, ZT - 1), (106, 38, ZT - 1), (116, 34, ZT - 1), (126, 19, ZT - 1), (138, 9, ZT - 1)): add(x, y, z)
    G_(big(P, U, 9.4, 3.6, 62, c)); G_(*[bar((q * x, 0, z + dz), (q * x, y, z + dz * .45), 1.8, BEECH) for x, y, z in ((36, 75, ZT - 13), (54, 41, ZT - 12), (90, 29, ZT - 1), (106, 35.5, ZT - 1), (118, 28, ZT - 1)) for dz in (-5, 5)]); G_(*[bar((q * 36, y0, ZT - 13 - 4), (q * 54, y0 + 14, ZT - 12 - 4), 1.3, SUNY) for y0 in (4, 20)], bar((q * 90, 6, ZT - 6), (q * 106, 26, ZT - 6), 1.3, SUNY), bar((q * 90, 26, ZT - 6), (q * 106, 6, ZT - 6), 1.3, SUNY))
    for i, k in ((3, 'sun'), (12, 'violet'), (18, 'green'), (24, 'rose'), (34, 'sea')): P_(nm, mb(tuple(P[i] + U[i] * 5.0), 4.3, k, None, False, light=False))
    G_(*turned([(.02, 0), (9, 0), (9.6, 1.6), (9.6, 7), (8.4, 7), (8, 2), (.02, 2)], [(0, SUNY), (3, TOM), (4, BEECHD)], 18, (q * 142, 0, ZT - 1)))
    G_(*[lathe([(.02, 0), (11 * k, 0), (.02, 30 * k)], cc, 12, (q * x, 0, z), None, 40) for x, z, k, cc in ((60, 24, 1.5, MINT), (84, 26, 1.2, LEAFG), (112, 24, 1.35, MINT), (40, 26, 1.2, LEAFG))]) # behind it a wood of cones

# ---- the gate: a loop on either side, and between them the way to the one who has them on its head
g = Asset('MarbleGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); GF = lambda sg, *sh, mt='m': [g.add(sg, s, mt) for s in sh]
for q in (1, -1):
    X = q * 17.6; GF('frame', *turned([(.02, 0), (5.4, 0), (5.6, 1.4), (5.0, 2.8), (3.9, 3.4), (3.9, 11), (4.7, 12), (4.7, 14), (3.9, 15), (3.9, 25.6), (4.9, 26.6), (5.2, 28.6), (4.4, 30), (.02, 30)], [(0, SKYB), (3, BEECH), (5, TOM), (8, BEECH), (10, SUNY)], 18, (X, 0, .4), None, 40)); GF('frame', *[box((X + math.cos(a) * 3.9, y, .4 - math.sin(a) * 3.9), (1.1, 5.6, .5), c, rot(0, math.degrees(a) - 90, 0), .1) for y in (7.2, 20.2) for a, c in ((math.pi / 2, MINT), (math.pi / 2 - .9, PINKW), (math.pi / 2 + .9, PINKW))])
    P, U = [], []; add = lambda x, y, z, u: (P.append(Vector((q * x, y, z))), U.append(Vector((q * u[0], u[1], u[2]))))
    for x, y in ((1.2, 40.6), (6, 41.6), (12, 42.2), (19, 40.2)): add(x, y, .4, UP)
    R_ = 14.2; cx, cy = 34, 25.4
    for i in range(0, 25): a = math.radians(-148 + 508 * i / 24 - 0); r = R_ - 1.8 * i / 24; add(cx + math.sin(a) * r * 1.0, cy - math.cos(a) * r, .4 - 8.4 * i / 24, (-math.sin(a), math.cos(a), 0)) if i > 1 else None
    add(cx + 12, cy - 12.6, -8.6, UP); add(cx + 17, cy - 11.4, -8.6, UP)
    GF('frame', gutter(P, 6.0, 2.3, BEECH, SUNY, n=50, th=.8, ups=U, under=TOM)); t_ = (P[-1] - P[-2]).normalized(); GF('frame', *funnel(tuple(P[-1] + UP * 1.3 - t_ * .6), 3.6, 5.0, SUNY, SKYB, BEECHD, 14, .66, turn_to(t_)))
    for i in range(6, len(P) - 3, 5): t_ = (P[i + 1] - P[i - 1]).normalized(); sd = t_.cross(U[i]).normalized(); v = sd.cross(t_); GF('frame', box(tuple(P[i] - v * .6), (6.8, 1.4, 1.6), SKYB, Matrix((sd, v, -t_)).transposed(), .2))
    for i, k in ((3, 'blue'), (10, 'sun'), (16, 'violet'), (22, 'green')):
        for s, mt in marble(tuple(P[i] + U[i] * 3.0), 2.5, k): GF('frame', s, mt=mt)
    GF('frame', *[bar((q * x, 0, z + dz), (q * x, y, z + dz * .4), 1.2, BEECH) for x, y, z in ((27, 12.6, -1), (44, 12.6, -7.4)) for dz in (-3, 3)], *turned([(.02, 0), (9.6, 0), (9.9, .8), (9.2, 1.4), (.02, 1.4)], [(0, MINT)], 20, (q * 36, 0, -3.4)))
    # the doors: two halves of one round game, with a groove for a marble that nobody has ever got out
    sg = 'doorR' if q > 0 else 'doorL'; O = [(.35, 0), (12.5, 0), (12.5, 18.6), (11.2, 22.4), (8.4, 25.6), (4.6, 27.8), (.35, 28.6)]; GF(sg, plate([(q * x, y) for x, y in O][::q], 1.5, BEECH, None, (0, .5, .8), 0)); IN = [(x * .93 + .4, y * .95 + .8) for x, y in O]; GF(sg, plate([(q * x, y) for x, y in IN][::q], .4, (SKYB if q > 0 else TOM), None, (0, .5, -.05), 0))
    CD = Vector((0, 13.6, -.35))
    for r in (3.6, 6.3, 9.0, 11.6): GF(sg, arch_(tuple(CD), r, r + .7, .9, SUNY, 12, *((-88, 88) if q > 0 else (92, 268)), back=False))
    GF(sg, *[box(tuple(CD + Vector((math.cos(a) * r, math.sin(a) * r, 0))), (2.2, .7, .9), SUNY, rot(0, 0, math.degrees(a))) for a, r in (((.5, 5.3), (-.7, 8.0), (1.0, 10.6), (-1.2, 5.3)) if q > 0 else ((2.4, 8.0), (3.6, 5.3), (4.2, 10.6), (2.9, 10.6)))]); GF(sg, *[s for s in turned([(1.5, -.4), (2.0, -.3), (2.0, .5), (1.5, .6)], [(0, TOM)], 14, tuple(CD), rot(-90, 0, 0))] if False else [ball((q * 1.6, 13.6, -1.2), .7, WALNUT, None, 2)])
for s, mt in marble((3.9, 21.6, -1.3), 1.15, 'green') + marble((-7.6, 11.0, -1.3), 1.15, 'sun'): GF('doorR' if s is not None and False else 'frame', s, mt=mt) if False else None
# over the way: the bell that rings for whoever gets through
GF('frame', arch_((0, 25.0, .6), 13.2, 15.6, 3.4, SKYB, 14, 14, 166), *[bar((0, 41.4, .4), (0, 39.6, .4), .6, SUNY)]); GF('frame', *bell_((0, 40.2, .4), 3.5, None, 16), mt='c')
for s, mt in marble((0, 45.4, .4), 3.8, 'red', swirl((0, 0, -1), 25)): GF('frame', s, mt=mt)
region_kit.sockets(g, SUNY)
resize(S, [n for n in S.segs if n.endswith('L')], 1.35, (0, 0, 0), (0, 0, 0)) # small things look smaller in the game than here
V_ = (0, 24, -.95)
region_kit.finish(S, g, [(['sawT', 'topT', 'marbL', 'ringL', 'blockL', 'topL', 'sawB', 'stackB', 'bellT', 'metroT'], 2, V_, 8), (['xyloL', 'bellL', 'forkL', 'drumL', 'cradB', 'chimeB', 'houseT', 'millT', 'nestL', 'cloudL', 'laceL', 'kiteL'], 2, V_, 8), (['treeB', 'slopeB', 'skitT', 'aimT', 'skitL', 'spoonL', 'mouseL', 'cupL', 'ninB', 'castB'], 2, V_, 8), (['spirT', 'shavT', 'shellL', 'bowlL', 'funL', 'shavL', 'bowlB', 'wheelB', 'lampS', 'stairs', 'ledgeS'], 2, V_, 8), (['cliffS', 'cliffT', 'farzig', 'fartower', 'farglobe'], 3, (0, 40, -1.0), 26), (['toptower'], 0, (0, 60, -1.0), 70)], 'marble', (.6, .8, .9), sys.argv)
