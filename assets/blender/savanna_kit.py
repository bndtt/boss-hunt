"""What everything in the Safari Symphony is made of: brass, varnished wood, drum skins, cymbals, piano keys, strings. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .09 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
BRASS = lambda p, n: mix(rgb('#8e4c0c'), rgb('#ffdf6a'), .5 + .42 * n[1] + .16 * n[0] - .16 * n[2]); COPPER = lambda p, n: mix(rgb('#7c2f18'), rgb('#ffa468'), .5 + .4 * n[1] + .16 * n[0] - .14 * n[2]); SILV = _t('#6c7690', '#f4f8ff')
VARN = grain('#6e2210', '#e8803c'); MAPLE = grain('#9c6430', '#f8d494'); EBON = _t('#17111c', '#5c4c62'); IVORY = _t('#c4b294', '#fffcf0'); SKIN = _t('#c09a68', '#fff0cc'); FUR = _t('#9a5a28', '#f8c47c'); FURL = _t('#cba878', '#fff4dc'); CRIM = _t('#74101f', '#f04c58'); TEALP = _t('#0f6664', '#62e6d0'); GRASSP = _t('#a07018', '#fbdc6c'); LEAFP = _t('#44702a', '#b8de5c'); ROCKP = _t('#883420', '#f09a60'); SLATE = _t('#465274', '#b8c8e8'); FELTP = _t('#b8a890', '#fffdf2')
INKN, STR, GLOW = '#1c1420', '#fff2c0', '#ffd45a'
V3 = (0, 0, 1)
def turn_to(d, up=(0, 0, 1)):
    """A turn that takes +y to d."""
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def cymbal(at, r, m=None, color=None, seg=20): return lathe([(.02, -.03 * r), (r * .96, -.035 * r), (r, 0), (r * .62, .07 * r), (r * .24, .13 * r), (r * .17, .24 * r), (.02, .27 * r)], color or BRASS, seg, at, m, 28)
def drum(at, r0, r1, h, shell, m=None, seg=14, hoop=None, lace=0, skin=SKIN):
    """A drum r0 wide at the foot and r1 at the skin; lace = how many zigzags of rope hold the skin."""
    at, m, hoop = Vector(at), m or Matrix.Identity(3), hoop or BRASS; out = [lathe([(.02, 0), (r0, 0), (r0 + (r1 - r0) * .5 - .06 * r1, h * .5), (r1 * .97, h * .97), (.02, h * .97)], shell, seg, tuple(at), m, 45), lathe([(r1 * .99, h * .95), (r1 * 1.0, h), (.02, h * 1.004)], skin, seg, tuple(at), m, 40), ring(r1 * 1.01, r1 * .06, hoop, tuple(at + m @ Vector((0, h * .95, 0))), m, seg, 3), ring(r0 * 1.02, r0 * .06, hoop, tuple(at + m @ Vector((0, h * .06, 0))), m, seg, 3)]
    if lace: P = [tuple(at + m @ Vector((math.cos(a) * r, y, math.sin(a) * r))) for i in range(lace * 2) for a, r, y in ((i / lace / 2 * math.tau, (r1 * 1.03 if i % 2 else r0 + (r1 - r0) * .2 + .03 * r1), h * (.9 if i % 2 else .2)),)]; out += [tube([a, b], [.035 * r1, .035 * r1], FELTP, 3, 1) for a, b in zip(P, P[1:] + P[:1])]
    return out
def bell_(at, d, r0, r1, h, color=None, seg=16, dark='#4a1c08'):
    """The flared mouth of a horn, looking along d."""
    m = turn_to(d); return [lathe([(r0, 0), (r0 * 1.12, h * .34), (r0 * 1.5, h * .62), (r1 * .62, h * .86), (r1 * .97, h), (r1, h * 1.02), (r1 * .9, h * 1.0), (r1 * .52, h * .86), (r0 * .9, h * .5)], color or BRASS, seg, tuple(at), m, 40), lathe([(r0 * 1.1, h * .52), (.02, h * .5)], dark, seg, tuple(at), m, 40)]
def note(at, k, m=None, color=INKN, flag=1, both=False):
    """A quaver, k high; both = two of them under one beam."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y: tuple(at + m @ Vector((x * k, y * k, 0))); hd = lambda x: ball(P(x, .14), (.2 * k, .145 * k, .11 * k), color, m @ rot(0, 0, 22), 1); st = lambda x, y1: tube([P(x + .17, .16), P(x + .17, y1)], [.035 * k, .035 * k], color, 4, 1, 1, tuple(m @ Vector((0, 0, 1))))
    if both: return [hd(0), hd(.62), st(0, .92), st(.62, 1.02), plate([(.14, .78), (.82, .88), (.82, 1.04), (.14, .94)], .1 / k * k * .9, color, m @ Matrix.Diagonal((k, k, k)), tuple(at))]
    return [hd(0), st(0, 1.0)] + ([tube([P(.17, 1.0), P(.42, .74), P(.36, .5)], [.07 * k, .06 * k, .01 * k], color, 4, 4, .6, tuple(m @ Vector((0, 0, 1))))] if flag else [])
