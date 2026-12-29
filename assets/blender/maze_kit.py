"""What everything in the Labyrinth is made of: veined marble, bronze that has gone green, war helmets with a crest, hands, living snakes, bronze feathers, columns, and one golden thread. Use after `from kit import *`.
The sign of the maze is round: rings with a gap in each. Never a running square key, some of those turn into a hooked cross."""
from kit import *
from ragna_kit import *
from ragna_kit import _t, _shape, _arc
from crimson_kit import blade, cloth, skin, lacing
from eden_kit import armor, greave, trace
from trench_kit import belly, skin_, ring_at, out_at, glare, fang, plate_, veins, one, two
BG = (.105, .070, .200)
_pelt = pelt
def pelt(*a, **k): return _pelt(*a, under=False, **k) # six triangles a tuft: nobody looks at fur from below
def veined(lo, hi, vein, f=.5, k=.40, w=.16):
    """Marble: a tone with thin dark veins that wander through it."""
    lo, hi, ve = rgb(lo), rgb(hi), rgb(vein)
    def c(p, n):
        a = abs(math.sin(p[0] * f * .9 + p[1] * f * .55 + 1.7 * math.sin(p[2] * f * .8 + p[1] * f * .3) + .6 * math.sin(p[0] * f * 2.1))); b = mix(lo, hi, .52 + k * n[1] - .13 * n[2]); return mix(ve, b, .45 + .55 * smooth(0, w, a))
    return c
MAR, MARL, MARD = veined('#8c7c74', '#dccebc', '#7c7484'), _t('#a09084', '#ece0cc'), _t('#5c5468', '#a89c9c')
BRZ, BRZL, BRZD = _t('#6c340c', '#e09c3c'), _t('#a05c14', '#fcd070'), _t('#3c1c10', '#94581c')
VERD, VERDD = _t('#14504c', '#58b4a0'), _t('#0c3038', '#2c7470')
WINE, WINEL, WINED = _t('#4c0a24', '#a4284c'), _t('#781838', '#d45070'), _t('#2c0618', '#661430')
IVO, IVOD = _t('#b8a888', '#f8ecd4'), _t('#5c5048', '#a89878')
GLD, GLDL, GLDD = '#d8840c', '#f8c040', '#a0560c'   # the thread, and whatever burns under the marble
INK = '#0c0a18'
row = lambda y, *p, back=1.6: [(x, y, z) for x, z in p] + [(0, y, back)]
def two2(a, sg, T, mt='m'):
    """Right and left: into <sg>R and <sg>L where they exist, otherwise both into sg."""
    for s in T: a.add2(sg, s, mt) if sg + 'R' in a.segs else (a.add(sg, s, mt), a.add(sg, mirror(s), mt))

def head_of(a, sg, M, at, k):
    """Two ways to add things modelled lying along -z to a head: H = both sides of that head, X = as it is. The mirror is the head's own, so a head may sit beside the middle."""
    f = lambda sh: moved(sh, M, at, k); each = lambda T, mt: [(s, q) for t in T for s, q in (t if isinstance(t, list) else [(t, mt)])]
    def H(*T, mt='m'): [a.add(sg, f(x), q) for s, q in each(T, mt) for x in (s, mirror(s))]
    def X(*T, mt='m'): [a.add(sg, f(s), q) for s, q in each(T, mt)]
    return H, X
def frame(d, palm):
    """A turn for hand(): fingers along d, palm towards `palm`."""
    d = Vector(d).normalized(); z = -Vector(palm); z = (z - d * z.dot(d)).normalized(); return Matrix((d.cross(z), d, z)).transposed()
