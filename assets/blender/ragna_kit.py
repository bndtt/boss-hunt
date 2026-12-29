"""What everything in Ragnarok is made of: carved heads, pelts of single locks, chains, cold and hot fire, runes, shields, roots, snow on stone. Use after `from kit import *`.
All signs are invented and round, with nothing of the real runes in them: some of those are used as hate symbols, and Roblox takes games down for them."""
from kit import *
from rail_kit import _t, turn_to, rod, adds
from origami_kit import _shape, outward
from chart_kit import resize
from broth_kit import grid, facing
from world_kit import Limb
V3 = (0, 0, 1); I3 = Matrix.Identity(3); UP = Vector((0, 1, 0))
IRON, IROND, IRONL, STEEL = _t('#2c3448', '#74849c'), _t('#1c2234', '#4a566c'), _t('#465268', '#a4b4c8'), _t('#5c6c84', '#dce8f4')
GOLD, GOLDD, BONE, BONED = _t('#8c5008', '#f8bc48'), _t('#5c3408', '#b87c24'), _t('#8c8474', '#ece2cc'), _t('#5c5650', '#a89c88')
ROCK, ROCKD, ROCKL, SNOW = _t('#2c3c4c', '#5c7484'), _t('#1c2838', '#40566a'), _t('#40566a', '#88a4b4'), _t('#8ca8b8', '#e0eef4')
WOOD, WOODD, WOODL = _t('#4c3430', '#94705c'), _t('#30242a', '#64483f'), _t('#74523e', '#c09a74')
BARK, BARKD, BARKL = _t('#34303c', '#74686c'), _t('#221f2c', '#4a4450'), _t('#54484c', '#a08c80')
INK = '#0c1018'
HEL, HELL, HELD = '#0c9c88', '#2cc4ac', '#0a6c6c'          # cold fire: middle, core, tips
EMB, EMBL, EMBD = '#d84c08', '#f09018', '#a02c08'          # hot fire
FROST = '#4cb8d8'
def P3(lo, hi, tip=None, k=.44):
    """A tone for pelts: dark at the root, light at the tip, brighter where it looks up."""
    lo, hi = rgb(lo), rgb(hi); tip = rgb(tip) if tip else hi
    return lambda p, n, u: mix(mix(lo, hi, .42 + k * n[1] - .12 * n[2]), tip, smooth(.3, 1.0, u) * (.7 + .3 * n[1]))
def GL(a, b): a, b = rgb(a), rgb(b); return lambda p, n, u: mix(a, b, u)

# ---- heads and other things cut with a knife
def carved(rows, cols, pick=None, hard=30, caps=(0, 0)):
    """A symmetric form from half outlines, each from the middle on top to the middle below: rows[i] = [(x, y, z)...], x >= 0. cols = tones, pick(i, j) = number of
    the tone between rows i and i + 1 and points j and j + 1."""
    bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); kl = bm.verts.layers.float.new('k'); G = []; m = len(rows[0]); pick = pick or (lambda i, j: 0)
    for r in rows: G.append([bm.verts.new(B(p)) for p in r] + [bm.verts.new(B((-p[0], p[1], p[2]))) for p in r[-2:0:-1]])
    N = len(G[0]); half = lambda j: j if j < m - 1 else N - 1 - j
    for i, (a, b) in enumerate(zip(G, G[1:])):
        for j in range(N):
            f = [a[j], a[(j + 1) % N], b[(j + 1) % N], b[j]]
            bm.faces.new(f)[fl] = pick(i, half(j))
    for g, c in ((G[0], caps[0]), (G[-1], caps[1])):
        if c is not None: bm.faces.new(g)[fl] = c
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5); _out(bm)
    T = [c if callable(c) else (lambda p, n, k, c=rgb(c): c) for c in cols]; T = [(lambda p, n, k, f=f: f(p, n)) if f.__code__.co_argcount - len(f.__defaults__ or ()) == 2 else f for f in T]
    s = Shape(bm, lambda p, n: T[0](p, n, .5), hard); s.pal = T; return s
