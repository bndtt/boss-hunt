"""What everything Off the Map is made of: contour steps, engraved lines, painted lands, compass roses, old-map mountains, trees and waves, brass.
Use after `from kit import *`. Colours are pairs (dark, light); t_(PAIR) turns one into a colour for the ordinary shapes."""
from kit import *
from rail_kit import _t, turn_to, rod, bar, faced, put, adds
from origami_kit import _shape, outward
from circus_kit import surf
from world_kit import Limb
from moor_kit import skin, on_lathe, on_limb, on_quad, _n, _sign, t_
V3 = (0, 0, 1); I3 = Matrix.Identity(3)
PARCH, PARCHD, PARCHL = ('#b48c54', '#f4deae'), ('#8c6434', '#d4a868'), ('#ccaa74', '#fff0cc')
TEAL, TEALD, AQUA = ('#0c4854', '#3ca09c'), ('#08303e', '#226c78'), ('#38888a', '#9cdcc8')
OX, OXD, ROSE = ('#741422', '#d04450'), ('#44101c', '#8e2636'), ('#b0564c', '#f4b094')
MOSS, MOSSL, MOSSD = ('#3e5c22', '#98b450'), ('#6c8830', '#c8d47c'), ('#24401c', '#5c7c34')
GOLD, OCHRE, TERRA = ('#9c5a10', '#ffd260'), ('#a8661c', '#f2ba50'), ('#94401c', '#e88448')
UMBER, STEEL = ('#46281c', '#8e5c3e'), ('#5c6878', '#dce4e8')
INK, INKP = '#2a1622', ('#241420', '#4c3038')
HYPSO = [TEALD, TEAL, AQUA, MOSS, MOSSL, OCHRE, TERRA, OX, PARCH, PARCHL] # the tints of an atlas, from the deep sea to the snow
def P_(c): # a colour for skin(): pair, '#hex' or f(p, n)
    f = t_(c) if isinstance(c, tuple) else c if callable(c) else (lambda p, n, q=rgb(c): q); return lambda p, n, k: f(p, n)

def resize(a, segs, k, at, to):
    """Makes some segments of a finished creature k times as large round `at`, and moves that point to `to`. Colours per face stay."""
    at, to = Vector(at), Vector(to); back = lambda p: tuple((Vector(p) - to) / k + at)
    for sg in segs:
        g = a.segs[sg]; g['pivot'] = tuple(to + (Vector(g['pivot']) - at) * k)
        for L in g['mats'].values():
            for i, sh in enumerate(L):
                for v in sh.bm.verts: v.co = B(to + (Vector(R(v.co)) - at) * k)
                L[i] = n_ = Shape(sh.bm, lambda p, n, f=sh.color: f(back(p), n), sh.hard); n_.pal = [lambda p, n, k_, f=f: f(back(p), n, k_) for f in sh.pal] if sh.pal else None