def maze(W, nr, r, rings=4, w=.09, col=GLD, seed=1, core=True, seg=22, r0=None):
    """The sign of the maze on a surface: W(x, y) = its place, nr = where the surface looks (or f(point)), w = width of a wall in r. For 'g' or 'm'."""
    q = random.Random(seed); F = []; r0 = r / rings if r0 is None else r0; R_ = [r0 + (r - r0) * i / max(1, rings - 1) for i in range(rings)]; w = w * r
    def bar_(x0, y0, x1, y1):
        a, b = Vector(W(x0, y0)), Vector(W(x1, y1)); n = Vector(nr((a + b) / 2) if callable(nr) else nr).normalized(); d = (b - a).normalized(); s = d.cross(n).normalized() * w / 2; e = d * w * .3; F.append(facing([a - e - s, b + e - s, b + e + s, a - e + s], n))
    for i, k in enumerate(R_):
        g = q.uniform(0, math.tau); half = min(1.0, 1.5 * (r / rings) / k * .5); n = max(7, int(seg * (.45 + .55 * k / r))); A = [g + half + (math.tau - 2 * half) * j / n for j in range(n + 1)]
        for a, b in zip(A, A[1:]): bar_(math.cos(a) * k, math.sin(a) * k, math.cos(b) * k, math.sin(b) * k)
        if i + 1 < rings: a = A[0 if i % 2 else -1]; k2 = R_[i + 1]; bar_(math.cos(a) * k, math.sin(a) * k, math.cos(a) * k2, math.sin(a) * k2)
    if core: c = _arc(0, 0, r0 * .42, 0, 360, 7)[:-1]; P = [Vector(W(*p)) for p in c]; F.append(facing(P, nr(P[0]) if callable(nr) else nr))
    return _shape(F, col)

# the face of the titan, about 5.7 wide and 6.5 high, looking along -z; his statues have it too
_r2 = lambda y, *p: [(x, y + dy, z) for x, z, dy in p] + [(0, y, 2.2)]
FACE = [_r2(3.6, (0, -1.3, 0), (.9, -1.2, 0), (1.7, -.7, 0), (2.0, .1, 0), (1.7, 1.2, 0)), _r2(2.6, (0, -2.1, 0), (1.0, -2.05, 0), (2.0, -1.35, 0), (2.6, .0, 0), (2.4, 1.4, 0)), _r2(1.62, (0, -2.45, -.12), (.95, -2.72, 0), (2.2, -1.95, .28), (2.85, -.2, 0), (2.5, 1.5, 0)), _r2(1.22, (0, -2.35, 0), (.62, -2.1, 0), (2.05, -1.45, .2), (2.8, -.2, 0), (2.5, 1.5, 0)), _r2(.42, (0, -2.75, 0), (.66, -2.1, 0), (2.0, -1.6, 0), (2.75, -.2, 0), (2.4, 1.5, 0)), _r2(-.1, (0, -3.05, 0), (.8, -2.3, 0), (2.15, -1.75, .1), (2.7, -.2, 0), (2.3, 1.4, 0)), _r2(-.62, (0, -3.35, 0), (.72, -2.5, 0), (1.85, -1.75, 0), (2.5, -.2, 0), (2.1, 1.4, 0)), _r2(-1.0, (0, -2.55, 0), (.72, -2.45, 0), (1.6, -1.6, 0), (2.3, -.2, 0), (2.0, 1.4, 0)), _r2(-2.8, (0, -2.4, 0), (.8, -2.2, 0), (1.35, -1.4, 0), (1.8, -.1, 0), (1.6, 1.2, 0))]
def face(lt, dk, sd): return carved(FACE, [lt, dk, sd], lambda i, j: 1 if (i == 3 and j == 1) or (i == 7 and j < 2) else 2 if j >= 3 else 0, 30)

