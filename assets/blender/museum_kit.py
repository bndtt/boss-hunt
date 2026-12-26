"""What everything in the museum is made of after hours: five ways of painting, and gilded frames to keep them in. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa
from chart_kit import resize
from broth_kit import grid, facing
from world_kit import Limb, tree_of, Look, paint, stroke
from mathutils.geometry import tessellate_polygon
V3 = (0, 0, 1); I3 = Matrix.Identity(3)
GLD, GLDD, GLDL = _t('#84480c', '#f0b034', .46), _t('#4c2410', '#9c5c1c', .46), _t('#b06c14', '#ffd868', .4) # gilding: in the light, in the hollows, polished
VEL, VELD, WOD, WODD = _t('#5c0c28', '#c83c50'), _t('#34081c', '#7c1c38'), grain('#5c3018', '#b87840', 1.2), grain('#341c18', '#74482c', 1.2)
CANV, CANVD = _t('#a8906c', '#f4e2bc'), _t('#786450', '#c0a47c') # raw canvas, its back
INKB, PAPW = '#14101c', '#f6ead0'
flatc = lambda c: (lambda p, n, c=rgb(c): c)
def near(T, p): h = T.find_nearest(B(p)); return Vector(R(h[0])), Vector(R(h[1]))
def scatter(sh, r, gap=1.0, seed=1, most=1200, tries=14, keep=None):
    """Places on the skin of a shape that keep their distance: [(point, normal, radius)...]. r = a number or (from, to)."""
    q = random.Random(seed); bm = sh.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); F = list(bm.faces); A = [f.calc_area() for f in F]; lo, hi = (r, r) if isinstance(r, (int, float)) else r; G = {}; o = []; c = 2.0 * hi * gap
    for f in q.choices(F, A, k=int(sum(A) / (lo * hi) * tries / 3)):
        a, b = sorted((q.random(), q.random())); w = (a, b - a, 1 - b); p = sum((v.co * k for v, k in zip(f.verts, w)), Vector()); n = sum((v.normal * k for v, k in zip(f.verts, w)), Vector()); p, n = Vector(R(p)), Vector(R(n)).normalized(); rr = q.uniform(lo, hi)
        if keep and not keep(p, n): continue
        K = tuple(int(math.floor(x / c)) for x in p)
        if any((p - p2).length < (rr + r2) * gap for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) for p2, r2 in G.get((K[0] + i, K[1] + j, K[2] + k), ())): continue
        G.setdefault(K, []).append((p, rr)); o.append((p, n, rr))
        if len(o) >= most: break
    bm.free(); return o

# ---- 1. dots: nothing is mixed on the palette, the eye does it
SUN = ['#fff0b0', '#ffd43c', '#ffac24', '#ff8838', '#f4543c', '#ff7c98', '#c43c88', '#8048d4', '#3c5cdc', '#2494b8']
def by_light(p, n, q, off=0.0, cols=10): # light is yellow, shade is violet and blue, and every now and then the opposite
    k = .5 - .46 * n.y + .14 * n.z + q.gauss(0, .085) + off + (.32 if q.random() < .05 else 0); return max(0, min(cols - 1, int(k * cols)))
def dots(sh, r, cols=SUN, pick=by_light, seed=1, gap=.96, sides=7, lift=.04, h=.12, keep=None):
    T = tree_of(sh); q = random.Random(seed); F = {}
    for p, n, k in scatter(sh, r, gap, seed, keep=keep):
        a = n.cross(Vector((.3, 1, .2))).normalized(); b = n.cross(a); rim = [near(T, p + (a * math.cos(t) + b * math.sin(t)) * k)[0] + n * lift for t in [i / sides * math.tau for i in range(sides)]]; top = p + n * (lift + h)
        F.setdefault(pick(p, n, q), []).extend(facing([rim[i], rim[(i + 1) % sides], top], n) for i in range(sides))
    return [surf(f, flatc(cols[c]), 80) for c, f in F.items()]
def dot(p, r, c, sub=1): return ball(tuple(p), r, flatc(c), None, sub, 80)

# ---- 2. flat shapes, cut out with one long snip
def soft(P, n=4): # a closed line through these points, without corners
    k = len(P); V = [Vector((x, y, 0)) for x, y in P]; o = []
    for i in range(k):
        a, b, c, d = V[i - 1], V[i], V[(i + 1) % k], V[(i + 2) % k]
        for j in range(n): u = j / n; v = .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3); o.append((v.x, v.y))
    return o
def cut(loops, th, col, m=None, at=(0, 0, 0), side=None, bend=None):
    """A flat shape with straight sides, looking along m's -z. loops = outline, or [outline, hole, ...]. bend(x, y) = how far it leaves the plane."""
    if not isinstance(loops[0][0], (tuple, list)): loops = [loops]
    m = m or I3; at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z + (bend(x, y) if bend else 0))); P = [p for L in loops for p in L]; T = tessellate_polygon([[Vector((x, y, 0)) for x, y in L] for L in loops]); F, E = [], []; nz = m @ Vector((0, 0, 1))
    for t in T:
        for z in (-th / 2, th / 2): F.append(facing([W(*P[i], z) for i in t], nz * z))
    for L in loops:
        ar = sum(L[i - 1][0] * L[i][1] - L[i][0] * L[i - 1][1] for i in range(len(L))) * (1 if L is loops[0] else -1)
        for i in range(len(L)): (x0, y0), (x1, y1) = L[i - 1], L[i]; o = m @ Vector((y1 - y0, x0 - x1, 0)) * (1 if ar > 0 else -1); E.append(facing([W(x0, y0, -th / 2), W(x1, y1, -th / 2), W(x1, y1, th / 2), W(x0, y0, th / 2)], o))
    c = col if callable(col) else flatc(col); d = side if side else (lambda p, n: tuple(x * .72 for x in c(p, n))); return [_open(F, c), _open(E, d if callable(d) else flatc(d))]
