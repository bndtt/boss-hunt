"""What everything in the Pillow Kingdom is made of: pillows, patchwork, wool, felt, buttons, stitches. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
LAMP, LAMP2, MOONG = '#ffb02e', '#ffd070', '#ffe2a0'
CREAMP = _t('#b8a8b8', '#fffaf0'); BLUEP = _t('#4a5aa8', '#a8bcf8'); NAVYP = _t('#262c62', '#6876c0'); MUST = _t('#b87a1c', '#ffd878'); CORALP = _t('#b84a4a', '#ffa898'); MINTP = _t('#4a9484', '#b4f0dc'); LILACP = _t('#7a68b8', '#d8c8ff'); ROSEP = _t('#b8587a', '#ffc0d4'); WOODP = lambda p, n: mix(rgb('#6a4438'), rgb('#d8a880'), .48 + .36 * n[1] - .12 * n[2] + .06 * math.sin(p[1] * 1.3 + p[0] * .8)); FELT = _t('#8a2434', '#f06a70'); INKP = _t('#1c1a30', '#5a5680'); THREAD = _t('#c8b8a0', '#fffaea'); BROWNP = _t('#7a4a34', '#d8a078'); GOLDP = _t('#a8701c', '#ffe08a'); STEELP = _t('#6a7090', '#e8ecff'); MONST = _t('#2a4a78', '#7ac0e8')
CLOTHS = (CREAMP, BLUEP, MUST, CORALP, MINTP, LILACP, ROSEP, NAVYP)
V3 = (0, 0, 1)
def pillow(at, w, h, d, color=CREAMP, m=None, n=6, pinch=.12, hard=70):
    """A pillow w wide and h long lying in the x/z plane of m, d thick, its four corners pulled out."""
    at, m = Vector(at), m or Matrix.Identity(3); bm = bmesh.new(); G = {1: [], -1: []}
    for q in (1, -1):
        for i in range(n + 1):
            row = []
            for j in range(n + 1):
                u, v = i / n * 2 - 1, j / n * 2 - 1
                if q < 0 and (i in (0, n) or j in (0, n)): row.append(G[1][i][j]); continue
                t = ((1 - abs(u) ** 2.6) * (1 - abs(v) ** 2.6)) ** .55; row.append(bm.verts.new(B(at + m @ Vector((w / 2 * u * (1 - pinch * (1 - v * v)), q * d / 2 * t, h / 2 * v * (1 - pinch * (1 - u * u)))))))
            G[q].append(row)
        for a, b in zip(G[q], G[q][1:]):
            for j in range(n): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    bm.normal_update(); mid = B(at) # recalc_face_normals turned some thin pillows inside out, and Roblox shows no back faces
    for f in bm.faces:
        if (f.calc_center_median() - mid).dot(f.normal) < 0: f.normal_flip()
    return Shape(bm, color, hard)
def patchwork(cell=2.0, cols=CLOTHS, seed=1, ox=0, oy=0, oz=0):
    """Colours in squares, for anything large enough to have vertices near the seams."""
    q = random.Random(seed); T_ = [q.randrange(len(cols)) for _ in range(512)]
    def f(p, n): i, j, k = (int(math.floor((p[a] + o) / cell)) for a, o in ((0, ox), (1, oy), (2, oz))); return cols[T_[(i * 7 + j * 31 + k * 13) % 512]](p, n)
    return f
def stitches(pts, r=.07, L=.4, color=THREAD, n=None):
    """A dashed line of thread along a path."""
    P0 = catmull(pts, 40); tot = sum((b - a).length for a, b in zip(P0, P0[1:])); n = n or max(2, int(tot / (L * 1.8))); P = catmull(pts, n * 2); return [tube([P[i], P[i + 1]], [r, r], color, 3, 1, 1, (.01, .3, 1)) for i in range(0, n * 2, 2)]
def button_(at, r, color=MUST, m=None, holes=4):
    """A button whose face looks along m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); k = m @ rot(-90, 0, 0); return [lathe([(r * .96, -.1 * r), (r, .1 * r), (r * .84, .24 * r), (r * .7, .14 * r), (.02, .14 * r)], color, 12, tuple(at), k, 40)] + [ball(tuple(at + k @ Vector((math.cos(a) * r * .28, .15 * r, math.sin(a) * r * .28))), r * .11, INKP, sub=1) for a in [i / holes * math.tau + .78 for i in range(holes)]]
def yarn(at, r, color, seed=1, m=None):
    """A ball of wool with a few loops round it."""
    q = random.Random(seed); return [ball(tuple(at), r, color, sub=2, hard=80)] + [ring(r * 1.0, r * .09, color, tuple(at), rot(q.uniform(0, 180), q.uniform(0, 180), 0), 12, 3) for _ in range(5)]
def bigstar(at, r, color=LAMP, m=None, thick=.3): m = m or Matrix.Identity(3); return plate([(math.sin(i * math.pi / 5) * r * (1 if i % 2 == 0 else .52), math.cos(i * math.pi / 5) * r * (1 if i % 2 == 0 else .52)) for i in range(10)][::-1], thick * r, color, m, at, .3)
