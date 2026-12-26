"""Drizzletop's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_canopy1.py [-- look back Tarsier]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from canopy_kit import *
from canopy_kit import _t
from world_kit import tree_of, Look, paint
out = {}
def eye(a, sg, c, r, look=(0, 0), white='#fffaf0', iris=INKC, lid=None, m=None, pupil=.56, up=0):
    """A round eye looking along m's -z. up = how far the lid is pulled back."""
    c = Vector(c); m = m or Matrix.Identity(3); a.add(sg, ball(tuple(c), (r, r, r * .62), white, m, 2)); f = Vector((look[0] * r * .3, look[1] * r * .3, 0)); a.add(sg, ball(tuple(c + m @ (f + Vector((0, 0, -.5 * r)))), (r * pupil, r * pupil, r * .2), iris, m, 2)); a.add(sg, ball(tuple(c + m @ (f + Vector((.24 * r, .28 * r, -.7 * r)))), r * .17, '#ffffff', sub=1), 'g')
    if lid: a.add(sg, ball(tuple(c + m @ Vector((0, (.34 + up) * r, .02 * r))), (r * 1.12, r * .84, r * .66), lid, m, 2))

# ------------------------------------------------------------------ Sleepless Tarsier: noon. It should have been asleep for six hours. The mask is
b = Asset('Tarsier').seg('body', (0, 2.0, .4)).seg('head', (0, 4.5, 0), 'body').seg('mask', (0, 7.4, -1.3), 'head').seg2('ear', (1.7, 7.3, .1), 'head').seg2('pupil', (1.06, 5.95, -1.9), 'head').seg2('hop', (1.2, 1.9, .7), 'body').seg('hands', (0, 3.5, -1.2), 'body').seg('tailA', (0, 1.7, 1.6), 'body').seg('tailB', (0, 2.6, 5.4), 'tailA').seg('drops', (0, 9.4, 0))
FUR, FACE, PADS = _t('#6c5670', '#c8b0bc'), _t('#c4a898', '#fff0de'), _t('#c06a78', '#ffb8b8')
b.add('body', blob([ball((0, 2.7, .4), (1.45, 1.75, 1.4), FUR), ball((0, 2.6, -.3), (1.1, 1.4, 1.0), FACE)], .15, 420, 3))
b.add('head', blob([ball((0, 5.95, -.2), (2.4, 1.95, 1.75), FUR), ball((0, 5.35, -1.1), (1.5, 1.05, 1.1), FACE), ball((0, 5.1, -1.75), (.62, .46, .5), FACE)], .15, 700, 3)); b.add('head', ball((0, 5.22, -2.26), (.24, .18, .15), PADS, None, 1)); b.add('head', tube([(-.5, 4.72, -1.98), (-.24, 4.82, -2.12), (0, 4.7, -2.16), (.24, 4.82, -2.12), (.5, 4.72, -1.98)], [.05, .07, .07, .07, .05], INKC, 4, 8))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 20, 0); c = Vector((q * 1.08, 6.0, -1.5)); b.add('head', ball(tuple(c + m @ Vector((0, 0, .16))), (1.3, 1.26, .62), _t('#4a3850', '#86708c'), m, 2)); b.add('head', ball(tuple(c), (1.13, 1.13, .72), lambda p, n, c=c: mix(rgb('#ff8c10'), rgb('#ffe03c'), smooth(-1, .9, p[1] - c.y)), m, 3)); b.add('head', ball(tuple(c + m @ Vector((0, -1.22, .02))), (.86, .24, .5), _t('#a86a90', '#e0a4c0'), m, 1))
    b.add('pupil' + sg, ball(tuple(c + m @ Vector((-q * .1, 0, -.62))), (.36, .36, .19), INKC, m, 2)); b.add('pupil' + sg, ball(tuple(c + m @ Vector((-q * .1 + .22, .26, -.72))), .13, '#ffffff', sub=1), 'g')
    b.add('ear' + sg, ball((q * 2.25, 7.75, .1), (.92, 1.1, .34), FUR, rot(0, -q * 24, -q * 38), 2)); b.add('ear' + sg, ball((q * 2.27, 7.74, -.14), (.62, .78, .22), PADS, rot(0, -q * 24, -q * 38), 2))
    mm = rot(-38, -q * 14, q * 4); c2 = Vector((q * .86, 7.62, -1.42)); b.add('mask', ball(tuple(c2), (1.0, .74, .26), _t('#7a2494', '#e47cf0'), mm, 2)); b.add('mask', ball(tuple(c2 + mm @ Vector((0, 0, .06))), (1.13, .87, .2), _t('#e8b8e8', '#fff0ff'), mm, 2)); b.add('mask', tube([tuple(c2 + mm @ Vector((x, y, -.28))) for x, y in ((-.55, .1), (-.3, -.14), (0, -.22), (.3, -.14), (.55, .1))], [.06, .075, .08, .075, .06], '#fff4dc', 4, 6)); [b.add('mask', tube([tuple(c2 + mm @ Vector((x, y, -.27))), tuple(c2 + mm @ Vector((x * 1.3, y - .22, -.2)))], [.05, .03], '#fff4dc', 3, 1)) for x, y in ((-.36, -.1), (0, -.22), (.36, -.1))]
    b.add('mask', tube([(q * 1.5, 7.6, -1.1), (q * 2.25, 6.9, .0), (q * 1.6, 6.8, 1.3), (0, 6.9, 1.62)], [.12, .15, .15, .15], _t('#7a2494', '#e47cf0'), 4, 7, .6))
    b.add('hop' + sg, ball((q * 1.3, 1.75, .5), (.68, .95, 1.15), FUR, None, 2)); b.add('hop' + sg, tube([(q * 1.45, 1.2, 1.3), (q * 1.5, .42, 1.3), (q * 1.52, .3, .2), (q * 1.56, .26, -1.2)], [.36, .32, .3, .34], FACE, 7, 7, .8, V3)); [b.add('hop' + sg, tube([(q * 1.56, .26, -1.1), (q * 1.56 + dx, .3, -1.7), (q * 1.56 + dx * 1.5, .2, -2.15)], [.15, .13, .16], PADS, 5, 3)) for dx in (-.42, 0, .42)]
    b.add('hands', tube([(q * 1.15, 3.9, -.7), (q * 1.1, 3.3, -1.5), (q * .42, 3.4, -1.86)], [.36, .3, .26], FUR, 6, 5)); [b.add('hands', tube([(q * .42, 3.4 + dy, -1.84), (q * .1, 3.42 + dy, -2.0)], [.13, .12], PADS, 4, 1)) for dy in (-.24, 0, .24)]