def _out(bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)

def moved(sh, m=None, at=(0, 0, 0), k=1.0, pivot=(0, 0, 0)):
    """The same shape turned by m round pivot, k times as large, then moved."""
    m, at, pv = m or I3, Vector(at), Vector(pivot); inv = m.inverted(); bm = sh.bm.copy(); back = lambda p: tuple(inv @ (Vector(p) - at - pv) / k + pv)
    for v in bm.verts: v.co = B(at + pv + m @ ((Vector(R(v.co)) - pv) * k))
    if k < 0 or m.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update(); o = Shape(bm, lambda p, n, f=sh.color: f(back(p), tuple(inv @ Vector(n))), sh.hard); o.pal = [(lambda p, n, u, f=f: f(back(p), n, u)) for f in sh.pal] if sh.pal else None; return o

# a wolf's head without its lower jaw, and the jaw: nose at -z, about 7 wide and 10 long
WOLFH = [[(0, .85, -7.7), (.5, .8, -7.6), (.8, .3, -7.6), (.62, -.15, -7.45), (.4, -.35, -7.3), (0, -.3, -7.3)], [(0, 1.3, -6.9), (.72, 1.2, -6.8), (1.12, .5, -6.8), (1.16, -.15, -6.6), (.95, -.55, -6.5), (0, -.3, -6.5)], [(0, 1.35, -5.2), (.7, 1.28, -5.1), (1.2, .62, -5.1), (1.45, -.1, -5.0), (1.3, -.6, -4.9), (0, -.35, -4.9)],
      [(0, 1.6, -3.6), (.82, 1.52, -3.5), (1.45, .8, -3.5), (2.0, 0, -3.4), (1.8, -.72, -3.3), (0, -.4, -3.3)], [(0, 2.45, -2.2), (1.1, 2.45, -2.1), (1.85, 1.3, -2.1), (2.8, .2, -1.9), (2.45, -.85, -1.7), (0, -.4, -1.8)], [(0, 3.2, -.8), (1.6, 3.1, -.7), (2.7, 2.0, -.6), (3.5, .4, -.4), (2.8, -1.0, -.2), (0, -.6, -.4)],
      [(0, 3.4, .9), (1.8, 3.1, .9), (3.0, 1.9, .9), (3.5, .2, 1.0), (2.7, -1.2, 1.0), (0, -1.0, .8)], [(0, 2.8, 2.6), (1.5, 2.5, 2.6), (2.4, 1.4, 2.6), (2.6, 0, 2.6), (2.0, -1.2, 2.6), (0, -1.2, 2.6)]]
WOLFJ = [[(0, -.55, -6.9), (.42, -.5, -6.8), (.55, -.85, -6.7), (.3, -1.15, -6.5), (0, -1.2, -6.4)], [(0, -.75, -5.8), (.92, -.55, -5.7), (1.05, -1.1, -5.6), (.6, -1.6, -5.4), (0, -1.7, -5.3)], [(0, -.8, -3.6), (1.35, -.55, -3.5), (1.55, -1.2, -3.4), (.9, -1.9, -3.2), (0, -2.0, -3.1)], [(0, -.7, -.8), (2.3, -.4, -.6), (2.5, -1.3, -.5), (1.4, -2.2, -.4), (0, -2.3, -.4)]]

