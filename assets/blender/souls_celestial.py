"""The souls of the Celestial region. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_celestial.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from cosmos_kit import *

# ---- the five creatures: a planet with its ring
s = Asset('SoulPlanet'); T0 = rot(16, 0, -20); pc = planet((0, 0, 0), 2.15, ['#3a2a9a', '#7a5ae0', '#ff8ac0', '#ffd9a0', '#8a6af0', '#ffb0d8', '#4a3ab8'], T0).color
shatter(s, ball((0, 0, 0), 2.15, W, sub=3).bm, 17, 6, lambda p, n, i: mix(pc(p, n), rgb('#ffffff'), .05 * (i % 3)), '#ffe6b0', .9); s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
s.add('d1', saturn((0, 0, 0), 2.7, 3.7, T0, '#c97a4a', '#ffe6b0', .1, 34)); s.add('d1', saturn((0, 0, 0), 3.85, 4.1, T0, '#ff9ac8', '#fff0f8', .08, 34))
for i in range(5): a = i / 5 * math.tau; s.add('d1', ball(tuple(T0 @ Vector((math.cos(a) * 3.98, 0, math.sin(a) * 3.98))), .2, W, sub=1), 'g')
for i in range(6):
    a = i / 6 * math.tau; c = (math.cos(a) * 4.3, 1.9 * math.sin(i * 2.1), math.sin(a) * 4.3)
    if i % 3 == 0: s.add('d2', ball(c, .5, MOON, sub=1))
    else: s.add('d2', star4(c, .46, W, rot(0, 90 - math.degrees(a), 0), 4, .3, .4), 'g')

# ---- Star Whale (boss only): an eclipse. Nine flames of its corona catch fire one by one
e = Asset('SoulEclipse'); shatter(e, ball((0, 0, 0), 2.1, W, sub=3).bm, 15, 11, lambda p, n, i: mix(rgb('#0a0818'), rgb('#4a3a96'), .3 + .4 * n[1] + .06 * (i % 3)), '#ffd98a', .95); e.seg('core', (0, 0, 0)); e.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); e.seg('d1', (0, 0, 0)); e.seg('d2', (0, 0, 0))
e.add('d1', ring(2.45, .16, GOLD, (0, 0, 0), rot(90, 0, 0), 40, 6)); e.add('d1', ring(3.0, .1, lambda p, n: mix(rgb('#4a4fc8'), rgb('#cfd8ff'), .5 + .5 * n[1]), (0, 0, .2), rot(90, 0, 0), 40, 5))
for q in (1, -1): e.add('d1', plate([(q * x, y) for x, y in ((0, -.2), (1.0, .5), (2.2, 1.7), (3.0, 3.2), (3.1, 1.9), (2.8, .6), (2.9, -.6), (2.0, -.9), (1.4, -1.5), (.6, -1.1))], .3, lambda p, n: mix(rgb('#e0408c'), rgb('#ffc46a'), smooth(2.6, 5.6, abs(p[0]))), rot(0, q * 14, 0), (q * 2.5, .2, .5), .4))
for i in range(9): a = math.radians(-160 + 40 * i); d = Vector((math.sin(a), math.cos(a), 0)); t = Vector((d.y, -d.x, 0)); nm = f'f{i + 1}'; e.seg(nm, tuple(d * 2.6)); L = 1.5 if i % 2 == 0 else 1.05; e.add(nm, tube([d * 2.55, d * (2.55 + L * .5) + t * .3, d * (2.55 + L) - t * .16], [.42, .3, .01], W, 6, 6, .5, (0, 0, 1)), 'g')
for i in range(8): a = i / 8 * math.tau; e.add('d2', star4((math.cos(a) * 5.0, 1.6 * math.sin(i * 1.9), math.sin(a) * 5.0), .42, W, rot(0, 90 - math.degrees(a), 0), 4, .28, .4), 'g')
for a in (s, e): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); e.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_celestial.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
