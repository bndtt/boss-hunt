"""What everything in the Storm Isles is made of: wet planks, torn sails, green copper, rope, barnacles, lightning. Use after `from kit import *`."""
from kit import *
GHOST, BOLT, EMBER = '#8fd81c', '#ffc81e', '#f0641c'
def _t(lo, hi, k=.44, z=.14): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
WETW = lambda p, n: mix(rgb('#38262a'), rgb('#94705c'), .46 + .38 * n[1] - .14 * n[2] + .1 * math.sin(p[1] * 2.3 + p[0] * .7)); DECK = lambda p, n: mix(rgb('#6a4a3a'), rgb('#cfa27c'), .46 + .38 * n[1] - .14 * n[2] + .08 * math.sin(p[0] * 2.9))
SAIL = _t('#a8957a', '#f6ecd2'); RUST = _t('#8a3420', '#e8845a'); COPPERG = _t('#1f6a5c', '#84dcb8'); IRONS = _t('#2a3140', '#7c8ca4'); ROPE = _t('#8a6a3c', '#e4c88c'); REDS = _t('#a02228', '#ff6e58'); BONES = _t('#a8a08c', '#fffbea'); BARN = _t('#8a94a0', '#eef4f4'); CLOUD = _t('#4a4a66', '#b4b4cc'); FOAM = _t('#a8c8cc', '#ffffff'); SEA = _t('#1c5a66', '#6ac8c4'); BASALT = _t('#2c3240', '#76849a'); BRASSO = _t('#8a5c1c', '#f0c45c')
V3 = (0, 0, 1)
def barnacles(pts, r, seed=1):
    """Little cones with a hole, wherever the sea had time. pts = [(place, outward)...]."""
    q = random.Random(seed); out = []
    for p, o in pts:
        o = Vector(o).normalized(); s = o.cross(Vector((.2, .1, 1))).normalized(); m = Matrix((s, o, s.cross(o))).transposed(); k = r * q.uniform(.6, 1.2); out.append(lathe([(k, -.1 * k), (k * .55, k * .8), (k * .3, k * .8), (.02, k * .4)], BARN, 6, tuple(p), m, 20))
    return out
def bolt(p0, p1, w, color=BOLT, n=5, seed=1, up=V3):
    """A stroke of lightning, thick to thin."""
    q = random.Random(seed); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; s = d.cross(Vector(up)).normalized(); P = [p0] + [p0 + d * (i / n) + s * (1 if i % 2 else -1) * d.length * .09 * q.uniform(.6, 1.3) for i in range(1, n)] + [p1]; out = []
    for i, (a, b) in enumerate(zip(P, P[1:])): out.append(tube([a, b + (b - a) * .06], [w * (1 - .75 * i / n), w * (1 - .75 * (i + 1) / n)], color, 4, 1, .6, up))
    return out
def battensail(foot, w, h, lean=0, belly=2.0, color=SAIL, trim=RUST, ribs=5, m=None, torn=0, nu=6, both=True):
    """The ribbed sail of a junk standing on `foot`, w wide towards +x, h high; the upper edge rises away from the mast."""
    foot, m = Vector(foot), m or Matrix.Identity(3); rows = []; out = []; q = random.Random(int(w * 10 + h))
    P = lambda u, v: foot + m @ Vector((w * (u * (1 - .18 * v * v) + lean * v), h * (v * (.8 + .2 * u)) - (.05 * h * (1 - u) * v), belly * math.sin(u * math.pi) * (.5 + .5 * math.sin(v * math.pi))))
    for j in range(ribs * 2 + 1): rows.append([P(i / nu, j / (ribs * 2)) for i in range(nu + 1)])
    bm = bmesh.new(); A = [[bm.verts.new(B(v)) for v in r] for r in rows]; C = [[bm.verts.new(B(v + m @ Vector((0, 0, .12)))) for v in r] for r in rows]
    for j in range(ribs * 2):
        for i in range(nu):
            if torn and q.random() < torn: continue
            bm.faces.new((A[j][i], A[j][i + 1], A[j + 1][i + 1], A[j + 1][i])); bm.faces.new((C[j][i], C[j + 1][i], C[j + 1][i + 1], C[j][i + 1]))
    lone = [v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm, geom=lone, context='VERTS') if lone else None; bm.normal_update(); fwd = m @ Vector((0, 0, 1))
    for f in bm.faces:
        f.normal_update()
    out.append(Shape(bm, lambda p, n: mix(color(p, (n[0], abs(n[1]) * .6 + .2, -abs(n[2]))), trim(p, n), .25 * (.5 + .5 * math.sin(p[1] * 1.1))), 60))
    for j in range(ribs + 1): v = j / ribs; out.append(tube([P(-.02, v) - m @ Vector((0, 0, .1)), P(.5, v) - m @ Vector((0, 0, .1)), P(1.03, v) - m @ Vector((0, 0, .1))], [h * .012 + .06] * 3, trim, 5, 4))
    return out
