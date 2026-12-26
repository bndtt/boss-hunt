"""What everything in the Foldaway Isles is made of: printed paper, creased, with a pale cut edge along every fold. Use after `from kit import *`.
A sheet is a list of flat outlines (`polys`); fold() turns them into shapes, two-sided when `back` is given."""
from kit import *
CUTL, CUTD = '#fff0d6', '#cdb48c'
V3 = (0, 0, 1)
def _t(lo, hi, k=.36, z=.13): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2] + .1 * math.sin(n[0] * 5.1 + n[2] * 3.3))
class Paper:
    """lo..hi = the colour from a shaded to a lit fold. pat = stripe, line, check, dot or tri, printed in ink (lo, hi), `size` studs apart, turned by `turn` degrees."""
    def __init__(s, lo, hi, pat=None, ink=('#d8ccb8', '#fffaf0'), size=1.0, turn=0): s.main, s.ink, s.pat, s.size, s.turn, s.a = _t(lo, hi), _t(*ink), pat, size, turn, (lo, hi, pat, ink, size, turn)
    def but(s, pat=None, ink=None, size=None, turn=0): return Paper(s.a[0], s.a[1], pat, ink or s.a[3], size or s.a[4], turn)
CORAL, SUN, TEAL, COBALT, VIOLET, LEAF, ROSE, CREAM = Paper('#a82a34', '#ff8a72'), Paper('#c07a10', '#ffd95a'), Paper('#0c6a70', '#5cdcc8'), Paper('#1c3c9c', '#6ea6ff'), Paper('#4c2a94', '#b08cf4'), Paper('#2c7a30', '#a4e05c'), Paper('#b03a74', '#ffa6c8'), Paper('#d8c096', '#fff0d2')
CARD, CARDD, RULED = Paper('#8a5a30', '#e6b078'), Paper('#64401f', '#b8834e'), Paper('#8c9cc0', '#eef2fa', 'line', ('#4a78cc', '#78a8f0'), .62)
HUES = (CORAL, SUN, TEAL, VIOLET, LEAF, COBALT, ROSE)
INKP = '#1c1630'; GOLDP = _t('#a4640c', '#ffdf6a')

