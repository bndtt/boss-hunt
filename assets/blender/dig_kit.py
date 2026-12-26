"""What everything in the Big Dig is made of: painted steel, lattice, tracks, pistons, hazard stripes, safety net, fresh concrete. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward, _clip
from circus_kit import surf, octa, resize, gores
from weather_kit import puffs, drop
from world_kit import Limb, tree_of, Look, paint, stroke
V3 = (0, 0, 1)
MACH, MACHD, MACHL = _t('#c07408', '#ffcf34'), _t('#8c4c08', '#dc9a1c'), _t('#dc9c30', '#ffe680')
ORNG, ORNGD, SIGN = _t('#a43204', '#f8781c'), _t('#702004', '#c4500c'), _t('#9c1828', '#f8584c')
SKYB, SKYD, TEAL, TEALD = _t('#1660a8', '#68c0f8'), _t('#103c74', '#3480c8'), _t('#0c6c74', '#48ccc0'), _t('#084450', '#1c8890')
LIME, LIMED, PINK, PLUM = _t('#56880c', '#c4e044'), _t('#345c10', '#80ac28'), _t('#b02c68', '#ff84b0'), _t('#54307c', '#a878dc')
CREAM, CREAMD, CONC, CONCD = _t('#c4a888', '#fff0d6'), _t('#9c7c64', '#dcc4a4'), _t('#6c84a4', '#c0d0e4'), _t('#465c80', '#8ca4c4')
WET, TAR, TARL, INKD = _t('#647690', '#bccadc'), _t('#14202e', '#48607c'), _t('#28384c', '#6c84a0'), '#141c2c'
OCHRE, CLAY, CLAYD, SOIL = _t('#a8641c', '#f0b050'), _t('#94341c', '#e07848'), _t('#5c2018', '#a84c30'), _t('#54301c', '#9c6438')
PINE, PINED, IVORY, BRASS = grain('#b0742c', '#f4c878'), grain('#7c4818', '#c88c44'), _t('#c4a47c', '#fff2d4'), _t('#9c5c10', '#ffd868')
GLASS, GLASSL = _t('#1c5890', '#8cd8f8'), _t('#5cb0d8', '#d0f4fc')
LAMPO, LAMPR, LAMPW, WINL = '#e8780c', '#e02028', '#e8b850', '#d8740c'
def STEEL(p, n): # chrome that has only ever seen a building site: blue sky, a dark skyline, fresh earth
    y = n[1] + .16 * n[0]; S = [(-1, '#7c4c2c'), (-.45, '#d8a468'), (-.16, '#8c6040'), (-.02, '#24344c'), (.2, '#b4d4e8'), (.6, '#7ca8c8'), (1, '#dcecf4')]
    for (a, c), (b, d) in zip(S, S[1:]):
        if y <= b: return mix(rgb(c), rgb(d), (y - a) / (b - a))
    return rgb(S[-1][1])

def hazard(c, w, h, m=None, cols=(ORNG, CREAM), n=6, lift=.05, slant=1.0, back=False):
    """Slanting stripes on a flat strip w wide and h high, looking along m's -z. Two triangles a stripe."""
    c, m = Vector(c), m or Matrix.Identity(3); p = w / n; o = []
    for k, col in enumerate(cols):
        F = []
        for i in range(-2 * int(h * slant / p / 2 + 1) + k, n + 1, 2):
            x = -w / 2 + i * p; q = _clip([Vector((x, -h / 2, 0)), Vector((x + p, -h / 2, 0)), Vector((x + p + h * slant, h / 2, 0)), Vector((x + h * slant, h / 2, 0))], Vector((1, 0, 0)), -w / 2, w / 2)
            if len(q) > 2: F.append([c + m @ (v - Vector((0, 0, lift))) for v in q])
        if F: o.append(_shape(outward(F, c + m @ Vector((0, 0, 50))), col))
    return o
