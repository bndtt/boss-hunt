"""What everything in the Marble Run is made of: glass marbles, turned and painted wood, tracks for marbles. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, put, adds
from origami_kit import _shape
from circus_kit import surf, octa
from chart_kit import resize
from moor_kit import skin
from dig_kit import place
from world_kit import Limb, tree_of, Look, paint, stroke
V3 = (0, 0, 1); I3 = Matrix.Identity(3)

BEECH, BEECHD, WALNUT, WALNUTD = grain('#ac7838', '#ecc484', .9), grain('#84542a', '#c8965a', .9), grain('#5c3420', '#a4683c', .9), grain('#38201c', '#6c4430', .9)
TOM, TOMD, SUNY, SUNYD = _t('#a8201c', '#f85c44'), _t('#741424', '#bc3434'), _t('#c07c08', '#ffd84c'), _t('#985408', '#d8a020')
SKYB, SKYBD, LEAFG, LEAFD = _t('#1c5cb8', '#64acfc'), _t('#143c84', '#3c78d0'), _t('#20803c', '#74d064'), _t('#14583c', '#409c54')
MINT, PINKW, LILAW, ORAN = _t('#4ca48c', '#a8e8d0'), _t('#cc5c80', '#ffb0c0'), _t('#6c4cb4', '#b89cf0'), _t('#c8500c', '#ff9c44')
PPINK, PLILA, PSUN, PSKY, PMINT = _t('#cc7488', '#ffc4d0'), _t('#8870c8', '#ccbaf8'), _t('#cc9428', '#ffe48c'), _t('#5490d0', '#b0d8ff'), _t('#64b49c', '#c0f0dc') # the same paint, as it looks from far away
CREAMW, INKM, LEATH = _t('#c0a880', '#f8ead0'), _t('#1c1830', '#54486c'), _t('#70381c', '#b87444')
BELLB = _t('#8a4a08', '#ecb23c', .5) # brass; paler than this it is cream in the sun
# glass: body, swirl, second swirl, the thread of light in it
GLASS = {'blue': ('#1448b0', '#e8f4ff', '#3ca0f0', '#7cd8ff'), 'sea': ('#0c7480', '#e4fff0', '#34c89c', '#7cf0d0'), 'red': ('#b01c20', '#fff0d8', '#f87c2c', '#ffb060'), 'sun': ('#dc9008', '#fff8e0', '#f04c28', '#ffe078'),
         'violet': ('#5428a4', '#f4e8ff', '#e05ca8', '#d8a0ff'), 'green': ('#1c7c2c', '#f4ffdc', '#a8d828', '#c0f070'), 'rose': ('#c43868', '#fff0f0', '#7c4ccc', '#ffb0cc'), 'ink': ('#1c2050', '#f0ecff', '#f0a828', '#ffd070')}
KINDS = list(GLASS)

COLS = [(0, 20, 1), (20, 52, 2), (52, 96, 0), (96, 140, 0), (140, 180, 0), (180, 196, 1), (196, 224, 2), (224, 270, 0), (270, 315, 0), (315, 360, 0)] # where the bands of the swirl begin and end
COLSS = [(0, 26, 1), (26, 80, 2), (80, 135, 0), (135, 190, 0), (190, 245, 2), (245, 300, 0), (300, 360, 0)]
def marble(at, r, kind='blue', m=None, small=False, rows=None, turn=210, light=True, shine=True):
    """A glass marble, [(shape, material)...]: deep colour, a swirl round it from pole to pole, one thread of light, a window that shines in it. 120 triangles, small ones 56."""
    at, m = Vector(at), m or rot(24, 0, -32); a, b, c, g = GLASS[kind]; rows = rows or (5 if small else 7); C = COLSS if small else COLS; seg = len(C)
    def S(q, i, k=1.0): t = i / rows * math.pi; q = math.radians(q + turn * (i / rows - .5)); return at + m @ Vector((math.sin(t) * math.cos(q), math.cos(t), math.sin(t) * math.sin(q))) * r * k
    P = [S(0, 0)] + [S(q0, i) for i in range(1, rows) for q0, _, _ in C] + [S(0, rows)]; I = lambda i, j: 0 if i == 0 else len(P) - 1 if i == rows else 1 + (i - 1) * seg + j % seg
    F = [([I(i, j), I(i, j + 1), I(i + 1, j + 1), I(i + 1, j)] if 0 < i < rows - 1 else [0, I(1, j + 1), I(1, j)] if i == 0 else [I(i, j), I(i, j + 1), len(P) - 1], C[j][2]) for i in range(rows) for j in range(seg)]
    def glass(h, up=.16): lo, hi = mix(rgb(h), (.03, .03, .12), .34), mix(rgb(h), (1, 1, 1), up); return lambda p, n, k: mix(lo, hi, .5 + .46 * n[1] - .12 * n[2])
    s = skin(P, F, [glass(a), glass(b, 0), glass(c)], None, 80)
    for f in s.bm.faces:
        if f.normal.dot(f.calc_center_median() - B(at)) < 0: f.normal_flip()
    s.bm.normal_update(); o = [(s, 'c')]
    if light: # the thread of light runs along the edge of the swirl
        q0 = C[1][1]; L = [[S(q0 + e, i, 1.02) for i in range(1, rows)] for e in (-7, 6)]
        fs = [[L[0][i], L[1][i], L[1][i + 1], L[0][i + 1]] for i in range(rows - 2)]; o.append((_shape([f if (sum(f, Vector()) / 4 - at).dot((f[1] - f[0]).cross(f[2] - f[0])) > 0 else f[::-1] for f in fs], g), 'g'))
    if shine: o += window(at, r)
    return o
def swirl(d, roll=35): return turn_to(d) @ rot(0, roll, 0) @ rot(0, 0, 90) @ rot(0, 30, 0) # turns a marble so that its swirl looks along d
def window(at, r, d=(.42, .6, -.72), k=.2):
    """The white reflection on glass: it stays where it is while the marble rolls."""
    at, d = Vector(at), Vector(d).normalized(); u = d.cross(Vector((0, 1, 0))).normalized(); v = u.cross(d); q = [(-1, -.7), (.5, -1), (1, .1), (.6, 1), (-.7, .8)]; pts = [(at + (d + (u * x + v * y) * k).normalized() * r * 1.03) for x, y in q]
    n = (pts[1] - pts[0]).cross(pts[2] - pts[0]); return [(_shape([pts if n.dot(d) > 0 else pts[::-1]], '#ffffff'), 'g')]

def turned(prof, bands, seg=16, at=(0, 0, 0), m=None, hard=40):
    """Something from the lathe: prof = [(radius, height)...], bands = [(from which point on, colour)...]. Every colour ends sharp."""
    o = []
    for k, (i, c) in enumerate(bands):
        j = bands[k + 1][0] if k + 1 < len(bands) else len(prof) - 1; P, F = [], []; at_, m_ = Vector(at), m or I3
        for r, h in prof[i:j + 1]: P += [at_ + m_ @ Vector((r * math.cos(a / seg * math.tau), h, r * math.sin(a / seg * math.tau))) for a in range(seg)]
        for a in range(j - i):
            for b in range(seg):
                q = [a * seg + b, a * seg + (b + 1) % seg, (a + 1) * seg + (b + 1) % seg, (a + 1) * seg + b]
                if prof[i + a][0] < .03: q = q[1:] if 0 else [a * seg, q[2], q[3]]
                elif prof[i + a + 1][0] < .03: q = [q[0], q[1], (a + 1) * seg]
                F.append(q)
        bm = bmesh.new(); V = [bm.verts.new(B(p)) for p in P]
        for q in F: bm.faces.new([V[x] for x in q[::-1]])
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.normal_update(); o.append(Shape(bm, c, hard))
    return o
def peg(at, r, d=(0, 0, -1), col=WALNUT, h=.5, seg=8): return lathe([(.02, -h), (r, -h), (r, h * .5), (r * .7, h), (.02, h)], col, seg, at, turn_to(d), 30)

def gutter(P, w, h, col, edge=None, up=(0, 1, 0), n=20, th=.3, ups=None, deep=.42, ends=True, hard=38, under=None):
    """A track for marbles along the points P: a hollow floor with two rails. `up` = where its open side looks, or `ups` = one direction per point. w = width, h = height of the rails.
    col = the floor inside, edge = the rims (and the sides, unless `under` = sides and underside). Twenty triangles a step."""
    path = catmull(P, n); N = len(path); U = [Vector(up)] * N if ups is None else catmull(ups, n); Q = [(-.5, .0), (-.5, h), (-.5 + th / w, h), (-.24, h * deep * .5), (.24, h * deep * .5), (.5 - th / w, h), (.5, h), (.5, .0), (.26, -th), (-.26, -th)]
    pts, F = [], []; k = len(Q)
    for i, p in enumerate(path):
        t = (path[min(i + 1, N - 1)] - path[max(i - 1, 0)]).normalized(); s = t.cross(U[i]).normalized(); v = s.cross(t)
        pts += [p + s * x * w + v * y for x, y in Q]
    E = 1 if edge else 0
    for i in range(N - 1):
        for j in range(k): F.append(([i * k + j, (i + 1) * k + j, (i + 1) * k + (j + 1) % k, i * k + (j + 1) % k], (E if j in (1, 5) else 2 if j in (0, 6, 7, 8, 9) else 0) if under else E if j in (0, 1, 5, 6) else 0))
    if ends: # the two ends, hollow side open
        for b, s_ in ((0, 1), ((N - 1) * k, -1)):
            for f in ((0, 1, 2, 3, 9), (4, 5, 6, 7, 8), (3, 4, 8, 9)): q = [b + x for x in f]; F.append((q if s_ > 0 else q[::-1], E))
    s = skin(pts, F, [lambda p, n, k: col(p, n)] + ([lambda p, n, k: edge(p, n)] if edge else []) + ([lambda p, n, k: under(p, n)] if under else []), None, hard)
    if s.bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces); s.bm.normal_update()
    return s
def strip(P, th, w, cols, n=60, side=(1, 0, 0), hard=40, tip=1.0, w1=None):
    """A bent strip of wood seen on its edge, like a shaving: P in one plane, `side` = across it. cols = (outer face, inner face, edges)."""
    path = catmull(P, n); S_ = Vector(side).normalized(); N = len(path); pts, F = [], []
    for i, p in enumerate(path):
        t = (path[min(i + 1, N - 1)] - path[max(i - 1, 0)]).normalized(); o = S_.cross(t).normalized(); u = i / (N - 1); W = (w + ((w1 or w) - w) * u) / 2 * (1 if u < tip else 1 - .8 * (u - tip) / max(1e-6, 1 - tip)); pts += [p + o * th / 2 - S_ * W, p + o * th / 2 + S_ * W, p - o * th / 2 + S_ * W, p - o * th / 2 - S_ * W]
    for i in range(N - 1):
        for j, c in ((0, 0), (1, 2), (2, 1), (3, 2)): F.append(([i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j], c))
    F += [([0, 1, 2, 3], 2), ([(N - 1) * 4 + x for x in (3, 2, 1, 0)], 2)]
    s = skin(pts, F, [(lambda c: lambda p, n, k: c(p, n))(c) for c in cols], None, hard)
    if s.bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces); s.bm.normal_update()
    return s
def spiral(c, r0, r1, turns, a0=0.0, plane=((0, 0, -1), (0, 1, 0)), n=24, drift=(0, 0, 0), pw=1.0):
    """Points of a spiral round c, from radius r0 to r1."""
    c, x, y, d = Vector(c), Vector(plane[0]), Vector(plane[1]), Vector(drift); o = []
    for i in range(n + 1): u = i / n; a = a0 + u * turns * math.tau; r = r0 + (r1 - r0) * u ** pw; o.append(c + (x * math.cos(a) + y * math.sin(a)) * r + d * u)
    return o
def bell_(at, r, m=None, seg=14, col=BELLB, clap=True):
    """A bell hanging from `at`."""
    at, m = Vector(at), m or I3; o = [lathe([(.16 * r, 0), (.5 * r, -.12 * r), (.66 * r, -.5 * r), (.72 * r, -1.0 * r), (1.0 * r, -1.5 * r), (1.0 * r, -1.62 * r), (.86 * r, -1.58 * r), (.02, -.9 * r)], col, seg, tuple(at), m, 40), ring(.2 * r, .07 * r, col, tuple(at + m @ Vector((0, .1 * r, 0))), m @ rot(90, 0, 0), 8, 4)]
    return o + ([ball(tuple(at + m @ Vector((0, -1.62 * r, 0))), .24 * r, WALNUT, None, 1)] if clap else [])
def funnel(at, r, h, col, rim, inner, seg=16, neck=.24, m=None):
    """A funnel standing on its neck: `at` = bottom of the neck."""
    return turned([(neck * r * .8, 0), (neck * r, .02 * h), (neck * r, .3 * h), (r, .9 * h), (r * 1.06, .92 * h), (r * 1.06, h), (r * .96, h), (neck * r * .8, .36 * h), (.02, .34 * h)], [(0, col), (3, rim), (6, inner)], seg, at, m, 40)
def curl(at, r, w, d, up=(0, 1, 0), turns=1.3, col=(BEECH, BEECHD, BEECHD), th=.16, n=12, a0=0.0):
    """A wood shaving: a rolled-up strip of width w whose axis is `d`."""
    d = Vector(d).normalized(); x = d.cross(Vector(up)); x = x.normalized() if x.length > 1e-3 else Vector((1, 0, 0)); y = x.cross(d); return strip(spiral(at, r * .3, r, turns, a0, (x, y), 10), th * r, w, col, n, d, 50)
def lath(p0, p1, w0, w1, th, col, n=(0, 1, 0), tip=.5, round_=True, hard=30):
    """A thin board from p0 to p1 with a rounded end, its flat side looking along `n`."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; d.normalize(); z = Vector(n); z = (z - d * z.dot(d)).normalized(); x = d.cross(z); m = Matrix((x, d, z)).transposed(); a, b = w0 / 2, w1 / 2; k = b * tip * 2
    O = [(-a, 0), (a, 0), (b, L - k), (b * .72, L - k * .3), (0, L), (-b * .72, L - k * .3), (-b, L - k)] if round_ else [(-a, 0), (a, 0), (b, L), (-b, L)]
    return plate(O, th, col, m, p0, 0, hard)
def bead(at, r, m=None, white=True, look=(.3, .36), col='#17142a'):
    """A small round black eye with a light in it."""
    m = m or I3; at = Vector(at); return [(ball(tuple(at), (r, r * 1.08, r * .7), col, m, 2), 'c')] + ([(ball(tuple(at + m @ Vector((look[0] * r, look[1] * r, -.62 * r))), r * .27, '#ffffff', None, 1), 'g')] if white else [])