def cloak(a, sg, rows, a0, a1, seg, kind, zig=0, zc=0.0):
    """A leaf worn as a blanket: rows of (height, radius x, radius z), open between a1 and a0 (0 = front)."""
    G = []
    for r, (y, rx, rz) in enumerate(rows): G.append([Vector((math.sin(t) * rx, y - (zig if r == len(rows) - 1 and i % 2 else 0), zc - math.cos(t) * rz)) for i in range(seg + 1) for t in (math.radians(a0 + (a1 - a0) * i / seg),)])
    A_, B_, C_ = [], [], []; mid = Vector((0, 0, zc))
    for i in range(seg):
        for x, y in zip(G, G[1:]):
            f = [x[i], x[i + 1], y[i + 1], y[i]]; n = (f[1] - f[0]).cross(f[2] - f[0]); o = (f[0] + f[2]) / 2 - mid; o.y = 0; f = f if n.dot(o) > 0 else f[::-1]; e = o.normalized() * .06; (A_ if i % 2 else B_).append([p + e for p in f]); C_.append([p - e for p in f][::-1])
    adds(a, sg, [sheet(A_, kind[0]), sheet(B_, kind[1]), sheet(C_, kind[2])]); a.add(sg, tube([p + Vector((0, 0, 0)) for p in G[0]], [.13] * len(G[0]), kind[3], 4, seg * 2))
