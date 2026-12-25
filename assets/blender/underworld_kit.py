"""What everything in the Underworld is made of: skulls, bones, spider lilies, ghost fire, chains. Use after `from kit import *`."""
from kit import *
import numpy as np

BONE = lambda p, n: mix(rgb('#8f7fa8'), rgb('#fff3dc'), .56 + .44 * n[1] - .14 * n[2])
IRON = lambda p, n: mix(rgb('#1b1838'), rgb('#5b5a94'), .5 + .5 * n[1] - .12 * n[2])
GOLD = lambda p, n: mix(rgb('#a4570f'), rgb('#ffd65e'), .52 + .45 * n[1] - .18 * n[2])
RED = lambda p, n: mix(rgb('#7c0f2a'), rgb('#ff4a55'), .5 + .45 * n[1] - .15 * n[2])
DARK, FIRE, FIRE2, LILY, VIOLET = '#150f2b', '#46f0e0', '#d6fff4', '#ff3350', '#b266ff'

def stamp(a, seg, shapes, at, m=None, k=1.0):
    """Moves shapes made round the origin to `at`, turned by m and k times as large. shapes = [(shape, material)...]."""
    at, m = Vector(at), m or Matrix.Identity(3); inv = m.inverted()
    for sh, mat in shapes:
        bm = sh.bm.copy(); f = sh.color
        for v in bm.verts: v.co = B(at + m @ (Vector(R(v.co)) * k))
        a.add(seg, Shape(bm, lambda p, n, f=f: f(tuple((inv @ (Vector(p) - at)) / k), tuple(inv @ Vector(n))), sh.hard), mat)

def pair(sh, mat='m'): return [(sh, mat), (mirror(sh), mat)]

def carve(sh, holes, dark=DARK):
    """Presses hollows into a finished skin and darkens them. holes = [(centre, radii, depth)...], pressed towards +z."""
    f = sh.color
    def inside(p, c, r): return sum(((p[i] - c[i]) / r[i]) ** 2 for i in range(3)) ** .5
    for v in sh.bm.verts:
        p = R(v.co)
        for c, r, d in holes:
            q = inside(p, c, r)
            if q < 1: v.co = B((p[0], p[1], p[2] + d * (1 - q * q)))
    def color(p, n):
        k = min((inside((p[0], p[1], p[2]), (c[0], c[1], c[2] + d * .5), (r[0], r[1], r[2] + d * .6)) for c, r, d in holes), default=9)
        return mix(rgb(dark), f(p, n), smooth(.72, .98, k))
    return Shape(sh.bm, color, sh.hard)

def skull(tris=900, glow=FIRE, bone=None, angry=1.0, teeth=True):
    """A cartoon skull about 2 wide, looking along -z, centre at the origin. Returns (head shapes, jaw shapes); the jaw hangs shut."""
    c = bone or BONE
    head = blob([ball((0, .38, .22), (1.0, .92, 1.12), c), ball((.4, .3, -.62), (.5, .26, .36), c, rot(0, 0, 14 * angry)), ball((-.4, .3, -.62), (.5, .26, .36), c, rot(0, 0, -14 * angry)), ball((.66, -.26, -.52), (.3, .26, .42), c), ball((-.66, -.26, -.52), (.3, .26, .42), c), ball((0, -.5, -.62), (.56, .3, .44), c), ball((0, -.1, -.3), (.62, .5, .6), c)], .075, tris, 3, .12)
    head = carve(head, [((.42, .02, -.86), (.36, .3, .46), .42), ((-.42, .02, -.86), (.36, .3, .46), .42), ((0, -.27, -1.0), (.13, .17, .3), .2)])
    H = [(head, 'm')]; J = []
    if glow: H += pair(ball((.42, .02, -.62), (.17, .15, .14), glow, sub=2), 'g')
    if teeth:
        for i in range(6): u = (i - 2.5) / 2.5; H.append((box((u * .46, -.8, -.98 + .2 * u * u), (.15, .26, .13), '#fff6e2', rot(0, -u * 26, 0), .03), 'm'))
    jaw = blob([tube([(-.72, -.5, -.05), (-.66, -.98, -.42), (0, -1.12, -.92), (.66, -.98, -.42), (.72, -.5, -.05)], [.13, .2, .25, .2, .13], c, 9, 14, 1.0), ball((0, -1.14, -.9), (.34, .22, .22), c)], .07, 300, 3, .1); J.append((jaw, 'm'))
    if teeth:
        for i in range(6): u = (i - 2.5) / 2.5; J.append((box((u * .42, -.95, -.9 + .2 * u * u), (.14, .22, .12), '#fff6e2', rot(0, -u * 26, 0), .03), 'm'))
    return H, J

