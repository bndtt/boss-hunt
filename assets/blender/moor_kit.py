"""What everything on Thistledown Moor is made of: stitches, cables, tartan, loose threads, pompoms, needles. Use after `from kit import *`.
Wool colours are pairs (dark, light); t_(PAIR) turns one into a colour for the ordinary shapes."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa
from world_kit import Limb
V3 = (0, 0, 1)
HEATH, HEATHD, HEATHL = ('#5a2874', '#c084d8'), ('#34184c', '#7a4c9c'), ('#8c5ca8', '#e0b8ec')
MOSS, MOSSD, MOSSL = ('#40581a', '#a4bc50'), ('#22381c', '#587a38'), ('#6c8428', '#ccd878')
MUST, RUST, RUSTD, CREAM = ('#a4640c', '#f6c84c'), ('#8c2c14', '#ee7c3c'), ('#581c14', '#ac4c28'), ('#b89468', '#f8e8c6')
PEAT, CHAR, TEAL, TEALD = ('#361c28', '#8a5452'), ('#241c2c', '#645870'), ('#125048', '#5cb09c'), ('#0c3438', '#347870')
LOCH, LOCHD, LOCHL = ('#1c4a90', '#6caae6'), ('#142c60', '#3c70b4'), ('#4c88c4', '#b0dcf4')
STONE, STONED, SILVER, ROSE = ('#646884', '#c2c6d2'), ('#403f5c', '#8488a0'), ('#6c7890', '#eef4fa'), ('#a03c50', '#f08c8c')
WOODM = grain('#6a4634', '#c89c74', 1.4)
INKM = '#1a1422'
def t_(pair, k=.4, z=.13): return _t(pair[0], pair[1], k, z)
def pair(a, b, t=.5): h = lambda c: '#%02x%02x%02x' % tuple(int(round(x * 255)) for x in c); return h(mix(rgb(a[0]), rgb(b[0]), t)), h(mix(rgb(a[1]), rgb(b[1]), t))
def wool(p_, flat=False):
    lo, hi = rgb(p_[0]), rgb(p_[1]); return (lambda p, n, k: mix(lo, hi, .52 + .36 * n[1] - .12 * n[2])) if flat else lambda p, n, k: mix(lo, hi, .1 + .66 * k + .26 * n[1] - .1 * n[2])

# ---- surfaces: S(u, v) -> point; u runs round (0..1), v from the bottom to the top
def on_lathe(prof, at=(0, 0, 0), m=None, a0=0.0, a1=360.0, wob=None):
    """profile = [(radius, height)...]; u = 0 looks to -z and goes on towards +x."""
    at, m = Vector(at), m or Matrix.Identity(3); C = catmull([(r, h, 0) for r, h in prof], 48)
    def S(u, v): x = max(0, min(1, v)) * 48; i = min(int(x), 47); q = C[i].lerp(C[i + 1], x - i); a = math.radians(a0 + (a1 - a0) * u); r = q.x * (wob(a, v) if wob else 1); return at + m @ Vector((math.sin(a) * r, q.y, -math.cos(a) * r))
    return S
def on_limb(L, u0=0.0, u1=1.0, k=1.0, a0=0.0, a1=360.0):
    def S(u, v): w = u0 + (u1 - u0) * v; _, s, o = L.frame(w); a = math.radians(a0 + (a1 - a0) * u); r = L.r(w) * k; return L.pos(w) + s * math.sin(a) * r - o * math.cos(a) * r * L.flat
    return S
def on_quad(a, b, c, d, bulge=0.0, to=(0, 0, -1)): # a low left, b low right, c high right, d high left
    a, b, c, d, to = *(Vector(q) for q in (a, b, c, d)), Vector(to); return lambda u, v: a.lerp(b, u).lerp(d.lerp(c, u), v) + to * bulge * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2)
def _n(S, u, v, sg=1): e = .004; d = (S(u + e, v) - S(u - e, v)).cross(S(u, min(1, v + e)) - S(u, max(0, v - e))); return d.normalized() * sg if d.length > 1e-9 else Vector((0, 1, 0))
def _sign(S, inside, to):
    p, n = S(.37, .5), _n(S, .37, .5)
    return 1 if (n.dot(Vector(to)) if to else (p - Vector(inside)).dot(n) if inside else (p - sum((S(k / 6, .5) for k in range(6)), Vector()) / 6).dot(n)) >= 0 else -1
def skin(P, faces, cols, ks=None, hard=60):
    """Points, [(indices, colour number)...], colours: a skin with hard borders between colours but soft shading."""
    bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); kl = bm.verts.layers.float.new('k'); V = [bm.verts.new(B(p)) for p in P]
    for i, v in enumerate(V): v[kl] = ks[i] if ks else .55
    for f, c in faces:
        f = [i for k, i in enumerate(f) if i != f[k - 1]]
        if len(f) > 2: bm.faces.new([V[i] for i in f])[fl] = c
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.normal_update(); s = Shape(bm, lambda p, n: cols[0](p, n, .5), hard); s.pal = cols; return s
def knit(S, nu, nv, col, lift=.22, closed=True, s=.72, fine=True, inside=None, to=None, hard=75):
    """Stocking stitch: nu stitches round, nv rows, each a V of two fat threads. col = a pair, or f(i, j) -> pair for a pattern.
    16 triangles a stitch, 8 with fine=False."""
    sg = _sign(S, inside, to); st = 1 if fine else 2; C = list(range(0, 4 * nu + (0 if closed else 1), st)); pal, names = [], {}; P, K = [], []
    def c_(i, j):
        p_ = col(i, j) if callable(col) else col
        if p_ not in names: names[p_] = len(pal); pal.append(wool(p_))
        return names[p_]
    for c in C:
        e = abs(c % 4 - 2) / 2
        for r in range(2 * nv + 1): u, v = c / (4 * nu), (r / 2 + s * e) / (nv + s); up = r % 2; h = {0: .62, .5: 1.0, 1: .3}[e] * up; P.append(S(u, v) + _n(S, u, v, sg) * (lift(v) if callable(lift) else lift) * h); K.append(h if up else (.12 if e == 1 else .22))
    R_ = 2 * nv + 1; F_ = []; n = len(C)
    for x in range(n if closed else n - 1):
        y = (x + 1) % n; i = C[x] // 4
        for r in range(2 * nv): q = (x * R_ + r, y * R_ + r, y * R_ + r + 1, x * R_ + r + 1); F_.append((q if sg > 0 else q[::-1], c_(i, r // 2)))
    return skin(P, F_, pal, K, hard)
def tartan(S, warp, weft, ru=1, rv=1, closed=False, th=0.0, inside=None, to=None, sub=1.0, hard=60, lift=0.0):
    """Woven cloth. warp, weft = [(pair, width)...], repeated ru times along u and rv times along v; where two colours cross they mix.
    th > 0 gives it a back. sub = longest cell in units of width."""
    def lines(seq, rep):
        T = sum(w for _, w in seq) * rep; x = 0; L, C = [0], []
        for _ in range(rep):
            for p_, w in seq:
                k = max(1, math.ceil(w / sub - 1e-6))
                for _ in range(k): x += w / k; L.append(x / T); C.append(p_)
        return L, C
    (U, CU), (V, CV) = lines(warp, ru), lines(weft, rv); sg = _sign(S, inside, to); pal, names = [], {}; nu, nv = len(CU), len(CV); cu = nu if closed else nu + 1
    def c_(a, b):
        if (a, b) not in names: names[(a, b)] = len(pal); pal.append(wool(a if a == b else pair(a, b), True))
        return names[(a, b)]
    P = []; F_ = []
    for d in ((lift, lift - th) if th else (lift,)): P += [S(U[i], V[j]) + _n(S, U[i], V[j], sg) * d for i in range(cu) for j in range(nv + 1)]
    I = lambda i, j, b=0: b * cu * (nv + 1) + (i % cu) * (nv + 1) + j
    for i in range(nu):
        for j in range(nv):
            q = (I(i, j), I(i + 1, j), I(i + 1, j + 1), I(i, j + 1)); c = c_(CU[i], CV[j]); F_.append((q if sg > 0 else q[::-1], c))
            if th: q = (I(i, j, 1), I(i, j + 1, 1), I(i + 1, j + 1, 1), I(i + 1, j, 1)); F_.append((q if sg > 0 else q[::-1], c))
    if th:
        E = [((i, 0), (i + 1, 0), c_(CU[i], CV[0])) for i in range(nu)] + [((i + 1, nv), (i, nv), c_(CU[i], CV[-1])) for i in range(nu)]
        if not closed: E += [((0, j + 1), (0, j), c_(CU[0], CV[j])) for j in range(nv)] + [((nu, j), (nu, j + 1), c_(CU[-1], CV[j])) for j in range(nv)]
        for a, b, c in E: q = (I(*b), I(*a), I(*a, 1), I(*b, 1)); F_.append((q if sg > 0 else q[::-1], c))
    return skin(P, F_, pal, None, hard)
def ribs(S, n, v0, v1, cols, lift=.25, closed=True, inside=None, to=None, rows=2, k=.55):
    """A ribbed cuff or hem between v0 and v1: n fat ribs, colours in turn."""
    sg = _sign(S, inside, to); cu = 2 * n + (0 if closed else 1); P, K, F_ = [], [], []; pal = [wool(c) for c in cols]
    for i in range(cu):
        for r in range(rows + 3): v = v0 + (v1 - v0) * max(0, min(1, (r - 1) / rows)); edge = r in (0, rows + 2); u = i / (2 * n); P.append(S(u, v) + _n(S, u, v, sg) * (-.12 if edge else lift * (1 if i % 2 else k))); K.append(.3 if edge else (1 if i % 2 else .3))
    R_ = rows + 3
    for i in range(2 * n):
        a, b = i, (i + 1) % cu
        for r in range(R_ - 1): q = (a * R_ + r, b * R_ + r, b * R_ + r + 1, a * R_ + r + 1); F_.append((q if sg > 0 else q[::-1], (i // 2) % len(pal)))
    return skin(P, F_, pal, K, 80)

# ---- threads
def strand(pts, r, col, seg=6, n=12, ply=.16, turns=1.0, up=(0, 1, 0), tip=True):
    """A thick twisted thread."""
    return tube(pts, [r, r, r * .96, r * (.35 if tip else 1)], t_(col), seg, n, 1, up, 80, turns * math.tau, ply)
def lock(p0, p1, r, col, out=(0, 0, 0), seg=4, n=4, flat=.62, up=None, tip=.06):
    """A lock of long hair from p0 to p1; `out` bends its middle outwards."""
    p0, p1, o = Vector(p0), Vector(p1), Vector(out); f = col if callable(col) else t_(col); return tube([p0, p0.lerp(p1, .4) + o, p1], [r * .75, r, r * .8, r * tip], f, seg, n, flat, tuple(up or (o if o.length > .01 else V3)), 70)
def cable(pts, w, r, col, turns=2.5, strands=3, seg=5, n=None, out=(0, 0, -1), h=None, taper=None):
    """A plait lying on a path: `out` = where it looks. w = half its width, r = thickness of a strand."""
    n = n or int(turns * 9); P = catmull(pts, n); o0 = Vector(out); col = col if isinstance(col, list) else [col]; res = []; h = h if h is not None else r * .8
    for k in range(strands):
        Q = []
        for i, p in enumerate(P):
            t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); s = t.cross(o0).normalized(); o = s.cross(t).normalized(); f = i / n * turns * math.tau + k * math.tau / strands; g = taper(i / n) if taper else 1; Q.append(p + s * w * g * math.sin(f) + o * h * g * (math.sin(2 * f) if strands == 3 else math.cos(f)))
        res.append(tube(Q, [r * (taper(i / 6) if taper else 1) for i in range(7)], t_(col[k % len(col)]), seg, n, 1, tuple(o0), 80))
    return res
def pom(at, r, cols=(CREAM,), seed=1, sub=2, rough=.16):
    """A pompom: a ball of cut ends."""
    q = random.Random(seed); s = ball(tuple(at), r, '#ffffff', None, sub, 1); s.hard = 1 if sub < 3 else 28; c = B(at)
    for v in s.bm.verts: v.co = c + (v.co - c) * q.uniform(1 - rough, 1 + rough)
    T = [t_(k) for k in cols]; s.color = (lambda p, n: T[int(abs(math.sin(round(p[0] * 3.1) * 12.9 + round(p[1] * 3.1) * 78.2 + round(p[2] * 3.1) * 37.7) * 43758.5)) % len(T)](p, n)) if len(T) > 1 else T[0]; return s
def ballof(at, r, col, seed=1, n=9, th=.17, dark=None, seg=4, m=18, span=(150, 330)):
    """A ball of wool: a dark core and n threads wound round it in arcs."""
    q = random.Random(seed); at = Vector(at); cols = col if isinstance(col, list) else [col]; o = [ball(tuple(at), r * .93, t_(dark or pair(cols[0], (cols[0][0], cols[0][0]))), None, 2)]
    for i in range(n):
        k = rot(q.uniform(-90, 90), q.uniform(0, 180), 0); a0 = q.uniform(0, 6.28); sp = math.radians(q.uniform(*span)); d = q.uniform(-.45, .45); rr = math.sqrt(1 - d * d); P = [at + k @ Vector((math.cos(a0 + sp * j / 8) * rr, d, math.sin(a0 + sp * j / 8) * rr)) * r * (1.0 if 0 < j < 8 else .9) for j in range(9)]
        o.append(tube(P, [r * th] * 9, t_(cols[i % len(cols)]), seg, m, 1, tuple(k @ Vector((0, 1, 0))), 80))
    return o
def clew(at, r, cols, seed=1, n=5, seg=14, belts=3, hw=46):
    """A ball of wool for scenery, light and clear: belts of n threads side by side, each lying across the one before."""
    q = random.Random(seed); at = Vector(at); o = []
    for b in range(belts):
        m = rot(0, seed * 47, 0) @ rot(*((12, 0, 16), (82, 24, 0), (-38, -46, 58))[b % 3]) @ rot(q.uniform(-9, 9), 0, q.uniform(-9, 9)); k = r * (1 - .06 * (belts - 1 - b)); P = []; w = hw if b else 84
        nn = n + (2 if not b else 0)
        for i in range(2 * nn + 1): a = math.radians(-w + 2 * w * i / (2 * nn)); e = k * (1.03 if i % 2 else .965); P.append((max(.02, math.cos(a) * e), math.sin(a) * e))
        P = [(P[0][0] * .93, P[0][1] * .93)] + P + [(P[-1][0] * .93, P[-1][1] * .93)]; lo, hi = rgb(cols[b % len(cols)][0]), rgb(cols[b % len(cols)][1]); f = lambda p, n_, lo=lo, hi=hi, k=k: mix(lo, hi, .2 + .52 * smooth(k * .97, k * 1.03, (Vector(p) - at).length) + .26 * n_[1] - .1 * n_[2]); o.append(lathe(P, f, seg, tuple(at), m, 80))
    return o
def tassel(at, L, r, col, d=(0, -1, 0), n=5, knot=None):
    at, d = Vector(at), Vector(d).normalized(); m = turn_to(d, (.3, .1, 1)); o = [ball(tuple(at + d * r * .7), (r * .9, r * .9, r * .9), t_(knot or col), None, 1)]
    return o + [lock(at + d * r * 1.1, at + d * L + m @ Vector((math.cos(a) * r * 1.1, 0, math.sin(a) * r * 1.1)), r * .62, col, m @ Vector((math.cos(a), 0, math.sin(a))) * r * .5, 3, 2) for a in [i / n * math.tau + .4 for i in range(n)]]
def fringe(P, d, L, r, col, seg=3): # loose ends hanging from the points P
    d = Vector(d); return [tube([Vector(p), Vector(p) + d * L * .5 + Vector((.12 * L * (-1) ** i, 0, 0)), Vector(p) + d * L], [r, r * 1.1, r * .3], t_(col[i % len(col)] if isinstance(col, list) else col), seg, 2, 1, (.2, .1, 1), 80) for i, p in enumerate(P)]
def needle(p0, p1, r, col=SILVER, knob=RUST, k=2.3, seg=7):
    """A knitting needle: its knob at p0, its point at p1."""
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); L = (p1 - p0).length; m = turn_to(d); return [lathe([(.02, 0), (r, 0), (r, L - r * 5), (r * .3, L - r * .8), (.02, L)], t_(col, .34, .16), seg, tuple(p0), m, 50), lathe([(.02, -r * k * .9), (r * k * .8, -r * k * .7), (r * k, 0), (r * k * .8, r * k * .6), (.02, r * k * .7)], t_(knob), seg + 1, tuple(p0), m, 60)]
def button(at, r, col=MUST, m=None, holes=4, seg=12):
    """A button looking along m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); k = m @ rot(-90, 0, 0); return [lathe([(r * .94, -.12 * r), (r, .12 * r), (r * .84, .26 * r), (r * .7, .15 * r), (.02, .15 * r)], t_(col), seg, tuple(at), k, 40)] + [box(tuple(at + k @ Vector((math.cos(a) * r * .3, .15 * r, math.sin(a) * r * .3))), (r * .2, .1 * r, r * .2), INKM, k) for a in [i / holes * math.tau + .78 for i in range(holes)]]
