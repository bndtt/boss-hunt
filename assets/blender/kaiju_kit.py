"""What everything in Kaiju Bay is made of: basalt columns, corals, barnacles, giant clams, broken street, railway carriages, glares. Use after `from kit import *`.
The scale of the city: a street lamp is 1.3 high, a carriage 9 long. No people, no flags, no names; signs are `rune()` from ragna_kit or plain shapes."""
from kit import *
from crimson_kit import *
from crimson_kit import _t, _shape, _arc
from ragna_kit import moved, carved, pelt, scatter, claw, spike, rune, scales, P3, GL
BG = (.075, .115, .16)
INK = '#0a0e16'
ASPH, ASPHL, ASPHD = _t('#24282f', '#5c6470'), _t('#3a404a', '#7c8692'), _t('#14171d', '#363c46')
CONC, CONCD = _t('#5c6670', '#a8b0b4'), _t('#3c444e', '#747e86')
RUSTY = _t('#5c2814', '#b0603a'); STL, STLD, STLL = _t('#4c5868', '#a4b2c0'), _t('#262e3a', '#5c6a7a'), _t('#7c8a9a', '#dce6ec')
YEL, WHT, RED_ = _t('#a87008', '#f0b428'), _t('#8c9296', '#dfe3e2'), _t('#8c1c18', '#e0483c')
BNC, BNCD = _t('#8c8478', '#e8dfc8'), _t('#3c3a40', '#6c6464')
AMB = '#c8680c'                                     # lit windows, tiny ones
def noisy(cols, f=.35, seed=0.0, k=.42):
    """Patches of several tones that run into each other, lighter where they look up."""
    C = [(rgb(a), rgb(b)) for a, b in cols]
    def fn(p, n):
        v = noise.noise(Vector((p[0] * f + seed, p[1] * f, p[2] * f))) * 1.5 + .5; x = max(0, min(.999, v)) * len(C); i = int(x); a, b = C[i]; return mix(a, b, .5 + k * n[1] - .13 * n[2])
    return fn

def glare(at, m, k, col, slit=True, wide=1.0):
    """An angry eye looking along m's -z, for the right side: [(shape, material)...]. Its outer corner is higher."""
    at = Vector(at); w = wide; o = [(plate([(-1.1 * w, -.3), (-.2 * w, -.62), (.95 * w, -.36), (1.35 * w, .42), (.3 * w, .46), (-.8 * w, .12)], .4 * k, INK, m, tuple(at)), 'm')]; f = at + m @ Vector((0, 0, -.16 * k))
    o = [(moved(plate([(-1.1 * w, -.3), (-.2 * w, -.62), (.95 * w, -.36), (1.35 * w, .42), (.3 * w, .46), (-.8 * w, .12)], .4, INK), m, tuple(at), k), 'm'), (moved(plate([(-.86 * w, -.25), (-.14 * w, -.46), (.76 * w, -.25), (1.05 * w, .24), (.2 * w, .2)], .4, col), m, tuple(f), k), 'g')]
    if slit: o.append((moved(box((.06 * w, -.1, -.24), (.17, .54, .06), INK), m, tuple(f), k), 'm'))
    return o
def puts(a, sg, things, k=1, two=False):
    for s, mt in things: (both2 if two else a.add)(*((a, sg, s, mt) if two else (sg, s, mt)))
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)

# ---- basalt
def hexes(L, cols, seg=6):
    """Columns with six sides, one mesh: [(foot, way, length, radius, turn, number of the tone)...], 16 triangles each, their foot open. The last tone is that of all the tops."""
    bm = bmesh.new(); fl = bm.faces.layers.int.new('c'); bm.verts.layers.float.new('k')
    for p, d, ln, r, tw, c in L:
        p, d = Vector(p), Vector(d).normalized(); m = turn_to(d); G = []
        for h, k in ((0, 1.0), (ln, .97)): G.append([bm.verts.new(B(p + m @ Vector((math.cos(tw + i / seg * math.tau) * r * k, h, math.sin(tw + i / seg * math.tau) * r * k)))) for i in range(seg)])
        mid = B(p + d * ln * .5)
        for i in range(seg):
            f = bm.faces.new((G[0][i], G[0][(i + 1) % seg], G[1][(i + 1) % seg], G[1][i])); f[fl] = c; f.normal_update()
            if f.normal.dot(f.calc_center_median() - mid) < 0: f.normal_flip()
        f = bm.faces.new(G[1]); f[fl] = len(cols) - 1; f.normal_update()
        if f.normal.dot(B(d)) < 0: f.normal_flip()
    bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update(); s = Shape(bm, lambda p, n: cols[0](p, n), 20); s.pal = [(lambda p, n, k, f=f: f(p, n)) for f in cols]; return s