def strut(p0, p1, w, col=MACH, h=None):
    """A steel bar without ends: eight triangles."""
    p0, p1 = Vector(p0), Vector(p1); m = turn_to(p1 - p0); h = h or w; C = [m @ Vector((x * w / 2, 0, z * h / 2)) for x, z in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; return _shape(outward([[p0 + C[i], p0 + C[i - 1], p1 + C[i - 1], p1 + C[i]] for i in range(4)], (p0 + p1) / 2), col)
def lattice(p0, p1, w, n, r=.2, col=MACH, col2=None, w1=None, up=V3, caps=True, tri=False, brace=1.0):
    """A crane's mast: chords and zigzag braces from p0 to p1, w wide at p0 and w1 at p1; tri = three chords. col2 colours every other bay."""
    p0, p1 = Vector(p0), Vector(p1); m = turn_to(p1 - p0, up); L = (p1 - p0).length; w1 = w if w1 is None else w1; A = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)] if not tri else [(-.5, -.42), (.5, -.42), (0, .44)]; k = len(A)
    P = lambda j, u: p0 + m @ Vector((A[j % k][0] * (w + (w1 - w) * u), L * u, A[j % k][1] * (w + (w1 - w) * u))); F = {0: [], 1: []}
    def st(a, b, t, c):
        mm = turn_to(b - a); C = [mm @ Vector((x * t / 2, 0, z * t / 2)) for x, z in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; F[c].extend(outward([[a + C[i], a + C[i - 1], b + C[i - 1], b + C[i]] for i in range(4)], (a + b) / 2))
    for i in range(n):
        c = i % 2 if col2 else 0
        for j in range(k): st(P(j, i / n), P(j, (i + 1) / n), r, c); st(P(j + i % 2, i / n), P(j + 1 - i % 2, (i + 1) / n), r * .62 * brace, c)
    if caps:
        for u in (0, 1):
            for j in range(k): st(P(j, u), P(j + 1, u), r * .9, 0 if u == 0 or not col2 else (n - 1) % 2)
    return [_shape(F[c], (col, col2)[c]) for c in (0, 1) if F[c]]
def girder(pts, ws, hs, col, n=8, up=(1, 0, 0), chamfer=.22, hard=32):
    """A box-section arm along a smooth path: ws wide along `up`, hs high across it, edges cut off."""
    P = catmull(pts, n); u = Vector(up).normalized(); G = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); s = (u - t * u.dot(t)).normalized(); o = s.cross(t); w, h = lerp_list(ws, i / n) / 2, lerp_list(hs, i / n) / 2; c = min(w, h) * 2 * chamfer
        G.append([p + s * x + o * y for x, y in ((w, h - c), (w - c, h), (c - w, h), (-w, h - c), (-w, c - h), (c - w, -h), (w - c, -h), (w, c - h))])
    F = []
    for i in range(n): F += outward([[G[i][j], G[i][(j + 1) % 8], G[i + 1][(j + 1) % 8], G[i + 1][j]] for j in range(8)], (P[i] + P[i + 1]) / 2)
    return surf(F + outward([G[0]], P[1]) + outward([G[-1]], P[-2]), col, hard)
def piston(p0, p1, r, col=TARL, at=.55, seg=8):
    """A ram: painted barrel, bright rod, an eye at both ends. [(shape, material)...]"""
    p0, p1 = Vector(p0), Vector(p1); q = p0.lerp(p1, at); d = (p1 - p0).normalized(); return [(tube([p0, q], [r, r], col, seg, 1, 1, V3), 'c'), (tube([q - d * r * .3, q + d * r * .5], [r * 1.22, r * 1.22], col, seg, 1, 1, V3), 'c'), (tube([q, p1], [r * .55, r * .55], STEEL, seg, 1, 1, V3), 'c')]