def bone(p0, p1, r, color=None, knob=1.7, n=6, bend=(0, 0, 0), seg=7):
    """A long bone with two knobs at each end."""
    p0, p1, c = Vector(p0), Vector(p1), color or BONE; d = (p1 - p0).normalized(); s = d.cross(Vector((.3, .2, 1))).normalized(); out = [tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r * 1.12, r * .82, r * 1.12], c, seg, n)]
    if knob:
        for p in (p0, p1): out += [ball(tuple(p + s * r * .7), r * knob * .72, c, sub=1, hard=80), ball(tuple(p - s * r * .7), r * knob * .72, c, sub=1, hard=80)]
    return out

def flame(at, h, r, lean=(0, 0, 0), color=FIRE, core=FIRE2, seg=7):
    """Ghost fire that licks upwards: a see-through tongue round a bright core."""
    at, l = Vector(at), Vector(lean); P = [at, at + Vector((r * .16, h * .3, 0)) + l * .2, at + Vector((-r * .2, h * .66, 0)) + l * .6, at + Vector((r * .12, h, 0)) + l]; up = (0, 0, 1)
    return [(tube(P, [r * .62, r, r * .5, .01], color, seg, 8, 1, up), 't'), (tube([at + Vector((0, h * .04, 0)), *[at + (q - at) * .62 for q in P[1:]]], [r * .4, r * .58, r * .3, .01], core, 6, 6, 1, up), 'g')]

def lily(at, k, turn=0, lean=(0, 0), color=LILY, petals=6, stem='#3c7a68', fine=True):
    """A red spider lily: petals rolled back, long threads reaching past them."""
    at = Vector(at); top = at + Vector((lean[0], 3.4, lean[1])) * k; out = [(tube([at, at + (top - at) * .5 + Vector((lean[0] * -.15 * k, 0, 0)), top], [.07 * k, .06 * k, .06 * k], stem, 4 if fine else 3, 3 if fine else 1, 1, (0, 0, 1)), 'm')]; col = two2(rgb('#a30f35'), rgb(color))
    for i in range(petals):
        a = i / petals * math.tau + turn; d = Vector((math.cos(a), 0, math.sin(a))); out.append((tube([top, top + d * .55 * k + Vector((0, .5 * k, 0)), top + d * 1.2 * k + Vector((0, .42 * k, 0)), top + d * 1.35 * k + Vector((0, -.18 * k, 0))], [.05 * k, .17 * k, .15 * k, .02 * k], col, 4 if fine else 3, 6 if fine else 3, .4), 'm'))
        a += math.pi / petals; d = Vector((math.cos(a), 0, math.sin(a))); out.append((tube([top, top + d * .9 * k + Vector((0, .3 * k, 0)), top + d * 1.75 * k + Vector((0, 1.05 * k, 0))], [.035 * k, .035 * k, .06 * k], '#ff8a8f', 3, 4 if fine else 2), 'g'))
    return out
def two2(a, b): return lambda p, n: mix(a, b, .55 + .45 * n[1])

def chain(path, r, color=None, n=10, thick=.3):
    """Links along a path, every other one turned a quarter."""
    P = catmull(path, n); out = []
    for i in range(n):
        d = (P[i + 1] - P[i]); L = d.length; d.normalize(); s = d.cross(Vector((.2, .1, 1))).normalized(); o = d.cross(s); s, o = (s, o) if i % 2 else (o, -s); m = Matrix((d, o, s)).transposed()
        out.append(ring(r, r * thick, color or IRON, tuple((P[i] + P[i + 1]) / 2), m @ Matrix.Diagonal((L * .72 / r, 1, .72)), 10, 4))
    return out

def tail(names, frm=None): return [q for q in names if q not in ('look', 'back')]
def finish(out, heights, argv, bg=(.13, .11, .24)):
    """Exports the named creatures (all without names) and draws each. "look" only draws, "back" adds a picture from behind."""
    names = argv[argv.index('--') + 1:] if '--' in argv else []; look, back = 'look' in names, 'back' in names
    for q in tail(names) or list(out):
        fresh(); a = out[q].bake()
        if not look: a.export()
        P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1)); a.to_scene(); hh = heights[q]
        render(ROOT / f'assets/preview/{q}.png', (hh * .7, hh * .7, -hh * 1.75), (0, hh * .48, 0), lens=46, size=(900, 900), bg=bg)
        if back:
            for ob_ in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA') or o.name.startswith('g')]: bpy.data.objects.remove(ob_)
            render(ROOT / f'assets/preview/{q}_back.png', (-hh * 1.1, hh * .6, hh * 1.5), (0, hh * .48, 0), lens=46, size=(900, 900), bg=bg)
