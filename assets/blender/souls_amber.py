"""The souls of the Amber Age. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_amber.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from amber_kit import *
from amber_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ---- the five creatures: a drop of resin that has kept its secret for a hundred million years
s = Asset('SoulAmber'); lump = lathe([(.02, -2.3), (1.3, -2.0), (2.0, -1.0), (2.15, .1), (1.75, 1.2), (1.0, 2.2), (.4, 3.0), (.02, 3.4)], W, 14, hard=20, wob=lambda a, h: 1 + .09 * math.sin(a * 3 + h * 1.4) + .06 * math.sin(a * 5 - h))
shatter(s, lump.bm, 16, 31, lambda p, n, i: mix(mix(rgb('#a03c08'), rgb('#ffc24e'), .5 + .42 * n[1] - .1 * n[2]), rgb('#ffe49a'), .3 * (i % 4 == 0)), '#fff0b0', .95); s.seg('core', (0, 0, 0)); s.add('core', lathe([(.02, -1.6), (1.2, -1.2), (1.5, 0), (1.0, 1.4), (.02, 2.2)], W, 10, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [frond((math.cos(a) * .6, -2.2, math.sin(a) * .6), (math.cos(a) * 3.6, -1.4 + .5 * (i % 2), math.sin(a) * 3.6), .7, FERN if i % 2 else FERN2, (0, .9, 0), (0, 1, 0), 8) for i, a in enumerate([k / 7 * math.tau for k in range(7)])]); s.add('d1', rock((0, -2.7, 0), (3.6, 1.1, 3.4), STONEA, 4, 12)); adds(s, 'd1', ammonite((1.3, -2.5, -1.5), 1.0, rot(-30, -30, 0), BONEA, 2.0, 5, 16)); adds(s, 'd1', bone_((-2.2, -2.5, -1.3), (-.6, -2.3, -1.9), .2))
for i in range(9): a = i / 9 * math.tau; c = (math.cos(a) * 3.8, 1.9 * math.sin(i * 2.3) + .3, math.sin(a) * 3.8); s.add('d2', ball(c, .2, W, sub=1), 'g') if i % 3 == 0 else s.add('d2', rock(c, (.6, .7, .6), AMBER, i, 8), 'c')

# ---- Fossil Tyrant (boss only): the one egg that never hatched. Nine drops of amber come alight one by one
f = Asset('SoulEgg'); f.seg('core', (0, 0, 0)); eg = lathe([(.02, -2.6), (1.5, -2.35), (2.2, -1.3), (2.3, -.3), (1.95, 1.0), (1.2, 2.3), (.5, 2.95), (.02, 3.1)], W, 26, hard=70)
shatter(f, eg.bm, 16, 19, lambda p, n, i: mix(mix(rgb('#c8b48c'), rgb('#fffaec'), .5 + .44 * n[1]), mix(rgb('#0f7078'), rgb('#6ae8d8'), .5 + .4 * n[1]), smooth(.12, .3, math.sin(p[0] * 2.3 + 1) * math.sin(p[1] * 2.0) * math.sin(p[2] * 2.4 + .6))), '#ffce60', .98); f.add('core', lathe([(.02, -1.9), (1.4, -1.5), (1.6, -.2), (1.0, 1.5), (.02, 2.3)], W, 14, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
q_ = random.Random(3)
for i in range(22): a = i / 22 * math.tau + q_.uniform(-.1, .1); r0 = q_.uniform(2.2, 3.1); y = -3.0 + q_.uniform(0, 1.0); d = Vector((math.cos(a), 0, math.sin(a))); t = Vector((-d.z, q_.uniform(-.25, .25), d.x)); f.add('d1', tube([d * r0 + t * -1.3 + Vector((0, y, 0)), d * (r0 + .25) + Vector((0, y, 0)), d * r0 + t * 1.3 + Vector((0, y, 0))], [.13, .19, .08], BARKA if i % 3 else STONEA, 5, 3))
adds(f, 'd1', [frond((math.cos(a) * 2.5, -2.4, math.sin(a) * 2.5), (math.cos(a) * 4.4, -2.0, math.sin(a) * 4.4), .5, FERN, (0, .6, 0), (0, 1, 0), 6) for a in (.4, 1.9, 3.5, 5.0)]); f.add('d1', lathe([(.02, -3.4), (2.2, -3.2), (2.7, -2.7), (.02, -2.5)], BARKA, 12, hard=40)); adds(f, 'd1', bone_((-3.0, -2.6, -1.6), (-1.6, -2.7, -2.7), .24))
for i in range(9): a = math.radians(-128 + 32 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.5 + Vector((0, .3, .4)); f.seg(nm, tuple(c)); f.add(nm, lathe([(.02, .95), (.16, .5), (.56, -.15), (.46, -.55), (.02, -.75)], W, 8, tuple(c), rot(0, 0, 0), 60), 'g')
for i in range(8): a = i / 8 * math.tau; c = Vector((math.cos(a) * 3.9, 1.8 * math.sin(i * 1.9), math.sin(a) * 3.9)); f.add('d2', plate([(-.26, -.2), (.22, -.28), (.3, .2), (-.1, .32)], .09, SHELLE, rot(40 * i, 70 * i, 0), tuple(c), .2))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_amber.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