cloak(b, 'body', ((4.75, 1.1, 1.0), (4.1, 1.75, 1.5), (3.0, 2.05, 1.85), (1.9, 2.3, 2.15)), 14, 346, 16, DEEP, .3, .3)
b.add('tailA', tube([(0, 1.8, 1.6), (0, 1.2, 2.8), (0, 1.3, 4.2), (0, 2.6, 5.4)], [.3, .22, .18, .17], FUR, 6, 8, 1, (1, 0, 0))); b.add('tailB', tube([(0, 2.6, 5.4), (0, 4.4, 5.9), (0, 6.0, 5.4)], [.17, .15, .15], FUR, 6, 5, 1, (1, 0, 0))); [b.add('tailB', tube([(0, 5.7, 5.5), (x * .7, 6.7 + .2 * k, 5.2 + z * .8), (x, 7.6 + .35 * k, 5.1 + z), (x * .8, 8.1 + .6 * k, 5.6 + z * 1.3)], [.2, .4, .34, .03], (_t('#4a3850', '#a08aa4'), FUR)[k % 2], 6, 5)) for k, (x, z) in enumerate(((0, -.5), (.5, 0), (-.5, .1), (.15, .6), (0, .1)))]
for i in range(3): a = i / 3 * math.tau; b.add('drops', drop((math.cos(a) * 1.9, 9.7 + .3 * i, math.sin(a) * 1.9), .3, DROPC, 6), 'g')
out['Tarsier'] = b

# ------------------------------------------------------------------ Toucan't: mostly beak. Flying was never really a question
b = Asset('Toucant').seg('body', (0, .5, -1.4)).seg('head', (0, 7.6, .6), 'body').seg('jaw', (0, 7.7, -1.0), 'head').seg2('wing', (2.3, 6.4, 1.2), 'body').seg('tail', (0, 3.4, 3.6), 'body').seg('crest', (0, 10.2, .2), 'head').seg2('leg', (1.2, 2.6, .9)).seg2('lid', (1.62, 9.0, -.5), 'head')
INKF, BIB, SKYB = _t('#120e24', '#4c4478'), _t('#e0a020', '#fff28a'), _t('#1c74c8', '#7adcff')
b.add('body', blob([ball((0, 5.1, 1.5), (2.6, 3.0, 2.7), INKF), ball((0, 3.6, 2.6), (1.8, 1.7, 1.9), INKF), ball((0, 6.2, -.2), (1.7, 1.9, 1.5), BIB)], .24, 620, 3)); b.add('body', tube([(-1.75, 5.3, -.5), (-1.0, 4.5, -1.1), (0, 4.2, -1.3), (1.0, 4.5, -1.1), (1.75, 5.3, -.5)], [.14, .3, .34, .3, .14], _t('#b01c2c', '#ff6a5c'), 5, 8))
b.add('head', blob([ball((0, 8.7, .2), (2.05, 1.95, 1.95), INKF), ball((0, 7.7, -.5), (1.5, 1.2, 1.2), BIB)], .2, 560, 3))
BZ = [(0, '#fff06a'), (.16, '#ffc81e'), (.5, '#ff8a14'), (.74, '#f0342c'), (.86, '#c01c3c'), (.9, '#1c1430'), (1, '#0e0a1c')]
def beak_c(low=False):
    def f(p, n):
        u = max(0, min(1, (-1.0 - p[2]) / 11.8)); c = rgb(BZ[-1][1])
        for (a_, x), (b_, y) in zip(BZ, BZ[1:]):
            if a_ <= u <= b_: c = mix(rgb(x), rgb(y), (u - a_) / max(b_ - a_, 1e-6)); break
        if not low: c = mix(c, rgb('#8ae04a'), .8 * smooth(.35, .95, n[1]) * (1 - smooth(.5, .78, u)))
        else: c = mix(c, rgb('#28b8d8'), .75 * (1 - smooth(.4, .74, u)))
        return mix(tuple(x * .62 for x in c), c, .62 + .4 * n[1] - .1 * n[2])
    return f
