"""What everything in Nightspire is made of: black stone, tarnished silver, wrought iron, velvet, shells of cracked stone, pointed arches and rose windows, iron roses, bats, candles. Use after `from kit import *`.
No crosses in any form: windows have upright bars and arcs only, spires end in needles and thorns, roses have six or ten petals."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from trench_kit import fin, MB, both, one, two, fang, head_of, ring_at, out_at, skin_, flank, veins, plate_
from crimson_kit import blade, cloth, skin
from hedge_kit import rose
from sculpt import loft
BG = (.125, .165, .285)
row = lambda y, *p, back=1.6: [(x, y, z) for x, z in p] + [(0, y, back)] # half an outline at one height, from the middle in front round to the back
NSTONE, NSTONED, NSTONEL = _t('#222a40', '#6c7a98'), _t('#141a2c', '#424e6c'), _t('#465270', '#a8b6cc')
ASH, ASHD, ASHL = _t('#4c566c', '#aeb8c8'), _t('#323a50', '#788498'), _t('#78849a', '#d8e0ea')     # weathered stone
SILV, SILVD, SILVL = _t('#4a5670', '#c8d2e0'), _t('#2a344c', '#7c889c'), _t('#8490a8', '#f0f4fa')
WIRE, WIREL = _t('#161c2a', '#5a6680'), _t('#38445c', '#94a2ba')                                     # wrought iron
VELV, VELVL = _t('#10142e', '#4e5a94'), _t('#282e62', '#8490cc')
CLAR, CLARD, CLARL = _t('#5c0c28', '#c02c4c'), _t('#38081c', '#7c1c38'), _t('#8c1838', '#ec5c78')    # crimson cloth, glass and roses
MIDN, MIDND = _t('#142060', '#4460b8'), _t('#0c1438', '#28387c')
GOLDC, GOLDCD = _t('#8c5410', '#f4c050'), _t('#543008', '#ac7420')
CAND, CANDL = '#d87808', '#f0a020'                                                                 # candle light
IVK = _t('#a89878', '#f6ecd4')
NIGHTK = '#080a16'

def crust(shape, n, gap, lift, cols, seed=1, keep=None, crack=.12, glow=None, drop=.9, sink=.12):
    """A shell of broken plates over a finished shape: n cells at least `gap` apart, each lifted, its rim dropping back to the skin. keep(p, n) decides per cell; glow = colour of the light in the cracks. [(shape, material)...]"""
    bm = shape.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); rnd = random.Random(seed); S = [(Vector(p), q) for p, q in scatter(shape, n, gap, seed)]
    K = [keep(p, q) if keep else True for p, q in S]; cell = {}
    for f in bm.faces:
        c = Vector(R(f.calc_center_median())); i = min(range(len(S)), key=lambda i: (S[i][0] - c).length); cell.setdefault(i, []).append(f)
    P, G = [[] for _ in cols], []
    for i, F in cell.items():
        if not K[i]: continue
        c = S[i][0]; h = lift * rnd.uniform(.75, 1.3); ids = set(f.index for f in F); t = i % len(cols)
        def top(v, h=h, c=c): p, nn = Vector(R(v.co)), Vector(R(v.normal)); d = c - p; return p + nn * h + (d.normalized() * min(crack, d.length * .3) if d.length > 1e-6 else d)
        for f in F:
            P[t].append([top(v) for v in f.verts])
            for e in f.edges:
                if any(g.index in ids and g is not f for g in e.link_faces): continue
                a, b = [l.vert for l in f.loops if l.edge is e][0], None
                b = next(v for v in e.verts if v is not a); A, B_ = top(a), top(b); na, nb = Vector(R(a.normal)), Vector(R(b.normal)); a0, b0 = A - na * (h + sink), B_ - nb * (h + sink); P[t].append([B_, A, a0, b0])
                if glow: pa, pb = Vector(R(a.co)), Vector(R(b.co)); nr = na + nb; G.append(facing([pa + na * .04, pb + nb * .04, b0 + nb * (sink + .05), a0 + na * (sink + .05)], nr))
    bm.free(); o = [(_shape(f, c), 'm') for f, c in zip(P, cols) if f]
    if G: o.append((_shape(G, glow), 'g'))
    return o
def lancet(w, h, n=5, k=1.0):
    """Outline of a pointed arch standing on 0, counterclockwise from its lower right corner as seen from +z. k = how pointed."""
    s = h - w * .95 * k; r = [(w / 2 * math.cos(t * math.pi / 2) ** .8 if t < 1 else 0, s + (h - s) * math.sin(t * math.pi / 2) ** 1.15) for t in [i / n for i in range(n + 1)]]
    return [(w / 2, 0)] + r + [(-x, y) for x, y in r[-2::-1]] + [(-w / 2, 0)]
def glass(at, m, w, h, col, frame=SILVD, t=None, depth=.3, bars=1, mat='g', n=4, back=False):
    """A pointed window looking along m's -z: frame, one pane or several strips of colour, upright bars and a round eye in its tip."""
    at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); t = t or w * .13; O = lancet(w, h, n); X = [(x * (1 + 2 * t / w), y * (1 + t * 1.3 / h) - (t if y == 0 else 0)) for x, y in O]; nz = m @ Vector((0, 0, -1)); F = []
    for i in range(len(O) - 1): j = i + 1; F += [facing([W(*O[i], -depth), W(*O[j], -depth), W(*X[j], -depth), W(*X[i], -depth)], nz), facing([W(*X[i], -depth), W(*X[j], -depth), W(*X[j], .02), W(*X[i], .02)], m @ Vector((X[i][0] + X[j][0], (X[i][1] + X[j][1]) - h, 0)))]
    F.append(facing([W(*X[0], -depth), W(*X[-1], -depth), W(O[-1][0], 0, -depth), W(O[0][0], 0, -depth)], nz))
    for i in range(bars): x = -w / 2 + w * (i + 1) / (bars + 1); y = h - w * .5 - abs(x) * .9; F.append(facing([W(x - t * .3, 0, -depth * .8), W(x + t * .3, 0, -depth * .8), W(x + t * .3, y, -depth * .8), W(x - t * .3, y, -depth * .8)], nz))
    o = [(_shape(F, frame), 'm')]; C = col if isinstance(col, (list, tuple)) else [col]; k = len(C)
    if k == 1: o.append((_shape([facing([W(x, y, -depth * .3) for x, y in O], nz)], C[0]), mat))
    else:
        yy = lambda x: next((a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(O[1:], O[2:]) if a[0] >= x >= b[0] and a[0] != b[0]), h * .3)
        for q in range(k): x0, x1 = -w / 2 + w * q / k + .001, -w / 2 + w * (q + 1) / k - .001; o.append((_shape([facing([W(x0, 0, -depth * .3), W(x1, 0, -depth * .3), W(x1, yy(x1), -depth * .3), W((x0 + x1) / 2, yy((x0 + x1) / 2), -depth * .3), W(x0, yy(x0), -depth * .3)], nz)], C[q]), mat))
    return o
