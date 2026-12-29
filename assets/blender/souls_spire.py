"""The souls of Nightspire. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_spire.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from spire_kit import *
from spire_kit import _t, _shape
PETE = _t('#b83858', '#ff9cac'); PET, PETL, PETD = _t('#4c0820', '#b8284c'), _t('#7c1434', '#e8506c'), _t('#28061a', '#6c1838')

# ---- the five creatures: a rose of black iron and silk. It only opens for somebody who isn't afraid of its thorns
s = Asset('SoulNightrose')
def bud(p, n, i): # petals laid round each other, one light edge each
    a = math.atan2(p[0], -p[2]); u = (a / math.tau * 5 + p[1] * .34) % 1; k = smooth(.0, .16, u) * (1 - smooth(.9, 1.0, u)); return mix(mix(rgb('#ff8c9c'), rgb('#a01c40'), k), rgb('#4c0820'), .55 * smooth(.5, .95, u) + .14 * (i % 3))
shatter(s, lathe([(.02, -2.6), (1.7, -2.3), (2.75, -1.0), (2.95, .5), (2.4, 2.1), (1.5, 3.2), (.9, 3.7), (.02, 3.2)], W, 16, (0, .3, 0), None, 40).bm, 18, 5, bud, '#ffc0cc', 1.0)
s.seg('core', (0, .2, 0)); s.add('core', ball((0, .2, 0), (1.7, 2.1, 1.7), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
for ring_, (n, r0, L, dr, col, a0) in enumerate(((6, 2.5, 3.3, .55, (PETL, PET), 0), (6, 2.2, 4.2, -.25, (PET, PETD), 30))): # the petals that have opened already
    for i in range(n):
        a = math.radians(a0 + i / n * 360); o = Vector((math.sin(a), 0, -math.cos(a))); sd = UP.cross(o); P = []
        for u in (0, .3, .6, .85, 1.0): c = Vector((0, -2.5 - .35 * ring_, 0)) + o * (r0 * .5 + L * u) + UP * (3.0 * u * dr + 2.4 * u * u * (dr + .3) - .7 * u ** 6); w = 1.75 * math.sin(math.pi * (.16 + .74 * u)) + .1; P.append([c - sd * w + UP * .34 * w, c - sd * w * .55, c - UP * .12, c + sd * w * .55, c + sd * w + UP * .34 * w])
        [s.add('d1', x) for x in cloth(P, *col, .1)]; s.add('d1', tube([P[1][0], P[2][0], P[3][0], P[4][2], P[3][4], P[2][4], P[1][4]], [.05, .13, .13, .05], PETE, 5, 14))
for ring_, (n, r0, r1, y1, col, a0) in enumerate(((5, 3.05, 1.5, 4.1, (PETL, PET), 20), (5, 3.35, 2.75, 2.9, (PET, PETD), 56))): # and those that are still thinking about it
    for i in range(n):
        a = math.radians(a0 + i / n * 360); P = []
        for u in (0, .3, .6, .85, 1.0): r = r0 * (.55 + .45 * math.sin(math.pi * min(1, u * 1.5) / 2)) * (1 - u) + (r1 + .5 * u ** 4) * u + .5 * math.sin(math.pi * u); y = -2.4 + (y1 + 2.4) * u; w = 44 * math.sin(math.pi * (.2 + .7 * u)) + 2; P.append([Vector((math.sin(a + math.radians(q)) * r, y - .012 * abs(q) * u, -math.cos(a + math.radians(q)) * r)) for q in (-w, -w / 2, 0, w / 2, w)])
        [s.add('d1', x) for x in cloth(P, *col, .1)]; s.add('d1', tube([P[1][0], P[2][0], P[3][0], P[4][2], P[3][4], P[2][4], P[1][4]], [.05, .13, .13, .05], PETE, 5, 14))
for q, (a0, y0) in enumerate(((0, -4.6), (180, -4.6))): # two briars wound round it
    P = [Vector((math.sin(a) * r, y, -math.cos(a) * r)) for a, r, y in [(math.radians(a0 + u * 430), .5 + 4.6 * math.sin(min(1, u * 1.5) * math.pi / 2), y0 + 6.2 * u ** 1.3) for u in [i / 12 * .86 for i in range(13)]]]; s.add('d1', tube(P, [.5, .42, .36, .06], WIRE, 6, 40, 1, (.1, 1, .1), 30)); L_ = Limb(P, [.5, .42, .36, .1], (.1, 1, .1))
    [s.add('d1', spike(L_.pos(u), out_at(L_, u, i * 2.2) + L_.frame(u)[0] * .4, 1.15, .26, SILVL, 5)) for i, u in enumerate([.12 + .078 * k for k in range(11)])]
s.add('d1', tube([(0, -3.0, 0), (.2, -4.6, .1), (-.2, -6.4, 0)], [.62, .5, .06], WIREL, 7, 6)); [s.add('d1', x) for a in (40, 160, 280) for x in cloth([[Vector((math.sin(math.radians(a)) * r + math.cos(math.radians(a)) * w, y, -math.cos(math.radians(a)) * r + math.sin(math.radians(a)) * w)) for w in (-k, 0, k)] for r, y, k in ((.3, -3.4, .3), (1.5, -3.9, .9), (2.7, -4.9, .7), (3.5, -6.2, .03))], NSTONEL, NSTONED, .1)]
for i, a in enumerate([(-1) ** k * 19 * ((k + 1) // 2) for k in range(9)]): b = math.radians(a); c = Vector((math.sin(b) * 5.0, -2.35 - .5 * abs(a) / 76, -math.cos(b) * 5.0)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .38, W, None, 2), 'g')
s.add('d1', tube([Vector((math.sin(math.radians(a)) * 4.9, -2.7 - .5 * abs(a) / 76, -math.cos(math.radians(a)) * 4.9)) for a in range(-84, 85, 14)], [.05, .17, .17, .05], SILV, 5, 24, 1, UP))
for i in range(7): a = i / 7 * math.tau; s.add('d2', bat((math.sin(a) * 7.4, 1.0 + 3.0 * math.sin(i * 2.4), -math.cos(a) * 7.4), rot(0, -math.degrees(a) + 60, 12 * math.sin(i * 3)), 2.6, WIREL, .55))

# ---- Evernight: the crown he took. Every window that lights up is a house that has its king back
t = Asset('SoulNightcrown')
def sky_(p, n, i): q = noise.noise(Vector(p) * .8 + Vector((3, 0, 0))); return mix(mix(rgb('#181c64'), rgb('#5434c4'), smooth(-.3, .4, q)), rgb('#b468ec'), smooth(.25, .6, q))
shatter(t, ball((0, 0, 0), 3.1, W, sub=3).bm, 18, 7, sky_, '#d8e0ff', 1.0); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 2.0, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); D = lambda *x, mt='m': [t.add('d1', y, mt) for y in x]
D(lathe([(2.9, 2.0), (3.35, 2.1), (3.35, 3.1), (3.05, 3.35), (2.6, 3.3), (2.5, 2.2)], NSTONEL, 18, (0, 0, 0), None, 22), ring(3.4, .2, SILV, (0, 2.15, 0), None, 20, 5), ring(3.4, .2, SILV, (0, 3.15, 0), None, 20, 5))
for i, a in enumerate((0, -34, 34, -68, 68, -104, 104, -142, 142)): # nine towers, their windows are the lights
    h = (6.6, 4.7, 4.7, 5.6, 5.6, 4.0, 4.0, 4.6, 4.6)[i]; r = .72 - .02 * i; d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); M = turn_to(UP + d * (.1 + .02 * i), d); b = d * 3.0 + UP * 3.2; tw = h * .36
    D(lathe([(r * 1.05, 0), (r, .2), (r * .96, tw), (r * 1.16, tw + .1), (r * 1.16, tw + .3), (.02, tw + .3)], NSTONEL, 8, tuple(b), M, 24), *needle(b + M @ (UP * (tw + .3)), h - tw, r, (MIDN, NSTONE)[i % 2], M, 6, 2, SILVL))
    fr = M if (M @ Vector((0, 0, -1))).dot(d) > 0 else M @ rot(0, 180, 0); c = b + M @ (UP * tw * .24) + fr @ Vector((0, 0, -r * .98)); g_ = glass(c, fr, r * .86, tw * .66, W, SILVL, .14, .14, 0, 'g', 3); nm = f'f{i + 1}'; t.seg(nm, tuple(c + UP * tw * .3)); [t.add(nm if m_ == 'g' else 'd1', x, m_) for x, m_ in g_]
for i, a in enumerate((-126, -72, -26, 26, 72, 126)): # the silver hand it is taken from
    d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); p0, p1, p2, p3 = d * 1.1 - UP * 5.0, d * 3.3 - UP * 4.0, d * 3.95 - UP * 1.9, d * 3.0 + UP * .5; D(tube([p0, p0.lerp(p1, .5) - UP * .15, p1], [.6, .46, .54], SILV, 7, 4), ball(tuple(p1), .62, SILVL, None, 1), tube([p1, p1.lerp(p2, .5) + d * .2, p2], [.52, .4, .48], SILV, 7, 4), ball(tuple(p2), .54, SILVL, None, 1), tube([p2, p2.lerp(p3, .5) + d * .25, p3], [.46, .34, .03], SILVL, 6, 5, 1, V3, 30))
D(blob([ball((0, -5.2, 0), (1.7, .8, 1.7), SILVD)], .3, 90, 2), lathe([(1.3, -5.4), (1.9, -5.7), (2.6, -7.0), (2.3, -7.1), (.02, -6.6)], VELV, 12, (0, 0, 0), None, 30), ring(1.75, .2, SILVL, (0, -5.6, 0), None, 16, 5))
F = []
for i in range(46): a = i * 2.39996; y = -2.6 + 5.0 * (i + .5) / 46; r = 5.6 + 1.3 * math.sin(i * 1.7); p = Vector((math.cos(a) * r, y, math.sin(a) * r)); n = Vector((p.x, 0, p.z)).normalized(); u = n.orthogonal().normalized(); v_ = n.cross(u); k = .11 + .13 * (i % 5 == 0); [F.append([p + (u * math.cos(q * s_) + v_ * math.sin(q * s_)) * k for q in [j / 5 * math.tau for j in range(5)]]) for s_ in (1, -1)]
t.add('d2', _shape(F, W), 'g')
for a, k in ((s, .82), (t, .8)): resize(a, list(a.segs), k, (0, 0, 0), (0, .7 if a is s else -.6, 0)); a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_spire.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_spire_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