# ---- what grows on anything that has stood in the sea for long enough
def barnacles(P, r, seed=1, col=BNC, dark=BNCD):
    """Small craters: P = [(point, normal)...] from scatter()."""
    q = random.Random(seed); o = []
    for p, n in P: k = r * q.uniform(.6, 1.3); o.append(lathe([(k, -.25 * k), (k * .62, k * .8), (k * .36, k * .8), (k * .3, k * .35)], lambda p_, n_, c=Vector(p) + Vector(n) * k * .45, k=k: (dark if (Vector(p_) - c).length < k * .37 else col)(p_, n_), 6, tuple(p), turn_to(n), 30))
    return o
def stag(p, d, L, r, col, deep=3, seed=1, spread=.62, tips=None):
    """Staghorn coral: a stem that forks and forks again. Returns (branches, tips); the tips glow."""
    q = random.Random(seed); O, T = [], []
    def grow(p, d, L, r, k):
        s = d.orthogonal().normalized(); s = Matrix.Rotation(q.uniform(0, math.tau), 3, d) @ s; e = p + d * L; O.append(tube([p, p.lerp(e, .5) + s * L * .07, e], [r, r * .84, r * .66], col, 6 if k > 1 else 5, 3, 1, V3, 40))
        if k == 0: T.append(tube([e - d * r * .3, e + d * r * 1.3], [r * .7, r * .3], tips or col, 5, 1, 1, V3)); return
        for i in range(2 if q.random() < .75 else 3): a = Matrix.Rotation(i * math.pi + q.uniform(-.5, .5), 3, d) @ s; grow(e - d * r * .2, (d + a * spread * q.uniform(.8, 1.2) + UP * .1).normalized(), L * q.uniform(.66, .86), r * .7, k - 1)
    grow(Vector(p), Vector(d).normalized(), L, r, deep); return O, T
def seafan(p, m, r, col, vein, n=7, th=.16, seed=1):
    """A sea fan in m's x/y plane, growing from p: a lobed sheet with ribs on both sides."""
    q = random.Random(seed); p = Vector(p); W = lambda a, k, z=0: p + m @ Vector((math.sin(a) * k, math.cos(a) * k, z)); A = [-1.15 + 2.3 * i / (n * 2) for i in range(n * 2 + 1)]; R_ = [r * (.74 + .26 * math.cos(a * 1.1)) * (1.06 if i % 2 else .86) * q.uniform(.95, 1.05) for i, a in enumerate(A)]; F, V_ = [], []
    for i in range(n * 2):
        for s in (1, -1):
            z = th * s; nr = m @ Vector((0, 0, s)); F += [facing([p + nr * th, W(A[i], R_[i] * .55, z), W(A[i + 1], R_[i + 1] * .55, z)], nr), facing([W(A[i], R_[i] * .55, z), W(A[i], R_[i], z * .2), W(A[i + 1], R_[i + 1], z * .2), W(A[i + 1], R_[i + 1] * .55, z)], nr)]
            if i % 2 == 0: a = A[i + 1] if i + 1 < len(A) else A[i]; w = r * .03; V_.append(facing([p + nr * th * 1.4 + m @ Vector((-w, 0, 0)), p + nr * th * 1.4 + m @ Vector((w, 0, 0)), W(a, R_[i + 1] * .96, z * 1.2)], nr))
    return [_shape(F, col), _shape(V_, vein)]
