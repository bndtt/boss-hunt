"""What everything in the Velvet Circus is made of: striped canvas, velvet, brass, silk, lamps, popcorn. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds, wheel
from origami_kit import _shape, outward
V3 = (0, 0, 1)
SCAR, SCARD, CREAMC, CREAMD = _t('#a81c2c', '#ff5c50'), _t('#64102a', '#b83044'), _t('#d8bc90', '#fff8e6'), _t('#a88a68', '#e8d4ae')
MIDN, MIDND, TEALC, TEALD = _t('#202c66', '#5c78cc'), _t('#141a44', '#34488c'), _t('#0c5c64', '#4cc4b4'), _t('#083c48', '#24807c')
BRASS, ROSE, SILV, WOODC = _t('#a8620c', '#ffdc70'), _t('#b05c68', '#f8b4a8'), _t('#8488a8', '#f2f2fc'), grain('#5a3022', '#b4744a')
INKC, BULB, FIREO, FIREY, BLUSH = '#1a1428', '#f0a030', '#e8641c', '#f8a828', _t('#c87884', '#ffd0c4')

def surf(faces, color, hard=40):
    """A skin from outlines that already look outwards; corners that meet are shared, so it is shaded softly."""
    bm = bmesh.new()
    for f in faces: bm.faces.new([bm.verts.new(B(q)) for q in f])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.normal_update(); return Shape(bm, color, hard)
def gores(profile, n, cols, at=(0, 0, 0), m=None, sub=2, lining=None, a0=0.0, hard=40, only=None, span=1.0, sag=0.0):
    """Canvas of n stripes round y along profile = [(radius, height)...]. `sag` lets every stripe hang in a little between its seams. One shape per colour."""
    at, m = Vector(at), m or Matrix.Identity(3); w = math.tau / n; out = []
    def P(i, j, r, h, d=0): u = j / sub; a = a0 + (i + .5 + (u - .5) * span) * w; k = max(r * (1 - sag * math.sin(math.pi * u)) - d, 0); return at + m @ Vector((math.sin(a) * k, h, -math.cos(a) * k))
    for c, col in enumerate(cols):
        for d, paint_ in ((0, col), (.16, lining))[:2 if lining else 1]:
            F_ = []
            for i in range(c, n, len(cols)):
                if only is not None and i not in only: continue
                for (r0, h0), (r1, h1) in zip(profile, profile[1:]):
                    for j in range(sub):
                        q = [P(i, j, r0, h0, d), P(i, j + 1, r0, h0, d), P(i, j + 1, r1, h1, d), P(i, j, r1, h1, d)]; q = [v for k, v in enumerate(q) if (v - q[k - 1]).length > 1e-3]
                        if len(q) > 2: mid = at + m @ Vector((0, (h0 + h1) / 2 - (6 if abs(h1 - h0) < abs(r1 - r0) else 0), 0)); F_ += outward([q], mid)
            if F_: out.append(surf([f[::-1] for f in F_] if d else F_, paint_, hard))
    return out
def valance(R_, y, drop, n, cols, at=(0, 0, 0), m=None, flare=.06, pts=4, a0=0.0, both=True, only=None):
    """The scalloped edge of a canvas roof."""
    at, m = Vector(at), m or Matrix.Identity(3); w = math.tau / n; out = []
    for c, col, e in [(c, col, e) for c, col in enumerate(cols) for e in ((0, .12) if both else (0,))]:
        F_ = []
        for i in range(c, n, len(cols)):
            if only is not None and i not in only: continue
            P = lambda u, d: at + m @ Vector((math.sin(a0 + (i + u) * w) * (R_ * (1 + flare * d) - e), y - drop * d, -math.cos(a0 + (i + u) * w) * (R_ * (1 + flare * d) - e))); q = [P(0, 0), P(.5, 0), P(1, 0)] + [P(.5 + .5 * math.cos(t), .5 + .5 * math.sin(t)) for t in [math.pi * k / pts for k in range(pts + 1)]]
            F_ += outward([[q[1], q[k], q[k + 1]] for k in range(2, len(q) - 1)] + [[q[1], q[-1], q[0]]], at + m @ Vector((0, y - drop, 0)))
        if F_: out.append(surf([f[::-1] for f in F_] if e else F_, CREAMD if e else col, 60))
    return out
def resize(a, segs, k, at, to):
    """Makes some segments of a finished creature k times as large round `at`, and moves that point to `to`."""
    at, to = Vector(at), Vector(to)
    for sg in segs:
        g = a.segs[sg]; g['pivot'] = tuple(to + (Vector(g['pivot']) - at) * k)
        for L in g['mats'].values():
            for i, sh in enumerate(L):
                for v in sh.bm.verts: v.co = B(to + (Vector(R(v.co)) - at) * k)
                L[i] = Shape(sh.bm, lambda p, n, f=sh.color: f(tuple((Vector(p) - to) / k + at), n), sh.hard)
def octa(at, r, color=BULB, tall=1.3): # a lamp for eight triangles
    at = Vector(at); X, Y, Z = Vector((r, 0, 0)), Vector((0, r * tall, 0)), Vector((0, 0, r)); return surf(outward([[at + a * X, at + b * Y, at + c * Z] for a in (1, -1) for b in (1, -1) for c in (1, -1)], at), color, 80)
def lights(p0, p1, sag, n, r=.3, wire=INKC, color=BULB, w=.07, ends=False):
    """A string of lamps: [(shape, material)...]."""
    p0, p1 = Vector(p0), Vector(p1); P = lambda u: p0.lerp(p1, u) - Vector((0, sag * 4 * u * (1 - u), 0)); o = [(tube([P(k / 4) for k in range(5)], [w] * 5, wire, 3, max(4, n // 2), 1, (.02, .3, 1), 80), 'm')] if w else []
    bm = bmesh.new()
    for k in range(n + 1):
        if 0 < k < n or ends: me = bpy.data.meshes.new('x'); octa(P(k / n) - Vector((0, r * 1.2, 0)), r).bm.to_mesh(me); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return o + [(Shape(bm, color, 80), 'g')]
def drape(x0, x1, top, low, z, folds, depth, col, per=4, rows=3, back=None, gather=0.0, m=None, at=(0, 0, 0)):
    """Velvet hanging in folds. top, low = heights as functions of x or numbers; `gather` draws the folds together at the foot."""
    m, at = m or Matrix.Identity(3), Vector(at); T_ = top if callable(top) else lambda x: top; L_ = low if callable(low) else lambda x: low; n = folds * per; G = []
    for r in range(rows + 1):
        v = r / rows; row = []
        for i in range(n + 1): u = i / n; x = x0 + (x1 - x0) * u; row.append(at + m @ Vector((x + gather * (.5 - u) * (x1 - x0) * v, T_(x) + (L_(x) - T_(x)) * v, z - depth * (.35 + .65 * v) * math.cos(u * folds * math.tau))))
        G.append(row)
    F_ = [[G[r][i], G[r][i + 1], G[r + 1][i + 1], G[r + 1][i]] for r in range(rows) for i in range(n)]; f0 = F_[0]; nrm = (f0[1] - f0[0]).cross(f0[3] - f0[0])
    if (m.inverted() @ nrm).z > 0: F_ = [f[::-1] for f in F_]
    return [surf(F_, col, 75)] + ([surf([f[::-1] for f in F_], back, 75)] if back else [])
def star5(at, r, m=None, thick=.25, col=BRASS, k=.44): return plate([(math.sin(i * math.pi / 5) * r * (k if i % 2 else 1), math.cos(i * math.pi / 5) * r * (k if i % 2 else 1)) for i in range(10)][::-1], thick * r, col, m, at, .6)
def twisted(p0, p1, r, col=BRASS, turns=6, seg=8, n=None, star=.2): return tube([p0, Vector(p0).lerp(Vector(p1), .5), p1], [r] * 3, col, seg, n or int(turns * 6), 1, V3, 40, turns * math.tau, star) # barley sugar in brass
def puff(c, r, n=24, seed=1, k=.42, tris=700, voxel=.16):
    """A ball of popcorn: white where it burst open, butter in the cracks."""
    c = Vector(c); r = Vector((r, r, r)) if isinstance(r, (int, float)) else Vector(r); q = random.Random(seed); S_ = [ball(tuple(c), tuple(r * .86), '#ffffff', None, 2)]; lo = min(r)
    for i in range(n): y = 1 - 2 * (i + .5) / n; s = math.sqrt(1 - y * y); a = i * 2.39996 + q.uniform(-.3, .3); d = Vector((math.cos(a) * s, y, math.sin(a) * s)); S_.append(ball(tuple(c + Vector((d.x * r.x, d.y * r.y, d.z * r.z)) * .92), lo * k * q.uniform(.75, 1.25), '#ffffff', None, 2))
    sh = blob(S_, voxel, tris, 1, .2)
    def col(p, n_): d = Vector(p) - c; e = Vector((d.x / r.x, d.y / r.y, d.z / r.z)).length; return mix(mix(rgb('#c87818'), rgb('#ffd058'), .5 + .4 * n_[1]), mix(rgb('#e0c088'), rgb('#fffae8'), .55 + .4 * n_[1] - .12 * n_[2]), smooth(.94, 1.12, e))
    return Shape(sh.bm, col, 50)
def flames(c, R_, n, L, w, m=None, col=FIREO, seed=1, lean=.35, a0=0.0, thick=.5, var=.3):
    """Tongues of fire standing outwards on a hoop round m's z axis."""
    c, m = Vector(c), m or Matrix.Identity(3); q = random.Random(seed); o = []
    for i in range(n): a = a0 + i / n * math.tau; k = L * q.uniform(1 - var, 1 + var); d, s = Vector((math.sin(a), math.cos(a), 0)), Vector((math.cos(a), -math.sin(a), 0)); P = [d * (R_ - .3), d * (R_ + k * .35) + s * k * lean * -.25, d * (R_ + k * .7) + s * k * lean * .25, d * (R_ + k) + s * k * lean]; o.append(tube([c + m @ p for p in P], [w * .8, w, w * .55, .03], col, 6, 5, thick, tuple(m @ Vector((0, 0, 1))), 60))
    return o