# ---- pelts
def locks(L, cols, hard=60, under=True):
    """Tufts of fur, spikes, feathers of flame. L = [(root, way, normal, length, width, bend, number of the tone[, thick])...]; nine triangles each. bend lifts (+) or lowers (-) the tip."""
    bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); kl = bm.verts.layers.float.new('k')
    for q in L:
        p, d, n, ln, w, be, c = q[:7]; th = q[7] if len(q) > 7 else .42; p, d, n = Vector(p), Vector(d).normalized(), Vector(n); n = n - d * n.dot(d); n = n.normalized() if n.length > 1e-4 else d.orthogonal().normalized(); s = d.cross(n)
        ring_ = []
        for u, k in ((0, .72), (.42, 1.0)):
            o = p + d * ln * u + n * be * ln * u * u; row = [bm.verts.new(B(o - s * w * k / 2)), bm.verts.new(B(o + n * w * k * th)), bm.verts.new(B(o + s * w * k / 2))]
            for v in row: v[kl] = u
            ring_.append(row)
        tip = bm.verts.new(B(p + d * ln + n * be * ln)); tip[kl] = 1; a, b = ring_
        for i in range(3 if under else 2): j = (i + 1) % 3; bm.faces.new((a[i], a[j], b[j], b[i]))[fl] = c; bm.faces.new((b[i], b[j], tip))[fl] = c
    bm.normal_update(); f = bm.faces[:] if not hasattr(bm.faces, 'ensure_lookup_table') else (bm.faces.ensure_lookup_table() or bm.faces)
    if len(f) and L:
        # the ridge looks along n: the first face must too
        n0 = Vector(L[0][2]); fa = f[0]
        if fa.normal.dot(B(n0)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    s = Shape(bm, lambda p, n: cols[0](p, n, .5), hard); s.pal = cols; return s
def scatter(shapes, n, gap, seed=1, keep=None):
    """n places spread over the skins of finished shapes, at least gap apart: [(point, normal)...]."""
    rnd = random.Random(seed); T = []
    for sh in shapes if isinstance(shapes, (list, tuple)) else [shapes]:
        bm = sh.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update()
        for f in bm.faces: T.append(([Vector(R(v.co)) for v in f.verts], Vector(R(f.normal)), f.calc_area()))
        bm.free()
    W = [t[2] for t in T]; out = []; cell = {}; key = lambda p: (int(p.x // gap), int(p.y // gap), int(p.z // gap))
    for t in rnd.choices(T, W, k=n * 14):
        a, b = rnd.random(), rnd.random()
        if a + b > 1: a, b = 1 - a, 1 - b
        p = t[0][0] + (t[0][1] - t[0][0]) * a + (t[0][2] - t[0][0]) * b
        if keep and not keep(p, t[1]): continue
        x, y, z = key(p)
        if any((p - q).length < gap for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) for q in cell.get((x + i, y + j, z + k), ())): continue
        cell.setdefault((x, y, z), []).append(p); out.append((p, t[1]))
        if len(out) >= n: break
    return out
def pelt(shapes, n, gap, way, size, tones, cols, seed=1, keep=None, lift=.32, bend=-.06, wide=.55, th=.4, under=True):
    """Fur over finished shapes. way(p) = where it lies, size(p) = length, tones(p, r) = number of the tone (r = a random number 0..1)."""
    rnd = random.Random(seed); L = []
    for p, nr in scatter(shapes, n, gap, seed, keep):
        d = Vector(way(p)); d = d - nr * d.dot(nr)
        if d.length < 1e-3: d = nr.orthogonal()
        d = (d.normalized() + nr * lift + Vector((rnd.gauss(0, .1), rnd.gauss(0, .1), rnd.gauss(0, .1)))).normalized(); ln = size(p) * rnd.uniform(.8, 1.2); L.append((p - nr * ln * .06, d, nr, ln, ln * wide * rnd.uniform(.85, 1.15), bend, tones(p, rnd.random()), th))
    return locks(L, cols, 60, under)

def scales(L, u0, u1, rows, per, size, tone, cols, lo=-20, hi=200, lift=.2, seed=1, wide=.95, th=.24, under=False):
    """Rows of pointed scales over a Limb, like tiles, their points towards its end. lo..hi = degrees round it, tone(i, j) = number of the tone."""
    rnd = random.Random(seed); A = []
    for i in range(rows):
        u = u0 + (u1 - u0) * i / max(1, rows - 1); t, sd, o = L.frame(u); p, r = L.pos(u), L.r(u); k = size * (r / L.r(u0)) ** .7
        for j in range(per): a = math.radians(lo + (hi - lo) * (j + .5 + (.5 if i % 2 else 0) - .25) / per); n = sd * math.cos(a) + o * math.sin(a) * L.flat; A.append((p + n * r * .95 - t * k * .3, t + n.normalized() * lift, n, k * rnd.uniform(.92, 1.08) * 1.5, k * wide, -.05, tone(i, j), th))
    return locks(A, cols, 40, under)
def gnarl(P, R_, col=BARK, seg=8, n=14, star=.13, twist=2.2, up=(.1, 0, 1)): return tube(P, R_, col, seg, n, 1, up, 28, twist, star)
def cracks(P, R_, n, seed=1, col=EMB, w=.16, up=(.1, 0, 1), arc=(0, 360)):
    """Places where the fire inside a root shows: jagged slits along it, for 'g'."""
    L = Limb(P, R_, up); rnd = random.Random(seed); F = []
    for i in range(n):
        u, a = rnd.uniform(.06, .9), math.radians(rnd.uniform(*arc)); ln = rnd.uniform(.1, .2); Q = []
        for k in range(4): v = u + ln * k / 3; b = a + (.1 if k % 2 else -.06); t, sd, o = L.frame(v); r = L.r(v); nr = sd * math.cos(b) + o * math.sin(b); Q.append((L.pos(v) + nr * r * 1.1, nr, t.cross(nr) * r * w * (0.05, 1, .8, .05)[k]))
        for q0, q1 in zip(Q, Q[1:]): F.append(facing([q0[0] - q0[2], q0[0] + q0[2], q1[0] + q1[2], q1[0] - q1[2]], q0[1]))
    return _shape(F, col)

# ---- fire that is drawn, not lit
def blaze(at, h, r, n=7, cols=(EMB, EMBL, EMBD), lean=(0, 0, 0), seed=1, m=None):
    """Tongues round a point, the tall ones in the middle; for material 'g'. cols = middle, core, tips."""
    rnd = random.Random(seed); at, le, m = Vector(at), Vector(lean), m or I3; L = []
    for i in range(n):
        a = i / n * math.tau + rnd.uniform(-.3, .3); inn = i % 2; q = r * (.35 if inn else .8); d = Vector((math.cos(a) * .32, 1, math.sin(a) * .32)) + le / max(h, .01); L.append((at + m @ Vector((math.cos(a) * q, 0, math.sin(a) * q)), m @ d, m @ Vector((math.cos(a), 0, math.sin(a))), h * (rnd.uniform(.8, 1.05) if inn else rnd.uniform(.45, .7)), r * (.95 if inn else .8), rnd.uniform(-.16, .05), inn, .5))
    return locks(L, [GL(cols[0], cols[2]), GL(cols[1], cols[0])], 70)

# ---- signs: an alphabet nobody has ever written in, all of it round
def _arc(x, y, r, a0, a1, n=6, sy=1.0): return [(x + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, y + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r * sy) for i in range(n + 1)]
def _wave(y, n=8): return [(-.62 + 1.24 * i / n, y + .2 * math.sin(i / n * math.tau)) for i in range(n + 1)]
_DOT = lambda x, y, r=.09: _arc(x, y, r, 0, 360, 4)
GLYPHS = [[_arc(0, .05, .62, -60, 240, 9), _DOT(0, -.85)], [_arc(1.15, .1, 1.7, 152, 205, 3), _arc(1.6, .05, 1.7, 148, 212, 4), _arc(2.05, 0, 1.7, 152, 205, 3)], [_wave(.62), _wave(.05), _wave(-.52)], [_arc(0, 0, .85, 215, 325, 5), _arc(0, -.55, .85, 35, 145, 5), _DOT(0, -.27, .1), _DOT(0, .75)],
    [_arc(-.55, 0, 1.0, -52, 52, 6), _arc(.55, 0, 1.0, 128, 232, 6), _DOT(0, 0, .13)], [_arc(0, -.55, .62, 0, 180, 7), _arc(0, -.55, 1.12, 20, 160, 7), _DOT(0, -.5)], [_arc(0, .5, .4, 0, 360, 7), _arc(0, -.35, .55, 200, 340, 5), _DOT(0, -.55)], [_arc(0, .15, .7, 180, 360, 7), _DOT(-.42, .6), _DOT(0, .75), _DOT(.42, .6)]]
def rune(i, W, k, w=.14, lift=.05, col=HEL, nr=(0, 0, -1)):
    """One sign for 'g'. W(x, y) = its place on whatever carries it, k = half its height, w = width of a stroke in heights, nr = where the surface looks (or f(point))."""
    F = []
    for line in GLYPHS[i % len(GLYPHS)]:
        P = [Vector(W(x * k, y * k)) for x, y in line]
        for a, b in zip(P, P[1:]):
            n = Vector(nr(a) if callable(nr) else nr).normalized(); d = (b - a).normalized(); s = d.cross(n).normalized() * w * k; e = d * w * k * .3; F.append(facing([a - e - s + n * lift, b + e - s + n * lift, b + e + s + n * lift, a - e + s + n * lift], n))
    return _shape(F, col)

# ---- iron
def link(at, m, L, W_, r, col=IRON, n=16, rs=6, flat=1.0, part=(0.0, 1.0)):
    """A chain's link: L long along m's y, W_ wide along x, r thick. part cuts it open."""
    at = Vector(at); a_, b_ = W_ / 2 - r, L / 2 - W_ / 2; P = []
    for i in range(n):
        t = i / n * math.tau; P.append(Vector((math.cos(t) * a_, math.sin(t) * a_ + (b_ if math.sin(t) > 1e-6 else -b_ if math.sin(t) < -1e-6 else 0), 0)))
    P.insert(0, P[0] + Vector((0, -b_, 0))); P[1] = P[1] + Vector((0, b_, 0)); h = n // 2 + 1; P.insert(h, P[h] + Vector((0, b_, 0))); P[h + 1] = P[h + 1] + Vector((0, -b_, 0)); N = len(P); whole = part == (0.0, 1.0); a, b = int(part[0] * N), int(part[1] * N); ids = list(range(N)) if whole else list(range(a, b))
    bm = bmesh.new(); G = []
    for i in ids:
        t = (P[(i + 1) % N] - P[i - 1]).normalized(); s = Vector((t.y, -t.x, 0)); G.append([bm.verts.new(B(at + m @ (P[i] + s * math.cos(q) * r + Vector((0, 0, math.sin(q) * r * flat))))) for q in [(j + .5) / rs * math.tau for j in range(rs)]])
    for a, b in zip(G, G[1:] + (G[:1] if whole else [])):
        for j in range(rs): bm.faces.new((a[j], a[(j + 1) % rs], b[(j + 1) % rs], b[j]))
    if not whole: bm.faces.new(G[0]); bm.faces.new(G[-1])
    bm.normal_update(); _out(bm); return Shape(bm, col, 50)
def chain_(P, L, W_, r, col=IRON, n=12, rs=5, spin=0):
    """Links along a line of points, each a quarter turn from the one before."""
    P = [Vector(p) for p in P]; D = [0]
    for a, b in zip(P, P[1:]): D.append(D[-1] + (b - a).length)
    def at(s):
        s = max(0, min(D[-1], s)); i = max(k for k in range(len(D)) if D[k] <= s + 1e-9); i = min(i, len(P) - 2); return P[i].lerp(P[i + 1], (s - D[i]) / max(1e-9, D[i + 1] - D[i]))
    st = L - 2 * r - r * .5; c = max(1, int(D[-1] / st)); o = []
    for i in range(c):
        a, b = at((i + .0) * D[-1] / c), at((i + 1.0) * D[-1] / c); d = (b - a).normalized(); s = d.cross(Vector((.1, .2, 1))).normalized(); s = Matrix.Rotation(math.radians(90 * (i % 2) + spin), 3, d) @ s; o.append(link((a + b) / 2, Matrix((s, d, s.cross(d))).transposed(), L, W_, r, col, n, rs))
    return o
def spike(p, d, L, r, col=IRONL, seg=5, base=0.0): p, d = Vector(p), Vector(d).normalized(); return lathe([(.02, -base), (r, -base), (r * .92, L * .12), (.02, L)], col, seg, tuple(p), turn_to(d), 25)
def claw(p, d, L, r, col, drop=.5, seg=5): p, d = Vector(p), Vector(d).normalized(); return tube([p - d * L * .1, p + d * L * .5 + UP * L * .08, p + d * L - UP * L * drop], [r, r * .8, .02], col, seg, 4, 1, (1, 0, .01), 40)

def lames(c, r, a, b, n=3, cols=(IRON, IRONL), rim=GOLD, k=1.08, m=None, seg=7, lip=.14):
    """Plates that overlap downwards on the right side of an ellipsoid (centre c, radii r): a = (from, to) in degrees round y, 0 = to the right, 90 = forward; b = from top to bottom in degrees above the middle."""
    c, m = Vector(c), m or I3; P = lambda A, B_, q: c + m @ Vector((math.cos(A) * math.cos(B_) * r[0] * q, math.sin(B_) * r[1] * q, -math.sin(A) * math.cos(B_) * r[2] * q)); rad = math.radians; o = []; F = [[] for _ in cols]
    for i in range(n):
        b0, b1 = rad(b[0] + (b[1] - b[0]) * i / n), rad(b[0] + (b[1] - b[0]) * (i + 1.18) / n)
        for j in range(seg):
            a0, a1 = [rad(a[0] + (a[1] - a[0]) * (j + q) / seg) for q in (0, 1)]; k1 = k + lip; mid = P((a0 + a1) / 2, (b0 + b1) / 2, 1) - c
            F[i % len(cols)] += [facing([P(a0, b0, k), P(a1, b0, k), P(a1, b1, k1), P(a0, b1, k1)], mid), facing([P(a0, b1, k1), P(a1, b1, k1), P(a1, b1, k - .06), P(a0, b1, k - .06)], P(a0, b1, 1) - P(a0, b0, 1))]
    o += [_shape(f, c_) for f, c_ in zip(F, cols) if f]
    if rim: b1 = rad(b[0] + (b[1] - b[0]) * (n + .18) / n); w = max(r) * .035; o.append(tube([P(rad(a[0] + (a[1] - a[0]) * j / 5), b1, k + lip) for j in range(6)], [w] * 3, rim, 5, seg)); o += [tube([P(rad(x), rad(b[0] + (b[1] - b[0]) * j / 3 * (n + .18) / n), k + lip * (j / 3 * .8 + .3)) for j in range(4)], [w] * 3, rim, 5, 5) for x in a]
    return o
def tread(at, m, r, cols, planks=9, bite=None, th=.3, rim=IRON, boss=IRONL, seed=1, n=20, band=None):
    """A round shield, looking along m's -z. bite = (from, to) in degrees: that part is broken off, its edge splinters. band = colour of a painted ring."""
    at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); rnd = random.Random(seed); F = [[] for _ in cols]; out_ = []; inb = lambda a: bite and bite[0] <= math.degrees(a) % 360 <= bite[1]
    for i in range(planks):
        x0, x1 = -r + 2 * r * i / planks, -r + 2 * r * (i + 1) / planks; g = r * .012; x0 += g; x1 -= g; hi = lambda x, s: s * math.sqrt(max(0, r * r - x * x)) * .985
        t0, t1, b0, b1 = hi(x0, 1), hi(x1, 1), hi(x0, -1), hi(x1, -1); xm = (x0 + x1) / 2
        if inb(math.atan2((t0 + t1) / 2, xm)): t0, t1 = rnd.uniform(.05, .5) * r, rnd.uniform(.05, .5) * r
        if inb(math.atan2((b0 + b1) / 2, xm)): b0, b1 = -rnd.uniform(.05, .5) * r, -rnd.uniform(.05, .5) * r
        c = F[i % len(cols)]; Q = [(x0, b0), (x1, b1), (x1, t1), (x0, t0)]
        c.append(facing([W(x, y, -th / 2) for x, y in Q], m @ Vector((0, 0, -1)))); c.append(facing([W(x, y, th / 2) for x, y in Q], m @ Vector((0, 0, 1))))
        for (a, b), d in zip(((Q[2], Q[3]), (Q[0], Q[1])), (1, -1)): c.append(facing([W(*a, -th / 2), W(*b, -th / 2), W(*b, th / 2), W(*a, th / 2)], m @ Vector((0, d, 0))))
    out_ += [_shape(f, c) for f, c in zip(F, cols) if f]; k = r * .07; G = []
    for i in range(n):
        a, b = i / n * math.tau, (i + 1) / n * math.tau
        if inb((a + b) / 2): continue
        c = lambda t, q, z: W(math.cos(t) * q, math.sin(t) * q, z); z = th / 2 + k * .5
        G += [facing([c(a, r - k, -z), c(b, r - k, -z), c(b, r + k * .6, -z), c(a, r + k * .6, -z)], m @ Vector((0, 0, -1))), facing([c(a, r - k, z), c(b, r - k, z), c(b, r + k * .6, z), c(a, r + k * .6, z)], m @ Vector((0, 0, 1))), facing([c(a, r + k * .6, -z), c(b, r + k * .6, -z), c(b, r + k * .6, z), c(a, r + k * .6, z)], m @ Vector((math.cos(a), math.sin(a), 0)))]
    out_.append(_shape(G, rim)); out_.append(lathe([(.02, r * .16), (r * .13, r * .12), (r * .2, r * .02), (r * .26, 0), (r * .26, -th)], boss, 10, tuple(W(0, 0, -th / 2)), m @ rot(-90, 0, 0), 40))
    if band:
        G = []
        for i in range(n):
            a, b = i / n * math.tau, (i + 1) / n * math.tau
            if inb((a + b) / 2): continue
            G.append(facing([W(math.cos(t) * q, math.sin(t) * q, -th / 2 - .04 * r) for t, q in ((a, r * .5), (b, r * .5), (b, r * .64), (a, r * .64))], m @ Vector((0, 0, -1))))
        out_.append(_shape(G, band))
    return out_

def view(name, a, hh, views='fsqb', bg=(.012, .055, .065), out_=None, wide=1.0):
    """Four large pictures in the light of the region: f = as a player stands before it, s = from the side, q = at an angle, b = from behind, h = its head."""
    a.bake() if not getattr(a, 'meshes', None) else None; V = np.concatenate([m['V'] for m in a.meshes]); print(name, a.tris(), 'tris', len(a.meshes), 'meshes; low', V.min(0).round(1), 'high', V.max(0).round(1)); T = []
    for v in views:
        fresh(); a.to_scene(); w = hh * wide
        cam, at, le = dict(f=((w * .1, 5.5, -w * 1.75 - 6), (0, hh * .5, 0), 40), s=((w * 2.0, hh * .55, -w * .1), (0, hh * .48, 0), 46), q=((w * 1.2, hh * .62, -w * 1.5), (0, hh * .47, 0), 46), b=((-w * 1.1, hh * .8, w * 1.6), (0, hh * .45, 0), 46), h=((w * .12, 7, -w * 1.5 - 6), (0, hh * .62, -w * .2), 82))[v]
        p = ROOT / f'.tmp/look_{name}_{v}.png'; render(p, cam, at, lens=le, size=(900, 900), bg=bg); T.append(str(p))
    return T