def valve(R_, H, amp, folds, col, inner, up=1, arc=106, rim=None, fang=.0, k=1.0, nr=7, bite=0.0):
    """Half a giant clam round its hinge at 0, opening towards -z: deep folds that end in points. up = 1 the upper half, -1 the lower one. The two fit together.
    [outside, inside, edge]; .rim(a, s, lift) on the first gives points on the edge."""
    N = folds * 4
    def tri(a): x = (a + arc) / (2 * arc) * folds; return 1 - abs((x % 1) * 2 - 1) * 2
    def P(a, s, off=0.0):
        t = tri(a); b = math.radians(a); g = s ** 1.4; rr = R_ * s * (1 + .07 * t * g * up) * (1 - .1 * (abs(a) / arc) ** 2); y = up * (H * math.sin(math.pi * s ** .72) * (1 - .25 * (abs(a) / arc) ** 2) - off) + amp * t * g - up * fang * g ** 4 * max(0, -t * up) - up * bite * s * s
        return Vector((math.sin(b) * rr * (1 - off * .06), y, -math.cos(b) * rr * (1 - off * .06)))
    A = [-arc + 2 * arc * j / N for j in range(N + 1)]; S = [.04 + .96 * (i / (nr - 1)) ** .9 for i in range(nr)]
    out_ = grid([[P(a, s) for a in A] for s in S], col, 26, around=(0, -up * R_ * .8, -R_ * .3)); inn = grid([[P(a, s, .55) for a in A] for s in S], inner, 40, around=(0, up * R_ * 2.0, -R_ * .3), inside=False); E = []
    for a, b in zip(A, A[1:]): c = (P(a, 1) + P(b, 1)) / 2; E.append(facing([P(a, 1), P(b, 1), P(b, 1, .55), P(a, 1, .55)], Vector((c.x, 0, c.z - 2))))
    e = _shape(E, rim or col); return [out_, inn, e], P

# ---- pieces of the city
def slab(at, m, w, l, th=.9, marks='mid', seed=1, col=ASPH):
    """A broken piece of street, w wide along m's x and l long along m's z, its road markings on top (+y)."""
    q = random.Random(seed); at = Vector(at); O = [(-w / 2, -l / 2), (0, -l / 2 - l * .04), (w / 2, -l / 2 + l * .06), (w / 2 + w * .05, 0), (w / 2, l / 2), (w * .1, l / 2 + l * .05), (-w / 2, l / 2 - l * .06), (-w / 2 - w * .06, l * .1)]; O = [(x * q.uniform(.86, 1.06), z * q.uniform(.88, 1.05)) for x, z in O]; W = lambda x, y, z: at + m @ Vector((x, y, z)); n = len(O); T, S = [], []
    T.append(facing([W(x, th / 2, z) for x, z in O], m @ UP)); c0 = [W(x * .9, -th / 2, z * .9) for x, z in O]; S.append(facing(c0, m @ -UP))
    for i in range(n): j = (i + 1) % n; a, b = O[i], O[j]; S.append(facing([W(a[0], th / 2, a[1]), W(b[0], th / 2, b[1]), c0[j], c0[i]], m @ Vector((a[0] + b[0], 0, a[1] + b[1]))))
    M = []; r = lambda x0, x1, z0, z1: M.append(facing([W(x, th / 2 + .06, z) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], m @ UP))
    if marks == 'mid': [r(-w * .05, w * .05, z * l, (z + .17) * l) for z in (-.42, -.1, .22)]
    if marks == 'two': r(-w * .09, -w * .03, -l * .42, l * .42); r(w * .03, w * .09, -l * .42, l * .42)
    if marks == 'zebra': [r(x * w - w * .045, x * w + w * .045, -l * .26, l * .26) for x in (-.36, -.18, 0, .18, .36)]
    return [_shape(T, col), _shape(S, CONCD)] + ([_shape(M, YEL if marks == 'two' else WHT)] if M else [])
