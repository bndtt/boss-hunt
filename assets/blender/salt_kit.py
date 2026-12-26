"""What everything on Saltlick Hill is made of: brass, lenses, ladders, night in jars, and stars that somebody has mended. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa, resize
from broth_kit import grid
from world_kit import Limb, tree_of, Look, paint, stroke
V3 = (0, 0, 1)
BRS, BRSD, BRSL = _t('#8c4c10', '#ffcf6c'), _t('#5a2e14', '#b8783a'), _t('#b87c28', '#ffe49a')
COP, COPD = _t('#84341c', '#f0986c'), _t('#4c2020', '#a85c44')
IVO, IVOD, PAPR = _t('#b09478', '#f8e8cc'), _t('#8c7468', '#d8c0a4'), _t('#b8986c', '#f4dcae')
PLUM, PLUMD, PLUML = _t('#40223c', '#94607c'), _t('#24142c', '#5c3c5c'), _t('#6c3c5c', '#c08c98')
RUS, RUSD, RUSL = _t('#a03c14', '#f09448'), _t('#641e14', '#b45830'), _t('#c8682c', '#ffc07c')
COR, CORD = _t('#a82c34', '#ff7c64'), _t('#6c1a2c', '#b84448')
TEA, TEAD, TEAL_ = _t('#0c6c74', '#54d0c0'), _t('#0a4450', '#2c9094'), _t('#3c9c98', '#a4ecd4')
MUS, MUSD = _t('#b46c08', '#ffcc3c'), _t('#7c440c', '#cc8c24')
NIT, NITD, NITL = _t('#1c1c54', '#5454b0'), _t('#100e30', '#302e74'), _t('#3c3c90', '#8c88e0')
LEA, LEAD, WOD, WODD = _t('#6c3418', '#c88048'), _t('#3c1c14', '#80482c'), grain('#6c3c20', '#c88850', 1.2), grain('#40241c', '#885438', 1.2)
WOL, WOLD = _t('#a48878', '#f8e6cc'), _t('#786074', '#c8a89c')
STR, STRD, STRP = _t('#c87c10', '#ffd854'), _t('#8c480c', '#e09c28'), _t('#e0a848', '#fff0b0') # a star when it is out, its shaded side, polished
STG, LMP, LENS, WINS, HOT = '#e89a1c', '#d8780e', '#d08c28', '#c8680c', '#e8540c' # what glows: small pieces only
INKN = '#120e24'

def banded(p0, p1, stops): # colour by the way along a line: stops = [(end 0..1, colour)...]
    a = Vector(p0); d = Vector(p1) - a; L = d.length_squared
    def f(p, n):
        u = (Vector(p) - a).dot(d) / L
        for e, c in stops:
            if u <= e: return c(p, n) if callable(c) else rgb(c)
        c = stops[-1][1]; return c(p, n) if callable(c) else rgb(c)
    return f
def scope(p0, p1, r0, r1, cols=(PLUM, IVO, PLUM), seg=8, trim=BRS, fine=True, glow=LENS):
    """A telescope from its eyepiece p0 to its lens p1, widening in steps, one colour a draw. [(shape, material)...]"""
    p0, p1 = Vector(p0), Vector(p1); L = (p1 - p0).length; k = len(cols); m = turn_to(p1 - p0); P = []; S = []
    if fine: P += [(.02, 0), (r0 * .62, 0), (r0 * .8, .02 * L), (r0 * .62, .045 * L)]; S.append((.046, BRSD))
    u0 = .045 if fine else 0
    for i in range(k):
        a, b = u0 + (.94 - u0) * i / k, u0 + (.94 - u0) * (i + 1) / k; r = r0 + (r1 - r0) * i / max(1, k - 1); t = .022
        P += [(r * 1.14, (a + .002) * L), (r * 1.14, (a + t) * L), (r, (a + t + .003) * L), (r, b * L)] if fine else [(r, (a + .003) * L), (r, b * L)] # a corner has one colour: every band begins a hair late
        if fine: S.append((a + t + .001, trim))
        S.append((b + .001, cols[i]))
    P += [(r1 * 1.2, .943 * L), (r1 * 1.26, L), (r1 * .98, L), (r1 * .92, .95 * L)]; S.append((9, trim))
    o = [(lathe(P + [(.02, .95 * L)], banded(p0, p1, S), seg, tuple(p0), m, 35), 'c')]
    q = p0 + m @ Vector((0, .965 * L, 0)); o.append((lathe([(r1 * .93, 0), (r1 * .7, .05 * r1), (.02, .13 * r1)], '#2c4c78', seg, tuple(q), m, 60), 'c')) # the lens, dark and curved
    if glow: o.append((surf([[q + m @ Vector((math.cos(a) * r1 * .92, .1 * r1, math.sin(a) * r1 * .92)), q + m @ Vector((math.cos(a) * r1 * .6, .17 * r1, math.sin(a) * r1 * .6)), q + m @ Vector((math.cos(b) * r1 * .6, .17 * r1, math.sin(b) * r1 * .6)), q + m @ Vector((math.cos(b) * r1 * .92, .1 * r1, math.sin(b) * r1 * .92))] for a, b in [(i / seg * math.tau, (i + 1) / seg * math.tau) for i in range(seg)]], glow, 60), 'g'))
    return o
def fstar(at, r, m=None, th=.34, k=.46, a=STR, b=STRD, odd=None, oc=(TEAL_, TEA), back=True, a0=0.0):
    """A star with five points, cut like a stone; looks along m's -z and +z. odd = number of the point that is a spare part."""
    at, m = Vector(at), m or Matrix.Identity(3); O = [Vector((math.sin(a0 + i * math.pi / 5) * r * (k if i % 2 else 1), math.cos(a0 + i * math.pi / 5) * r * (k if i % 2 else 1), 0)) for i in range(10)]; F = {}
    for s in ((-1, 1) if back else (-1,)):
        top = Vector((0, 0, s * th * r))
        for i in range(10):
            p = ((i + 1) // 2) % 5; c = (p == odd, (i % 2 == 0) == (s < 0)); F.setdefault(c, []).append([at + m @ q for q in (O[i], O[(i + 1) % 10], top)])
    return [_shape(outward(f, tuple(at)), (oc if c[0] else (a, b))[0 if c[1] else 1]) for c, f in F.items()]
def mended(at, r, m=None, odd=2, a0=0.0, lit=True, th=.3, staples=True, core=.5):
    """A star that has been repaired: one point is a spare part, a crack has been stapled, and the heart is lit again. [(shape, material)...]"""
    at, m = Vector(at), m or Matrix.Identity(3); o = [(s, 'm') for s in fstar(at, r, m, th, .46, STR, STRD, odd, (TEAL_, TEA) if odd is not None and odd % 2 == 0 else (_t('#b46070', '#ffb8b0'), _t('#84384c', '#d87c80')), True, a0)]
    if lit: # a smaller star inside it, raised, and that is what shines
        for s in (0, 180): o += [(x, 'g') for x in fstar(tuple(at + m @ rot(0, s, 0) @ Vector((0, 0, -(th * (1 - core) + .04) * r))), r * core, m @ rot(0, s, 0), th, .46, STG, '#d07c10', None, back=False, a0=a0 if not s else -a0)]
    if staples and odd is not None: # brass bands where the new point begins
        a = a0 + odd * math.tau / 5; d = Vector((math.sin(a), math.cos(a), 0)); s = Vector((d.y, -d.x, 0))
        for z in (-1, 1): o += [(bar(at + m @ (d * r * .47 + s * q * r * .23 + Vector((0, 0, z * th * r * .36))), at + m @ (d * r * .69 + s * q * r * .13 + Vector((0, 0, z * th * r * .34))), r * .075, BRSD), 'm') for q in (-.8, .8)]
    return o
def ladder(p0, p1, w, n=8, r=.16, col=WOD, rung=None, side=(1, 0, 0), sides=4, over=.03):
    """Two rails and n rungs from p0 up to p1; the rungs run along `side`."""
    p0, p1, s = Vector(p0), Vector(p1), Vector(side).normalized() * w / 2; d = p1 - p0; o = [tube([p0 + q * s, p1 + q * s], [r, r * .9], col, sides, 1, 1, tuple(s), 30, 0) for q in (-1, 1)]
    return o + [tube([p0 + d * (over + (1 - 2 * over) * (i + .5) / n) - s * 1.12, p0 + d * (over + (1 - 2 * over) * (i + .5) / n) + s * 1.12], [r * .8] * 2, rung or col, 4, 1, 1, tuple(d), 30) for i in range(n)]
def dome(at, R_, m=None, col=IVO, rib=BRS, slit=34, n=16, wall=.42, wallc=PLUM, glow=WINS, open_=.95, ribs=6):
    """An observatory dome on its round wall; the slit looks along m's -z and is lit from inside. [(shape, material)...]"""
    at, m = Vector(at), m or Matrix.Identity(3); W = lambda y, r, a: at + m @ Vector((math.sin(a) * r, y, -math.cos(a) * r)); h = wall * R_; hs = math.radians(slit / 2); F, Fi = [], []; rows = 5
    A = [hs + (math.tau - 2 * hs) * i / n for i in range(n + 1)]; E = [math.radians(90 * open_ * j / rows) for j in range(rows + 1)]
    for i in range(n):
        for j in range(rows): F.append([W(h + math.sin(E[j]) * R_, math.cos(E[j]) * R_, A[i]), W(h + math.sin(E[j]) * R_, math.cos(E[j]) * R_, A[i + 1]), W(h + math.sin(E[j + 1]) * R_, math.cos(E[j + 1]) * R_, A[i + 1]), W(h + math.sin(E[j + 1]) * R_, math.cos(E[j + 1]) * R_, A[i])])
    o = [(surf(outward(F, tuple(at + m @ Vector((0, h, 0)))), col, 60), 'm'), (lathe([(R_ * 1.02, 0), (R_ * 1.02, h * .9), (R_ * 1.1, h * .9), (R_ * 1.1, h * 1.06), (R_ * .9, h * 1.06), (.02, h * 1.06)], lambda p, n_, y0=h * .88: (rib if (m.inverted() @ (Vector(p) - at)).y > y0 else wallc)(p, n_), n + 2, tuple(at), m, 35), 'm'), (ball(tuple(at + m @ Vector((0, h + R_, 0))), R_ * .13, rib, None, 1), 'm')]
    for s in (1, -1): o.append((tube([W(h + math.sin(e) * R_ * 1.02, math.cos(e) * R_ * 1.02, s * hs) for e in [math.radians(88 * j / 5) for j in range(6)]], [R_ * .05] * 6, rib, 4, 7, 1, tuple(m @ Vector((1, 0, 0)))), 'm'))
    P = [[W(h + math.sin(e) * R_ * .9, math.cos(e) * R_ * .9, s * hs * 1.1) for s in (-1, 1)] for e in [math.radians(82 * j / 4) for j in range(5)]]; o.append((surf(outward([[P[j][0], P[j][1], P[j + 1][1], P[j + 1][0]] for j in range(4)], tuple(at + m @ Vector((0, h, 0)))), glow, 60), 'g'))
    return o
def tripod(at, h, w, r=.18, col=WOD, a0=30): at = Vector(at); return [rod(at + Vector((math.sin(a) * w, 0, -math.cos(a) * w)), at + Vector((math.sin(a) * w * .12, h, -math.cos(a) * w * .12)), r, col, 5, r * 1.1) for a in [math.radians(a0 + 120 * i) for i in range(3)]] + [lathe([(w * .2, h - r), (w * .22, h + r), (.02, h + r)], BRS, 8, tuple(at))]
def lamp(at, k, glow=LMP, col=BRS, seg=6): # a storm lantern, its bottom at `at`
    at = Vector(at); W = lambda y: tuple(at + Vector((0, y * k, 0))); return [(lathe([(.02, 0), (.62 * k, 0), (.62 * k, .22 * k), (.42 * k, .3 * k), (.02, .3 * k)], col, seg, W(0), None, 30), 'm'), (lathe([(.4 * k, 0), (.52 * k, .4 * k), (.36 * k, .9 * k)], glow, seg, W(.3), None, 50), 'g'), (lathe([(.6 * k, 0), (.3 * k, .34 * k), (.14 * k, .5 * k), (.02, .52 * k)], col, seg, W(1.2), None, 30), 'm'), (ring(.3 * k, .06 * k, col, W(1.9), rot(90, 0, 0), 8, 3), 'm')]
def salt(at, k, n=4, seed=1, cols=None): # rock salt grows in cubes
    q = random.Random(seed); at = Vector(at); cols = cols or [_t('#7c78b4', '#dcd4f0'), _t('#5c8ca8', '#b8e4e4'), _t('#a07ca0', '#ecccd8')]; o = []
    for i in range(n): s = k * q.uniform(.5, 1.0) * (1.25 if i == 0 else .8); a = q.uniform(0, math.tau); d = 0 if i == 0 else k * q.uniform(.5, .95); o.append(box(tuple(at + Vector((math.cos(a) * d, s * .38, math.sin(a) * d))), (s, s, s), cols[(i + seed) % len(cols)], rot(q.uniform(-24, 24), q.uniform(0, 90), q.uniform(-24, 24)), 0, 1, 10))
    return o
def world(at, r, c, d, m=None, sub=2, seed=0): # a planet with land on it. Never a belt round the middle: a ball with a belt catches other people's monsters
    o = Vector(at); return ball(at, r, lambda p, n: mix(c(p, n), d(p, n), smooth(-.04, .14, noise.noise((Vector(p) - o) * (1.25 / r) + Vector((seed, seed * .7, 2.0))))), m, sub, 80)
