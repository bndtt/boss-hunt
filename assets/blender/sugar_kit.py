"""What everything in the Sugar Dynasty is made of: mochi, icing, chocolate, waffle, candy cane, whipped cream. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.4, z=.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .54 + k * n[1] - z * n[2])
JAMG, SYRUP, MINTG = '#ff3f86', '#ffa01e', '#2fe0b0'
PINKM = _t('#e88aa8', '#ffd6e2'); WHITEM = _t('#d8ccd4', '#fffaf4'); MATCHA = _t('#7fb05a', '#d8f0a8'); CHOC = _t('#4a2418', '#a8683e'); CHOCD = _t('#2c1612', '#6e4030'); MILKC = _t('#a8683c', '#eebc88'); WAFER = _t('#d0904a', '#ffe0a0'); CARAM = _t('#c0641c', '#ffc060'); ICING = _t('#e0d0dc', '#ffffff'); REDC = _t('#c81e3c', '#ff7a80'); MINTC = _t('#5cc8ac', '#d4fff0'); LEMON = _t('#e8b43a', '#fff4a4'); LILAC = _t('#a888d8', '#ecdcff'); JELLYR = _t('#d8244e', '#ff9ab0'); SILVER = _t('#8a94b0', '#f4f8ff'); BLUEC = _t('#5aa4e0', '#d0f0ff'); INKC = _t('#2a1a24', '#6a4a58'); SPONGE = lambda p, n: mix(rgb('#d89a58'), rgb('#ffe4ac'), .52 + .34 * n[1] - .1 * n[2] + .07 * math.sin(p[0] * 3.1) * math.sin(p[1] * 2.7 + p[2] * 2.3))
V3 = (0, 0, 1)
SPR = ('#ff5a8a', '#ffd23a', '#4ad8c0', '#9a7aff', '#ffffff')
def cane(pts, radii, c1=ICING, c2=REDC, n=12, seg=8, up=V3, fine=6, caps=True):
    """A stick of candy whose two colours wind round it: crisp stripes, no texture."""
    N = n * fine; path = catmull(pts, N); upv = Vector(up); out = []
    def P(u, a):
        x = max(0, min(1, u)) * N; i = min(int(x), N - 1); p = path[i].lerp(path[i + 1], x - i); t = (path[i + 1] - path[i]).normalized(); s = t.cross(upv)
        if s.length < 1e-3: s = t.cross(Vector((1, 0, .01)))
        s.normalize(); o = s.cross(t); r = lerp_list(radii, max(0, min(1, u))); return p + s * math.cos(a) * r + o * math.sin(a) * r
    for par, col in ((0, c1), (1, c2)):
        bm = bmesh.new()
        for i in range(-2, n):
            if i % 2 != par: continue
            lo = [bm.verts.new(B(P((i + 2 * j / seg) / n, j / seg * math.tau))) for j in range(seg + 1)]; hi = [bm.verts.new(B(P((i + 1 + 2 * j / seg) / n, j / seg * math.tau))) for j in range(seg + 1)]
            for j in range(seg):
                if (i + 1 + 2 * (j + 1) / seg) / n > 1e-6 and (i + 2 * j / seg) / n < 1 - 1e-6: bm.faces.new((lo[j], lo[j + 1], hi[j + 1], hi[j]))
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4); loose = [v for v in bm.verts if not v.link_faces]; loose and bmesh.ops.delete(bm, geom=loose, context='VERTS'); bm.normal_update()
        for f in bm.faces:
            c = Vector(R(f.calc_center_median())); near = min(path[::3], key=lambda q: (q - c).length)
            if (c - near).dot(Vector(R(f.normal))) < 0: f.normal_flip()
        out.append(Shape(bm, col, 70))
    return out + ([ball(tuple(path[0]), radii[0] * .98, c1, sub=1, hard=80), ball(tuple(path[-1]), radii[-1] * .98, c1, sub=1, hard=80)] if caps else [])
def icing(at, r, thick, color=ICING, n=9, L=1.0, seg=36, seed=1, m=None, dome=.25, inner=0):
    """Icing poured over a round top of radius r at `at`: it runs over the edge in n uneven drips, L long."""
    q = random.Random(seed); at, m = Vector(at), m or Matrix.Identity(3); hang = [q.uniform(.35, 1.0) for _ in range(n)]; bm = bmesh.new(); G = []
    def drop(a): x = a / math.tau * n; i = int(x) % n; f = x % 1; return L * (.18 + hang[i] * max(0, math.sin(f * math.pi)) ** 1.6)
    for k, y in ((inner / r if inner else .02, thick * (1 + dome)), (.55, thick * (1 + dome * .7)), (.93, thick), (1.05, thick * .5)): G.append([Vector((math.cos(j / seg * math.tau) * r * k, y, math.sin(j / seg * math.tau) * r * k)) for j in range(seg)])
    G.append([Vector((math.cos(a) * r * 1.07, -drop(a) * .8, math.sin(a) * r * 1.07)) for a in [j / seg * math.tau for j in range(seg)]]); G.append([Vector((math.cos(a) * r * .98, -drop(a), math.sin(a) * r * .98)) for a in [j / seg * math.tau for j in range(seg)]])
    V_ = [[bm.verts.new(B(at + m @ v)) for v in g] for g in G]
    for a, b in zip(V_, V_[1:]):
        for j in range(seg): k = (j + 1) % seg; bm.faces.new((a[j], a[k], b[k], b[j]))
    if not inner: bm.faces.new(V_[0])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum((f.normal.dot(B(m @ Vector((0, 1, 0)))) for f in bm.faces if abs(f.normal.dot(B(m @ Vector((0, 1, 0))))) > .8)) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return Shape(bm, color, 70)
def cream(at, r, h, color=ICING, m=None, seg=10, n=8, twist=2.2):
    """A piped swirl of whipped cream."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda y: tuple(at + m @ Vector((0, y, 0))); return tube([P(-.05 * h), P(.22 * h), P(.5 * h), P(.78 * h), P(h)], [r * .86, r, r * .72, r * .38, .02], color, seg, n, 1, tuple(m @ Vector(V3)), 60, twist, .17)
