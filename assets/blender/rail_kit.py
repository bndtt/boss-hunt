"""What everything at the Last Stop is made of: lacquer, brass, leather, velvet, nickel, lit windows. Use after `from kit import *`."""
from kit import *
from origami_kit import tubep, boxp, moved, outward, sections, half, mx, _shape
V3 = (0, 0, 1)
def _t(lo, hi, k=.4, z=.13): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .09 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
BRASS, NICKEL, IRONR = _t('#a05e14', '#ffd878'), _t('#6a7c94', '#eef6ff'), _t('#1c2c3c', '#5c7890')
TAN, TAND, VELVET, VELVETD = _t('#a8602c', '#f0b070'), _t('#5c2c18', '#a86034'), _t('#7c1430', '#e04a5c'), _t('#4c0c24', '#a02c44')
EMER, EMERD, NAVY, IVORY, PINKT, MINTL = _t('#0c5c44', '#4cc890'), _t('#083c34', '#2c8c6c'), _t('#1c3064', '#5478c4'), _t('#c0a680', '#fff4dc'), _t('#c86c78', '#ffc4c0'), _t('#4c9c90', '#b4ecd8')
WOODR, SANDN, SANDL, STONER = grain('#5c3424', '#b87c4c'), _t('#1c5468', '#5ca4b0'), _t('#4c8c98', '#c0e0d0'), _t('#2c5468', '#8cb4bc')
RED, CREAMR = _t('#a4142c', '#ff5058'), _t('#c8b494', '#fff8e8')
INKR = '#141a28'
# windows and lamps: darker than they should look, or they burn out
WIN, LAMPR, SIGR, SIGG, STARG = '#e88a14', '#f09a20', '#e8182c', '#18c070', '#f0c060'
def turn_to(d, up=V3):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def rod(p0, p1, r, col=BRASS, sides=6, r1=None): return tube([p0, p1], [r, r if r1 is None else r1], col, sides, 1, 1, V3)
def bar(p0, p1, w, col, h=None): p0, p1 = Vector(p0), Vector(p1); return box(tuple((p0 + p1) / 2), (w, (p1 - p0).length, h or w), col, turn_to(p1 - p0))
def faced(at, r, color, m=None, seg=12, th=.12): return lathe([(.02, 0), (r, 0), (r, th), (.02, th)], color, seg, at, (m or Matrix.Identity(3)) @ rot(-90, 0, 0), 20) # a disc looking along m's -z
def eye(c, r, m=None, look=(0, 0), white='#fff4e0', iris=INKR, lid=None, ring_=None):
    """[(shape, material)...]: a round eye with a light in it, looking along m's -z."""
    c, m = Vector(c), m or Matrix.Identity(3); P = lambda x, y, z: tuple(c + m @ Vector((x, y, z)) * r); o = [(ball(P(0, 0, 0), (r, r * 1.06, r * .55), white, m, 2), 'm'), (ball(P(look[0] * .3, look[1] * .3, -.42), (r * .56, r * .66, r * .24), iris, m, 2), 'm'), (ball(P(look[0] * .3 + .2, look[1] * .3 + .28, -.64), r * .17, '#ffffff', sub=1), 'g')]
    if lid: o.append((ball(P(0, .36, .02), (r * 1.14, r * .82, r * .66), lid, m, 2), 'm'))
    if ring_: o.append((ring(1.06 * r, .16 * r, ring_, P(0, 0, .1), m @ rot(90, 0, 0), 14, 4), 'm'))
    return o
def wheel(at, r, w=.6, m=None, col=RED, spokes=8, seg=18, hub=BRASS, weight=True):
    """A spoked wheel round m's x axis."""
    at, m = Vector(at), m or Matrix.Identity(3); t = m @ rot(0, 0, 90); P = lambda x, a, k: tuple(at + m @ Vector((x, math.cos(a) * k * r, math.sin(a) * k * r))); o = [ring(.95 * r, .11 * r, NICKEL, tuple(at), t, seg, 4, 30, w * .5 / (.11 * r)), lathe([(.02, -w * .7), (.2 * r, -w * .7), (.24 * r, 0), (.2 * r, w * .7), (.02, w * .7)], hub, 9, tuple(at), t, 30)]
    o += [bar(P(0, a, .16), P(0, a, .88), .1 * r, col, .4 * w) for a in [k / spokes * math.tau for k in range(spokes)]]
    if weight: A = [math.radians(-38 + 19 * k) for k in range(5)]; o.append(_shape([[Vector(P(s * w * .3, a, .86)) for a in A][::s] + [] for s in (1, -1)], col))
    return o