def _normal(p):
    n = Vector((0, 0, 0))
    for a, b in zip(p, p[1:] + p[:1]): n += Vector(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
    return n.normalized() if n.length > 1e-9 else Vector((0, 1, 0))
def _flat(p): # a bent outline becomes two triangles, and so gets its crease
    if len(p) != 4: return [p]
    n = _normal(p); c = sum(p, Vector()) / 4
    if max(abs((q - c).dot(n)) for q in p) < .03: return [p]
    return [[p[0], p[1], p[2]], [p[0], p[2], p[3]]] if (p[0] - p[2]).length <= (p[1] - p[3]).length else [[p[0], p[1], p[3]], [p[1], p[2], p[3]]]
def _shape(faces, color):
    bm = bmesh.new()
    for f in faces: bm.faces.new([bm.verts.new(B(q)) for q in f])
    bm.normal_update(); return Shape(bm, color, 1)
def _inset(q, w):
    m = len(q)
    for k in (w, w * .6, w * .35):
        N = [Vector((-(b - a).y, (b - a).x)).normalized() for a, b in zip(q, q[1:] + q[:1])]; r = []
        for i in range(m):
            d = 1 + N[i - 1].dot(N[i])
            if d < .02: break
            r.append(q[i] + (N[i - 1] + N[i]) * (k / d))
        if len(r) == m and all((r[(i + 1) % m] - r[i]).dot(q[(i + 1) % m] - q[i]) > 0 for i in range(m)): return r
def _clip(q, d, lo, hi):
    for s, lim in ((1, lo), (-1, -hi)):
        o = []
        for a, b in zip(q, q[1:] + q[:1]):
            x, y = a.dot(d) * s - lim, b.dot(d) * s - lim
            if x >= 0: o.append(a)
            if (x > 0) != (y > 0) and abs(x - y) > 1e-9 and x * y < 0: o.append(a.lerp(b, x / (x - y)))
        q = o
        if len(q) < 3: return []
    return q
def _inside(p, q):
    c = False
    for a, b in zip(q, q[1:] + q[:1]):
        if (a.y > p.y) != (b.y > p.y) and p.x < (b.x - a.x) * (p.y - a.y) / (b.y - a.y) + a.x: c = not c
    return c
def fold(polys, paper, back=None, edge=.13, th=.12, at=None):
    """polys -> [(shape, material)...]. edge = width of the pale border (0 = none). at = a point inside a closed body: every face then looks away from it."""
    out = {}; cut = []; put_ = lambda pap, k, f: out.setdefault((pap, k), []).append(f)
    def lay(p, pap):
        n = _normal(p); u = Vector((0, 1, 0)).cross(n); u = u.normalized() if u.length > .02 else Vector((1, 0, 0)); v = n.cross(u); h = p[0].dot(n); q = [Vector((a.dot(u), a.dot(v))) for a in p]; up = lambda c, e=0: u * c.x + v * c.y + n * (h + e); r = _inset(q, edge) if edge else q
        if r and edge:
            for i in range(len(q)): j = (i + 1) % len(q); cut.append([up(q[i]), up(q[j]), up(r[j]), up(r[i])])
        r = r or q
        if pap.pat in ('stripe', 'line', 'check'):
            a = math.radians(pap.turn); d = Vector((math.sin(a), math.cos(a))); e = Vector((d.y, -d.x)); z = pap.size; s = [c.dot(d) for c in r]; f = .5 if pap.pat != 'line' else .16
            for i in range(math.floor(min(s) / z), math.floor(max(s) / z) + 1):
                for k, (x, y) in enumerate(((i * z, (i + f) * z), ((i + f) * z, (i + 1) * z))):
                    g = _clip(r, d, x, y)
                    if not g: continue
                    if pap.pat == 'check':
                        t = [c.dot(e) for c in g]
                        for j in range(math.floor(min(t) / z * 2), math.floor(max(t) / z * 2) + 1):
                            g2 = _clip(g, e, j * z / 2, (j + 1) * z / 2); g2 and put_(pap, 'ink' if (j + k) % 2 else 'main', [up(c) for c in g2])
                    else: put_(pap, 'main' if k else 'ink', [up(c) for c in g])
        else:
            put_(pap, 'main', [up(c) for c in r])
            if pap.pat in ('dot', 'tri'):
                z = pap.size; lo, hi = [Vector((f(c[i] for c in r) for i in (0, 1))) for f in (min, max)]; j = math.floor(lo.y / (z * .86))
                while j * z * .86 < hi.y:
                    i = math.floor(lo.x / z) - 1
                    while i * z < hi.x + z:
                        c = Vector(((i + .5 * (j % 2)) * z, j * z * .86)); D = [c + Vector((math.cos(k / 6 * math.tau), math.sin(k / 6 * math.tau))) * z * .27 for k in range(6)] if pap.pat == 'dot' else [c, c + Vector((z * .8, 0)), c + Vector((z * .4, z * .66))]; i += 1
                        if all(_inside(x, r) for x in D): put_(pap, 'ink', [up(x, .05) for x in D])
                    j += 1
    P = []
    for p in polys:
        p = [Vector(q) for q in p]
        for q in _flat(p):
            if at is not None and (sum(q, Vector()) / len(q) - Vector(at)).dot(_normal(q)) < 0: q = q[::-1]
            P.append(q)
    if back is None: [lay(q, paper) for q in P]
    else:
        key = lambda a: tuple(round(x, 2) for x in a); seen = {}
        for q in P:
            for a, b in zip(q, q[1:] + q[:1]): k = frozenset((key(a), key(b))); seen[k] = seen.get(k, 0) + 1
        crease = {}
        for q in P:
            n = _normal(q) * th / 2; c = sum(q, Vector()) / len(q); lay([a + n for a in q], paper); lay([a - n for a in q][::-1], back)
            for a, b in zip(q, q[1:] + q[:1]):
                e = frozenset((key(a), key(b)))
                if seen[e] == 2: # two folds lean apart on one side of their crease: a strip closes the gap
                    if e in crease:
                        a2, b2, n2 = crease[e]
                        for s in (1, -1): f = [a + n * s, b + n * s, b + n2 * s, a + n2 * s]; (n - n2).length > .02 * th and cut.append(f if _normal(f).dot((n + n2) * s) > 0 else f[::-1])
                    crease[e] = (a, b, n)
                if seen[e] == 1: f = [a + n, a - n, b - n, b + n]; cut.append(f if _normal(f).dot((a + b) / 2 - c) > 0 else f[::-1])
    R_ = [(_shape(f, getattr(pap, k)), 'm') for (pap, k), f in out.items()]
    return R_ + ([(_shape(cut, _t(CUTD, CUTL, .3)), 'm')] if cut else [])

def mx(polys): return [[Vector((-q[0], q[1], q[2])) for q in p][::-1] for p in polys]
def moved(polys, at=(0, 0, 0), m=None, k=1.0): at, m = Vector(at), m or Matrix.Identity(3); return [[at + m @ Vector(q) * k for q in p] for p in polys]
def outward(polys, at):
    o = []
    for p in polys: p = [Vector(q) for q in p]; o.append(p if (sum(p, Vector()) / len(p) - Vector(at)).dot(_normal(p)) >= 0 else p[::-1])
    return o
def tubep(pts, radii, sides=4, turn=45, up=V3, flat=1.0, caps=True):
    """A folded pipe along straight pieces: polys, looking outwards. A radius of 0 makes a point."""
    P = [Vector(p) for p in pts]; n = len(P); G = []; upv = Vector(up)
    for i, p in enumerate(P):
        t = ((P[min(i + 1, n - 1)] - p).normalized() + (p - P[max(i - 1, 0)]).normalized()).normalized(); s = t.cross(upv); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); o = s.cross(t).normalized(); r = radii[i]
        G.append([p + s * math.cos(a) * r + o * math.sin(a) * r * flat for a in [math.radians(turn) + j / sides * math.tau for j in range(sides)]] if r > .001 else [p] * sides)
    F = []
    for i in range(n - 1):
        a, b, c = G[i], G[i + 1], (P[i] + P[i + 1]) / 2
        for j in range(sides):
            k = (j + 1) % sides; f = [a[j], a[k], b[k], b[j]] if radii[i] > .001 and radii[i + 1] > .001 else [a[j], a[k], b[j]] if radii[i] > .001 else [a[j], b[k], b[j]]; F += outward([f], c)
    if caps: F += [outward([G[e]], P[e] + (P[e2] - P[e]) * .1)[0] for e, e2 in ((0, 1), (-1, -2)) if radii[e] > .001]
    return F
