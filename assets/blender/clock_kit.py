"""What everything in the Clockwork City is made of: brass, lacquer, porcelain, gears, winding keys. Use after `from kit import *`."""
from kit import *
MINT, AMBER, CORALG = '#2fd8b4', '#f58a1c', '#f0452c'
def _t(lo, hi, k=.44, z=.14): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
BRASS = _t('#a5601a', '#ffd86a', .46, .18); COPPER = _t('#8c3a22', '#f09a68', .46, .18); CORAL = _t('#b5302e', '#ff7d62'); TEAL = _t('#0f6b70', '#58dcc8'); NAVY = _t('#1d2750', '#5f78b8'); CREAM = _t('#d9b99a', '#fff8e8', .4, .1); PORC = _t('#e3cfd2', '#ffffff', .4, .1)
WOOD = lambda p, n: mix(rgb('#7a4424'), rgb('#e0a066'), .48 + .36 * n[1] - .14 * n[2] + .1 * math.sin(p[1] * 3.1 + p[0] * 1.7 + p[2] * .9)); DARKW = lambda p, n: mix(rgb('#4a2820'), rgb('#a0664a'), .46 + .36 * n[1] - .14 * n[2] + .08 * math.sin(p[1] * 2.7 + p[0]))

def gear(c, R_, th, n, color, m=None, hole=.58, spokes=4, tooth=.17, hub=.22):
    """A cogwheel in x/y before m turns it. hole = 0 makes it solid, which is half as heavy. Returns shapes."""
    c, m = Vector(c), m or Matrix.Identity(3); bm = bmesh.new(); r0 = R_ * (1 - tooth); O = []
    for i in range(n):
        for u, r in ((0, r0), (.36, r0), (.5, R_), (.86, R_)): a = (i + u) / n * math.tau; O.append((math.cos(a) * r, math.sin(a) * r))
    ring_ = lambda k, z: [bm.verts.new(B(c + m @ Vector((x * k, y * k, z)))) for x, y in O]
    a, b = ring_(1, -th / 2), ring_(1, th / 2); N = len(O)
    for i in range(N): bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i]))
    if hole:
        q = [(math.cos(i / N * math.tau) * R_ * hole, math.sin(i / N * math.tau) * R_ * hole) for i in range(N)]; ia, ib = [[bm.verts.new(B(c + m @ Vector((x, y, z)))) for x, y in q] for z in (-th / 2, th / 2)]
        for i in range(N): j = (i + 1) % N; bm.faces.new((a[i], ia[i], ia[j], a[j])); bm.faces.new((b[i], b[j], ib[j], ib[i])); bm.faces.new((ia[i], ib[i], ib[j], ia[j]))
    else: bm.faces.new(a); bm.faces.new(b)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); out = [Shape(bm, color, 25)]
    if hole:
        for i in range(spokes): t = i / spokes * math.tau; d = Vector((math.cos(t), math.sin(t), 0)); out.append(box(tuple(c + m @ (d * R_ * (hole + hub) / 2)), (R_ * (hole - hub) + .1 * R_, R_ * .16, th * .7), color, m @ Matrix.Rotation(t, 3, 'Z')))
    if hub: out.append(lathe([(R_ * hub, -th * .8), (R_ * hub * 1.1, 0), (R_ * hub, th * .8)], color, 8, tuple(c), m @ rot(90, 0, 0), 25))
    return out

