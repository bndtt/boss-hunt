"""What everything on Xenith is made of: chrome that carries the coral sky and the turquoise ground in it, pearl, dark enamel, hoops, glass, and one burning colour for each kind of animal. Use after `from kit import *`."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from crimson_kit import blade, cloth
from eden_kit import armor, core, trace
from trench_kit import belly, skin_, ring_at, out_at, glare, fang, plate_, veins, organs, flank, fin, MB, globe, lid
from sculpt import loft, along
BG = (.31, .165, .13)
def chrome(lit='#f0f0f4', mid='#a4b4cc', dark='#1c2444', low='#54b4b8', deep='#1c5868'):
    """A mirror made of colour alone: pale sky above, a dark horizon at eye level, the ground's colour below. Wants 10 sides or more."""
    a, b, c, d, e = [rgb(x) for x in (lit, mid, dark, low, deep)]
    def f(p, n):
        y = n[1] + .06 * n[2] + .05 * math.sin(p[0] * .9 + p[2] * .7)
        if y > .20: return mix(b, a, smooth(.20, .75, y))
        if y > .06: return mix(c, b, (y - .06) / .14)
        if y > -.10: return c
        return mix(c, d, (-.10 - y) / .16) if y > -.26 else mix(d, e, smooth(.45, 1.0, -y) * .8)
    return f
def pearl(lo='#6c6c9c', hi='#d8d4e8', a='#b888c4', b='#70b0c0', k=.38):
    """Mother of pearl: one tone for light and shade, rose where it looks one way and sea green where it looks the other."""
    lo, hi, a, b = [rgb(x) for x in (lo, hi, a, b)]
    def f(p, n):
        c = mix(lo, hi, .52 + .42 * n[1] - .12 * n[2]); t = math.sin(p[0] * .42 + p[1] * .55 + p[2] * .33 + 2.2 * n[0]); return mix(c, a if t > 0 else b, k * abs(t) ** .8)
    return f
def enamel(lo, hi, shine=None):
    """Dark lacquer with one bright edge of sky on it."""
    lo, hi = rgb(lo), rgb(hi); s = rgb(shine) if shine else mix(hi, (1, 1, 1), .35)
    return lambda p, n: mix(mix(lo, hi, .42 + .42 * n[1] - .16 * n[2]), s, .75 * smooth(.62, .92, n[1] * .8 - n[2] * .45))
CHR, CHRD = chrome('#d0d4e0', '#8c9cb8'), chrome('#a8b4c4', '#5c6c88', '#0e1424', '#2c747c', '#0c2c3c')
# two steps darker than they should look: under a coral sky pearl burns to white
PRL, PRLD, PRLL = pearl('#545488', '#b8b4d4', '#a070b4', '#5c9cb0'), pearl('#38386c', '#8480b0', '#704c90', '#40708c'), pearl('#6c6ca0', '#d0cce2', '#b490c8', '#7cb0c0', .32)
IND, INDL, INDD = enamel('#0e1034', '#38449c'), enamel('#1c2660', '#5468cc'), enamel('#080a20', '#20285c')
INK = '#080a1a'
LIM, LIML, GLO, GLOL, MAG, MAGL, VIO, VIOL, CYA, CYAL = '#58a808', '#98d420', '#c06c08', '#dc9418', '#c01078', '#e84ca4', '#5424d8', '#8c60f4', '#0888b0', '#28b8dc'

def hoop(R_, prof, cols, m=None, at=(0, 0, 0), seg=36, wob=None, part=None, hard=30):
    """A ring round m's y axis with any outline: prof = closed [(outwards, up)...], cols = one tone per edge of it. wob(i) = scale of the outline at step i, part = (from, to) in turns for an open one."""
    m, at = m or I3, Vector(at); bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); bm.verts.layers.float.new('k'); n = len(prof); G = []; cnt = seg + 1 if part else seg
    for i in range(cnt):
        a = ((part[0] + (part[1] - part[0]) * i / seg) if part else i / seg) * math.tau; k = wob(i) if wob else 1; G.append([bm.verts.new(B(at + m @ Vector((math.cos(a) * (R_ + d * k), h * k, math.sin(a) * (R_ + d * k))))) for d, h in prof])
    for i in range(cnt - 1 if part else cnt):
        a, b = G[i], G[(i + 1) % cnt]
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))[fl] = j
    if part: bm.faces.new(G[0])[fl] = 0; bm.faces.new(G[-1])[fl] = 0
    bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    T = [c if callable(c) else (lambda p, n, c=rgb(c): c) for c in cols]; s = Shape(bm, T[0], hard); s.pal = [(lambda p, n, k, f=f: f(p, n)) for f in T]; return s
