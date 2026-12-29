"""What everything in the Obsidian Temple is made of: volcanic glass broken into blades, beaten gold, mosaics of jade, feathers, wet stone under moss, fire in bowls. Use after `from kit import *`.
Every pattern is invented (steps, dots, arcs): no glyphs, no calendar, no sun with rays, no skulls, no hearts, no gods by name."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from crimson_kit import blade, cloth, skin
from eden_kit import armor, _grid, moss, fern, frond, vine, water, Green
from trench_kit import belly, skin_, ring_at, out_at, fang, plate_, veins, organs, flank
from maze_kit import hand, FIST, GRIP, frame, plume
from xeno_kit import flat, one, head_of
from sculpt import loft, along
BG, FLOOR = (.020, .075, .042), (.11, .17, .14)
row = lambda y, *p, back=1.6: [(x, y, z) for x, z in p] + [(0, y, back)] # half an outline at one height, from the middle in front round to the back
INK = '#070a10'
def obsidian(lo='#0a0e18', hi='#26343c', green='#4c9c88', violet='#4c3c90', k=1.0):
    """Volcanic glass: nearly black, but every facet that looks up catches the green moon and every one that looks to the right a violet edge."""
    lo, hi, g, v = rgb(lo), rgb(hi), rgb(green), rgb(violet)
    def f(p, n):
        c = mix(lo, hi, .5 + .5 * n[1]); a = -.42 * n[0] + .74 * n[1] - .52 * n[2]; b = .80 * n[0] + .28 * n[1] - .53 * n[2]
        c = mix(c, v, .75 * k * smooth(.66, 1.0, b)); return mix(c, g, .85 * k * smooth(.62, .98, a))
    return f
OBS, OBSD, OBSL = obsidian(), obsidian('#05070e', '#141c26', '#28584e', '#38285c'), obsidian('#141c28', '#40545c', '#7cc8b0', '#7460c0')
GEDGE = _t('#5c9484', '#c4ecd8')                                                                    # where glass is ground thin
GOLD, GOLDD, GOLDL = _t('#8c4c08', '#f4b838', .42), _t('#54300a', '#a86c1c', .42), _t('#b8720c', '#ffdc78', .40)
JADE, JADED, JADEL = _t('#0c5c48', '#2cb084'), _t('#083830', '#1c7458'), _t('#2c9474', '#8ce4b8')
TILES = (_t('#0c6450', '#30b48c', .3), _t('#0a5058', '#2498a0', .3), _t('#1c7c5c', '#58d0a0', .3), _t('#083c40', '#18706c', .3), _t('#48a484', '#a8ecc8', .3))
SHELL = _t('#a89c84', '#f4ecd4')
RUBY, TURQ, QUETZ, SUNF, AMETH = (_t('#7c1018', '#e8403c'), _t('#4c0a14', '#a42430')), (_t('#0c5880', '#30b4e0'), _t('#083850', '#1c7ca4')), (_t('#0c6c2c', '#48dc6c'), _t('#084420', '#249448')), (_t('#a86408', '#fcc83c'), _t('#703c08', '#c48820')), (_t('#481c8c', '#a468ec'), _t('#2c1058', '#6c3cb0')) # five colours of feather: (light half, dark half)
STONE, STONED, STONEL = _t('#3c4c4c', '#7c9488'), _t('#243234', '#4c6460'), _t('#5c7068', '#a4b8a4')
BRK, BRKD, BRKL = _t('#3c3228', '#8c7858'), _t('#241e1c', '#54463a'), _t('#5c4e3c', '#b49c74')
FIR, FIRL, FIRD = '#c44404', '#d87c0c', '#8c2404'                                                   # fire in bowls
JAF, JAFL, JAFD = '#0c9c5c', '#40d894', '#0a6c50'                                                   # jade light: eyes, water at night, fireflies
LEAF, LEAFL, LEAFD = _t('#1c5c2c', '#5cb048'), _t('#3c8430', '#a4d85c'), _t('#0c3c28', '#2c7848')
MOSS = Green('#1c4c1c', '#74a83c', (('#205420', '#7cb040'), ('#347020', '#9cc850'), ('#143c1c', '#4c8c34')), 1.4)

def two(a, sg, *T, mt='m'):
    """Right and left: into <sg>R and <sg>L where they exist, otherwise both into sg."""
    for s, q in flat(T, mt): a.add2(sg, s, q) if sg + 'R' in a.segs else (a.add(sg, s, q), a.add(sg, mirror(s), q))

# ---- glass
def flint(P, W, N, th=.3, n=6, seed=1, cols=(OBS, GEDGE), jag=.16, edge=.24, one_side=False):
    """A blade struck from volcanic glass along the points P: a ridge down its middle, flaked facets to both sides, a thin pale edge with notches. W = half widths, N = where its flat side looks. one_side = the back is blunt.
    Facets of black glass take one of three depths. 16 triangles a step."""
    P = catmull(P, n) if n else [Vector(p) for p in P]; k = len(P) - 1; q = random.Random(seed); N = Vector(N).normalized(); R_ = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, k)] - P[max(i - 1, 0)]).normalized(); s = t.cross(N).normalized(); nn = s.cross(t).normalized(); w = max(lerp_list(W, i / k), .01); h = min(th, w * .55); e = lambda: 1 + jag * (q.uniform(-.2, 1) if i % 2 else -q.uniform(.0, .9)) * (0 < i < k); a, b = w * (e() if not one_side else .45), w * e(); r = q.uniform(-.14, .14) * w
        R_.append((p - s * a, p - s * a * (1 - edge * 1.6), p + s * r, p + s * b * (1 - edge * 1.6), p + s * b, nn * h))
    F = [[], [], [], []]; body = cols[0]; cols = [body, cols[1], OBSL, OBSD] if body is OBS else [body, cols[1], body, body]
    for a, c in zip(R_, R_[1:]):
        for z in (1, -1):
            A, C = [a[0], a[1] + a[5] * .72 * z, a[2] + a[5] * z, a[3] + a[5] * .72 * z, a[4]], [c[0], c[1] + c[5] * .72 * z, c[2] + c[5] * z, c[3] + c[5] * .72 * z, c[4]]
            for j in range(4): e = 1 if j in (0, 3) and not (one_side and j == 0) else 0; F[1 if e else q.choice((0, 0, 2, 3))].append(facing([A[j], A[j + 1], C[j + 1], C[j]], a[5] * z))
    return [_shape(f, c) for f, c in zip(F, cols) if f]
def knapped(shape, col=OBS, hard=8):
    """Any finished shape, as if struck from glass: every facet flat."""
    shape.hard = hard; shape.color = col; return shape
def rainbow(at, d, L, cols=('#0a0c16', '#1c1444', '#6c2cb0', '#d83c90', '#f8a848'), stops=(0, .25, .55, .82, 1.0), k=.30):
    """The sheen inside rare obsidian: colours that follow each other from `at` along d over L, for blades that carry a whole evening in them."""
    at, d, C = Vector(at), Vector(d).normalized(), [rgb(c) for c in cols]
    def f(p, n):
        u = max(0, min(1, (Vector(p) - at).dot(d) / L + .06 * math.sin(p[0] * 1.3 + p[1] * .9))); i = max(j for j, s in enumerate(stops[:-1]) if u >= s); c = mix(C[i], C[i + 1], (u - stops[i]) / (stops[i + 1] - stops[i])); g = .82 + k * n[1] - .3 * n[2] * .5 + .2 * n[0]; return tuple(max(0, min(1, x * g)) for x in c)
    return f

def rosettes(shape, n, gap, r, col=FIR, seed=1, keep=None, lift=.10, arcs=3, w=.36):
    """The spots of a jaguar, open rings broken into arcs, lying on a finished shape; for 'g' the glass is hot inside."""
    q = random.Random(seed); bm = shape.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); T = BVHTree.FromBMesh(bm); F = []
    def on(p, n):
        h = T.find_nearest(B(p)); return Vector(R(h[0])) + n * lift if h[0] is not None else p
    for p, nr in scatter(shape, n, gap, seed, keep):
        a = nr.orthogonal().normalized(); b = nr.cross(a); k = r * q.uniform(.75, 1.2); t = q.uniform(0, math.tau)
        for i in range(arcs):
            t0 = t + i / arcs * math.tau; t1 = t0 + math.tau / arcs * q.uniform(.6, .8); P = lambda x, rr: on(p + (a * math.cos(x) + b * math.sin(x)) * rr * k, nr); m = (t0 + t1) / 2; F += [facing([P(x, 1 - w * .5), P(y, 1 - w * .5), P(y, 1 + w * .5), P(x, 1 + w * .5)], nr) for x, y in ((t0, m), (m, t1))]
    bm.free(); return _shape(F, col)

# ---- jade
def mosaic(rows, inside, nu, nv, cols=TILES, grout=JADED, gap=.09, lift=.07, seed=1, keep=None, pick=None):
    """Tiles over a patch through rows[i][j], their outside away from `inside`. keep(u, v) = is there a tile, pick(u, v, r) = number of its tone. Two triangles a tile and two behind it."""
    q = random.Random(seed); us, vs = [i / nu for i in range(nu + 1)], [j / nv for j in range(nv + 1)]; G = _grid([[Vector(p) for p in r] for r in rows], us, vs); I = Vector(inside); F = [[] for _ in cols]; D = []
    for i in range(nu):
        for j in range(nv):
            Q = [G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]]; c = sum(Q, Vector()) / 4; n = (Q[2] - Q[0]).cross(Q[3] - Q[1])
            if n.length < 1e-7: continue
            n.normalize(); n = n if n.dot(c - I) > 0 else -n; D.append(facing(Q, n)); u, v = (i + .5) / nu, (j + .5) / nv
            if keep and not keep(u, v): continue
            h = lift * q.uniform(.6, 1.5); r = q.random(); t = pick(u, v, r) if pick else int(r * len(cols)); F[t].append(facing([p + (c - p) * (gap + q.uniform(0, .05)) + n * h for p in Q], n))
    return [_shape(f, c) for f, c in zip(F, cols) if f] + [_shape(D, grout)]
def shingles(L, u0, u1, n, m, lo, hi, cols=TILES, k=1.03, seed=1, gap=.1, grout=JADED):
    """Mosaic round a Limb from u0 to u1, between the angles lo and hi."""
    return mosaic([[ring_at(L, u0 + (u1 - u0) * i / 6, math.radians(lo + (hi - lo) * j / 8), k) for j in range(9)] for i in range(7)], L.pos((u0 + u1) / 2), n, m, cols, grout, gap, .05, seed)
def eyeglow(C, m, w, h, col=FIR, colL=FIRL, pit=INK, flip=1):
    """A burning eye deep in its socket, looking along m's -z; its outer corner higher."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); O = lambda k: [(x * w * k * flip, y * h * k) for x, y in ((-1, -.3), (-.4, -.72), (.45, -.62), (1.05, .30), (.5, .62), (-.45, .36))]
    return [(plate(O(1.38), .3, pit, m, W(.02)), 'm'), (plate(O(1), .3, col, m, W(-.12)), 'g'), (plate(O(.5), .3, colL, m, W(-.2)), 'g')]