def rosette(at, m, r, cols, frame=SILVD, n=10, th=.4, mat='g', rim=True, hub=None, rings=2, lead=.12):
    """A rose window looking along m's -z: rounded petals of glass in rings round a flower, never bars that meet at right angles. cols = one colour per ring."""
    at = Vector(at); W = lambda a, q, z: at + m @ Vector((math.sin(a) * q, math.cos(a) * q, z)); nz = m @ Vector((0, 0, -1)); o = []; F = [[] for _ in range(rings + 1)]; R_ = [.24, .56, .92] if rings == 2 else [.34, .92]
    for g in range(rings):
        r0, r1 = R_[g] * r, R_[g + 1] * r
        for i in range(n):
            a = (i + (.5 if g % 2 else 0)) / n * math.tau; d = math.pi / n * (1 - lead); F[g].append(facing([W(a, r0 * 1.12, -th * .5), W(a - d * .62, r0 + (r1 - r0) * .45, -th * .5), W(a - d * .86, r0 + (r1 - r0) * .78, -th * .5), W(a - d * .4, r1 * .98, -th * .5), W(a + d * .4, r1 * .98, -th * .5), W(a + d * .86, r0 + (r1 - r0) * .78, -th * .5), W(a + d * .62, r0 + (r1 - r0) * .45, -th * .5)], nz))
    F[rings] = [facing([W(i / 6 * math.tau, r * .17, -th * .7) for i in range(6)], nz)]
    k = 2 * n; o.append((_shape([facing([W(i / k * math.tau, r, -th * .3) for i in range(k)], nz)], frame), 'm')); o += [(_shape(f, c), mat) for f, c in zip(F, cols)]
    if rim: o.append((ring(r, r * .09, frame, tuple(at + nz * th * .4), m @ rot(90, 0, 0), k, 5), 'm'))
    return o
def bat(at, m, w, col=WIRE, up=.35, back=True, body=True):
    """A bat in flight, w wide, seen from m's -z; its wings lifted by up. 12 to 30 triangles."""
    at = Vector(at); W = lambda x, y, z=0.0: at + m @ Vector((x * w / 2, y * w / 2, z * w / 2)); F = []
    for q in (1, -1):
        L = lambda x, y: (q * x, y + up * x ** 1.3 * (1 if x < .7 else .92)); Q = [[L(.06, .12), L(.42, .26), L(.36, -.24), L(.07, -.2)], [L(.42, .26), L(1.0, .1), L(.7, -.06), L(.36, -.24)]]
        for f in Q:
            V = [W(x, y, -.12 * abs(x)) for x, y in f]; F.append(facing(V, m @ Vector((0, 0, -1))))
            if back: F.append(facing([v + m @ Vector((0, 0, .02 * w)) for v in V], m @ Vector((0, 0, 1))))
    if body: b = [W(0, .3, -.08), W(.1, .1, -.12), W(0, -.34, -.04), W(-.1, .1, -.12)]; F += [facing(b, m @ Vector((0, 0, -1)))] + [facing([W(q * .02, .2, -.1), W(q * .1, .16, -.1), W(q * .1, .42, -.08)], m @ Vector((0, 0, -1))) for q in (1, -1)]
    return _shape(F, col)