def pin(at, r, w, col=TARL, m=None, seg=12, nut=STEEL):
    """The bolt of a joint, along m's x."""
    at, m = Vector(at), m or Matrix.Identity(3); t = m @ rot(0, 0, 90); return [(lathe([(.02, -w / 2), (r * .82, -w / 2), (r, -w / 2 + r * .2), (r, w / 2 - r * .2), (r * .82, w / 2), (.02, w / 2)], col, seg, tuple(at), t, 30), 'm'), (lathe([(r * .5, -w / 2 - r * .16), (r * .5, w / 2 + r * .16), (.02, w / 2 + r * .16), (.02, -w / 2 - r * .16)], nut, 6, tuple(at), t, 30), 'c')]
def tracks(a, nm, xs, y, z0, z1, r, w, n, pad=TAR, pad2=None, frame=ORNG, hub=MACH, parent=None, th=None):
    """Caterpillar tracks at x = +-xs[i], wheel middles at height y from z0 (front) to z1. n plates go round one end wheel; the straight
    runs get as many as fit. Segments: <nm>Low, <nm>Top, <nm>F, <nm>B, and the frames on `parent`. Returns the pitch: what they roll by, modulo that."""
    pitch = math.tau * r / n; k = max(1, round((z1 - z0) / pitch)); z1 = z0 + k * pitch; th = th or pitch * .26; pad2 = pad2 or pad; H = th / 2
    for sg, p in (('Low', (0, y - r, (z0 + z1) / 2)), ('Top', (0, y + r, (z0 + z1) / 2)), ('F', (0, y, z0)), ('B', (0, y, z1))): a.seg(nm + sg, p, parent)
    def plates(x, L, edge): # the tread in one colour, the slanting edges in the other: so one sees them run
        Q = [([(-w / 2, H, -pitch * .4), (w / 2, H, -pitch * .4), (w / 2, H, pitch * .4), (-w / 2, H, pitch * .4)], 0), ([(-w / 2, -H, -pitch * .5), (w / 2, -H, -pitch * .5), (w / 2, H, -pitch * .4), (-w / 2, H, -pitch * .4)], 1), ([(-w / 2, -H, pitch * .5), (w / 2, -H, pitch * .5), (w / 2, H, pitch * .4), (-w / 2, H, pitch * .4)], 1), ([(w / 2, -H, -pitch * .5), (w / 2, -H, pitch * .5), (w / 2, H, pitch * .4), (w / 2, H, -pitch * .4)], 0), ([(-w / 2, -H, -pitch * .5), (-w / 2, -H, pitch * .5), (-w / 2, H, pitch * .4), (-w / 2, H, -pitch * .4)], 0)]
        return _shape([f for c, m in L for q, e in Q if e == edge for f in outward([[c + m @ Vector(v) for v in q]], c)], pad2 if edge else pad)
    I = Matrix.Identity(3); U = rot(180, 0, 0)
    for x in xs:
        for q in (1, -1):
            for e in (0, 1):
                a.add(nm + 'Low', plates(x, [(Vector((q * x, y - r, z0 + (i + .5) * pitch)), U) for i in range(-1, k)], e)); a.add(nm + 'Top', plates(x, [(Vector((q * x, y + r, z0 + (i + .5) * pitch)), I) for i in range(0, k + 1)], e))
                for sg, z in (('F', z0), ('B', z1)): a.add(nm + sg, plates(x, [(Vector((q * x, y + math.cos(t) * r, z - math.sin(t) * r)), rot(-math.degrees(t), 0, 0)) for t in [(i + .5) / n * math.tau for i in range(n)]], e))
            for sg, z in (('F', z0), ('B', z1)): a.add(nm + sg, lathe([(.02, -w * .56), (r * .36, -w * .56), (r * .42, -w * .5), (r * .8, -w * .46), (r * .86, -w * .4), (r * .86, w * .4), (r * .8, w * .46), (r * .42, w * .5), (r * .36, w * .56), (.02, w * .56)], hub, 10, (q * x, y, z), rot(0, 0, 90), 25)); [a.add(nm + sg, ball((q * (x + e * w * .5), y + math.cos(t) * r * .6, z + math.sin(t) * r * .6), r * .1, TARL, None, 1)) for t in [i / 5 * math.tau for i in range(5)] for e in (1, -1)]
            if parent: a.add(parent, box((q * x, y, (z0 + z1) / 2), (w * .72, r * 1.3, z1 - z0), frame, None, 0))
    return pitch
