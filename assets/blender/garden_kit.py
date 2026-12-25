"""What everything in the Giant's Garden is made of: leaves, petals, chitin, clay, dew. Use after `from kit import *`."""
from kit import *
POLLEN, DEWG, BERRY = '#f5a21c', '#5fe0f0', '#f0306a'
def _t(lo, hi, k=.44, z=.14): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
LEAF = _t('#1f7a34', '#8fe05a'); LEAF2 = _t('#1a5f4a', '#5cc88a'); LIME = _t('#6a9c1c', '#dcf47a'); STEM = _t('#3a7a2c', '#a8dc6a'); PINK = _t('#d04a86', '#ffc2da'); WHITEP = _t('#e0c8d8', '#ffffff', .4, .1); SUNP = _t('#e08a14', '#ffe46a'); SOIL = _t('#4a2a20', '#9a6648'); CLAY = _t('#a8482a', '#f09a6a'); BARK = _t('#5a3826', '#b8835a'); INKB = _t('#181428', '#564e78'); RED = _t('#b01f24', '#ff6a50'); PURP = _t('#5a2f96', '#c79af4'); CREAM = _t('#d8c09a', '#fff8e0', .4, .1); STRAW = _t('#b07a24', '#ffe08a')
V3 = (0, 0, 1)
def leaf(p0, p1, w, color=LEAF, bend=(0, 0, 0), up=V3, n=7, seg=6, flat=.1, press=(.12, .8, 1, .7, .01), rib=None):
    """A leaf or petal from p0 to p1, w wide on either side; up = the way its face looks."""
    p0, p1 = Vector(p0), Vector(p1); m = (p0 + p1) / 2 + Vector(bend); out = [tube([p0, p0.lerp(m, .55) + Vector(bend) * .2, m, m.lerp(p1, .55) + Vector(bend) * .12, p1], [w * k for k in press], color, seg, n, flat, up)]
    if rib: u = Vector(up).normalized() * w * flat * .8; out.append(tube([p0 + u * .3, m + u, p1.lerp(m, .15) + u * .5], [w * .1, w * .07, w * .02], rib, 4, 4, 1, up))
    return out
def flower(c, r, m=None, petals=9, color=PINK, eye=SUNP, cup=20, w=.3, layers=1, seg=5, n=4, eye_r=.34):
    """An open flower looking along m's -z."""
    c, m = Vector(c), m or Matrix.Identity(3); out = []
    for L in range(layers):
        for i in range(petals):
            a = (i + .5 * (L % 2)) / petals * math.tau; q = m @ rot(0, 0, math.degrees(a)) @ rot(cup + 22 * L, 0, 0); k = r * (1 - .2 * L); out += [tube([c + q @ Vector((0, r * eye_r * .6, 0)), c + q @ Vector((0, k * .6, -.04 * r)), c + q @ Vector((0, k, .1 * r))], [k * w * .5, k * w, k * w * .35], color, seg, n, .16, tuple(q @ Vector((0, 0, 1))))]
    return out + [ball(tuple(c + m @ Vector((0, 0, -.06 * r))), (r * eye_r, r * eye_r, r * eye_r * .55), eye, m, 2 if r * eye_r > .5 else 1)]
def spots(c, r, dirs, s, color=INKB):
    """Flat dots lying on an oval."""
    c = Vector(c); out = []
    for d in dirs: d = Vector(d).normalized(); p = c + Vector((d.x * r[0], d.y * r[1], d.z * r[2])); nn = Vector((d.x / r[0], d.y / r[1], d.z / r[2])).normalized(); u = nn.cross(Vector((.2, .1, 1))).normalized(); M_ = Matrix((u, nn, u.cross(nn))).transposed(); out.append(lathe([(s, -.1 * s), (s * .9, .12 * s), (.02, .16 * s)], color, 9, tuple(p), M_, 40))
    return out
def toadstool(at, h, r, cap, stem=CREAM, lean=(0, 0), dots=None, sides=14, squash=.55, gill=True):
    """A mushroom: stalk, gills, cap."""
    at = Vector(at); top = at + Vector((lean[0], h, lean[1])); out = [tube([at - Vector((0, .1 * h, 0)), at.lerp(top, .5) - Vector((lean[0] * .25, 0, lean[1] * .25)), top], [r * .3, r * .2, r * .24], stem, 7, 4, 1, V3), lathe([(r * .3, -.02 * r), (r * .96, -.06 * r), (r, .06 * r), (r * .88, .3 * r * squash / .55), (r * .55, .55 * r * squash / .55), (.02, .68 * r * squash / .55)], cap, sides, tuple(top), None, 50)]
    if gill: out.append(lathe([(r * .24, -.16 * r), (r * .9, -.05 * r), (r * .3, .02 * r)], _t('#c8906a', '#ffe8c8'), sides, tuple(top), None, 60))
    if dots:
        for i in range(6): a = i * 2.4; k = .5 + .3 * (i % 2); p = top + Vector((math.cos(a) * r * k, r * squash * (.92 - .55 * k * k) + .02, math.sin(a) * r * k)); out.append(ball(tuple(p), (r * .13, r * .06, r * .13), dots, sub=1))
    return out
def fuzz(c, r, count, L, thick, color, seed=1, low=-1.0, high=1.0):
    """Short fur round an oval."""
    c = Vector(c); out = []
    for i in range(count): y = low + (high - low) * (i + .5) / count; a = i * 2.39996 + seed; k = math.sqrt(max(0, 1 - y * y)); d = Vector((math.cos(a) * k, y, math.sin(a) * k)); p = c + Vector((d.x * r[0], d.y * r[1], d.z * r[2])) * .9; out.append(tube([p, p + d * L * .5, p + d * L - Vector((0, L * .25, 0))], [thick, thick * .7, .02], color, 4, 2, .8))
    return out
