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

# ---- Evernight: his mask, under the crown he took. Every window that lights up is a house that has its king back
t = Asset('SoulNightcrown'); K = 1.22; D = lambda *x, mt='m': [t.add('d1', y, mt) for y in x]; at_m = lambda sh: moved(sh, I3, (0, -.6, -.4), K); MSK, MSKL, HOL = _t('#7c88a4', '#f0f2f8'), _t('#98a4bc', '#ffffff'), _t('#06070f', '#1a1c34')
FACE = at_m(carved([row(3.2, (0, -1.1), (.8, -1.0), (1.6, -.3), (1.8, .7)), row(2.3, (0, -1.9), (1.0, -1.75), (2.1, -.8), (2.35, .6)), row(1.35, (0, -2.1), (.9, -2.15), (2.35, -1.25), (2.5, .6)), row(.75, (0, -2.1), (.6, -1.55), (2.1, -.95), (2.45, .6)), row(-.2, (0, -2.35), (.5, -1.75), (2.15, -1.45), (2.35, .5)), row(-.9, (0, -2.4), (.5, -1.8), (1.85, -1.3), (2.05, .5)), row(-1.6, (0, -2.0), (.7, -1.65), (1.35, -.9), (1.6, .5)), row(-2.4, (0, -2.0), (.62, -1.6), (.98, -.85), (1.15, .4)), row(-4.3, (0, -1.7), (.14, -1.55), (.3, -.8), (.36, .3))], [MSK], None, 30))
shatter(t, FACE.bm, 18, 7, lambda p, n, i: mix(MSK(p, n), rgb('#a8b0d8'), .16 * (i % 3)), '#d8e0ff', 1.0); t.seg('core', (0, -.4, 0)); t.add('core', ball((0, -.2, -.6), (1.7, 2.6, 1.3), W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
EO_ = [(-.98, -.12), (-.4, -.44), (.55, -.3), (1.25, .5), (.4, .5), (-.55, .22)]; ME = rot(0, -24, 0) @ rot(0, 0, 14); EC = Vector((1.18, .92, -2.0))
for q in (1, -1):
    m_ = (lambda sh: sh) if q > 0 else mirror; D(m_(at_m(plate(EO_, .5, HOL, ME, tuple(EC)))), m_(at_m(tube([(.24, 1.02, -2.45), (1.0, 1.55, -2.55), (2.0, 2.25, -1.8), (2.75, 3.3, -.7)], [.14, .3, .28, .03], SILVL, 6, 8, .7, UP, 26))), m_(at_m(plate([(-.15, 0), (.15, 0), (0, -2.5)], .16, MIDN, rot(0, -26, 0) @ rot(8, 0, 4), (1.02, .25, -1.98), .3)))); D(m_(at_m(plate([(x * .36 + .02, y * .36) for x, y in EO_], .3, W, ME, tuple(EC + ME @ Vector((0, 0, -.24)))))), mt='g')
    for sh, mt in fin([(q * 1.6, -5.4, 2.0), (q * 2.6, -5.2, 1.4), (q * 3.0, -4.8, .2), (q * 2.8, -4.6, -1.0)], [(q * 2.4, 3.4, 3.2), (q * 5.4, 6.0, 2.6), (q * 6.0, 1.6, .8), (q * 4.8, -2.4, -1.6)], (MB('#4c0820', '#b0183c', '#e83c5c'), MB('#0c0e1c', '#28305c', '#48548c')), SILV, .17, .16, (q * .3, -.3, .5), 4, .08, (-q * .6, 0, -1)): D(sh, mt=mt)
D(at_m(plate([(-.86, -.2), (-.4, .1), (0, .02), (.4, .1), (.86, -.2), (.34, -.08), (0, -.14), (-.34, -.08)], .2, HOL, None, (0, -2.1, -2.25))), rose((0, -6.0, -1.7), 1.15, (0, .1, -1), (SILVL, SILV), 4), tube([(-2.9, -4.7, -1.1), (-1.4, -5.8, -1.5), (0, -6.0, -1.6), (1.4, -5.8, -1.5), (2.9, -4.7, -1.1)], [.2, .34, .36, .34, .2], SILV, 6, 10))
Y0 = 2.0; D(lathe([(2.9, Y0), (3.25, Y0 + .1), (3.25, Y0 + 1.1), (2.95, Y0 + 1.3), (2.5, Y0 + 1.2), (2.4, Y0 + .2)], NSTONEL, 18, (0, 0, -.2), None, 22), ring(3.3, .2, SILV, (0, Y0 + .1, -.2), None, 20, 5), ring(3.3, .2, SILV, (0, Y0 + 1.15, -.2), None, 20, 5), lathe([(2.6, Y0 + 1.0), (1.6, Y0 + 1.8), (.02, Y0 + 2.0)], VELV, 12, (0, 0, -.2)))
for i, a in enumerate((0, -34, 34, -68, 68, -104, 104, -142, 142)): # nine towers, their windows are the lights
    h = (6.6, 4.7, 4.7, 5.6, 5.6, 4.0, 4.0, 4.6, 4.6)[i]; r = .72 - .02 * i; d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); M = turn_to(UP + d * (.1 + .02 * i), d); b = d * 2.9 + UP * (Y0 + 1.2) + Vector((0, 0, -.2)); tw = h * .36
    D(lathe([(r * 1.05, 0), (r, .2), (r * .96, tw), (r * 1.16, tw + .1), (r * 1.16, tw + .3), (.02, tw + .3)], NSTONEL, 8, tuple(b), M, 24), *needle(b + M @ (UP * (tw + .3)), h - tw, r, (MIDN, NSTONE)[i % 2], M, 6, 2, SILVL))
    fr = M if (M @ Vector((0, 0, -1))).dot(d) > 0 else M @ rot(0, 180, 0); c = b + M @ (UP * tw * .24) + fr @ Vector((0, 0, -r * .98)); g_ = glass(c, fr, r * .86, tw * .66, W, SILVL, .14, .14, 0, 'g', 3); nm = f'f{i + 1}'; t.seg(nm, tuple(c + UP * tw * .3)); [t.add(nm if m_ == 'g' else 'd1', x, m_) for x, m_ in g_]
for i in range(9): a = i / 9 * math.tau + .3; t.add('d2', bat((math.sin(a) * 7.4, -1.6 + 3.4 * math.sin(i * 2.1), -math.cos(a) * 7.4), rot(0, -math.degrees(a) + 40, 12 * math.sin(i * 3)), 2.7, WIREL, .55))
for a, k in ((s, .82), (t, .76)): resize(a, list(a.segs), k, (0, 0, 0), (0, .7 if a is s else -.5, 0)); a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_spire.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_spire_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