def cone(at, k=1.0, col=ORNG, band=CREAM, seg=10, m=None):
    """A traffic cone, 3 high at k = 1."""
    at, m = Vector(at), m or Matrix.Identity(3); R_ = lambda y: (.92 - .74 * (y - .3) / 2.7) * k; o = [box(tuple(at + m @ Vector((0, .15 * k, 0))), (2.3 * k, .3 * k, 2.3 * k), col, m), lathe([(R_(.3), .3 * k), (R_(1.05), 1.05 * k)], col, seg, tuple(at), m, 40), lathe([(R_(1.05) * 1.03, 1.05 * k), (R_(1.7) * 1.03, 1.7 * k)], band, seg, tuple(at), m, 40), lathe([(R_(1.7), 1.7 * k), (R_(3) * 1.0, 3 * k), (.06 * k, 3 * k), (.02, 2.8 * k)], col, seg, tuple(at), m, 40)]
    return o
def helmet(at, r, m=None, col=MACH, seg=16, rib=True):
    """A hard hat, its peak towards m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); o = [lathe([(1.06 * r, 0), (1.05 * r, .22 * r), (.98 * r, .5 * r), (.8 * r, .78 * r), (.48 * r, .98 * r), (.02, 1.05 * r)], col, seg, tuple(at), m @ Matrix.Diagonal((1, 1, 1.1)), 60)]
    B_ = [(math.sin(a) * 1.0, math.cos(a)) for a in [i / 18 * math.tau for i in range(18)]]; o.append(plate([(x * r * 1.2, y * r * (1.72 if y > 0 else 1.28)) for x, y in B_], .12 * r, col, m @ rot(-90, 0, 0) @ rot(0, 0, 0), tuple(at), 0, 40))
    if rib: o += [tube([at + m @ Vector((x * r, y * r, z * r)) for x, y, z in ((e, .32, -1.0), (e * .92, .84, -.62), (e * .9, 1.06, 0), (e * .92, .84, .62), (e, .32, 1.0))], [w * r] * 4, col, 5, 8, .7, tuple(m @ Vector((1, 0, 0)))) for e, w in ((0, .13), (.4, .09), (-.4, .09))]
    return o
def beacon(at, k=1.0, col=LAMPO, m=None): # the lamp on the roof
    at, m = Vector(at), m or Matrix.Identity(3); return [(lathe([(.62 * k, 0), (.62 * k, .28 * k), (.02, .28 * k), (.02, 0)], TARL, 10, tuple(at), m, 30), 'm'), (lathe([(.48 * k, .28 * k), (.46 * k, .85 * k), (.3 * k, 1.12 * k), (.02, 1.2 * k)], col, 10, tuple(at), m, 60), 'g')]
def net(P, nu, nv, w=.3, col=ORNG, edge=None, back=True):
    """Safety netting over P(u, v), 0..1: nu by nv holes with bars w of a hole wide. Four triangles a bar, seen from both sides."""
    P_ = lambda u, v: Vector(P(u, v)); F = []; e = .5 * w
    for i in range(nu + 1):
        a, b = max(0, (i - e) / nu), min(1, (i + e) / nu)
        for j in range(nv): F.append([P_(a, j / nv), P_(b, j / nv), P_(b, (j + 1) / nv), P_(a, (j + 1) / nv)])
    for j in range(nv + 1):
        a, b = max(0, (j - e) / nv), min(1, (j + e) / nv)
        for i in range(nu): F.append([P_((i + e) / nu, a), P_((i + 1 - e) / nu, a), P_((i + 1 - e) / nu, b), P_((i + e) / nu, b)])
    n_ = _n(F[0]) * .03; return [_shape([[q + n_ for q in f] for f in F], col)] + ([_shape([[q - n_ for q in f[::-1]] for f in F], edge or col)] if back else [])
def _n(f): return (f[1] - f[0]).cross(f[2] - f[0]).normalized()
def wall(at, u, v, nu, nv, cols, seed=1, gap=.07, only=None, mortar=CONC, lift=.06, thick=None):
    """Bricks in courses, every other course shifted by half a brick; u, v = one brick. Looks along v x u reversed: the side `at` is seen from with u to the left and v up. Two triangles a brick."""
    at, u, v = Vector(at), Vector(u), Vector(v); n = u.cross(v).normalized(); q = random.Random(seed); L = {}
    for j in range(nv):
        s = .5 * (j % 2); C = [(max(0, i - s), min(nu, i + 1 - s)) for i in range(nu + (j % 2))]
        for a, b in C:
            if b - a < .2 or (only and not only((a + b) / 2, j)): continue
            L.setdefault(q.randrange(len(cols)), []).append([at + u * x + v * y + n * lift for x, y in ((a + gap * .5, j + gap), (b - gap * .5, j + gap), (b - gap * .5, j + 1 - gap), (a + gap * .5, j + 1 - gap))])
    return [_shape(outward(F, tuple(at + u * nu / 2 + v * nv / 2 - n * 60)), cols[k]) for k, F in L.items()]
def container(at, size, col, m=None, n=7, trim=None, door=True):
    """A shipping container, its long side along m's x: corrugated, with doors at the +x end."""
    at, m = Vector(at), m or Matrix.Identity(3); w, h, d = size; W = lambda x, y, z: at + m @ Vector((x, y, z)); e = d * .03; X = []; p = w / n
    for i in range(n): X += [(-w / 2 + (i + .06) * p, 0), (-w / 2 + (i + .44) * p, 0), (-w / 2 + (i + .56) * p, e), (-w / 2 + (i + .94) * p, e)]
    F = []
    for s in (1, -1):
        G = [(W(x, .0, s * (d / 2 - z)), W(x, h, s * (d / 2 - z))) for x, z in X]; F += outward([[a[0], b[0], b[1], a[1]] for a, b in zip(G, G[1:])], W(0, h / 2, 0))
    o = [_shape(F, col), box(tuple(W(0, h - .02 * h, 0)), (w * 1.005, h * .06, d * 1.01), trim or col, m), box(tuple(W(0, h * .03, 0)), (w * 1.005, h * .06, d * 1.01), trim or col, m)] + [box(tuple(W(s * w * .49, h / 2, 0)), (w * .026, h, d * 1.01), trim or col, m) for s in (1, -1)]
    if door: o += [strut(W(w * .508, h * .1, z * d), W(w * .508, h * .9, z * d), d * .035, STEEL) for z in (-.32, -.12, .12, .32)]
    return o