def boxp(c, size, m=None, top=1.0):
    c, m = Vector(c), m or Matrix.Identity(3); w, h, d = [x / 2 for x in size]; V = lambda x, y, z: c + m @ Vector((x * w * (top if y > 0 else 1), y * h, z * d * (top if y > 0 else 1)))
    return outward([[V(-1, -1, -1), V(1, -1, -1), V(1, 1, -1), V(-1, 1, -1)], [V(-1, -1, 1), V(1, -1, 1), V(1, 1, 1), V(-1, 1, 1)], [V(1, -1, -1), V(1, -1, 1), V(1, 1, 1), V(1, 1, -1)], [V(-1, -1, -1), V(-1, -1, 1), V(-1, 1, 1), V(-1, 1, -1)], [V(-1, 1, -1), V(1, 1, -1), V(1, 1, 1), V(-1, 1, 1)], [V(-1, -1, -1), V(1, -1, -1), V(1, -1, 1), V(-1, -1, 1)]], c)
def sections(rows, close=True):
    """A body from outlines with the same number of corners, one behind the other."""
    R_ = [[Vector(p) for p in r] for r in rows]; n = len(R_[0]); F = []
    for a, b in zip(R_, R_[1:]):
        c = (sum(a, Vector()) + sum(b, Vector())) / (2 * n)
        for j in range(n): k = (j + 1) % n; f = [q for i, q in enumerate([a[j], a[k], b[k], b[j]]) if i == 0 or (q - [a[j], a[k], b[k], b[j]][i - 1]).length > 1e-3]; len(f) > 2 and F.extend(outward([f], c))
    if close: F += outward([R_[0]], sum(R_[1], Vector()) / n) + outward([R_[-1]], sum(R_[-2], Vector()) / n)
    return F
