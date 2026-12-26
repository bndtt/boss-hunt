"""What everything in Sudsea is made of: foam, tiles, rubber, chrome, towelling, soap, combs, bubbles. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa, resize
from weather_kit import puffs, drop
from world_kit import Limb
V3 = (0, 0, 1)
DUCK, DUCKD, BEAK, BEAKD = _t('#cc7a04', '#ffdc3c'), _t('#b46004', '#f4bc24'), _t('#c43c08', '#ff9240'), _t('#8c2410', '#d8582c')
CORAL, CORALD, CORALL = _t('#c0384c', '#ff948a'), _t('#841c3c', '#d85460'), _t('#e07c78', '#ffc8b4')
RASP, RASPD = _t('#a0144c', '#f4588c'), _t('#640c38', '#b42c64')
MINT, MINTD, MINTP = _t('#2c9484', '#98e4cc'), _t('#146458', '#4cb49c'), _t('#7cc4b4', '#d0f0e2')
TURQ, TURQD, DEEP = _t('#0c7888', '#58d4d4'), _t('#0a5068', '#2c98a8'), _t('#0c3450', '#2c6c90')
LILA, LILAD, SKYB = _t('#6c4cac', '#c4a4f0'), _t('#44287c', '#8c68c8'), _t('#1c64b8', '#74c0f8')
IVOR, IVORD, CREAM = _t('#c8b8a0', '#fbf2e0'), _t('#a48c7c', '#e0ccb4'), _t('#d0b48c', '#fdf0d8')
SUN, INKS, PATENT = _t('#c8880c', '#ffe25c'), '#10283c', _t('#141828', '#4c5c80')
WATER, WATERL = _t('#0c80a4', '#5cd0e4'), _t('#40a8c0', '#b0ecf0')
FOAMS = [_t('#72b8c0', '#dcece8'), _t('#a094c4', '#ecdcec'), _t('#7cc4b0', '#e0f0dc'), _t('#c89cac', '#f6e0dc')] # mint, lilac, green, rose: what light does to a bubble
def FOAM(p, n): # foam is never quite white: rose where it looks one way, mint where it looks the other
    a = FOAMS[0](p, n); b = FOAMS[1](p, n); c = FOAMS[3](p, n); v = math.sin(p[0] * .37 + 1.3) * math.sin(p[1] * .41 + p[2] * .33); return mix(mix(a, b, max(0, v) * .8), c, max(0, -v) * .55)
def FOAMB(p, n): return mix(rgb('#4c98ac'), rgb('#8cc8cc'), .5 - .4 * n[2])
def CHROME(p, n): # a mirror that has only ever seen a bathroom: bright ceiling, dark tiles at eye level, light floor
    y = n[1] + .16 * n[0]; S = [(-1, '#3c7484'), (-.5, '#a4c8cc'), (-.22, '#5c8c9c'), (-.02, '#1c4458'), (.2, '#c4dce0'), (.6, '#88b0bc'), (1, '#dcecec')]
    for (a, c), (b, d) in zip(S, S[1:]):
        if y <= b: return mix(rgb(c), rgb(d), (y - a) / (b - a))
    return rgb(S[-1][1])
def BUBC(p, n): v = .5 + .5 * math.sin(n[1] * 3.4 + n[0] * 1.8 + n[2] * .8); u = .5 + .5 * math.sin(n[0] * 3 - n[1] * 2.2 + 1.2); return mix(mix(rgb('#58bcd0'), rgb('#c890d8'), v), rgb('#f0e09c'), .55 * u * (1 - v))

def suds(parts, voxel=.3, tris=600, base=FOAMB, col=FOAM, relax=2, flat=None): return puffs(parts, voxel, tris, col, flat, relax, base)
def fizz(spots, seed=0, sub=1, cols=FOAMS): q = random.Random(seed); return [ball((x, y, z), r, q.choice(cols), None, sub, 80) for x, y, z, r in spots] # loose bubbles on the foam, one colour each
def patch(c, r, yaw, pitch, w, h, lift=1.02, nu=2, nv=2, m=None): # a piece of the skin of a ball, w and h in degrees
    c, m = Vector(c), m or Matrix.Identity(3); r = r if isinstance(r, (tuple, list)) else (r, r, r)
    def P(u, v): a, b = math.radians(yaw + w * (u - .5)), math.radians(pitch + h * (v - .5)); return c + m @ Vector((math.sin(a) * math.cos(b) * r[0], math.sin(b) * r[1], -math.cos(a) * math.cos(b) * r[2])) * lift
    return outward([[P(i / nu, j / nv), P((i + 1) / nu, j / nv), P((i + 1) / nu, (j + 1) / nv), P(i / nu, (j + 1) / nv)] for i in range(nu) for j in range(nv)], c)
def bubble(at, r, sub=2, back=True, col=BUBC):
    """A soap bubble: [(shape, material)...]. Its light is a small window, as in every bubble ever painted; on both sides, if anybody can walk round it."""
    o = [(ball(at, r, col, None, sub, 80), 't')]; F = []
    for y0 in ((0, 180) if back else (0,)):
        for dx, dy in ((-9, 8), (9, 8), (-9, -9), (9, -9)): F += patch(at, r, y0 - 34 + dx, 40 + dy, 15, 14, 1.03, 1, 1)
        F += patch(at, r, y0 + 40, -34, 26, 9, 1.03, 2, 1)
    return o + [(surf(F, '#dcfcf4', 60), 'g')]
def tiled(at, u, v, nu, nv, tile, cols, pick=None, gap=.08, grout=None, lift=.05, only=None):
    """A wall of tiles from `at` along u and v (whole vectors for ONE tile); pick(i, j) = which colour. Looks along u x v (u to the left, v up: towards -z), two triangles a tile."""
    at, u, v = Vector(at), Vector(u), Vector(v); n = u.cross(v).normalized(); pick = pick or (lambda i, j: (i + j) % len(cols)); L = {}
    for i in range(nu):
        for j in range(nv):
            if only and not only(i, j): continue
            a = at + u * i + v * j + n * lift; q = [a + u * x + v * y for x, y in ((gap, gap), (1 - gap, gap), (1 - gap, 1 - gap), (gap, 1 - gap))]; L.setdefault(pick(i, j), []).append(q)
    o = [_shape(outward(F, tuple(at + u * nu / 2 + v * nv / 2 - n * 40)), cols[k]) for k, F in L.items()]
    if grout: o.append(_shape(outward([[at, at + u * nu, at + u * nu + v * nv, at + v * nv]], tuple(at + u * nu / 2 + v * nv / 2 - n * 40)), grout))
    return o
def towel(P, bands, nu=6, th=.1, fringe=0, fcol=None, nf=14, rows=2, hard=70):
    """Towelling along P(u, v), u across and v along, 0..1. bands = [(v0, v1, colour)...]; front and back, and a fringe that hangs from v = 1."""
    P_ = lambda u, v: Vector(P(u, v)); e = .004; o = []
    def nrm(u, v): a, b = min(u, 1 - e), min(v, 1 - e); return (P_(a + e, b) - P_(a, b)).cross(P_(a, b + e) - P_(a, b)).normalized()
    for v0, v1, col in bands:
        F = []
        for s in (1, -1):
            Q = [[P_(i / nu, v0 + (v1 - v0) * j / rows) + nrm(i / nu, v0 + (v1 - v0) * j / rows) * th * s for i in range(nu + 1)] for j in range(rows + 1)]
            for j in range(rows):
                for i in range(nu): f = [Q[j][i], Q[j][i + 1], Q[j + 1][i + 1], Q[j + 1][i]]; F.append(f if s > 0 else f[::-1])
        o.append(surf(F, col, hard))
    if fringe: # every thread is a small double triangle
        F = []
        for i in range(nf):
            a, b, c = P_((i + .12) / nf, 1), P_((i + .88) / nf, 1), P_((i + .5) / nf, 1); d = (P_((i + .5) / nf, 1) - P_((i + .5) / nf, .97)).normalized(); d = (d + Vector((0, -.6, 0))).normalized(); w = (b - a) * .28; q = [a, b, c + d * fringe + w, c + d * fringe - w]; n_ = nrm((i + .5) / nf, 1) * th * .5; F += [[x + n_ for x in q], [x - n_ for x in q[::-1]]]
        o.append(surf(F, fcol or CREAM, 30))
    return o
def comb(at, L, w, col, m=None, n=9, th=.22, tooth=.62):
    """A comb: its back runs along m's y from `at` downwards, the teeth stick out towards m's +x."""
    at, m = Vector(at), m or Matrix.Identity(3); bk = w * .34; o = [plate([(0, 0), (bk * .7, .14 * bk), (bk, -bk * .5), (bk, -L + bk * .5), (bk * .7, -L - .14 * bk), (0, -L), (-bk * .16, -L * .5)], th, col, m, tuple(at), 0, 25)]; F = []
    for i in range(n): # three-sided teeth, eight triangles each
        y = -L * (.07 + .86 * i / (n - 1)); h = L * .86 / (n - 1) * tooth * .5; big = 1.0 if i not in (0, n - 1) else .97; X = [Vector((bk * .8, y + h, -th * .3)), Vector((bk * .8, y - h, -th * .3)), Vector((bk * .8, y, th * .42))]; T_ = Vector((w * big, y, 0)); F += outward([[at + m @ X[k], at + m @ X[(k + 1) % 3], at + m @ T_] for k in range(3)], at + m @ Vector((bk, y, 0)))
    return o + [surf(F, col, 30)]
def brush(at, L, col, m=None, bris=None, k=1.0, seg=10, n=16):
    """A toothbrush along m's x, its bristles towards m's +y at the +x end. bris = colours of the three fields. [(shape, material)...]"""
    at, m = Vector(at), m or Matrix.Identity(3); W = lambda x, y, z=0: tuple(at + m @ Vector((x, y, z))); up = tuple(m @ Vector((0, 1, 0))); h = L / 2; bris = bris or [IVOR, TURQ, IVOR]
    o = [(tube([W(-h, -.1 * k), W(-h * .6, .18 * k), W(-h * .1, 0), W(h * .3, -.12 * k), W(h * .55, 0), W(h, 0)], [.62 * k, .95 * k, .72 * k, .42 * k, .8 * k, .62 * k], col, seg, n, .55, up), 'c')]
    for i in range(3): x0 = h * (.5 + .165 * i); [o.append((box(W(x0 + h * (.03 + .078 * a), 1.05 * k + .12 * k * (i != 1), z * .42 * k), (h * .068, (1.7 + .3 * (i != 1)) * k, .66 * k), bris[i], m @ rot(z * 5, 0, 0), 0, 1.1), 'm')) for a in (0, 1) for z in (-1, 1)]
    return o
def soap(at, size, col, m=None, mark=True): # a cake of soap with its hollow
    at, m = Vector(at), m or Matrix.Identity(3); w, h, d = [x / 2 for x in size]; P = [(.55, -1), (.92, -.7), (1, 0), (.92, .7), (.68, 1), (.6, .86), (.02, .8)] if mark else [(.55, -1), (.92, -.7), (1, 0), (.92, .7), (.55, 1)]
    n = 20; G = []
    for r, y in P: G.append([at + m @ Vector((w * r * math.copysign(abs(math.cos(a)) ** .62, math.cos(a)), h * y, d * r * math.copysign(abs(math.sin(a)) ** .62, math.sin(a)))) for a in [i / n * math.tau for i in range(n)]])
    F = [[G[j][i], G[j][(i + 1) % n], G[j + 1][(i + 1) % n], G[j + 1][i]] for j in range(len(G) - 1) for i in range(n)]; return surf(outward(F, tuple(at)) + outward([G[0], G[-1]], tuple(at)), col, 38)
def knob(at, r, col, m=None, dot=None, th=.7, n=30):
    """The handle of a tap: five round lobes on a disc, looking along m's +y. Five, so that nobody takes it for a cross."""
    at, m = Vector(at), m or Matrix.Identity(3); O = [(math.cos(a) * r * (1 + .17 * math.cos(5 * a)), math.sin(a) * r * (1 + .17 * math.cos(5 * a))) for a in [i / n * math.tau for i in range(n)]]
    return [(plate(O, th * r, col, m @ rot(90, 0, 0), tuple(at), .22, 40), 'c'), (lathe([(.5 * r, .3 * th * r), (.46 * r, .62 * th * r), (.02, .7 * th * r)], CHROME, 12 if n > 24 else 8, tuple(at), m, 40), 'c'), (lathe([(.3 * r, .6 * th * r), (.24 * r, .8 * th * r), (.02, .84 * th * r)], dot or col, 10 if n > 24 else 6, tuple(at), m, 40), 'm')]
