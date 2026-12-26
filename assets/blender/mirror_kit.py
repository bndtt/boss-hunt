"""What everything on the Mirror Flats is made of. One rule: above the water it is morning, in the reflection it is still night. Use after `from kit import *`."""
from kit import *
from rail_kit import _t, grain, turn_to, rod, bar, faced, eye, put, adds
from origami_kit import _shape, outward
from circus_kit import surf, octa
from world_kit import Limb
V3 = (0, 0, 1)
SALT, SALTD, ROSEC, DAWN = _t('#a893b8', '#fff4ea'), _t('#8878a4', '#dccbdc'), _t('#b06a86', '#ffc8bc'), _t('#c8603c', '#ffc060')
NIGHTC, NIGHTL, NIGHTM, DUSK = _t('#12143c', '#3c4690'), _t('#2a3078', '#7c8cdc'), _t('#1c1e58', '#5460b4'), _t('#4c4484', '#a898d8')
GOLDM, STONEM, WOODM, AQUA = _t('#a8620c', '#ffdc78'), _t('#50588c', '#b0b8e0'), grain('#50405c', '#b09ab0'), _t('#4c98b0', '#c4f0ec')
INKM, STARM, WINM, MOONM = '#12102a', '#fff0c0', '#e8901c', '#f4d898'
def flipy(sh, y, col=None):
    """The same shape under a mirror that lies at height y. col = another colour, or a function that turns the old one into the new one."""
    bm = sh.bm.copy(); f = sh.color if col is None else col if callable(col) else (lambda p, n, c=rgb(col): c)
    for v in bm.verts: v.co.z = 2 * y - v.co.z
    bmesh.ops.reverse_faces(bm, faces=bm.faces); return Shape(bm, lambda p, n: f((p[0], 2 * y - p[1], p[2]), (n[0], -n[1], n[2])), sh.hard)
def nightly(f, lo='#12143c', hi='#8494e4'):
    """What a colour looks like in the reflection: only its light and dark are left."""
    lo, hi = rgb(lo), rgb(hi); return lambda p, n: (lambda c: mix(lo, hi, 1.25 * (.3 * c[0] + .55 * c[1] + .15 * c[2]) - .12))(f(p, n))
def turned(sh, at, m, k=1.0):
    """Moves a shape made round the origin."""
    bm = sh.bm.copy(); at = Vector(at); inv = m.inverted()
    for v in bm.verts: v.co = B(at + m @ (Vector(R(v.co)) * k))
    return Shape(bm, lambda p, n, f=sh.color: f(tuple((inv @ (Vector(p) - at)) / k), tuple(inv @ Vector(n))), sh.hard)
def pane(at, r, rz=None, th=.3, seg=36, day=('#5cb0c4', '#d8f8f0'), night=('#14184c', '#4854a8'), rim=GOLDM, m=None, waves=4, lip=.16):
    """A sheet of lake that hangs in the air: morning on its upper side, night on the lower one, ripples on both."""
    at, m = Vector(at), m or Matrix.Identity(3); q = (rz or r) / r; m2 = m @ Matrix.Diagonal((1, 1, q)); inv = m2.inverted(); K = [k / (waves * 2) for k in range(1, waves * 2 + 1)]
    prof = [(.02, th / 2)] + [(k * r * .98, th / 2 + (.05 if i % 2 == 0 else -.03)) for i, k in enumerate(K)]; prof = prof + [(a, -b) for a, b in prof[::-1]]
    def col(p, n_):
        d = inv @ (Vector(p) - at); u = math.hypot(d.x, d.z) / r; w = .5 + .5 * math.cos(u * waves * math.tau); nn = (m.inverted() @ Vector(n_)).y; lo, hi = (day if nn > 0 else night); return mix(rgb(lo), rgb(hi), .25 + .5 * w + .2 * (1 - u))
    return [lathe(prof, col, seg, tuple(at), m2, 40)] + ([ring(r, lip, rim, tuple(at), m2, seg, 5)] if rim else [])
