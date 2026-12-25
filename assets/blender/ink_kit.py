"""What everything in the Ink Scroll is made of: wet ink, washed-out ink, paper, and one red. Use after `from kit import *`."""
from kit import *
REDG = '#e02414'
def _t(lo, hi, k=.44, z=.14): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
INK = _t('#08070d', '#45434f'); GREY = _t('#33313c', '#8a8791'); WASH = _t('#8f8b94', '#dcd7d4'); PAPER = _t('#cdc1aa', '#fff9ec', .42, .1); RED = _t('#a0140d', '#ff4a32'); BAMBOO = _t('#6e6a5c', '#d8d0b8')
V3 = (0, 0, 1)
def fade(y0, y1, top=INK, low=PAPER, rough=.0):
    """Ink above, bare paper below, as painted mountains fade into mist."""
    return lambda p, n: mix(low(p, n), top(p, n), smooth(y0, y1, p[1] + rough * noise.noise(Vector((p[0] * .35, p[1] * .12, p[2] * .35)))))
def stroke(pts, w, color=INK, n=12, seg=6, flat=.45, up=V3, tails=3, press=(.3, 1, .9, .7, .45), sd=1):
    """One brush stroke: thin where the brush lands, thick in the middle, dry hairs where it leaves the paper."""
    P = [Vector(p) for p in pts]; out = [tube(P, [w * k for k in press], color, seg, n, flat, up)]; d = (P[-1] - P[-2]).normalized(); s = d.cross(Vector(up)); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); r = random.Random(sd); L = w * 3.2
    for i in range(tails): u = (i - (tails - 1) / 2) * w * .42; a = P[-1] - d * w * .5 + s * u; out.append(tube([a, a + d * L * .5 * r.uniform(.7, 1.2) + s * u * .3, a + d * L * r.uniform(.7, 1.2) + s * u * .5], [w * .3, w * .2, .01], color, 4, 2, .7, up))
    return out
def drops(c, r, n, R_=1.0, color=INK, sd=1, flat=1.0):
    """Spatter round c."""
    q = random.Random(sd); out = []
    for i in range(n): a = i * 2.39996 + q.uniform(-.4, .4); k = R_ * q.uniform(.55, 1.15); z = r * q.uniform(.35, 1); out.append(ball((c[0] + math.cos(a) * k, c[1], c[2] + math.sin(a) * k), (z, z * flat, z), color, sub=1))
    return out
MARKS = (((0, -.5, 1.2, .17), (-.52, -.12, .17, .8), (0, .06, .17, 1.2), (.52, -.12, .17, .8)), ((-.42, .1, .16, 1.2), (.42, .1, .16, 1.2), (0, .55, .9, .16), (0, 0, .7, .16), (0, -.52, 1.2, .16)), ((0, .55, 1.2, .16), (0, 0, .16, 1.1), (-.42, -.1, .5, .16), (.42, -.3, .5, .16), (.1, -.6, 1.0, .16)))
def chop(c, s, m=None, kind=0, deep=.16, color=RED, mark=PAPER):
    """A red seal print, s wide, looking along -z. The first mark is the old sign for a mountain, the others only look like writing."""
    c, m = Vector(c), m or Matrix.Identity(3); return [box(tuple(c), (s, s, s * deep), color, m, .06 * s)] + [box(tuple(c + m @ Vector((x * s * .5, y * s * .5, -s * deep * .5))), (w * s * .5, h * s * .5, s * .05), mark, m) for x, y, w, h in MARKS[kind % 3]]
def sheet(path, width, color, nu=8, n=18, thick=.12, side=(1, 0, 0), hard=60):
    """A strip of paper along a path. color(u, v, n) with u across 0..1 and v along 0..1."""
    P = catmull(path, n); s = Vector(side).normalized(); bm = bmesh.new(); F = [], []; uv = {}
    for k in (0, 1):
        for i, p in enumerate(P):
            t = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); o = t.cross(s).normalized() * thick * (.5 - k); row = []
            for j in range(nu + 1): w = width(i / n) if callable(width) else width; q = p + s * w * (j / nu - .5) + o; row.append(bm.verts.new(B(q))); uv[tuple(round(x, 3) for x in q)] = (j / nu, i / n)
            F[k].append(row)
    a, b = F
    for i in range(n):
        for j in range(nu): bm.faces.new((a[i][j], a[i][j + 1], a[i + 1][j + 1], a[i + 1][j])); bm.faces.new((b[i][j], b[i + 1][j], b[i + 1][j + 1], b[i][j + 1]))
        for j in (0, nu): bm.faces.new((a[i][j], a[i + 1][j], b[i + 1][j], b[i][j]))
    for i in (0, n): [bm.faces.new((a[i][j], b[i][j], b[i][j + 1], a[i][j + 1])) for j in range(nu)]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); keys = list(uv); return Shape(bm, lambda p, nn: color(*(uv.get(tuple(round(x, 3) for x in p)) or uv[min(keys, key=lambda k: (Vector(k) - Vector(p)).length)]), nn), hard)
def roller(c, L, r, m=None, wood=INK, knob=RED):
    """The rod of a scroll, along x."""
    c, m = Vector(c), m or Matrix.Identity(3); M_ = m @ rot(0, 0, 90); return [lathe([(r, -L / 2), (r, L / 2)], PAPER, 14, tuple(c), M_, 30)] + [lathe([(r * 1.16, q * L / 2 - .12), (r * 1.2, q * L / 2 + q * .1), (r * .6, q * (L / 2 + .3)), (r * .75, q * (L / 2 + .6)), (r * .8, q * (L / 2 + .95)), (.02, q * (L / 2 + 1.1))], lambda p, n, q=q: (knob if abs((m.inverted() @ (Vector(p) - c)).x) > L / 2 + .45 else wood)(p, n), 12, tuple(c), M_, 28) for q in (1, -1)]
def pine(at, h, lean=(0, 0), sd=0, needles=GREY, k=1.0, tiers=3):
    """A crooked little pine as painters like them: a bent trunk and flat clouds of needles."""
    at = Vector(at); top = at + Vector((lean[0], h, lean[1])); mid = at + Vector((-lean[0] * .4 + h * .08, h * .5, 0)); out = [tube([at - Vector((0, h * .05, 0)), mid, top], [h * .06, h * .045, h * .02], INK, 5, 4, 1, V3)]
    for i in range(tiers): u = .5 + .5 * i / max(1, tiers - 1); p = at.lerp(top, u) + Vector(((-1) ** (i + sd) * h * .2 * (1.2 - u), 0, 0)); w = h * (.34 - .1 * i) * k; out.append(ball(tuple(p), (w, w * .3, w * .7), needles, sub=1, hard=80))
    return out
