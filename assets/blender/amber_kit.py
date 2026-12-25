"""What everything in the Amber Age is made of: ferns, bark, resin, bone, old stone, egg shell. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.42, z=.13): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
RESIN, RESIN2 = '#ff9a14', '#ffc23a'
AMBER = lambda p, n: mix(rgb('#b0480c'), rgb('#ffc048'), .48 + .4 * n[1] - .16 * n[2] + .08 * math.sin(p[0] * 1.3 + p[1] * .9))
FERN = _t('#17603a', '#7ad860'); FERN2 = _t('#1f7a5a', '#8ff0b4'); FERNY = _t('#7a8a1c', '#e4ec6a'); BARKA = lambda p, n: mix(rgb('#4a2c24'), rgb('#b07a58'), .46 + .36 * n[1] - .14 * n[2] + .1 * math.sin(p[1] * 1.7)); BONEA = _t('#b09a78', '#fff4d8'); BONED = _t('#7a6650', '#d8c4a0'); STONEA = _t('#5a5a58', '#b8b4a4'); CLAYA = _t('#8a4a32', '#e0966a'); MUD = _t('#5a3c30', '#a87c62'); MOSS = _t('#3a7a30', '#a8dc5c'); SHELLE = _t('#cdbb9c', '#fffaec'); INKA = _t('#1a1820', '#5a5668'); TEALA = _t('#147a80', '#7af0e0'); CORAL = _t('#c8402a', '#ff9a6a'); PLUM = _t('#5a2a78', '#c08ae8'); PINKA = _t('#d8407a', '#ffb0d0'); SKYA = _t('#3a6a98', '#a4d8f4'); CREAMA = _t('#d8c090', '#fff6d8'); SUNA = _t('#e08a14', '#ffe46a'); STEEL_ = _t('#6a7486', '#e0e8f0'); CANVAS = _t('#a88a5c', '#f4e4bc')
V3 = (0, 0, 1)
def frond(p0, p1, w, color=FERN, bend=(0, 0, 0), up=(0, 1, 0), n=8, tip=.05, thick=.05):
    """A fern leaf from p0 to p1: teeth on both sides, 16 triangles per n / 2."""
    p0, p1 = Vector(p0), Vector(p1); mid = (p0 + p1) / 2 + Vector(bend); path = catmull([p0, p0.lerp(mid, .5) + Vector(bend) * .14, mid, mid.lerp(p1, .5) + Vector(bend) * .14, p1], n); bm = bmesh.new(); rows = []
    for i, p in enumerate(path):
        u = i / n; t = (path[min(i + 1, n)] - path[max(i - 1, 0)]).normalized(); s = t.cross(Vector(up)); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); o = s.cross(t); k = w * (.35 + .65 * math.sin(min(1, u * 1.35 + .12) * math.pi * .5)) * (1 - u ** 3) * (1 if i % 2 else .42) + tip * w; back = t * (-.1 * w if i % 2 else 0); rows.append((p + s * k + back - o * k * .22, p, p - s * k + back - o * k * .22, o))
    for q in (1, -1):
        V_ = [[bm.verts.new(B(v + r[3] * thick * q)) for v in r[:3]] for r in rows]
        for a, b in zip(V_, V_[1:]):
            for j in (0, 1): f = (a[j], a[j + 1], b[j + 1], b[j]); bm.faces.new(f if q > 0 else f[::-1])
    bm.normal_update()
    bm.faces.ensure_lookup_table()
    if bm.faces[0].normal.dot(B(rows[0][3])) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return Shape(bm, color, 40)
def fern(at, r, h, n=7, color=FERN, seed=1, w=.17, steps=8):
    """A fern: n leaves round one root."""
    q = random.Random(seed); at = Vector(at); out = []
    for i in range(n): a = i / n * math.tau + q.uniform(-.25, .25) + seed; k = q.uniform(.8, 1.1); d = Vector((math.cos(a), 0, math.sin(a))); out.append(frond(at + d * r * .05, at + d * r * k + Vector((0, h * .35, 0)), r * w, color if i % 3 else (FERN2 if color is FERN else color), (0, h * .72 * k, 0), (0, 1, 0), steps))
    return out
def ammonite(at, r, m=None, color=BONEA, turns=2.2, seg=6, n=22):
    """A coiled fossil lying in the x/y plane of m."""
    at, m = Vector(at), m or Matrix.Identity(3); P = [at + m @ Vector((math.cos(t) * r * (1 - t / (turns * math.tau) * .92) * .74, math.sin(t) * r * (1 - t / (turns * math.tau) * .92) * .74, 0)) for t in [k / 12 * turns * math.tau for k in range(13)]]
    return [tube(P, [r * .3 * (1 - .86 * k / 12) for k in range(13)], (lambda p, n_, c=at, mi=m.inverted(): mix(color(p, n_), rgb('#7a6650'), .4 * (math.sin(math.atan2((mi @ (Vector(p) - c)).y, (mi @ (Vector(p) - c)).x) * 14) > .3))), seg, n, .8, tuple(m @ Vector((0, 0, 1))))]
def bone_(p0, p1, r, color=BONEA, knob=1.6, seg=6):
    p0, p1 = Vector(p0), Vector(p1); d = (p1 - p0).normalized(); s = d.cross(Vector((.13, .2, 1))).normalized(); return [tube([p0, p0.lerp(p1, .5), p1], [r, r * .78, r], color, seg, 4, 1, tuple(s))] + [ball(tuple(e + s * q * r * .62), r * knob * .78, color, sub=1, hard=80) for e in (p0, p1) for q in (1, -1)]
def halfegg(at, r, h, color=SHELLE, m=None, n=9, zig=.28, spots=None, inner=None, thick=.06):
    """Half an egg shell standing open side up; the edge is broken in n teeth."""
    at, m = Vector(at), m or Matrix.Identity(3); bm = bmesh.new(); inner = inner or _t('#e0c8a0', '#fff6e4')
    def grid_(k): return [[bm.verts.new(B(at + m @ Vector((math.cos(j / (2 * n) * math.tau) * r * k * math.sin(t * math.pi / 2) ** .85, h * (1 - math.cos(t * math.pi / 2)) * k + (1 - k) * h + (zig * h * (1 if j % 2 else -1) if i == 3 else 0), math.sin(j / (2 * n) * math.tau) * r * k * math.sin(t * math.pi / 2) ** .85)))) for j in range(2 * n)] for i, t in enumerate((.1, .42, .74, 1.0))]
    O_, I_ = grid_(1), grid_(1 - thick)
    for G, f in ((O_, 1), (I_, -1)):
        bm.faces.new(G[0])
        for a, b in zip(G, G[1:]):
            for j in range(2 * n): bm.faces.new((a[j], a[(j + 1) % (2 * n)], b[(j + 1) % (2 * n)], b[j]))
    for j in range(2 * n): bm.faces.new((O_[3][j], O_[3][(j + 1) % (2 * n)], I_[3][(j + 1) % (2 * n)], I_[3][j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); mi = m.inverted()
    def look(p, nn):
        v = mi @ (Vector(p) - at); out_ = Vector((v.x, 0, v.z)).dot(mi @ Vector(nn)) > -.05 * r or v.y < .08 * h
        return inner(p, nn) if not out_ else (spots(p, nn) if spots and math.sin(v.x / r * 5.3 + 1) * math.sin(v.y / h * 5.1) * math.sin(v.z / r * 5.7 + .6) > .22 else color(p, nn))
    return Shape(bm, look, 50)
def egg(at, r, h, color=SHELLE, spots=None, m=None, seg=14):
    """A whole egg, blunt end down."""
    at, m = Vector(at), m or Matrix.Identity(3); mi = m.inverted()
    def look(p, n): v = mi @ (Vector(p) - at); return spots(p, n) if spots and math.sin(v.x / r * 5.3 + 1) * math.sin(v.y / h * 6.1) * math.sin(v.z / r * 5.7 + .6) > .2 else color(p, n)
    return lathe([(.02, 0), (r * .62, h * .06), (r * .95, h * .26), (r, h * .42), (r * .86, h * .66), (r * .52, h * .88), (.02, h)], look, seg, tuple(at), m, 60)
def drop_(at, r, h, color=RESIN):
    """A drop of resin hanging from `at`."""
    x, y, z = at; return lathe([(r * .16, y), (r * .3, y - h * .4), (r, y - h * .78), (r * .7, y - h * .95), (.02, y - h)], color, 7, (x, 0, z), None, 60)
