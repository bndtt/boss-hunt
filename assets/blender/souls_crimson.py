"""The souls of the Crimson Pass. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_crimson.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from crimson_kit import *
from crimson_kit import _t, _shape
LK, LKL = _t('#2a2654', '#8882b8'), _t('#443e78', '#a8a2d4')

# ---- the five creatures: a war helmet nobody is wearing. Somebody looks out of it all the same
s = Asset('SoulKabuto'); C0 = Vector((0, 1.5, 0)); at = lambda p: Vector(p) + C0
shatter(s, lathe([(.02, -1.2), (2.95, -1.2), (3.15, -.4), (3.0, .9), (2.3, 2.1), (1.15, 2.9), (.02, 3.1)], W, 14, tuple(C0), None, 20).bm, 18, 5, lambda p, n, i: mix(LK(p, n), rgb('#5848a8'), .2 * (i % 3)), '#a8c4ff', 1.0)
s.seg('core', (0, -.4, 0)); s.add('core', ball((0, -.3, -.3), (2.1, 1.35, 1.7), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
VZ = lambda a, k: at((math.sin(a) * (3.2 + 1.1 * k), -.7 - .55 * k, -math.cos(a) * (3.2 + 1.7 * k))); F, G = [], []
for i in range(9): a, b = [math.radians(-72 + 16 * (i + q)) for q in (0, 1)]; F.append(facing([VZ(a, 0), VZ(b, 0), VZ(b, 1), VZ(a, 1)], UP)); G.append(facing([v - UP * .2 for v in (VZ(a, 0), VZ(b, 0), VZ(b, 1), VZ(a, 1))], -UP))
s.add('d1', _shape(F, LKL)); s.add('d1', _shape(G, LK)); s.add('d1', tube([VZ(math.radians(-72 + 16 * i), 1) for i in range(10)], [.2] * 5, GILT, 5, 16), 'c'); s.add('d1', ring(3.3, .22, GILT, tuple(at((0, -.95, 0))), None, 20, 4), 'c')
NG = lambda u, v: tuple(at((math.sin(math.radians(u)) * (3.3 + 1.8 * v), -.9 - 4.0 * v, -math.cos(math.radians(u)) * (3.3 + 1.5 * v)))); [s.add('d1', x) for x in lacing(NG, 72, 288, 0, 1, 4, 12, (LK, LKL), CORDL, GILT, .2, .12, tuple(C0))]; s.add('d1', grid([[NG(u, v) for u in range(72, 289, 12)] for v in (0, 1)], LK, 40, around=tuple(C0), inside=True))
row = lambda y, *p: [(x, y, z) for x, z in p]; MSK = [row(-.5, (0, -3.5), (1.2, -3.2), (2.5, -2.0), (3.0, -.2)), row(-1.0, (0, -4.3), (1.3, -3.6), (2.6, -2.2), (3.0, -.3)), row(-2.2, (0, -3.7), (1.2, -3.3), (2.2, -1.9), (2.6, -.4)), row(-3.3, (0, -3.0), (.8, -2.6), (1.3, -1.5), (1.6, -.6))]
for x in (grid(MSK, _t('#1c1838', '#5e5688'), 24, around=(0, -1.4, 0)), tube([Vector(p) + Vector((0, .03, -.05)) for p in MSK[0]], [.14, .18, .16], GILT, 5, 8), tube([(.15, -2.0, -3.9), (.9, -1.9, -3.75), (1.5, -2.3, -3.1)], [.16, .2, .05], INK, 5, 5), claw((.7, -1.95, -3.7), (.1, -1, -.1), .8, .2, IVO, 0), locks([((.4 + .45 * i, -1.45, -3.9 + .3 * i), (.8, -.35, -.2), (0, .3, -1), 2.2 - .3 * i, .6, -.1, i % 2, .5) for i in range(3)], [P3('#94868c', '#ece2dc', '#fffaf4'), P3('#a89ca0', '#f8f0ea', '#fffdf8')])): s.add('d1', x); s.add('d1', mirror(x))
for q in (1, -1): [s.add('d1', x, 'c') for x in blade([at((q * x, y, z)) for x, y, z in ((.5, -.2, -3.5), (2.5, .5, -3.7), (4.3, 2.2, -3.4), (4.7, 4.6, -2.8), (3.9, 6.6, -2.4))], [.6, 1.2, 1.3, .9, .04], (0, .1, -1), .24, (GILTD, GILT, GILT), q, True, .5, 0, 12)]
s.add('d1', lathe([(.02, 0), (.85, 0), (.7, .3), (.02, .4)], GILT, 9, tuple(at((0, -.1, -3.5))), rot(-80, 0, 0), 30), 'c')
for i, a in enumerate([(-1) ** k * 15.5 * ((k + 1) // 2) for k in range(9)]): c = VZ(math.radians(a), .62) + UP * .32; nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .4, W, None, 2), 'g')
for i in range(6): a = i / 6 * math.tau; s.add('d2', leafs([(Vector((math.sin(a) * 6.9, -1.0 + 2.8 * math.sin(i * 2.1), math.cos(a) * 6.9)), (math.sin(a + .5), .5, math.cos(a + .5)), 1.25, i * 1.3)], (_t('#a81c14', '#f0502c'), _t('#b8500c', '#f8a030'))[i % 2]))
resize(s, list(s.segs), .86, (0, 0, 0), (0, -.5, .5))

# ---- the Bone Shogun: his hand still holds the light that was in his eye
t = Asset('SoulBonefist'); BO, BOL = _t('#8c7c6c', '#f0e4c8'), _t('#b0a084', '#fffaea'); C1 = Vector((0, 1.5, -.9))
GLS = _t('#2038c8', '#74b0ff'); shatter(t, ball((0, 0, 0), 2.4, W, sub=3).bm, 18, 7, lambda p, n, i: mix(GLS(p, n), rgb('#4c1cb0'), .22 * (i % 3)), '#d0e4ff', .8)
for nm in list(t.segs): t.segs[nm]['pivot'] = tuple(Vector(t.segs[nm]['pivot']) + C1); [setattr(v, 'co', v.co + B(C1)) for L in t.segs[nm]['mats'].values() for sh in L for v in sh.bm.verts]
for nm in t.segs:
    for L in t.segs[nm]['mats'].values():
        for sh in L: sh.color = (lambda p, n, f=sh.color: f(tuple(Vector(p) - C1), n))
t.seg('core', tuple(C1)); t.add('core', ball(tuple(C1), 1.5, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); D = lambda *x, mt='m': [t.add('d1', y, mt) for y in x]
D(*[tube([(x * .7, -4.2, .9), (x, -2.6, .7), (x * 1.5, -1.6, .5)], [.62, .5, .66], BO, 7, 5) for x in (-1.2, -.4, .4, 1.2)], blob([ball((x, -1.9, .4), (.75, .7, .9), BO) for x in (-1.5, -.5, .5, 1.5)], .3, 160, 2))
def finger(P, r):
    for a, b in zip(P, P[1:-1]): D(tube([a, Vector(a).lerp(Vector(b), .5), b], [r * 1.05, r * .72, r], BO, 7, 4), ball(tuple(b), r * 1.22, BOL, None, 1))
    D(tube([P[-2], Vector(P[-2]).lerp(Vector(P[-1]), .55) + (Vector(P[-2]) - C1).normalized() * .3, P[-1]], [r * .95, r * .8, .03], IRONL, 6, 5, 1, (1, .2, .01), 30))
for x, k in ((-2.1, .92), (-.75, 1.06), (.75, 1.06), (2.1, .94)): finger([(x * .8, -1.6, .9), (x * 1.25, .7 * k, 2.2), (x * 1.2, 3.4 * k, 1.5), (x * 1.0, 4.9 * k, -.5), (x * .75, 4.0 * k, -2.9)], .52)
finger([(2.0, -2.2, .2), (3.6, -1.6, -1.2), (3.5, -.2, -3.1), (1.6, .3, -4.0)], .56)
D(lathe([(2.3, -1.5), (2.9, -1.4), (2.6, 0), (2.2, 1.0), (1.9, 1.0), (1.9, .6)], LK, 14, (0, -4.7, .9), None, 30), mt='c'); D(*[ring(r, .18, GILT, (0, y, .9), None, 18, 4) for r, y in ((2.9, -6.1), (2.25, -3.75))], mt='c'); D(ring(2.75, .34, VIO, (0, -5.4, .9), None, 18, 5))
for i, a in enumerate([(-1) ** k * 17 * ((k + 1) // 2) for k in range(9)]): a = math.radians(a); c = Vector((math.sin(a) * 2.72, -4.75, .9 - math.cos(a) * 2.72)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .36, W, None, 2), 'g')
for i in range(6): a = i / 6 * math.tau; [t.add('d2', x) for x in katana((math.sin(a) * 6.6, -1.6 + .7 * (i % 2), math.cos(a) * 6.6), rot(0, math.degrees(a), 0) @ rot(0, 0, 9), 4.6, .85)]
resize(t, list(t.segs), .88, (0, 0, 0), (0, .3, .3))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_crimson.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_crimson_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
