"""What everything in the Midnight Arcade is made of: coloured plastic, chrome, screens, neon tubes, pixels. Use after `from kit import *`."""
from kit import *
def _t(lo, hi, k=.42, z=.13): lo, hi = rgb(lo), rgb(hi); return lambda p, n: mix(lo, hi, .5 + k * n[1] - z * n[2])
# neon turns pale at night, so all of these are darker and fuller than they should look
NPINK, NCYAN, NLIME, NGOLD, NVIO, NRED = '#f0147a', '#0a9ee8', '#4ad01c', '#f59a08', '#7a30ff', '#f02a2a'
NEONS = (NPINK, NCYAN, NLIME, NGOLD, NVIO)
CASE = _t('#1e1a42', '#5a50a0'); CASED = _t('#120f28', '#3a3468'); PINKC = _t('#b81e6a', '#ff8ac0'); CYANC = _t('#0e6a94', '#6ad4f8'); LIMEC = _t('#3a8a1c', '#b0f078'); GOLDC = _t('#a8640c', '#ffd860'); VIOC = _t('#4a22a8', '#b08cff'); REDC_ = _t('#a81c30', '#ff7a78'); WHITEC = _t('#a8a8cc', '#fafaff'); CHROME = _t('#5a6284', '#eef2ff'); RUBBER = _t('#16141f', '#4a4660'); SCREEN = _t('#0a0c1e', '#1c2248'); SKINW = _t('#c8c4e0', '#ffffff'); WALLN = _t('#2a2452', '#6a5ea8'); WALLB = _t('#1c2a58', '#5470b8'); WALLP = _t('#4a1e54', '#a45aa4')
V3 = (0, 0, 1)
HEART = [' ## ## ', '#######', '#######', ' ##### ', '  ###  ', '   #   ']; SMILE = ['#  #', '#  #', '    ', '#  #', ' ## ']; STAR_ = ['   #   ', '  ###  ', '#######', ' ##### ', ' ## ## ', '#     #']; CROWN = ['#  #  #', '## # ##', '#######', '#######']; BOLT_ = ['  ##', ' ## ', '####', ' ## ', '##  ']; NOTE = ['  ###', '  # #', '  # #', '### #', '#####', '  ## ']; CAT = ['#   #', '## ##', '#####', '# # #', '#####', ' ### ']; COIN_ = [' ### ', '## ##', '## ##', '## ##', ' ### ']; ARROW = ['  #  ', ' ### ', '#####', '  #  ', '  #  ']; BOT = ['   #   ', ' ##### ', '#######', '# ### #', '#######', ' #   # ', ' ##### ']
def pix(rows, s, color, m=None, at=(0, 0, 0), d=None, colors=None, gap=.04):
    """Pixel art as boxes, one per run of equal characters; `at` is its middle, its face looks along m's -z."""
    m, at, d = m or Matrix.Identity(3), Vector(at), d or s * .5; H, W_ = len(rows), max(map(len, rows)); out = []
    for y, r in enumerate(rows):
        x = 0
        while x < len(r):
            if r[x] == ' ': x += 1; continue
            e = x
            while e < len(r) and r[e] == r[x]: e += 1
            out.append(box(tuple(at + m @ Vector((((x + e) / 2 - W_ / 2) * -s, (H / 2 - y - .5) * s, 0))), ((e - x) * s - gap * s, s - gap * s, d), (colors or {}).get(r[x], color), m)); x = e
    return out
def voxels(cells, s, color, at=(0, 0, 0), size=.94, seed=1, shade=.07):
    """Little cubes, each a touch lighter or darker than its neighbour. cells = [(x, y, z)...] or [(x, y, z, colour)...]."""
    q = random.Random(seed); at = Vector(at); out = []
    for c in cells: k = q.uniform(-shade, shade); f = c[3] if len(c) > 3 else color; f = f if callable(f) else (lambda p, n, f=f: rgb(f)); out.append(box(tuple(at + Vector(c[:3]) * s), (s * size,) * 3, lambda p, n, f=f, k=k: tuple(max(0, min(1, v + k)) for v in f(p, n))))
    return out
def block(x0, x1, y0, y1, z0, z1, color=None, hollow=True): return [(x, y, z) + ((color,) if color else ()) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) for z in range(z0, z1 + 1) if not hollow or x in (x0, x1) or y in (y0, y1) or z in (z0, z1)]
def button(at, r, color, m=None, base=RUBBER): m = m or Matrix.Identity(3); return [lathe([(r * 1.25, 0), (r * 1.2, r * .3), (r, r * .34)], base, 12, tuple(at), m, 30), lathe([(r, r * .2), (r * .96, r * .6), (r * .7, r * .78), (.02, r * .84)], color, 12, tuple(at), m, 60)]
def stick(at, k, ball_=REDC_, m=None): at, m = Vector(at), m or Matrix.Identity(3); return [lathe([(k * .8, 0), (k * .7, k * .24), (k * .3, k * .5)], RUBBER, 12, tuple(at), m, 40), tube([at + m @ Vector((0, k * .3, 0)), at + m @ Vector((0, k * 1.7, 0))], [k * .16, k * .14], CHROME, 6, 1, 1, V3), ball(tuple(at + m @ Vector((0, k * 2.1, 0))), k * .56, ball_, sub=2, hard=80)]
def plush(at, r, color, m=None, ears='bear', face=True):
    """A stuffed toy that is only a head: cheap and in every colour."""
    at, m = Vector(at), m or Matrix.Identity(3); P = lambda x, y, z: tuple(at + m @ Vector((x * r, y * r, z * r))); out = [ball(tuple(at), (r, r * .92, r * .9), color, m, 2 if r > .7 else 1, 80)]
    out += {'bear': [ball(P(q * .7, .74, 0), r * .34, color, sub=1, hard=80) for q in (1, -1)], 'cat': [lathe([(r * .36, 0), (.02, r * .72)], color, 5, P(q * .56, .62, 0), m @ rot(0, 0, -q * 22), 30) for q in (1, -1)], 'bunny': [ball(P(q * .4, 1.3, 0), (r * .22, r * .66, r * .2), color, m @ rot(0, 0, -q * 10), 1, 80) for q in (1, -1)]}[ears]
    return out + ([ball(P(q * .36, .12, -.84), r * .13, '#14121f', sub=1) for q in (1, -1)] + [ball(P(0, -.12, -.9), (r * .2, r * .14, r * .12), '#fff4f8', m, 1)] if face else [])
def frame_(c, s, r, color, m=None):
    """The twelve edges of a box."""
    c, m = Vector(c), m or Matrix.Identity(3); hx, hy, hz = (v / 2 for v in s); e = []
    for a in (1, -1):
        for b in (1, -1): e += [((-hx, a * hy, b * hz), (hx, a * hy, b * hz)), ((a * hx, -hy, b * hz), (a * hx, hy, b * hz)), ((a * hx, b * hy, -hz), (a * hx, b * hy, hz))]
    return [box(tuple(c + m @ ((Vector(p) + Vector(q)) / 2)), tuple(max(abs(q[i] - p[i]) + 2 * r, 2 * r) for i in range(3)), color, m) for p, q in e]
