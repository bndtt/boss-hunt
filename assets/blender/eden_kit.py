"""What everything in Iron Eden is made of: curved plates of ivory armour with a brass rim, dark joints, blades, glowing cores, and what grows on them: moss, ferns, vines, blossom. Use after `from kit import *`."""
from kit import *
from kit import _outward
from rail_kit import _t, grain, turn_to, rod, put, adds
from origami_kit import _shape, outward
from chart_kit import resize
from hedge_kit import Green, leaves, leafy
from world_kit import Limb
V3 = (0, 0, 1); I3 = Matrix.Identity(3); UP = Vector((0, 1, 0)); FW = Vector((0, 0, -1))
IVO, IVOL, IVOD = _t('#7c7268', '#d6c8b0'), _t('#948878', '#e4d6be'), _t('#5a5a62', '#a8a49c')
# the second colour of each machine: (dark, light) for plates that lie side by side
FIRE, SEA, VIOLET = (_t('#84280a', '#e06424'), _t('#a03c10', '#f48440')), (_t('#0c2c60', '#2c6cb4'), _t('#183f7c', '#4c90d0')), (_t('#34186c', '#8450c8'), _t('#482888', '#a474e0'))
CRIM, WOODS, PETROL = (_t('#680c18', '#c42c34'), _t('#841824', '#dc4c48')), (_t('#0c3c2c', '#348058'), _t('#185440', '#549c70')), (_t('#0c2c38', '#2c6c7c'), _t('#184250', '#448c98'))
DARK, DARKL, DARKD = _t('#141c28', '#44566a'), _t('#2a3a4a', '#6c8496'), _t('#0c121c', '#26323f')
BRA, BRAD, BRAL = _t('#7c4408', '#e8ac3c'), _t('#56300a', '#b07c28'), _t('#a8680e', '#ffd070')
BARK, BARKD, BARKL = grain('#43362e', '#96785c', 1.2), grain('#2c2623', '#66513f', 1.2), grain('#6a5442', '#bc9c78', 1.2)
STONE, STONED, STONEL = _t('#4c5c58', '#94a498'), _t('#34443f', '#6c7c70'), _t('#6c7c74', '#b4c0b0')
INK = '#0a1018'
MOSSG = Green('#285c14', '#8cc434', (('#2c6818', '#90c838'), ('#408020', '#b4dc50'), ('#1c4c14', '#64a02c')), 1.4)
WOODG = Green('#10482c', '#54a844', (('#165430', '#5cb04c'), ('#287038', '#88cc58'), ('#0c3c2c', '#348c44')), .5)
JADEG = Green('#0c4c44', '#3ca47c', (('#105850', '#44ac84'), ('#1c7060', '#6ccc98'), ('#083c3c', '#288468')), .5)
ROSED = Green('#6c1444', '#d84c88', (('#781848', '#e05890'), ('#902858', '#f078a4'), ('#5c103c', '#b83c74')), .4)
ROSEP = Green('#c04c78', '#ffb0c8', (('#cc5c88', '#ffbcd0'), ('#dc80a0', '#ffd4e0'), ('#ac4070', '#f490b0')), .4)
ROSEG = Green('#9c2858', '#f478a0', (('#a83060', '#f888ac'), ('#c04878', '#ffb4c8'), ('#841c4c', '#dc5488')), .4)
FERN, FERNL, FERNB = _t('#287020', '#98d83c', .3), _t('#509420', '#c8ec5c', .3), _t('#1c5424', '#5ca83c', .3)
def pet(lo, hi): return _t(lo, hi, .26, .16)
ROSE, ROSEL, WHITEF, YOLK = pet('#d43c78', '#ff9cbc'), pet('#f07ca4', '#ffd4e0'), pet('#ccbccc', '#fff8f0'), pet('#e09808', '#ffe060')

