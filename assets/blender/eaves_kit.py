"""What everything in Eavesdrop is made of: slates and clay tiles, brick stacks, chimney pots, lit windows, zinc, green copper, smoke. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa
from chart_kit import resize
from broth_kit import grid, facing
from dig_kit import strut, girder, place
from weather_kit import puffs
from world_kit import Limb, tree_of, Look, paint, stroke
V3 = (0, 0, 1); I3 = Matrix.Identity(3); UP = Vector((0, 1, 0))
SLATE, SLATEV, SLATEB, SLATED = _t('#34407c', '#8ca0dc'), _t('#46387c', '#a48cd4'), _t('#28507c', '#70a8d4'), _t('#1c2048', '#4c5490')
TERRA, TERRAD, TERRAL, TERRAP = _t('#98381c', '#f0824c'), _t('#70281c', '#bc5434'), _t('#b85428', '#ffa468'), _t('#a84448', '#f49484')
BRK, BRKL, BRKD, MORT = _t('#8c3024', '#dc6c4c'), _t('#a84c30', '#f08c64'), _t('#642028', '#a84440'), _t('#5c3440', '#a87470')
ZINC, ZINCL, LEAD, LEADD = _t('#4c5c80', '#b4c8e4'), _t('#7c8cac', '#dce8f4'), _t('#30385c', '#747ca4'), _t('#1c2040', '#444c74')
VERD, VERDD, VERDL = _t('#186c64', '#70d4b4'), _t('#0c4450', '#34947c'), _t('#3c9c88', '#b0f0d0')
COPR, COPRD, BRS = _t('#8c3814', '#f09450'), _t('#54201c', '#b05c34'), _t('#94580c', '#ffd060')
PLAST, PLASR, PLASO, PLASB = _t('#a87c70', '#fbe0c4'), _t('#a04c64', '#f4a8a8'), _t('#a86428', '#f8c470'), _t('#54609c', '#b0b8e8')
WDE, WDED, WDEL = grain('#6c3c28', '#c88c5c'), grain('#40242c', '#885444'), grain('#94603c', '#e8b880')
THAT, THATD, LEAF, LEAFD = _t('#8c5c24', '#ecc068'), _t('#5c3820', '#a87838'), _t('#2c6c3c', '#8ccc64'), _t('#1c4838', '#4c9450')
SMOK, SMOKD, IRN, INKD = _t('#84709c', '#e8ccd4'), _t('#5c4c84', '#a890b8'), _t('#20203c', '#5c5c84'), '#17142a'
CRM, CRMD, ROSE_ = _t('#b89474', '#fff0d4'), _t('#8c6c60', '#d8b898'), _t('#a83454', '#f87c88')
WIN, WINL, WINR = '#c0640a', '#cc7810', '#b4461a' # lit windows: the usual one, a brighter one, one with a red curtain. Anything paler burns to yellow with a pink halo
SLATES, CLAYS, BRICKS, COPPERS = [SLATE, SLATEV, SLATEB, SLATED], [TERRA, TERRAL, TERRAD, TERRA], [BRK, BRKL, BRKD], [VERD, VERDL, VERDD, VERD]

def tiles(P, nu, nv, cols, out, seed=1, lip=.16, kind='flat', wrap=False, lips=True, shift=.5, skip=None, drop=.3):
    """Roof tiles over P(u, v): u across, v from the ridge (0) down to the eaves (1). out = a point the roof looks away from. kind: flat, point or round.
    wrap: u goes round and closes. lips: the lower edge of each tile is a face too; leave it out where a dark skin lies below."""
    q = random.Random(seed); F = [[] for _ in cols]; o_ = Vector(out); P_ = lambda u, v: Vector(P(u, v))
    for j in range(nv):
        v0, v1 = j / nv, (j + 1) / nv; s = shift * (j % 2) / nu
        for i in range(0 if wrap or not s else -1, nu):
            a, b = i / nu + s, (i + 1) / nu + s
            if not wrap: a, b = max(0, a), min(1, b)
            if b - a < .2 / nu or (skip and skip((a + b) / 2, (v0 + v1) / 2)): continue
            m = (a + b) / 2; A, D = P_(a, v0), P_(b, v0)
            if kind == 'flat': L = [P_(b, v1), P_(a, v1)]
            elif kind == 'point': L = [P_(b, v0 + (1 - drop) / nv), P_(m, v1 + drop / nv), P_(a, v0 + (1 - drop) / nv)]
            else: L = [P_(b, v0 + (1 - drop * .8) / nv), P_(m + .28 / nu, v1 + drop * .55 / nv), P_(m - .28 / nu, v1 + drop * .55 / nv), P_(a, v0 + (1 - drop * .8) / nv)]
            n = (L[0] - A).cross(L[-1] - D); n = n.normalized() if n.length > 1e-6 else UP.copy(); c = (A + D + L[0] + L[-1]) / 4
            if n.dot(c - o_) < 0: n = -n
            k = q.randrange(len(cols)); h = n * lip * q.uniform(.7, 1.25); T = [x + h for x in L]; e = n * lip * .12; F[k].append(facing([A + e, D + e] + T, n))
            if lips:
                for x, y in zip(range(len(L)), range(1, len(L))): F[k].append(facing([T[x], T[y], L[y], L[x]], (L[x] + L[y]) / 2 - c))
    return [_shape(f, c) for f, c in zip(F, cols) if f]
def courses(P, nv, cols, out, lip=.2, nu=1, seed=1):
    """The same for far away: one strip a course, four triangles each."""
    q = random.Random(seed); F = [[] for _ in cols]; o_ = Vector(out); P_ = lambda u, v: Vector(P(u, v))
    for j in range(nv):
        for i in range(nu):
            A, D, L0, L1 = P_(i / nu, j / nv), P_((i + 1) / nu, j / nv), P_((i + 1) / nu, (j + 1) / nv), P_(i / nu, (j + 1) / nv); n = (L0 - A).cross(L1 - D).normalized(); c = (A + D + L0 + L1) / 4
            if n.dot(c - o_) < 0: n = -n
            k = (j + q.randrange(2)) % len(cols); F[k] += [facing([A, D, L0 + n * lip, L1 + n * lip], n), facing([L0 + n * lip, L1 + n * lip, L1, L0], (L0 + L1) / 2 - c)]
    return [_shape(f, c) for f, c in zip(F, cols) if f]
def slope(at, w, m, run, rise, over=0.0): # P(u, v) of a flat roof slope: ridge at `at`, w long along m's x, falling towards m's -z
    at = Vector(at); return lambda u, v: at + m @ Vector(((u - .5) * w, -rise * v, -run * v))
def outline(kind, w, h, n=8):
    """A window's outline, standing on y = 0."""
    a = w / 2
    if kind == 'rect': return [(-a, 0), (a, 0), (a, h), (-a, h)]
    if kind == 'round': return [(math.cos(t) * a, h / 2 + math.sin(t) * h / 2) for t in [i / (n + 4) * math.tau for i in range(n + 4)]]
    if kind == 'point': return [(-a, 0), (a, 0), (a, h * .55), (a * .72, h * .8), (0, h), (-a * .72, h * .8), (-a, h * .55)]
    return [(-a, 0), (a, 0)] + [(math.cos(t) * a, h - a + math.sin(t) * a) for t in [i / n * math.pi for i in range(n + 1)]]
