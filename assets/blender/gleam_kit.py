"""What everything in Gleamdeep is made of: cave rock, cut gems, glowing crystals, timber, iron, gold. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.4, z=.12): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .52 + k * n[1] - z * n[2])
def grain(lo, hi, f=1.1): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + .34 * n[1] - .12 * n[2] + .09 * math.sin(p[1] * f + p[0] * .7 * f + 1.3 * math.sin(p[2] * f)))
def cut(lo, hi, k=.3): # every facet another light
    lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] + .26 * math.sin(n[0] * 7.3 + n[2] * 5.1 + n[1] * 3.7))
AMET, RUBY, EMER, SAPH, TOPA, ROSEG = cut('#4414a0', '#dc9cff'), cut('#8c0c3c', '#ff86ac'), cut('#06664a', '#84f8c0'), cut('#1038a4', '#80ccff'), cut('#b05806', '#ffe684'), cut('#b03a80', '#ffc4e4')
GEMS = (AMET, RUBY, TOPA, EMER, SAPH, ROSEG)
CAVE = _t('#1a1630', '#645a90'); CAVEL = _t('#2e2848', '#8c80b8'); CAVED = _t('#0e0b1c', '#3a3258'); GOLDG = lambda p, n: mix(rgb('#96500c'), rgb('#ffe27a'), .5 + .42 * n[1] + .16 * n[0] - .16 * n[2]); TIMB = grain('#46281a', '#bc8450'); IRONG = _t('#1c1a2a', '#706c8c'); RUSTG = _t('#6a2c18', '#d07a48'); SKING = _t('#c07a78', '#ffd8c8'); FURG = _t('#2e2440', '#8c7aa8'); CREAMG = _t('#b8a498', '#fff6e4'); INKG = '#120c20'
# neon turns pale in the dark: these are much deeper than they should look
GA, GR, GE, GS, GT = '#8a28f0', '#f01864', '#10c868', '#1078f0', '#f08408'
GLOWS = (GA, GR, GT, GE, GS)
LAMPG = '#f09018'
V3 = (0, 0, 1)
def turn_to(d, up=(0, 0, 1)):
    d = Vector(d).normalized(); s = d.cross(Vector(up))
    if s.length < 1e-3: s = d.cross(Vector((1, 0, 0)))
    s.normalize(); return Matrix((s, d, s.cross(d))).transposed()
def prism(p0, p1, r, color, seg=6, tip=.24):
    """A crystal from p0 to its point at p1."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; return lathe([(r * .8, 0), (r, L * .3), (r * .92, L * (1 - tip)), (.01, L)], color, seg, tuple(p0), turn_to(d), 10)
def cluster(at, k, n, cols, seed=1, spread=.75, lean=(0, 0, 0), glow=0, seg=5):
    """n crystals fanning out from one place; every glow-th one shines. Returns [(shape, material)...]."""
    q = random.Random(seed); at = Vector(at); out = []
    for i in range(n):
        a = i * 2.4 + seed; s = spread * math.sqrt((i + .3) / n); d = (Vector((math.cos(a) * s, 1, math.sin(a) * s)) + Vector(lean)).normalized(); L = k * (1 - .5 * s / max(spread, .01) * q.uniform(.7, 1.2)); g = glow and i % glow == glow - 1; out.append((prism(at + Vector((math.cos(a), 0, math.sin(a))) * k * .1 * s, at + d * L, k * q.uniform(.1, .16), GLOWS[(i + seed) % 5 if len(cols) > 3 else seed % 5] if g else cols[i % len(cols)], seg), 'g' if g else 'm'))
    return out
def brilliant(at, r, color, m=None, seg=8, flat=1.0):
    """A cut stone, its table towards m's +y."""
    return lathe([(.02, -r * .9 * flat), (r, r * .12 * flat), (r * .98, r * .2 * flat), (r * .56, r * .5 * flat), (.02, r * .5 * flat)], color, seg, at, m, 8)
def lantern(at, k, color=LAMPG):
    """A miner's lamp hanging from its ring at `at`."""
    at = Vector(at); P = lambda y: tuple(at - Vector((0, y * k, 0))); return [(ring(.3 * k, .07 * k, IRONG, P(.2), rot(90, 0, 0), 9, 3), 'm'), (lathe([(.02, 0), (.56 * k, -.34 * k), (.62 * k, -.46 * k), (.02, -.46 * k)], IRONG, 8, P(.42), None, 30), 'm'), (lathe([(.4 * k, 0), (.44 * k, -.5 * k), (.4 * k, -1.0 * k)], color, 8, P(.86), None, 40), 'g'), (lathe([(.02, 0), (.6 * k, 0), (.62 * k, -.24 * k), (.02, -.24 * k)], IRONG, 8, P(1.84), None, 30), 'm')] + [(tube([tuple(at + Vector((math.cos(a) * .5 * k, -.84 * k, math.sin(a) * .5 * k))), tuple(at + Vector((math.cos(a) * .5 * k, -1.9 * k, math.sin(a) * .5 * k)))], [.05 * k, .05 * k], IRONG, 3, 1, 1, V3), 'm') for a in [i / 4 * math.tau + .4 for i in range(4)]]
def coin(at, r, m=None, seg=12): return lathe([(.02, -.12 * r), (r * .94, -.12 * r), (r, 0), (r * .94, .12 * r), (r * .7, .06 * r), (.02, .06 * r)], GOLDG, seg, at, m, 30)
def helmet(at, r, m=None, color=None, lamp=True):
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x, y, z)) * r); out = [(lathe([(1.22 * r, 0), (1.24 * r, .08 * r), (1.0 * r, .12 * r), (.92 * r, .5 * r), (.6 * r, .84 * r), (.02, .94 * r)], color or TOPA, 14, tuple(at), m, 50), 'm'), (tube([P(0, .12, 1.0), P(0, .9, .5), P(0, 1.02, 0), P(0, .9, -.5), P(0, .2, -1.0)], [.1 * r] * 5, color or TOPA, 5, 9, .8, tuple(m @ Vector((1, 0, 0)))), 'm')]
    return out + ([(lathe([(.3 * r, 0), (.34 * r, .3 * r), (.02, .3 * r)], IRONG, 9, P(0, .46, -.82), m @ rot(-80, 0, 0), 30), 'm'), (lathe([(.28 * r, .3 * r), (.02, .36 * r)], '#f8c850', 9, P(0, .46, -.82), m @ rot(-80, 0, 0), 40), 'g')] if lamp else [])
def put(a, sg, things): [a.add(sg, s, mt) for s, mt in things]