def lumps(at, r, seed=0, col=OCHRE, col2=CLAY, tris=260, h=.62, voxel=None, stones=4):
    """A heap of fresh earth with a few stones in it."""
    at = Vector(at); q = random.Random(seed); P = [(at.x, at.y + r * h * .3, at.z, (r * .74, r * h * .7, r * .74))] + [(at.x + math.cos(a) * r * k, at.y + r * h * y, at.z + math.sin(a) * r * k, r * q.uniform(.26, .4)) for a, k, y in [(q.uniform(0, 6.28), q.uniform(.25, .62), q.uniform(.1, .5)) for _ in range(7)]]
    sh = puffs(P, voxel or r * .13, tris, col, at.y, 1, col2); return [sh] + [rock((at.x + math.cos(a) * r * .72, at.y + r * .12, at.z + math.sin(a) * r * .72), [r * q.uniform(.2, .34)] * 3, CONC if i % 2 else col2, seed + i, 8) for i, a in enumerate([q.uniform(0, 6.28) for _ in range(stones)])]
SEGS = {'1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg', '0': 'abcdef'}
def digits(txt, at, h, m, col=INKD, w=.55, t=.2, lift=.04):
    """Stencilled numbers, looking along m's -z and readable from there; two triangles a stroke."""
    at = Vector(at); W = h * w; T_ = h * t * .5; F = []; adv = W + h * .28; x0 = -(len(txt) - 1) * adv / 2
    def bx(x, a, b, c, d): F.append([at + m @ Vector((-(x + px), py, -lift)) for px, py in ((a, c), (b, c), (b, d), (a, d))])
    for i, ch in enumerate(txt):
        x = x0 + i * adv; l, r, H = -W / 2, W / 2, h / 2; g = T_ * .25; Q = dict(a=(l, r, H - 2 * T_, H), g=(l + 2 * T_, r - 2 * T_, -T_, T_), d=(l, r, -H, -H + 2 * T_), f=(l, l + 2 * T_, g, H - 2 * T_ - g), b=(r - 2 * T_, r, g, H - 2 * T_ - g), e=(l, l + 2 * T_, -H + 2 * T_ + g, -g), c=(r - 2 * T_, r, -H + 2 * T_ + g, -g))
        for s in SEGS[ch]: bx(x, *Q[s])
    return _shape(outward(F, tuple(at + m @ Vector((0, 0, 60)))), col)
