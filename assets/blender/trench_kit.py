"""What everything in Leviathan Trench is made of: membranes on rays, light organs, scaled skins, needle teeth, horn and shell plates. Use after `from kit import *`.
Every kind of animal has one colour of light and one pattern of it, so that a herd can be told from far away in the dark."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape
from sculpt import loft
BG = (.010, .026, .050)
LIME, LIMEL = '#5cac08', '#9cd828'      # Gloomfang: lines along the flank
FORGE, FORGEL = '#d04c06', '#f08c18'    # Emberfist: cracks and joints
BLUE, BLUEL = '#1458d0', '#3c90f0'      # Nightmantle: tips and eyes
RED, REDL = '#b8101c', '#ec3c30'        # Dreadhelm: seams of its armour
ROSE, ROSEL = '#c4147c', '#ec50a8'      # the siren: hems
AQUA, AQUAL = '#0c9484', '#34c8ac'      # the leviathan
GOLDE, GOLDEL = '#e08c08', '#fccc50'
PIT = '#080c18'
GLASS = _t('#647c8c', '#b8ccd0'); IVO, IVOD = _t('#a09478', '#f4ead0'), _t('#6c6454', '#b8ac90'); GUMS = _t('#401830', '#94406c')

def ring_at(L, u, a, k=1.0): t, sd, o = L.frame(u); r = L.r(u) * k; return L.pos(u) + sd * math.cos(a) * r + o * math.sin(a) * r * L.flat
def out_at(L, u, a): t, sd, o = L.frame(u); return (sd * math.cos(a) + o * math.sin(a)).normalized()
def skin_(L, u0, u1, n, col, seg=14, k=1.0): return loft([[ring_at(L, u0 + (u1 - u0) * i / n, j / seg * math.tau, k) for j in range(seg)] for i in range(n + 1)], col, 50)
def belly(L, u0, u1, n, a=58, at=180, k=1.05, cols=(IVO, IVOD)):
    """Plates across one side of a limb, each lying over the next. With up = x, 0 degrees is its back and 180 its belly."""
    F = [[], []]
    for i in range(n):
        v0, v1 = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1.12) / n
        for j in range(5):
            A = [math.radians(at - a + 2 * a * (j + q) / 5) for q in (0, 1)]; W = lambda v, b, kk: ring_at(L, v, b, kk); nr = W(v0, (A[0] + A[1]) / 2, 1) - L.pos(v0)
            F[0].append(facing([W(v0, A[0], k + .1), W(v0, A[1], k + .1), W(v1, A[1], k), W(v1, A[0], k)], nr)); F[1].append(facing([W(v0, A[0], k + .1), W(v0, A[1], k + .1), W(v0, A[1], k - .1), W(v0, A[0], k - .1)], L.pos(v0) - L.pos(v1)))
    return [_shape(F[0], cols[0]), _shape(F[1], cols[1])]

# ---- light organs
def lens(p, n, r, h=.5, seg=6, long=1.0, d=None):
    """Points of a low faceted lens on a surface: the outline and its top. d = direction it is stretched in."""
    p, n = Vector(p), Vector(n).normalized(); a = Vector(d) if d else n.cross(UP); a = a - n * a.dot(n); a = a.normalized() if a.length > 1e-3 else n.orthogonal().normalized(); b = n.cross(a); return [p + (a * math.cos(t) * long + b * math.sin(t)) * r for t in [i / seg * math.tau for i in range(seg)]], p + n * r * h
def organs(P, col, rim=PIT, seg=6):
    """Light organs: [(point, normal, radius[, stretch, direction])...] -> [(a dark socket, 'm'), (the light, 'g')]."""
    F, G = [], []
    for q in P:
        p, n, r = Vector(q[0]), Vector(q[1]).normalized(), q[2]; lg, d = (q[3], q[4]) if len(q) > 3 else (1.0, None)
        O, t = lens(p - n * r * .1, n, r * 1.42, .55, seg, lg, d); I, ti = lens(p + n * r * .22, n, r, .62, seg, lg, d)
        for i in range(seg): F.append(facing([O[i], O[(i + 1) % seg], t], n)); G.append(facing([I[i], I[(i + 1) % seg], ti], n))
    return [(_shape(F, rim), 'm'), (_shape(G, col), 'g')]
def flank(L, us, a, r, both=True):
    """Places for organs along a limb at angle a (degrees), on both sides: 90 and 270 are its flanks when up = x."""
    return [(ring_at(L, u, math.radians(b), 1.02), out_at(L, u, math.radians(b)), r(u) if callable(r) else r, 1.5, L.frame(u)[0]) for u in us for b in ((a, -a) if both else (a,))]

# ---- membranes
def fin(base, tips, cols, ray=None, r=.12, dip=.3, bend=(0, 0, 0), nu=3, th=.05, side=None, light=None, tear=None, mid=True):
    """A skin between rays. base[i] -> tips[i] is one ray; bend moves its middle (a vector or f(i)); the hem hangs through by dip between two rays. cols = (front, back) as f(p, n, u).
    ray = its colour, light = (colour, radius): a bead at every tip. tear(i) = how much of the skin between rays i and i + 1 is left. Returns [(shape, material)...]."""
    base, tips = [Vector(p) for p in base], [Vector(p) for p in tips]; bd = bend if callable(bend) else (lambda i, b=Vector(bend): b); R_ = lambda i, u: base[i].lerp(tips[i], u) + Vector(bd(i)) * 4 * u * (1 - u); out_ = []; Q = []
    for i in range(len(base) - 1):
        e = tear(i) if tear else 1.0
        for k in range(nu):
            u0, u1 = e * k / nu, e * (k + 1) / nu; m = lambda u: (R_(i, u) + R_(i + 1, u)) / 2 - (R_(i, u) + R_(i + 1, u) - base[i] - base[i + 1]) / 2 * dip * u
            if mid: Q += [([R_(i, u0), m(u0), m(u1), R_(i, u1)], (u0, u0, u1, u1)), ([m(u0), R_(i + 1, u0), R_(i + 1, u1), m(u1)], (u0, u0, u1, u1))]
            else: Q.append(([R_(i, u0), R_(i + 1, u0), R_(i + 1, u1), R_(i, u1)], (u0, u0, u1, u1)))
    n0 = (Q[0][0][1] - Q[0][0][0]).cross(Q[0][0][3] - Q[0][0][0]); fl = bool(side) and n0.dot(Vector(side)) < 0
    for s_, c in ((1, cols[0]), (-1, cols[1])):
        bm = bmesh.new(); kl = bm.verts.layers.float.new('k'); bm.faces.layers.int.new('c')
        for q, us in Q:
            o = (q[1] - q[0]).cross(q[3] - q[0]) + (q[3] - q[2]).cross(q[1] - q[2]); o = o.normalized() * th * s_ * (-1 if fl else 1) if o.length > 1e-6 else Vector(); V = [bm.verts.new(B(p + o)) for p in q]
            for v, u in zip(V, us): v[kl] = u
            bm.faces.new(V if (s_ > 0) != fl else V[::-1])
        bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); sh = Shape(bm, lambda p, n, c=c: c(p, n, .5), 70); sh.pal = [c]; out_.append((sh, 'm'))
    if ray:
        for i in range(len(base)): d = (tips[i] - base[i]).normalized(); out_.append((tube([R_(i, 0), R_(i, .33), R_(i, .66), tips[i]], [r, r * .85, r * .6, r * .16], ray, 4, 4, 1, tuple(d.orthogonal())), 'm'))
    if light:
        c, lr = light
        for i in range(len(base)): d = (tips[i] - R_(i, .8)).normalized(); out_.append((lathe([(.02, -lr * 1.6), (lr * .8, -lr * .5), (lr, .2 * lr), (.02, 2.2 * lr)], c, 5, tuple(tips[i]), turn_to(d), 30), 'g'))
    return out_
def MB(lo, mid, hem, k=.3):
    """A tone for membranes: dark at the root, one full colour, a lighter hem."""
    lo, md, he = rgb(lo), rgb(mid), rgb(hem); return lambda p, n, u: tuple(min(1, x * (.92 + k * n[1])) for x in (mix(lo, md, u / .55) if u < .55 else mix(md, he, (u - .55) / .45)))
def both(a, sg, things):
    """Both sides of one segment, authored on the right."""
    for s, mt in things: a.add(sg, s, mt); a.add(sg, mirror(s), mt)
def one(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
def two(a, sg, things): [a.add2(sg, s, mt) for s, mt in things]
def fang(p, d, L, r, col=GLASS, back=(0, 0, 0), seg=5, n=5): p, d, b = Vector(p), Vector(d).normalized(), Vector(back); return tube([p - d * L * .08, p + d * L * .34 - b * .3 * L, p + d * L * .7 - b * .12 * L, p + d * L + b * .3 * L], [r, r * .86, r * .5, .015], col, seg, n, 1, tuple(d.orthogonal()), 40)
def glare(C, m, w, h, col, colL=None, slit=True):
    """An angry eye: a dark socket, the light in it, a slit. C = middle, m turns it, looking along -z."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); O = lambda k: [(-w * k, -.12 * h * k), (-.25 * w * k, -h * .62 * k), (.55 * w * k, -.5 * h * k), (w * k, .16 * h * k), (.45 * w * k, .56 * h * k), (-.45 * w * k, .3 * h * k)]
    o = [(plate(O(1.24), .3, PIT, m, W(0)), 'm'), (plate(O(1), .3, col, m, W(-.14)), 'g')]
    if colL: o.append((plate(O(.55), .3, colL, m, W(-.24)), 'g'))
    if slit: o.append((plate([(-.09 * w, -.42 * h), (.09 * w, -.42 * h), (.13 * w, 0), (.09 * w, .4 * h), (-.09 * w, .34 * h), (-.13 * w, 0)], .16, PIT, m, W(-.38 if colL else -.3)), 'm'))
    return o