def scythe(P, W, N, th, cols, edge=1, n=8, light=None, lw=.16):
    """A blade whose edge can burn: [(shape, material)...]."""
    o = [(s, 'm') for s in blade(P, W, N, th, cols, edge, n=n)]
    if light:
        Q = catmull(P, n); N = Vector(N).normalized(); F = []; E = []
        for i, p in enumerate(Q): t = (Q[min(i + 1, n)] - Q[max(i - 1, 0)]).normalized(); b = t.cross(N).normalized() * edge; w = lerp_list(W, i / n); E.append((p + b * w * (.70 - lw), p + b * w * .72, N * (th * .4 + .03)))
        for a, c in zip(E, E[1:]): F += [facing([a[0] + a[2] * s, a[1] + a[2] * s, c[1] + c[2] * s, c[0] + c[2] * s], N * s) for s in (1, -1)]
        o.append((_shape(F, light), 'g'))
    return o
def bulb(at, r, glass, light, m=None, cap=None, n=5):
    """A small living light that looks out (-z), hanging from a flower of glass."""
    m, at = m or I3, Vector(at); W = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * r); o = [(lathe([(.02, 1.0 * r), (.52 * r, .72 * r), (.82 * r, .05 * r), (.62 * r, -.6 * r), (.24 * r, -1.0 * r), (.02, -1.9 * r)], light, 9, tuple(at), m, 60), 'g')]
    P = []
    for i in range(n): a = (i + .5) / n * math.tau + math.pi / 2; D = m @ Vector((math.cos(a), 0, math.sin(a))); P.append((at + m @ UP * 1.25 * r + D * .1 * r, D * .95 - (m @ UP) * .72, D + m @ UP, 1.75 * r, 1.15 * r, -.3, 0, .22))
    o.append((locks(P, [glass], 60), 'm')); o += [(ball(W(s * .3, .08, -.72), (.12 * r, .2 * r, .1 * r), INK, m, 1), 'm') for s in (1, -1)]
    if cap: o.append((lathe([(.02, 1.7 * r), (.2 * r, 1.55 * r), (.4 * r, 1.12 * r), (.02, 1.0 * r)], cap, 7, tuple(at), m, 30), 'm'))
    return o