def slantern(at, k, glow=GHOST, frame=IRONS):
    """A ship's lantern hanging from `at`."""
    x, y, z = at; return [(tube([(x, y, z), (x, y - .5 * k, z)], [.06 * k, .06 * k], frame, 4, 1, 1, V3), 'm'), (lathe([(.12 * k, y - .4 * k), (.62 * k, y - .75 * k), (.55 * k, y - .9 * k)], frame, 6, (x, 0, z), hard=20), 'm'), (lathe([(.42 * k, y - .9 * k), (.5 * k, y - 1.4 * k), (.42 * k, y - 1.9 * k)], glow, 6, (x, 0, z), hard=20), 'g'), (lathe([(.5 * k, y - 1.86 * k), (.56 * k, y - 2.0 * k), (.2 * k, y - 2.2 * k)], frame, 6, (x, 0, z), hard=20), 'm')]
def ropecoil(at, r, n=3, th=.16, m=None): return [ring(r * (1 - .04 * i), th, ROPE, tuple(Vector(at) + (m or Matrix.Identity(3)) @ Vector((0, th * 1.7 * i, 0))), m, 14, 4) for i in range(n)]
def crest(P, w, h, color=SEA, seg=8):
    """A breaking wave along the points P: a wall that curls over towards -z, foam on its lip."""
    path = catmull(P, seg * 2); bm = bmesh.new(); prof = [(.9, 0), (.62, .3), (.42, .62), (.2, .88), (-.18, 1.0), (-.56, .9), (-.66, .66), (-.42, .74), (-.08, .72), (.12, .5), (.1, .2), (-.1, 0)]; R_ = []
    for i, p in enumerate(path): u = i / (len(path) - 1); k = .35 + .65 * math.sin(math.pi * min(1, max(0, u))) ** .7; R_.append([p + Vector((0, y * h * k, z * w * k)) for z, y in prof])
    G = [[bm.verts.new(B(v)) for v in r] for r in R_]
    for a, b in zip(G, G[1:]):
        for j in range(len(prof)): j2 = (j + 1) % len(prof); bm.faces.new((a[j], a[j2], b[j2], b[j]))
    bm.faces.new(G[0]); bm.faces.new(G[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); y0 = min(p.y for p in path); out = [Shape(bm, lambda p, n: mix(color(p, n), FOAM(p, n), smooth(.7, .95, (p[1] - y0) / h)), 60)]
    for i in range(1, len(path) - 1, 2): u = i / (len(path) - 1); k = .35 + .65 * math.sin(math.pi * u) ** .7; out.append(ball(tuple(path[i] + Vector((0, h * k * .78, -w * k * .62))), (h * .1, h * .08, h * .09), FOAM, sub=1))
    return out
def painted(top, line=.74, lo=('#38262a', '#94705c')):
    """Planks with a band of old paint under the rail; for hull(), whose colours get the place inside the hull."""
    a, b = rgb(lo[0]), rgb(lo[1]); return lambda q, n: mix(mix(a, b, .46 + .36 * n[1] - .16 * n[2] + .1 * math.sin(q[1] * 2.6)), top(q, n), smooth(line - .015, line + .015, q[3]))
def hull(L, W, H, at=(0, 0, 0), m=None, color=None, nz=8, np_=4, sheer=.3, rake=.3, cut=1.0, trim=RUST, deck=DECK, rail=True):
    """A ship's hull, L long with its bow at -z, W half as wide as it is, H high amidships. cut < 1 = only that much of it, counted from the bow."""
    at, m = Vector(at), m or Matrix.Identity(3); inv = m.inverted(); color = color or painted(REDS); bm = bmesh.new(); R_ = []; side = {1: [], -1: []}; K = lambda p: at + m @ Vector(p)
    for i in range(nz + 1):
        u = cut * i / nz; bow = max(0, 1 - u / .34); w = W * max(.05, (1 - bow ** 2.1) * (1 - .3 * smooth(.6, 1, u))); top = H * (1 + sheer * abs(2 * u - 1) ** 2.2); keel = H * (.5 * bow ** 2.4 + .22 * smooth(.8, 1, u)); row = []
        z = lambda y: L * (u - .5) - rake * H * (y / H) * bow
        for j in range(-np_, np_ + 1): t = j / np_; y = keel + (top - keel) * abs(t) ** 1.8; row.append(K((w * math.sin(t * math.pi / 2), y, z(y))))
        row += [K((w * .86, top, z(top))), K((w * .82, top - .16 * H, z(top))), K((-w * .82, top - .16 * H, z(top))), K((-w * .86, top, z(top)))]; R_.append([bm.verts.new(B(v)) for v in row]); [side[q].append(K((q * w * 1.02, top - .02 * H, z(top)))) for q in (1, -1)]
    for a, b in zip(R_, R_[1:]):
        for j in range(len(a)): k = (j + 1) % len(a); bm.faces.new((a[j], a[k], b[k], b[j]))
    bm.faces.new(R_[0]); bm.faces.new(R_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def look(p, n): q = inv @ (Vector(p) - at); u = q.z / L + .5; return color((q.x, q.y, q.z, q.y / (H * (1 + sheer * abs(2 * max(0, min(1, u)) - 1) ** 2.2))), tuple(inv @ Vector(n)))
    return [Shape(bm, look, 35)] + ([tube(side[q], [H * .035 + .08] * 3, trim, 4, nz) for q in (1, -1)] if rail else [])
def links(path, r, color=IRONS, n=10, thick=.28):
    """chain() with half the triangles, for scenery."""
    P = catmull(path, n); out = []
    for i in range(n): d = P[i + 1] - P[i]; L = d.length; d.normalize(); s = d.cross(Vector((.2, .1, 1))).normalized(); o = d.cross(s); s, o = (s, o) if i % 2 else (o, -s); out.append(ring(r, r * thick, color, tuple((P[i] + P[i + 1]) / 2), Matrix((d, o, s)).transposed() @ Matrix.Diagonal((L * .74 / r, 1, .74)), 7, 3))
    return out
def anchor(at, k, m=None, color=IRONS, stock=WETW):
    """A ship's anchor, its crown at `at`, 10 k high."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z=0: tuple(at + m @ Vector((x * k, y * k, z * k))); out = [tube([P(0, 0), P(0, 5), P(0, 9.2)], [.62 * k, .46 * k, .4 * k], color, 7, 3, 1, V3), ring(.95 * k, .22 * k, color, P(0, 10), m @ rot(90, 0, 0), 11, 4), tube([P(-3.6, 8, 0), P(0, 8.2, 0), P(3.6, 8, 0)], [.3 * k, .5 * k, .3 * k], stock, 6, 4), tube([P(-4.4, 3.9), P(-3.5, 1.6), P(0, 0), P(3.5, 1.6), P(4.4, 3.9)], [.22 * k, .5 * k, .72 * k, .5 * k, .22 * k], color, 7, 10, .8, V3)]
    return out + [plate([(-1.15 * k, -.3 * k), (0, -.9 * k), (1.15 * k, -.3 * k), (0, 2.1 * k)], .5 * k, color, m @ rot(0, 0, -q * 26), P(4.2 * q, 3.7), .3) for q in (1, -1)]