def _open(faces, color, hard=30):
    bm = bmesh.new()
    for f in faces: bm.faces.new([bm.verts.new(B(q)) for q in f])
    bm.normal_update(); return Shape(bm, color, 180)
def petalc(L, w, at=.62, tip=.32, foot=.22, n=4): return soft([(-foot * w, 0), (foot * w, 0), (w * .8, L * (at - .22)), (w, L * at), (w * (.35 + tip), L * .93), (0, L), (-w * (.35 + tip), L * .93), (-w, L * at), (-w * .8, L * (at - .22))], n) # a petal, a tongue, a flame: one snip
def pebble(r, seed=0, n=3, sx=1.0, sy=1.0): q = random.Random(seed); return soft([(math.cos(t) * r * k * sx, math.sin(t) * r * k * sy) for t, k in [(i / 7 * math.tau, q.uniform(.82, 1.14)) for i in range(7)]], n)
def moonc(r, w, a=230, n=14): t = [math.radians(-a / 2 + a * i / n) for i in range(n + 1)]; return [(math.sin(x) * r, math.cos(x) * r) for x in t] + [(math.sin(x) * (r - w * math.cos(x / math.radians(a) * math.pi)), math.cos(x) * (r - w * math.cos(x / math.radians(a) * math.pi))) for x in t[-2:0:-1]] # a slice of melon, a boat, a smile

# ---- 3. planes: everything seen from all sides at once
def hull(P, cols, seed=0, grad=.5, bow=0):
    """The smallest solid round these points, each of its faces in a colour of its own that runs from dark to light. cols = [(dark, light)...]"""
    bm = bmesh.new(); [bm.verts.new(B(p)) for p in P]; r = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=[g for g in set(r['geom_interior'] + r['geom_unused']) if isinstance(g, bmesh.types.BMVert)], context='VERTS'); bmesh.ops.dissolve_limit(bm, angle_limit=.02, verts=bm.verts, edges=bm.edges)
    from kit import _outward; _outward(bm); c = sum((Vector(p) for p in P), Vector()) / len(P); s = max((Vector(p) - c).length for p in P); C = [(rgb(a), rgb(b)) for a, b in cols]
    def f(p, n): k = int(abs(math.sin(round(n[0] * 3) * 12.9 + round(n[1] * 3) * 78.2 + round(n[2] * 3) * 37.7 + seed) * 4375.5)) ; a, b = C[k % len(C)]; d = Vector((math.sin(k * 1.7), math.cos(k * 2.3), math.sin(k * .9 + 1))); return mix(a, b, .5 + grad * (Vector(p) - c).dot(d) / s + .22 * n[1])
    return Shape(bm, f, 3)
def blade(p0, p1, w, th, cols, up=V3, seed=0, tip=.12, k0=.5, at=.45): # a plane with a ridge: feathers, leaves, splinters
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; s = d.cross(Vector(up)).normalized(); n = s.cross(d).normalized(); q = p0 + d * at; return hull([p0 + s * w * k0, p0 - s * w * k0, q + s * w, q - s * w * .8, p1 + s * w * tip, p1 - s * w * tip, q + n * th, q - n * th], cols, seed)