# ---- gold
def band(L, u, w=.05, k=1.1, col=GOLD, seg=12, lip=.06):
    """A gold cuff round a Limb at u, w of its length wide."""
    return loft([[ring_at(L, a, j / seg * math.tau, b) for j in range(seg)] for a, b in ((u - w / 2, k - .14), (u - w / 2, k), (u - w * .28, k + lip), (u + w * .28, k + lip), (u + w / 2, k), (u + w / 2, k - .14))], col, 25)
def studs(L, us, n, r, col=GOLDL, k=1.12, lo=0, hi=360): return _shape([f for u in us for i in range(n) for f in _stud(ring_at(L, u, math.radians(lo + (hi - lo) * i / n), k), out_at(L, u, math.radians(lo + (hi - lo) * i / n)), r)], col)
def _stud(p, n, r, seg=5): n = Vector(n).normalized(); a = n.orthogonal().normalized(); b = n.cross(a); O = [p + (a * math.cos(i / seg * math.tau) + b * math.sin(i / seg * math.tau)) * r for i in range(seg)]; return [facing([O[i], O[(i + 1) % seg], p + n * r * .7], n) for i in range(seg)]
def gem(at, d, r, col=JADEL, rim=GOLDL, seg=6):
    """A small jade in a gold setting, for places where many of them stand: 18 triangles."""
    at, d = Vector(at), Vector(d).normalized(); return [_shape(_stud(at, d, r, seg), rim), _shape(_stud(at + d * r * .34, d, r * .62, seg), col)]