def sew(pts, w, col=CREAM, n=8, r=.12, side=(0, 1, 0), slant=.35): # stitches that hold an edge down
    P = catmull(pts, n); s = Vector(side); return [tube([p - s * w, p + (P[min(i + 1, n)] - P[max(0, i - 1)]) * slant * .5, p + s * w], [r * .7, r, r * .7], t_(col), 3, 2, 1, (.3, .2, 1), 80) for i, p in enumerate(P)]
def leafm(p0, p1, w, col, up=(0, 1, 0), th=.12, spikes=4, sag=0.0, edge=None):
    """A thistle leaf from p0 to p1: cut deep, every lobe a spine. Both sides."""
    p0, p1, up = Vector(p0), Vector(p1), Vector(up); d = p1 - p0; s = d.cross(up).normalized(); n = s.cross(d).normalized(); mid = lambda u: p0 + d * u + n * (4 * u * (1 - u)) * sag; hw = lambda u: w * (math.sin(math.pi * min(1, u * .92 + .1)) ** .8); L, Q = [], []
    for i in range(spikes):
        u0, u1 = i / spikes, (i + 1) / spikes; L += [(u0 + .04, .32), (u1 - .02 + .1 / spikes, 1)]
    L.append((1.0, 0)); F_ = []; f = t_(col); A = [mid(u) + s * hw(u) * k + n * .1 for u, k in L[:-1]]; A2 = [mid(u) - s * hw(u) * k + n * .1 for u, k in L[:-1]]; M = [mid(u) - n * th for u, k in L[:-1]] + [mid(1)]; k = len(A)
    for i in range(k): a, a2 = (A[i + 1], A2[i + 1]) if i + 1 < k else (M[k], M[k]); F_ += [[M[i], A[i], a, M[i + 1]], [M[i], M[i + 1], a2, A2[i]]]
    F_ = [[q for j, q in enumerate(p) if (q - p[j - 1]).length > 1e-4] for p in F_]; F_ = [p for p in F_ if len(p) > 2]; o = []
    for sg in (1, -1): o += [[q + n * sg * th * .4 for q in p] for p in outward(F_, mid(.5) - n * sg * 99)]
    return surf(o, f, 40)