def globe(C, r, col, colL, m=None, rim=None):
    """A large round eye of the deep sea, looking along m's -z: a dark ball, a wide lit iris, a black slit."""
    m = m or I3; C = Vector(C); W = lambda x, y, z: tuple(C + m @ Vector((x, y, z))); o = [(ball(tuple(C), r, PIT, None, 2), 'c')]
    prof = lambda a, b: lathe([(a * r, 0), (b * r, 0), (b * r, .02), (a * r, .02), (a * r, 0)], col, 14, (0, 0, 0))
    o += [(lathe([(.02, math.sqrt(1 - .02) * r * 1.0), (.62 * r, r * .82), (.78 * r, r * .66), (.02, r * .3)], col, 14, tuple(C), m @ rot(-90, 0, 0), 50), 'g'), (lathe([(.02, r * 1.05), (.36 * r, r * .97), (.44 * r, r * .9), (.02, r * .5)], colL, 12, tuple(C), m @ rot(-90, 0, 0), 50), 'g')]
    o.append((plate([(-.1 * r, -.5 * r), (.1 * r, -.5 * r), (.17 * r, 0), (.1 * r, .5 * r), (-.1 * r, .5 * r), (-.17 * r, 0)], .1 * r, PIT, m, W(0, 0, -r * 1.06)), 'c'))
    if rim: o.append((ring(.86 * r, .16 * r, rim, W(0, 0, -.5 * r), m @ rot(90, 0, 0), 14, 5), 'm'))
    return o