def lamp(at, k, color=LAMPR, cap=BRASS):
    """A railway lantern hanging from `at`."""
    at = Vector(at); P = lambda y: tuple(at - Vector((0, y * k, 0))); return [(ring(.34 * k, .07 * k, cap, P(.3), rot(90, 0, 0), 8, 3), 'm'), (lathe([(.02, 0), (.3 * k, -.05 * k), (.7 * k, -.5 * k), (.7 * k, -.62 * k), (.02, -.62 * k)], cap, 8, P(.5), None, 30), 'm'), (lathe([(.5 * k, 0), (.58 * k, -.6 * k), (.5 * k, -1.2 * k)], color, 8, P(1.1), None, 40), 'g'), (lathe([(.02, 0), (.7 * k, 0), (.74 * k, -.3 * k), (.02, -.3 * k)], cap, 8, P(2.3), None, 30), 'm')]
def track(pts, gauge, r=.2, sleepers=8, n=None, up=(0, 1, 0), wood=WOODR, over=1.5, thick=.3, every=None):
    """Two rails on sleepers along a path; `up` = where the top of the rails looks."""
    P = catmull(pts, sleepers * 2); u = Vector(up); o = []; L, R_ = [], []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); s = t.cross(u).normalized(); v = s.cross(t); L.append(p - s * gauge / 2); R_.append(p + s * gauge / 2)
        if i % 2: o.append(box(tuple(p - v * (r + thick / 2)), (gauge * over, thick, thick * 1.6), wood, Matrix((s, v, -t)).transposed()))
    return [tube(q, [r] * len(q), NICKEL, 4, len(q) - 1, 1, tuple(u), 40) for q in (L, R_)] + o
def case(at, size, col, m=None, trim=BRASS, strap=TAND, handle=True):
    """A suitcase standing on its long side; its flat sides look along m's z."""
    at, m = Vector(at), m or Matrix.Identity(3); w, h, d = size; P = lambda x, y, z: tuple(at + m @ Vector((x * w / 2, y * h / 2, z * d / 2))); o = [box(tuple(at), size, col, m, min(size) * .12)]
    o += [box(P(x, 0, 0), (w * .07, h * 1.03, d * 1.05), strap, m) for x in (-.56, .56)] + [box(P(x, 0, 0), (w * .1, h * .1, d * 1.12), trim, m) for x in (-.56, .56)] + [box(P(x, y, 0), (w * .13, h * .13, d * 1.04), trim, m) for x in (-.9, .9) for y in (-.9, .9)]
    return o + ([tube([P(-.22, .98, 0), P(-.18, 1.26, 0), P(.18, 1.26, 0), P(.22, .98, 0)], [min(size) * .07] * 4, strap, 5, 6)] if handle else [])
def cap(at, r, m=None, col=NAVY, band_=RED):
    """A railwayman's cap, its peak towards m's -z."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * r); return [lathe([(.02, 0), (.94 * r, 0), (.96 * r, .34 * r), (1.22 * r, .7 * r), (1.16 * r, .86 * r), (.02, .94 * r)], col, 14, tuple(at), m, 35), lathe([(.95 * r, .02 * r), (1.0 * r, .02 * r), (1.0 * r, .32 * r), (.95 * r, .32 * r)], band_, 14, tuple(at), m, 35), tube([P(-.8, .06, -.5), P(-.5, -.02, -1.12), P(0, -.06, -1.36), P(.5, -.02, -1.12), P(.8, .06, -.5)], [.2 * r, .3 * r, .34 * r, .3 * r, .2 * r], INKR, 5, 8, .3, tuple(m @ Vector((0, 1, 0)))), faced(P(0, .5, -1.02), .22 * r, BRASS, m @ rot(20, 0, 0), 7, .1 * r)]
def star4(at, r, m=None, thick=.3, k=.24): return plate([(math.sin(i * math.pi / 4) * r * (k if i % 2 else 1), math.cos(i * math.pi / 4) * r * (k if i % 2 else 1)) for i in range(8)][::-1], thick * r, STARG, m, at, .5)
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