YZ = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0))) # an outline (z, y) for plate(), its thickness along x
def place(things, at, m=None, k=1.0):
    """Shapes, or [(shape, material)...], modelled round 0 and looking to -z, carried to their place."""
    at, m = Vector(at), m or Matrix.Identity(3); o = []
    for t in things:
        s, mt = t if isinstance(t, tuple) else (t, None)
        for v in s.bm.verts: v.co = B(at + m @ Vector(R(v.co)) * k)
        s.bm.normal_update(); o.append((s, mt) if mt else s)
    return o
def headlamp(at, r, m=None, col=TARL, glow=LAMPW, brow=None, deep=1.0):
    """A work lamp for an eye, looking along m's -z; brow = tilt of the shutter over it."""
    at, m = Vector(at), m or Matrix.Identity(3); t = m @ rot(-90, 0, 0); o = [(lathe([(.02, -deep * r), (.7 * r, -deep * r), (r, -.3 * r), (r, .3 * r), (.84 * r, .3 * r), (.8 * r, .12 * r), (.02, .12 * r)], col, 14, tuple(at), t, 32), 'm'), (lathe([(.8 * r, .13 * r), (.55 * r, .32 * r), (.02, .4 * r)], glow, 14, tuple(at), t, 60), 'g')]
    if brow is not None: o.append((box(tuple(at + m @ Vector((0, .66 * r, -.5 * r))), (2.5 * r, .85 * r, 1.0 * r), col, m @ rot(0, 0, brow), .1 * r), 'm'))
    return o
def tooth(at, w, L, m=None, col=STEEL):
    """A digging tooth along m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); V = lambda x, y, z: at + m @ Vector((x * w / 2, y * w / 2, -z * L)); A_, B_ = [V(-1, -.7, 0), V(1, -.7, 0), V(1, .7, 0), V(-1, .7, 0)], [V(-.72, -.12, 1), V(.72, -.12, 1), V(.72, .12, 1), V(-.72, .12, 1)]; return _shape(outward([A_, B_] + [[A_[i - 1], A_[i], B_[i], B_[i - 1]] for i in range(4)], at + m @ Vector((0, 0, -L * .45))), col)
def matte(a, extra=()):
    """Takes the shine off everything painted: gloss turns yellow to peach and orange to salmon in the sun of this region. Glass, chrome and eyes keep it. Before resize()."""
    P = {MACH, MACHD, MACHL, ORNG, ORNGD, SIGN, SKYB, SKYD, TEAL, TEALD, LIME, LIMED, PINK, PLUM, *extra}
    for g in a.segs.values():
        c = g['mats'].pop('c', []); keep = [s for s in c if s.color not in P and s.color.__name__ != 'color']; g['mats'].setdefault('m', []).extend(s for s in c if s not in keep)
        if keep: g['mats']['c'] = keep
        if not g['mats']['m']: del g['mats']['m']