def head_of(a, sg, M, at, k):
    """Three ways to add things modelled lying along -z to a head: H = both sides, X = as it is."""
    f = lambda sh: moved(sh, M, at, k)
    def H(*T, mt='m'):
        for t in T:
            for s, q in (t if isinstance(t, list) else [(t, mt)]): a.add(sg, f(s), q); a.add(sg, mirror(f(s)), q)
    def X(*T, mt='m'):
        for t in T:
            for s, q in (t if isinstance(t, list) else [(t, mt)]): a.add(sg, f(s), q)
    return H, X

# ---- shells
def plate_(L, u0, u1, a=112, k=1.0, lip=.16, col=IRON, rim=GOLD, n=9, rimw=.2, at=0, saw=0.0, thick=.12):
    """One plate of a shell lying across a limb, a degrees to both sides, its hind edge lifted. rim = colour of that edge (rimw of the plate), saw = how far its corners stick out backwards."""
    A = [math.radians(at - a + 2 * a * j / n) for j in range(n + 1)]; W = lambda u, b, kk: ring_at(L, u, b, kk); F, G = [], []; um = u1 - (u1 - u0) * rimw; t = L.frame(u1)[0]; r = L.r(u1)
    e = lambda j: t * saw * r * (1 if j % 2 else 0)
    for j in range(n):
        b0, b1 = A[j], A[j + 1]; nr = out_at(L, (u0 + u1) / 2, (b0 + b1) / 2); km = k + lip * (1 - rimw)
        F.append(facing([W(u0, b0, k), W(u0, b1, k), W(um, b1, km), W(um, b0, km)], nr)); G.append(facing([W(um, b0, km + .02), W(um, b1, km + .02), W(u1, b1, k + lip) + e(j + 1), W(u1, b0, k + lip) + e(j)], nr)); G.append(facing([W(u1, b0, k + lip) + e(j), W(u1, b1, k + lip) + e(j + 1), W(u1, b1, k + lip - thick), W(u1, b0, k + lip - thick)], t))
        F.append(facing([W(u1, b0, k + lip - thick), W(u1, b1, k + lip - thick), W(u0, b1, k - thick), W(u0, b0, k - thick)], -nr))
    for j, s in ((0, -1), (n, 1)): b = A[j]; d = (W(u0, b, 1) - W(u0, A[1 if j == 0 else n - 1], 1)); F.append(facing([W(u0, b, k), W(um, b, k + lip * (1 - rimw)), W(u1, b, k + lip - thick), W(u0, b, k - thick)], d))
    return [_shape(F, col), _shape(G, rim)]