# ---- the hoplite's helmet: about 5.7 wide and 8 high, looking along -z; the face behind it is never seen
HELM = [[(0, 4.1, .1), (.45, 4.05, .1), (.85, 3.95, .3), (1.0, 3.8, .6), (.7, 3.9, 1.1), (0, 4.1, 1.2)], [(0, 3.5, -1.5), (.8, 3.4, -1.4), (1.7, 3.1, -.7), (2.1, 2.8, .5), (1.6, 3.0, 1.9), (0, 3.2, 2.6)], [(0, 2.3, -2.7), (1.0, 2.35, -2.5), (2.2, 2.2, -1.4), (2.75, 1.7, .5), (2.2, 1.8, 2.4), (0, 1.8, 3.2)],
        [(0, 1.0, -3.1), (.42, 1.0, -3.0), (2.1, 1.75, -1.9), (2.85, .9, .4), (2.3, .6, 2.5), (0, .6, 3.3)], [(0, .1, -2.5), (.5, .1, -2.5), (1.85, .15, -2.1), (2.8, -.2, .3), (2.2, -.6, 2.3), (0, -.6, 3.0)], [(0, -.5, -2.4), (.52, -.6, -3.1), (1.6, -.6, -2.35), (2.7, -1.2, .1), (2.15, -1.4, 2.1), (0, -1.4, 2.7)], [(0, -3.0, -2.1), (.42, -3.7, -3.35), (1.45, -3.5, -2.3), (2.35, -2.6, -.3), (2.1, -2.3, 2.0), (0, -2.4, 2.7)]]
def helm(col=BRZ, dark=BRZD, rim=BRZL, eye=GLDL, nose=True, ew=.72, fine=True):
    """[(shape, material)...] of a helmet round 0: dome, brow, nose guard, long cheeks, two slanting lights in the dark."""
    o = [(carved(HELM, [col, dark, INK], lambda i, j: 2 if (i == 3 and j < 2) or (i >= 4 and j == 0) or i == 6 else 1 if i == 0 or j == 4 else 0, 26, (0, 2)), 'm')]
    E = [(0, 1.25, -3.25), (.5, 1.12, -3.12), (1.3, 1.5, -2.6), (2.2, 1.95, -1.9), (2.45, 1.0, -1.35), (1.95, .1, -2.05), (1.2, -.35, -2.6), (.6, -.6, -3.2), (.48, -2.0, -3.35), (.44, -3.7, -3.42)]
    for s in (1, -1): o.append((tube([(s * x, y, z) for x, y, z in E], [.17] * 4, rim, 5 if fine else 3, 18 if fine else 9, 1, (.1, .2, 1)), 'm')); o.append((tube([(s * .44, -3.7, -3.4), (s * 1.45, -3.55, -2.35), (s * 2.4, -2.65, -.3), (s * 2.15, -2.35, 2.0)], [.16] * 3, rim, 5 if fine else 3, 6 if fine else 3, 1, (0, 1, 0)), 'm'))
    if nose: o.append((carved([[(0, 1.7, -3.2), (.4, 1.5, -3.1), (0, 1.5, -2.9)], [(0, .2, -3.75), (.36, .1, -3.45), (0, .1, -3.1)], [(0, -1.5, -4.0), (.4, -1.5, -3.6), (0, -1.5, -3.2)], [(0, -2.0, -3.7), (.12, -2.0, -3.6), (0, -2.0, -3.4)]], [rim], None, 25), 'm'))
    if eye:
        for s in (1, -1): m = rot(0, -30 * s, 0) @ rot(0, 0, 18 * s); C = Vector((s * 1.12, .62, -2.62)); o.append((plate([(-ew * (1 if s > 0 else .8), -.14), (0, -.3), (ew * (.8 if s > 0 else 1), -.12), (ew * .5, .24), (-ew * .5, .24)], .24, eye, m, tuple(C)), 'g'))
    return o
def crest(P, D, L, cols, w=1.5, lean=(0, 0, 0), seed=1, rows=2, side=None, holder=BRZL, r=.3):
    """A comb of horsehair along the points P; D(i, n) = where the hair stands, L = its length or f(u)."""
    q = random.Random(seed); Q = catmull(P, len(P) * 5); n = len(Q); A = []; le = Vector(lean)
    for i, p in enumerate(Q):
        u = i / (n - 1); d = Vector(D(u)).normalized(); t = (Q[min(i + 1, n - 1)] - Q[max(i - 1, 0)]).normalized(); f = t.cross(d).normalized(); ln = L(u) if callable(L) else L
        for k in range(rows): s = (1, -1)[k % 2] if side is None else side; A.append((p + f * s * .18, d + le + t * q.uniform(-.12, .12), f * s, ln * q.uniform(.88, 1.1), w, .04 * s, (i + k) % len(cols), .34))
    return [locks(A, cols, 60), tube(P, [r] * 3, holder, 6, len(P) * 4, 1, tuple(Vector(D(.5))), 40)]