def thistle(at, r, m=None, col=HEATH, green=MOSS, n=11, rows=4, tuft=1.9, fine=False, seg=8, threads=16, seed=1, core=True):
    """The head of a thistle, growing along m's y: a knitted cup and a brush of cut threads."""
    at, m = Vector(at), m or Matrix.Identity(3); q = random.Random(seed); P = lambda a, k, y: at + m @ Vector((math.sin(a) * k * r, y * r, -math.cos(a) * k * r))
    o = [knit(on_lathe([(.12 * r, 0), (.75 * r, .22 * r), (1.0 * r, .8 * r), (.86 * r, 1.4 * r), (.66 * r, 1.75 * r)], tuple(at), m), seg, rows, green, .11 * r, True, .7, fine, tuple(at + m @ Vector((0, .8 * r, 0))))]
    if core: o.append(lathe([(.6 * r, 1.6 * r), (.84 * r, 2.1 * r), (.95 * r, 2.5 * r), (.5 * r, 2.75 * r), (.02, 2.8 * r)], t_((col[0], pair(col, col)[1])), 9, tuple(at), m, 60))
    for i in range(threads): a = i / threads * math.tau; k = q.uniform(.9, 1.1); u = i % 2; o.append(tube([P(a, .55, 1.6), P(a, .95 - .2 * u, 2.2), P(a, (1.5 if not u else .8) * k, (1.6 + tuft * (.62 if not u else 1.0)) * 1.0 * k)], [.2 * r, .26 * r, .04 * r], t_(col if u else (col[0], HEATHL[1]) if col == HEATH else col), 4, 3, .7, tuple(m @ Vector((math.sin(a), .2, -math.cos(a)))), 70))
    return o