def veins(shape, n, steps, L, w, col, seed=1, keep=None, lift=.06, turn=.8, way=None):
    """Glowing cracks that run over a finished shape; for 'g'."""
    rnd = random.Random(seed); bm = shape.bm.copy(); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); T = BVHTree.FromBMesh(bm); F = []
    for p, nr in scatter(shape, n, L * steps * .45, seed, keep):
        d = Vector(way(p)) if way else Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))); d = d - nr * d.dot(nr); d = d.normalized() if d.length > 1e-3 else nr.orthogonal().normalized(); Q = []
        for k in range(steps + 1):
            Q.append((p + nr * lift, nr, d.cross(nr).normalized() * w * math.sin(math.pi * (.06 + .88 * k / steps)))); d = Matrix.Rotation(rnd.choice((-1, 1)) * rnd.uniform(.3, 1) * turn, 3, nr) @ d; h = T.find_nearest(B(p + d * L * rnd.uniform(.7, 1.2)))
            if h[0] is None: break
            q = Vector(R(h[0])); nr = Vector(R(h[1])); d = q - p; d = d - nr * d.dot(nr); p = q
            if d.length < 1e-4: break
            d.normalize()
        for a, b in zip(Q, Q[1:]): F.append(facing([a[0] - a[2], a[0] + a[2], b[0] + b[2], b[0] - b[2]], a[1] + b[1]))
    bm.free(); return _shape(F, col)
def spikes(shape, n, gap, L, r, col, seed=1, keep=None, way=(0, 0, 0), seg=4): return [spike(p - nr * L * .06, nr + Vector(way), L * random.Random(seed + i).uniform(.7, 1.2), r, col, seg) for i, (p, nr) in enumerate(scatter(shape, n, gap, seed, keep))]
def lid(C, r, col, m=None, tilt=18, down=78, fwd=12, k=1.14, n=12, edge=None):
    """An angry lid over the right eye of a globe(): a cap of its ball, tilted towards the nose, its rim down to `down` degrees from its middle."""
    m = (m or I3) @ rot(fwd, 0, 0) @ rot(0, 0, tilt); C = Vector(C); P = lambda th, a, q: C + m @ Vector((math.sin(th) * math.cos(a), math.cos(th), math.sin(th) * math.sin(a))) * r * q; F, G = [], []; T = [0, .45, .8, 1]; d = math.radians(down)
    for i in range(n):
        a, b = i / n * math.tau, (i + 1) / n * math.tau
        for u0, u1 in zip(T, T[1:]): q = [P(d * u0, a, k), P(d * u0, b, k), P(d * u1, b, k), P(d * u1, a, k)]; F.append(facing(q if u0 else [q[0], q[2], q[3]], (q[0] + q[2]) / 2 - C))
        G.append(facing([P(d, a, k), P(d, b, k), P(d * 1.06, b, k * 1.12), P(d * 1.06, a, k * 1.12)], m @ UP)); G.append(facing([P(d * 1.06, a, k * 1.12), P(d * 1.06, b, k * 1.12), P(d * 1.02, b, .96), P(d * 1.02, a, .96)], m @ -UP))
    return [(_shape(F, col), 'm'), (_shape(G, edge or col), 'm')]