def disc(at, d, r, cols=(GOLD, JADE, GOLDL), th=.3, seg=14):
    """An ear flare, a clasp, a shield's boss: a gold rim, a ring of jade, a gold knob."""
    m = turn_to(d); return [lathe([(.02, 0), (r, 0), (r, th), (r * .8, th * 1.3), (r * .74, th * .8), (.02, th * .8)], cols[0], seg, tuple(at), m, 30), lathe([(.02, th * .7), (r * .7, th * .9), (r * .4, th * 1.35), (.02, th * 1.35)], cols[1], seg, tuple(at), m, 30), lathe([(.02, th), (r * .32, th * 1.5), (.02, th * 2.4)], cols[2], 8, tuple(at), m, 40)]
def steps_(W, n, nr, col=GOLDL, lift=.06):
    """A row of little stairs for a border: W(x, y) = a place on the surface, x from 0 to n, y from 0 to 1."""
    F = []
    for i in range(n):
        for x0, x1, y1 in ((.08, .92, .30), (.24, .76, .62), (.40, .60, .94)): y0 = y1 - .32 if y1 > .4 else .02; F.append(facing([Vector(W(i + x, y)) + Vector(nr) * lift for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], nr))
    return _shape(F, col)

# ---- feathers
def fanned(P, D, L, W, F_, kinds, seed=1, bend=.1, rim=GOLDL, th=.05, tip=None, O=((.22, 0), (.74, .25), (1.0, .62), (.7, .88), (0, 1))):
    """Feathers in a fan: P(i), D(i) = root and way of feather i, L(i) = its length. kinds = pairs of tones taken in turn."""
    o = []; q = random.Random(seed)
    for i in range(len(P)): a, b = kinds[i % len(kinds)]; o += plume(P[i], D[i], L[i] * q.uniform(.95, 1.06), W, F_, (a, b, tip or b), th, bend, O, .16)
    return o