# ---- 4. thick strokes that turn
def strokes(sh, flow, cols, pick, L=(2.2, 3.6), w=.3, h=.14, seg=5, gap=1.0, seed=1, lift=.02, keep=None, most=900, curl=0.0):
    """Paint laid on with a broad brush: ribbons with a ridge that follow flow(p, n) over the skin. pick(p, n, random) = number of the colour."""
    T = tree_of(sh); q = random.Random(seed); F = {}
    for p, n, _ in scatter(sh, w, gap, seed, most, keep=keep):
        ln = q.uniform(*L); rows = []; c = pick(p, n, q); t = Vector(flow(p, n)); t = (t - n * t.dot(n)); p = p - (t.normalized() * ln * .5 if t.length > 1e-6 else Vector()); p, n = near(T, p)
        for i in range(seg + 1):
            t = Vector(flow(p, n)); t = (t - n * t.dot(n)); t = t.normalized() if t.length > 1e-6 else Vector((0, 1, 0)); s = t.cross(n).normalized(); u = i / seg; k = w * (.45 + .55 * math.sin(math.pi * min(1, .25 + u * .7))) * (1 if i < seg else .35)
            rows.append((near(T, p - s * k)[0] + n * lift, p + n * (h * (.4 if i in (0, seg) else 1) + lift), near(T, p + s * k)[0] + n * lift, n)); p, n = near(T, p + t * ln / seg)
        for a, b in zip(rows, rows[1:]):
            for j in (0, 1): F.setdefault(c, []).append(facing([a[j], a[j + 1], b[j + 1], b[j]], a[3]))
    return [surf(f, cols[c], 70) for c, f in F.items()]
def swirl(at, r, turns, w, th, col, m=None, n=18, taper=.35, out=True, up=None): # one stroke, wound up
    at, m = Vector(at), m or I3; P = [at + m @ Vector((math.cos(t) * k, math.sin(t) * k, -th * .5 * (1 - u))) for u in [i / n for i in range(n + 1)] for t, k in [(u * turns * math.tau, r * (.1 + .9 * u))]]
    return tube([tuple(p) for p in P], [w * .5, w * .8, w, w, w * taper], col, 6, n, th / w, tuple(m @ Vector((0, 0, 1))), 70)

# ---- 5. a bold black line round everything
def ink(sh, w=.16, col=INKB):
    """The same shape a little larger and inside out: only its far side is drawn, and that is an outline from wherever you look."""
    bm = sh.bm.copy(); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bm.normal_update()
    for v, c in [(v, v.co + v.normal * w * min(1.6, v.calc_shell_factor())) for v in bm.verts]: v.co = c
    bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.normal_update(); return Shape(bm, flatc(col), 180)
def comic(a, sg, shapes, w=.16, mt='m'):
    for s in shapes if isinstance(shapes, (list, tuple)) else [shapes]: a.add(sg, s, mt); a.add(sg, ink(s, w))