# ---- hands
def hand(cols, curl=((8, 10), (6, 8), (8, 10), (14, 16)), thumb=(38, 20, 10), spread=9, nail=None, seg=7, n=5, fat=1.0, claws=0.0, joint=None, fine=True):
    """A right hand round its wrist: fingers along +y, palm towards -z, thumb towards -x. About 5 long. curl = degrees at the root and at the next joints of each finger, thumb = (away, over the palm, curl).
    cols = (skin, darker palm, knuckles)."""
    rad = math.radians; sk, pm, kn = cols; o = [tube([(0, -.3, .05), (0, .7, 0), (-.05, 1.7, 0), (0, 2.45, .05)], [.72 * fat, .98 * fat, 1.18 * fat, 1.02 * fat], sk, 10 if fine else 8, 6 if fine else 4, .52, (0, 0, 1), 45), ball((.05, 1.3, -.32 * fat), (.8, .95, .34), pm, None, 1)]
    for i, (x, ln) in enumerate(((-.86, 1.0), (-.29, 1.12), (.3, 1.05), (.84, .84))):
        a, b = curl[i]; sp = rad((i - 1.5) * spread); p = Vector((x, 2.35 - .12 * (i - 1.4) ** 2, .02)); P = [p]; c = rad(a); r = (.36 - .03 * (i == 3)) * fat
        for l_ in (1.05, .78, .62): d = Vector((math.sin(sp) * math.cos(c), math.cos(sp) * math.cos(c), -math.sin(c))); P.append(P[-1] + d * l_ * ln); c += rad(b)
        o.append(tube(P, [r * 1.08, r * 1.05, r * .92, r * .52], sk, seg, n, 1, tuple((P[1] - P[0]).cross(Vector((1, 0, 0)))), 45)); fine and o.append(ball(tuple(P[0] + Vector((0, 0, .18 * fat))), r * 1.12, kn, None, 1))
        if joint: o.append(ball(tuple(P[1] + (P[1] - P[2]).cross(Vector((1, 0, 0))).normalized() * -.06), r * 1.1, joint, None, 1))
        if claws: d = (P[3] - P[2]).normalized(); o.append(tube([P[3] - d * .3, P[3] + d * claws * .55, P[3] + d * claws + Vector((0, 0, -.35 * claws))], [r * .74, r * .5, .02], nail, 5, 4, 1, (1, 0, 0), 30))
        elif nail: d = (P[3] - P[2]).normalized(); o.append(ball(tuple(P[3] - d * .1 + Vector((0, 0, .1))), (r * .5, r * .7, r * .42), nail, None, 1))
    aw, ov, cu = [rad(v) for v in thumb]; p = Vector((-.75 * fat, .55, -.15)); d = Vector((-math.sin(aw), math.cos(aw) * math.cos(ov), -math.sin(ov))); d2 = (d + Vector((math.sin(cu) * .9, .25, -math.sin(cu)))).normalized(); P = [p, p + d * 1.15, p + d * 1.15 + d2 * .95, p + d * 1.15 + d2 * 1.6]; o.append(tube(P, [.5 * fat, .44 * fat, .38 * fat, .2 * fat], sk, seg, n, 1, (0, 0, 1), 45))
    if claws: o.append(tube([P[3] - d2 * .2, P[3] + d2 * claws * .9], [.26 * fat, .02], nail, 5, 2, 1, (0, 0, 1), 30))
    return o
FIST = dict(curl=((82, 88), (84, 88), (86, 88), (88, 88)), thumb=(18, 62, 60), spread=2)
GRIP = dict(curl=((62, 58), (64, 58), (66, 58), (68, 58)), thumb=(30, 60, 40), spread=3)