def curl(at, r, w, color, m=None, turns=1.6, tail=None, n=22, seg=6, flat=1.5):
    """A violin scroll in m's x/y plane; tail = where its strip comes from, in the same plane."""
    at, m = Vector(at), m or Matrix.Identity(3); P = []
    for i in range(n + 1): u = i / n; a = -u * turns * math.tau; q = r * (1 - .86 * u); P.append(at + m @ Vector((math.cos(a) * q, math.sin(a) * q, 0)))
    if tail: P = [at + m @ Vector((*tail, 0)), at + m @ Vector(((tail[0] + r) / 2 + r * .1, tail[1] / 2, 0))] + P
    return tube(P, [w * .8, w, w * .9, w * .6, w * .42], color, seg, n + 4, flat, tuple(m @ Vector((0, 0, 1))), 60)
def fhole(at, k, m=None, side=1, color=INKN):
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y: tuple(at + m @ Vector((x * k * side, y * k, 0))); up = tuple(m @ Vector((0, 0, 1))); return [tube([P(.16, .46), P(-.02, .5), P(-.1, .3), P(0, 0), P(.1, -.3), P(.02, -.5), P(-.16, -.46)], [.05 * k, .05 * k, .07 * k, .085 * k, .07 * k, .05 * k, .05 * k], color, 4, 10, .6, up), ball(P(.17, .38), .085 * k, color, sub=1), ball(P(-.17, -.38), .085 * k, color, sub=1)]
def keys(at, n, w, L, m=None, thick=.3, start=0):
    """A keyboard n white keys wide along m's x, the keys L long towards m's -z, their tops at the origin."""
    at, m = Vector(at), m or Matrix.Identity(3); W_ = [box(tuple(at + m @ Vector(((i + .5 - n / 2) * w, -thick / 2, 0))), (w * .93, thick, L), IVORY, m) for i in range(n)]
    return W_ + [box(tuple(at + m @ Vector(((i + 1 - n / 2) * w, thick * .32, L * .19))), (w * .56, thick * .8, L * .62), EBON, m) for i in range(n - 1) if (i + start) % 7 not in (2, 6)]
def bellow(z0, z1, w, h, c, n=3, side=None, edge=None, amp=.09, dy=0):
    """Folds of an accordion between z0 and z1, a rounded square w by h round the point c = (x, y)."""
    side, edge = side or CRIM, edge or BRASS; bm = bmesh.new(); G = []
    for i in range(n * 4 + 1):
        k = 1 + (-amp, .55 * amp, amp, .55 * amp)[i % 4]; z = z0 + (z1 - z0) * (i + (0, .5, 0, -.5)[i % 4]) / (n * 4); y = c[1] + dy * (i / n / 4 - .5); G.append([bm.verts.new(B((c[0] + sx * w / 2 * k * a, y + sy * h / 2 * k * b, z))) for sx, sy, a, b in ((1, 1, 1, .72), (1, 1, .72, 1), (-1, 1, .72, 1), (-1, 1, 1, .72), (-1, -1, 1, .72), (-1, -1, .72, 1), (1, -1, .72, 1), (1, -1, 1, .72))])
    for a, b in zip(G, G[1:]):
        for j in range(8): bm.faces.new((a[j], a[(j + 1) % 8], b[(j + 1) % 8], b[j]))
    bm.faces.new(G[0]); bm.faces.new(G[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def col(p, n_, w=w, h=h, c=c): return (edge if max(abs(p[0] - c[0]) / w, abs(p[1] - c[1]) / h) * 2 > 1 + amp * .8 else side)(p, n_)
    return Shape(bm, col, 20)
def stave(P, up, r=.05, color=INKN): return [tube([Vector(p) + Vector(up) * i for p in P], [r] * len(P), color, 3, 8) for i in range(5)]
