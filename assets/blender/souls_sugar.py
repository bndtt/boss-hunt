"""The souls of the Sugar Dynasty. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_sugar.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from sugar_kit import *
from cosmos_kit import star4
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a boiled sweet, still in its wrapper
s = Asset('SoulBonbon'); shatter(s, ball((0, 0, 0), 2.15, W, sub=3).bm, 16, 27, lambda p, n, i: mix(mix(rgb('#e02a6a'), rgb('#ffa8c8'), .5 + .42 * n[1]), mix(rgb('#e8d4dc'), rgb('#ffffff'), .5 + .42 * n[1]), smooth(-.12, .12, math.sin(math.atan2(p[1], p[2]) * 3 + p[0] * 1.5))), '#ffe9a0', .95)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
for q in (1, -1):
    s.add('d1', lathe([(.34, 2.0), (.42, 2.3), (1.1, 3.1), (1.9, 4.3), (1.75, 4.25), (.9, 3.2), (.2, 2.5)], lambda p, n: mix(mix(rgb('#d8a828'), rgb('#fff0a8'), .5 + .42 * n[1]), rgb('#ff8ab4'), .8 * smooth(.3, .5, math.sin(math.atan2(p[1], p[2]) * 7))), 28, m=rot(0, 0, -90 * q), hard=60, wob=lambda a, h: 1 + .16 * math.cos(a * 7) * smooth(2.3, 4.2, h))); s.add('d1', ring(.48, .18, REDC, (q * 2.3, 0, 0), rot(0, 0, 90), 12, 5))
for i in range(10): a = i / 10 * math.tau; c = Vector((math.cos(a) * 3.7, 2.3 * math.sin(i * 2.3), math.sin(a) * 3.7)); s.add('d2', star4(tuple(c), .42, W, rot(0, 40 * i, 0), 4, .4, .3), 'g') if i % 3 == 0 else s.add('d2', tube([c - Vector((.2, .3, 0)), c + Vector((.2, .3, 0))], [.13, .13], SPR[i % 4], 5, 1))

# ---- Birthday Behemoth (boss only): the one piece that was saved for the guest who never came. Nine sugar stars come on one by one
f = Asset('SoulCupcake'); f.seg('core', (0, 0, 0)); cake = lathe([(.02, -2.3), (1.45, -2.3), (1.95, -.5), (2.5, -.35), (2.6, .2), (2.2, .75), (2.0, .85), (2.05, 1.25), (1.6, 1.75), (1.35, 1.85), (1.35, 2.15), (.8, 2.7), (.02, 3.1)], W, 28, hard=60)
shatter(f, cake.bm, 15, 6, lambda p, n, i: mix(mix(rgb('#2f9a86'), rgb('#a8ffe8'), .5 + .3 * n[1] + .2 * math.sin(math.atan2(p[2], p[0]) * 14)), mix(rgb('#e8709c'), rgb('#ffe0ec'), .5 + .44 * n[1]), smooth(-.6, -.4, p[1])), '#ffe9a0', .98); f.add('core', lathe([(.02, -1.7), (1.1, -1.6), (1.7, 0), (1.2, 1.3), (.02, 2.2)], W, 14, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [ball((0, 3.5, 0), .62, REDC, sub=2), tube([(0, 4.0, 0), (.3, 4.7, .1), (.9, 5.1, .1)], [.07, .07, .09], MATCHA, 5, 5), biscuit((0, -2.75, 0), 3.0, .4, SILVER, None, 24)[0], ring(2.95, .16, ICING, (0, -2.6, 0), None, 24, 4)]); [f.add('d1', kiss((math.cos(a) * 2.55, -2.5, math.sin(a) * 2.55), .34)) for a in [i / 12 * math.tau for i in range(12)]]; adds(f, 'd1', cane([(1.3, 1.6, .5), (2.0, 3.6, .9), (2.5, 5.0, 1.1)], [.2, .2, .2], ICING, MINTC, 8, 6))
for i in range(9): a = math.radians(-128 + 32 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.6 + Vector((0, .3, .4)); f.seg(nm, tuple(c)); f.add(nm, star4(tuple(c), .82, W, rot(0, 0, -math.degrees(a)), 5, .5, .34), 'g')
for i in range(12): a = i / 12 * math.tau; c = Vector((math.cos(a) * 3.9, 1.9 * math.sin(i * 1.9), math.sin(a) * 3.9)); f.add('d2', tube([c - Vector((.2, .26, 0)), c + Vector((.2, .26, 0))], [.12, .12], SPR[i % 5], 4, 1))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 4.6, 0)); render(ROOT / 'assets/preview/souls_sugar.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