def windkey(at, k, color=BRASS, m=None):
    """A winding key: its stem starts at `at` and runs along +z, the two loops stand at its end. m turns it. About 2.6 k wide."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ (Vector((x, y, z)) * k)); M_ = m @ rot(90, 0, 0)
    out = [tube([P(0, 0, -.2), P(0, 0, .8), P(0, 0, 1.7)], [.2 * k, .16 * k, .2 * k], color, 7, 2), ball(P(0, 0, 1.6), .32 * k, color, sub=1)]
    return out + [ring(.62 * k, .2 * k, color, P(q * .74, 0, 1.75), M_ @ Matrix.Diagonal((1.05, 1, .82)), 14, 5) for q in (1, -1)]

def clockface(c, r, m=None, rim=BRASS, face='#fff6e0', ink='#2a2348', ticks=12, seg=28, deep=.16):
    """A dial looking along -z: rim, face, hour marks."""
    c, m = Vector(c), m or Matrix.Identity(3); M_ = m @ rot(-90, 0, 0); P = lambda x, y, z: tuple(c + m @ Vector((x, y, z)))
    out = [lathe([(r * 1.1, -deep * r), (r * 1.16, 0), (r * 1.08, deep * r), (r * .96, deep * r), (r * .94, deep * .45 * r)], rim, seg, tuple(c), M_, 25), lathe([(r * .97, 0), (r * .97, deep * .5 * r), (.02, deep * .5 * r)], face, seg, tuple(c), M_, 25)]
    for i in range(ticks):
        a = i / ticks * math.tau; big = i % max(1, ticks // 4) == 0; out.append(box(P(math.sin(a) * r * .8, math.cos(a) * r * .8, -deep * .55 * r), (r * (.1 if big else .055), r * (.22 if big else .14), r * .06), ink, m @ Matrix.Rotation(-a, 3, 'Z')))
    return out
def hand(c, L, w, color, m=None, back=.22):
    """One clock hand from c, pointing up."""
    return plate([(-w * .5, -L * back), (w * .5, -L * back), (w * .34, L * .5), (w * 1.1, L * .68), (0, L), (-w * 1.1, L * .68), (-w * .34, L * .5)], w * .5, color, m, c)

def joint(p, r, color=BRASS, m=None): return [ball(p, r, color, sub=1 if r < .5 else 2, hard=80), ring(r * .98, r * .2, color, p, m, 12, 4)]
def rivets(pts, r, color=BRASS): return [ball(tuple(p), r, color, sub=1, hard=80) for p in pts]
def spring(p0, p1, r, wire, color=BRASS, turns=4, seg=5):
    """A coil spring from p0 to p1."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; u = d.normalized(); s = u.cross(Vector((.3, .1, 1))).normalized(); o = u.cross(s); n = turns * 8
    return tube([p0 + d * (i / n) + (s * math.cos(i / 8 * math.tau) + o * math.sin(i / 8 * math.tau)) * r for i in range(n + 1)], [wire] * (n + 1), color, seg, n, 1, tuple(u))
def shell(c, r, lon, lat, thick, color, nu=8, nv=12, hard=50):
    """A curved plate cut from an oval, `thick` deep: lon in degrees from the front (-z) towards +x, lat from the equator up."""
    c = Vector(c); bm = bmesh.new(); G = []
    for k in (0, 1):
        g = []
        for i in range(nv + 1):
            la = math.radians(lat[0] + (lat[1] - lat[0]) * i / nv); row = []
            for j in range(nu + 1): lo = math.radians(lon[0] + (lon[1] - lon[0]) * j / nu); row.append(bm.verts.new(B(c + Vector((math.sin(lo) * math.cos(la) * (r[0] - k * thick), math.sin(la) * (r[1] - k * thick), -math.cos(lo) * math.cos(la) * (r[2] - k * thick))))))
            g.append(row)
        G.append(g)
    for g in G:
        for i in range(nv):
            for j in range(nu): bm.faces.new((g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]))
    a, b = G
    for i in range(nv):
        for j in (0, nu): bm.faces.new((a[i][j], a[i + 1][j], b[i + 1][j], b[i][j]))
    for j in range(nu):
        for i in (0, nv): bm.faces.new((a[i][j], b[i][j], b[i][j + 1], a[i][j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, hard)
def on(c, r, lon, lat, out=0.0):
    """A point on that oval."""
    lo, la = math.radians(lon), math.radians(lat); return tuple(Vector(c) + Vector((math.sin(lo) * math.cos(la) * (r[0] + out), math.sin(la) * (r[1] + out), -math.cos(lo) * math.cos(la) * (r[2] + out))))

def dial(c, r, m=None, face='#fff2d6', seg=9, ticks=4):
    """A clock for a house front: about 90 triangles, hands and all."""
    c, m = Vector(c), m or Matrix.Identity(3); P = lambda x, y, z: tuple(c + m @ Vector((x, y, z))); M_ = m @ rot(-90, 0, 0)
    return [lathe([(r * 1.16, -.1 * r), (r * 1.1, .14 * r), (r * .92, .1 * r), (.02, .1 * r)], lambda p, n: BRASS(p, n) if (Vector(p) - c).length > r * .97 else rgb(face), seg, tuple(c), M_, 25), box(P(r * .16, r * .24, -.16 * r), (r * .12, r * .74, r * .08), NAVY, m @ Matrix.Rotation(math.radians(-32), 3, 'Z')), box(P(-r * .18, r * .1, -.16 * r), (r * .14, r * .5, r * .08), CORAL, m @ Matrix.Rotation(math.radians(62), 3, 'Z'))]