def tuft(at, d, k, kinds, n=5, spread=24, face=(0, 0, -1), seed=1, w=.34):
    """A small bunch of feathers that opens along d."""
    at, d, f = Vector(at), Vector(d).normalized(), Vector(face); P, D, L = [], [], []
    for i in range(n): a = (i - (n - 1) / 2) * spread; e = (Matrix.Rotation(math.radians(a), 3, f) @ d); P.append(at); D.append(e); L.append(k * (1 - .10 * abs(i - (n - 1) / 2)))
    return fanned(P, D, L, k * w, f, kinds, seed, O=((.3, 0), (.95, .45), (.8, .85), (0, 1)))

# ---- fire and light
def bowl(at, r, h=None, col=GOLD, dark=GOLDD, fire=True, seed=1, seg=10, m=None, leg=0.0, stone=STONED):
    """A bowl with a fire in it: [(shape, material)...]. leg = height of a stone foot under it."""
    at = Vector(at); h = h or r * .62; m = m or I3; o = []; b = at + UP * leg
    if leg: o.append((lathe([(.02, 0), (r * .8, 0), (r * .72, leg * .14), (r * .36, leg * .3), (r * .32, leg * .86), (r * .5, leg), (.02, leg)], stone, 6, tuple(at), m, 25), 'm'))
    o.append((lathe([(.02, 0), (r * .5, 0), (r * .96, h * .66), (r * 1.08, h), (r * .92, h), (r * .8, h * .74), (.02, h * .7)], col, seg, tuple(b), m, 30), 'm'))
    if fire: o.append((blaze(b + UP * h * .55, r * 1.9, r * .62, 7, (FIR, FIRL, FIRD), (0, 0, 0), seed), 'g'))
    return o