def needle(at, h, r, col=NSTONE, m=None, sides=6, crockets=0, tip=SILV, seed=1, collar=True, ball_=True):
    """A slender spire with thorns up its edges and a needle on top."""
    at, m = Vector(at), m or I3; o = [lathe([(.02, 0), (r, 0), (r * .8, h * .16), (r * .42, h * .52), (r * .12, h * .86), (.02, h * .88)], col, sides, tuple(at), m, 24)]
    o.append(lathe([(.02, h * .8), (r * .2, h * .84), (r * .05, h * .88), (.01, h)], tip, 5, tuple(at), m, 24))
    if collar: o.append(lathe([(r * .9, -h * .02), (r * 1.22, 0), (r * 1.05, h * .035), (r * .9, h * .035)], tip, sides, tuple(at), m, 24))
    L = []
    for i in range(crockets):
        u = .2 + .56 * i / max(1, crockets - 1); rr = r * (.75 - u * .72)
        for j in range(sides if sides < 6 else sides // 2): a = (j + .5 * (i % 2)) / (sides if sides < 6 else sides // 2) * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); L.append((at + m @ (d * rr * .9 + UP * h * u), m @ (d + UP * .9), m @ (UP - d * .4), r * .62 * (1.2 - u), r * .34, .2, 0, .5))
    if L: o.append(locks(L, [lambda p, n, u, f=tip: f(p, n)]))
    return o
def candle(at, h, r, col=IVK, flame=True, seg=6): # a candle that has burned for a long time: [(shape, material)...]
    at = Vector(at); o = [(lathe([(.02, 0), (r * 1.25, 0), (r, h * .2), (r * .92, h * .9), (r * .6, h), (.02, h * .92)], col, seg, tuple(at), None, 40), 'm')]
    if flame: o.append((lathe([(.02, 0), (r * .52, r * .9), (r * .3, r * 2.0), (.02, r * 3.4)], CANDL, 5, tuple(at + UP * h), None, 60), 'g'))
    return o
def eye_(C, m, w, h, col, core='#fff4d8', slit=False, socket=NIGHTK):
    """A long angry eye: dark almond, a light in it, a bright middle."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); O = lambda k: [(-w * k, -.1 * h * k), (-.3 * w * k, -h * .55 * k), (.5 * w * k, -.42 * h * k), (w * 1.05 * k, .42 * h * k), (.35 * w * k, .4 * h * k), (-.5 * w * k, .2 * h * k)]
    o = [(plate(O(1.3), .3, socket, m, W(0)), 'm'), (plate(O(1), .3, col, m, W(-.12)), 'g')]
    if core: o.append((plate([(x * .42 + .02 * w, y * .42) for x, y in O(1)], .3, core, m, W(-.2)), 'g'))
    if slit: o.append((plate([(-.07 * w, -.5 * h), (.07 * w, -.5 * h), (.1 * w, 0), (.05 * w, .4 * h), (-.09 * w, .3 * h)], .16, socket, m, W(-.34)), 'm'))
    return o
def view(name, a, hh, views='fsqb', wide=1.0, bg=BG, floor=(.10, .13, .20)):
    """As view() in ragna_kit, on the pale flagstones of Nightspire."""
    a.bake() if not getattr(a, 'meshes', None) else None; V = np.concatenate([m['V'] for m in a.meshes]); print(name, a.tris(), 'tris', len(a.meshes), 'meshes; low', V.min(0).round(1), 'high', V.max(0).round(1))
    for v in views:
        fresh(); a.to_scene(); w = hh * wide; bm = bmesh.new(); bmesh.ops.create_grid(bm, size=400); me = bpy.data.meshes.new('gr'); bm.to_mesh(me); o = bpy.data.objects.new('gr', me); bpy.context.scene.collection.objects.link(o); mt = bpy.data.materials.new('gr'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*floor, 1); me.materials.append(mt); o.location.z = -.02
        cam, at, le = dict(f=((w * .1, 5.5, -w * 1.75 - 6), (0, hh * .5, 0), 40), s=((w * 2.0, hh * .55, -w * .1), (0, hh * .48, 0), 46), q=((w * 1.2, hh * .62, -w * 1.5), (0, hh * .47, 0), 46), l=((-w * 1.2, hh * .5, -w * 1.5), (0, hh * .47, 0), 46), b=((-w * 1.1, hh * .8, w * 1.6), (0, hh * .45, 0), 46), h=((w * .12, 7, -w * 1.5 - 6), (0, hh * .62, -w * .2), 82))[v]
        render(ROOT / f'.tmp/look_{name}_{v}.png', cam, at, lens=le, size=(900, 900), bg=bg, ground=False)