def window(at, w, h, m=None, kind='arch', glow=WIN, frame=CRM, t=None, depth=.22, bars=1, sill=True, n=8):
    """A lit window looking along m's -z, standing on `at`: [(shape, material)...]. bars = cross bars on (0, 1, 2)."""
    at, m = Vector(at), m or I3; t = t or w * .13; W = lambda x, y, z: at + m @ Vector((x, y, z)); O = outline(kind, w, h, n); c = (0, h / 2); g = lambda k: [(c[0] + (x - c[0]) * (1 + 2 * k / w), c[1] + (y - c[1]) * (1 + 2 * k / h)) for x, y in O]; X = g(t); nz = m @ Vector((0, 0, -1)); F = []
    for i in range(len(O)):
        j = (i + 1) % len(O); F += [facing([W(*O[i], -depth), W(*O[j], -depth), W(*X[j], -depth), W(*X[i], -depth)], nz), facing([W(*X[i], -depth), W(*X[j], -depth), W(*X[j], .02), W(*X[i], .02)], m @ Vector(((X[i][0] + X[j][0]) / 2, (X[i][1] + X[j][1]) / 2 - c[1], 0)))]
    if bars: F += [facing([W(-t * .3, 0, -depth * .8), W(t * .3, 0, -depth * .8), W(t * .3, h, -depth * .8), W(-t * .3, h, -depth * .8)], nz)] + [facing([W(-w / 2, y - t * .3, -depth * .8), W(w / 2, y - t * .3, -depth * .8), W(w / 2, y + t * .3, -depth * .8), W(-w / 2, y + t * .3, -depth * .8)], nz) for y in ((h * .52,) if bars == 1 else (h * .36, h * .7))]
    o = [(_shape([facing([W(x, y, -depth * .3) for x, y in O], nz)], glow), 'g'), (_shape(F, frame), 'm')]
    if sill and kind != 'round': o.append((box(tuple(W(0, -t * .8, -depth * .8)), (w * 1.45, t * 1.1, depth * 2.4), frame, m), 'm'))
    return o