def duck(at, k, m=None, col=DUCK, fine=1.0):
    """A plain rubber duck, sitting on `at`, looking along m's -z. [(shape, material)...]"""
    at, m = Vector(at), m or Matrix.Identity(3); W = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * k)
    o = [(blob([ball(W(0, .95, .2), (1.25 * k, .95 * k, 1.5 * k), col, m, 2), ball(W(0, 1.45, 1.35), (.55 * k, .5 * k, .75 * k), col, m @ rot(35, 0, 0), 2), ball(W(0, 1.6, -.7), (.7 * k, .8 * k, .7 * k), col, m, 2), ball(W(0, 2.55, -.85), .88 * k, col, m, 2)], .17 * k, int(420 * fine), 2), 'c')]
    o += [(tube([W(0, 2.5, -1.5), W(0, 2.42, -1.95), W(0, 2.5, -2.35)], [.42 * k, .5 * k, .3 * k], BEAK, 8, 4, .42, tuple(m @ Vector((0, 1, 0)))), 'c')]
    for q in (1, -1): o.append((ball(W(q * .5, 2.78, -1.5), (.13 * k, .2 * k, .1 * k), INKS, m, 1), 'm')); o.append((ball(W(q * 1.12, 1.15, .35), (.26 * k, .5 * k, .85 * k), DUCKD if col is DUCK else col, m @ rot(24, 0, 0), 1), 'c'))
    return o