# ---- snakes
SNH = [[(0, .3, -4.4), (.42, .26, -4.3), (.5, 0, -4.3), (.4, -.24, -4.2), (0, -.26, -4.1)], [(0, .7, -3.4), (.85, .6, -3.3), (1.1, .1, -3.3), (.95, -.36, -3.2), (0, -.3, -3.2)], [(0, 1.15, -1.9), (1.3, 1.05, -1.8), (1.95, .3, -1.7), (1.6, -.45, -1.6), (0, -.35, -1.7)], [(0, 1.35, -.2), (1.4, 1.2, -.1), (2.4, .3, 0), (1.9, -.6, .1), (0, -.5, 0)], [(0, 1.0, 1.2), (.9, .8, 1.2), (1.2, 0, 1.2), (1.0, -.8, 1.2), (0, -.8, 1.2)]]
SNJ = [[(0, -.4, -4.0), (.36, -.36, -3.9), (.3, -.62, -3.8), (0, -.7, -3.8)], [(0, -.44, -2.6), (1.0, -.38, -2.5), (.85, -.85, -2.5), (0, -.95, -2.5)], [(0, -.44, -.2), (1.8, -.3, 0), (1.5, -1.0, 0), (0, -1.1, 0)]]
def snakehead(cols, eye, gape=30, small=False, horns=None, tongue=True):
    """A viper's head round the end of its neck, looking along -z, 4 wide and 5.5 long: [(shape, material)] for the skull, the same for the lower jaw. cols = (skin, dark, gums, jaw)."""
    sk, dk, gu, jw = cols; both_ = lambda s, mt='m': [(s, mt), (mirror(s), mt)]; o = [(carved(SNH, [sk, dk, gu], lambda i, j: 2 if j == 3 else 1 if j == 0 else 0, 24), 'm')]; JM = rot(-gape, 0, 0); J_ = lambda sh: moved(sh, JM, (0, -.1, 0), 1, (0, -.4, .2)); j = [(J_(carved(SNJ, [jw, gu], lambda i, q: 1 if q == 0 else 0, 24)), 'm')]
    o += both_(claw((.55, -.2, -3.75), (.05, -1, -.12), 1.6, .2, IVO, 0, 4)); m = rot(0, -46, 0) @ rot(0, 0, 22); C = Vector((1.42, .82, -2.4))
    o += both_(plate([(-.72, -.14), (-.06, -.42), (.62, -.28), (.86, .2), (0, .34)], .3, INK, m, tuple(C))) if not small else []; o += both_(plate([(-.54, -.08), (-.04, -.3), (.46, -.19), (.66, .13), (0, .2)], .3, eye, m, tuple(C + m @ Vector((0, 0, -.14)))), 'g')
    if not small: o += both_(tube([(.7, .75, -3.3), (1.4, 1.3, -2.0), (2.0, 1.75, -.3), (2.3, 2.4, 1.3)], [.12, .36, .36, .03], horns or dk, 5, 6, .8, (0, 1, 0), 26)); o += both_(locks([((1.9, .3, .4), (1, .3, .9), (0, .8, -.6), 1.9, 1.0, .06, 0), ((1.8, -.3, .4), (1, -.25, .9), (0, .7, -.6), 1.7, .9, .06, 1), ((.7, 1.1, .6), (.4, .8, 1), (0, .8, -.6), 1.6, .8, .06, 0)], [(lambda p, n, u: sk(p, n)), (lambda p, n, u: dk(p, n))]))
    if tongue: T = _t('#7c1030', '#e84868'); j += [(J_(tube([(0, -.4, -2.6), (0, -.1, -4.8), (.36, .3, -6.2)], [.17, .15, .02], T, 4, 4)), 'm'), (J_(tube([(0, -.1, -4.8), (-.36, .3, -6.2)], [.13, .02], T, 4, 2)), 'm')]
    return o, j

