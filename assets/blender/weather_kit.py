"""What everything at the Weather Works is made of: copper, enamel, cloud, sacking, washing, lightning, rainbow. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa, resize, gores
from world_kit import Limb
V3 = (0, 0, 1)
COPPER, COPPERD, BRASSW = _t('#93401c', '#f0a06c'), _t('#5c2418', '#b86840'), _t('#a8680c', '#ffdc78')
ENRED, ENREDD, ENCREAM = _t('#b01c28', '#ff6450'), _t('#6c1024', '#b83440'), _t('#c0a888', '#f6e8d0')
ENMINT, ENBLUE, ENSUN = _t('#2c8c84', '#98e0c8'), _t('#1c4c98', '#68a8ec'), _t('#c8840c', '#ffd850')
CLOUDW, CLOUDS, CLOUDP = _t('#8094c0', '#dce4f2'), _t('#5c6ca4', '#aebce0'), _t('#b88ca4', '#f6d8cc') # white in the sun, in the shade, at sunset
STORMC, STORMD, STORML = _t('#2c2454', '#6c5ca4'), _t('#1a1638', '#443a78'), _t('#4c4484', '#a094d4')
SACKC, SACKD, ROPEW, WOODW = _t('#a87c4c', '#ecd0a0'), _t('#7c5430', '#c89c68'), grain('#8a6236', '#e8c484', 3), grain('#7c4c30', '#d09c68', 1.2)
RAINC, INKW, BOLTC, BOLTM = _t('#1c6cb8', '#8cd0f4'), '#1a1630', '#f0b020', _t('#c87c08', '#ffd840')
BOWC = [_t('#b01c34', '#f4545c'), _t('#c8580c', '#ff9c44'), _t('#c89008', '#ffdc50'), _t('#1c8048', '#64cc7c'), _t('#1c60b4', '#64b0f4'), _t('#4c2c94', '#a47ce0')]

def puffs(parts, voxel=.3, tris=600, col=CLOUDW, flat=None, relax=3, base=None, soft=.35):
    """A cloud from [(x, y, z, r or (rx, ry, rz))...]. flat = height below which it is cut off level, as clouds are; base = colour of its underside."""
    sh = blob([ball((x, y, z), r, col, None, 2) for x, y, z, r in parts], voxel, tris, relax, .2)
    if flat is not None:
        for v in sh.bm.verts: v.co.z = max(v.co.z, flat + .12 * min(0, v.co.z - flat))
        sh.bm.normal_update()
    f = col if callable(col) else (lambda p, n, c=rgb(col): c)
    return Shape(sh.bm, (lambda p, n: mix(f(p, n), base(p, n), smooth(-.25, -.85, n[1]))) if base else f, 75)
def bolt(p0, p1, w, col=BOLTC, k=2, side=(1, 0, 0), th=None, slant=.62):
    """A flash of lightning from p0 to its point p1 in k strokes, w wide at p0. Use it with material 'g'."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; d.normalize(); s = Vector(side); s = (s - d * s.dot(d)).normalized(); R_, L_ = [], []
    for i in range(k):
        v0, v1 = i / k, (i + 1) / k; a = w * .5 * (1 - .32 * v0); c0, c1 = slant * a * 1.5, -slant * a * 1.5; e0, e1 = .055 * (i > 0) * 2 / k * 1.2, .055 * 2 / k * 1.2; last = i == k - 1
        R_ += [(c0 + a, v0 - e0)] + ([] if last else [(c1 + a * .8, v1 - e1)]); L_ += [(c0 - a * (1 if not i else .5), v0 + e0)] + ([] if last else [(c1 - a * .8, v1 + e1)])
    R_.append((-w * .3, 1)); L_.append((-w * .3 - .02, 1)); n = s.cross(d) * (th or w * .35) / 2; bm = bmesh.new(); G = [[bm.verts.new(B(p0 + s * x + d * y * L + e)) for (x, y), e in ((r, n), (l, n), (l, -n), (r, -n))] for r, l in zip(R_, L_)]
    for a, b in zip(G, G[1:]): [bm.faces.new((a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j])) for j in range(4)]
    bm.faces.new(G[0]); bm.faces.new(G[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return Shape(bm, col, 15)
def curl(p0, d, L, r, u, w, col=CLOUDW, turns=1.15, bend=.12, seg=6, n=22, flat=.2, start=.35):
    """A gust as it is drawn: a band that runs from p0 along d and rolls up towards u at its end."""
    p0, d, u = Vector(p0), Vector(d).normalized(), Vector(u); u = (u - d * u.dot(d)).normalized(); P = [p0, p0 + d * L * .35 - u * L * bend, p0 + d * L * .72 - u * L * bend * .5]; c = p0 + d * L + u * r; m = 9
    for i in range(m + 1): a = i / m * turns * math.tau; k = r * (1 - .66 * i / m); P.append(c + d * math.sin(a) * k - u * math.cos(a) * k)
    R_ = [w * start, w * .85, w] + [w * (1 - .72 * i / m) for i in range(m + 1)]; return tube(P, R_, col, seg, n, flat, tuple(d.cross(u)), 60)
def drop(at, r, col=RAINC, m=None, seg=8): return lathe([(.02, 1.9 * r), (.3 * r, 1.05 * r), (.8 * r, .25 * r), (.95 * r, -.25 * r), (.65 * r, -.8 * r), (.02, -1.0 * r)], col, seg, at, m, 60)
def bow(at, r0, r1, a0, a1, th, m=None, n=18, cols=BOWC, sag=0.0):
    """A rainbow in m's x/y plane, red outside; angles in degrees, 0 = to the right, 90 = up. One shape per colour."""
    at, m = Vector(at), m or Matrix.Identity(3); k = len(cols); out = []
    for c, col in enumerate(cols):
        ro, ri = r1 - (r1 - r0) * c / k, r1 - (r1 - r0) * (c + 1) / k; F_ = []; G = []
        for i in range(n + 1): a = math.radians(a0 + (a1 - a0) * i / n); G.append([at + m @ Vector((math.cos(a) * r, math.sin(a) * r, z)) for r, z in ((ro, -th / 2), (ro, th / 2), (ri, th / 2), (ri, -th / 2))])
        for i in range(n): mid = (sum(G[i], Vector()) + sum(G[i + 1], Vector())) / 8; F_ += outward([[G[i][j], G[i][(j + 1) % 4], G[i + 1][(j + 1) % 4], G[i + 1][j]] for j in range(4)], mid)
        F_ += outward([G[0]], G[1][0]) + outward([G[n]], G[n - 1][0]); out.append(surf(F_, col, 40))
    return out
def gauge(at, r, m=None, angle=130, rim=BRASSW, seg=16, ticks=True):
    """A pressure gauge looking along m's -z; the needle at `angle` (0 = up, clockwise)."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: at + m @ Vector((x, y, z)) * r; s, c = math.sin(math.radians(angle)), math.cos(math.radians(angle)); back = P(0, 0, 1); n = m @ Vector((0, 0, -1))
    o = [lathe([(1.0 * r, -.3 * r), (1.12 * r, 0), (1.12 * r, .24 * r), (.94 * r, .3 * r), (.9 * r, .16 * r), (.02, .16 * r)], lambda p, q, k=r * .92: ENCREAM(p, q) if (Vector(p) - at - n * (Vector(p) - at).dot(n)).length < k else rim(p, q), seg, tuple(at), m @ rot(-90, 0, 0), 30)]
    if ticks: # two triangles each: gauges are everywhere
        for k, b in enumerate([math.radians(-130 + 32.5 * j) for j in range(9)]): u, v = math.sin(b), math.cos(b); o.append(_shape(outward([[P(u * .58 - v * .05, v * .58 + u * .05, -.19), P(u * .58 + v * .05, v * .58 - u * .05, -.19), P(u * .82 + v * .05, v * .82 - u * .05, -.19), P(u * .82 - v * .05, v * .82 + u * .05, -.19)]], back), rgb(INKW) if k < 6 else ENRED))
    o = [Shape(q.bm, q.color if callable(q.color) else (lambda p, n_, c_=q.color: c_), q.hard) for q in o]
    return o + [_shape(outward([[P(s * .66, c * .66, -.26), P(c * .13 - s * .2, -s * .13 - c * .2, -.26), P(-c * .13 - s * .2, s * .13 - c * .2, -.26)]], back), ENRED), octa(P(0, 0, -.24), .14 * r, rim, 1)]
def peg(at, k, m=None, col=WOODW): at, m = Vector(at), m or Matrix.Identity(3); return [box(tuple(at + m @ Vector((q * .16 * k, 0, 0))), (.2 * k, 1.5 * k, .3 * k), col, m @ rot(0, 0, q * 5)) for q in (1, -1)] # a clothes peg
def bag(at, r, col=SACKC, m=None, seg=9, tie=ROPEW): # a tied sack hanging from `at`
    return [lathe([(.5 * r, 0), (.14 * r, -.36 * r), (.62 * r, -.72 * r), (1.0 * r, -1.4 * r), (1.02 * r, -1.95 * r), (.7 * r, -2.4 * r), (.02, -2.5 * r)], col, seg, at, m, 60), ring(.2 * r, .1 * r, tie, tuple(Vector(at) + (m or Matrix.Identity(3)) @ Vector((0, -.38 * r, 0))), m, 8, 4)]