def flies(P, r=.16, col='#a4c428'): return _shape([f for p in P for f in outward_([[Vector(p) + Vector(v) * r for v in t] for t in ((((1, 0, 0), (0, 1, 0), (0, 0, 1))), ((0, 0, 1), (0, 1, 0), (-1, 0, 0)), ((-1, 0, 0), (0, 1, 0), (0, 0, -1)), ((0, 0, -1), (0, 1, 0), (1, 0, 0)), ((1, 0, 0), (0, -1, 0), (0, 0, 1)), ((0, 0, 1), (0, -1, 0), (-1, 0, 0)), ((-1, 0, 0), (0, -1, 0), (0, 0, -1)), ((0, 0, -1), (0, -1, 0), (1, 0, 0)))], p)], col)
def outward_(T, c): return [facing(t, sum(t, Vector()) / len(t) - Vector(c)) for t in T]

def cascade(P, w, cols, n=5, seed=1, wide=(1, 0, 0), bands=7, foam=True):
    """A sheet of falling water along P, seen from both sides: strands of two colours whose borders wander, and foam where it lands. w = widths on the way."""
    q = random.Random(seed); C = catmull(P, n); wd = Vector(wide).normalized(); fw = UP.cross(wd); fw = fw if fw.z <= 0 else -fw; B_ = [[-.5 + (i + (0 if i in (0, bands) else q.uniform(-.28, .28))) / bands for i in range(bands + 1)] for _ in range(n + 1)]; F = [[], []]; X = lambda i, j: C[i] + wd * B_[i][j] * lerp_list(w, i / n) + fw * (.05 * w[0] * (j % 2) + .02 * w[0])
    for i in range(n):
        for j in range(bands): f = [X(i, j), X(i, j + 1), X(i + 1, j + 1), X(i + 1, j)]; F[j % 2] += [facing(f, fw + UP * .3), facing([v - fw * .12 for v in f], -fw)]
    o = [_shape(f, c) for f, c in zip(F, cols)]; return o + ([rock(tuple(C[n] + wd * w[-1] * x), (w[-1] * .34, w[-1] * .22, w[-1] * .3), cols[1], seed + int(x * 9), 9) for x in (-.36, 0, .36)] if foam else [])