# ---- feathers of bronze
def plume(p0, d, L, w, f, cols, th=.09, bend=0.0, O=((.16, 0), (.62, .22), (1.0, .62), (.72, .86), (0, 1)), rim=.3):
    """One blade of a feather with a sharp rim and a keel, seen from both sides: cols = (light half, dark half, rim). f = where its front looks, bend = how far the tip leans back."""
    p0, d, f = Vector(p0), Vector(d).normalized(), Vector(f); f = (f - d * f.dot(d)).normalized(); s = d.cross(f); F = [[], [], []]; at = lambda x, y, z: p0 + d * y * L + s * x * w * .5 + f * (z - bend * L * y * y)
    for z in (1, -1):
        for q in (1, -1):
            for (x0, y0), (x1, y1) in zip(O, O[1:]):
                k0, k1 = th * (1 - .7 * y0) * z, th * (1 - .7 * y1) * z; i0, i1 = x0 * (1 - rim), x1 * (1 - rim)
                F[0 if q * z > 0 else 1].append(facing([at(0, y0, k0 * 2.2), at(q * i0, y0, k0), at(q * i1, y1, k1)] + ([at(0, y1, k1 * 2.2)] if x1 > 0 else []), f * z))
                F[2].append(facing([at(q * i0, y0, k0), at(q * x0, y0, 0), at(q * x1, y1, 0)] + ([at(q * i1, y1, k1)] if x1 > 0 else []), f * z))
    return [_shape(a, c) for a, c in zip(F, cols)]
def eyeof(C, m, w, h, col, colL, rim=None, pit=INK):
    """A living eye without a lid's shadow: almond, wide iris, slit. Looks along m's -z."""
    C = Vector(C); W = lambda z: tuple(C + m @ Vector((0, 0, z))); A = lambda k, kh: [(-w * k, 0), (-.55 * w * k, -.72 * h * kh), (0, -h * kh), (.55 * w * k, -.72 * h * kh), (w * k, 0), (.55 * w * k, .72 * h * kh), (0, h * kh), (-.55 * w * k, .72 * h * kh)]
    F = lambda O, z: _shape([facing([C + m @ Vector((x, y, z)) for x, y in O], m @ Vector((0, 0, -1)))], None)
    def flat(O, z, c): s = F(O, z); s.color = c if callable(c) else (lambda p, n, c=rgb(c): c); return s
    o = []
    if rim: o.append((flat(A(1.34, 1.42), -.02, rim), 'm'))
    r = h * .8; ir = [(math.cos(i / 9 * math.tau) * r, math.sin(i / 9 * math.tau) * r) for i in range(9)]
    return o + [(flat(A(1.12, 1.16), -.07, pit), 'm'), (flat(A(1, 1), -.12, col), 'g'), (flat(ir, -.17, colL), 'g'), (flat([(-.2 * r, 0), (0, -.9 * r), (.2 * r, 0), (0, .9 * r)], -.22, pit), 'm')]