b.add('head', tube([(0, 9.0, -1.0), (0, 10.1, -4.0), (0, 10.1, -7.4), (0, 8.8, -10.6), (0, 6.3, -12.8)], [1.3, 1.52, 1.44, 1.04, .1], beak_c(), 12, 13, 1.24, UP, 60)); b.add('jaw', tube([(0, 7.6, -1.0), (0, 7.6, -4.0), (0, 7.5, -7.4), (0, 6.8, -10.0), (0, 5.7, -11.8)], [1.05, 1.14, 1.0, .68, .06], beak_c(True), 10, 11, .8, UP, 60)); b.add('head', lathe([(1.5, 0), (1.62, .3), (1.5, .6), (1.2, .6)], INKC, 14, (0, 8.5, -.8), rot(-90, 0, 0) @ Matrix.Diagonal((1, 1, 1.22)), 35))
for q, sg in ((1, 'R'), (-1, 'L')):
    [b.add('head', lathe([(.2, 0), (.01, .42)], '#fff4d8', 4, (q * (1.26 - .03 * i), 8.62 - .012 * i * i, -2.5 - i * 1.05), rot(180, 0, 0), 20)) for i in range(6)]
    m = rot(0, -q * 46, 0); c = Vector((q * 1.6, 9.1, -.75)); b.add('head', ball(tuple(c + m @ Vector((0, 0, .12))), (.98, .98, .44), SKYB, m, 2)); eye(b, 'head', c, .66, (-q * .9, -.5), m=m, pupil=.5); b.add('lid' + sg, ball(tuple(c + m @ Vector((0, .5, -.06))), (.78, .42, .52), SKYB, m, 1))
    [b.add('wing' + sg, tube([(q * 2.2, 6.6 - .5 * i, 1.0 + .3 * i), (q * (2.95 - .1 * i), 5.3 - .5 * i, 1.7 + .35 * i), (q * (2.9 - .16 * i), 4.0 - .5 * i, 2.6 + .4 * i)], [.42, .6, .05], (INKF, _t('#221a48', '#6a60a8'), INKF)[i], 6, 4, .4, (1, 0, 0))) for i in range(3)]
    b.add('leg' + sg, tube([(q * 1.1, 3.0, 1.0), (q * 1.25, 1.6, .8), (q * 1.25, .5, .5)], [.8, .34, .3], lambda p, n: SKYB(p, n) if p[1] < 2.1 else INKF(p, n), 7, 5, 1, V3)); [b.add('leg' + sg, tube([(q * 1.25, .46, .5), (q * 1.25 + dx * .7, .4, .5 + dz * .6), (q * 1.25 + dx, .16, .5 + dz)], [.3, .26, .14], SKYB, 5, 4)) for dx, dz in ((-.42, -2.1), (.6, -2.0), (-.3, 1.1), (.5, 1.1))]
TB = tree_of(b.segs['head']['mats']['m'][1]); LB = Look((0, 9.4, -9.6), 14, 48)
for sz, co, lf in ((1.0, _t('#d08a70', '#ffd8bc'), .1), (.42, _t('#f0c8b0', '#fff4e8'), .17)): b.add('head', paint([(math.cos(a) * x + math.sin(a) * y, math.sin(a) * -x + math.cos(a) * y) for a in (math.radians(24),) for x, y in ((-1.5 * sz, -.46), (1.5 * sz, -.46), (1.72 * sz, 0), (1.5 * sz, .46), (-1.5 * sz, .46), (-1.72 * sz, 0))], LB, TB, co, lf, .8))
for x in (-.55, 0, .55): b.add('tail', tube([(x * .6, 3.6, 3.4), (x * 1.6, 2.6, 5.0), (x * 2.2, 2.3, 6.6)], [.5, .62, .1], INKF, 6, 4, .35, UP)); b.add('tail', tube([(x * 1.9, 2.62, 5.8), (x * 2.2, 2.36, 6.7)], [.42, .08], _t('#b01c2c', '#ff6a5c'), 5, 2, .4, UP))
[b.add('crest', tube([(x, 10.2, .2), (x * 1.6, 11.3, .6 + .2 * abs(x)), (x * 2.2, 11.9 - abs(x) * .5, 1.6)], [.24, .26, .03], INKF, 5, 4, .6)) for x in (-.4, 0, .4)]
out['Toucant'] = b

