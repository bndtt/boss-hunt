"""The souls of the Pillow Kingdom. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_pillow.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from pillow_kit import *
from pillow_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a ball of wool. Somebody has knitted a dream halfway and fallen asleep
s = Asset('SoulWool'); shatter(s, ball((0, 0, 0), 2.15, W, sub=3).bm, 16, 23, lambda p, n, i: mix(mix(rgb('#7a5ac0'), rgb('#dcc8ff'), .5 + .42 * n[1]), mix(rgb('#c0567e'), rgb('#ffcadc'), .5 + .42 * n[1]), smooth(-.2, .2, math.sin((p[0] * .8 + p[1] * 1.2 - p[2] * .5) * 2.6))), '#fff0b8', .95); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
q_ = random.Random(4)
for i in range(9): s.add('d1', ring(2.22, .13, (LILACP, ROSEP, MUST)[i % 3], (0, 0, 0), rot(q_.uniform(0, 180), q_.uniform(0, 180), 0), 22, 4))
for q in (1, -1): a_, b_ = Vector((q * -2.2, -2.9, .8 * q)), Vector((q * 2.9, 3.6, -.6 * q)); s.add('d1', tube([a_, b_], [.16, .16], STEELP, 6, 1)); s.add('d1', lathe([(.16, 0), (.02, .7)], STEELP, 6, tuple(a_), (lambda d: Matrix((d.cross(Vector((0, 0, 1))).normalized(), d, d.cross(Vector((0, 0, 1))).normalized().cross(d))).transposed())((a_ - b_).normalized()), 30)); s.add('d1', ball(tuple(b_), .42, CORALP, sub=2))
s.add('d1', tube([(1.4, -1.7, -.6), (2.4, -2.8, -.4), (1.2, -3.4, .2), (-.6, -3.1, .3), (-1.8, -3.7, 0)], [.13] * 5, ROSEP, 5, 12))
for i in range(8): a = i / 8 * math.tau; c = (math.cos(a) * 3.8, 1.9 * math.sin(i * 2.3), math.sin(a) * 3.8); s.add('d2', bigstar(c, .4, W, rot(0, 40 * i, 0), .3), 'g') if i % 2 == 0 else adds(s, 'd2', button_(c, .34, CLOTHS[(i * 3) % 7], rot(0, 50 * i, 0)))

# ---- the Thing Under the Bed (boss only): his night light. As long as it burns nothing can happen to him. Nine eyes open in the dark round it
f = Asset('SoulNightlight'); f.seg('core', (0, 0, 0)); dome = lathe([(.02, -1.7), (1.9, -1.7), (2.3, -1.1), (2.45, .1), (2.1, 1.3), (1.3, 2.2), (.5, 2.6), (.02, 2.65)], W, 28, hard=70)
shatter(f, dome.bm, 16, 14, lambda p, n, i: mix(mix(rgb('#c07018'), rgb('#ffe09a'), .5 + .44 * n[1]), rgb('#fff8e0'), .8 * (math.sin(p[0] * 2.6 + 1) * math.sin(p[1] * 2.8) * math.sin(p[2] * 2.5 + .5) > .3)), '#fff4c0', .98); f.add('core', lathe([(.02, -1.3), (1.6, -1.2), (1.7, 0), (1.1, 1.4), (.02, 1.9)], W, 14, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [lathe([(2.7, -3.0), (2.9, -2.6), (2.5, -2.0), (2.2, -1.75)], CORALP, 24, hard=40), lathe([(.02, -3.1), (2.7, -3.0)], CORALP, 24), ring(2.35, .2, CREAMP, (0, -1.8, 0), None, 26, 5), tube([(0, 2.6, 0), (0, 3.3, 0), (.7, 3.9, 0), (1.4, 3.4, 0), (1.0, 2.9, 0)], [.16, .14, .14, .14, .1], MUST, 6, 10)]); adds(f, 'd1', button_((0, -2.4, -2.8), .42, MUST, rot(16, 0, 0))); f.add('d1', tube([(2.4, -2.7, 1.2), (3.6, -3.2, 1.6), (4.2, -2.6, .6), (4.8, -3.2, .2)], [.14, .14, .14, .14], CREAMP, 5, 9))
for i in range(9): # an eye drawn in light: the rim, and the gleam in the middle
    a = math.radians(-128 + 32 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.5 + Vector((0, .2, .4)); k_ = (.8, .95, 1.1)[i % 3]; f.seg(nm, tuple(c)); f.add(nm, ring(.62 * k_, .17 * k_, W, tuple(c), rot(90, 0, 0) @ Matrix.Diagonal((1, 1, 1.25)), 14, 5), 'g'); f.add(nm, ball(tuple(c + Vector((-d.x * .16, -d.y * .2, -.1))), (.2 * k_, .26 * k_, .14), W, sub=1), 'g')
for i in range(7): a = i / 7 * math.tau; f.add('d2', ball((math.cos(a) * 3.9, 1.7 * math.sin(i * 1.9), math.sin(a) * 3.9), .22, '#fffdf6', sub=1, hard=80))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_pillow.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