def shell(at, r, m=None, col=CORAL, col2=CORALL, ribs=9, span=156, bulge=.3, rows=4, th=.1):
    """A scallop that opens towards m's +y and looks along m's -z; front and back."""
    at, m = Vector(at), m or Matrix.Identity(3); n = ribs * 2; G = []
    for j in range(rows + 1):
        v = j / rows; row = []
        for i in range(n + 1):
            a = math.radians(-span / 2 + span * i / n); e = 1 if i % 2 else -1; k = r * (.1 + .9 * v) * (1 + (.035 * e) * v); row.append(Vector((math.sin(a) * k, math.cos(a) * k, r * (bulge * v * v - bulge * .9 * math.sin(math.pi * v * .5) ** 2 * .9 - .045 * e * v))))
        G.append(row)
    F = [[G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]] for j in range(rows) for i in range(n)]; o = []; ln = Vector((0, 0, -1))
    F = [f if (f[1] - f[0]).cross(f[2] - f[0]).dot(ln) > 0 else f[::-1] for f in F]; inv = m.inverted()
    def c_(p, n_): d = inv @ (Vector(p) - at); u = math.degrees(math.atan2(d.x, d.y)); return mix(col(p, n_), col2(p, n_), .5 + .5 * math.cos((u / span) * ribs * math.tau) if d.length > r * .2 else .5)
    f2 = [[p + Vector((0, 0, th * r)) for p in f[::-1]] for f in F]; X = lambda L: [[at + m @ p for p in f] for f in L]
    o.append(surf(X(F), c_, 60)); o.append(surf(X(f2), col, 60)); o.append(tube([at + m @ (p + Vector((0, 0, th * r * .5))) for p in G[-1]], [th * r * .8] * 5, col2, 5, n * 2, 1, tuple(m @ Vector((0, 0, 1)))))
    return o + [ball(tuple(at + m @ Vector((0, r * .06, th * r * .4))), (r * .2, r * .16, r * .12), col2, m, 2)]
def roll(at, r, L, m=None, line=LILA, seg=14, col=FOAM):
    """A sausage curl of foam along m's z; its spiral shows on both ends."""
    at, m = Vector(at), m or Matrix.Identity(3); o = [lathe([(.02, -L / 2 - r * .16), (.62 * r, -L / 2 - r * .1), (.93 * r, -L / 2 + r * .12), (r, 0), (.93 * r, L / 2 - r * .12), (.62 * r, L / 2 + r * .1), (.02, L / 2 + r * .16)], col, seg, tuple(at), m @ rot(90, 0, 0), 70)]
    for s in (1, -1): o.append(tube([at + m @ Vector((math.cos(a) * k * r, s * math.sin(a) * k * r, s * (L / 2 + r * (.17 - .16 * k * k * 1.1)))) for a, k in [(u / 18 * 2.1 * math.tau + .6, .86 * (1 - u / 18 * .88)) for u in range(19)]], [.05 * r, .085 * r, .085 * r, .05 * r], line, 4, 26, 1, tuple(m @ Vector((0, 0, 1)))))
    return o