# ------------------------------------------------------------------ Seedcopter: a tamarin who found out what those seeds are for
b = Asset('Seedcopter').seg('body', (0, 11.4, 0)).seg('rotor', (0, 13.0, 0), 'body').seg('monkey', (0, 11.4, 0), 'body').seg('head', (0, 8.6, 0), 'monkey').seg('mane', (0, 9.0, .2), 'head').seg2('leg', (.75, 4.7, .1), 'monkey').seg2('shin', (1.3, 3.3, -1.5), 'leg').seg('tailA', (0, 4.4, .9), 'monkey').seg('tailB', (0, 2.0, 3.4), 'tailA').seg('scarfA', (0, 7.4, 1.0), 'monkey').seg('leafs', (0, 7, 0))
FLAME, SKINT, SEEDC = _t('#b83c08', '#ffa632'), _t('#4a3040', '#a07488'), _t('#7a2a24', '#e07a4c')
ROT = (_t('#c01c4c', '#ff7a8c'), _t('#a81448', '#f45a7c'), _t('#ff6a80', '#ffb4a8'), _t('#ffc48a', '#fff0c8'))
for i in range(3):
    a = i / 3 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); s = Vector((-d.z, 0, d.x)); adds(b, 'rotor', leaf([tuple(d * r + Vector((0, y, 0)) + s * z) for r, y, z in ((.9, 13.5, 0), (3.6, 14.5, .3), (6.6, 14.9, .5), (9.4, 14.5, .3))], 1.75, ROT, [.4, .62, .84, .98, 1, .86, .3], 8, -.1, tuple(Vector((0, 1, 0)) + s * .42), sweep=.12, rib=.09, th=.07))
b.add('rotor', lathe([(.02, 14.6), (.5, 14.3), (1.15, 13.6), (1.3, 12.9), (1.0, 12.2), (.4, 11.8), (.02, 11.8)], SEEDC, 9, wob=lambda a_, h: 1 + .07 * math.cos(a_ * 9), hard=24)); b.add('body', tube([(0, 12.0, 0), (0, 11.4, 0)], [.3, .26], BARKC, 6, 1, 1, V3)); b.add('body', tube([(-1.9, 11.5, .1), (0, 11.35, 0), (1.9, 11.55, -.1)], [.2, .24, .2], BARKC, 6, 5))
b.add('monkey', blob([ball((0, 6.9, .1), (1.15, 1.5, 1.0), FLAME), ball((0, 5.2, .2), (1.1, 1.2, 1.0), FLAME), ball((0, 6.0, -.4), (.8, 1.4, .7), _t('#e08a30', '#ffe09a'))], .15, 420, 3))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('monkey', tube([(q * .85, 7.6, 0), (q * 2.0, 8.9, .1), (q * 1.75, 10.4, 0), (q * 1.35, 11.4, 0)], [.5, .42, .34, .3], FLAME, 7, 7, 1, V3)); b.add('monkey', ball((q * 1.35, 11.5, 0), (.42, .4, .42), SKINT, None, 1)); [b.add('monkey', tube([(q * 1.35 + dx, 11.75, .3), (q * 1.35 + dx, 11.9, -.1), (q * 1.35 + dx, 11.5, -.38)], [.12, .12, .1], SKINT, 4, 3, 1, (1, 0, 0))) for dx in (-.24, 0, .24)]
    b.add('leg' + sg, tube([(q * .7, 5.0, .1), (q * 1.2, 4.3, -.8), (q * 1.3, 3.3, -1.5)], [.62, .5, .38], FLAME, 7, 5)); b.add('shin' + sg, tube([(q * 1.3, 3.55, -1.4), (q * 1.4, 2.4, -.95), (q * 1.4, 1.4, -.8)], [.42, .33, .25], FLAME, 6, 4, 1, V3)); b.add('shin' + sg, ball((q * 1.42, 1.2, -1.15), (.34, .26, .72), SKINT, None, 1)); [b.add('shin' + sg, tube([(q * 1.42 + dx, 1.2, -1.6), (q * 1.42 + dx * 1.7, 1.0, -2.1)], [.12, .1], SKINT, 4, 1)) for dx in (-.22, 0, .22)]