def dormer(at, w, h, m=None, depth=3.0, wall=PLAST, roof_=TERRA, glow=WIN, kind='arch', pitch=.62, frame=CRM, over=.24):
    """A window with a roof of its own: front wall over `at`, reaching back along m's +z."""
    at, m = Vector(at), m or I3; W = lambda x, y, z: at + m @ Vector((x, y, z)); a, r = w / 2, h + w * pitch; e = over * w; t = w * .11; o = [_shape(outward([[W(-a, 0, 0), W(a, 0, 0), W(a, h, 0), W(0, r, 0), W(-a, h, 0)], [W(a, 0, 0), W(a, h, 0), W(a, h, depth), W(a, 0, depth)], [W(-a, 0, 0), W(-a, h, 0), W(-a, h, depth), W(-a, 0, depth)]], W(0, h / 2, depth)), wall)]
    F = []; dy = e * pitch * 2
    for q in (1, -1):
        A = [W(0, r + t, -e), W(q * (a + e), h - dy + t, -e), W(q * (a + e), h - dy + t, depth), W(0, r + t, depth)]; C = [v - m @ Vector((0, t * 1.5, 0)) for v in A]; F += outward([A, [A[0], A[1], C[1], C[0]], [A[1], A[2], C[2], C[1]], C], W(0, h * .6, depth * .5)) [:3] + [facing([C[0], C[1], C[2], C[3]], m @ Vector((-q * .6, -1, 0)))]
    k = min(w * .62, h * .8); o = [(s, 'm') for s in o + [_shape(F, roof_)]] + window(W(0, h * .5 - k * .42, -.02), w * .52, k if kind != 'round' else w * .52, m, kind, glow, frame, w * .07, w * .06, 1, False)
    return o
def pot(at, h=1.6, r=.5, col=TERRA, n=9, m=None, kind=0):
    """A chimney pot: one sees that it is hollow."""
    at, m = Vector(at), m or I3; T = [[(r * .86, 0), (r * .8, h * .7), (r * 1.12, h * .78), (r * 1.12, h * .92), (r * .95, h), (r * .7, h), (r * .66, h * .8)], [(r * 1.1, 0), (r * .8, h * .2), (r * .74, h * .8), (r * 1.05, h), (r * .8, h), (r * .7, h * .84)], [(r, 0), (r * .9, h * .4), (r * .62, h * .62), (r * .62, h * .84), (r * .98, h), (r * .7, h), (r * .5, h * .8)]][kind % 3]
    return [lathe(T[:-1] + [T[-1], (.02, T[-1][1])], (lambda p, n_, c=col, y=T[-1][1]: c(p, n_)), n, tuple(at), m, 40), lathe([(.02, 0), (T[-1][0] * .99, 0), (.02, .05)], INKD, n, tuple(at + m @ Vector((0, T[-1][1] + .02, 0))), m, 40)]