def almond(C, m, w, h, col, colL=None, pit=INK, slit=True, flip=1):
    """A long calm eye in a dark socket, looking along m's -z, its outer corner higher."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); O = lambda k: [(-w * k, -.34 * h * k), (-.45 * w * k, -.86 * h * k), (.2 * w * k, -.8 * h * k), (.75 * w * k, -.1 * h * k), (w * k, .72 * h * k), (.2 * w * k, .8 * h * k), (-.55 * w * k, .42 * h * k)]
    o = [(plate(O(1.26), .3, pit, m, W(0)), 'm'), (plate(O(1), .3, col, m, W(-.13)), 'g')]
    if colL: o.append((plate(O(.52), .3, colL, m, W(-.22)), 'g'))
    if slit: o.append((plate([(-.1 * w, -.5 * h), (.1 * w, -.5 * h), (.13 * w, 0), (.1 * w, .5 * h), (-.1 * w, .5 * h), (-.13 * w, 0)], .16, pit, m, W(-.36 if colL else -.28)), 'm'))
    return o
def toes(a, sg, F_, dirs, L, r, col, tip, h=.7):
    """Claws round a foot at F_ (on the ground)."""
    F_ = Vector(F_)
    for d in dirs:
        d = Vector((d[0], 0, d[1])).normalized(); a.add(sg, tube([F_ + UP * h * 1.2, F_ + d * L * .5 + UP * h * 1.1, F_ + d * L * .82 + UP * h * .5], [r, r * .9, r * .6], col, 6, 4)); a.add(sg, tube([F_ + d * L * .74 + UP * h * .7, F_ + d * L * 1.1 + UP * h * .55, F_ + d * L * 1.42 + UP * .06], [r * .72, r * .5, .03], tip, 5, 4))
def flat(T, mt='m'):
    """Shapes, (shape, material) pairs and lists of either -> one list of pairs."""
    if isinstance(T, Shape): return [(T, mt)]
    if isinstance(T, tuple) and len(T) == 2 and isinstance(T[1], str): return [T]
    return [x for t in T for x in flat(t, mt)]
def one(a, sg, *T, mt='m'): [a.add(sg, s, q) for s, q in flat(T, mt)]
def two(a, sg, *T, mt='m'): [a.add2(sg, s, q) for s, q in flat(T, mt)]
def head_of(a, sg, M, at, k):
    """Adds things modelled lying along -z to a head: H = both sides of that head, X = as it is."""
    f = lambda sh: moved(sh, M, at, k)
    def H(*T, mt='m'): [a.add(sg, f(x), q) for s, q in flat(T, mt) for x in (s, mirror(s))]
    def X(*T, mt='m'): [a.add(sg, f(s), q) for s, q in flat(T, mt)]
    return H, X
def paint(name, a, hh, views='fhqs', wide=1.0): return view(name, a, hh, views, BG, wide=wide)
def tried(out, sizes):
    """`-- try Name [views]` draws one large and quickly, and that is all then."""
    import subprocess
    if 'try' in sys.argv:
        ar = sys.argv[sys.argv.index('try') + 1:]; v = next((x for x in ar if x not in out), 'fhqs')
        for k in [x for x in ar if x in out]: T = paint(k, out[k], sizes[k], v); subprocess.run(['magick', 'montage', *T, '-tile', '2x', '-geometry', '620x+3+3', '-quality', '88', str(ROOT / f'.tmp/try_{k}.jpg')])
        sys.exit()

# ---- mirrors
def cut(P, a, b):
    """A flat outline cut by the line a x + b y = 1 side of it: (what lies above, what lies below); a, b = a point on the line and its upward normal."""
    up, dn = [], []
    for p, q in zip(P, P[1:] + P[:1]):
        d, e = (Vector(p) - a).dot(b), (Vector(q) - a).dot(b); (up if d >= 0 else dn).append(Vector(p))
        if d * e < 0: x = Vector(p).lerp(Vector(q), d / (d - e)); up.append(x); dn.append(x)
    return up, dn
MIRT = (_t('#a8a8cc', '#dcd8f0'), _t('#c8c4e0', '#f8f4fc'), _t('#7c84b8', '#b0b8e0'), _t('#101638', '#28346c'), _t('#0c4860', '#1c7c8c'), _t('#208890', '#54c4bc'))
def pane(P, look, light=VIO, h=0.0, tilt=0.0, rim=.32, th=.3, seed=1, back=None, facets=True):
    """A sheet of mirror through the points P (a convex outline, nearly flat), which looks towards `look`: in every facet of it hangs the horizon of this world, each at another height. A burning edge runs round it."""
    P = [Vector(p) for p in P]; c = sum(P, Vector()) / len(P); L = Vector(look).normalized(); n = sum(((P[i] - c).cross(P[(i + 1) % len(P)] - c) for i in range(len(P))), Vector()).normalized(); n = n if n.dot(L) > 0 else -n
    u = UP - n * n.y; u = u.normalized(); s = u.cross(n); q = random.Random(seed); F = [[] for _ in MIRT]; R_ = []; I = [p + (c - p).normalized() * rim * 1.5 for p in P]; H = max(p.dot(u) for p in P) - min(p.dot(u) for p in P); f = lambda O, d: facing([v + n * d for v in O], n)
    k = q.randrange(len(I)); J = I[k:] + I[:k]; T = [J] if not facets else [[J[0], J[1], J[2]], [J[0], J[2]] + J[3:]] if len(J) > 3 else [J]
    for t in T:
        a = math.radians(tilt + q.uniform(-24, 24)); m = (u * math.cos(a) + s * math.sin(a)); o = c + u * (h + q.uniform(-.16, .16)) * H; rest = t; e = th / 2 + q.uniform(0, .05)
        for i, d in ((0, .40), (1, .24), (2, .10), (3, -.03), (5, -.14)):
            if len(rest) > 2: up, rest = cut(rest, o + m * d * H, m); len(up) > 2 and F[i].append(f(up, e))
        if len(rest) > 2: F[4].append(f(rest, e))
    for i in range(len(P)): j = (i + 1) % len(P); R_ += [facing([P[i] + n * th * .3, P[j] + n * th * .3, I[j] + n * (th / 2 + .06), I[i] + n * (th / 2 + .06)], n), facing([P[i] - n * th * .3, P[j] - n * th * .3, I[j] - n * (th / 2 + .06), I[i] - n * (th / 2 + .06)], -n), facing([P[i] + n * th * .3, P[j] + n * th * .3, P[j] - n * th * .3, P[i] - n * th * .3], (P[i] + P[j]) / 2 - c)]
    dim = lambda t: (lambda p, n, t=t: tuple(x * q_ for x, q_ in zip(t(p, n), (.30, .36, .72)))); hind = [(_shape([facing([v - n * (th + .1) for v in p_], -n) for p_ in x], dim(t)), 'c') for x, t in zip(F, MIRT) if x] if facets and not back else [(_shape([facing([v - n * th / 2 for v in I], -n)], back or INDD), 'm')]
    return [(_shape(x, t), 'c') for x, t in zip(F, MIRT) if x] + hind + [(_shape(R_, light or CHR), 'g' if light else 'm')]
