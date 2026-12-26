"""What everything in Kintsugi Valley is made of: blue-and-white china, brushwork, golden seams, cups, plates. Use after `from kit import *`."""
from kit import *
from world_kit import tree_of, Look, paint, stroke
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .54 + k * n[1] - z * n[2])
CHINA = _t('#98a8c8', '#ffffff', .42, .14); COB = _t('#0e1f66', '#4c7cf4'); COBL = _t('#3a5cb8', '#a8c8ff'); GOLDK = lambda p, n: mix(rgb('#9c5a10'), rgb('#ffe68c'), .52 + .4 * n[1] + .14 * n[0] - .14 * n[2]); CELA = _t('#4a8c7c', '#c4f2de'); CORALK = _t('#a8341f', '#ff947a'); TEAC = _t('#5a2e10', '#d8985a'); LACQ = _t('#3a0f16', '#b04438'); LACQD = _t('#1c0a10', '#6a3034'); BAMB = _t('#a87a34', '#f4d890'); PLUM = _t('#c0487a', '#ffc8dc'); CLAYK = _t('#8a5238', '#e8b08a'); BRICK = _t('#7a3420', '#e08a5c'); JADEG = _t('#2f7a5c', '#a4e8bc'); INKB = _t('#101a40', '#3c4c88')
SEAM, STEAMK, FIREK = '#e8980c', '#f4f8ff', '#f07010'
NAVYK = '#0c1440'
V3 = (0, 0, 1)
def turn_to(d, up=(0, 0, 1)):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def banded(rings, base=None, col=None, at=(0, 0, 0), m=None):
    """China with painted rings: rings = [(from, to)...] in heights along m's y above `at`."""
    base, col = base or CHINA, col or COB; ax = (m or Matrix.Identity(3)) @ Vector((0, 1, 0)); at = Vector(at)
    def f(p, n): h = (Vector(p) - at).dot(ax); return (col if any(a <= h <= b for a, b in rings) else base)(p, n)
    return f
def turned_(prof, rings=(), at=(0, 0, 0), m=None, seg=18, base=None, col=None, hard=60, wob=None):
    """A thrown pot; every painted ring gets its own edge in the profile, so the paint stays sharp."""
    ys = [y for _, y in prof]; P = []
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
        P.append((r0, y0)); cuts = sorted({c for a, b in rings for c in (a, b) if min(y0, y1) + 1e-3 < c < max(y0, y1) - 1e-3}, reverse=y1 < y0)
        for c in cuts: u = (c - y0) / (y1 - y0); P += [(r0 + (r1 - r0) * u, c - 1e-3 * (1 if y1 > y0 else -1)), (r0 + (r1 - r0) * u, c + 1e-3 * (1 if y1 > y0 else -1))]
    P.append(prof[-1]); bm_ = lathe(P, CHINA, seg, at, m, hard, wob); mid = [((a + b) / 2, (b - a) / 2) for a, b in rings]; ax = (m or Matrix.Identity(3)) @ Vector((0, 1, 0)); A_ = Vector(at); base, col = base or CHINA, col or COB
    def f(p, n): h = (Vector(p) - A_).dot(ax); return (col if any(abs(h - c) <= w for c, w in mid) else base)(p, n)
    bm_.color = f; return bm_
def cup(at, r, h, m=None, seg=14, base=None, col=None, tea=True, handle=True, rings=((.72, .82),), foot=True):
    """A cup r wide at the lip; returns [(shape, material)...]."""
    at, m = Vector(at), m or Matrix.Identity(3); out = [(turned_([(.02, 0), (r * .46, 0), (r * .5, h * .1), (r * .8, h * .34), (r * .96, h * .7), (r, h), (r * .9, h), (r * .84, h * .74), (.02, h * .72)], [(a * h, b * h) for a, b in rings], tuple(at), m, seg, base, col), 'm')]
    if tea: out.append((lathe([(r * .86, h * .76), (.02, h * .8)], TEAC, seg, tuple(at), m, 60), 'm'))
    if handle: P = lambda x, y: tuple(at + m @ Vector((x * r, y * h, 0))); out.append((tube([P(.9, .82), P(1.42, .86), P(1.44, .4), P(.82, .3)], [r * .1, r * .12, r * .11, r * .08], base or CHINA, 6, 8, 1, tuple(m @ Vector((0, 0, 1)))), 'm'))
    return out