# ---- masonry
def tier(c, w, d, h, col=STONE, trim=STONEL, dark=STONED, slope=.86, lip=.16):
    """One storey of a step pyramid standing at c: a sloping foot, an upright panel in a frame above it. w, d = its width and depth, lip = share of the height that the cornice takes. 34 triangles."""
    c = Vector(c); hw, hd = w / 2, d / 2; y0, y1, y2, y3 = 0, h * .52, h * (1 - lip), h; s = slope; R4 = lambda a, b, y: [c + Vector((x * a, y, z * b)) for x, z in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    A = [R4(hw, hd, y0), R4(hw * s, hd * s, y1), R4(hw * s * .965, hd * s * .965, y1), R4(hw * s * .965, hd * s * .965, y2), R4(hw * s * 1.03, hd * s * 1.03, y2), R4(hw * s * 1.03, hd * s * 1.03, y3)]; F = [[], [], []]
    for i, (a, b) in enumerate(zip(A, A[1:])):
        for j in range(4): k = (j + 1) % 4; out_ = (a[j] + a[k]) / 2 - c; out_.y = 0; n = out_ if i in (0, 2, 4) else (UP if i == 1 else -UP); F[(0, 1, 2, 1, 1)[i]].append(facing([a[j], a[k], b[k], b[j]], n))
    F[1].append(facing(A[-1], UP)); return [_shape(f, q) for f, q in zip(F, (col, trim, dark))]

def stairs(y0, z0, y1, z1, w, n, col=STONEL, side=STONED, rail=GOLD, rw=.9, x=0.0, rh=.9):
    """A flight of steps that climbs from (y0, z0) to (y1, z1), looking along -z, with a rail on both sides."""
    F, G, K, dy, dz = [], [], [], (y1 - y0) / n, (z1 - z0) / n; V = Vector; h = w / 2
    for i in range(n): y, z = y0 + dy * i, z0 + dz * i; K.append(facing([V((x - h, y, z)), V((x + h, y, z)), V((x + h, y + dy * .62, z)), V((x - h, y + dy * .62, z))], (0, 0, -1))); F += [facing([V((x - h, y + dy * .62, z)), V((x + h, y + dy * .62, z)), V((x + h, y + dy, z)), V((x - h, y + dy, z))], (0, 0, -1)), facing([V((x - h, y + dy, z)), V((x + h, y + dy, z)), V((x + h, y + dy, z + dz)), V((x - h, y + dy, z + dz))], UP)]
    for q in (1, -1):
        a, b = x + q * h, x + q * (h + rw); P = [(y0 - .02, z0 - .6), (y0 + rh + dy * .4, z0 - .6), (y1 + rh + dy * .4, z1), (y1 - 1.4, z1 + .1)]
        for k in range(4): (ya, za), (yb, zb) = P[k], P[(k + 1) % 4]; m = V((0, (ya + yb) / 2, (za + zb) / 2)); c = V((0, (y0 + y1) / 2, (z0 + z1) / 2 + .1)); k < 3 and G.append(facing([V((a, ya, za)), V((b, ya, za)), V((b, yb, zb)), V((a, yb, zb))], (0, 0, -1) if k == 0 else (0, .6, -.6) if k == 1 else (0, 0, 1)))
        for e, d in ((a, -q), (b, q)): G.append(facing([V((e, y, z)) for y, z in P], (d, 0, 0)))
    return [_shape(F, col), _shape(K, side), _shape(G, rail)]
def pads(shape, n, gap, r, col, seed=1, keep=None, seg=5, h=.45, flat_=1.0):
    """The rough hide of an old reptile: low pointed plates spread over a finished shape."""
    q = random.Random(seed); F = []
    for p, nr in scatter(shape, n, gap, seed, keep):
        a = nr.orthogonal().normalized(); a = Matrix.Rotation(q.uniform(0, 6), 3, nr) @ a; b = nr.cross(a); k = (r(p) if callable(r) else r) * q.uniform(.75, 1.15); O = [p - nr * .12 * k + (a * math.cos(i / seg * math.tau) + b * math.sin(i / seg * math.tau) * flat_) * k for i in range(seg)]; F += [facing([O[i], O[(i + 1) % seg], p + nr * k * h], nr) for i in range(seg)]
    return _shape(F, col)

def paint(name, a, hh, views='fhqs', wide=1.0):
    from spire_kit import view as v; v(name, a, hh, views, wide, BG, FLOOR); return [str(ROOT / f'.tmp/look_{name}_{x}.png') for x in views]
def tried(out, sizes):
    """`-- try Name [views]` draws one large and quickly, and that is all then."""
    import subprocess
    if 'weigh' in sys.argv:
        from maze_kit import heaviest
        from collections import Counter
        for k in sys.argv[sys.argv.index('weigh') + 1:]:
            C = Counter()
            for n, sg, mt, _ in heaviest(out[k], 9999): C[sg] += n; C['all'] += n
            print(k, C.most_common(16), heaviest(out[k], 12))
        sys.exit()
    if 'try' in sys.argv:
        ar = sys.argv[sys.argv.index('try') + 1:]; v = next((x for x in ar if x not in out), 'fhqs')
        for k in [x for x in ar if x in out]: T = paint(k, out[k], sizes[k], v); subprocess.run(['magick', 'montage', *T, '-tile', '2x', '-geometry', '620x+3+3', '-quality', '88', str(ROOT / f'.tmp/try_{k}.jpg')])
        sys.exit()
MASKR = [row(9.4, (0, -3.4), (2.6, -3.3), (5.4, -2.2), (7.7, .8), back=1.8), row(6.4, (0, -4.6), (2.8, -4.9), (6.0, -3.5), (8.7, .5), back=1.8), row(4.9, (0, -4.9), (2.6, -6.3), (6.5, -4.7), (9.1, .3), back=1.8), row(3.9, (0, -4.5), (1.7, -3.3), (6.3, -2.5), (8.9, .5), back=1.8), row(.7, (0, -6.6), (1.7, -4.0), (6.1, -3.0), (8.8, .4), back=1.8), row(-.4, (0, -7.6), (2.3, -5.2), (6.1, -4.7), (8.6, .2), back=1.8), row(-2.9, (0, -8.4), (2.9, -5.6), (5.6, -4.6), (8.2, .2), back=1.8), row(-3.9, (0, -5.4), (2.6, -5.2), (5.4, -4.2), (7.8, .2), back=1.8), row(-4.9, (0, -6.3), (2.9, -5.5), (5.2, -4.0), (7.4, .2), back=1.8), row(-5.5, (0, -5.4), (2.8, -4.8), (5.0, -3.6), (7.2, .2), back=1.8),
         row(-7.4, (0, -5.0), (2.7, -4.4), (4.9, -3.3), (6.9, .2), back=1.8), row(-8.0, (0, -6.0), (2.7, -5.2), (4.8, -3.7), (6.7, .2), back=1.8), row(-9.0, (0, -5.2), (2.5, -4.7), (4.5, -3.4), (6.3, .3), back=1.8), row(-11.6, (0, -5.2), (2.0, -4.6), (3.6, -3.2), (5.0, .6), back=1.8), row(-12.6, (0, -3.6), (1.6, -3.2), (2.9, -2.0), (4.0, .8), back=1.8)]
def visage(at, m=None, k=1.0, eyes=None, crown=True, tiles=(2, 5), ears=True, gold=(GOLD, INK, GOLDL, GOLDD), seed=1, fine=True):
    """The face of a forgotten king, 18 k wide and 22 k high, looking along m's -z: gold, with a skin of jade. [(shape, material)...]"""
    o = [carved(MASKR, list(gold), lambda i, j: 1 if (i == 3 and j == 1) or i == 9 else 2 if i == 2 or (i in (4, 5) and j == 0) or i in (8, 10) else 3 if j >= 3 or i == 6 else 0, 24)]; two_ = lambda s: o.extend([s, mirror(s)]); H = lambda rs, js: [[MASKR[i][j] for j in js] for i in rs]
    if tiles:
        for q, (rs, js, a, b) in enumerate((((0, 1), (0, 1, 2, 3), 0, 1), ((5, 6, 7), (1, 2, 3), 0, 1), ((12, 13), (0, 1, 2, 3), 0, 1))): [two_(s) for s in mosaic(H(rs, js), (0, (6, -3, -10)[q], 8), tiles[0], tiles[1], seed=seed + q, lift=.14, gap=.07)]
    if not fine: two_(box((4.9, 5.4, -4.7), (7.6, 1.5, 1.6), OBS, rot(0, -22, 0) @ rot(0, 0, 9)))
    else: two_(armor([[(1.0, 5.9, -5.8), (4.2, 6.9, -5.9), (8.3, 7.6, -2.8)], [(1.0, 4.0, -5.9), (4.2, 4.4, -6.0), (8.8, 5.0, -2.4)]], (3, 5, 0), OBS, OBSL, .6, 1, 3, .4, None)); [two_(box((x, -6.4, -5.3 + .09 * x * x), (1.2, 1.8, .8), SHELL, rot(0, -9 * x, 0))) for x in (.72, 2.1, 3.5)]
    if ears: two_(lathe([(.02, 0), (3.1, 0), (3.1, .9), (2.3, 1.1), (2.1, .8), (.02, .8)], gold[0], 10 if fine else 6, (9.4, -1.0, -.2), turn_to((.55, 0, -1)), 25)); fine and two_(lathe([(.02, .7), (1.5, .9), (.02, 1.9)], JADEL, 7, (9.4, -1.0, -.2), turn_to((.55, 0, -1)), 25))
    if crown:
        for x, h in ((-6.2, 3.0), (-3.2, 5.0), (0, 7.4), (3.2, 5.0), (6.2, 3.0)): z = -2.7 + .075 * x * x; o += [box((x, 9.7 + h / 2, z), (3.1, h, 1.7), gold[0], rot(-6, -5 * x, 0)), box((x, 9.9 + h, z), (3.7, .9, 2.2), gold[2], rot(-6, -5 * x, 0))]
        o.append(armor([[(-8.6, 9.0, .4), (0, 9.8, -4.4), (8.6, 9.0, .4)], [(-8.8, 11.0, .4), (0, 11.8, -4.6), (8.8, 11.0, .4)]], (0, 9, 4), gold[0], gold[2], .5, 1, 6, .4, None))
    o = [(s, 'm') for s in o]
    if eyes: e = eyeglow((4.0, 2.2, -3.1), rot(0, -14, 0) @ rot(0, 0, 9), 2.1, 1.15, *eyes); o += e + [(mirror(s), q) for s, q in e]
    return [(moved(s, m, at, k), q) for s, q in o]