def carriage(at, m, L=9.6, w=6.2, h=5.6, stripe=_t('#0c5c6c', '#2c9cac'), body=STLL, n=5, dark=()):
    """A railway carriage along m's z, open at both ends and below: [(shape, material)...]. dark = numbers of windows that have gone out."""
    at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); hw = w / 2; O = [(hw * .96, -h * .46), (hw, -h * .1), (hw, h * .26), (hw * .82, h * .46), (hw * .4, h * .54), (0, h * .56)]; O = O + [(-x, y) for x, y in O[-2::-1]]; z0, z1 = -L / 2, L / 2; F, S, G, D, I = [], [], [], [], []
    for (a, b) in zip(O, O[1:]): nr = m @ Vector((a[0] + b[0], (a[1] + b[1]) * .9 + (.01 if a[1] + b[1] > 0 else 0), 0)); (F if abs(a[0] - b[0]) > .3 or a[1] + b[1] > 0 else F).append(facing([W(*a, z0), W(*b, z0), W(*b, z1), W(*a, z1)], nr)); I.append(facing([W(a[0] * .94, a[1] * .94, z0), W(b[0] * .94, b[1] * .94, z0), W(b[0] * .94, b[1] * .94, z1), W(a[0] * .94, a[1] * .94, z1)], -nr))
    for z in (z0, z1):
        for a, b in zip(O, O[1:]): I.append(facing([W(*a, z), W(*b, z), W(b[0] * .94, b[1] * .94, z), W(a[0] * .94, a[1] * .94, z)], m @ Vector((0, 0, z))))
    for q in (1, -1):
        X = q * (hw + .05); S.append(facing([W(X * .995, -h * .3, z0), W(X * .995, -h * .3, z1), W(X, -h * .14, z1), W(X, -h * .14, z0)], m @ Vector((q, 0, 0))))
        for i in range(n):
            a = z0 + L * (i + .16) / n; b = z0 + L * (i + .84) / n; door = i in (1, n - 2); (D if (i, q) in dark or i in dark else G).append(facing([W(X, -h * (.36 if door else .04), a), W(X, -h * (.36 if door else .04), b), W(X, h * .24, b), W(X, h * .24, a)], m @ Vector((q, 0, 0))))
    o = [(_shape(F, body), 'm'), (_shape(I, _t('#1c222c', '#3c4654')), 'm'), (_shape(S, stripe), 'm'), (_shape(G, AMB), 'g')] + ([(_shape(D, '#141c28'), 'm')] if D else [])
    o += [(box(tuple(W(0, h * .6, z)), (w * .34, h * .1, L * .2), STLD, m), 'm') for z in (-L * .24, L * .24)]; return o
def lampost(at, m, h=4.0, r=.13, col=STLD, glow='#d8901c', bend=0.0):
    at = Vector(at); W = lambda x, y, z=0: at + m @ Vector((x, y, z)); return [(tube([W(0, 0), W(bend * .3, h * .5), W(bend, h * .92), W(bend + h * .1, h), W(bend + h * .3, h)], [r, r * .8, r * .7, r * .6, r * .5], col, 5, 7), 'm'), (box(tuple(W(bend + h * .33, h - .02)), (h * .16, h * .04, h * .07), glow, m), 'g')]
def signal(at, m, h=4.0, k=1.0, lit=0):
    """Traffic lights on a post, looking along m's -z."""
    at = Vector(at); W = lambda x, y, z=0: at + m @ Vector((x, y, z)); C = ('#d82c1c', '#d8900c', '#18a848'); D = ('#3c1010', '#3c2808', '#0c301c'); o = [(tube([W(0, 0), W(0, h)], [.14 * k, .12 * k], STLD, 5, 1), 'm'), (box(tuple(W(0, h + .95 * k)), (.9 * k, 2.4 * k, .7 * k), ASPHD, m), 'm')]
    for i in range(3): o.append((ball(tuple(W(0, h + (1.65 - .72 * i) * k, -.36 * k)), .28 * k, C[i] if i == lit else D[i], None, 1), 'g' if i == lit else 'm'))
    return o
from ragna_kit import view as _view
def view(name, a, hh, views='fsqb', wide=1.0): return _view(name, a, hh, views, BG, None, wide)
def show(names, out, sizes, views='fhqs'):
    for nm in names:
        if nm in out: view(nm, out[nm], sizes[nm], views)