def half(*pts): return list(pts) + [(-x, y, z) for x, y, z in pts[::-1] if abs(x) > 1e-6]
def band(c, r, w, m=None, seg=12, a0=0, a1=360):
    """A paper ring round m's y axis: one sheet for fold(..., back=...)."""
    c, m = Vector(c), m or Matrix.Identity(3); n = seg + (a1 - a0 < 360); A = [math.radians(a0 + (a1 - a0) * i / seg) for i in range(n)]; V = [[c + m @ Vector((math.cos(a) * r, y, math.sin(a) * r)) for y in (-w / 2, w / 2)] for a in A]
    return [outward([[V[i][0], V[(i + 1) % n][0], V[(i + 1) % n][1], V[i][1]]], c)[0] for i in range(seg)]
def crane(k=1.0, wings=28, neck=1.0, chord=.35):
    """A folded crane at the origin, looking along -z, about 2k across. Returns (body polys, wing polys); the wings need a back."""
    s = lambda *p: Vector(p) * k; Fr, Bk, L, R_, Bt = s(0, .1, -.4), s(0, .1, .4), s(-.17, .14, 0), s(.17, .14, 0), s(0, -.3, 0); body = [[Fr, R_, Bt], [R_, Bk, Bt], [Bk, L, Bt], [L, Fr, Bt], [Fr, L, Bk, R_]]
    def spike(a, w, tip, up_): a, tip = Vector(a), Vector(tip); t = (tip - a).normalized(); x = Vector((1, 0, 0)); o = x.cross(t); q = [a + x * w, a - x * w, a - o * w * up_]; return outward([[q[0], q[1], tip], [q[1], q[2], tip], [q[2], q[0], tip]], sum(q, tip) / 4)
    hd = s(0, .72 * neck, -.92); body += spike(s(0, .04, -.24), .14 * k, hd, 1.5) + spike(hd + s(0, -.05, .06), .075 * k, s(0, .5 * neck, -1.2), 1.4) + spike(s(0, .04, .24), .14 * k, s(0, .62, 1.05), -1.5)
    c, n = math.cos(math.radians(wings)), math.sin(math.radians(wings)); rm, tip = s(.05, .27, .02), s(c * 1.12, .14 + n * 1.12, .16); W_ = [[s(.07, .14, -chord), tip, rm], [rm, tip, s(.07, .14, chord)]]
    W_ = [p if _normal(p).y > 0 else p[::-1] for p in W_]; return body, W_ + mx(W_)
def add_crane(a, sg, at, k, paper, m=None, wings=28, back=None, edge=0, mat='m', top=None):
    b, w = crane(k, wings); [a.add(sg, s, mat if mt == 'm' else mt) for ps, pap, bk in ((b, paper, None), (w, top or paper, back or paper)) for s, mt in fold(moved(ps, at, m), pap, bk, edge if bk else 0, .03 * k)]
def disc(at, r, color, m=None, seg=10, th=.12):
    """A round piece of paper glued on, looking along m's -z."""
    return lathe([(.02, 0), (r, 0), (r, th), (.02, th)], color, seg, at, (m or Matrix.Identity(3)) @ rot(-90, 0, 0), 20)
def eyep(a, sg, c, r, m=None, look=(0, 0), white='#f4ecdc', lid=None, iris=INKP):
    """An eye cut out with scissors: white, black, a bit of light; lid = paper folded down over it."""
    c, m = Vector(c), m or Matrix.Identity(3); P = lambda x, y, z: tuple(c + m @ Vector((x, y, z)) * r); a.add(sg, disc(P(0, 0, 0), r, white, m, 10, .16 * r)); a.add(sg, disc(P(look[0] * .3, look[1] * .3, -.16), r * .62, iris, m, 9, .1 * r)); a.add(sg, disc(P(look[0] * .3 + .2, look[1] * .3 + .24, -.26), r * .2, '#ffffff', m, 6, .06 * r), 'g')
    if lid: [a.add(sg, s, mt) for s, mt in fold([[P(-1.15, .1, -.3), P(1.15, .1, -.3), P(1.1, 1.15, .1), P(-1.1, 1.15, .1)]], lid, lid, .07 * r, .1 * r)]
def F(a, sg, polys, paper, back=None, edge=.13, th=.12, at=None): [a.add(sg, s, mt) for s, mt in fold(polys, paper, back, edge, th, at)]
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