def macaron(at, r, color=PINKM, fill=ICING, m=None, seg=16, h=.95, lite=False):
    k = r * h; return lathe([(.02, -k), (r * .76, -k * .84), (r * 1.05, -k * .36), (r * .9, -k * .18), (r * .9, k * .18), (r * 1.05, k * .36), (r * .76, k * .84), (.02, k)] if lite else [(.02, -k), (r * .55, -k * .97), (r * .9, -k * .72), (r, -k * .42), (r * 1.05, -k * .32), (r * .98, -k * .2), (r * .92, -k * .19), (r * .92, k * .19), (r * .98, k * .2), (r * 1.05, k * .32), (r, k * .42), (r * .9, k * .72), (r * .55, k * .97), (.02, k)], (lambda p, n, c=Vector(at), mi=(m or Matrix.Identity(3)).inverted(): fill(p, n) if abs((mi @ (Vector(p) - c)).y) < k * .2 else color(p, n)), seg, at, m, 50)
def sprinkles(pts, L=.34, r=.09, seed=1):
    """pts = [(place, outward)...]; little sticks lying flat on whatever they fell on."""
    q = random.Random(seed); out = []
    for i, (p, o) in enumerate(pts): o = Vector(o).normalized(); s = o.cross(Vector((q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1)))).normalized(); p = Vector(p) + o * r * .4; out.append(tube([p - s * L / 2, p + s * L / 2], [r, r], SPR[i % 5], 4, 1, 1, tuple(o)))
    return out
def berry(at, k, m=None, leaf_=True):
    """A strawberry, point up."""
    at, m = Vector(at), m or Matrix.Identity(3); out = [lathe([(.3, -.75), (.72, -.6), (.86, -.1), (.68, .5), (.3, 1.0), (.02, 1.15)], JELLYR, 10, tuple(at), m @ Matrix.Scale(k, 3), 60)]
    return out + ([plate([(math.cos(i * math.pi / 5) * (.9 if i % 2 == 0 else .35) * k, math.sin(i * math.pi / 5) * (.9 if i % 2 == 0 else .35) * k) for i in range(10)], .12 * k, MATCHA, m @ rot(90, 0, 0), tuple(at + m @ Vector((0, -.74 * k, 0))))] if leaf_ else [])