def burst(n, r0, r1, seed=1, turn=0.0, sx=1.0, sy=1.0): q = random.Random(seed); return [(math.sin(t) * k * sx, math.cos(t) * k * sy) for i in range(n * 2) for t, k in [((i + turn) / n * math.pi, (r1 * q.uniform(.84, 1.12) if i % 2 == 0 else r0 * q.uniform(.92, 1.06)))]][::-1]
def raster(w, h, step, r, col, m=None, at=(0, 0, 0), size=lambda x, y: 1.0, keep=None, sides=6): # printed dots in rows, larger where it is darker
    m = m or I3; at = Vector(at); F = []; ny, nx = int(h / step), int(w / step)
    for j in range(-ny // 2, ny // 2 + 1):
        for i in range(-nx // 2, nx // 2 + 1):
            x, y = (i + .5 * (j % 2)) * step, j * step * .87; k = r * size(x / w * 2, y / h * 2)
            if k > .04 and (not keep or keep(x, y)): F.append(facing([at + m @ Vector((x + math.cos(t) * k, y + math.sin(t) * k, 0)) for t in [a / sides * math.tau for a in range(sides)]], m @ Vector((0, 0, -1))))
    return _open(F, col if callable(col) else flatc(col))

# ---- and the frames
def moulding(w, h, prof, at=(0, 0, 0), m=None):
    """A frame round an opening w x h that looks along m's -z. prof = [(outwards, towards you, colour of the strip that follows)...]"""
    m = m or I3; at = Vector(at); C = ((-1, -1), (1, -1), (1, 1), (-1, 1)); G = {}
    P = [[at + m @ Vector((x * (w / 2 + o), y * (h / 2 + o), -d)) for x, y in C] for o, d, *_ in prof]
    for i in range(len(prof) - 1):
        do, dd = prof[i + 1][0] - prof[i][0], prof[i + 1][1] - prof[i][1]
        for j, out in enumerate(((0, -1, 0), (1, 0, 0), (0, 1, 0), (-1, 0, 0))): G.setdefault(id(prof[i][2]), (prof[i][2], []))[1].append(facing([P[i][j], P[i][(j + 1) % 4], P[i + 1][(j + 1) % 4], P[i + 1][j]], m @ (Vector(out) * -dd + Vector((0, 0, -1)) * do)))
    return [surf(f, c, 30) for c, f in G.values()]
def profile(k, d=.9): return [(0, .15 * k * d, GLDL), (.1 * k, .5 * k * d, GLDD), (.3 * k, .5 * k * d, GLD), (.42 * k, .95 * k * d, GLDL), (.66 * k, 1.0 * k * d, GLD), (.78 * k, .7 * k * d, GLDD), (.9 * k, .72 * k * d, GLDL), (k, .5 * k * d, GLD), (k, 0, GLDD), (0, 0, GLDD), (0, .15 * k * d, GLDL)]
def acanthus(p, d, n, L, w, col=GLD, rise=.55, seg=6, back=False): # a carved leaf that lies along d and lifts its tip
    p, d, n = Vector(p), Vector(d).normalized(), Vector(n).normalized(); s = d.cross(n).normalized(); rows = []
    for i in range(seg + 1): u = i / seg; k = w * math.sin(math.pi * (.16 + .78 * u)) * (1.24 if i % 2 else .72); h = rise * w * (.35 + 1.1 * u * u); q = p + d * L * (u - .12 * u * u); rows.append([q - s * k + n * h * .45, q + n * (h + .2 * w), q + s * k + n * h * .45])
    F = [facing([a[j], a[j + 1], b[j + 1], b[j]], n) for a, b in zip(rows, rows[1:]) for j in (0, 1)] + ([facing([v - n * .05 for v in (a[0], a[2], b[2], b[0])], -n) for a, b in zip(rows, rows[1:])] if back else [])
    return surf(F, col, 50)
def shell(p, d, n, r, col=GLD, k=7, a=95, back=True): # a scallop for the corners, opening towards d
    p, d, n = Vector(p), Vector(d).normalized(), Vector(n).normalized(); s = d.cross(n).normalized(); F = []; W = lambda t, q, h: p + (d * math.cos(t) + s * math.sin(t)) * q + n * h
    for i in range(k): t0, t1 = [math.radians(-a + 2 * a * j / k) for j in (i, i + 1)]; tm = (t0 + t1) / 2; e = r * (.86 + .14 * math.cos(tm)); A = [W(t0, r * .16, .2 * r), W(t0, e * .9, .16 * r), W(tm, e, .34 * r), W(tm, r * .16, .3 * r), W(t1, e * .9, .16 * r), W(t1, r * .16, .2 * r)]; F += [facing([A[0], A[1], A[2], A[3]], n), facing([A[3], A[2], A[4], A[5]], n), facing([A[1], W(tm, e * .98, 0), A[2]], W(tm, 1, 0) - p), facing([A[2], W(tm, e * .98, 0), A[4]], W(tm, 1, 0) - p)] + ([facing([W(0, 0, -.04 * r), W(t0, e * .92, -.04 * r), W(tm, e, -.04 * r), W(t1, e * .92, -.04 * r)], -n)] if back else [])
    return surf(F, col, 24)
def gilded(w, h, k, at=(0, 0, 0), m=None, leaf=1.0, corners=True, top=True, prof=None):
    """A frame that costs more than its picture: [shapes]. k = width of the moulding."""
    m = m or I3; at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); o = moulding(w, h, prof or profile(k), at, m); N = m @ Vector((0, 0, -1))
    for (dx, dy), L, half in (((1, 0), w, h / 2), ((-1, 0), w, h / 2), ((0, 1), h, w / 2), ((0, -1), h, w / 2)): # along each side, from the middle outwards
        for sg in (1, -1):
            q = max(1, int(L / 2 / (k * 1.5 * leaf)))
            for i in range(q):
                a = (i + .15) / q * L / 2 * sg; c = half + k * .5; x, y = (a, c * dx) if dx else (c * dy, a); o.append(acanthus(W(x, y, -k * .82), m @ Vector((sg, 0, 0) if dx else (0, sg, 0)), N, L / 2 / q * 1.02, k * .34 * leaf, GLD if i % 2 else GLDL))
    if corners:
        for x in (-1, 1):
            for y in (-1, 1): o.append(shell(W(x * (w / 2 + k * .3), y * (h / 2 + k * .3), -k * .8), m @ Vector((x, y, 0)), N, k * 1.25, GLDL))
    if top:
        for y, r in ((1, 1.7), (-1, 1.2)): o.append(shell(W(0, y * (h / 2 + k * .35), -k * .85), m @ Vector((0, y, 0)), N, k * r, GLDL, 9, 100)); o.append(ball(tuple(W(0, y * (h / 2 + k * .4), -k * 1.2)), k * .32, GLDL, None, 1))
    return o