def stack(at, w, h, d, m=None, pots=2, cols=BRICKS, cap=PLASO, seed=1, bricks=12, ph=1.8, pr=None, potc=(TERRA, PLASO, TERRAL)):
    """A brick chimney with corbelled head and pots; a few bricks in another colour do for all of them."""
    at, m = Vector(at), m or I3; q = random.Random(seed); W = lambda x, y, z: at + m @ Vector((x, y, z)); o = [box(tuple(W(0, h / 2, 0)), (w, h, d), cols[0], m)]; F = {1: [], 2: []}; bh = min(.62, h / 9); bw = bh * 2.1
    for k in range(bricks):
        s = q.randrange(4); ax = w if s < 2 else d; x = q.uniform(-ax / 2 + bw * .55, ax / 2 - bw * .55) if ax > bw * 1.2 else 0; y = (int(q.uniform(1, h / bh - 2)) + .5) * bh; sg = 1 if s % 2 else -1; z = sg * ((d if s < 2 else w) / 2 + .03); f = lambda a, b: W(a, b, z) if s < 2 else W(z, b, a); n = m @ (Vector((0, 0, sg)) if s < 2 else Vector((sg, 0, 0))); b = min(bw, ax * .9) / 2
        F[1 + k % 2].append(facing([f(x - b, y - bh * .42), f(x + b, y - bh * .42), f(x + b, y + bh * .42), f(x - b, y + bh * .42)], n))
    o += [_shape(F[k], cols[k]) for k in F if F[k]] + [box(tuple(W(0, h * .9, 0)), (w * 1.12, h * .06, d * 1.12), cols[2], m), box(tuple(W(0, h * .97, 0)), (w * 1.24, h * .07, d * 1.24), cap, m)]
    for i in range(pots): x = (i - (pots - 1) / 2) * w / pots * 1.02; o += pot(W(x, h, 0), ph * q.uniform(.8, 1.2), pr or min(w / pots, d) * .36, potc[i % len(potc)], 9, m, q.randrange(3))
    return o
def smoke(at, h, r, lean=(1, 0, 0), seed=1, tris=280, col=SMOK, base=SMOKD, n=6):
    """Smoke as it leaves a chimney on a calm evening: a short neck, then one round puff leaning on the next, the last ones small again."""
    at, l = Vector(at), Vector(lean); q = random.Random(seed); s = UP.cross(l) if l.length else Vector((1, 0, 0)); P = [(at.x, at.y + r * .1, at.z, r * .42)]; y = r * .7
    for i in range(n):
        u = i / (n - 1); k = r * (.62, .92, 1.12, 1.0, .74, .46, .3)[min(6, round(u * (5 if n > 5 else n - 1)))] * q.uniform(.94, 1.06); sg = 1 if i % 2 else -1; c = at + UP * y + l * h * .5 * u ** 1.5 + (s * .55 + l * .35) * sg * k * .62; P.append((c.x, c.y, c.z, k)); y += k * h / (r * 6.0)
        if 0 < i < n - 2: d = c - (s * .7 - l * .5) * sg * k * .95 + UP * k * .12; P.append((d.x, d.y, d.z, k * .6))
    return puffs(P, r * .17, tris, col, None, 0, base)