# ---- engraving: lines that swell where it is dark and run out where it is light
def engraved(S, nu, nv, base, ink=INK, w=None, closed=True, inside=None, to=None, hard=60, a=.5):
    """nv lines running along u on the surface S(u, v). w(u, v) = share of the gap a line fills (0 = none). base = pair or f(i, j) -> pair."""
    sg = _sign(S, inside, to); w = w or (lambda u, v: a); cu = nu if closed else nu + 1; P, F_ = [], []; pal, names = [P_(ink)], {}
    def c_(i, j):
        b = base(i, j) if callable(base) else base
        if b not in names: names[b] = len(pal); pal.append(P_(b))
        return names[b]
    def pt(u, v): P.append(S(u, v)); return len(P) - 1
    G = []
    for i in range(cu):
        u = i / nu; col = [pt(u, 0)]
        for j in range(nv):
            v = (j + .5) / nv; h = max(0, min(.94, w(u, v))) * .5 / nv
            if h < .02 / nv: k = pt(u, v); col += [k, k]
            else: col += [pt(u, v - h), pt(u, v + h)]
        col.append(pt(u, 1)); G.append(col)
    for i in range(nu):
        a_, b_ = G[i], G[(i + 1) % cu]
        for r in range(2 * nv + 1): q = (a_[r], b_[r], b_[r + 1], a_[r + 1]); q = [x for k, x in enumerate(q) if x != q[k - 1]]; (len(set(q)) > 2) and F_.append((tuple(q if sg > 0 else q[::-1]), 0 if r % 2 else c_(i, r // 2)))
    return skin(P, F_, pal, None, hard)
def swap(S): return lambda u, v: S(v, u) # lines along instead of round
def shade(at=.5, most=.62, spread=.34, floor=0.0):
    """Lines only round u = at (0 = -z side for on_lathe, .25 = +x)."""
    return lambda u, v: max(floor, most * max(0, 1 - (min(abs(u - at), 1 - abs(u - at)) / spread) ** 2))

# ---- lands: outlines that nobody has ever sailed round
def coast(seed, r, n=16, rough=.3, sx=1.0, sy=1.0):
    q = random.Random(seed); A = [(q.uniform(0, 6.28), q.uniform(.4, 1)) for _ in range(5)]; o = []
    for i in range(n): a = i / n * math.tau; k = 1 + rough * sum(b * math.sin(a * f + p) / (f ** .7) for f, (p, b) in zip((2, 3, 4, 5, 7), A)); o.append((math.cos(a) * r * k * sx, math.sin(a) * r * k * sy))
    return o
def grow(O, d=0.0, k=1.0):
    cx, cy = sum(p[0] for p in O) / len(O), sum(p[1] for p in O) / len(O); o = []
    for x, y in O: L = math.hypot(x - cx, y - cy) or 1; f = k + d / L; o.append((cx + (x - cx) * f, cy + (y - cy) * f))
    return o
def shifted(O, dx, dy): return [(x + dx, y + dy) for x, y in O]
def lay(M, O, col, lift=.12, fine=1.2, skirt=.3):
    """A sheet with outline O laid on a surface; M(x, y) -> (point, normal)."""
    flat = bmesh.new(); f0 = flat.faces.new([flat.verts.new((x, y, 0)) for x, y in O]); bmesh.ops.triangulate(flat, faces=[f0])
    for _ in range(4):
        L = [e for e in flat.edges if e.calc_length() > fine]
        if not L: break
        bmesh.ops.subdivide_edges(flat, edges=L, cuts=1); bmesh.ops.triangulate(flat, faces=flat.faces)
    bm = bmesh.new(); top, low = {}, {}
    for v in flat.verts: p, n = M(v.co.x, v.co.y); top[v] = bm.verts.new(B(p + n * lift)); low[v] = (p - n * skirt, n)
    for f in flat.faces:
        nf = bm.faces.new([top[v] for v in f.verts]); nf.normal_update()
        if nf.normal.dot(B(low[f.verts[0]][1])) < 0: nf.normal_flip()
    down = {}
    for e in flat.edges:
        if len(e.link_faces) == 1:
            for v in e.verts:
                if v not in down: down[v] = bm.verts.new(B(low[v][0]))
            a, b = e.verts; nf = bm.faces.new((top[a], top[b], down[b], down[a])); nf.normal_update(); c = e.link_faces[0].calc_center_median(); m = sum((top[v].co for v in e.link_faces[0].verts), Vector()) / 3
            if nf.normal.dot((top[a].co + top[b].co) / 2 - m) < 0: nf.normal_flip()
    return Shape(bm, t_(col) if isinstance(col, tuple) else col, 45)
def country(M, O, cols, lift=.1, rim=.16, ink=INKP, fine=1.2, inner=.56):
    """A land with its coast line; more than one colour = highlands in contour steps."""
    o = [lay(M, grow(O, rim), ink, lift, fine)]
    for i, c in enumerate(cols): o.append(lay(M, grow(O, 0, inner ** i), c, lift + lift * (i + 1), fine * 1.3))
    return o
def on_ball(c, r, d, turn=0.0):
    """Mapping for lay(): a flat sheet wrapped round a ball, its middle towards d."""
    c, d = Vector(c), Vector(d).normalized(); s = d.cross(Vector((0, 1, .02))).normalized(); t = s.cross(d).normalized(); ca, sa = math.cos(turn), math.sin(turn); s, t = s * ca + t * sa, t * ca - s * sa
    def M(x, y): L = math.hypot(x, y); n = d if L < 1e-6 else d * math.cos(L / r) + (s * x + t * y) / L * math.sin(L / r); return c + n * r, n
    return M
def on_skin(S, u0, v0, U, V, sg=1): # a flat sheet on S(u, v), its middle at (u0, v0); U, V = studs once round and from end to end
    return lambda x, y: (S(u0 + x / U, max(0, min(1, v0 + y / V))), _n(S, (u0 + x / U), max(.01, min(.99, v0 + y / V)), sg))
def on_flat(at, m=I3): at = Vector(at); n = m @ Vector((0, 1, 0)); return lambda x, y: (at + m @ Vector((x, 0, y)), n)

# ---- contour steps
def steps_(L, cols, lip, lipc, bottom=False, hard=50, lipout=.12):
    """L = [(outline [(x, z)...], y0, y1)...] from below, all with as many points: walls, treads, and a line along every edge."""
    P, F_ = [], []; n = len(L[0][0]); pal = [P_(c) for c in cols] + [P_(lipc)]; R_ = []
    def ring_(O, y): P.extend(Vector((x, y, z)) for x, z in O); return len(P) - n
    for k, (O, y0, y1) in enumerate(L):
        a = ring_(O, y0); c = k % len(cols); E = [(a, c)]
        if lip: b = ring_(O, y1 - lip); b2 = ring_(grow(O, lipout), y1 - lip); t = ring_(grow(O, lipout), y1); R_.append(((a, b), c)); R_.append(((b, b2), len(cols))); R_.append(((b2, t), len(cols)))
        else: t = ring_(O, y1); R_.append(((a, t), c))
        if k + 1 < len(L): i_ = ring_(grow(L[k + 1][0], -.02), y1); R_.append(((t, i_), min(k, 99) % len(cols)))
        else: F_.append((tuple(t + j for j in range(n)), c))
        if bottom and k == 0: F_.append((tuple(a + j for j in range(n))[::-1], c))
    for (a, b), c in R_:
        for j in range(n): F_.append(((a + j, a + (j + 1) % n, b + (j + 1) % n, b + j), c))
    s = skin(P, F_, pal, None, hard); bmesh.ops.triangulate(s.bm, faces=[f for f in s.bm.faces if len(f.verts) > 4]); _up(s.bm, L); return s
def _up(bm, L): # the top must look up
    y = max(v.co.z for v in bm.verts); top = [f for f in bm.faces if all(abs(v.co.z - y) < 1e-5 for v in f.verts)]; bm.normal_update()
    if sum(f.normal.z for f in top) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update()
def contours(at, rx, rz, h, levels, seed=1, n=18, rough=.16, prof=None, lean=(0, 0), y0=0.0, top=.16):
    """Outlines of a hill, one inside the other: [(outline, y0, y1)...] for steps_() and wires()."""
    q = random.Random(seed); A = [(q.uniform(0, 6.28), q.uniform(-2.2, 2.2), q.uniform(.45, 1)) for _ in range(4)]; at = Vector(at); prof = prof or (lambda t: 1 - (1 - top) * t ** .85); L, last = [], None
    for k in range(levels):
        t = k / max(1, levels - 1); K = []
        for i in range(n): a = i / n * math.tau; f = prof(t) * (1 + rough * sum(b * math.sin(a * (j + 2) + p + d * t) / (j + 1.4) ** .6 for j, (p, d, b) in enumerate(A))); K.append(min(f, last[i] - .05) if last else f)
        K = [max(.04, x) for x in K]; last = K; L.append(([(at.x + lean[0] * t + math.sin(i / n * math.tau) * rx * K[i], at.z + lean[1] * t - math.cos(i / n * math.tau) * rz * K[i]) for i in range(n)], at.y + (y0 if k == 0 else h * k / levels), at.y + h * (k + 1) / levels))
    return L
def hill(at, rx, rz, h, levels, cols, seed=1, n=18, rough=.16, lip=.2, lipc=GOLD, **kw): return steps_(contours(at, rx, rz, h, levels, seed, n, rough, **kw), cols, lip, lipc)
def wires(L, r, col, seg=4, only=None): # the same hill, before anybody has coloured it in
    return [tube([(x, y1, z) for x, z in O + O[:1]], [r] * 3, t_(col) if isinstance(col, tuple) else col, seg, len(O), 1, (0, 1, 0), 80) for k, (O, y0, y1) in enumerate(L) if only is None or k in only]
def slices(shape, step, cols, size=2.4, m=None, lo=None, lip=0.0, lipc=GOLD, most=40, at=(0, 0, 0)):
    """Any closed shape cut into contour steps along m's y, like a model of a mountain glued from card. cols = pairs, or f(k, share of the height) -> pair."""
    m = m or I3; inv = m.inverted(); at = Vector(at); src = bmesh.new(); me = bpy.data.meshes.new('x'); shape.bm.to_mesh(me); src.from_mesh(me); bpy.data.meshes.remove(me)
    for v in src.verts: v.co = B(inv @ (Vector(R(v.co)) - at))
    ys = [v.co.z for v in src.verts]; y0 = min(ys) if lo is None else lo; N = max(1, int(round((max(ys) - y0) / step))); step = (max(ys) - y0) / N; out = []
    for k in range(N):
        y = y0 + (k + .5) * step; b = src.copy(); g = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(0, 0, y), plane_no=(0, 0, 1)); E = [e for e in g['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]; nb = {}
        for e in E:
            for v in e.verts: nb.setdefault(v, []).append(e.other_vert(v))
        seen = set()
        for v0 in list(nb):
            if v0 in seen: continue
            loop, v, last = [], v0, None
            while v and v not in seen: seen.add(v); loop.append(Vector(R(v.co))); nx = [w for w in nb[v] if w is not last and w not in seen]; last, v = v, nx[0] if nx else None
            if len(loop) < 4: continue
            D = [0]
            for p, q_ in zip(loop, loop[1:] + loop[:1]): D.append(D[-1] + (q_ - p).length)
            c = max(6, min(most, int(D[-1] / size))); O = []; j = 0
            if D[-1] < size * 1.2: continue
            for i in range(c):
                d = D[-1] * i / c
                while D[j + 1] < d: j += 1
                f = (d - D[j]) / max(1e-6, D[j + 1] - D[j]); p = loop[j].lerp(loop[(j + 1) % len(loop)], f); O.append((p.x, p.z))
            if sum(a_[0] * b_[1] - b_[0] * a_[1] for a_, b_ in zip(O, O[1:] + O[:1])) > 0: O = O[::-1]
            a0, a1 = y - step / 2 - .02, y + step / 2; bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); bm.verts.layers.float.new('k'); R_ = [(O, a0)] + ([(O, a1 - lip), (grow(O, lip * .7), a1 - lip), (grow(O, lip * .7), a1)] if lip else [(O, a1)]); V = [[bm.verts.new(B(at + m @ Vector((x, yy, z)))) for x, z in o] for o, yy in R_]
            for r, (p_, q_) in enumerate(zip(V, V[1:])):
                for i in range(c): bm.faces.new((p_[i], p_[(i + 1) % c], q_[(i + 1) % c], q_[i]))[fl] = 1 if r and lip else 0
            bm.faces.new(V[-1]); bm.faces.new(V[0][::-1]); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
            if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
            col = cols(k, (y - y0) / (step * N)) if callable(cols) else cols[k % len(cols)]; s = Shape(bm, t_(col), 50); s.pal = [P_(col), P_(lipc)]; out.append(s)
        b.free()
    return out

# ---- the drawings on it
def rose(at, r, m=None, cols=((GOLD, OXD), (AQUA, TEALD)), small=(PARCH, UMBER), thick=.1, inner=.2, back=True):
    """A compass rose looking along m's -z: every point half light, half dark. Four long points, four middling, eight small behind."""
    at, m = Vector(at), m or I3; o = []
    def pts(n, a0, r1, r0, z, pair_):
        L, D = [], []
        for i in range(n):
            a = a0 + i / n * math.tau; T = Vector((math.sin(a) * r1, math.cos(a) * r1, 0)); w = math.pi / n if n > 4 else math.pi / 4; Q = [Vector((math.sin(a + s * w) * r0, math.cos(a + s * w) * r0, 0)) for s in (1, -1)]; C = Vector((0, 0, -z)); e = Vector((0, 0, z * .15))
            for s, G in ((0, L), (1, D)):
                f = [T, Q[s], C] if s else [T, C, Q[s]]; G.append([at + m @ (p + (e * -1 if p is not C else e * 0)) for p in f])
                if back: G.append([at + m @ (Vector((p.x, p.y, -p.z)) + (e if p is not C else e * 0)) for p in f][::-1])
        return [_shape(outward(L, at) if back else face_(L, m), t_(pair_[0])), _shape(outward(D, at) if back else face_(D, m), t_(pair_[1]))]
    if small: o += pts(8, math.pi / 8, r * .5, r * inner * 1.1, r * thick * .5, small)
    o += pts(4, math.pi / 4, r * .72, r * inner * 1.15, r * thick * .8, cols[1]) + pts(4, 0, r, r * inner, r * thick * 1.3, cols[0]); return o
def face_(polys, m): # everything towards m's -z
    d = m @ Vector((0, 0, -1)); o = []
    for p in polys: n = (p[1] - p[0]).cross(p[2] - p[0]); o.append(p if n.dot(d) > 0 else p[::-1])
    return o
def peak(at, h, w, col=PARCH, dark=PARCHD, seed=1, d=None, lines=5, ink=('#54302a', '#86564a'), snow=None, back=True, turn=0, light=0.0):
    """One of the little pointed mountains of an old map: a light side, a side in lines, a crooked ridge between them."""
    q = random.Random(seed); at = Vector(at); d = d or w * .8; m = rot(0, turn, 0); j = lambda k: q.uniform(-k, k); T = Vector((w * .08 + j(.08) * w, h, 0)); N = 4
    def side(x, kx, ky): return [Vector((x, 0, 0)), Vector((x * (.62 + kx), h * (.36 + ky), 0)), Vector((x * .26 + j(.05) * w, h * .74, 0)), T]
    A_, B_ = side(-w, j(.08), j(.05)), side(w, j(.08), j(.05)); o = []
    for s in ((-1, 1) if back else (-1,)):
        C_ = [Vector((w * .16, 0, s * d)), Vector((-w * .12, h * .33, s * d * .62)), Vector((w * .14, h * .66, s * d * .3)), T]; 
        lerp = lambda L, v: L[min(2, int(v * 3))].lerp(L[min(2, int(v * 3)) + 1], v * 3 - min(2, int(v * 3)))
        o.append(engraved(lambda u, v, C=C_: at + m @ lerp(A_, v).lerp(lerp(C, v), u), 2 if light else 1, lines, col, ink, lambda u, v: light * u, False, None, tuple(m @ Vector((-.5, .3, s))), 20)); o.append(engraved(lambda u, v, C=C_: at + m @ lerp(B_, v).lerp(lerp(C, v), 1 - u), 3, lines, dark, ink, lambda u, v: (0, .36, .32, .1)[int(round(u * 3))], False, None, tuple(m @ Vector((.5, .3, s))), 20))
    if snow: o.append(lathe([(w * .21, 0), (w * .13, h * .13), (.02, h * .25)], t_(snow), 6, tuple(at + m @ (T - Vector((0, h * .225, 0)))), m, 20))
    return o
def tree(at, h, r, col=MOSS, seed=1, trunk=UMBER, nu=9, nv=5, ink=INKP, lobes=2):
    """A tree as engravers drew them: a cloud on a stick, dark on one side."""
    q = random.Random(seed); at = Vector(at); o = [tube([at, at + Vector((r * .08, h * .5, 0)), at + Vector((0, h * .75, 0))], [r * .2, r * .13, r * .1], t_(trunk), 5, 2, 1, V3)]
    for i in range(lobes):
        k = 1 - .3 * i; c = at + Vector((q.uniform(-.2, .2) * r, h - r * (1.05 - .62 * i * 1.5) * 1.0, 0)); f = q.uniform(0, 6); o.append(engraved(on_lathe([(.05 * r, -.72 * r * k), (.78 * r * k, -.5 * r * k), (1.0 * r * k, .0), (.72 * r * k, .55 * r * k), (.04 * r, .82 * r * k)], tuple(c), None, 0, 360, lambda a, v, f=f: 1 + .1 * math.sin(a * 5 + f + v * 4)), nu, nv, col, ink, shade(.25, .46, .27)))
    return o
def crest(at, L, h, m=None, col=TEAL, line=PARCH, r=None, nl=5, n=9, flat=.55, w=.3):
    """An engraved wave: runs along m's x, climbs and rolls over at +x. Lines run with it."""
    at, m = Vector(at), m or I3; r = r or h * .26; P = [(-.62, 0), (-.3, .2), (0, .66), (.22, .95), (.4, .9), (.46, .66), (.34, .52), (.24, .62)]; LB = Limb([at + m @ Vector((x * L, y * h, 0)) for x, y in P], [r * .3, r * .95, r * 1.1, r * .95, r * .75, r * .55, r * .38, r * .2], tuple(m @ Vector((0, 0, 1))), flat)
    return along_lines(LB, nl, n, col, line, w)
def along_lines(LB, nl, n, col, line, w, u0=0.0, u1=1.0, k=1.0):
    """A limb with lines running along it, closed all round."""
    P, F_ = [], []; m_ = 2 * nl
    for i in range(n + 1):
        u = u0 + (u1 - u0) * i / n; _, s, o = LB.frame(u); r = LB.r(u) * k; c = LB.pos(u); e = min(1, 4 * i / n + .15, 4 * (1 - i / n) + .15) * w
        for j in range(nl):
            for d in (-e, e): a = (j + d) / nl * math.tau; P.append(c + s * math.cos(a) * r + o * math.sin(a) * r * LB.flat)
    for i in range(n):
        for j in range(m_): a, b = i * m_ + j, i * m_ + (j + 1) % m_; F_.append(((a, b, b + m_, a + m_), 0 if j % 2 else 1))
    F_ += [(tuple(range(m_))[::-1], 0), (tuple(n * m_ + j for j in range(m_)), 0)]; s = skin(P, F_, [P_(col), P_(line)], None, 70); bmesh.ops.triangulate(s.bm, faces=[f for f in s.bm.faces if len(f.verts) > 4])
    if s.bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces); s.bm.normal_update()
    return s
def scalebar(p0, p1, w, n, a=INKP, b=PARCH, h=None, up=None):
    """The edge of every chart: one dark, one light."""
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); L = (p1 - p0).length / n; s = d.cross(Vector(up or ((0, 0, 1) if abs(d.y) > .9 else (0, 1, 0)))).normalized(); m = Matrix((s, d, s.cross(d))).transposed(); return [box(tuple(p0 + d * L * (i + .5)), (w, L * 1.001, h or w), t_(b if i % 2 else a), m) for i in range(n)]
def gull(at, w, m=None, col=INK, th=.12):
    """A bird far away: two strokes, seen from both sides."""
    at, m = Vector(at), m or I3; P = lambda x, y: at + m @ Vector((x * w, y * w, 0)); F_ = []
    for q in (1, -1): f = [P(0, 0), P(q * .5, .28), P(q, .1), P(q * .5, .1)]; F_ += [f, f[::-1]]
    return _shape(F_, col)
# ---- the engraved sea: a crest that has just started to roll over, x from 0 to 1 and y from 0 to 1
CR = [(-.02, 0), (0, .3), (.2, .36), (.42, .54), (.6, .82), (.74, .98), (.9, 1.0), (1.03, .88), (1.05, .72), (.97, .62), (.89, .68), (.93, .78), (.84, .8), (.78, .66), (.82, .46), (.92, .34), (1.02, .3), (1.02, 0)]
CL = [[(.08, .22), (.3, .3), (.48, .46), (.62, .66), (.7, .78)], [(.3, .14), (.5, .24), (.63, .4), (.7, .56)]]
def billow(M, x0, w, h, col=TEAL, line=PARCHL, lw=.1, lift=.25, fine=3, both=True, edge=True):
    """One crest on a mapping M(x, y) -> (point, normal), between x0 and x0 + w. The edge is a line too."""
    F = lambda x, y: (x0 + x * w, y * h); N = (lambda x, y: (lambda q: (q[0], -q[1]))(M(x, y))); O = [F(*p) for p in CR]; o = [lay(m_, O, col, lift, fine, lift * .1) for m_ in ((M, N) if both else (M,))]
    def L(P, r, s=1): Q = [M(*F(*p)) for p in P]; return tube([p + n * s * lift for p, n in Q], [r * .5, r, r, r * .4], t_(line), 3, len(P) + 2, 1, tuple(Q[1][1]), 80)
    o += [L(P, lw, s) for P in CL for s in ((1, -1) if both else (1,))]
    if edge: Q = [M(*F(*p)) for p in CR[1:14]]; o.append(tube([p for p, n in Q], [lw * 1.2, lift * 1.5, lift * 1.6, lift * 1.4, lw], t_(line), 3, 11, 1, tuple(Q[5][1]), 80))
    return o
def on_oval(at, rx, rz, out=.0): # x = degrees round, y = height; the waves lean out a little
    at = Vector(at)
    def M(x, y): a = math.radians(x); n = Vector((math.sin(a) * rz, 0, -math.cos(a) * rx)).normalized(); return at + Vector((math.sin(a) * rx, y, -math.cos(a) * rz)) + n * y * out, n
    return M
def sea_ring(at, rx, rz, h, n, col=TEAL, line=PARCHL, a0=0, out=.12, lw=.1, lift=.25, vary=.18, fine=30, seed=1):
    q = random.Random(seed); w = 360 / n; M = on_oval(at, rx, rz, out); return [s for i in range(n) for s in billow(M, a0 + i * w, w, h * q.uniform(1 - vary, 1 + vary), col, line, lw, lift, fine)]
def on_wall(at, m=I3): at = Vector(at); n = m @ Vector((0, 0, -1)); return lambda x, y: (at + m @ Vector((x, y, 0)), n)