b.add('head', blob([ball((0, 9.0, -.1), (1.45, 1.4, 1.3), FLAME), ball((0, 8.75, -1.0), (.95, .9, .7), SKINT), ball((0, 8.35, -1.55), (.6, .46, .5), SKINT)], .12, 560, 2)); b.add('head', ball((0, 8.6, -2.02), (.2, .14, .1), INKC, sub=1)); b.add('head', tube([(-.42, 8.2, -1.86), (0, 8.02, -2.04), (.42, 8.2, -1.86)], [.05, .1, .05], '#fff0d8', 4, 5))
for q in (1, -1): # goggles from a nutshell
    m = rot(4, -q * 16, 0); c = Vector((q * .58, 9.2, -1.5)); b.add('head', lathe([(.62, .3), (.64, 0), (.52, -.1), (.46, .06)], _t('#6a3a1c', '#d8965a'), 11, tuple(c), m @ rot(90, 0, 0), 35)); eye(b, 'head', c + m @ Vector((0, 0, .1)), .48, (-q * .2, .1), '#f4fcff', INKC, None, m, .54)
b.add('head', tube([(-.2, 9.24, -1.72), (.2, 9.24, -1.72)], [.12, .12], _t('#6a3a1c', '#d8965a'), 5, 1)); b.add('head', ring(1.44, .15, _t('#1c6a3a', '#7cd85c'), (0, 9.3, -.12), rot(6, 0, 0), 16, 4))
for i in range(20): # the mane
    a = i / 20 * math.tau; L = 1.35 if i % 2 else 1.05; d = Vector((math.sin(a), math.cos(a), 0)); lo_ = 1.25 if d.y < -.3 else 1; p = Vector((0, 8.9, .1)) + d * 1.15; b.add('mane', tube([tuple(p), tuple(p + d * L * .55 * lo_ + Vector((0, 0, .1))), tuple(p + d * L * lo_ + Vector((0, -.1, .7)))], [.42, .4, .03], (FLAME, _t('#d05c0c', '#ffc850'))[i % 2], 5, 3, .7, V3))
b.add('monkey', ring(.95, .34, _t('#1c6a3a', '#7cd85c'), (0, 7.55, -.05), rot(-6, 0, 0), 12, 5)); adds(b, 'scarfA', leaf([(.2, 7.5, .9), (.7, 7.6, 2.6), (.5, 7.1, 4.6)], .6, LIME, LANCE, 5, .2, (.3, 1, 0))); adds(b, 'scarfA', leaf([(-.2, 7.4, .9), (-.7, 6.9, 2.3), (-.8, 6.0, 3.8)], .55, DEEP, LANCE, 5, .2, (-.3, 1, 0)))
b.add('tailA', tube([(0, 4.7, .8), (0, 3.2, 1.9), (0, 2.0, 3.4)], [.32, .27, .25], FLAME, 6, 5, 1, (1, 0, 0))); b.add('tailB', tube([(0, 2.0, 3.4), (0, 1.2, 5.0), (0, 1.9, 6.6), (0, 3.4, 6.6), (0, 3.7, 5.3), (0, 2.8, 4.9)], [.25, .24, .23, .22, .2, .12], FLAME, 6, 14, 1, (1, 0, 0)))
b.add('tailB', lathe([(.02, 1.0), (.62, .7), (.86, 0), (.6, -.7), (.02, -1.0)], _t('#c8780c', '#ffe25a'), 9, (0, 2.75, 5.8), rot(0, 0, 30), 50)); adds(b, 'tailB', leaf([(.0, 3.55, 5.8), (.5, 4.2, 5.9), (1.3, 4.3, 6.1)], .36, LIME, OVAL, 3, .1))
for i, (x, y, z) in enumerate(((5.5, 9, -3), (-6, 6.4, 2), (3.5, 4.2, 4.6))): adds(b, 'leafs', leaf([(x - .5, y, z), (x, y + .25, z + .2), (x + .5, y, z + .4)], .3, (LIME, PINKL, GOLDL)[i], OVAL, 3, .2, rib=0))
out['Seedcopter'] = b
if __name__ == '__main__': finish(out, dict(Tarsier=9.2, Toucant=12.5, Seedcopter=17), sys.argv, (.30, .44, .36))
