"""What everything on Wyrmspine is made of: old bone, gold in its cracks, cut glass, barred feathers, wild roses, forged iron, silk, wings with the sun behind them. Use after `from kit import *`."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from crimson_kit import blade, cloth, gust
from eden_kit import armor
from trench_kit import belly, skin_, ring_at, out_at, glare, fang, plate_, veins, organs, flank, fin, MB
from xeno_kit import enamel, flat, one, two, head_of, toes, scythe
from sculpt import loft, along
BG = (.36, .33, .27)
BONE, BONEL, BONED = _t('#6c5c44', '#c4b08c'), _t('#8c7a5c', '#dccca8'), _t('#443a34', '#8c7c64')
GLD, GLDL, GLDD = _t('#7c4408', '#dc9c34'), _t('#a86410', '#f0c060'), _t('#4c2c0c', '#9c6820')
INK = '#0c0a14'
HOT, HOTL, HOTD = '#d85c08', '#f0a028', '#9c2c08'          # fire under a skin: middle, core, edge

def glass(deep, mid, lit, spark, f=.55):
    """Cut glass: every facet is one of four tones, by where it looks; a little of the next colour runs through each."""
    C = [rgb(x) for x in (deep, mid, lit, spark)]; L = Vector((-.34, .78, -.52)).normalized()
    def t(p, n, u=.5):
        d = Vector(n).dot(L) + .16 * math.sin(p[0] * f + p[1] * .8 * f + p[2] * f + 5 * n[0]); k = 0 if d < -.25 else 1 if d < .28 else 2 if d < .74 else 3
        return mix(C[k], C[min(3, k + 1)], .30 * u + .12 * math.sin(p[1] * f * 2))
    return t
def shard(p, d, L, r, col, seg=5, k=.24, turn=0): # a grown crystal: a prism that ends in a point
    p, d = Vector(p), Vector(d).normalized(); return lathe([(r * .55, -L * .05), (r, L * k), (r * .84, L * .7), (.015, L)], col, seg, tuple(p), turn_to(d) @ rot(0, turn, 0), 8)
def lance(p, d, L, w, f, cols, th=.3, wide=.62, edge=None):
    """A long blade of glass seen from both sides: a kite with a ridge, one half lighter, a rim that may burn. f = where its front looks. [(shape, material)...]"""
    p, d, f = Vector(p), Vector(d).normalized(), Vector(f); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); at = lambda x, y, z=0: p + d * y * L + s * x * w * .5 + f * z; F = [[], [], []]; E = []
    O = [(.10, 0), (.62, wide * .55), (1.0, wide), (0, 1)]
    for z in (1, -1):
        for q in (1, -1):
            for (x0, y0), (x1, y1) in zip(O, O[1:]):
                h0, h1 = th * (1 - .55 * y0) * z, th * (1 - .9 * y1) * z; c = F[0 if q * z > 0 else 1]; c.append(facing([at(0, y0, h0), at(q * x0 * .72, y0, h0 * .62), at(q * x1 * .72, y1, h1 * .62)] + ([at(0, y1, h1)] if x1 else []), f * z)) if x1 else c.append(facing([at(0, y0, h0), at(q * x0 * .72, y0, h0 * .62), at(0, y1, 0)], f * z))
                r = facing([at(q * x0 * .72, y0, h0 * .62), at(q * x0, y0, 0), at(q * x1, y1, 0)] + ([at(q * x1 * .72, y1, h1 * .62)] if x1 else []), f * z); (E if edge and q > 0 else F[2]).append(r)
    return [(_shape(a, c), 'c') for a, c in zip(F, cols) if a] + ([(_shape(E, edge), 'g')] if edge else [])

def vane(p, d, L, w, f, cols, bars=(0, 1, 0, 1, 2), bend=0.0, th=.06, sweep=.0):
    """A broad feather with bars across it, seen from both sides, 8 triangles a bar: bars = number of the tone from quill to tip. bend = how far the tip leans back, sweep = sideways."""
    p, d, f = Vector(p), Vector(d).normalized(), Vector(f); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); n = len(bars); W = lambda y: (.26 + .74 * smooth(0, .3, y)) * (1 if y < .66 else max(0, 1 - ((y - .66) / .35) ** 1.5) * .97 + .03); F = {}
    at = lambda x, y, z: p + d * y * L + s * (x * w * .5 * W(y) + sweep * L * y * y) + f * (z - bend * L * y * y)
    for i, c in enumerate(bars):
        y0, y1 = i / n, (i + 1) / n
        for z in (1, -1):
            for q in (1, -1): F.setdefault(c, []).append(facing([at(0, y0, th * z * 2), at(q, y0, -.0), at(q, y1 if i < n - 1 else .985, 0), at(0, y1, th * z * 2)], f * z))
    return [_shape(a, cols[c]) for c, a in F.items()]

def wild(at, n, r, cols, turn=0, cup=.35, count=5, heart='#d89018'):
    """A wild rose: five heart-shaped petals, two tones each, and a small golden heart; 50 triangles. cols = (petal, back)."""
    at, n = Vector(at), Vector(n).normalized(); u = n.orthogonal().normalized(); u = Matrix.Rotation(math.radians(turn), 3, n) @ u; v = n.cross(u); F, G, E = [], [], []
    for i in range(count):
        a = i / count * math.tau; P = lambda b, k, h: at + (u * math.cos(a + b) + v * math.sin(a + b)) * r * k + n * r * h; c0, l0, r0, l1, r1, t = P(0, .12, 0), P(-.60, .52, cup * .30), P(.60, .52, cup * .30), P(-.46, 1.0, cup), P(.46, 1.0, cup), P(0, .86, cup * .55)
        F += [facing([c0, l0, t, r0], n)]; E += [facing([l0, l1, t], n), facing([t, r1, r0], n)]; G += [facing([c0 - n * r * .06, l0, l1, r1, r0], -n)]
    return [_shape(F, cols[0]), _shape(E, lambda p, m, f=cols[0]: mix(f(p, m), (1, .9, .86), .28)), _shape(G, cols[1]), spike(at - n * r * .06, n, r * .36, r * .22, _t('#8c5008', heart), 5)]
def petal(p, d, L, w, f, cols, cup=.35, curl=.25, notch=.12, nu=4, nv=4, th=.12, wave=0.0):
    """One broad petal from p along d, its front towards f: cup lifts its sides forward, curl bends its tip back. cols = (front, back) as f(p, n, u)."""
    p, d, f = Vector(p), Vector(d).normalized(), Vector(f); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); o = []
    W = lambda u: .30 + .70 * math.sin(math.pi * min(1, .10 + u * .72)) ** .8
    def at(u, x): y = u * (1 - notch * (1 - abs(x)) ** 2 * u ** 3 - .16 * abs(x) ** 3 * u ** 2); return p + d * L * y + s * x * w * .5 * W(u) + f * (cup * w * .5 * x * x * W(u) - curl * L * u ** 3 + wave * math.sin(x * 5 + u * 3) * u)
    for sg, c in ((1, cols[0]), (-1, cols[1])):
        bm = bmesh.new(); kl = bm.verts.layers.float.new('k'); bm.faces.layers.int.new('c'); G = []
        for i in range(nu + 1):
            r = []
            for j in range(nv + 1): q = bm.verts.new(B(at(i / nu, -1 + 2 * j / nv) + f * th * sg * .5)); q[kl] = i / nu; r.append(q)
            G.append(r)
        for a, b in zip(G, G[1:]):
            for j in range(nv): q = [a[j], a[j + 1], b[j + 1], b[j]]; n = (q[1].co - q[0].co).cross(q[2].co - q[0].co); bm.faces.new(q if n.dot(B(f)) * sg > 0 else q[::-1])
        bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); sh = Shape(bm, lambda p, n, c=c: c(p, n, .5), 70); sh.pal = [c]; o.append(sh)
    return o
def horn(P, r0, col, tip, n=12, seg=8, rings=6, to=.6, band=None, up=(0, 0, 1), flat_=1.0):
    """A horn that goes from one tone to another, with growth rings on its lower part. Returns (shapes, its Limb)."""
    P = [Vector(p) for p in P]; R_ = [r0, r0 * .86, r0 * .56, .04]; L = Limb(P, R_, up, flat_, seg); a, b = P[0], (P[-1] - P[0]).length; c = lambda p, n_: mix(col(p, n_), tip(p, n_), smooth(.35, 1.0, (Vector(p) - a).length / b))
    o = [tube(P, R_, c, seg, n, flat_, up, 34)]
    for i in range(rings): u = .06 + (to - .06) * i / max(1, rings - 1); o.append(lathe([(L.r(u) * .9, -r0 * .13), (L.r(u) * 1.16, 0), (L.r(u) * .9, r0 * .13)], band or col, seg, tuple(L.pos(u)), turn_to(L.frame(u)[0], up), 30))
    return o, L
def toe(F_, d, L, r, col, tip, h=1.0, claw_=1.0):
    """One long toe and its claw from the ankle F_ along the ground."""
    F_, d = Vector(F_), Vector((d[0], 0, d[1])).normalized(); return [tube([F_ + UP * r * 1.7 * h, F_ + d * L * .45 + UP * r * 2.0 * h, F_ + d * L * .9 + UP * r * .9], [r, r * 1.05, r * .72], col, 7, 4), tube([F_ + d * L * .8 + UP * r * 1.05, F_ + d * (L + r * 1.5 * claw_) + UP * r * 1.2, F_ + d * (L + r * 3.4 * claw_) + UP * .05], [r * .72, r * .52, .03], tip, 6, 5, 1, (d.z, 0, -d.x + .01), 34)]

def hoist(a, dy, k=1.0):
    """Lifts a finished creature by dy and makes it k times as large, joints and colours too."""
    for g in a.segs.values(): p = g['pivot']; g['pivot'] = (p[0] * k, p[1] * k + dy, p[2] * k); g['mats'] = {m: [moved(x, None, (0, dy, 0), k) for x in S] for m, S in g['mats'].items()}
def paint(name, a, hh, views='fhqs', wide=1.0): return view(name, a, hh, views, BG, wide=wide)
def weigh(a): [print('   ', sg, m, len(S), sum(len(f.verts) - 2 for x in S for f in x.bm.faces)) for sg, g in a.segs.items() for m, S in g['mats'].items()]
def tried(out, sizes):
    """`-- try Name [views]` draws one large and quickly, and that is all then."""
    import subprocess
    if 'weigh' in sys.argv: [weigh(out[k]) for k in sys.argv if k in out]
    if 'try' in sys.argv:
        ar = sys.argv[sys.argv.index('try') + 1:]; v = next((x for x in ar if x not in out), 'fhqs')
        for k in [x for x in ar if x in out]: T = paint(k, out[k], sizes[k], v); subprocess.run(['magick', 'montage', *T, '-tile', '2x', '-geometry', '620x+3+3', '-quality', '88', str(ROOT / f'.tmp/try_{k}.jpg')])
        sys.exit()

# ---- wings with the sun behind them
def sail(A_, B_, cols, nu=6, nv=6, dip=.22, sag=(0, 0, 1.0), tear=None, to=(0, 0, -1), th=.12, u0=0.0, glow=.0):
    """Skin between two bones A_(u) and B_(u): its hem hangs through between them, it sags along `sag`, it is brightest between the bones, where the light comes through. tear(v) = how much of the hem is gone.
    cols = (front, back) as f(p, n, k): k = 0 at the root and along the bones, 1 at the hem."""
    sag, to = Vector(sag), Vector(to); o = []; end = lambda v: 1 - dip * math.sin(math.pi * v) ** .8 - (tear(v) if tear else 0)
    def P(i, j): v = j / nv; e = end(v); u = u0 + (e - u0) * i / nu; return A_(u).lerp(B_(u), v) + sag * math.sin(math.pi * v) * (.35 + .65 * u), min(1, max(0, (u - u0) / (1 - u0)) * .80 + .20 * math.sin(math.pi * v))
    G = [[P(i, j) for j in range(nv + 1)] for i in range(nu + 1)]
    for sg, c in ((1, cols[0]), (-1, cols[1])):
        bm = bmesh.new(); kl = bm.verts.layers.float.new('k'); bm.faces.layers.int.new('c'); V = []
        for r in G:
            V.append([bm.verts.new(B(p + to * th * .5 * sg)) for p, _ in r])
            for v, (_, k) in zip(V[-1], r): v[kl] = k
        for a, b in zip(V, V[1:]):
            for j in range(nv):
                q = [a[j], a[j + 1], b[j + 1], b[j]]; q = [v for i, v in enumerate(q) if (v.co - q[i - 1].co).length > 1e-4]
                if len(q) < 3: continue
                n = (q[1].co - q[0].co).cross(q[-1].co - q[0].co); bm.faces.new(q if n.dot(B(to)) * sg > 0 else q[::-1])
        bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); sh = Shape(bm, lambda p, n, c=c: c(p, n, .5), 70); sh.pal = [c]; o.append(sh)
    return o
def hearth(L, u0, u1, n, a=50, at=0, k=1.06, cols=(BONEL, BONED), gap=lambda u: .3, light=lambda u: HOT, seg=6, lip=.1, vee=.42):
    """Plates across one side of a limb with fire between them: gap(u) = how much of each step stays open, light(u) = its colour. [(shape, material)...]"""
    F, E, G = [], [], {}
    for i in range(n):
        v0, v1 = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n; g = gap((v0 + v1) / 2); w = v0 + (v1 - v0) * g; aa = a(v0) if callable(a) else a
        for j in range(seg):
            q = [(j + x) / seg * 2 - 1 for x in (0, 1)]; A = [math.radians(at + aa * x) for x in q]; W = lambda v, b, kk: ring_at(L, v, b, kk); nr = out_at(L, v0, (A[0] + A[1]) / 2); ar = [-vee * (v1 - v0) * abs(x) ** 1.4 for x in q] if vee > .5 else [vee * (v1 - v0) * x * x for x in q]
            F.append(facing([W(w + ar[0], A[0], k + lip), W(w + ar[1], A[1], k + lip), W(v1 + ar[1], A[1], k), W(v1 + ar[0], A[0], k)], nr)); E.append(facing([W(w + ar[0], A[0], k + lip), W(w + ar[1], A[1], k + lip), W(w + ar[1], A[1], k - .12), W(w + ar[0], A[0], k - .12)], L.pos(v0) - L.pos(v1)))
            if j in (0, seg - 1): b = A[0] if j == 0 else A[1]; x = ar[0] if j == 0 else ar[1]; E.append(facing([W(w + x, b, k + lip), W(v1 + x, b, k), W(v1 + x, b, k - .12), W(w + x, b, k - .12)], out_at(L, v0, b) .cross(L.frame(v0)[0]) * (1 if j else -1)))
            G.setdefault(light((v0 + v1) / 2), []).append(facing([W(v0 + ar[0] - (v1 - v0) * .1, A[0] * .985, k - .012), W(v0 + ar[1] - (v1 - v0) * .1, A[1] * .985, k - .012), W(w + ar[1] + (v1 - v0) * .05, A[1] * .985, k - .012), W(w + ar[0] + (v1 - v0) * .05, A[0] * .985, k - .012)], nr))
    return [(_shape(F, cols[0]), 'm'), (_shape(E, cols[1]), 'm')] + [(_shape(f, c), 'g') for c, f in G.items()]
def fire(a, b, c, d, k=.12): # skin with the sun behind it: four colours from the root to the hem
    a, b, c, d = [rgb(x) for x in (a, b, c, d)]; return lambda p, n, u: tuple(min(1, x * (1 - k / 2 + k * n[1])) for x in (mix(a, b, u / .34) if u < .34 else mix(b, c, (u - .34) / .36) if u < .70 else mix(c, d, (u - .70) / .30)))
def egg(at, h, col, col2, m=None, spots=9, light=None, seed=1, rows=5):
    """A dragon's egg, scaled like a pine cone, tone col below and col2 at the tips; light = its glow between the scales."""
    m, at = m or I3, Vector(at); pr = [(.02, 0), (.30, .04), (.42, .22), (.44, .40), (.36, .64), (.20, .86), (.02, 1.0)]; c = lathe([(r * h, y * h) for r, y in pr], light or col, 12, tuple(at), m, 60); L = Limb([at + m @ Vector((0, y * h, 0)) for y in (0, .22, .42, .64, .84, 1.0)], [.30 * h, .42 * h, .44 * h, .36 * h, .22 * h, .03 * h], tuple(m @ Vector((0, 0, 1))))
    return [(c, 'g' if light else 'm'), (scales(L, .10 if rows < 6 else .0, .90, rows, spots, h * 1.2 / rows, lambda i, j: 0, [lambda p, n, u: mix(col(p, n), col2(p, n), smooth(.2, 1, u))], 0, 360, .06, seed, 1.0, .12, under=False), 'm')]
