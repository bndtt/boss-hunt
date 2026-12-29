"""What everything in the Four Perils is made of: bronze that is green in its hollows and polished on its edges, raised spirals, notched ridges, bells, red and black lacquer, black tiles under snow. Use after `from kit import *`.
Every pattern is invented: round spirals and scrolls only. No characters, no key pattern (it turns into a hooked cross), no signs of luck or of a faith."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from sculpt import loft, along
from crimson_kit import cloth, skin
from trench_kit import belly, skin_, ring_at, out_at, fang, plate_
from maze_kit import plume
from xeno_kit import flat, one, head_of
from eden_kit import armor, _grid
from obsidian_kit import two, band as wide_band, rainbow, fanned, tuft, _stud, studs, disc
import obsidian_kit
BG, FLOOR = (.40, .46, .54), (.24, .30, .38)
row = lambda y, *p, back=1.6: [(x, y, z) for x, z in p] + [(0, y, back)] # half an outline at one height, from the middle in front round to the back
INK = '#0a0a12'
BRZ, BRZD, BRZL = _t('#4c280c', '#c4843a', .42), _t('#2c180c', '#7c4c20', .42), _t('#8c5418', '#ecb860', .40)      # bronze as it comes out of the mould, in its hollows, where hands have polished it
PAT, PATD, PATL = _t('#10403c', '#409880', .42), _t('#0a2828', '#24665c', .42), _t('#287464', '#84ccac', .40)      # what a thousand winters make of it
LAC, LACD, LACL = _t('#5c0a12', '#c02a24', .42), _t('#3c0810', '#80181c', .42), _t('#8c1818', '#e05038', .40)      # red lacquer
BLK, BLKL, BLKD = _t('#12121e', '#444658', .40), _t('#24263a', '#6c7088', .40), _t('#0a0a12', '#262836', .40)      # black lacquer, tiles
SNOW, SNOWD = _t('#8094b0', '#d4e0ec', .40), _t('#64789c', '#a8bcd4', .40)
IVO, IVOD = _t('#8c7c60', '#ecdcbc'), _t('#5c4c3c', '#b09878')
FIR, FIRL, FIRD = '#c44404', '#d87c0c', '#8c2404'
JAF, JAFL = '#0c9c5c', '#40d894'
def aged(lo=.0, hi=.9, f=.35, a=BRZ, b=PAT, seed=0.0):
    """Bronze that has turned green, more of it in some places than in others and always where water stays."""
    def g(p, n):
        w = .5 + .5 * noise.noise(Vector((p[0] * f + seed, p[1] * f, p[2] * f))) * 1.7; return mix(a(p, n), b(p, n), smooth(lo, hi, w + .22 * n[1]))
    return g
OLD, OLDD = aged(.1, .8), aged(.0, .7, .35, BRZD, PATD)

# ---- drawn on a skin
def on_skin(shape):
    """The nearest place on a finished shape: f(p) -> (point, normal)."""
    bm = shape.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); T = BVHTree.FromBMesh(bm); bm.free()
    def f(p): h = T.find_nearest(B(p)); return Vector(R(h[0])), Vector(R(h[1])).normalized()
    return f
def ridge(P, N, w, col, h=.12, taper=(1, 1)):
    """A raised line along the points P whose surface looks along N: two facets, so that light catches one of them. w = half width (number or f(u))."""
    F = []; k = len(P) - 1; R_ = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, k)] - P[max(i - 1, 0)]); t = t.normalized() if t.length > 1e-6 else Vector((1, 0, 0)); u = i / k; q = min(1, (u / .12 if taper[0] else 1), ((1 - u) / .16 if taper[1] else 1)); s = t.cross(N[i]).normalized() * (w(u) if callable(w) else w) * max(.04, q); R_.append((p - s, p + N[i] * h, p + s, N[i]))
    for a, b in zip(R_, R_[1:]): F += [facing([a[0], a[1], b[1], b[0]], a[3] + (a[0] - a[2]) * .01), facing([a[1], a[2], b[2], b[1]], a[3])]
    return _shape(F, col)
def brand(shape, lines, w, col, n=10, h=.10, taper=(1, 1), lift=.03):
    """Lines laid over a finished shape: stripes of a tiger, scrolls on a vessel. lines = lists of points near its skin."""
    f = on_skin(shape) if isinstance(shape, Shape) else shape; o = []
    for i, L in enumerate(lines):
        Q = [f(p) for p in (catmull(L, n) if n else L)]; N = [(Q[max(j - 1, 0)][1] + Q[j][1] * 1.5 + Q[min(j + 1, len(Q) - 1)][1]).normalized() for j in range(len(Q))]; o.append(ridge([p + a * lift for (p, _), a in zip(Q, N)], N, w[i % len(w)] if isinstance(w, (list, tuple)) else w, col, h, taper))
    return o
def scroll(W, r, turns=1.6, start=0.0, way=1, tail=(), n=11):
    """Points of a round spiral of radius r that winds inwards, on a surface W(x, y); tail = points (x, y) before it."""
    P = [Vector(W(x, y)) for x, y in tail]
    for i in range(n + 1): u = i / n; a = start + way * u * turns * math.tau; k = r * (1 - .80 * u); P.append(Vector(W(math.cos(a) * k, math.sin(a) * k)))
    return P
def scrolls(W, nr, spots, w, col, h=.12, n=11):
    """Spirals side by side: spots = [(x, y, r, start, way)...]. nr = where the surface looks (or f(point))."""
    o = []
    for x, y, r, a, q in spots: P = scroll(lambda i, j: W(x + i, y + j), r, 1.55, a, q, (), n); N = [Vector(nr(p) if callable(nr) else nr).normalized() for p in P]; o.append(ridge([p + v * .03 for p, v in zip(P, N)], N, w, col, h))
    return o
def flange(P, out, h, n=6, th=.35, col=BRZL, gap=.24, wave=.18):
    """The notched ridge along the seam of a cast vessel: n teeth along the points P, standing out by h (number or f(u)) along `out` (vector or f(u))."""
    P = [Vector(p) for p in P]; C = catmull(P, 48); at = lambda u: C[int(max(0, min(1, u)) * 48)]; F = []; o_ = (lambda u: Vector(out(u)).normalized()) if callable(out) else (lambda u, o=Vector(out).normalized(): o); hh = h if callable(h) else (lambda u: h)
    for i in range(n):
        u0, u1 = (i + gap / 2) / n, (i + 1 - gap / 2) / n; a, b = at(u0), at(u1); d0, d1 = o_(u0), o_(u1); t = (b - a).normalized(); s = t.cross(d0).normalized() * th; A = [a - d0 * h_ if False else a - d0 * th for h_ in (0,)][0]; Bq = b - d1 * th; a1, b1 = a + d0 * hh(u0) + t * wave * (b - a).length, b + d1 * hh(u1) + t * wave * (b - a).length
        for q in (1, -1): F.append(facing([A + s * q, Bq + s * q, b1 + s * q * .7, a1 + s * q * .7], s * q))
        F += [facing([a1 - s * .7, a1 + s * .7, b1 + s * .7, b1 - s * .7], d0), facing([A - s, A + s, a1 + s * .7, a1 - s * .7], -t), facing([Bq - s, Bq + s, b1 + s * .7, b1 - s * .7], t)]
    return _shape(F, col)

# ---- cast things
def band(L, u, w=.05, k=1.1, col=OLD, seg=12, lip=.06):
    """A bronze cuff round a Limb; a narrow one is a plain hoop with a third of the triangles."""
    if w >= .05: return wide_band(L, u, w, k, col, seg, lip)
    F = []; R_ = [[ring_at(L, a, j / seg * math.tau, b) for j in range(seg)] for a, b in ((u - w / 2, k - .16), (u, k + .02), (u + w / 2, k - .16))]
    for A, B_, s in ((R_[0], R_[1], -1), (R_[1], R_[2], 1)):
        for j in range(seg): i = (j + 1) % seg; F.append(facing([A[j], A[i], B_[i], B_[j]], (A[j] + B_[i]) / 2 - L.pos(u)))
    return _shape(F, col)
def bell(at, r, h, m=None, col=OLD, trim=BRZL, dark=BRZD, fine=1, seg=10, loop=True, flat_=.74):
    """A bell without a clapper, oval, its lip hollowed between two points; it hangs from `at`, h high, r = half its width. fine = 0 for far away."""
    m = m or I3; at = Vector(at); E = m @ Matrix.Diagonal((1, 1, flat_)); o = []
    def lip(sh):
        inv = m.inverted()
        for v in sh.bm.verts:
            q = inv @ (Vector(R(v.co)) - at); k = smooth(-h * .55, -h, q.y)
            if k > 0: v.co = B(at + m @ (q + Vector((0, h * .17 * k * (1 - min(1.2, (q.x / r) ** 2) * 1.6), 0))))
        sh.bm.normal_update(); return sh
    o.append(lip(lathe([(.02, 0), (r * .74, 0), (r * .80, -h * .06), (r * .90, -h * .56), (r * 1.0, -h * .84), (r * 1.05, -h), (r * .93, -h), (r * .72, -h * .3), (.02, -h * .28)], col, seg, tuple(at), E, 40)))
    S = lambda a, y, k=1.0: at + E @ Vector((math.cos(a) * r * k * (.80 + .10 * min(1, (-y / h) / .56) + (.10 * max(0, (-y / h - .56) / .28))), y, math.sin(a) * r * k * (.80 + .10 * min(1, (-y / h) / .56) + (.10 * max(0, (-y / h - .56) / .28)))))
    if fine:
        F = []
        for s0 in (1, -1):
            for q in (1, -1):
                for i in range(3):
                    for j in range(3 if fine > 1 else 2): a = s0 * math.pi / 2 + q * (.30 + .29 * i); y = -h * (.12 + .15 * j); p = S(a, y); F += _stud(p, E @ Vector((math.cos(a), .1, math.sin(a))), r * .085, 4)
        o.append(_shape(F, trim))
        for y in (-h * .06, -h * .56): o.append(lathe([(r * .80 * (1 + .12 * (y < -h * .3)), y - h * .025), (r * .87 * (1 + .12 * (y < -h * .3)), y), (r * .80 * (1 + .12 * (y < -h * .3)), y + h * .025)], trim, seg, tuple(at), E, 40))
        if fine > 1:
            for s0 in (1, -1):
                for q in (1, -1): o += scrolls(lambda x, y, s0=s0: S(s0 * (math.pi / 2 - x / r), -h * .75 + y), m @ Vector((0, 0, s0)), [(q * r * .40, 0, r * .30, -math.pi / 2, q)], r * .055, trim, r * .08, 8)
    if loop: o.append(ring(r * .30, r * .10, dark, tuple(at + m @ Vector((0, r * .22, 0))), m @ rot(90, 0, 0), 8, 4))
    return o
def pillar(at, d, L, r, seg=9, col=LAC, foot=OLD, trim=BRZL, spiral=True):
    """A lacquered pillar in bronze shoes, L long along d."""
    at, m = Vector(at), turn_to(d); o = [lathe([(.02, 0), (r, 0), (r, L), (.02, L)], col, seg, tuple(at), m, 50)]
    for y0, y1, k in ((0, .11, 1.22), (.86, 1.0, 1.18)): o.append(lathe([(.02, L * y0 - .02), (r * k * 1.08, L * y0 - .02), (r * k, L * y0 + r * .3), (r * k * .97, L * y1 - r * .3), (r * k * 1.08, L * y1), (.02, L * y1)], foot, seg, tuple(at), m, 30))
    for y in (.15, .82): o.append(lathe([(r, L * y - r * .10), (r * 1.10, L * y), (r, L * y + r * .10)], trim, seg, tuple(at), m, 30))
    return o
def snowcap(rows, n=(5, 4), th=.35, seed=1, inside=(0, -99, 0)): # snow lying on a patch through rows[i][j], its lower edge wavy
    G = _grid([[Vector(p) for p in r] for r in rows], [i / n[0] for i in range(n[0] + 1)], [j / n[1] for j in range(n[1] + 1)]); q = random.Random(seed); F = []; U = [[p + UP * th * (.4 if 0 in (i, j) or i == n[0] or j == n[1] else q.uniform(.8, 1.3)) for j, p in enumerate(r)] for i, r in enumerate(G)]
    for i in range(n[0]):
        for j in range(n[1]): F.append(facing([U[i][j], U[i][j + 1], U[i + 1][j + 1], U[i + 1][j]], UP))
    E = [((0, j), (0, j + 1)) for j in range(n[1])] + [((n[0], j), (n[0], j + 1)) for j in range(n[1])] + [((i, 0), (i + 1, 0)) for i in range(n[0])] + [((i, n[1]), (i + 1, n[1])) for i in range(n[0])]; c = sum((p for r in G for p in r), Vector()) / ((n[0] + 1) * (n[1] + 1))
    for (a, b), (e, f) in E: p0, p1 = G[a][b], G[e][f]; F.append(facing([p0 - UP * .1, p1 - UP * .1, U[e][f], U[a][b]], (p0 + p1) / 2 - c))
    return _shape(F, SNOW)
def eaves(at, w, d, h, lift=1.0, m=None, ribs=0, snow=.6, seed=1, col=BLK, trim=BLKL, edge=LAC, rd=.42, gold=BRZL, nu=6, under=True, horn=True, corners=True):
    """A roof of black tiles: ridge along x, hollow slopes, corners that rise. at = middle of its eaves, ribs = rows of round tiles on the long sides, snow = how far down it lies (0 = none), rd = length of the ridge in w. From 110 triangles."""
    m, at = m or I3, Vector(at); q = random.Random(seed); a, b, c = w / 2, d / 2, w * rd / 2; W = lambda x, y, z: at + m @ Vector((x, y, z)); prof = lambda v: h * (1 - v) ** 1.55
    def S(side, u, v, up=0.0): # side 0, 1 = long sides, 2, 3 = short ones; u -1..1, v 0 = ridge, 1 = eaves
        y = prof(v) + lift * abs(u) ** 3 * v * v + up; s = 1 if side % 2 else -1
        return W(u * (c + (a - c) * v), y, s * b * v) if side < 2 else W(s * (c + (a - c) * v), y, u * b * v)
    V_ = (0, .3, .64, 1.0); F, E, K, U_, SN = [], [], [], [], []
    for sd in range(4):
        n = nu if sd < 2 else max(2, nu // 2); s = 1 if sd % 2 else -1; o = m @ (Vector((0, .6, s)) if sd < 2 else Vector((s, .6, 0)))
        for i in range(n):
            u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n
            for v0, v1 in zip(V_, V_[1:]): P = [S(sd, u0, v0), S(sd, u1, v0), S(sd, u1, v1), S(sd, u0, v1)]; P = P if v0 or sd < 2 else P[1:]; F.append(facing(P, o))
            e0, e1 = S(sd, u0, 1), S(sd, u1, 1); dn = m @ Vector((0, -h * .10 - .12, 0)); E.append(facing([e0, e1, e1 + dn, e0 + dn], o)); under and U_.append(facing([e0 + dn, e1 + dn, W(*[(m.inverted() @ (e1 - at))[j] * (.55, 0, .55)[j] + (0, -h * .06, 0)[j] for j in range(3)]), W(*[(m.inverted() @ (e0 - at))[j] * (.55, 0, .55)[j] + (0, -h * .06, 0)[j] for j in range(3)])], -(m @ UP)))
            if snow:
                f0, f1 = [min(.93, snow * q.uniform(.7, 1.25)) for _ in (0, 1)]; th = h * .05 + .12; T_ = [S(sd, u0, 0, th), S(sd, u1, 0, th), S(sd, u1, f1 * .6, th * 1.3), S(sd, u0, f0 * .6, th * 1.3)]; G = [T_[3], T_[2], S(sd, u1 * .97, f1, th * .5), S(sd, u0 * .97, f0, th * .5)]; SN += [facing(T_ if sd < 2 else T_[1:], o), facing(G, o), facing([G[3], G[2], S(sd, u1, f1, -.05), S(sd, u0, f0, -.05)], o)]
        if ribs and sd < 2:
            for i in range(ribs): u = -1 + 2 * (i + .5) / ribs; K.append(ridge([S(sd, u, v) for v in (0.02, .3, .64, 1.0)], [(m @ Vector((0, .7, s))).normalized()] * 4, w / ribs * .24, trim, w / ribs * .22, (0, 0)))
    for x in (1, -1) if corners else ():
        for z in (1, -1): K.append(tube([W(x * c, h + .1, 0), W(x * (c + (a - c) * .5), prof(.5) + lift * .25 + .15, z * b * .5), W(x * a, lift + .15, z * b), W(x * a * 1.05, lift * 1.5 + .5, z * b * 1.05)], [h * .055 + .12, h * .05 + .1, h * .05 + .1, .05], trim, 4, 4))
    o = [_shape(F, col), _shape(E, edge)] + K + ([_shape(U_, LACD)] if under else []) + ([_shape(SN, SNOW)] if SN else []); r = h * .09 + .14
    o.append(box(W(0, h + r * .5, 0), (c * 2 + r * 2, r * 1.8, r * 1.7), trim, m)); snow and o.append(box(W(0, h + r * 1.55, 0), (c * 2 + r * 1.4, r * .6, r * 1.5), SNOW, m))
    if horn: o += [tube([W(x * (c + r * .4), h + r * .4, 0), W(x * (c + r * 1.9), h + r * 1.5, 0), W(x * (c + r * 1.5), h + r * 3.6, 0), W(x * (c - r * .2), h + r * 4.0, 0)], [r * .9, r * .8, r * .55, .05], gold, 5, 6, .7, tuple(m @ Vector((0, 0, 1)))) for x in (1, -1)]
    return o

# ---- eyes
def ember_eye(C, m, w, h, col=FIR, colL=FIRL, pit=INK, slit=True, rim=None):
    """A burning eye deep in its socket, its outer corner higher; looks along m's -z, authored for the right side."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); O = lambda k: [(x * w * k, y * h * k) for x, y in ((-1, -.34), (-.45, -.72), (.4, -.60), (1.08, .34), (.5, .62), (-.45, .34))]; o = [(plate(O(1.62), .3, rim, m, W(.05)), 'm')] if rim else []
    o += [(plate(O(1.36), .3, pit, m, W(-.02)), 'm'), (plate(O(1), .3, col, m, W(-.14)), 'g'), (plate(O(.55), .3, colL, m, W(-.22)), 'g')]
    return o + ([(plate([(-.10 * w, -.6 * h), (.10 * w, -.6 * h), (.15 * w, 0), (.10 * w, .5 * h), (-.10 * w, .44 * h), (-.15 * w, 0)], .2, pit, m, W(-.34)), 'm')] if slit else [])
def gloss(lo, mid, hi, y0, y1):
    """A polished surface that shows an empty horizon: bright above, a dark line, light below."""
    lo, mid, hi = rgb(lo), rgb(mid), rgb(hi)
    def f(p, n): u = .5 + .5 * n[1]; return mix(lo, mid, smooth(.42, .30, u)) if u < .42 else mix(lo, hi, smooth(.47, .62, u)) if u < .62 else mix(hi, mid, smooth(.66, .98, u))
    return f

def paint(name, a, hh, views='fhqs', wide=1.0):
    from spire_kit import view as v; v(name, a, hh, views, wide, BG, FLOOR); return [str(ROOT / f'.tmp/look_{name}_{x}.png') for x in views]
def tried(out, sizes): obsidian_kit.paint = paint; obsidian_kit.tried(out, sizes)