def saucer(at, r, m=None, seg=16, base=None, col=None): return turned_([(.02, -.02 * r), (r * .4, -.02 * r), (r * .9, .14 * r), (r, .2 * r), (r * .94, .22 * r), (r * .5, .08 * r), (.02, .07 * r)], (), at, m, seg, base, col, 50)
def crack(tree, look, pts, w=.09, n=None, lift=.05, mt='g'):
    """A seam of gold along a jagged line, in look's axes."""
    out = []
    for a, b in zip(pts, pts[1:]): out.append((stroke([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], [w, w * 1.1, w * .9], look, tree, SEAM if mt == 'g' else GOLDK, lift, n or 2), mt))
    return out
def jag(p, q, k=.4, n=4, seed=1):
    r = random.Random(seed); p, q = Vector((*p, 0)), Vector((*q, 0)); d = (q - p).normalized(); s = Vector((-d.y, d.x, 0)); return [tuple((p.lerp(q, i / n) + s * (r.uniform(.4, 1) * k * (-1) ** i if 0 < i < n else 0))[:2]) for i in range(n + 1)]
def flower(tree, look, c, k, col=None, leaves=True, lift=.05):
    """A painted flower with two leaves, in brush blue."""
    col = col or COB; out = []; lift = max(lift, .045 * k)
    for i in range(5): a = i / 5 * math.tau + .3; d = (math.cos(a), math.sin(a)); s = (-d[1], d[0]); out.append((paint([(c[0] + k * (d[0] * u + s[0] * v), c[1] + k * (d[1] * u + s[1] * v)) for u, v in ((.2, -.06), (.55, -.27), (.92, -.12), (.92, .12), (.55, .27), (.2, .06))], look, tree, col, lift, k * .9), 'm'))
    out.append((paint([(c[0] + k * .17 * math.cos(a), c[1] + k * .17 * math.sin(a)) for a in [i / 6 * math.tau for i in range(6)]], look, tree, GOLDK, lift * 1.3, k), 'm'))
    if leaves: out += [(stroke([(c[0] + q * k * .9, c[1] - k * .5), (c[0] + q * k * 1.5, c[1] - k * .9), (c[0] + q * k * 2.1, c[1] - k * .7)], [.04 * k, .2 * k, .02 * k], look, tree, COBL, lift, 4), 'm') for q in (1, -1)]
    return out
def swirl(tree, look, c, k, side=1, col=None, lift=.05, n=9):
    """A brushed cloud curl."""
    return [(stroke([(c[0] + side * k * math.cos(a) * r, c[1] + k * math.sin(a) * r) for a, r in ((3.6, 1.7), (2.6, 1.2), (1.2, 1.0), (-.2, .8), (-1.6, .6), (-3.0, .36))], [.04 * k, .2 * k, .2 * k, .16 * k, .13 * k, .06 * k], look, tree, col or COB, lift, n), 'm')]
def blossom(at, r, seed=1, n=5, col=None, hard=80): q = random.Random(seed); at = Vector(at); return [ball(tuple(at + Vector((q.uniform(-1, 1), q.uniform(-.5, .5), q.uniform(-1, 1))) * r * .8), r * q.uniform(.5, .8), col or PLUM, sub=1, hard=hard) for _ in range(n)]
def bao(at, k): at = Vector(at); return [lathe([(.02, 0), (k * .9, .02 * k), (k, .3 * k), (k * .7, .72 * k), (k * .16, .92 * k), (k * .1, 1.04 * k), (.02, 1.0 * k)], _t('#b8a890', '#fffaf0'), 10, tuple(at), None, 40, lambda a, h: 1 + .06 * math.cos(a * 5) * (h > .3 * k))]
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