# ---- armour
def _grid(rows, us, vs, lin=False):
    """A patch through rows[i][j] at the parameters us (along i) and vs (along j)."""
    def at(P, t):
        n = len(P) - 1; x = max(0, min(1, t)) * n; k = min(int(x), n - 1); u = x - k; b, c = P[k], P[k + 1]
        if lin or n == 1: return b.lerp(c, u)
        a = P[k - 1] if k else b * 2 - c; d = P[k + 2] if k + 2 <= n else c * 2 - b
        return .5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
    R_ = [[Vector(p) for p in r] for r in rows]; m = len(R_[0]); C = []
    for v in vs: C.append([at(r, v) for r in R_])
    def at_i(P, t):
        n = len(P) - 1; x = max(0, min(1, t)) * n; k = min(int(x), n - 1); u = x - k; b, c = P[k], P[k + 1]
        if n == 1: return b.lerp(c, u)
        a = P[k - 1] if k else b * 2 - c; d = P[k + 2] if k + 2 <= n else c * 2 - b
        return .5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
    return [[at_i(c, u) for c in C] for u in us]
def _tones(cols): return [(lambda p, n, k, f=(c if callable(c) else (lambda p, n, c=rgb(c): c)): f(p, n)) for c in cols]
def armor(rows, inside, col=IVO, trim=BRA, th=.22, nu=6, nv=4, rim=.14, back=DARK, seams=(), lin=False, hard=26, tone=None, col2=IVOD):
    """A curved plate through rows[i][j], its outside away from the point `inside`; a rim in another colour runs all round it.
    seams = [('u' or 'v', where 0..1)...]: dark joints between two panels. tone(i, j) = 1 for a second colour (IVOD)."""
    P = [[Vector(p) for p in r] for r in rows]; m = len(P[0]); Lu = sum((a[m // 2] - b[m // 2]).length for a, b in zip(P, P[1:])); Lv = sum((a - b).length for a, b in zip(P[len(P) // 2], P[len(P) // 2][1:])); eu, ev = min(.3, rim / Lu), min(.3, rim / Lv)
    us, vs = [0, eu] + [i / nu for i in range(1, nu)] + [1 - eu, 1], [0, ev] + [i / nv for i in range(1, nv)] + [1 - ev, 1]; su, sv = [], []
    for k, w in seams:
        L, S, D = (us, su, .045 / Lu * max(1, th / .2)) if k == 'u' else (vs, sv, .045 / Lv * max(1, th / .2)); L += [w - D, w + D]; S.append(w)
    clean = lambda L: [x for i, x in enumerate(sorted(L)) if i == 0 or x - sorted(L)[i - 1] > 1e-3]; us, vs = clean(us), clean(vs); G = _grid(P, us, vs, lin); inn = Vector(inside); a, b = len(us), len(vs); N = []
    for i in range(a):
        N.append([])
        for j in range(b):
            n = (G[min(i + 1, a - 1)][j] - G[max(i - 1, 0)][j]).cross(G[i][min(j + 1, b - 1)] - G[i][max(j - 1, 0)]); n = n.normalized() if n.length > 1e-9 else Vector((0, 0, 0)); N[-1].append(n)
    if sum(N[i][j].dot(G[i][j] - inn) for i in range(a) for j in range(b)) < 0: N = [[-n for n in r] for r in N]
    bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); bm.verts.layers.float.new('k'); edge = lambda i, j: i in (0, a - 1) or j in (0, b - 1)
    T = [[bm.verts.new(B(G[i][j] + N[i][j] * th * (.45 if edge(i, j) else 1))) for j in range(b)] for i in range(a)]; U = [[bm.verts.new(B(G[i][j])) for j in range(b)] for i in range(a)]
    def face(q, c, o):
        q = [v for k, v in enumerate(q) if (v.co - q[k - 1].co).length > 1e-4]
        if len(q) < 3: return
        n = sum(((q[k].co - q[0].co).cross(q[k + 1].co - q[0].co) for k in range(1, len(q) - 1)), Vector())
        if n.dot(B(o)) < 0: q = q[::-1]
        try: bm.faces.new(q)[fl] = c
        except ValueError: pass
    inseam = lambda x, y, S: any(x < w < y for w in S)
    for i in range(a - 1):
        for j in range(b - 1):
            o = N[i][j] + N[i + 1][j + 1] + N[i][j + 1] + N[i + 1][j]; r = i in (0, a - 2) or j in (0, b - 2); c = 1 if r else 3 if inseam(us[i], us[i + 1], su) or inseam(vs[j], vs[j + 1], sv) else 4 if tone and tone((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2) else 0
            face([T[i][j], T[i][j + 1], T[i + 1][j + 1], T[i + 1][j]], c, o); back and face([U[i][j], U[i][j + 1], U[i + 1][j + 1], U[i + 1][j]], 2, -o)
    for L, w in (([(i, 0) for i in range(a)], (0, 1)), ([(i, b - 1) for i in range(a)], (0, -1)), ([(0, j) for j in range(b)], (1, 0)), ([(a - 1, j) for j in range(b)], (-1, 0))):
        for (i, j), (i2, j2) in zip(L, L[1:]): face([T[i][j], T[i2][j2], U[i2][j2], U[i][j]], 1, G[i][j] - G[i + w[0]][j + w[1]])
    bm.normal_update(); s = Shape(bm, col, hard); s.pal = _tones([col, trim, back or DARK, INK, col2]); return s
def trace(rows, inside, uv, w, col, lift=.3, lin=False):
    """A line of light on an armour plate: uv = the points of its way as (u, v) on the patch rows. For material 'g'."""
    P = []; N = []; e = .01
    for u, v in uv:
        G = _grid(rows, [u - e, u, u + e], [v - e, v, v + e], lin); n = (G[2][1] - G[0][1]).cross(G[1][2] - G[1][0]).normalized(); n = n if n.dot(G[1][1] - Vector(inside)) > 0 else -n; P.append(G[1][1] + n * lift); N.append(n)
    F = []; S = []
    for i, p in enumerate(P): t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); S.append(t.cross(N[i]) * w * (.5 if 0 < i < len(P) - 1 else .12))
    for i in range(len(P) - 1): F.append(_face([P[i] - S[i], P[i] + S[i], P[i + 1] + S[i + 1], P[i + 1] - S[i + 1]], N[i]))
    return _shape(F, col)
def greave(p0, p1, r, face=FW, arc=75, tip=(.12, .2), ridge=.12, th=.2, col=IVO, trim=BRA, nu=5, nv=6, rim=.13, flare=0.0, seams=(), n=5, **kw):
    """A plate round a limb from p0 to p1 on the side that looks to `face`: r = its radii on the way, arc = degrees to each side, tip = how far the
    middle reaches past both ends (in lengths, negative = a notch), ridge = a crease down the middle, flare = the sides stand off at the lower end."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; d.normalize(); f = Vector(face); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); rows = []; q = 7
    for i in range(n):
        v = i / (n - 1); row = []
        for j in range(q):
            x = -1 + 2 * j / (q - 1); k = 1 - abs(x) ** 1.4; y = (1 - v) * -tip[0] * k + v * (1 + tip[1] * k); a = math.radians(arc * x); rr = lerp_list(r, v) * (1 + ridge * max(0, 1 - abs(x) * 2) + flare * v * abs(x)); row.append(p0 + d * L * y + (f * math.cos(a) + s * math.sin(a)) * rr)
        rows.append(row)
    return armor(rows, (p0 + p1) / 2 - f * max(r) * .4, col, trim, th, nu, nv, rim, seams=seams, lin=ridge > 0, **kw)
def loft(rows, cols, pick=None, sub=2, hard=30, caps=(0, 0), seams=(), dent=.97):
    """A symmetric body from half outlines, each from the middle on top to the middle below: rows[i] = [(x, y, z)...], x >= 0; smooth along its length, creased along the outline.
    pick(i, j) = number of the tone between rows i, i + 1 and points j, j + 1; seams = rows where a dark joint runs round it."""
    P = [[Vector(p) for p in r] for r in rows]; n = len(P) - 1; m = len(P[0]); ts = sorted({i / sub for i in range(n * sub + 1)} | {s + e for s in seams for e in (-.035, .035)}); ts = [t for t in ts if t not in seams]; X = _grid([[r[j] for r in P] for j in range(m)], [j / (m - 1) for j in range(m)], [t / n for t in ts]); X = [[X[j][i] for j in range(m)] for i in range(len(ts))]
    for r in X:
        r[0].x = r[-1].x = 0
        for p in r: p.x = max(0, p.x)
    pick = pick or (lambda i, j: 0); bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); bm.verts.layers.float.new('k'); G = [[bm.verts.new(B(p)) for p in r] + [bm.verts.new(B((-p[0], p[1], p[2]))) for p in r[-2:0:-1]] for r in X]; N = len(G[0]); half = lambda j: j if j < m - 1 else N - 1 - j; k = len(cols)
    for i, (a, b) in enumerate(zip(G, G[1:])):
        mid = (ts[i] + ts[i + 1]) / 2; dark = any(abs(mid - s) < .02 for s in seams)
        for j in range(N): bm.faces.new([a[j], a[(j + 1) % N], b[(j + 1) % N], b[j]])[fl] = k if dark else pick(int(mid), half(j))
    for g, c in ((G[0], caps[0]), (G[-1], caps[1])):
        if c is not None: bm.faces.new(g)[fl] = c
    bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5); _outward(bm); s = Shape(bm, cols[0], hard); s.pal = _tones([*cols, INK]); return s
def moved(sh, m=None, at=(0, 0, 0), k=1.0, pivot=(0, 0, 0)):
    """The same shape turned by m round pivot, k times as large, then moved."""
    m, at, pv = m or I3, Vector(at), Vector(pivot); inv = m.inverted(); bm = sh.bm.copy(); back = lambda p: tuple(inv @ (Vector(p) - at - pv) / k + pv)
    for v in bm.verts: v.co = B(at + pv + m @ ((Vector(R(v.co)) - pv) * k))
    if m.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update(); o = Shape(bm, lambda p, n, f=sh.color: f(back(p), tuple(inv @ Vector(n))), sh.hard); o.pal = [(lambda p, n, u, f=f: f(back(p), n, u)) for f in sh.pal] if sh.pal else None; return o
def lames(c, r, az, el, n=3, th=.4, rim=.3, tip=8, tilt=None, cols=(IVO, IVOL), grow=.05, nu=2, nv=6, trim=BRA, seams=()):
    """Overlapping plates over an ellipsoid (centre c, radii r): az = (from, to) in degrees round y, 0 = to the right, 90 = forward; el = (top, bottom) in degrees above the middle; tip = degrees their middles hang down."""
    c = Vector(c); m = tilt or I3; o = []; d = (el[0] - el[1]) / n
    for i in range(n):
        e0, e1 = el[0] - d * i, el[0] - d * (i + 1.25); k = 1 + grow * (n - 1 - i); rows = []
        for e in (e0, (e0 + e1) / 2, e1):
            row = []
            for j in range(5): x = j / 4; a = math.radians(az[0] + (az[1] - az[0]) * x); q = math.radians(e - tip * (1 - abs(2 * x - 1) ** 1.5) * (e != e0)); row.append(c + m @ Vector((math.cos(a) * math.cos(q) * r[0] * k, math.sin(q) * r[1] * k, -math.sin(a) * math.cos(q) * r[2] * k)))
            rows.append(row)
        o.append(armor(rows, c, cols[i % len(cols)], trim, th, nu, nv, rim, seams=seams))
    return o
def blade(pts, w, th=.16, face=(1, 0, 0), col=IVOL, edge=BRAL, glow=None, n=12, back=.62):
    """A curved blade along pts; face = where its flat side looks, its cutting edge lies to the side of path x face. w = widths on the way. glow = colour of a line down the middle.
    [(shape, material)...]"""
    P = catmull(pts, n); f = Vector(face).normalized(); G = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); nn = (f - t * f.dot(t)).normalized(); s = t.cross(nn); ww = lerp_list(w, i / n); h = th * min(1, ww / max(w) * 1.6) * (1 if i < n else 0); G.append((p - s * ww * back, p + nn * h, p + s * ww * (1 - back), p - nn * h, nn, s, ww))
    F = [[], [], []]; tones = (0, 1, 1, 0)
    for i, (a, b) in enumerate(zip(G, G[1:])):
        for j in range(4): q = outward([[a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]]], (a[0] + a[2] + b[0] + b[2]) / 4)[0]; q = [x for k, x in enumerate(q) if (x - q[k - 1]).length > 1e-4]; len(q) > 2 and F[tones[j]].append(q)
        if glow and .06 < (i + .5) / n < .8:
            for sg in (1, -1): W = lambda g, e: (g[1] if sg > 0 else g[3]) - g[5] * g[6] * (.22 if e else .04) + g[4] * sg * .04; F[2].append(outward([[W(a, 0), W(a, 1), W(b, 1), W(b, 0)]], (a[0] + b[0]) / 2 - g_(sg, a[4]) * 5)[0])
    F[0].append(outward([list(G[0][:4])], P[1])[0]); return [(_shape(F[0], col), 'm'), (_shape(F[1], edge), 'c')] + ([(_shape(F[2], glow), 'g')] if glow else [])
def g_(s, v): return v * s
def joint(at, axis, r, w, col=DARK, hub=BRA, seg=12):
    """A drum with a brass ring round it, the axle along `axis`. [(shape, material)...]"""
    m = turn_to(axis); h = w / 2; return [(lathe([(.02, -h), (r * .7, -h), (r, -h + r * .24), (r, h - r * .24), (r * .7, h), (.02, h)], col, seg, tuple(at), m, 30), 'm'), (lathe([(r * .62, -h - r * .1), (r * .62, h + r * .1), (r * .34, h + r * .14), (.02, h - r * .04), (.02, -h + r * .04), (r * .34, -h - r * .14)], hub, seg, tuple(at), m, 30), 'c')]
def core(at, d, r, hot, hotl, seg=14, claws=6, rim=BRA, deep=.5):
    """The heart of a machine, looking along d: a dark socket, a brass ring with teeth, a lens that glows. [(shape, material)...]"""
    m = turn_to(d); at = Vector(at); o = [(lathe([(.02, -deep * r), (1.1 * r, -deep * r), (1.36 * r, -.1 * r), (1.3 * r, .16 * r), (1.02 * r, .1 * r), (.98 * r, -.1 * r), (.02, -.1 * r)], DARK, seg, tuple(at), m, 30), 'm'), (lathe([(1.02 * r, .1 * r), (1.32 * r, .14 * r), (1.24 * r, .3 * r), (1.02 * r, .24 * r), (1.0 * r, .1 * r)], rim, seg, tuple(at), m, 30), 'c'), (lathe([(.98 * r, -.04 * r), (.84 * r, .1 * r), (.56 * r, .2 * r), (.5 * r, .2 * r)], hot, seg, tuple(at), m, 60), 'g'), (lathe([(.5 * r, .2 * r), (.36 * r, .27 * r), (.02, .31 * r)], hotl, seg, tuple(at), m, 60), 'g')]
    F = []
    for i in range(claws):
        a = i / claws * math.tau; W = lambda x, y, k: at + m @ Vector((math.cos(a + x) * k * r, y * r, math.sin(a + x) * k * r)); e = .14; F += outward([[W(-e, .3, 1.2), W(e, .3, 1.2), W(0, .3, .66)], [W(-e, .3, 1.2), W(0, .3, .66), W(-e, .12, 1.2)], [W(e, .3, 1.2), W(0, .3, .66), W(e, .12, 1.2)]], at + m @ Vector((math.cos(a) * r, .1 * r, math.sin(a) * r)))
    if claws: o.append((_shape(F, rim), 'c'))
    return o
def slit(C, m, w, h, hot, slant=.3, deep=.2):
    """A narrow eye that looks along m's -z, its inner corner towards -x: a dark hollow and light in it. [(shape, material)...]"""
    C = Vector(C); O = [(-.6, -.42 - slant * .4), (.1, -.5), (.62, -.12 + slant * .3), (.56, .4 + slant * .3), (-.1, .34), (-.62, -.12 - slant * .3)]; return [(plate([(x * w * 1.3, y * h * 1.75) for x, y in O], deep, INK, m, tuple(C + m @ Vector((0, 0, deep * .3))), 0, 25), 'm'), (plate([(x * w, y * h) for x, y in O], deep, hot, m, tuple(C + m @ Vector((0, 0, -deep * .1))), 0, 25), 'g')]
def cable(pts, r=.12, col=DARKL, seg=5, n=8): return tube(pts, [r] * 3, col, seg, n, 1, (.3, .1, 1))
def ribbed(pts, r, col=DARK, n=10, seg=9, up=V3, k=.8):
    """A bellows: the dark, ribbed neck between two plates. r = radii on the way."""
    P = catmull(pts, 2 * n); R_ = [lerp_list(r, i / (2 * n)) * (1 if i % 2 else k) for i in range(2 * n + 1)]; return tube(P, R_, col, seg, 2 * n, 1, up, 25)

# ---- what has grown there since
def frond(p, d, L, w, droop=.5, n=7, col=FERN, nr=None, both=True):
    """One leaf of a fern: a rib that bends down and pairs of leaflets."""
    p, d = Vector(p), Vector(d).normalized(); dn = Vector((0, -1, 0)); s = d.cross(Vector(nr) if nr else UP); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); C = lambda u: p + d * L * u + dn * droop * L * u * u; F = []
    for i in range(n):
        u = (i + .25) / n; v = (i + 1.15) / n; b = w * math.sin(math.pi * (.16 + .8 * u)) ** .8; a, c = C(u), C(min(1, v)); t = (c - a).normalized(); up = s.cross(t)
        for q in (1, -1): F.append(_face([a, a.lerp(c, .72), a + s * q * b + t * b * .5 - up * b * .12 * (1 if up.y > 0 else -1)], up if up.y > 0 else -up))
    F.append(_face([C(.86) + s * w * .16, C(.86) - s * w * .16, C(1.04)], UP + d * .3))
    return _shape(F + ([f[::-1] for f in F] if both else []), col)
def _face(q, to): n = (q[1] - q[0]).cross(q[2] - q[0]); return q if n.dot(to) >= 0 else q[::-1]
def fern(at, nr=UP, k=1.0, n=6, seed=1, cols=(FERN, FERNL, FERNB), leaf=6):
    """A tuft of fern fronds k long round the normal nr."""
    q = random.Random(seed); nr = Vector(nr).normalized(); a0 = nr.orthogonal().normalized(); b0 = nr.cross(a0); o = []
    for i in range(n): a = (i + q.uniform(-.25, .25)) / n * math.tau; d = (a0 * math.cos(a) + b0 * math.sin(a)) * .9 + nr * q.uniform(.7, 1.2); o.append(frond(Vector(at) - nr * .05 * k, d, k * q.uniform(.75, 1.15), k * .24, q.uniform(.4, .75), leaf, cols[i % len(cols)]))
    return o
def moss(at, nr, r, h=.4, seed=1, green=MOSSG, n=10, leaf=.34, seg=9, squash=1.0, along_=None):
    """A cushion of moss r wide on a surface that looks along nr, with a few single leaves standing out of it."""
    q = random.Random(seed); at, nr = Vector(at), Vector(nr).normalized(); a0 = Vector(along_).normalized() if along_ else nr.orthogonal().normalized(); a0 = (a0 - nr * a0.dot(nr)).normalized(); b0 = nr.cross(a0); w = [q.uniform(.72, 1.18) for _ in range(seg)]; bm = bmesh.new(); G = []
    for rr, hh in ((1.0, -.12), (.84, .55), (.45, .95)): G.append([bm.verts.new(B(at + (a0 * math.cos(j / seg * math.tau) + b0 * math.sin(j / seg * math.tau) * squash) * r * rr * w[j] + nr * r * h * hh * q.uniform(.75, 1.2))) for j in range(seg)])
    for a, b in zip(G, G[1:]):
        for j in range(seg): bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    bm.faces.new(G[0]); bm.faces.new(G[-1]); _outward(bm); s = Shape(bm, green.base, 70); return [s] + ([leaves(s, n, leaf, green, seed, .5, (25, 65), .4, None, 20)] if n else [])
def flower(at, nr, k, col=ROSEL, heart=YOLK, n=5, cup=.35, seed=0, back=False):
    """A blossom 2k across that looks along nr; two triangles a petal."""
    at, nr = Vector(at), Vector(nr).normalized(); a0 = nr.orthogonal().normalized(); a0 = Matrix.Rotation(seed * 1.7, 3, nr) @ a0; b0 = nr.cross(a0); F = []
    for i in range(n):
        a = i / n * math.tau; w = math.pi / n * .92; D = lambda x, r, h: at + (a0 * math.cos(a + x) + b0 * math.sin(a + x)) * r * k + nr * h * k; q = [D(0, .06, 0), D(-w, .66, cup * .7), D(0, 1.0, cup * .72), D(w, .66, cup * .7)]; F += [_face([q[0], q[1], q[2]], nr), _face([q[0], q[2], q[3]], nr)]
    o = [_shape(F + ([f[::-1] for f in F] if back else []), col)]; c = at + nr * .16 * k; H = [at + (a0 * math.cos(i / 4 * math.tau) + b0 * math.sin(i / 4 * math.tau)) * .22 * k + nr * .1 * k for i in range(4)]; return o + [_shape([_face([H[i], H[(i + 1) % 4], c + nr * .16 * k], (H[i] + H[(i + 1) % 4]) / 2 - at + nr * .3 * k) for i in range(4)], heart)]
def vine(pts, r=.09, n=8, size=.5, cols=(FERN, FERNL, FERNB), seed=1, bark=None, sides=4, steps=10, off=None):
    """A creeper along pts with n leaves; off = a point its leaves turn away from."""
    q = random.Random(seed); P = catmull(pts, 40); F = {}
    for i in range(n):
        u = (i + .5) / n; k = min(39, int(u * 40)); p = P[k]; t = (P[k + 1] - p).normalized(); o = (p - Vector(off)).normalized() if off else Vector((q.gauss(0, 1), q.gauss(0, 1) + .3, q.gauss(0, 1))); o = (o - t * o.dot(t)); o = o.normalized() if o.length > 1e-3 else t.orthogonal().normalized(); s = t.cross(o) * (1 if i % 2 else -1); d = (s * .9 + o * .55 + t * .3).normalized(); L = size * q.uniform(.75, 1.25); nn = (o - d * o.dot(d)).normalized(); w = d.cross(nn) * L * .34; m_ = p + d * L * .45 + nn * L * .06; f = [_face([p, m_ + w, p + d * L], nn), _face([p, p + d * L, m_ - w], nn)]; F.setdefault(q.randrange(len(cols)), []).extend(f + [x[::-1] for x in f])
    return [tube(pts, [r, r * 1.1, r * .7], bark or FERNB, sides, steps, 1, (.3, .1, 1))] + [_shape(f, cols[c]) for c, f in F.items()]
def crown(at, r, green=WOODG, seed=1, n=60, leaf=.8, rough=.3, sub=2, keep=None, hard=16):
    """A cloud of foliage in facets, flat below, with single leaves all over it. r = radius or three."""
    r = (r,) * 3 if isinstance(r, (int, float)) else r; at = Vector(at); f = 2.6 / max(r); lo, hi = rgb(green.lo), rgb(green.hi); s = ball(at, r, green.base, None, sub, hard)
    if sub == 1: s = ball(at, r, green.base, None, 1, hard)
    c = B(at)
    for v in s.bm.verts:
        d = v.co - c; k = 1 + rough * 1.7 * noise.noise(v.co * f + Vector((seed * 3.1, 0, 0))); v.co = c + d * k
        if d.z < -.35 * r[1]: v.co.z = c.z + (-.35 * r[1] + (d.z + .35 * r[1]) * .4) * k
    s.bm.normal_update(); s.color = lambda p, n: mix(lo, hi, .44 + .34 * n[1] + .16 * (p[1] - at.y) / r[1] - .1 * n[2] + .35 * noise.noise(Vector(p) * f * 1.6)); return [s] + ([leaves(s, n, leaf, green, seed, 0, (15, 50), .42, keep)] if n else [])
def water(P, w, seed=1, cols=None, th=.12, n=10, wide=(1, 0, 0)):
    """A stream that falls along P, w wide on the way: a pale sheet with brighter strands in it, seen from both sides. For material 'm'."""
    q = random.Random(seed); C = catmull(P, n); W = [lerp_list(w, i / n) for i in range(n + 1)]; wd = Vector(wide).normalized(); fw = wd.cross(UP) * -1; fw = fw if fw.z <= 0 else -fw; cols = cols or (_t('#7cc4d0', '#d4f4f4'), _t('#c4ecec', '#f8fffc')); o = []
    for k, (x0, x1, z) in enumerate(((-.5, .5, 0), (-.34, -.2, .08), (-.02, .1, .1), (.24, .32, .07))):
        F = []
        for i in range(n):
            d = lambda i, x: C[i] + wd * (((x - (x0 + x1) / 2) * (1 if i < n else .1) + (x0 + x1) / 2) * W[i] + (.03 * W[i] * math.sin(i * 2.1 + k * 2 + seed) if k else 0)) - (C[n] - C[n - 1]) * (.5 * (k == 0 or k == 2) if i == n else 0); a, b = d(i, x0), d(i, x1); c_, e = d(i + 1, x1), d(i + 1, x0); fr = fw * (z * W[i] + th / 2); F.append(_face([a + fr, b + fr, c_ + fr, e + fr], fw + UP * .01)); F.append(_face([a - fr, b - fr, c_ - fr, e - fr], UP * .01 - fw))
        o.append(_shape(F, cols[1 if k else 0]))
    return o
def petals(at, r, n, k, cols=(ROSE, ROSEL), seed=1):
    """Single petals in the air."""
    q = random.Random(seed); at = Vector(at); F = {}
    for i in range(n): p = at + Vector((q.uniform(-1, 1) * r[0], q.uniform(-1, 1) * r[1], q.uniform(-1, 1) * r[2])); a = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized() * k; b = a.orthogonal() * .4; f = [p - a / 2, p + b, p + a / 2, p - b]; F.setdefault(i % len(cols), []).extend([f, f[::-1]])
    return [_shape(f, cols[c]) for c, f in F.items()]

def view(name, a, hh, views='fqsb', bg=(.42, .60, .54), wide=1.0, floor=(.09, .20, .07)):
    """Pictures in the light of the region: f = as a player stands before it, q = at an angle, s = from the side, b = from behind, h = its head."""
    import subprocess
    a.bake(); V = np.concatenate([m['V'] for m in a.meshes]); print(name, a.tris(), 'tris', len(a.meshes), 'meshes; low', V.min(0).round(1), 'high', V.max(0).round(1)); T = []
    for v in views:
        fresh(); a.to_scene(); w = hh * wide
        cam, at, le = dict(f=((w * .1, 5.5, -w * 1.6 - 6), (0, hh * .5, 0), 52), s=((w * 2.0, hh * .55, -w * .1), (0, hh * .48, 0), 46), q=((w * 1.2, hh * .62, -w * 1.5), (0, hh * .47, 0), 46), b=((-w * 1.1, hh * .8, w * 1.6), (0, hh * .45, 0), 46), h=((w * .35, hh * .75, -w * 1.3 - 6), (0, hh * .62, -w * .2), 85))[v]
        bm = bmesh.new(); bmesh.ops.create_grid(bm, size=300); me = bpy.data.meshes.new('fl'); bm.to_mesh(me); g = bpy.data.objects.new('fl', me); bpy.context.scene.collection.objects.link(g); mt = bpy.data.materials.new('fl'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*floor, 1); me.materials.append(mt); g.location.z = -.02
        p = ROOT / f'.tmp/look_{name}_{v}.png'; render(p, cam, at, lens=le, size=(900, 900), bg=bg, ground=False); T.append(str(p))
    subprocess.run(['magick', 'montage', *T, '-tile', '2x', '-geometry', '+4+4', str(ROOT / f'.tmp/look_{name}.png')]); return T