def aerial(at, h, m=None, k=1.0, n=5, col=ZINC, r=.09):
    """A television aerial: mast, boom, rods."""
    at, m = Vector(at), m or I3; W = lambda x, y, z: at + m @ Vector((x, y, z)); L = 2.6 * k; o = [strut(W(0, 0, 0), W(0, h, 0), r * 2, col), strut(W(0, h * .94, -L), W(0, h * .94, L * .8), r * 1.6, col)]
    return o + [strut(W(-(1.0 + .16 * i) * k, h * .94, -L + 1.8 * L * (i + .3) / n), W((1.0 + .16 * i) * k, h * .94, -L + 1.8 * L * (i + .3) / n), r * 1.3, col) for i in range(n)]
def finial(at, h, r, col=BRS, n=7, m=None): return lathe([(r * .5, 0), (r * .5, h * .12), (r, h * .26), (r * .9, h * .36), (r * .34, h * .46), (r * .5, h * .54), (r * .2, h * .64), (.02, h)], col, n, tuple(at), m, 50)
ONION = [(.80, 0), (1.0, .14), (1.06, .26), (.96, .4), (.7, .54), (.4, .66), (.19, .78), (.08, .9), (.02, 1.0)]
def onion(at, r, h, cols=(VERD, VERDL), n=12, sub=2, m=None, prof=ONION):
    from circus_kit import gores
    return gores([(a * r, b * h) for a, b in prof], n, list(cols), at, m, sub)
def spire(at, r, h, cols, nu, nv, bend=(0, 0), seed=1, kind='point', lip=.16, curve=1.0, sides=None, lips=False, skin=SLATED, m=None, drop=.3, sk=(12, 6)):
    """A steep round roof (or with `sides` corners), its tip blown aside by bend. The dark skin lies below the tiles."""
    at, m = Vector(at), m or I3; b = Vector((bend[0], 0, bend[1])); C = lambda v: at + m @ (Vector((0, h * (1 - v), 0)) + b * (1 - v) ** 2)
    def P(u, v, k=1.0): v = min(v, 1.06); a = u * math.tau; rr = r * v ** curve * k; g = 1 / math.cos((a * sides / math.tau % 1 - .5) * math.tau / sides) * math.cos(math.pi / sides) if sides else 1; return C(min(v, 1)) - (m @ UP) * h * max(0, v - 1) + m @ Vector((math.sin(a) * rr * g, 0, -math.cos(a) * rr * g))
    n = sides or sk[0]; rows = [[P(i / n, max(.012, j / sk[1]), .97) for i in range(n + 1)] for j in range(sk[1] + 1)]; cen = at + (m @ UP) * h * .3
    return [grid(rows, skin, 60, around=cen), grid([[P(i / n, 1, .97) for i in range(n + 1)], [at + (m @ UP) * .02] * (n + 1)], skin, 60, to=m @ -UP)] + tiles(P, nu, nv, cols, cen, seed, lip, kind, True, lips, drop=drop)
def bricked(c, size, m=None, cols=BRICKS, bh=.6, bw=1.3, seed=1, mortar=MORT, sides=(0, 1, 2, 3), gap=.09, lift=.07):
    """A block with every brick to be seen: two triangles each."""
    from dig_kit import wall
    c, m = Vector(c), m or I3; w, h, d = size; W = lambda x, y, z: c + m @ Vector((x, y, z)); o = [box(tuple(c), size, mortar, m)]; nv = max(1, round(h / bh)); V_ = m @ UP * (h / nv)
    for s in sides:
        L = w if s < 2 else d; nu = max(1, round(L / bw)); a, u = ((W(w / 2, -h / 2, -d / 2), m @ Vector((-w / nu, 0, 0))), (W(-w / 2, -h / 2, d / 2), m @ Vector((w / nu, 0, 0))), (W(w / 2, -h / 2, d / 2), m @ Vector((0, 0, -d / nu))), (W(-w / 2, -h / 2, -d / 2), m @ Vector((0, 0, d / nu))))[s]; o += wall(a, u, V_, nu, nv, cols, seed + s, gap, None, None, lift)
    return o
