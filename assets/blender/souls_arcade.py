"""The souls of the Midnight Arcade. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_arcade.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from arcade_kit import *
from cosmos_kit import star4
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a cartridge nobody has dared to put in. It hums when you hold it
s = Asset('SoulCartridge'); cb = box((0, 0, 0), (4.0, 4.4, 1.7), W, None, .2).bm; bmesh.ops.triangulate(cb, faces=[f for f in cb.faces if len(f.verts) > 4]); bmesh.ops.subdivide_edges(cb, edges=[e for e in cb.edges if e.calc_length() > 1.2], cuts=9, use_grid_fill=True)
def cart(p, n, i): return mix(rgb('#f0147a'), rgb('#ffc83a'), smooth(-.9, 1.3, p[1] + .12 * math.sin(p[0] * 5))) if p[2] < -.6 and abs(p[0]) < 1.45 and -1.2 < p[1] < 1.5 else mix(rgb('#2a1c6e'), rgb('#9a80f0'), .5 + .44 * n[1] - .16 * n[2])
shatter(s, cb, 16, 12, cart, '#b8f4ff', .85); s.seg('core', (0, 0, 0)); s.add('core', box((0, 0, 0), (2.6, 3.0, .9), W, None, .2), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
[s.add('d1', ring(r_, .12, c_, (0, y, 0), rot(8 * e, 0, 6 * e), 30, 4), 'g') for r_, y, c_, e in ((3.5, -.4, NCYAN, 1), (3.8, .5, NPINK, -1))]; s.add('d1', box((0, -3.0, 0), (4.8, .7, 2.6), CASE, None, .1)); s.add('d1', box((0, -2.62, 0), (3.6, .16, 1.0), GOLDC)); [s.add('d1', box((x, -2.95, -1.36), (.4, .24, .1), c), 'g') for x, c in ((-1.8, NRED), (-1.2, NLIME))]
for i in range(12): a = i / 12 * math.tau; c = (math.cos(a) * 4.1, 2.2 * math.sin(i * 2.3), math.sin(a) * 4.1); s.add('d2', box(c, (.34, .34, .34), W), 'g') if i % 3 == 0 else s.add('d2', box(c, (.3, .3, .3), (CYANC, PINKC, LIMEC)[i % 3]))

# ---- Final Boss (boss only): the red ball of the very first joystick. Nine buttons come on one by one, as in the start-up test
f = Asset('SoulJoystick'); f.seg('core', (0, 0, 0)); shatter(f, ball((0, .5, 0), 2.2, W, sub=3).bm, 16, 8, lambda p, n, i: mix(rgb('#8a0c20'), rgb('#ff6a64'), .5 + .46 * n[1] - .14 * n[2]), '#ffd23a', .98); f.add('core', ball((0, .5, 0), 1.55, W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [tube([(0, -1.4, 0), (0, -3.0, 0)], [.42, .42], CHROME, 10, 1, 1, V3), lathe([(1.7, -3.3), (1.5, -2.9), (.7, -2.5), (.4, -2.5)], RUBBER, 18, hard=50), box((0, -3.6, 0), (5.4, .7, 3.6), CASE, None, .12)]); [f.add('d1', ring(1.9, .08, NPINK, (0, -3.2, 0), None, 22, 4), 'g')]; [adds(f, 'd1', button((x, -3.2, -1.0), .32, col)) for x, col in ((-2.0, CYANC), (2.0, LIMEC))]
for i in range(9): a = math.radians(-128 + 32 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.4 + Vector((0, .5, .3)); f.seg(nm, tuple(c)); f.add(nm, lathe([(.62, 0), (.6, .3), (.42, .46), (.02, .5)], W, 12, tuple(c), rot(-90, 0, 0), 60), 'g'); f.add('d1', ring(.76, .12, CHROME, tuple(c), rot(90, 0, 0), 12, 4)) if False else None
for i in range(10): a = i / 10 * math.tau; f.add('d2', box((math.cos(a) * 3.8, 1.9 * math.sin(i * 1.9), math.sin(a) * 3.8), (.3, .3, .3), (REDC_, GOLDC, CYANC)[i % 3]))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_arcade.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