# ---- stone
def column(at, h, r, col=MARL, dark=MARD, seg=12, base=True, cap=True, broken=False, m=None, seed=1, top=.86):
    """A fluted column standing at `at`, h high; broken = its top is a jagged break."""
    m = m or I3; at = Vector(at); W = lambda y: tuple(at + m @ Vector((0, y, 0))); y0, y1 = (h * .03 + r * .5 if base else 0), h - (r * .95 if cap and not broken else 0); q = random.Random(seed); bm = bmesh.new(); G = []; n = seg * 2; N = 3 if broken else 2
    J = [q.uniform(-.9, .5) * r for _ in range(n)]
    for i, u in enumerate((0, .5, 1)[:N] if N == 3 else (0, 1)): G.append([bm.verts.new(B(at + m @ Vector((math.cos(j / n * math.tau) * r * (1 - (1 - top) * u) * (1 if j % 2 else .84), y0 + (y1 - y0) * u + (J[j] if broken and u == 1 else 0), math.sin(j / n * math.tau) * r * (1 - (1 - top) * u) * (1 if j % 2 else .84))))) for j in range(n)])
    for a, b in zip(G, G[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j]))
    bm.faces.new(G[0]); c = bm.verts.new(B(at + m @ Vector((0, y1 - (r * .5 if broken else 0), 0)))); [bm.faces.new((G[-1][j], G[-1][(j + 1) % n], c)) for j in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    o = [Shape(bm, col, 20)]
    if base: o += [box(W(h * .015 + r * .1), (r * 2.7, r * .3 + h * .03, r * 2.7), dark, m), lathe([(r * 1.3, 0), (r * 1.34, r * .2), (r * 1.05, r * .36)], col, seg, W(h * .03 + r * .22), m, 30)]
    if cap and not broken: o += [lathe([(r * top, 0), (r * 1.3, r * .42), (r * 1.3, r * .5)], col, seg, W(y1 - r * .02), m, 30), box(W(h - r * .24), (r * 2.8, r * .48, r * 2.8), col, m)]
    return o
def thread(P, r=.2, n=None, col=GLD, seg=5, up=(0, 1, 0)): return tube(P, [r] * 3, col, seg, n or len(P) * 4, 1, up)

def paint(name, a, hh, views='fhqs', wide=1.0): return view(name, a, hh, views, BG, wide=wide)

# ---- stone with the night inside it
NIGHT = lambda p, n: mix(mix(rgb('#0c0a34'), rgb('#3a2c94'), .5 + .42 * n[1] - .1 * n[2]), rgb('#8c3cb0'), .5 * smooth(.35, .95, math.sin(p[0] * .21 + 1.3 * math.sin(p[1] * .17)) * math.cos(p[1] * .13 + p[2] * .19)))
def broken(shape, gone, d, night=NIGHT, glow=GLDL, stars=0, size=.5, seed=1, cuts=0):
    """A skin of marble with pieces missing. Where gone(p) is true it opens onto the night d below, and the edge of the hole burns: [(shape, material)]."""
    bm = shape.bm.copy(); cuts and bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bm.normal_update()
    inn = {v: Vector(R(v.co)) - Vector(R(v.normal)) * d for v in bm.verts}; dead = {f for f in bm.faces if gone(Vector(R(f.calc_center_median())))}; F, G = [], []
    for f in dead: F.append(facing([inn[v] for v in f.verts], Vector(R(f.normal))))
    for e in bm.edges:
        if len(e.link_faces) == 2 and (e.link_faces[0] in dead) != (e.link_faces[1] in dead):
            a, b = e.verts; f, g = e.link_faces if e.link_faces[0] in dead else (e.link_faces[1], e.link_faces[0]); o = Vector(R(f.calc_center_median() - g.calc_center_median())); G.append(facing([Vector(R(a.co)), Vector(R(b.co)), inn[b], inn[a]], o))
    bmesh.ops.delete(bm, geom=list(dead), context='FACES'); s = Shape(bm, shape.color, shape.hard); s.pal = shape.pal; o = [(s, 'm')]
    if F: ns = _shape(F, night); ns.hard = 60; o.append((ns, 'm'))
    if G: o.append((_shape(G, glow), 'g'))
    if stars and F: o.append((starry(ns, stars, size, seed), 'g'))
    return o
def starry(shape, n, r, seed=1, col='#ffe0a0', gap=None):
    """Small four-sided sparks lying on a skin."""
    rnd = random.Random(seed); F = []
    for p, nr in scatter(shape, n, gap or r * 2.4, seed):
        a = nr.orthogonal().normalized(); b = nr.cross(a); k = r * rnd.choice((.5, .6, .8, 1.25)); t = rnd.uniform(0, 1.5); a, b = a * math.cos(t) + b * math.sin(t), b * math.cos(t) - a * math.sin(t); c = p + nr * .12; F.append(facing([c - a * k, c - b * k * .6, c + a * k, c + b * k * .6], nr))
    return _shape(F, col)
def patchy(f, bias, seed=0.0):
    """gone() for broken(): large jagged pieces; f = size of the pattern, bias(p) = how much is missing, -1 nothing, 1 all."""
    return lambda p: noise.noise(Vector((p.x * f + seed, p.y * f, p.z * f))) + .35 * noise.noise(Vector((p.x * f * 2.7, p.y * f * 2.7 + seed, p.z * f * 2.7))) + bias(p) > 0
def arcwall(c, r, a0, a1, y0, h, th, col=MAR, top=MARL, n=None, crenel=0, seed=1, gap=(), rough=0.0, y=None):
    """A wall of the maze along an arc round c (degrees, 0 = +x, 90 = +z), h high; gap = [(from, to)...] stays open; crenel = teeth every so many pieces; rough = how ragged its top is."""
    c = Vector(c); n = n or max(2, int((a1 - a0) / 9)); q = random.Random(seed); F, T = [], []; P = lambda a, k, yy: Vector((c.x + math.cos(math.radians(a)) * k, yy, c.z + math.sin(math.radians(a)) * k)); inn, ou = r - th / 2, r + th / 2
    H = [h * (1 - rough * q.random()) for _ in range(n + 1)]; op = lambda i: any(g0 <= a0 + (a1 - a0) * (i + .5) / n <= g1 for g0, g1 in gap)
    for i in range(n):
        if op(i): continue
        a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; ha, hb = H[i], H[i + 1]; m = math.radians((a + b) / 2); o = Vector((math.cos(m), 0, math.sin(m))); tan = Vector((-math.sin(m), 0, math.cos(m)))
        if crenel and i % crenel == 0: ha = hb = max(ha, hb) + h * .22
        elif crenel: ha = hb = min(ha, hb)
        F += [facing([P(a, ou, y0), P(b, ou, y0), P(b, ou, y0 + hb), P(a, ou, y0 + ha)], o), facing([P(a, inn, y0), P(b, inn, y0), P(b, inn, y0 + hb), P(a, inn, y0 + ha)], -o)]; T.append(facing([P(a, inn, y0 + ha), P(b, inn, y0 + hb), P(b, ou, y0 + hb), P(a, ou, y0 + ha)], UP))
        if crenel or i == 0 or op(i - 1): F.append(facing([P(a, inn, y0), P(a, ou, y0), P(a, ou, y0 + ha), P(a, inn, y0 + ha)], -tan))
        if crenel or i == n - 1 or op(i + 1): F.append(facing([P(b, inn, y0), P(b, ou, y0), P(b, ou, y0 + hb), P(b, inn, y0 + hb)], tan))
    return [_shape(F, col), _shape(T, top)]
def ivy(P, n, r=.5, seed=1, cols=(('#1c4c2c', '#5c9c48'), ('#143c2c', '#3c7c48')), spread=.8, stem=True):
    """Dark ivy hanging along a line: leaves of four corners, two triangles each side."""
    q = random.Random(seed); L = Limb(P, [.1, .1]); F = [[] for _ in cols]
    for i in range(n):
        u = q.random(); d = Vector((q.gauss(0, 1), q.gauss(0, .5), q.gauss(0, 1))).normalized(); p = L.pos(u) + d * spread * q.uniform(.2, 1); a = Vector((q.gauss(0, 1), -1.6, q.gauss(0, 1))).normalized(); s = a.cross(d); s = s.normalized() if s.length > .01 else a.orthogonal().normalized(); k = r * q.uniform(.7, 1.3); nr = a.cross(s)
        O = [p, p + a * k * .8 + s * k * .75, p + a * k * 1.9, p + a * k * .8 - s * k * .75]; nr = nr if nr.dot(d) > 0 else -nr; F[i % len(cols)] += [facing(O, nr), facing([v - nr * .04 for v in O], -nr)]
    o = [_shape(f, _t(*c)) for f, c in zip(F, cols) if f]
    if stem: o.append(tube(P, [r * .16, r * .1], _t('#2c241c', '#5c4c38'), 4, len(P) * 3))
    return o
def heaviest(a, n=14):
    """The segments of a creature with their triangles, the heaviest shapes first; for `-- weigh Name`."""
    T = []
    for sg, d in a.segs.items():
        for mt, L in d['mats'].items():
            for i, s in enumerate(L): T.append((sum(len(f.verts) - 2 for f in s.bm.faces), sg, mt, i))
    return sorted(T, reverse=True)[:n]