def stars(pts, r=.2, color=STARM, seed=1): q = random.Random(seed); return [octa(p, r * q.uniform(.7, 1.35), color, 1.5) for p in pts]
def moon(at, r, m=None, col=MOONM, th=.35):
    """A crescent in x/y, its horns to the right."""
    n = 9; at, m = Vector(at), m or Matrix.Identity(3); O = [(-math.sin(a) * r, math.cos(a) * r) for a in [math.radians(-28 + 236 * k / n) for k in range(n + 1)]]; I = [(-math.sin(a) * r * .82 + r * .3, math.cos(a) * r * .82) for a in [math.radians(-8 + 196 * k / n) for k in range(n + 1)]]
    F_ = []
    for k in range(n):
        a, b, c, d = O[k], O[k + 1], I[k + 1], I[k]; f = [Vector((*x, -th / 2)) for x in (a, b, c, d)]; g = [Vector((*x, th / 2)) for x in (a, b, c, d)]; F_ += [f, g[::-1], [f[1], f[0], g[0], g[1]], [f[3], f[2], g[2], g[3]]]
    F_ = [[at + m @ v for v in f] for f in F_]; nn = (F_[0][1] - F_[0][0]).cross(F_[0][3] - F_[0][0])
    if nn.dot(m @ Vector((0, 0, -1))) < 0: F_ = [f[::-1] for f in F_]
    return surf(F_, col, 40)
def feather(p0, p1, w, col, bend=(0, 0, 0), up=V3, seg=5, n=4, flat=.24): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [w * .5, w, w * .75, .05], col, seg, n, flat, up, 60)
def range_(peaks, rx, rz, y0=0, rings=11, seg=40, rough=.8, seed=1, col=None, at=(0, 0, 0), power=1.0, foot=.12):
    """Mountains on an oval. peaks = [(x, z, height, how wide)...]. Closed below, so it can hang in the air."""
    q = random.Random(seed); at = Vector(at); ph = [q.uniform(0, 6.28) for _ in peaks]; off = q.uniform(0, 50)
    def H(x, z):
        h = 0
        for (px, pz, ph_, w), a0 in zip(peaks, ph):
            dx, dz = x - px, z - pz; d = math.hypot(dx, dz); a = math.atan2(dz, dx); k = 1 + .2 * math.cos(3 * a + a0) + .1 * math.cos(5 * a - a0); h = max(h, ph_ * (1 - (d / (w * k)) ** power))
        e = math.hypot(x / rx, z / rz); return max(0, h * smooth(1.0, 1 - foot, e) + rough * noise.noise(Vector((x * .35 + off, z * .35, 1))) * smooth(1, .8, e) * smooth(0, 3, h)) + (0 if e > .995 else .3)
    V_ = [[Vector((0, y0 + H(0, 0), 0))] * seg]; R_ = [((i + 1) / rings) ** .92 for i in range(rings)]
    for i, k in enumerate(R_): V_.append([Vector((math.cos(a) * rx * k, y0 + H(math.cos(a) * rx * k, math.sin(a) * rz * k), math.sin(a) * rz * k)) for a in [(j + .5 * (i % 2)) / seg * math.tau for j in range(seg)]])
    F_ = []
    for i in range(len(V_) - 1):
        s = (i - 1) % 2 if i else 0
        for j in range(seg):
            a, b, c, d = V_[i][j], V_[i][(j + 1) % seg], V_[i + 1][(j + 1) % seg], V_[i + 1][j]
            F_ += [[a, d, c]] if i == 0 else [[a, d, b], [b, d, c]] if s else [[a, c, b], [a, d, c]]
    F_ = [[at + v for v in (f if (f[1] - f[0]).cross(f[2] - f[0]).y > 0 else f[::-1])] for f in F_ if (f[1] - f[0]).cross(f[2] - f[0]).length > 1e-6]; return surf(F_, col or SALT, 24), H