def biscuit(at, r, thick, color=WAFER, m=None, seg=18, dots=0, dot=CHOC, seed=3, both=False):
    """A round biscuit in the x/z plane with chocolate pieces on top."""
    q = random.Random(seed); at, m = Vector(at), m or Matrix.Identity(3); out = [lathe([(.02, -thick / 2), (r * .94, -thick / 2), (r, -thick * .1), (r * .97, thick * .3), (r * .86, thick / 2), (.02, thick * .56)], color, seg, tuple(at), m, 45, lambda a, h: 1 + .02 * math.sin(a * 7))]
    for i in range(dots):
        a = i * 2.4 + seed; k = r * .82 * math.sqrt((i + .5) / dots)
        for s in ((1, -1) if both else (1,)): out.append(rock(tuple(at + m @ Vector((math.cos(a) * k, s * thick * .52, math.sin(a) * k))), (r * .22, thick * .6, r * .2), dot, i + seed, 8, m))
    return out
def grid(P, nu, nv, r, color, seg=3):
    """The ridges of a waffle on the patch P(u, v)."""
    return [tube([P(u / nu, v / 4) for v in range(5)], [r] * 5, color, seg, 4) for u in range(nu + 1)] + [tube([P(u / 4, v / nv) for u in range(5)], [r] * 5, color, seg, 4) for v in range(nv + 1)]
def drip(w, L, n, thick, color=ICING, m=None, at=(0, 0, 0), seed=1, h=.8):
    """A straight edge of icing w wide, hanging down in n uneven drops; its face looks along m's z."""
    q = random.Random(seed); pts = [(w / 2, h), (-w / 2, h)]
    for i in range(n): x = -w / 2 + w * i / n; s = w / n; d = L * q.uniform(.35, 1); pts += [(x + s * .06, -.1 * L), (x + s * .24, -d * .8), (x + s * .5, -d), (x + s * .76, -d * .8), (x + s * .94, -.1 * L)]
    bm = bmesh.new(); m = m or Matrix.Identity(3); at = Vector(at); F = [bm.verts.new(B(at + m @ Vector((x, y, thick / 2)))) for x, y in pts]; K = [bm.verts.new(B(at + m @ Vector((x, y, -thick / 2)))) for x, y in pts]
    for i in range(len(pts)): j = (i + 1) % len(pts); bm.faces.new((F[i], F[j], K[j], K[i]))
    for f in (bm.faces.new(F), bm.faces.new(K)): bmesh.ops.triangulate(bm, faces=[f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, color, 40)
def kiss(at, k, color=ICING, seg=6):
    """The cheapest dollop of cream there is."""
    x, y, z = at; return lathe([(.95 * k, y), (1.05 * k, y + .5 * k), (.55 * k, y + 1.1 * k), (.02, y + 1.9 * k)], color, seg, (x, 0, z), None, 50)
def slab(size, color, at, m=None): return box(at, size, color, m, min(size) * .12)
def lolly(at, r, c1, c2, m=None, stick=None, seg=16, turns=13):
    """A lollipop whose face looks along m's -z; stick = where its stick ends."""
    at, m = Vector(at), m or Matrix.Identity(3); o = [lathe([(.02, -.2 * r), (r * .84, -.17 * r), (r, 0), (r * .84, .17 * r), (.02, .2 * r)], c1, seg, tuple(at), m @ rot(90, 0, 0), 50)]
    for q in (1, -1): o.append(tube([at + m @ Vector((math.cos(k * .8) * r * (.06 + .066 * k), math.sin(k * .8) * r * (.06 + .066 * k), -q * r * (.2 - .008 * k))) for k in range(turns)], [r * .09] * turns, c2, 3, turns + 5, 1, tuple(m @ Vector((0, 0, 1)))))
    return o + ([tube([at, stick], [r * .1, r * .1], ICING, 6, 1, 1, (.1, .2, 1))] if stick else [])
